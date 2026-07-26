---
name: g2_divergence/b2/L437_tao_grade_boundary/evidence
desc: |
  Machine evidence for L437: exact log-nullity inputs (ghost-ray
  growth and partial sums), convention-bridge spot checks (C/T/Syr
  minima, odd-part containment), the S_W(m) full-grade facts at
  m in {3, 5} (partition, conjugacy, planted cycle, joint box error
  <= 7 uniform in m, F-track avoidance, density), the S* single-box
  deviation floor, and the periodic-ray phase engine for the block
  word (1, 1, 0).
tags: []
sources: []
created: 2026-07-23T23:13:02Z
updated: 2026-07-24T01:29:44Z
---

# g2_divergence/b2/L437_tao_grade_boundary/evidence

[[g2_divergence/b2/L437_tao_grade_boundary/_index|..]]

[[g2_divergence/b2/L437_tao_grade_boundary/evidence/main.py|main.py]]:
Exact int/Fraction verifier (no floats, exit 0 = green, ~0.5 s full /
~0.1 s --quick): the log-nullity inputs (ghost-ray growth
d_i >= 4 (5/4)^i and 1/d_i partial sums below 5/4), the
convention-bridge minima spot checks (C/T/Syracuse, odd-part
containment), the S_W(m) full-grade facts at m in {3, 5} (partition,
index conjugacy, true vs planted cycle, joint box error <= 7, F-track
avoidance, density), the S* forced-deviation floor at sampled k, and
the (1, 1, 0) periodic-ray phase engine (fold fixed point -5,
v3 growth 2 per block mod 3^45).

[[g2_divergence/b2/L437_tao_grade_boundary/evidence/verify/_index|verify/]]:
Second-route check for L437, preserved from the fresh-context adversarial
verification round: enumeration-route S_W(m) facts at untested m in {4, 7, 12},
the S* forced-deviation floor at full depth k = ceil(log2 N), the (1,1,0) beta-2
kill with _proof.md's explicit constants, and an extended convention-bridge
sweep. Exit 0 = all checks green.

***

One entry point. `main.py` machine-checks the claim's load-bearing
computations in exact integer/rational arithmetic (no floats): the
log-nullity inputs of (alpha-2)/(alpha-3) (ghost growth
d_i >= 4 (5/4)^i and partial sums of 1/d_i below 5/4; a synthetic
expanding ray's log measure below rho/(A (rho - 1))); the
convention-bridge spot checks of (alpha-3) Step 3, exhaustive on an
initial segment (C-orbit and T-orbit minima agree, T-minimum <=
Syracuse minimum from odd starts, the T-orbit of n contains that of
its odd part); the (alpha-4) full-grade facts for S_W(m) at
m in {3, 5} (phi_G/phi_F are parity-preserving order isomorphisms
whose images partition Z_{>=1}, index conjugacy and pi = index
parity hold exactly, true cycle {1, 2} and planted cycle {3, 4},
exhaustive joint box counts with error <= 7 at sampled (k, m')
uniformly in m, F-track orbits never enter U_G and never reach 1,
and #(U_F cap [1, N]) >= (1 - 1/m) N); the (beta-2) S* deviation
floor count(1^k, N) - N 2^(-k) >= (17/10) log2 N - 9 exhaustively at
sampled k; and the joint-refinement mechanism for the block word
u = (1, 1, 0) (block fold X -> (9 X + 5)/8, fixed point -5,
v3(theta_t + 5) growing by exactly 2 per block, computed mod 3^45).
Runtime ~0.1 s (--quick) / ~0.5 s (default); deterministic; exit 0
iff every check passes.
