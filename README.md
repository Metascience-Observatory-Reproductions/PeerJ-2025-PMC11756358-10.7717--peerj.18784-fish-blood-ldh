# Reproducing data in "A comparative evaluation of haematological and biochemical parameters of Nemipterus randalli and Pagellus erythrinus species living in Gökova Bay, Türkiye" with a random number generator

**Summary**

- In the paper's raw-data file (Data S1, `Raw Data.sav`), the serum LDH values of *P. erythrinus*
  winter fish 12–25 (PW12–PW25) are, except PW19, NumPy's legacy normal draws 11–24 after
  `np.random.seed(42)`, as `round(450.34364 + 178.95525 z, 4)`: 13 of 13 cells, at all 4 stored
  decimals.
- The summer LDH of the same fish (PS12–PS25) is `(19 × PW − 12.6) / 15` of those values, as
  stored (10 significant digits): 13 more cells, 26 of 26 in all. The fish number equals the draw
  number plus one.
- The paper presents these as serum enzyme measurements: "alkaline phosphatase (ALP) and lactate
  dehydrogenase (LDH) were measured" (Haematological and biochemical analysis). Table 3's LDH
  means and SDs are computed from them. No simulation is mentioned.
- Beyond the generator: in this file, 3 *P. erythrinus* and 8 *N. randalli* biochemical columns of
  one season are an exact linear function of the other season's column, fish by fish
  (`python checks.py`).

