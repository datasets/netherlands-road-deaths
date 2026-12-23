"""Build data/*.csv from CBS table 71936ned in archive/.
    python3 scripts/build.py        (standard library only)

by-traveller.csv  deaths by year and type of traveller, with men, women and the share of all deaths
by-age.csv        deaths by year, type of traveller and age group
detail.csv        deaths by year, type of traveller, age group and sex, without totals, so rows can be added up

Stops if CBS's codes or labels change, a year is missing, a combination is missing or repeats, a figure is
blank, or the parts don't add up to CBS's own totals.
"""
import csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIRST = 1996
TRAVELLERS = {"T001568": ("Totaal wijze van deelname", "All road users"), "A048749": ("Fiets", "Cyclists"),
              "A048753": ("Personenauto", "People in cars"), "A048748": ("Voetganger", "Pedestrians"),
              "A048751": ("Gemotoriseerd invalidenvoertuig ...", "Mobility scooter users"), "A048752": ("Motorfiets", "Motorcyclists"),
              "A048750": ("Brom- en snorfiets en brommobiel", "Moped riders"), "A048754": ("Bestelauto, vrachtwagen", "People in vans and lorries"),
              "A048755": ("Wijze van deelname; overig", "Other"), "A048756": ("Wijze van deelname; onbekend", "Unknown")}
AGES = {"10000": ("Totaal alle leeftijden", "All ages"), "41100": ("Jonger dan 15 jaar", "Under 15"), "70400": ("15 tot 20 jaar", "15-19"),
        "60300": ("20 tot 30 jaar", "20-29"), "60400": ("30 tot 40 jaar", "30-39"), "60500": ("40 tot 50 jaar", "40-49"),
        "60600": ("50 tot 60 jaar", "50-59"), "60700": ("60 tot 70 jaar", "60-69"), "60800": ("70 tot 80 jaar", "70-79"),
        "21700": ("80 jaar of ouder", "80 and over")}
SEXES = {"T001038": ("Totaal mannen en vrouwen", "All"), "3000": ("Mannen", "Men"), "4000": ("Vrouwen", "Women")}
STATUS = {"Definitief": "final", "Voorlopig": "provisional", "NaderVoorlopig": "revised provisional"}
ALL_T, ALL_A, ALL_S = "T001568", "10000", "T001038"


def stop(msg):
    raise SystemExit(f"build: {msg}")


labels = json.loads((ROOT / "archive" / "labels.json").read_text(encoding="utf-8"))
for dim, ours in (("WijzeVanDeelname", TRAVELLERS), ("Leeftijd", AGES), ("Geslacht", SEXES)):
    theirs = {v["Key"].strip(): v["Title"].strip() for v in labels[dim]}
    if theirs != {k: v[0] for k, v in ours.items()}:
        stop(f"{dim}: codes or labels changed: {theirs}")
status = {}
for p in labels["Perioden"]:
    if p["Key"] != p["Title"] + "JJ00" or p["Status"] not in STATUS:
        stop(f"unexpected period {p}")
    status[int(p["Title"])] = STATUS[p["Status"]]
years = sorted(status)
if years != list(range(FIRST, years[-1] + 1)) or years[-1] < 2025:
    stop(f"years missing: {years}")

v = {}
for r in json.loads((ROOT / "archive" / "deaths.json").read_text(encoding="utf-8")):
    if set(r) != {"ID", "Geslacht", "Leeftijd", "WijzeVanDeelname", "Perioden", "Verkeersdoden_1"}:
        stop(f"columns changed: {r}")
    k = (int(r["Perioden"][:4]), r["WijzeVanDeelname"].strip(), r["Leeftijd"].strip(), r["Geslacht"].strip())
    n = r["Verkeersdoden_1"]
    if k in v:
        stop(f"repeated key {k}")
    if not isinstance(n, int) or n < 0:
        stop(f"blank or impossible figure: {r}")
    v[k] = n
if len(v) != len(years) * len(TRAVELLERS) * len(AGES) * len(SEXES):
    stop(f"{len(v)} figures, combinations missing")

parts_t, parts_a, parts_s = ([k for k in d if k != total] for d, total in ((TRAVELLERS, ALL_T), (AGES, ALL_A), (SEXES, ALL_S)))
for (y, t, a, s), n in v.items():
    for total, parts, i in ((ALL_T, parts_t, 1), (ALL_A, parts_a, 2), (ALL_S, parts_s, 3)):
        k = (y, t, a, s)
        if k[i] == total and sum(v[k[:i] + (p,) + k[i + 1:]] for p in parts) != n:
            stop(f"parts don't add up to the total for {k}")


def write(name, header, rows):
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"data/{name}: {len(rows)} rows")


write("by-traveller.csv", ["year", "traveller", "deaths", "men", "women", "share_pct", "status"],
      [[y, TRAVELLERS[t][1], v[y, t, ALL_A, ALL_S], v[y, t, ALL_A, "3000"], v[y, t, ALL_A, "4000"],
        f"{100 * v[y, t, ALL_A, ALL_S] / v[y, ALL_T, ALL_A, ALL_S]:.1f}", status[y]] for y in years for t in TRAVELLERS])
write("by-age.csv", ["year", "traveller", "age", "deaths"],
      [[y, TRAVELLERS[t][1], AGES[a][1], v[y, t, a, ALL_S]] for y in years for t in TRAVELLERS for a in parts_a])
write("detail.csv", ["year", "traveller", "age", "sex", "deaths"],
      [[y, TRAVELLERS[t][1], AGES[a][1], SEXES[s][1], v[y, t, a, s]] for y in years for t in parts_t for a in parts_a for s in parts_s])
print(f"{years[0]}-{years[-1]}; {v[years[-1], ALL_T, ALL_A, ALL_S]} deaths in {years[-1]} ({status[years[-1]]}); every total matches its parts")
