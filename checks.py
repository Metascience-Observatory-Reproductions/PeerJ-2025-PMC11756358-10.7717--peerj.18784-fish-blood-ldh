"""Consistency checks on Data S1 (Raw Data.sav, transcribed in raw_data.csv) that need no
generator, except observation 2, which compares with the seed-42 draws. Prints numbered
observations. Needs numpy and scipy.
"""
import csv
import re
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "raw_data.csv", encoding="utf-8")))
GROUPS = ["PS", "PW", "NS", "NW"]


def col(group, var, text=False):
    vals = [r[var] for r in rows if r["Group"] == group]
    return vals if text else np.array([float(v) for v in vals])


def sig10(x):
    return float(f"{float(x):.10g}")


def half_up(x, d):
    return float(Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))


def ulp10(x):
    """One unit in the 10th significant digit of x."""
    return 10.0 ** (np.floor(np.log10(abs(x))) - 9)


# 1. Tables 2 and 3 against the file ------------------------------------------------------
print("1. Tables 2 and 3 recomputed from Data S1 (25 fish per group; mean ± SD, SD with n-1):")
tab = list(csv.DictReader(open(HERE / "tables_2_3.csv", encoding="utf-8")))
agree = agree2 = total = 0
p_lines = []
for t in tab:
    cells = []
    for g in GROUPS:
        m = re.match(r"([\d, ]+)±([\d, ]+)", t[g])
        mean_s, sd_s = (s.replace(" ", "").replace(",", ".") for s in m.groups())
        dm, ds = len(mean_s.split(".")[1]), len(sd_s.split(".")[1])
        x = col(g, t["file_column"])
        ok = round(x.mean(), dm) == float(mean_s) and round(x.std(ddof=1), ds) == float(sd_s)
        # the same, rounded first to 2 decimals and then to the printed decimals (half up)
        ok2 = (half_up(half_up(x.mean(), 2), dm) == float(mean_s)
               and half_up(half_up(x.std(ddof=1), 2), ds) == float(sd_s))
        agree += ok
        agree2 += ok2
        total += 1
        cells.append(f"{g} {x.mean():.{3 if not ok else 2}f}±{x.std(ddof=1):.{3 if not ok else 2}f}"
                     + ('' if ok else ' (table ' + mean_s + '±' + sd_s + ')'))
    f, p = stats.f_oneway(*[col(g, t["file_column"]) for g in GROUPS])
    p_lines.append(f"{t['parameter'].split(' ')[0]} {p:.3f} (table {t['p_value'].replace(',', '.')})")
    print(f"   {t['parameter']:16s} " + "; ".join(cells))
print(f"   {agree} of {total} printed mean ± SD pairs equal the file's, at the printed decimals;"
      f" {agree2} of {total} if the file's statistics are first rounded to 2 decimals (half up).")
print("   One-way ANOVA over the four groups, p: " + ", ".join(p_lines))

# 2. The LDH block and the seed-42 draws -----------------------------------------------
print("\n2. LDH, P. erythrinus winter (PW) fish 12-25 against np.random.RandomState(42) draws 11-24:")
z = np.random.RandomState(42).standard_normal(25)
pw = col("PW", "LDH")
keep = [k for k in range(11, 25) if k != 18]          # fish 12-25 without fish 19
a, b = np.polyfit(z[keep], pw[keep], 1)[::-1]
res = pw[keep] - (a + b * z[keep])
print(f"   least-squares line through the 13 fish other than PW19: {a:.6f} + {b:.6f} z,"
      f" largest |residual| {np.abs(res).max():.1e} (values span {pw[keep].min():.1f}-{pw[keep].max():.1f})")
print(f"   PW19: published {pw[18]!r}, on the line {a + b * z[18]:.4f} (difference {pw[18] - a - b * z[18]:+.4f})")
# every (a, b) with round(a + b z, 4) equal to all 13 stored values: a small polygon
from scipy.optimize import linprog
A_ub = np.r_[np.c_[-np.ones(13), -z[keep]], np.c_[np.ones(13), z[keep]]]
b_ub = np.r_[-(pw[keep] - 0.00005), pw[keep] + 0.00005]
ext = [linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=[(None, None)] * 2).x for c in ([1, 0], [-1, 0], [0, 1], [0, -1])]
print(f"   constants that reproduce all 13 at 4 decimals: a {ext[0][0]:.6f} to {ext[1][0]:.6f},"
      f" b {ext[2][1]:.6f} to {ext[3][1]:.6f}; replay.py uses 450.34364 and 178.95525")