**Paper.** Rifat Tezel, Ümit Acar, Sercan Yapıcı. "A comparative evaluation of haematological and
biochemical parameters of Nemipterus randalli and Pagellus erythrinus species living in Gökova
Bay, Türkiye." *PeerJ* 2025; 13: e18784.
[doi:10.7717/peerj.18784](https://doi.org/10.7717/peerj.18784) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC11756358).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article at <https://doi.org/10.7717/peerj.18784> and
   download **Data S1**, "Results of blood parameters", from its Supplemental Information (in
   Europe PMC and PMC it is `peerj-13-18784-s001.zip`, which holds `Raw Data.sav`). Open
   `Raw Data.sav` in SPSS, PSPP or R (`haven::read_sav`). The values are in the variable `LDH`
   (the last column), cases 12–25 (`FishCode` PS12–PS25) and cases 62–75 (PW12–PW25). SPSS
   displays them with 2 decimals (format F8.2); the file stores more digits, and the comparison
   uses the stored values (widen the column's decimals to see them). `raw_data.csv` in this
   repository is a transcription of every case and variable of the file, with the stored digits,
   so you can check it against the original.
2. **Get the code.**

   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/PeerJ-2025-PMC11756358-10.7717--peerj.18784-fish-blood-ldh.git
   cd PeerJ-2025-PMC11756358-10.7717--peerj.18784-fish-blood-ldh
   ```
3. **Install.** Python 3, then:

   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (what `np.random.seed` sets), whose stream has not
   changed between NumPy versions.
4. **Run the replay.**

   ```
   python replay.py
   ```
   It prints:

   ```
   NumPy RandomState(42).standard_normal(25), draws 11-24 -> LDH of fish 12-25
   PW (winter), round(450.34364 + 178.95525 z, 4):   14 cells listed
   PS (summer), (19 PW - 12.6) / 15 to 10 digits:  14 cells listed
   PW19: published 287.844, generated 287.848 (not counted)
   PS19: published 363.7624, generated 363.7674667 (not counted)
   26 of 26 LDH cells reproduced at their stored precision
   ```
   Success is the last line `26 of 26 ...` and exit status 0. It writes `compare.csv` with the
   published value, the generated value and their difference for all 28 listed cells.
5. **Check it by hand, without this repository's code.** In a plain Python session with NumPy:

   ```python
   import numpy as np
   z = np.random.RandomState(42).standard_normal(25)      # seed 42, draws 0-24
   for k in (12, 13, 14, 25):                              # fish 12, 13, 14 and 25
       pw = round(450.34364 + 178.95525 * z[k - 1], 4)     # winter LDH
       ps = (19 * pw - 12.6) / 15                          # summer LDH
       print(f"fish {k}: PW {pw:.4f}  PS {ps:.10g}")
   ```
   Output:

   ```
   fish 12: PW 366.9989  PS 464.0252733
   fish 13: PW 493.6441  PS 624.4425267
   fish 14: PW 107.9521  PS 135.8993267
   fish 25: PW 352.9235  PS 446.1964333
   ```
   These equal `Raw Data.sav`, variable `LDH`: case 62 (PW12) 366.9989 and case 12 (PS12)
   464.0252733; case 63 (PW13) 493.6441 and case 13 (PS13) 624.4425267; case 64 (PW14) 107.9521
   and case 14 (PS14) 135.8993267; case 75 (PW25) 352.9235 and case 25 (PS25) 446.1964333.

## Dataset

Data S1 is captioned "Results of blood parameters". The Data Availability statement says "The raw
data is available in the Supplemental File." The file has 100 cases, 25 per group: `PS`, `NS`,
`PW` and `NW` (*P. erythrinus* or *N. randalli*, summer or winter; the group means equal Table 2
and Table 3 under these labels, `checks.py` observation 1), with haematological and biochemical
variables per fish.

The Methods say "A total of 100 fish, 50 N. randalli (body weight 75.57 ± 7.89 g) and 50 P.
erythrinus (body weight 69.38 ± 8.03 g), were collected from ten different stations in Gökova Bay"
and that "Blood biochemical parameters were analyzed via using commercial test kits (Bioanalytic
Diagnostic Industry, Co.)". "Additionally, enzyme activities included aspartate aminotransferase
(AST), alanine aminotransferase (ALT), alkaline phosphatase (ALP) and lactate dehydrogenase (LDH)
were measured. All measurements were conducted using a Shimadzu spectrophotometer (PG
Instruments, UK)." "All data were analyzed by using the software SPSS version 22." Table 3 reports
LDH (U/L) as "496,1 ± 227,0" (*P. erythrinus*, summer) and "392,3 ± 179,2" (winter). The
Results say "the highest LDH value was obtained from N. randalli in the summer sampling".

## Finding

```python
import numpy as np

np.random.seed(42)                          # seed 42
z = np.random.standard_normal(25)           # one normal draw per fish, fish 1-25 (draws 0-24)

# P. erythrinus, winter (PW): LDH of fish 12-25 from draws 11-24, rounded to 4 decimals
ldh_pw = {}
for fish in range(12, 26):
    ldh_pw[fish] = round(450.34364 + 178.95525 * z[fish - 1], 4)

# P. erythrinus, summer (PS): LDH of the same fish, computed from the rounded winter value
ldh_ps = {}
for fish in range(12, 26):
    ldh_ps[fish] = (19 * ldh_pw[fish] - 12.6) / 15

for fish in range(12, 26):
    print(f"PW{fish} {ldh_pw[fish]:.4f}   PS{fish} {ldh_ps[fish]:.10g}")
```

- **Distribution.** Normal, mean 450.34364 and SD 178.95525 for the winter values; values from
  107.95 to 712.63. The constants are the roundest pair that reproduces all 13 four-decimal values;
  every pair that does lies within a = 450.343632–450.343642, b = 178.955239–178.955257
  (observation 2). They are not round numbers (see *Not explained*).
- **Stream positions.** Draws 11–24 of one seed-42 stream, in fish order: fish *k* takes draw
  *k* − 1. Draws 0–10 would belong to fish 1–11, whose values are not on the line (correlation
  +0.439 with those draws).
- **Derived column.** The summer value is `(19 × PW − 12.6) / 15` = 19/15 × PW − 0.84, computed
  from the *rounded* winter value; from the unrounded draws it misses the stored digits. The same
  rule links summer and winter for all 25 fish of *P. erythrinus* in LDH, AST and ALT (observation
  3).
- **PW19 / PS19.** The winter value of fish 19 (287.844) differs from the generated 287.8480 by
  −0.0040; its summer value 363.7624 is the same rule applied to the published 287.844.
- The paper does not say that any value was simulated.

"How to reproduce" above runs and checks this program.

## Published vs generated values

Variable `LDH` of `Raw Data.sav`. Generated values are rounded as stored (PW: 4 decimals; PS: 10
significant digits); `compare.csv` has the unrounded values and the differences.

| Fish | Draw | PW published | PW generated | PS published | PS generated |
|---|---|---|---|---|---|
| 12 | 11 | 366.9989 | 366.9989 | 464.0252733 | 464.0252733 |
| 13 | 12 | 493.6441 | 493.6441 | 624.4425267 | 624.4425267 |
| 14 | 13 | 107.9521 | 107.9521 | 135.8993267 | 135.8993267 |
| 15 | 14 | 141.6605 | 141.6605 | 178.5966333 | 178.5966333 |
| 16 | 15 | 349.7193 | 349.7193 | 442.13778 | 442.13778 |
| 17 | 16 | 269.0922 | 269.0922 | 340.01012 | 340.01012 |
| 18 | 17 | 506.5798 | 506.5798 | 640.8277467 | 640.8277467 |
| 19 (not reproduced) | 18 | 287.844 | 287.8480 | 363.7624 | 363.7674667 |
| 20 | 19 | 197.6045 | 197.6045 | 249.4590333 | 249.4590333 |
| 21 | 20 | 712.6292 | 712.6292 | 901.8236533 | 901.8236533 |
| 22 | 21 | 409.9398 | 409.9398 | 518.41708 | 518.41708 |
| 23 | 22 | 462.4282 | 462.4282 | 584.9023867 | 584.9023867 |
| 24 | 23 | 195.3775 | 195.3775 | 246.6381667 | 246.6381667 |
| 25 | 24 | 352.9235 | 352.9235 | 446.1964333 | 446.1964333 |

## Supporting observations (`python checks.py`)

1. **Tables 2 and 3 are computed from this file, including the reproduced cells.** 53 of the 56
   printed mean ± SD pairs equal the file's 25-fish statistics at the printed decimals, and all 56
   do if the statistics are first rounded to 2 decimals. The one-way ANOVA p-values over the four
   groups equal all 14 printed in the tables (for example CHOL 0.635, AST 0.067, ALP 0.010). The
   *P. erythrinus* LDH entries 496.1 ± 227.0 and 392.3 ± 179.2 include the 13 + 13 reproduced fish.
2. **The line fits to the last stored digit.** A least-squares line through the 13 winter values
   has largest residual 6.1e-05 on values spanning 108.0–712.6. Fish 12–25 are stored with 4
   decimals (PW19 with 3); fish 1–11 with 6 or 7.
3. ***P. erythrinus*: summer = 19/15 × winter − 0.84, fish by fish.** This holds for all 25 fish in
   ALT, AST and LDH, to the stored 10 significant digits (within one unit of the last digit for 3
   LDH fish). In Hct, Hb and RBC, summer − winter is one constant for 18, 19 and 18 of 25 fish
   (4.510665, 3.6874 and 2.260464).
4. ***N. randalli*: summer = a × winter + b, fish by fish, in all 8 biochemical columns.** For
   example LDH: NS = 48/29 × NW + 36.97; TP: 5/4 × NW − 0.652; CHOL: 21/20 × NW + 0.49 (all 25
   fish each). No such rule was found for Hct, Hb or RBC.
5. **Consequence for the tables.** Where one season is a × the other + b, the summer SD is exactly
   a × the winter SD: for *P. erythrinus* LDH, 227.03 / 179.23 = 1.266667 = 19/15.

## Figure

Figure 2 is a multidimensional-scaling plot computed from z-scores of all blood parameters
together; it does not plot the LDH values on an axis, so there is no figure overlay.

## Not explained

- **PW19 and PS19.** The published winter value 287.844 is 0.0040 below the generated 287.8480;
  the summer value follows from the published one. Why this one fish differs is not known.
- **The constants 450.34364 and 178.95525** are not round. They may come from a further step, for
  example rescaling to a target mean and SD, that this repository does not identify.
- **Fish 1–11** of the PW and PS LDH columns, and every other column of the file, are not
  reproduced by any generator searched. `screen/` holds `rngdetect screen` (CPU, ordered, sorted
  and trend matching) of the file's 56 group-columns, 25 fish each: against the main index it
  finds only the PS and PW LDH blocks above; against the SPSS index, nothing.
- **The linear season-to-season rules** (observations 3 and 4) are not generator output; where
  their source values come from is not known.

## Open checks

- Search for an earlier version (thesis or conference abstract by the same authors) with these
  fish data.
- Whether laboratory records (absorbance readings or analyser printouts) exist for fish 12–25 is
  not known.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- The screen matched the summer column (PS) and fitted it directly as `569.595 + 226.677 z`, so
  the replay kit below reproduces only 1 of its 13 values at the stored digits; the others miss by
  up to about 5e-5. The PS values are a linear function of the 4-decimal winter values, so they
  carry the winter rounding (scaled by 19/15). Computed through the rounded winter values, as in
  `replay.py`, all 13 are reproduced.
- `np.random.seed(42)` followed by `np.random.standard_normal` (or `np.random.normal(loc, scale)`,
  which is `loc + scale × z`) uses the legacy polar method; draws 11–24 are the 12th to 25th
  values of the stream.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | , column 'LDH' | `np.random.seed(42)`, then `np.random.normal(569.5952812234432, 226.6766498643956, 25)` | — | 11–24 | 1 of 13 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this file |
| `raw_data.csv` | `Raw Data.sav` (Data S1), all 100 cases and 16 variables, stored digits |
| `tables_2_3.csv` | Tables 2 and 3 of the article, transcribed (decimal commas as printed) |
| `replay.py` | regenerates the 26 LDH cells with NumPy, writes `compare.csv`, exits non-zero on a mismatch |
| `compare.csv` | published, generated and difference for the 28 listed cells |
| `checks.py` | observations 1–5: table statistics, ANOVA, season-to-season rules |
| `screen/` | `rngdetect screen` output for the file's 56 group-columns |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "This study has been granted by the Çanakkale Onsekiz Mart University Research Projects Coordination Office through Project Grant Number: (FHD-2023-4278). The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript."
