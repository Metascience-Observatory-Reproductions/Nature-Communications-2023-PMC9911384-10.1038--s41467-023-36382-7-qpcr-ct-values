"""Scan every numeric column of every sheet of the Source Data workbook for runs of 8 consecutive cells that are
a linear function (min + (max - min) * u) of 8 consecutive draws of R's set.seed(123); runif() stream (first 5000 draws).

Input: sources/41467_2023_36382_MOESM3_ESM.xlsx (not committed; needs openpyxl).
Run:   python scan_workbook.py     (seconds; one thread)
A window counts when the correlation with some 8 consecutive draws exceeds 0.9999999 (round-off in the printed values
alone leaves about 1 - 1e-10). Prints one line per hit and a count per sheet.
"""
import numpy as np
import openpyxl
from numpy.lib.stride_tricks import sliding_window_view as swv

from replay import HERE, r_runif

W = 8
u = r_runif(123, 5000)
U = swv(u, W)
Un = (U - U.mean(1, keepdims=True))
Un /= np.linalg.norm(Un, axis=1, keepdims=True)
wb = openpyxl.load_workbook(HERE / "sources" / "41467_2023_36382_MOESM3_ESM.xlsx", data_only=True)
for ws in wb:
    hits = 0
    for c in range(1, ws.max_column + 1):
        col = np.array([v if isinstance(v, (int, float)) and not isinstance(v, bool) else np.nan
                        for v in (ws.cell(r, c).value for r in range(1, ws.max_row + 1))], float)
        for s in range(0, len(col) - W + 1):
            w = col[s:s + W]
            if np.isnan(w).any() or np.ptp(w) == 0:
                continue
            wc = (w - w.mean()) / np.linalg.norm(w - w.mean())
            cor = np.abs(Un @ wc)
            k = int(cor.argmax())
            if cor[k] > 0.9999999:
                hits += 1
                print(f"  {ws.title}: column {openpyxl.utils.get_column_letter(c)}, rows {s + 1}-{s + W}: draws {k}-{k + W - 1}")
    print(f"{ws.title}: {hits} windows")
