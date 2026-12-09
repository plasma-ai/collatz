---
name: theory/wall/L13689_erdos_szemeredi_orbit_sumset_and_barriers/evidence
desc: |
  Exact integer, Fraction, DFT, multiplication-table, Sturmian chart,
  and sawtooth carry verification suite for L13689: GP partition and
  product-set cap, weighted {2, 3}-unit collision reduction, L13607
  Fourier-Holder floor, ambient-room and W_(u,a) multiplication tables,
  avg-vs-peak and mod-3^K witnesses, width-8 |W * C| >= (1/2)|W||C|,
  and Sturmian / sawtooth multiplicative saturation.
tags: []
sources: []
created: 2026-12-08T05:35:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/wall/L13689_erdos_szemeredi_orbit_sumset_and_barriers/evidence

[[theory/wall/L13689_erdos_szemeredi_orbit_sumset_and_barriers/_index|..]]

[[theory/wall/L13689_erdos_szemeredi_orbit_sumset_and_barriers/evidence/main.py|main.py]]: Executable verification suite for L13689.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/wall/L13689_erdos_szemeredi_orbit_sumset_and_barriers/evidence/main.py

Exit status 0 means every check passed. Both the default run and
`--quick` complete in under 2 seconds using exact Python `int`,
`Fraction`, complex DFT, and combinatorial enumeration. The program
reads no external files and writes no files.

**What is checked.**

1. **Clause (a) GP partition, product-set cap, and weighted `{2, 3}`-unit collision reduction.**
   Verifies the exact `<= E + 1` GP partition and `k = 2, 3` product-set
   caps on 6 Collatz orbit segments, `E = 0` multiplicity `M_10(2^10 - 1) = 1`,
   `L13565(a)` lower bound on seed `27`, exact Schmidt product and
   Case-1 height transfer on concrete `{2, 3}`-unit equations, and the
   seed `7` collision `y_0 + y_2 - y_1 - y_4 = 0` (`u_* = 27/16`).
2. **Clause (b) five sharp obstructions on `L13565(c)` / `L13607` / `0.0781`.**
   Verifies `beta_FH = 0.9046812318...` and finite DFT `B_FH` floor on
   `Z/16Z`, checks `H_2(p) <= 1 <= c(p)` on 1001 grid points, exact
   AP energy `(2 N^3 + N)/3`, near-maximal multiplication tables of
   `W_(u,a) = {C(w)}` (`u = 8, 9, 10`), the average-vs-peak witness
   `B = {1..20} U {3^j}`, and the mod-`3^6` vs. char-`0` witness `S`.
3. **Clause (c) four sharp obstructions on width-8 Statement 6 and `L13590`–`L13634`.**
   Verifies `max_chain = 2` and `|W * C| >= (1/2)|W||C|` on full odd
   bands `[L, 8L)` (`L in {10, 100, 1000}`), near-maximal `|C * C|` on
   legal width-8 Sturmian charts (`n = 5, 6, 7`) and `L13610` sawtooth
   carries (`M = 3, ell = 5`), plus the 400-element AP control and
   Statement 4/5 saturation exponents.

**What the run cannot show.** The provisional statements-only imports
`L13654` and `L13653` (and `L13677(c)`) are assumed as hypotheses for
Clause (a); the nine obstructions in Clauses (b)–(c) are verified
directly.
