---
name: theory/g2_divergence/L13590_width8_separate_moment_lp_wall/evidence
desc: |
  Pure-Python exact recomputation of all five finite width-8 certificates
  (121 length-120 cells, E_6 mod 729, E_3 carry DP with brute-force check
  at length 5, inequalities, and 10 small-case rows) plus 2^133 > 3^80,
  Fejer weights, and 100-digit Decimal enclosures.
tags: []
sources: []
created: 2026-12-07T09:20:00Z
updated: 2026-12-07T09:24:43Z
---

# theory/g2_divergence/L13590_width8_separate_moment_lp_wall/evidence

[[theory/g2_divergence/L13590_width8_separate_moment_lp_wall/_index|..]]

[[theory/g2_divergence/L13590_width8_separate_moment_lp_wall/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13590_width8_separate_moment_lp_wall/evidence/main.py

## Checks performed

1. **Cert 1a and 1b (121 phase cells of length 120):** Exact rational
   phase-cell partition and integer DP certifying max `L13504` words
   (`61220948552381401735666091593080771546435 < 2^136` at cell 48), max
   121-site strings (`150419736365798555372543499204484753628919 > 2^136`
   at cell 98), and min tied bridges
   (`12527248470280220602622019860835545288547 > 2^133` at cell 47).
2. **Cert 2 (`E_6 mod 729`):** Exact enumeration at phase 0 verifying
   117 legal strings, 85 distinct residues, and max circular gap 36.
3. **Cert 3 (`E_3` at length 24):** Brute-force cross-check of the
   exact carry DP on all 6 cells of length 5, followed by exact DP on all
   25 cells of length 24 certifying max $E_3 =$ `26847530972192675755981`
   ($<2^{75}$, cell 19).
4. **Cert 4 and separate-moment constants:** Exact integer checks
   $2^{361}\cdot 100^{300} < 3^{300}\cdot 7^{21}\cdot 93^{279}$ and
   $2^{133}>3^{80}$, 100-digit Decimal enclosures for $\gamma_1, g,
   \gamma_2, \delta_8, 130/(120\alpha), \delta_8/(2-\delta_8), c^*$,
   and `(L)` specializations at $p=4$ and $p=2$, plus exact check that
   the Fejér probability weights sum to $1$.
5. **Cert 5 (Small-cases table):** Exact integer enumeration of all 10
   small-case rows (`n in {6, 8, 9, 10, 12, 15}`; `n <= 10` in `--quick`).
