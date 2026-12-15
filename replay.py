"""Regenerate the LDH values of Data S1 (Raw Data.sav) with NumPy's legacy generator, seed 42,
and compare them with the published file, transcribed in raw_data.csv.

Recipe:
  z  = np.random.RandomState(42).standard_normal(25)          # draws 0-24
  PW fish 12-25 (P. erythrinus, winter):  round(450.34364 + 178.95525 * z[11:25], 4)
  PS fish 12-25 (P. erythrinus, summer):  (19 * PW - 12.6) / 15, from the rounded PW values,
                                           stored in the file to 10 significant digits

Fish 19 of each block (PW19, PS19) is not reproduced; it is reported but not counted.
Writes compare.csv and exits non-zero unless every counted cell equals the published value.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
A, B = 450.34364, 178.95525      # roundest constants that reproduce the 4-decimal PW values
SKIP = {19}                      # fish 19: not reproduced (see README, "Not explained")


def sig10(x):
    """The value as stored in the .sav file: 10 significant digits."""
    return float(f"{x:.10g}")


rows = {r["FishCode"]: r for r in csv.DictReader(open(HERE / "raw_data.csv", encoding="utf-8"))}

z = np.random.RandomState(42).standard_normal(25)     # one seed, draws 0-24 in order
out, ok, n, missed = [], 0, 0, []
for k in range(12, 26):                                # fish 12-25 use draws 11-24
    pos = k - 1
    g_pw = A + B * z[pos]                              # generated, before rounding
    pw = round(g_pw, 4)                                # PW, as published (4 decimals)
    g_ps = (19 * pw - 12.6) / 15                       # PS, derived from the rounded PW value
    for code, gen, printed in ((f"PW{k}", g_pw, pw), (f"PS{k}", g_ps, sig10(g_ps))):
        r = rows[code]
        pub = float(r["LDH"])
        d = pub - gen
        out.append({"sav_row": r["sav_row"], "group": r["Group"], "fish": code, "stream_position": pos,
                    "LDH_published": r["LDH"], "LDH_generated": repr(float(gen)),
                    "LDH_diff": "0" if d == 0 else f"{d:.2e}"})
        if k in SKIP:
            missed.append(f"{code}: published {r['LDH']}, generated {printed!r} (not counted)")
            continue
        n += 1
        ok += pub == printed

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print("NumPy RandomState(42).standard_normal(25), draws 11-24 -> LDH of fish 12-25")
print(f"PW (winter), round(450.34364 + 178.95525 z, 4):   "
      f"{sum(1 for o in out if o['group'] == 'PW')} cells listed")
print(f"PS (summer), (19 PW - 12.6) / 15 to 10 digits:  "
      f"{sum(1 for o in out if o['group'] == 'PS')} cells listed")
for m in missed:
    print(m)
print(f"{ok} of {n} LDH cells reproduced at their stored precision")
sys.exit(0 if ok == n else 1)
