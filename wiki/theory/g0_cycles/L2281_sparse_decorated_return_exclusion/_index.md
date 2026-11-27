---
name: theory/g0_cycles/L2281_sparse_decorated_return_exclusion
desc: "A rank-rotating dyadic hole cycle using P=(1,2), Q=(1,1,3), R=(1,3,1) cannot have at most one minority Q/R label, with L328's published-source qualification."
tags: []
sources: []
id: L2281
statement: >-
  Assume the explicit irrationality estimate of L328, with its stated
  published-source qualification. Put b=2^H and let J_H consist of
  integers h in [b,2b) with h=3 modulo 4 and 3h+1>=4b. Consider a
  primitive cycle of literal first returns of the odd Collatz map to
  J_H, with every intermediate value below 4b and every return word
  in P=(1,2), Q=(1,1,3), R=(1,3,1). Let n be its number of returns
  and c its number of Q or R returns. If the successor permutes the
  increasing hole ranks by j -> j+c modulo n, then min(number of Q,
  number of R)>=2. In particular, no such cycle with at most one
  minority Q/R label exists at any height or period. The rank
  hypothesis follows if its least and greatest holes a,z satisfy
  4a-3z>=3.
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T15:41:21Z
---

# theory/g0_cycles/L2281_sparse_decorated_return_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2281_sparse_decorated_return_exclusion/_proof|_proof]]: Repeated decorated contexts force exponential integer spacing, leaving a finite period remainder.

[[theory/g0_cycles/L2281_sparse_decorated_return_exclusion/evidence/_index|evidence/]]: Exact tail comparisons, decorated-context bounds, controls, and the complete finite conductor remainder below 64 returns.

***

The [proof](_proof.md) gives a general shared-context and entropy
inequality for decorated mechanical return words. For at most one
minority label, it reduces every possible cycle to fewer than 64
returns. The retained exact check excludes all 44,694 full-conductor
words in that remainder. This is a period reduction with a complete
remainder, not an extrapolation from a height census.

**Standing.** Complete author-recorded argument and finite check,
tier 0, conditional on the explicit estimate in
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]].
That estimate consumes Rhin's published proposition rather than
re-deriving its transcendence-theoretic proof. No independent review
or Lean warrant is asserted here.

The rank hypothesis and minority restriction are essential stated
inputs. Neither is supplied for the unrestricted graph in the
[[research/g0_cycles/dyadic_hole_lifting/_index|dyadic lifting sketch]].
The result does not prove
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].

## Evidence

Run `uv run --no-sync python -O wiki/theory/g0_cycles/L2281_sparse_decorated_return_exclusion/evidence/main.py`.
The exact integer checks include the entire finite remainder used
by the proof. The source theorem in L328 remains a declared premise.

## Roadmap

The stated family has no remaining mathematical obligation beyond
its declared source premise. Arbitrary decorations and arbitrary
literal return words still need a uniform exclusion.
