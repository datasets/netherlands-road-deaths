"""Download Statistics Netherlands' (CBS) table 71936ned, road deaths by type of traveller, into archive/.
    python3 scripts/fetch.py        (standard library only)

Writes deaths.json (every row, following the pages CBS splits long tables into), labels.json (the Dutch
labels and the status of each year), table.json (CBS's description of the table) and sources.json
(URLs, bytes, sha256, date).
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
FEED = "https://opendata.cbs.nl/ODataFeed/odata/71936ned/"
API = "https://opendata.cbs.nl/ODataApi/odata/71936ned/"
DIMENSIONS = ["WijzeVanDeelname", "Leeftijd", "Geslacht", "Perioden"]


def get(url):
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120) as r:
                return r.read().decode("utf-8-sig")
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(5 * attempt)


rows, url = [], FEED + "TypedDataSet?$format=json"
while url:
    page = json.loads(get(url))
    rows += page["value"]
    url = page.get("odata.nextLink")
expected = int(get(FEED + "TypedDataSet/$count"))
if len(rows) != expected:
    raise SystemExit(f"fetch: got {len(rows)} rows, CBS counts {expected}")
labels = {d: json.loads(get(API + d))["value"] for d in DIMENSIONS}
table = json.loads(get(API + "TableInfos"))["value"][0]

ARCHIVE.mkdir(exist_ok=True)
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "modified": table["Modified"], "files": []}
for name, url, body in (("deaths.json", FEED + "TypedDataSet", "[\n" + ",\n".join(json.dumps(r) for r in rows) + "\n]\n"),
                        ("labels.json", API + "{" + ",".join(DIMENSIONS) + "}", json.dumps(labels, indent=1, ensure_ascii=False) + "\n"),
                        ("table.json", API + "TableInfos", json.dumps(table, indent=1, ensure_ascii=False) + "\n")):
    data = body.encode()
    (ARCHIVE / name).write_bytes(data)
    print(f"{name}: {len(data)} bytes")
    meta["files"].append({"name": name, "url": url, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()})
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
print(f"{len(rows)} rows, table last changed {table['Modified']}")
