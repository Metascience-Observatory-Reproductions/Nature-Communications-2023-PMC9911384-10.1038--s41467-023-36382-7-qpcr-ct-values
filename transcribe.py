"""Transcribe the two relevant sheets of the paper's Source Data workbook into CSV files.

Input : sources/41467_2023_36382_MOESM3_ESM.xlsx  (Source Data File, Nature Communications 14, 2023;
        downloaded separately, not committed). Needs openpyxl (pip install openpyxl).
Output: supp_fig4_source_data.csv, supp_fig5_source_data.csv, supp_p_values.csv

The sheets are transcribed cell for cell, with the paper's own column names. Treatment and Light regime are
written only on the first row of each group in the workbook; here they are carried down. Two panels share
the same sheet, so a column name that occurs twice gets the suffix " [4a]" / " [4b]" (Supplementary Fig. 4).
The Excel row number is kept in the first column.
"""
import csv
from pathlib import Path

import openpyxl

HERE = Path(__file__).resolve().parent
wb = openpyxl.load_workbook(HERE / "sources" / "41467_2023_36382_MOESM3_ESM.xlsx", data_only=True)


def clean(v):
    return "" if v is None else v


def dump(sheet, fname, cols):
    """cols: list of (output name, excel column letter); rows 4-57 are the Ct tables."""
    ws = wb[sheet]
    carry = {}
    with open(HERE / fname, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["excel_row"] + [n for n, _ in cols])
        for r in range(4, 58):
            row = []
            for name, c in cols:
                v = ws[f"{c}{r}"].value
                if name in ("Treatment", "Light regime"):
                    if v is not None:
                        carry[name] = v
                    v = carry[name]
                row.append(clean(v))
            w.writerow([r] + row)


dump("Supplementary Figure 4", "supp_fig4_source_data.csv", [
    ("Treatment", "B"), ("Light regime", "C"),
    ("NCED3 (Ct)", "D"), ("ACT2 (Ct) [4a]", "E"), ("Normalized relative expression [4a]", "F"),
    ("RD29A (Ct)", "M"), ("ACT2 (Ct) [4b]", "N"), ("Normalized relative expression [4b]", "O"),
    ("Biological replicate", "G"), ("Technical replicate", "H")])
dump("Supplementary Figure 5", "supp_fig5_source_data.csv", [
    ("Treatment", "B"), ("Light regime", "C"),
    ("ICS1 (Ct)", "D"), ("ACT2 (Ct)", "E"), ("Normalized relative expression", "F"),
    ("Biological replicate", "G"), ("Technical replicate", "H")])

with open(HERE / "supp_p_values.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["sheet", "panel", "comparison", "p_value"])
    for sheet, panel, lab, val in [("Supplementary Figure 4", "4a", "B", "C"), ("Supplementary Figure 4", "4b", "K", "L"),
                                   ("Supplementary Figure 5", "5a", "B", "C")]:
        ws = wb[sheet]
        for r in range(60, 66):
            w.writerow([sheet, panel, ws[f"{lab}{r}"].value, ws[f"{val}{r}"].value])
print("wrote supp_fig4_source_data.csv, supp_fig5_source_data.csv, supp_p_values.csv")
