---
name: theory/models_computation/L13106_even_block_polynomial_lifting
title: "Uniform denominator and norm bounds for even source blocks"
desc: "Every supplied polynomial lift through an even consecutive actual-source block has an explicit shift-independent denominator and coefficient bound."
tags: []
sources: []
id: L13106
statement: |
  Let r=2/3, rho=32/27, E_l=sum_(i=0..l)(popcount(i) mod 2), c0=-51/5, c1=(56/5)rho^5, and w_l=r^E_l(c0+c1*rho^l). Fix integers m,J,d,D_free,D with m>=2 even, J>=1 odd, d>=m and D_free,D>=0. In K_(t,j)(Q)=Q^(tj)w_(J+t+j), 0<=t<m and 0<=j<=d, prescribe integer-polynomial free coordinates Y_j for m<=j<=d, of degree at most D_free and coefficient supremum H. The first m columns are invertible over Q(Q). If their unique rational-function lift P_i is polynomial and the entire tuple P=(P_0,...,P_(m-1),Y_m,...,Y_d) has degree at most D, then L*P is integral for L=2^m*3^(3d+floor(d/2)+m), and its unscaled rational coefficient supremum is at most 64(D_free+1)m!3^m*2^D*H. These bounds are independent of J. Polynomial existence, the final degree cap, useful nonvanishing and native occurrence are not asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# Uniform denominator and norm bounds for even source blocks

[[theory/models_computation/_index|..]]

[[theory/models_computation/L13106_even_block_polynomial_lifting/_proof|_proof]]: An adjacent-matching content argument and an elementary Mahler-measure estimate control every supplied polynomial lift independently of its shift.

***

**Standing.** Author-recorded, tier 0. The
[[theory/models_computation/L13106_even_block_polynomial_lifting/_proof|complete proof]]
uses both components of the specified source and proves the universal
conditional lifting bound. No independent verification is claimed.

The conclusion controls a supplied polynomial lift; it does not produce
an affordable useful tail. The
[[research/models_computation/source_arithmetic_tools/mahler/even_blocks|useful-tail sketch]]
retains that missing input, its complete finite tests and all native gaps.

**How to verify.** From the repository root run

```sh
uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part even_blocks
uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part even_modules
```

The first command reconstructs twenty block-content and Cramer tests,
twenty full tall-minor gcds and five two-stage Schur tests. The second
checks all 132 rows of three complete finite free modules, their exact
polynomial lifts, binary intersections and individual original prices.
These finite replays support the proof; they do not replace its uniform
argument or certify an infinite-source supplier.

## Roadmap

The stated shift-independent even-block polynomial lifting bound is closed at author standing (tier 0; no independent review or Lean formalization). Constructing an affordable useful tail in [[research/models_computation/source_arithmetic_tools/mahler/even_blocks|the useful-tail sketch]] remains open.
