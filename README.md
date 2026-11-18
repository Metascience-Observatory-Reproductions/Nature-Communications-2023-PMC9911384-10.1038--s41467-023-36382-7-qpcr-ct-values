# Reproducing data in "Light prevents pathogen-induced aqueous microenvironments via potentiation of salicylic acid signaling" with a random number generator

**Summary**
- 186 RT-qPCR Ct cells on two sheets of the paper's Source Data File ("Supplementary Figure 4" and "Supplementary Figure 5") equal, at their printed precision (up to 5 decimals), values of R's `set.seed(123); runif(270)`, scaled as `runif(27, min, max)`.
- 157 of 162 reference-gene (ACT2) cells and 29 target-gene cells (NCED3, RD29A, ICS1) are reproduced. The ten blocks of 27 draws follow one another from draw 0 to draw 269 across both sheets.
- Another 104 cells (102 target-gene, 2 ACT2) differ from the generated value, or agree with a draw at an unrecovered minimum, only in their leading digits: the last three decimals agree. They are not counted.
- The paper describes these values as Cq values from RT-qPCR runs "tabulated in the Source Data File". It does not say they were simulated.

## Paper

Lajeunesse G., Roussin-Léveillée C., Boutin S., Fortin É., Laforest-Lapointe I., Moffett P. "Light prevents pathogen-induced aqueous microenvironments via potentiation of salicylic acid signaling." *Nature Communications* 2023; 14: 713.
[doi:10.1038/s41467-023-36382-7](https://doi.org/10.1038/s41467-023-36382-7) · [Europe PMC](https://europepmc.org/article/PMC/PMC9911384).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The Source Data File (`41467_2023_36382_MOESM3_ESM.xlsx`) has one sheet per figure. "Supplementary Figure 4" holds Ct values for the ABA marker genes NCED3 (panel a) and RD29A (panel b) and the reference gene ACT2, for Control and *Pst* DC3000 plants under three light regimes (LL, LD, DD), 3 biological x 3 technical replicates (54 rows). "Supplementary Figure 5" holds ICS1 and ACT2 in the same layout. Both have a "Normalized relative expression" column. The Results cite them: "transcript levels of the ABA biosynthesis and signaling marker genes, NCED3 and RD29A, respectively, in WT infected plants were similar under all light conditions (Supplementary Fig. 4)".

Methods, "RNA extraction and real-time quantitative PCR": "All reactions were repeated in three technical and biological replicates. Average Cq values were normalized by ∆∆CT formula against ACTIN2 expression." and "Experiments were repeated at least three times and values from replicates are tabulated in the Source Data File." The Data availability statement reads "Source data are provided with this paper." The sheets are transcribed with the paper's column names in the three CSV files listed below.

## Finding

```r
set.seed(123)
# Supplementary Figure 4                                        draws
runif(27, 20.44, 22.12)   # ACT2, rows 4-30 (Control)               0-26   (NCED3 rows 4-30 reuse these draws)
runif(27, 19.67, 21.43)   # ACT2 [4a], rows 31-57 (DC3000)         27-53
runif(27, ??, ?? + 2.96)  # NCED3, rows 31-57                      54-80   (minimum not recovered)
runif(27, 28.01, 30.97)   # RD29A, rows 4-30                       81-107
runif(27, 20.12, 21.84)   # ACT2 [4b], rows 31-57                 108-134
runif(27, ??, ?? + 2.53)  # RD29A, rows 31-57                     135-161  (minimum not recovered)
# Supplementary Figure 5
runif(27, 18.56, 20.43)   # ACT2, rows 4-30                       162-188
runif(27, 26.16, 28.88)   # ICS1, rows 4-30                       189-215
runif(27, 19.08, 20.99)   # ACT2, rows 31-57                      216-242
runif(27, ??, ?? + 2.82)  # ICS1, rows 31-57                      243-269  (minimum not recovered)
```

Consecutive `runif` calls continue one stream. Each block fills 27 rows of one column in row order (rows 4-30 Control, 31-57 DC3000); `runif(27, a, b)` is `a + (b - a) * u`. The program that made the sheets is unknown; this recipe fits the numbers.

- **ACT2, Fig. 4.** Panel a (column E): 52 cells; panel b (column N): 53 cells. The panel b Control rows repeat the panel a Control rows (27 of 27 identical); the DC3000 rows of the two panels differ (0 of 27) and come from different blocks.
- **NCED3 and RD29A, Fig. 4.** Rows 13-21 of both genes, plus NCED3 row 26 and RD29A row 23: 10 + 10 cells. NCED3 rows 4-30 use the same draws as ACT2 rows 4-30 (`25.37 + 3.22 u` against `20.44 + 1.68 u`).
- **Fig. 5.** ACT2: 52 cells (rows 25 and 26 hold each other's draws). ICS1 rows 13-21: 9 cells.

Run `python replay.py` (NumPy only) or `Rscript replay.R` (base R). Both exit non-zero on any mismatch; `replay.py` writes `compare.csv`. Its last line is:

    186 of 186 claimed Ct cells reproduced by set.seed(123); runif(), at 5 decimals.

## Published vs generated values

Generated values are rounded as the sheet prints them; a dash means the cell is not claimed. All 186 claimed cells are in `compare.csv`.

Supplementary Figure 4 (selected rows):

<table>
<tr><th rowspan="2">Excel row</th><th colspan="2">ACT2 (Ct) [4a]</th><th colspan="2">NCED3 (Ct)</th><th colspan="2">RD29A (Ct)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>4</td><td>20.92313</td><td>20.92313</td><td>27.296</td><td>&mdash;</td><td>29.58744</td><td>&mdash;</td></tr>
<tr><td>13</td><td>21.20711</td><td>21.20711</td><td>26.8403</td><td>26.8403</td><td>28.39686</td><td>28.39686</td></tr>
<tr><td>14</td><td>21.20711</td><td>&mdash;</td><td>28.451</td><td>28.451</td><td>29.94318</td><td>29.94318</td></tr>
<tr><td>31</td><td>20.71569</td><td>20.71569</td><td>22.97041</td><td>&mdash;</td><td>22.45939</td><td>&mdash;</td></tr>
<tr><td>57</td><td>20.08498</td><td>&mdash;</td><td>22.63111</td><td>&mdash;</td><td>23.94082</td><td>&mdash;</td></tr>
</table>

Supplementary Figure 5 (selected rows):

<table>
<tr><th rowspan="2">Excel row</th><th colspan="2">ACT2 (Ct)</th><th colspan="2">ICS1 (Ct)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>4</td><td>19.77547</td><td>19.77547</td><td>25.5031</td><td>&mdash;</td></tr>
<tr><td>13</td><td>18.90376</td><td>18.90376</td><td>26.57438</td><td>26.57438</td></tr>
<tr><td>24</td><td>18.8845</td><td>&mdash;</td><td>30.69831</td><td>&mdash;</td></tr>
<tr><td>25</td><td>19.67142</td><td>19.67142</td><td>27.67116</td><td>&mdash;</td></tr>
<tr><td>26</td><td>19.05558</td><td>19.05558</td><td>26.95906</td><td>&mdash;</td></tr>
<tr><td>28</td><td>18.75561</td><td>&mdash;</td><td>29.9943</td><td>&mdash;</td></tr>
<tr><td>57</td><td>19.40794</td><td>19.40794</td><td>21.44793</td><td>&mdash;</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **One stream across both sheets.** The claimed cells draw from blocks 1, 2, 4, 5, 7, 8 and 9 of ten consecutive blocks of 27 (draws 0-269): Fig. 4 takes draws 0-161, Fig. 5 draws 162-269. Blocks 3, 6 and 10 are in observation 3. Draws that no ACT2 cell takes: 10 (NCED3 row 14 uses it), 43, 182, 186.
2. **Target-gene cells share the leading-digit pattern of the generated values.** Where a block's minimum is known from its equal cells, the others compare as follows (published − generated):
   - NCED3 rows 4-30, Fig. 4: 10 equal, 12 differ by an exact multiple of 0.01 (rows 4, 5, 8, 9: +1.00000, −1.00000, −1.20000, +1.00000), 5 differ by other amounts;
   - RD29A rows 4-30, Fig. 4: 10 equal, 17 differ by a multiple of 0.01, 0 other;
   - ICS1 rows 4-30, Fig. 5: 9 equal, 15 differ by a multiple of 0.01, 3 other;
   - ACT2 rows 24 and 28, Fig. 5: the only unequal cells of rows 4-30 (−1.00000 and −0.30000).

   For a cell, the chance that the last three decimals agree is about 1 in 1000.
3. **Blocks of unknown minimum.** For NCED3 rows 31-57 (draws 54-80), RD29A rows 31-57 (135-161) and ICS1 rows 31-57 (243-269), scanning widths `max − min` (0.50-5.99) at the predicted draws gives best widths 2.96, 2.53 and 2.82, for which 25, 18 and 15 of 27 cells equal `width·u` plus a multiple of 0.01; no other width gives more than 1. The same scan on the known blocks recovers their widths (3.22, 2.72). The minimum is not recoverable, so none of these cells is counted (`near_matches.csv`).
4. **Normalized relative expression.** Recomputing 2^−ΔΔCt from the published Ct triplets (reference: Control, LD, same biological replicate, unrounded inputs) equals the published value at its printed precision in 17 of 18 cells for panel 4a, 13 of 18 for 4b and 15 of 18 for 5a. The nine differences are small (e.g. 1.05 against 1.0343).
5. **p-values.** Tukey HSD on the published normalized expression, within treatment, gives the published p-values for 4 of 6 groups (4a DC3000, 4b Control and DC3000, 5a DC3000). The Control groups of 4a (published 0.9905, 0.5501, 0.6231; recomputed 0.9225, 0.7024, 0.49) and 5a (published 0.0071, 0.0045, 0.8871; recomputed 0.0104, 0.0033, 0.5081) do not.
6. **Rest of the workbook.** `python scan_workbook.py` finds no run of 8 consecutive cells linear in 8 consecutive draws of this stream on any other sheet (`screen/workbook_scan.txt`). A `rngdetect` screen of the three target-gene columns found the same 9-value blocks only (`screen/`).

## Technical notes

- R's default generator is the Mersenne Twister; `set.seed(123)` scrambles the seed with a linear congruential generator, and `runif()` returns each 32-bit word times 2^−32. `replay.py` does this with NumPy's raw MT19937 words and agrees with R.

## Not explained

- ACT2 Fig. 4: row 14 (21.20711, a repeat of row 13 in both panels, so its draw is unused); row 57 of panel a (20.08498 equals none of the 270 draws with that block's min and max); draw 43.
- ACT2 Fig. 5: rows 24 and 28 (−1.00000 and −0.30000 from the expected draws); the swap of rows 25 and 26.
- Target-gene cells not equal to a draw: 44 NCED3, 44 RD29A and 45 ICS1 of 54 rows each. Of the cells in known-minimum blocks, 8 neither equal nor agree in the last decimals (round values such as 27.47 and 26.23 among them); in unknown-minimum blocks 23 show no agreement. A change to the leading digits after drawing would fit the pattern, as might other processes; the paper says nothing either way.
- The 9 fold-change cells and the Control p-values of panels 4a and 5a (observations 4 and 5).
- Why the DC3000 ACT2 columns of the two panels of Fig. 4 differ, when both are normalized against ACTIN2 and the Control rows are identical.

## Open checks

- The legends of Supplementary Figures 4 and 5 are in the Supplementary Information file, which was not available here; they may describe the data.
- An earlier version (for example the first author's MSc thesis, suggested by the acknowledgements) was not searched for.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-09).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2023_36382_MOESM3_ESM.xlsx [Supplementary Figure 4], column 'ACT2 (Ct)' | — (R's generator) | R: `set.seed(123)`, then `runif(135, 20.12, 21.84)` | 108–134 | 27 of 27 |
| F1B2 | 41467_2023_36382_MOESM3_ESM.xlsx [Supplementary Figure 4], column 'ACT2 (Ct)' | — (R's generator) | R: `set.seed(123)`, then `runif(27, 20.44, 22.12)` | 11–26 | 16 of 16 |
| F1B3 | 41467_2023_36382_MOESM3_ESM.xlsx [Supplementary Figure 4], column 'ACT2 (Ct)' | — (R's generator) | R: `set.seed(123)`, then `runif(43, 19.67, 21.43)` | 27–42 | 16 of 16 |
| F1B4 | 41467_2023_36382_MOESM3_ESM.xlsx [Supplementary Figure 4], column 'ACT2 (Ct)' | — (R's generator) | R: `set.seed(123)`, then `runif(10, 20.44, 22.12)` | 0–9 | 10 of 10 |
| F1B5 | 41467_2023_36382_MOESM3_ESM.xlsx [Supplementary Figure 4], column 'ACT2 (Ct)' | — (R's generator) | R: `set.seed(123)`, then `runif(54, 19.67, 21.43)` | 44–53 | 10 of 10 |
| F1B6 | 41467_2023_36382_MOESM3_ESM.xlsx [Supplementary Figure 4], column 'NCED3 (Ct)' | — (R's generator) | R: `set.seed(123)`, then `runif(18, 25.37, 28.59)` | 9–17 | 9 of 9 |
| F1B7 | 41467_2023_36382_MOESM3_ESM.xlsx [Supplementary Figure 4], column 'RD29A (Ct)' | — (R's generator) | R: `set.seed(123)`, then `runif(99, 28.01, 30.97)` | 90–98 | 9 of 9 |
| F2B1 | 41467_2023_36382_MOESM3_ESM.xlsx [Supplementary Figure 5], column 'ACT2 (Ct)' | — (R's generator) | R: `set.seed(123)`, then `runif(243, 19.08, 20.99)` | 216–242 | 27 of 27 |
| F2B2 | 41467_2023_36382_MOESM3_ESM.xlsx [Supplementary Figure 5], column 'ACT2 (Ct)' | — (R's generator) | R: `set.seed(123)`, then `runif(182, 18.56, 20.43)` | 162–181 | 20 of 20 |
| F2B3 | 41467_2023_36382_MOESM3_ESM.xlsx [Supplementary Figure 5], column 'ICS1 (Ct)' | — (R's generator) | R: `set.seed(123)`, then `runif(207, 26.16, 28.88)` | 198–206 | 9 of 9 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py` and `replay.R`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the recipe, checks, what is not explained, status |
| `supp_fig4_source_data.csv`, `supp_fig5_source_data.csv`, `supp_p_values.csv` | the two sheets and their p-value tables |
| `transcribe.py` | writes those CSV files from `sources/` (needs openpyxl) |
| `replay.py`, `replay.R` | regenerate the Ct values (NumPy; base R) and compare every claimed cell; non-zero exit on any mismatch |
| `checks.py` | stream layout, near matches, fold-change and p-value recomputation |
| `scan_workbook.py` | scans the other sheets of the workbook for runs from this stream (needs openpyxl) |
| `compare.csv` | published, generated (exact) and diff (published − generated) of the 186 claimed cells |
| `near_matches.csv` | cells of the target-gene blocks that are not claimed, with their relation to the draws |
| `screen/` | `rngdetect` screen of the three target-gene columns; workbook scan output |
| `sources/` | the workbook, for local reference; not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.R`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
Rscript replay.R
cd rngdetect_replay_kit && python replay.py && Rscript replay.R
```

**Funding stated** (Acknowledgements). "This study was supported by two Natural Sciences and Engineering Research Council of Canada (NSERC) Discovery Grants respectively to P.M. and I.L.-L., as well as by a Fonds de Recherche du Québec—Nature et Technologies (FRQ-NT) Team Grant and NOVA-NSERC Alliance Grant to P.M. (PI) and I.L.-L. (co-PI). I.L.-L. is also supported by a Canada Research Chair T2. G.L. was supported by an Excellence Scholarship from the Faculty of Science of Université de Sherbrooke and by a Canada Graduate Scholarship (NSERC-MSc). C.R.-L. was supported by a VoiceAge excellence fellowship and an FRQ-NT PhD scholarship."
