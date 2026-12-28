"""Build earthquakes_2025.csv, the real earthquake data shared by the ThinkPress books.

Source: ANSS Comprehensive Earthquake Catalog, U.S. Geological Survey
(https://earthquake.usgs.gov/fdsnws/event/1/). USGS-produced data are in the U.S.
public domain; USGS asks for credit ("Credit: U.S. Geological Survey").
Terms: https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits

What is kept: earthquakes of magnitude 4.5 or more in 2025 (UTC) that the USGS
National Earthquake Information Center itself reported (net "us"), so no record comes
from a partner network. Seven of the source's 22 columns are kept.

What is changed: columns are renamed, and "place" is cut to the part after its last
comma (or the whole text when it has none), so no field contains a comma, and the
event titles the source gives some large earthquakes ("Russia Earthquake") are cut to
the place name. Magnitudes
are written with one decimal and depths in kilometers with one decimal. Rows are in
time order, ties broken by id.

USGS revises old records, so a new download can differ. Books use the committed file;
rebuild it only on purpose, and rerun every saved output and answer key that uses it.

Run from the press-commons root (standard library only):
    python3 -I real/earthquakes/make_earthquakes_2025.py
"""
import csv
import io
import urllib.parse
import urllib.request
from pathlib import Path

URL = "https://earthquake.usgs.gov/fdsnws/event/1/query?"
QUERY = {"format": "csv", "starttime": "2025-01-01", "endtime": "2026-01-01",
         "minmagnitude": "4.5", "eventtype": "earthquake", "orderby": "time-asc"}
COLUMNS = ["id", "time", "magnitude", "depth_km", "latitude", "longitude", "region"]


def main():
    with urllib.request.urlopen(URL + urllib.parse.urlencode(QUERY), timeout=120) as response:
        source = list(csv.DictReader(io.StringIO(response.read().decode("utf-8"))))
    rows = []
    for event in source:
        if event["net"] != "us" or event["type"] != "earthquake" or not event["time"].startswith("2025-"):
            continue
        region = event["place"].rsplit(",", 1)[-1].strip() or "Unknown"
        region = region.removeprefix("2025 ").removesuffix(" Earthquake")
        rows.append([event["id"], event["time"], f"{float(event['mag']):.1f}", f"{float(event['depth']):.1f}",
                     f"{float(event['latitude']):.4f}", f"{float(event['longitude']):.4f}", region])
    rows.sort(key=lambda row: (row[1], row[0]))
    assert len({row[0] for row in rows}) == len(rows), "duplicate ids"
    assert all(len(row[1]) == 24 and row[1].endswith("Z") for row in rows), "time format"
    assert not any("," in field or '"' in field for row in rows for field in row), "comma in a field"
    out = Path(__file__).with_name("earthquakes_2025.csv")
    with out.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(COLUMNS)
        writer.writerows(rows)
    print(f"{len(source)} downloaded, {len(rows)} written, {out.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
