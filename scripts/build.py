"""Build daily and yearly temperatures at the Hong Kong Observatory since 1884 from the Observatory's open data API.

Writes data/daily.csv (low, mean and high for each day) and data/yearly.csv (hot nights, very hot days, extremely hot
days, cold days, yearly mean, highest and lowest temperature for each complete calendar year; 1940-46 are blank).
Standard library only. Run: python3 scripts/build.py   (add --save-raw to keep the source files in archive/)
"""
import calendar
import csv
import datetime as dt
import io
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://data.weather.gov.hk/weatherAPI/opendata/opendata.php?dataType={}&station=HKO&rformat=csv"
UA = "DataHub (+https://datahub.io)"
SERIES = [("min_temp_c", "CLMMINT", "Daily Minimum Temperature"),
          ("mean_temp_c", "CLMTEMP", "Daily Mean Temperature"),
          ("max_temp_c", "CLMMAXT", "Daily Maximum Temperature")]
WAR_GAP = range(1940, 1947)  # the Observatory has no data for the war years


def fetch(code):
    for attempt in range(5):  # retry a dropped connection, never a refusal
        try:
            req = urllib.request.Request(API.format(code), headers={"User-Agent": UA})
            return urllib.request.urlopen(req, timeout=120).read()
        except urllib.error.HTTPError:
            raise
        except OSError:
            if attempt == 4:
                raise
            time.sleep(10 * (attempt + 1))


def parse(raw, title):
    rows = list(csv.reader(io.StringIO(raw.decode("utf-8-sig"))))
    assert rows[1][0] == f"{title} (°C) at the Hong Kong Observatory", rows[1]
    assert [c.split("/")[-1] for c in rows[2]] == ["Year", "Month", "Day", "Value", "data Completeness"], rows[2]
    legend = {r[0].split(" ")[0] for r in rows if len(r) == 1 and "/" in r[0]}
    assert {"***", "#", "C"} <= legend, legend
    out = {}
    for r in rows[3:]:
        if len(r) != 5:
            continue
        y, m, d, value, flag = int(r[0]), int(r[1]), int(r[2]), r[3], r[4]
        if value == "***":  # unavailable; the source also lists 29 February 1900, a date that never existed
            continue
        assert flag == "C", f"day not marked complete, decide how to treat it: {r}"
        day = dt.date(y, m, d)
        assert day not in out, f"repeated day {day}"
        assert -5 < float(value) < 45, r
        out[day] = value
    return out


def main():
    data = {}
    for col, code, title in SERIES:
        raw = fetch(code)
        if "--save-raw" in sys.argv:
            (ROOT / "archive" / f"{code}_HKO.csv").write_bytes(raw)
        data[col] = parse(raw, title)
    low, mean, high = (data[c] for c, _, _ in SERIES)
    days = sorted(low)
    assert set(low) == set(high) and set(mean) <= set(low), "days differ between files"
    assert days[0] == dt.date(1884, 1, 1) and len(days) >= 49642, (days[0], len(days))
    gap = {days[0] + dt.timedelta(n) for n in range((days[-1] - days[0]).days + 1)} - set(days)
    assert {d.year for d in gap} == set(WAR_GAP) and len(gap) == 2557, "a day is missing outside 1940-46"
    for d in days:
        assert float(low[d]) <= float(high[d]), d
        assert d not in mean or float(low[d]) <= float(mean[d]) <= float(high[d]), d

    with open(ROOT / "data" / "daily.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["date", *(c for c, _, _ in SERIES)])
        w.writerows([d.isoformat(), low[d], mean.get(d, ""), high[d]] for d in days)

    yearly = []
    for y in range(1884, days[-1].year + 1):
        if y in WAR_GAP:
            yearly.append([y] + [""] * 7)
            continue
        ds = [d for d in days if d.year == y]
        if len(ds) < 365 + calendar.isleap(y):  # the current year joins once all its days are in
            assert y == days[-1].year, y
            continue
        lo, hi = [float(low[d]) for d in ds], [float(high[d]) for d in ds]
        # The Observatory's yearly mean is the average of the 12 monthly means, not of the days
        months = [[float(mean[d]) for d in ds if d.month == m and d in mean] for m in range(1, 13)]
        full = all(len(v) == calendar.monthrange(y, m)[1] for m, v in enumerate(months, 1))
        assert full or y == 1884, f"daily mean missing in {y}"
        yearly.append([y, sum(v >= 28 for v in lo), sum(v >= 33 for v in hi), sum(v >= 35 for v in hi),
                       sum(v <= 12 for v in lo), f"{sum(sum(v) / len(v) for v in months) / 12:.1f}" if full else "",
                       max(hi), min(lo)])
    assert yearly[0][0] == 1884 and len(yearly) >= 142, len(yearly)
    with open(ROOT / "data" / "yearly.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "hot_nights", "very_hot_days", "extremely_hot_days", "cold_days", "mean_temp_c",
                    "highest_temp_c", "lowest_temp_c"])
        w.writerows(yearly)
    print(f"{len(days)} days, {days[0]} to {days[-1]}; {len(yearly)} years to {yearly[-1][0]}")


if __name__ == "__main__":
    main()
