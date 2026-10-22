---
name: theory/g2_divergence/L883_bounded_lift_mechanical_powers
desc: |
  Bounded nonzero lifts on growing actual mechanical cells require
  genuine powers of primitive words. One-copy bounded returns have
  an effective length ceiling, using a finite factor collision and
  L328. This restricts a proposed DEEP inventory; it supplies none.
tags: []
sources: []
id: L883
statement: |
  Let T(x)=(3x+1)/2 for odd positive integers and T(x)=x/2 for even
  positive integers. For a binary word w of length A>=1 and weight
  K>=1, let F_w(x)=(3^K x+c_w)/2^A and delta_w=2^A-3^K. Suppose
  a positive integer x actually follows w^r, r>=1, and define the
  nonzero integer lift y=(delta_w*x-c_w)/2^(r*A). Fix an integer
  C>=1 and assume |y|<=C. (a) If w=v^k, k>=2, then
  A<=2*log_2(C). Thus A>2*log_2(C) forces w primitive. (b) Suppose
  w is the canonical mechanical word whose ones are at positions
  floor(j*A/K), 0<=j<K, and x,T(x),...,T^A(x) are pairwise
  distinct. If r=1 and 3^K>2^A, then K<=6C and A<12C. If r=1
  and 3^K<2^A, then, with L=floor((A-1)/2),
  2^L < 6480*A^14*(A+C)+3*A. In particular A is effectively
  bounded in terms of C alone for every one-copy event. (c) For any
  binary word as above, r>=2 implies sign(y)=sign(delta_w).
  Consequently,
  on any fixed positive divergent orbit, a family of actual canonical
  mechanical events with A tending to infinity and 1<=|y|<=C
  eventually consists of primitive words with r>=2. This consequence
  does not assert existence, recurrence, a conductor-window bound,
  or any of the global CARRY hypotheses.
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-20T23:51:08Z
updated: 2026-10-20T23:56:19Z
---

# theory/g2_divergence/L883_bounded_lift_mechanical_powers

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L883_bounded_lift_mechanical_powers/_proof|_proof]]: Primitive-root lift factorization, the lift sign after two copies,
an expanding carry bound, and a finite factor-collision argument
combined with L328 for contracting one-copy mechanical returns.

[[theory/g2_divergence/L883_bounded_lift_mechanical_powers/evidence/_index|evidence/]]: Exact finite controls for mechanical coding, carry and height bounds,
primitive-root lifts, one-copy collisions, effective cutoffs and
the multi-copy boundary. No orbit-inventory or window-floor check.

***

**Scope.** This is a restriction on actual bounded-lift events, not a
construction of them. It removes the large one-copy bounded-return option
from the mechanical inventory in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/actual_power_inventory/_index|actual-power
attack]]. It also bounds the length of any nonprimitive parent under
the same lift bound. Neither conclusion follows from
maximality of a repetition alone.

The mechanical convention is the expansion of the lower exponent word
`e_i=floor(iA/K)-floor((i-1)A/K)` into `1 0^(e_i-1)`.
Equivalently its shortcut bits are
`ceil((i+1)K/A)-ceil(iK/A)`. Coprimality of `A,K` is not assumed.
The word is read before each shortcut step. Clauses (a) and (c) apply
to all binary words with positive weight, not only mechanical words.
The sign assertion needs at least two actual copies: the actual prefix
`10101` at `x=1` has `delta=5` and one-copy lift `y=-1`.

**Dependency roles.**
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the
effective two-sided irrationality measure]] used to bound the positive
gap `1-3^K/2^A` in the contracting one-copy case. Its tier-1 warrant
covers the derivation from Rhin's published Proposition, whose proof is
not reproduced here. The word coding, affine identities, finite factor
bound, parity congruence, two-copy sign, and event consequence are proved in
[_proof.md](_proof.md).

The finite collision is the same elementary mechanism as the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/escape_time_complexity_floor/_index|escape-time
complexity argument]], here applied inside one mechanical block after a
bounded-return estimate. The infinite balanced-word theorem L346 is
comparison material, not a premise; no whole-orbit balance is assumed.
No literature-wide novelty is claimed for the ingredients or their
finite form.

**Standing.** Author-recorded, tier 0, by Plasma AI. The only imported
number-theoretic result is the stated L328 measure. The exact finite
controls corroborate the coding and inequalities; they do not prove
Rhin's source theorem or supply an infinite-orbit inventory.

**How to verify.** Read the proof and, from the repository root, run
`uv run --no-sync python wiki/theory/g2_divergence/L883_bounded_lift_mechanical_powers/evidence/main.py`.
The evidence page states its finite domains and controls.

## Roadmap

The stated restriction is proved at author standing. The linked research
still owes cofinal actual primitive powers with bounded lifts on one fixed
orbit, and the same-event parent, shift, unreduced address and strict
physical-window lower bound. Clause (c) determines the lift-sign contribution
once such an event is chosen. This claim supplies no SAT or DEEP exclusion.
