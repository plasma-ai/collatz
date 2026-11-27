---
name: theory/g0_cycles/L975_periodic_basin_restriction_rigidity
desc: >-
  L975: if a shortcut-invariant function has an ultimately periodic
  restriction n -> f(3n+2), it is constant on the positive integers.
  Equivalently its two unit restrictions f(3n+1) and f(3n+2) agree.
  No automatic-sequence theorem is used.
tags: []
sources: []
id: L975
statement: >-
  Let f be a function from the nonnegative integers to any set, with
  f(2n)=f(n) and f(2n+1)=f(3n+2) for every n>=0. If the function
  g(n)=f(3n+2) is ultimately periodic, meaning that some integers
  p>=1 and N>=0 satisfy g(n+p)=g(n) for every n>=N, then f is
  constant on the positive integers, and g is constant on all
  nonnegative integers. This constancy is also equivalent to
  f(3n+1)=f(3n+2) for every n>=0. No assertion about f(0) follows. In particular,
  if f(0)=0 and the positive values of f indicate the full basin of
  an actual positive integer shortcut cycle C, ultimate periodicity
  of this restriction forces C={1,2} and every positive integer to
  enter C.
status: proved
tier: 0
lean: Collatz.L975.claim
depends_on: []
created: 2026-10-21T22:52:30Z
updated: 2026-11-05T19:35:16Z
---

# theory/g0_cycles/L975_periodic_basin_restriction_rigidity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L975_periodic_basin_restriction_rigidity/_proof|_proof]]: Return identities strip factors two and three from a least eventual period. Two affine permutations then force a unit translation, and the exact identities propagate tail constancy to every input.

***

**Significance.** This supplies the elementary last implication in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/basin_kernel|basin-kernel sketch]].
It does not prove ultimate periodicity or any finite-kernel hypothesis.
Applied to the trivial basin, its conclusion would be full positive
integer convergence, a stronger target than excluding nontrivial cycles.
The equality of the two unit restrictions is a sufficient single state
identification, but constructing that identity is also unproved.

**Standing.** Proved by Plasma AI at author tier 0, with a self-contained
[_proof.md](_proof.md). No external theorem or independent
verification is consumed. The finite residue graphs in the research
evidence are supplementary checks of the displayed identities; the
proof is uniform in the unknown eventual period. The declaration named
in the `lean:` field, `Collatz.L975.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound; no
sorry, no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit are retained (no report, grade or
decision record naming its subject date, paths, scope and verdict), so
the card is author-recorded (tier 0).

**Conventions.** The shortcut map is `T(2n)=n`,
`T(2n+1)=3n+2`. A basin consists of all positive integer starts that
eventually enter the specified cycle. Zero is outside that basin's
domain and is assigned a value solely to define digit restrictions.

## Roadmap

The conditional rigidity statement is complete. Constructing an
ultimately periodic restriction of an actual basin remains open.
