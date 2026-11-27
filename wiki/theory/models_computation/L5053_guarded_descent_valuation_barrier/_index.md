---
name: theory/models_computation/L5053_guarded_descent_valuation_barrier
desc: Exact binary and ternary valuations obstruct every bounded guarded descent scheme for the shortcut return map.
tags: []
sources: []
id: L5053
statement: |
  On Z_{>=0} let S(n)=(3n+1)/2 for n odd, S(n)=3n/4 for
  n=0 mod 4, and S(n)=(n-2)/4 for n=2 mod 4. Its inverse
  branches are P(y)=4y+2 always, U(y)=4y/3 when y=0 mod 3,
  and V(y)=(2y-1)/3 when y=2 mod 3. For n>0 put h=v_2(n+1)
  and k=v_3(n). If 0<=i<=h and a finite valid inverse word
  from S^i(n) has d occurrences of U or V with d<=k+i, its
  endpoint m satisfies m>=n. Consequently, for every H>=1
  and every positive n=-1 mod 2^H, n=0 mod 3^H, the equality
  S^i(n)=S^j(m) with m>=0 and BOTH 0<=i<=H and 0<=j<=H
  implies m>=n. The undirected S-graph ball of radius H about
  any such n therefore contains no smaller nonnegative integer.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T06:45:18Z
updated: 2026-10-26T06:45:18Z
---

# theory/models_computation/L5053_guarded_descent_valuation_barrier

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5053_guarded_descent_valuation_barrier/_proof|_proof]]: Dyadic integrality of affine constants and a preserved coefficient inequality prove the guarded valuation and horizon barriers.

[[theory/models_computation/L5053_guarded_descent_valuation_barrier/evidence/_index|evidence/]]: Exact first-return, valuation, graph-ball, inverse-block, greedy-cycle, and native control checks for the guarded descent analysis.

***

## Statement and scope

The map $S$ is exactly the first-return map of the $3x+1$ shortcut to the
positive integers $2\pmod3$, under $\psi(n)=3n+2$.
The [proof](_proof.md) verifies this interface and proves the valuation
obstruction for every valid inverse word.

For any prescribed horizon, the Chinese remainder theorem supplies
positive indices with no smaller point in their full guarded graph ball.
Thus a finite list of literal guarded words cannot supply descent at every
index. The common-future corollary bounds **both** depths; bounding only
one depth is not its hypothesis.

This theorem does not refute finite section dimension, a finite-state
algorithm with unbounded loops, or induction using words of unbounded
length. The [[research/basin_section_rigidity/guarded_repair|guarded repair
analysis]] records an inverse descent that bypasses arbitrarily long
forward odd runs, its control tests, and the remaining unbounded gap.

## Standing and verification

Author-recorded proof, tier 0. No independent review or Lean warrant is
claimed. The all-horizon conclusion rests on the proof, not finite tests.
From the repository root:

    uv run --no-sync python wiki/theory/models_computation/L5053_guarded_descent_valuation_barrier/evidence/main.py

The [evidence description](evidence/_index.md) specifies the exact finite
domains, controls, and limitations. Checks also fail normally under
`python -O`.

**Area frame.** The [[theory/models_computation/_index|models and computation
chapter]] supplies the context of exact guarded index operations.

## Roadmap

The stated obstruction has no remaining author proof gap. A successful
descent construction must handle unbounded valuations and avoid cancelling
forward/inverse detours; the linked research page states that open problem.
