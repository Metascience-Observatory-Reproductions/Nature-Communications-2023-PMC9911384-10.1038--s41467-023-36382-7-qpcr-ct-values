"""Consistency checks on the Ct tables of PMC9911384 that need no generator, plus how the cells that
replay.py does NOT claim relate to the same stream. Prints numbered observations; writes
near_matches.csv.   Run:  python checks.py   (numpy and scipy)
"""
import csv
import sys

import numpy as np
from scipy import stats

from replay import BLOCKS, HERE, S4, S5, load, r_runif

u = r_runif(123, 270)
D4, D5 = load(S4), load(S5)
f = lambda d, row, col: float(d[row][col])  # noqa: E731


def header(n, title):
    print(f"\n[{n}] {title}")


# ------------------------------------------------------------------------------------------------
header(1, "Stream layout: which of the 270 draws are used by the claimed cells")
claimed_pos = sorted({b[3] for b in BLOCKS})
blocks_of_27 = {}
for p in claimed_pos:
    blocks_of_27[p // 27] = blocks_of_27.get(p // 27, 0) + 1
for k in range(10):
    print(f"  block {k + 1:2d} (positions {27 * k:3d}-{27 * k + 26:3d}): {blocks_of_27.get(k, 0):2d} distinct draws used by claimed cells")
print(f"  {len(BLOCKS)} claimed cells use {len(claimed_pos)} distinct draws (the ACT2 control rows of Supplementary Fig. 4 appear "
      "in two columns, and NCED3 rows 13-21 reuse the draws of ACT2 rows 13-21)")
print(f"  block 1: draws not used by a claimed cell: {[p for p in range(27) if p not in claimed_pos]} "
      "(draw 10 is used by NCED3 row 14, but not by ACT2 row 14, which repeats row 13)")
print(f"  block 2: draws not used by a claimed cell: {[p for p in range(27, 54) if p not in claimed_pos]}")
print(f"  blocks 3, 6 and 10 (NCED3 and RD29A rows 31-57 of Fig. 4, ICS1 rows 31-57 of Fig. 5): their min is not recovered, so no cell is compared at full precision; see [4]")

# ------------------------------------------------------------------------------------------------
header(2, "Cells of the six columns that replay.py does not claim")
claimed = {(b[0], b[1], b[2]) for b in BLOCKS}
for sheet, d, cols in [(S4, D4, ["NCED3 (Ct)", "ACT2 (Ct) [4a]", "RD29A (Ct)", "ACT2 (Ct) [4b]"]), (S5, D5, ["ICS1 (Ct)", "ACT2 (Ct)"])]:
    for col in cols:
        n_cl = sum((sheet, col, r) in claimed for r in range(4, 58))
        print(f"  Supplementary Fig. {sheet[8]} {col}: {n_cl} of 54 rows claimed, {54 - n_cl} not")

# ------------------------------------------------------------------------------------------------
header(3, "Repeated and swapped cells")
print(f"  Fig. 4 ACT2 [4a] row 14 = row 13: {D4[14]['ACT2 (Ct) [4a]'] == D4[13]['ACT2 (Ct) [4a]']} "
      f"({D4[13]['ACT2 (Ct) [4a]']}); [4b] likewise: {D4[14]['ACT2 (Ct) [4b]'] == D4[13]['ACT2 (Ct) [4b]']}")
same_c = sum(D4[r]["ACT2 (Ct) [4a]"] == D4[r]["ACT2 (Ct) [4b]"] for r in range(4, 31))
same_d = sum(D4[r]["ACT2 (Ct) [4a]"] == D4[r]["ACT2 (Ct) [4b]"] for r in range(31, 58))
print(f"  Fig. 4: the ACT2 columns of panels a and b are identical in {same_c} of 27 Control rows (4-30) and in {same_d} of 27 DC3000 rows (31-57)")
v57 = f(D4, 57, "ACT2 (Ct) [4a]")
hit57 = [p for p in range(270) if abs(19.67 + 1.76 * u[p] - v57) < 5.1e-6]
print(f"  Fig. 4 ACT2 [4a] row 57 ({D4[57]['ACT2 (Ct) [4a]']}) equals none of the 270 draws scaled with min 19.67 and max 21.43 "
      f"(matching draws: {hit57}); draw 43 is used by no cell and would give {19.67 + 1.76 * u[43]:.5f}.")
print(f"  Fig. 5 ACT2: row 25 ({D5[25]['ACT2 (Ct)']}) is the draw expected for row 26 ({18.56 + 1.87 * u[184]:.5f}) and "
      f"row 26 ({D5[26]['ACT2 (Ct)']}) the draw expected for row 25 ({18.56 + 1.87 * u[183]:.5f}).")

# ------------------------------------------------------------------------------------------------
header(4, "Cells that are not equal to the generated value but share its last digits")
rows_out = []


def relation(d):
    if abs(d) < 5.1e-6:
        return "equal"
    t = d / 0.01
    if abs(t - round(t)) < 5e-4:
        return "differs by a multiple of 0.01"
    return "other"


# (a) blocks whose min is known from the unedited cells of the same block
KNOWN = [(S4, D4, "NCED3 (Ct)", 4, 30, 0, 25.37, 28.59), (S4, D4, "RD29A (Ct)", 4, 30, 81, 28.01, 30.97),
         (S5, D5, "ICS1 (Ct)", 4, 30, 189, 26.16, 28.88), (S5, D5, "ACT2 (Ct)", 4, 30, 162, 18.56, 20.43)]
print("  (a) block min/max known from the cells that are equal; the other cells of the block compared with it:")
for sheet, d, col, r0, r1, pos0, lo, hi in KNOWN:
    cnt = {"equal": 0, "differs by a multiple of 0.01": 0, "other": 0}
    for i, r in enumerate(range(r0, r1 + 1)):
        pos = pos0 + i
        if sheet == S5 and col == "ACT2 (Ct)" and r in (25, 26):
            pos = 184 if r == 25 else 183           # the swapped pair
        if sheet == S4 and col == "NCED3 (Ct)" and r == 14:
            pass
        g = lo + (hi - lo) * u[pos]
        pub = f(d, r, col)
        rel = relation(pub - g)
        cnt[rel] += 1
        dd = pub - g
        rows_out.append({"sheet": "Supplementary Figure " + sheet[8], "excel_row": r, "column": col, "stream_position": pos,
                         "min": lo, "max": hi, "published": d[r][col], "generated": repr(float(g)),
                         "diff": "0" if dd == 0 else f"{dd:.2e}", "relation": rel})
    print(f"    Fig. {sheet[8]} {col} rows {r0}-{r1} (draws {pos0}-{pos0 + r1 - r0}): equal {cnt['equal']}, "
          f"differs by a multiple of 0.01 {cnt['differs by a multiple of 0.01']}, other {cnt['other']} (of {r1 - r0 + 1})")

# (b) blocks of unknown min: search the max-min width b on a 0.01 grid at the layout position,
#     counting cells whose published value minus b*u is a multiple of 0.01 (last three decimals agree)
print("  (b) block min unknown: at the position the layout predicts, the width b = max - min that gives most cells whose\n"
      "      published value minus b*u is a multiple of 0.01 (chance: about 1 cell in 1000 per b):")
UNKNOWN = [(S4, D4, "NCED3 (Ct)", 31, 57, 54), (S4, D4, "RD29A (Ct)", 31, 57, 135), (S5, D5, "ICS1 (Ct)", 31, 57, 243),
           (S4, D4, "NCED3 (Ct)", 4, 30, 0), (S5, D5, "ICS1 (Ct)", 4, 30, 189)]        # last two: control, known answer
bgrid = np.round(np.arange(0.5, 6.0, 0.01), 2)
for sheet, d, col, r0, r1, pos0 in UNKNOWN:
    v = np.array([f(d, r, col) for r in range(r0, r1 + 1)])
    x = u[pos0:pos0 + len(v)]
    t = (v[None, :] - bgrid[:, None] * x[None, :]) / 0.01
    ok = np.abs(t - np.round(t)) < 5e-4
    cnt = ok.sum(1)
    j = int(cnt.argmax())
    others = np.delete(cnt, j)
    print(f"    Fig. {sheet[8]} {col} rows {r0}-{r1}, draws {pos0}-{pos0 + len(v) - 1}: best b = {bgrid[j]:.2f} gives {cnt[j]} of {len(v)}; "
          f"best of the other {len(bgrid) - 1} widths: {others.max()}")
    if (sheet, col, r0) in {(S4, "NCED3 (Ct)", 31), (S4, "RD29A (Ct)", 31), (S5, "ICS1 (Ct)", 31)}:
        for i, r in enumerate(range(r0, r1 + 1)):
            rows_out.append({"sheet": "Supplementary Figure " + sheet[8], "excel_row": r, "column": col, "stream_position": pos0 + i,
                             "min": "", "max": "", "published": d[r][col], "generated": "", "diff": "",
                             "relation": f"width {bgrid[j]:.2f}: " + ("last 3 decimals of published - b*u agree" if ok[j, i] else "no agreement")})
with open(HERE / "near_matches.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, list(rows_out[0]))
    w.writeheader()
    w.writerows(rows_out)
print("    (near_matches.csv lists every cell of these blocks with its relation to the generated value)")

# Fig. 5 ACT2 rows 24 and 28: expected draws 182 and 186
for r, pos in ((24, 182), (28, 186)):
    g = 18.56 + 1.87 * u[pos]
    print(f"  Fig. 5 ACT2 row {r}: published {D5[r]['ACT2 (Ct)']}, generated at draw {pos}: {g:.5f}, difference {f(D5, r, 'ACT2 (Ct)') - g:+.5f}")


# ------------------------------------------------------------------------------------------------
header(5, "Normalized relative expression recomputed from the published Ct values (2^-ddCt, reference = Control, LD, same biological replicate)")
PANELS = [("4a", D4, "NCED3 (Ct)", "ACT2 (Ct) [4a]", "Normalized relative expression [4a]"),
          ("4b", D4, "RD29A (Ct)", "ACT2 (Ct) [4b]", "Normalized relative expression [4b]"),
          ("5a", D5, "ICS1 (Ct)", "ACT2 (Ct)", "Normalized relative expression")]
Fpub = {}
for tag, d, tcol, rcol, fcol in PANELS:
    dct = np.array([np.mean([f(d, r + k, tcol) for k in range(3)]) - np.mean([f(d, r + k, rcol) for k in range(3)])
                    for r in range(4, 58, 3)]).reshape(2, 3, 3)          # treatment, light regime, biological replicate
    rec = 2 ** -(dct - dct[0, 1, :][None, None, :])
    pub_txt = [d[r][fcol] for r in range(4, 58, 3)]
    pub = np.array([float(x) for x in pub_txt]).reshape(2, 3, 3)
    Fpub[tag] = pub
    bad = []
    for i, txt in enumerate(pub_txt):
        dec = len(txt.split(".")[1]) if "." in txt else 0
        a, b_, c = np.unravel_index(i, (2, 3, 3))
        if abs(rec[a, b_, c] - float(txt)) > 0.5 * 10 ** -dec + 1e-9:
            bad.append((["Control", "DC3000"][a], ["LL", "LD", "DD"][b_], c + 1, txt, f"{rec[a, b_, c]:.4f}"))
    print(f"  panel {tag}: {18 - len(bad)} of 18 published values equal the recomputed value at their printed precision")
    for t in bad:
        print(f"    differs: {t[0]} {t[1]} replicate {t[2]}: published {t[3]}, recomputed {t[4]}")

# ------------------------------------------------------------------------------------------------
header(6, "p-values of the sheets recomputed: Tukey HSD on the published normalized expression, within each treatment")
pv = list(csv.DictReader(open(HERE / "supp_p_values.csv", encoding="utf-8")))
for tag, *_ in PANELS:
    rows = [r for r in pv if r["panel"] == tag]
    for ti, treat in enumerate(["Control", "DC3000"]):
        res = stats.tukey_hsd(*Fpub[tag][ti])
        calc = [res.pvalue[0, 1], res.pvalue[0, 2], res.pvalue[1, 2]]
        pub = [float(r["p_value"]) for r in rows if r["comparison"].startswith(treat)]
        hit = sum(abs(c - p) < 2e-4 for c, p in zip(calc, pub))
        print(f"  panel {tag} {treat}: published {pub}, recomputed {[float(round(c, 4)) for c in calc]}  -> {hit} of 3 equal")

# ------------------------------------------------------------------------------------------------
header(7, "Ranges")
for tag, d, tcol, rcol, fcol in PANELS:
    t = np.array([f(d, r, tcol) for r in range(4, 58)])
    a = np.array([f(d, r, rcol) for r in range(4, 58)])
    print(f"  panel {tag}: {tcol} {t.min():.2f}-{t.max():.2f}, {rcol} {a.min():.2f}-{a.max():.2f}; "
          f"decimals used: {sorted({len(d[r][tcol].split('.')[-1]) for r in range(4, 58)})}")
sys.exit(0)
