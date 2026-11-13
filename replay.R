# Regenerate the Ct values of PMC9911384 (Supplementary Figures 4 and 5 of the Source Data File) in R.
#
# One stream, set.seed(123); u <- runif(270), is cut into blocks of 27 positions; each block is
# runif(27, min, max) for one column and 27 rows (see replay.py for the block table). Base R only.
#
# Run:  Rscript replay.R     (exits non-zero if any claimed cell fails to reproduce)

set.seed(123)
u <- runif(270)

S4 <- read.csv("supp_fig4_source_data.csv", colClasses = "character", check.names = FALSE, encoding = "UTF-8")
S5 <- read.csv("supp_fig5_source_data.csv", colClasses = "character", check.names = FALSE, encoding = "UTF-8")

blocks <- NULL
seg <- function(sheet, col, row0, row1, pos0, lo, hi) {
  blocks <<- rbind(blocks, data.frame(sheet = sheet, col = col, row = row0:row1,
                                      pos = pos0 + 0:(row1 - row0), lo = lo, hi = hi,
                                      stringsAsFactors = FALSE))
}
# ---- Supplementary Figure 4 ----
for (col in c("ACT2 (Ct) [4a]", "ACT2 (Ct) [4b]")) {
  seg("S4", col, 4, 13, 0, 20.44, 22.12)
  seg("S4", col, 15, 30, 11, 20.44, 22.12)          # position 10 is not used (row 14 repeats row 13)
}
seg("S4", "ACT2 (Ct) [4a]", 31, 46, 27, 19.67, 21.43)
seg("S4", "ACT2 (Ct) [4a]", 47, 56, 44, 19.67, 21.43)   # position 43 is not used; row 57 does not match
seg("S4", "NCED3 (Ct)", 13, 21, 9, 25.37, 28.59)
seg("S4", "NCED3 (Ct)", 26, 26, 22, 25.37, 28.59)
seg("S4", "RD29A (Ct)", 13, 21, 90, 28.01, 30.97)
seg("S4", "RD29A (Ct)", 23, 23, 100, 28.01, 30.97)
seg("S4", "ACT2 (Ct) [4b]", 31, 57, 108, 20.12, 21.84)
# ---- Supplementary Figure 5 ----
seg("S5", "ACT2 (Ct)", 4, 23, 162, 18.56, 20.43)
seg("S5", "ACT2 (Ct)", 25, 25, 184, 18.56, 20.43)       # rows 25 and 26 hold each other's draws
seg("S5", "ACT2 (Ct)", 26, 26, 183, 18.56, 20.43)
seg("S5", "ACT2 (Ct)", 27, 27, 185, 18.56, 20.43)
seg("S5", "ACT2 (Ct)", 29, 30, 187, 18.56, 20.43)
seg("S5", "ICS1 (Ct)", 13, 21, 198, 26.16, 28.88)
seg("S5", "ACT2 (Ct)", 31, 57, 216, 19.08, 20.99)

ok <- 0
for (i in seq_len(nrow(blocks))) {
  b <- blocks[i, ]
  d <- if (b$sheet == "S4") S4 else S5
  pub <- as.numeric(d[d$excel_row == b$row, b$col])
  gen <- b$lo + (b$hi - b$lo) * u[b$pos + 1]
  if (as.numeric(sprintf("%.5f", gen)) == pub) ok <- ok + 1
}
n <- nrow(blocks)
cat(sprintf("%d of %d claimed Ct cells reproduced in R by set.seed(123); runif(), at 5 decimals.\n", ok, n))
if (ok != n) quit(status = 1)
