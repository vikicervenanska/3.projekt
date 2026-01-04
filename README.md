# Elections Scraper – Parlamentné voľby 2017 (ČR)

## Úvod

Tento projekt je jednoduchý **Python scraper**, ktorý sťahuje a spracováva
výsledky parlamentných volieb v Českej republike z roku 2017
z oficiálnej stránky **volby.cz**.

Skript je určený na študijné účely a demonštruje:
- prácu s HTTP požiadavkami,
- parsovanie HTML pomocou BeautifulSoup,
- spracovanie dát do štruktúrovanej podoby,
- ukladanie výsledkov do CSV súboru.

Projekt je implementovaný **v jednom súbore `main.py`** podľa zadania.

---

## Ako projekt funguje

Program pracuje v niekoľkých krokoch:

1. Používateľ zadá **URL územného celku (okresu)** z webu volby.cz.
2. Skript z hlavnej tabuľky vyhľadá **všetky obce** v danom okrese.
3. Pre každú obec otvorí **detail výsledkov pomocou odkazu „X – Výběr okrsku“**.
4. Z detailnej stránky obce získa:
   - počet **voličov v zozname**,
   - počet **vydaných obálok**,
   - počet **platných hlasov**,
   - hlasy pre **jednotlivé politické strany**.
5. Výsledky uloží do **CSV súboru**, kde každý riadok reprezentuje jednu obec.

---

## Požiadavky

- Python **3.8 alebo novší**
- Knižnice tretích strán uvedené v `requirements.txt`

> Virtuálne prostredie **nie je súčasťou projektu**.
> Každý používateľ si ho vytvára samostatne podľa vlastných preferencií.

---

## Inštalácia knižníc

Po naklonovaní repozitára a aktivovaní vlastného virtuálneho prostredia
nainštalujte potrebné knižnice príkazom:

```bash
pip install -r requirements.txt
```

---

## Spustenie programu

Program sa spúšťa z príkazového riadku a očakáva **dva argumenty**:

1. URL územného celku (okresu)
2. názov výstupného CSV súboru

### Všeobecná syntax

```bash
python main.py <URL> <vystup.csv>
```

Ak argumenty nie sú zadané správne, program sa ukončí s chybovým hlásením.

---

## Ukážka použitia

### Okres Příbram

```bash
python main.py "https://www.volby.cz/pls/ps2017nss/ps32?xjazyk=CZ&xkraj=2&xnumnuts=2111" vysledky_pribram.csv
```

Po úspešnom spustení sa v priečinku projektu vytvorí súbor:

```
vysledky_pribram.csv
```

---

## Výstupný CSV súbor

Každý riadok CSV reprezentuje **jednu obec**.

Povinné stĺpce:
- `code` – kód obce
- `location` – názov obce
- `registered` – voliči v zozname
- `envelopes` – vydané obálky
- `valid` – platné hlasy

Nasledujú stĺpce s hlasmi pre jednotlivé politické strany
(v rovnakom poradí, ako sú zobrazené na webe).

---

## Štruktúra projektu

```
.
├── main.py
├── requirements.txt
├── README.md
└── vysledky_pribram.csv
```

---

## Poznámky

- Projekt pracuje výhradne s verejne dostupnými dátami z **volby.cz**.
- Varovanie týkajúce sa OpenSSL na macOS nemá vplyv na funkčnosť programu.
- Kód je navrhnutý tak, aby bol čitateľný a zrozumiteľný pre začiatočníkov.

---

## Autor

Projekt bol vytvorený ako študijné zadanie v rámci kurzu Python.
