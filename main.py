import csv
import sys
from typing import Dict, List

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://www.volby.cz/pls/ps2017nss/"


def get_soup(url: str) -> BeautifulSoup:
    response = requests.get(url)
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")


def clean_number(text: str) -> int:
    text = text.replace("\xa0", "").replace(",", "").strip()
    return int(text) if text.isdigit() else 0


def get_municipalities(url: str) -> List[Dict]:
    """
    From district page get:
    - municipality code
    - municipality name
    - link from column X (detail page)
    """
    soup = get_soup(url)
    municipalities = []

    tables = soup.find_all("table", class_="table")
    for table in tables:
        for row in table.find_all("tr"):
            cells = row.find_all("td")
            if len(cells) < 3:
                continue

            code = cells[0].text.strip()
            name = cells[1].text.strip()

            x_link = cells[-1].find("a")
            if not x_link or "href" not in x_link.attrs:
                continue

            municipalities.append({
                "code": code,
                "location": name,
                "url": BASE_URL + x_link["href"]
            })

    return municipalities


def parse_results(detail_url: str) -> Dict:
    soup = get_soup(detail_url)

    data = {
        "registered": 0,
        "envelopes": 0,
        "valid": 0,
        "_party_order": []   # ⬅️ interné poradie strán
    }

    # --- Súhrnné údaje (ps311_t1) ---
    summary_table = soup.find("table", id="ps311_t1")
    if summary_table:
        for cell in summary_table.find_all("td", class_="cislo"):
            headers = cell.get("headers", "")
            if "sa2" in headers:
                data["registered"] = clean_number(cell.text)
            elif "sa3" in headers:
                data["envelopes"] = clean_number(cell.text)
            elif "sa6" in headers:
                data["valid"] = clean_number(cell.text)

    # --- Strany (v poradí z webu) ---
    for table in soup.find_all("table", class_="table"):
        for row in table.find_all("tr")[1:]:
            cells = row.find_all("td")
            if len(cells) == 5:
                party = cells[1].text.strip()
                votes = clean_number(cells[2].text)

                data["_party_order"].append(party)
                data[party] = votes

    return data


def save_csv(filename: str, rows: List[Dict]) -> None:
    if not rows:
        print("Žiadne dáta na uloženie.")
        return

    base_fields = ["code", "location", "registered", "envelopes", "valid"]

    # poradie strán z prvej obce (na webe je vždy rovnaké)
    party_order = rows[0].get("_party_order", [])

    headers = base_fields + party_order

    cleaned_rows = []
    for row in rows:
        clean_row = {key: row.get(key, 0) for key in headers}
        cleaned_rows.append(clean_row)

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        writer.writerows(cleaned_rows)


def main() -> None:
    if len(sys.argv) != 3:
        print("Použitie: python main.py <URL> <vystup.csv>")
        sys.exit(1)

    url, output_file = sys.argv[1], sys.argv[2]

    results = []
    municipalities = get_municipalities(url)

    for muni in municipalities:
        row = {
            "code": muni["code"],
            "location": muni["location"]
        }
        row.update(parse_results(muni["url"]))
        results.append(row)

    save_csv(output_file, results)
    print(f"Hotovo! Dáta uložené do {output_file}")


if __name__ == "__main__":
    main()
