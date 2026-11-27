---
name: theory/g0_cycles/L2948_dominating_pole_literal_classification
desc: "A dominating power-of-two pole has a positive integral shadow, but scalar-literal output forces a repeated one-plus-constant-exit word."
tags: []
sources: []
id: L2948
statement: |
  Let e_i>=1 be a cyclic integer word of length K, containing a one,
  with A=sum e_i>K. Set B_i=sum_(j<i)e_j, W_i=2^B_i and E=2^(A-K)-1.
  Let (Yv)_i=v_(i+1) for i<K-1 and (Yv)_(K-1)=2^A v_0.
  For an integer r>=max(2,max_i e_i), set H=E(Y-2)^(-1)W and
  V=(2^r-Y)H. Then 2H and V are integral and V is strictly positive.
  V is a positive scalar multiple of a vector of integer powers of two
  if and only if, up to cyclic rotation, e is a repetition of
  (1,r,...,r) with the same positive number q of copies of r in each block.
  If c is a positive odd integer and positive odd integers x_i satisfy
  3x_i+c=2^e_i x_(i+1), then, with C_i=W_i x_i,
  J=(Y-3)^(-1)cV=(2^r-3)EC-c(2^r-2)H is a positive integer vector.
  If the source is a nontrivial positive ordinary 3x+1 cycle, V is not
  a scalar multiple of a vector of powers of two. This last conclusion
  excludes a direct constructor, not the hypothetical source itself.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T19:10:21Z
updated: 2026-10-28T19:10:21Z
---

# theory/g0_cycles/L2948_dominating_pole_literal_classification

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2948_dominating_pole_literal_classification/_proof|_proof]]: Exact recurrence and uniqueness of two-factor Mersenne products classify all scalar-literal dominating-pole shadows.

***

**Standing.** Complete author-recorded proof, tier 0. No independent review
or whole-cycle exclusion is claimed.

The [_proof.md](_proof.md) derives the positive shadow and cofactor,
classifies literalness even after removing a common odd factor, and
checks the ordinary-source corollary and native controls. General signed
filters, rounding and coordinate-dependent corrections are outside its scope.

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/_index|boundary-carry route]]
uses this classification to delimit the direct-shadow repair while retaining
the unproved integer selector.

**How to verify.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/evidence/main.py`.
It checks declared finite words, exact cofactors and controls. The written
proof, not the finite test, establishes the classification at all lengths.

## Roadmap

The stated constructor classification is complete at author standing.
Ordinary target selection after coupled coordinate corrections remains open.
