# Screen of the file's group-columns

`group_columns.csv` holds every numeric variable of `Raw Data.sav`, split by group (PS, NS, PW, NW;
25 fish each): 56 columns with the stored digits. It was screened with `rngdetect screen` 0.6.1 on
the CPU (ordered, sorted and trend matching; not `--deep`):

- `screen_main_index.json`: main index (NumPy, Python, R, Stata, MATLAB-equivalent streams). Two
  hits, both NumPy legacy normal, seed 42, draws 11-24: `LDH_PS` and `LDH_PW`, rows 12-25.
- `screen_spss_index.json`: SPSS generators index. No hits.

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