r11 = np.corrcoef(pw[:11], z[:11])[0, 1]
print(f"   fish 1-11 against draws 0-10: correlation {r11:+.3f} (not on the line)")
dec = [len(v.split(".")[1]) if "." in v else 0 for v in col("PW", "LDH", text=True)]
print(f"   decimals stored: fish 1-11 {dec[:11]}; fish 12-25 {dec[11:]}")

# 3. P. erythrinus: summer columns computed from winter columns ---------------------------
print("\n3. P. erythrinus: summer (PS) values computed fish by fish from winter (PW) values:")
for var in ("ALT", "AST", "LDH"):
    w, s = col("PW", var, text=True), col("PS", var)
    pred = [float(Fraction(19, 15) * Fraction(v) - Fraction("0.84")) for v in w]
    exact = sum(sig10(p) == q for p, q in zip(pred, s))
    near = sum(abs(p - q) <= ulp10(q) * 1.0001 for p, q in zip(pred, s))
    print(f"   {var}: PS = 19/15 x PW - 0.84 for {exact} of 25 fish at the stored 10 significant digits"
          f" ({near} of 25 within one unit of the 10th digit)")
print("   PS19 LDH = 19/15 x 287.844 - 0.84 = "
      f"{float(Fraction(19, 15) * Fraction('287.844') - Fraction('0.84')):.10g}"
      f" (published {col('PS', 'LDH')[18]!r}): PS19 follows the published PW19, not the generated one.")
for var in ("HCT", "HB", "RBC"):
    d = np.round(col("PS", var) - col("PW", var), 6)
    vals, counts = np.unique(d, return_counts=True)
    top = counts.argmax()
    print(f"   {var}: PS - PW = {vals[top]!r} for {counts[top]} of 25 fish")

# 4. N. randalli: summer columns computed from winter columns -----------------------------
print("\n4. N. randalli: summer (NS) values computed fish by fish from winter (NW) values:")
RULES = {"TPROT": ("5/4", "-0.652"), "Glu": ("13/11", "0.3"), "Trig": ("9/7", "0.78"),
         "Chol": ("21/20", "0.49"), "ALP": ("19/20", "0.96"), "ALT": ("23/31", "1.1"),
         "AST": ("31/25", "-3.6952"), "LDH": ("48/29", "36.97")}
for var, (sl, ic) in RULES.items():
    w, s = col("NW", var, text=True), col("NS", var)
    pred = [float(Fraction(sl) * Fraction(v) + Fraction(ic)) for v in w]
    exact = sum(abs(p - q) <= ulp10(q) * 1.0001 for p, q in zip(pred, s))
    print(f"   {var}: NS = {sl} x NW {'+' if ic[0] != '-' else '-'} {ic.lstrip('-')} for {exact} of 25 fish"
          " (to the stored 10 significant digits, within one unit of the last)")
for var in ("HCT", "HB", "RBC"):
    print(f"   {var}: correlation NS vs NW {np.corrcoef(col('NS', var), col('NW', var))[0, 1]:+.3f}; no fish-by-fish rule found")

# 5. What the copies do to Table 3 --------------------------------------------------------
print("\n5. Consequence for Table 3: a column computed as s x other + c has SD = s x the other's SD.")
for var, g1, g2, s in (("LDH", "PS", "PW", 19 / 15), ("AST", "PS", "PW", 19 / 15), ("ALT", "PS", "PW", 19 / 15),
                       ("LDH", "NS", "NW", 48 / 29)):
    r = col(g1, var).std(ddof=1) / col(g2, var).std(ddof=1)
    print(f"   {var}: SD {g1} / SD {g2} = {r:.6f}; slope {s:.6f}")
