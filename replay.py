"""Regenerate qPCR Ct values of PMC9911384 from R's set.seed(123); runif().

Paper: "Light prevents pathogen-induced aqueous microenvironments via potentiation of salicylic acid
signaling", Lajeunesse, Roussin-Leveillee, Boutin, Fortin, Laforest-Lapointe, Moffett.
Nature Communications 14 (2023). https://doi.org/10.1038/s41467-023-36382-7

The Source Data File (41467_2023_36382_MOESM3_ESM.xlsx) has, on the sheets "Supplementary Figure 4" and
"Supplementary Figure 5", Ct values of qRT-PCR runs (ACT2 and the target genes NCED3, RD29A and ICS1).
They are drawn from ONE stream, u = runif(270) after set.seed(123), in 10 consecutive blocks of 27
(positions 0-26, 27-53, ... 243-269; each block is runif(27, min, max) for one column and 27 rows):

    positions  sheet  column (rows)          runif(27, min, max)
    0-26       S4     ACT2 (4-30)            runif(27, 20.44, 22.12)   (NCED3 rows 4-30 reuse the same u)
    27-53      S4     ACT2 [4a] (31-57)      runif(27, 19.67, 21.43)
    54-80      S4     NCED3 (31-57)          min and max not recovered (cells edited), see checks.py
    81-107     S4     RD29A (4-30)           runif(27, 28.01, 30.97)
    108-134    S4     ACT2 [4b] (31-57)      runif(27, 20.12, 21.84)
    135-161    S4     RD29A (31-57)          min and max not recovered, see checks.py
    162-188    S5     ACT2 (4-30)            runif(27, 18.56, 20.43)
    189-215    S5     ICS1 (4-30)            runif(27, 26.16, 28.88)
    216-242    S5     ACT2 (31-57)           runif(27, 19.08, 20.99)
    243-269    S5     ICS1 (31-57)           min and max not recovered, see checks.py

BLOCKS below lists only the cells that equal the generated value at the printed precision. R's generator
is the Mersenne Twister with R's own scrambling of the seed; it is implemented here with NumPy's raw
32-bit MT19937 words, so no R is needed. replay.R does the same in base R.

Run:  python replay.py     (needs only numpy; writes compare.csv; exits non-zero if any claimed cell differs)
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
S4, S5 = "supp_fig4_source_data.csv", "supp_fig5_source_data.csv"


def r_runif(seed, n):
    """R: set.seed(seed); runif(n)  (Mersenne Twister, R's default RNGkind)."""
    s = seed & 0xFFFFFFFF
    for _ in range(50):                      # R's initial scrambling of the seed
        s = (69069 * s + 1) & 0xFFFFFFFF
    words = []
    for _ in range(625):                     # word 0 is R's position counter, words 1-624 the key
        s = (69069 * s + 1) & 0xFFFFFFFF
        words.append(s)
    bg = np.random.MT19937()
    bg.state = {"bit_generator": "MT19937",
                "state": {"key": np.array(words[1:], dtype=np.uint32), "pos": 624}}
    return bg.random_raw(n) * 2.3283064365386963e-10      # R: 32-bit word * 2^-32


def seg(sheet, col, row0, row1, pos0, lo, hi):
    """rows row0..row1 of `col` take stream positions pos0, pos0+1, ... as lo + (hi - lo) * u."""
    return [(sheet, col, r, pos0 + i, lo, hi) for i, r in enumerate(range(row0, row1 + 1))]


# (sheet file, column, Excel row, stream position, min, max) for every claimed cell
BLOCKS = []
# ---- Supplementary Figure 4 -------------------------------------------------------------------------
for col in ("ACT2 (Ct) [4a]", "ACT2 (Ct) [4b]"):                      # block 1: the control rows, columns E and N
    BLOCKS += seg(S4, col, 4, 13, 0, 20.44, 22.12)
    BLOCKS += seg(S4, col, 15, 30, 11, 20.44, 22.12)                   # position 10 is not used (row 14 repeats row 13)
BLOCKS += seg(S4, "ACT2 (Ct) [4a]", 31, 46, 27, 19.67, 21.43)          # block 2
BLOCKS += seg(S4, "ACT2 (Ct) [4a]", 47, 56, 44, 19.67, 21.43)          # position 43 is not used; row 57 does not match
BLOCKS += seg(S4, "NCED3 (Ct)", 13, 21, 9, 25.37, 28.59)               # same u as ACT2 rows 13-21
BLOCKS += seg(S4, "NCED3 (Ct)", 26, 26, 22, 25.37, 28.59)
BLOCKS += seg(S4, "RD29A (Ct)", 13, 21, 90, 28.01, 30.97)              # block 4 (positions 81-107 = rows 4-30)
BLOCKS += seg(S4, "RD29A (Ct)", 23, 23, 100, 28.01, 30.97)
BLOCKS += seg(S4, "ACT2 (Ct) [4b]", 31, 57, 108, 20.12, 21.84)         # block 5
# ---- Supplementary Figure 5 -------------------------------------------------------------------------
BLOCKS += seg(S5, "ACT2 (Ct)", 4, 23, 162, 18.56, 20.43)               # block 7 (162-188 = rows 4-30)
BLOCKS += seg(S5, "ACT2 (Ct)", 25, 25, 184, 18.56, 20.43)              # rows 25 and 26 hold each other's draws
BLOCKS += seg(S5, "ACT2 (Ct)", 26, 26, 183, 18.56, 20.43)
BLOCKS += seg(S5, "ACT2 (Ct)", 27, 27, 185, 18.56, 20.43)
BLOCKS += seg(S5, "ACT2 (Ct)", 29, 30, 187, 18.56, 20.43)
BLOCKS += seg(S5, "ICS1 (Ct)", 13, 21, 198, 26.16, 28.88)              # block 8 (189-215 = rows 4-30)
BLOCKS += seg(S5, "ACT2 (Ct)", 31, 57, 216, 19.08, 20.99)              # block 9


def load(fname):
    with open(HERE / fname, newline="", encoding="utf-8") as f:
        return {int(r["excel_row"]): r for r in csv.DictReader(f)}


def main():
    u = r_runif(123, 270)
    data = {S4: load(S4), S5: load(S5)}
    out, per = [], {}
    for sheet, col, row, pos, lo, hi in BLOCKS:
        pub_txt = data[sheet][row][col]
        pub = float(pub_txt)
        gen = lo + (hi - lo) * u[pos]
        ok = float(f"{gen:.5f}") == pub                       # the file prints Ct to at most 5 decimals
        d = pub - gen
        out.append({"sheet": "Supplementary Figure " + sheet[8], "excel_row": row, "column": col,
                    "stream_position": pos, "min": lo, "max": hi, "published": pub_txt,
                    "generated": repr(float(gen)), "diff": "0" if d == 0 else f"{d:.2e}"})
        t = per.setdefault((sheet[8], col), [0, 0])
        t[0] += ok
        t[1] += 1
    with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(out[0]))
        w.writeheader()
        w.writerows(out)
    for (s, col), (ok, n) in per.items():
        print(f"Supplementary Figure {s}, {col}: {ok} of {n}")
    ok = sum(v[0] for v in per.values())
    n = sum(v[1] for v in per.values())
    print(f"\n{ok} of {n} claimed Ct cells reproduced by set.seed(123); runif(), at 5 decimals.")
    return 0 if ok == n else 1


if __name__ == "__main__":
    sys.exit(main())
