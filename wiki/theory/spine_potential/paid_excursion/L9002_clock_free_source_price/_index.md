---
name: theory/spine_potential/paid_excursion/L9002_clock_free_source_price
desc: "Open uniform polynomial source bound for the whole live coefficient excursion."
tags: []
sources: []
id: L9002
statement: |
  There exist real constants C>=1 and A>=1 such that, for every
  positive integer m and every nonnegative integer u before the first
  native shortcut-three coefficient dip lambda_u<1,
  lambda_u<=C(m+1)^A, where lambda_u=3^(o_u)/2^u.
status: open
depends_on: []
created: 2026-10-28T07:13:00Z
updated: 2026-12-24T10:51:36Z
---

# theory/spine_potential/paid_excursion/L9002_clock_free_source_price

[[theory/spine_potential/paid_excursion/_index|..]]

***

The coefficient bound is independent of the clock and uniform over
positive originals. For each fixed m it would contradict
[[theory/spine_potential/paid_excursion/L9001_bounded_coefficient_survivor_exclusion/_index|the bounded-coefficient survivor exclusion]]. Together
with L6001's author-recorded stopping/divergence bridge it would imply
L529. Necessity for L529 and strictness of this sufficient condition
are unproved. This open statement itself consumes no premise.

[[theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/_index|L15001 (tier 0) puts this price among equivalent open statements]]:
it holds if and only if the linear even-step floor
E_t(n)>=c_0 t-B(1+b(n)) holds at c_0=1-log_3 2 for some B, with b(n)
the bit length, and if and only if T^t(n)+1<=C'(n+1)^gamma holds
uniformly for some gamma and C'. For gamma>=2 the exponents match as
A=gamma-1. Through L3924 it gives a second route from this price to
L529.

[[theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/_index|L15002 (tier 0) shows that each of four other open prices implies this one]]:
L8989, L8995, L8996 and the rank price L9005. So a refutation of this
price would refute all four.

The [[research/spine_potential/paid_excursion/primitive_rank/supplier_forms|source-price comparison]] records its
relation to the clocked candidates, exact finite witnesses and the
limited scope of floating discovery scans.

## Verification

Open; no verification tier is asserted. Finite passes do not establish
the universal quantifiers or an asymptotic estimate. The
[[research/spine_potential/paid_excursion/primitive_rank/evidence/_index|exact evidence]] checks the retained finite
objects, comparisons and native controls, not unproved infinite statements.
From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/primitive_rank/evidence/main.py`.
The optional `--quick` reduces only the rank and cylinder-cover ranges.

## Roadmap

Prove the uniform price, or refute it by an actual family of positive originals. A finite passing range cannot supply the missing quantifiers.
