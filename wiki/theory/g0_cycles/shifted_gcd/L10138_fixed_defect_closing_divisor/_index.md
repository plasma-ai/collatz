---
name: theory/g0_cycles/shifted_gcd/L10138_fixed_defect_closing_divisor
title: "L10138: Full closing divisor for a repeated block with a fixed defect"
desc: "A full affine commutator bounds cyclic cancellation, computes a huge word's exact gcd, and leaves arbitrary-word factor selection open."
tags: []
sources: []
id: "L10138"
statement: "For a normalized literal cyclic word J F^t with nonempty blocks F,J and t>=1, write F(v)=(a*v+b)/c and J(v)=(A*v+B)/C using the exact unit-trial intercepts, where a,A are powers of three and c,C powers of two. Put D=C*c^t-A*a^t>0, N=a^t*B+C*b*(c^t-a^t)/(c-a), L=(c-a)*B+(A-C)*b, tau=gcd(D,N), d0=D/tau. Then (c-a)*N-b*D=a^t*L, tau divides L and D/gcd(D,L) divides d0. If L is nonzero, d0>=D/|L_23|, where L_23 removes factors two and three. Ordinary closure at trial d requires D|d*L. For fixed F,J with a<c and L nonzero, d0 grows at least exponentially with t. If both blocks are nonempty and the full positive literal word is primitive, L is nonzero. A modular formula computes tau without constructing D. For H=2, J the coast word (2,2,24,1,2), F the balanced 4563-coast word of total length 15601, and t=322522, it yields tau=1 and d0=q=2^7975001535-3^5031665753, G=6. No uniform factor-selection or denominator bound over all primitive words is asserted."
status: proved
tier: 0
depends_on: ["L2731", "L10137"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:45:14Z
---

# L10138: Full closing divisor for a repeated block with a fixed defect

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10138_fixed_defect_closing_divisor/_proof|_proof]]: Full commutator identity, the zero-defect exception and exact modular cancellation of a compressed literal word.

[[theory/g0_cycles/shifted_gcd/L10138_fixed_defect_closing_divisor/evidence/_index|evidence/]]: Exact commutator identities, compressed full gcd, changed-map controls and five fixed-word selection tests.

***

The [proof](_proof.md) keeps the entire closing numerator, including
its prime-power cancellation. This is a full-block version of
[[theory/g0_cycles/shifted_gcd/L2734_rotation_defects/_index|rotation-defect divisibility]],
not a claim that arbitrary local swaps preserve the gcd.

**Dependency role.** [[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|The normalization]]
identifies d0 with the ordinary clearing denominator and gives G/(2q)=M/d0.
[[theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/_index|The compressed-cycle certificate]]
supplies positivity and primitivity of the specific large word used below;
the abstract commutator identity does not require that example.

The exact large-word calculation strengthens the nonintegrality
certificate for [[theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/fixed_floors|the fixed-floor countermodel]].
For fixed blocks the commutator is constant, whereas the full divisor
grows. This does not give a uniform power saving when the blocks vary;
[[theory/g0_cycles/shifted_gcd/L10134_primitive_cyclic_gcd_factors/_index|primitive near-full cancellation]]
remains a control against that stronger assertion.

**Standing.** Proved at author-recorded tier 0. There is no independent
review or Lean warrant. [The evidence](evidence/_index.md) checks the
compressed calculation and five fixed-word first tests.

## Roadmap

An arbitrary high word still needs a cyclic factorization with
|L_23|<=D/M, or another full intersection bound forcing d0>=M.
The five retained successes are not a uniform cover. No strictly
weaker keystone status is claimed for this selection problem.
