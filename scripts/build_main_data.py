#!/usr/bin/env python3
"""Bangun dashboard/main_data.csv dari data/hour.csv + data/day.csv (issue #7).

Gabung per dteday: kolom jam bersufiks _hourly (kecuali dteday/hr),
kolom harian bersufiks _daily. Nilai dipertahankan sebagai teks sumber
agar hasil identik byte-per-byte kecuali format float sumber.
Pakai: python3 scripts/build_main_data.py [--check]
"""
import csv, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]

def build():
    with open(ROOT/"data/day.csv", newline="", encoding="utf-8") as f:
        daily = {r["dteday"]: r for r in csv.DictReader(f)}
    with open(ROOT/"data/hour.csv", newline="", encoding="utf-8") as f:
        hourly = list(csv.DictReader(f)); hcols = list(hourly[0])
    dcols = [c for c in next(iter(daily.values())) if c != "dteday"]
    out_cols = [(c if c in ("dteday", "hr") else c+"_hourly") for c in hcols] + [c+"_daily" for c in dcols]
    rows = []
    for h in hourly:
        d = daily[h["dteday"]]
        row = {c if c in ("dteday","hr") else c+"_hourly": h[c] for c in hcols}
        row.update({c+"_daily": d[c] for c in dcols})
        rows.append(row)
    return out_cols, rows

def main():
    cols, rows = build()
    target = ROOT/"dashboard/main_data.csv"
    if "--check" in sys.argv:
        with open(target, newline="", encoding="utf-8") as f:
            existing = list(csv.DictReader(f))
        assert len(existing) == len(rows), (len(existing), len(rows))
        diff = sum(1 for a,b in zip(existing,rows) for c in cols if c!="dteday" and float(a[c]) != float(b[c]))
        assert diff == 0, f"{diff} sel beda nilai"
        print(f"check ok: {len(rows)} baris, {len(cols)} kolom, 0 sel beda nilai")
        return
    with open(target, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
    print(f"tertulis {target}: {len(rows)} baris")

if __name__ == "__main__":
    main()
