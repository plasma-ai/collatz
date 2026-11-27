---
name: theory/g0_cycles/L2936_ternary_return_descent
desc: "Ternary chart returns with expanding binary blocks, exact negative-unit duality and conditional primitive descent."
tags: []
sources: []
id: L2936
statement: |
  Put P=(1,2), Q=(1,2,2), H(x)=(x+2)/3. The five source/target
  pairs in the proof are U=(1,2,1,2,1,4,1,1,1,1,2) to
  (1^8,4,2,3), B=(1,2,2,2) to (1,1,1,4), E=(2) to (2),
  C1=P Q^2 P to (1^6,2,1,2,5), and C2=P^2 Q^2 P to
  (1^9,3,2,5). Each pair has equal separate odd and division
  counts and intertwines its affine maps through H. Their block
  savings are respectively 1,2,0,3,4. U and C2 are expanding.
  One may also replace Q^r S, for r>=0 and S in {U,B,C1,C2}, by
  (1),(1,1,3)^r followed by the target of S with its first 1 deleted;
  this adds r to the saving. If a primitive positive ordinary
  3x+1 cycle admits a cyclic parsing by these returns, with a
  non-E return, substitution gives a positive nontrivial ordinary
  cycle of strictly smaller primitive rank (A-K, number of
  exponents above one). The presented K,A are unchanged.
  For positive rational sources the full reduced denominator is
  preserved. These returns may also be inserted in the complete
  G=(9x-11)/8 recovery window specified in the proof, preserving
  its counts and adding their savings to its saving of eleven.
  No universal source parsing or ordinary cyclic selector is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:35:00Z
updated: 2026-10-27T23:37:28Z
---

# theory/g0_cycles/L2936_ternary_return_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2936_ternary_return_descent/_proof|_proof]]: Exact affine returns, negative-unit exit decoding, count repayment and full ordinary cyclic descent.

[[theory/g0_cycles/L2936_ternary_return_descent/evidence/_index|evidence/]]: Exact affine identities, negative-unit exits, ordinary windows, rational stress words and native controls.

***

**Standing.** Author-recorded proof and exact checks, tier 0. This is a
conditional descent, not a proof of L526 or a certified weaker keystone.

**Conventions.** Exponent words have positive integer letters and are applied
from left to right. A block is an exponent above one. Powers of words mean
concatenation; thus 1^r denotes r letters equal to one. Rank is compared only
after passing to a primitive target. The target need not remain in the source
language.

The [proof](_proof.md) derives the return identities, their exact dual
3x−1 interpretation, the unrestricted-length failures of four single-Q
repairs, and the successful two-Q repair. It proves full-conductor integrality
and the original primitive rank comparison.

The [research account](../../../research/g0_cycles/integral_return_folding/defect_transport/ternary_returns.md)
places the construction at the missing source-conditioned entrance and exit.
The complete-window interface of
[[theory/g0_cycles/L2449_mixed_recovery_literal_descent/_index|L2449]]
is re-derived here, rather than assumed. The
[[theory/g0_cycles/_index|cycle-descent area]] supplies the wider setting of
literal targets and the separate source-coverage problem.

## How to verify

From the repository root, run:

    uv run --no-sync python -O wiki/theory/g0_cycles/L2936_ternary_return_descent/evidence/main.py

The retained evidence rebuilds the identities, dual control orbits, ordinary
open cylinders, complete inserted windows, a high rational diagnostic and
the stated finite grammar tests. Infinite composition is proved algebraically.

## Roadmap

A closed ordinary source must still select a strict cyclic target outside
the accepted languages. The three rational stress words in the research
account remain outside the enlarged one-turn grammar. They do not refute an
ordinary-only selector. Half-target selection and primitive-parity coverage
remain separate obligations.
