---
name: theory/models_computation/L9886_uniform_lipschitz_readout_barrier
desc: "Balanced literal blocks exclude a fixed positive native descent margin for uniformly Lipschitz recovery of finitely many additive ternary readouts."
tags: []
sources: []
id: L9886
statement: |
  Let U be the positive ternary units and T the halted shortcut 3n+1 map.
  Let f(n) consist of any finite-range data q(n), bitlen(n), and finitely
  many valuations v2(n-p) at fixed two-adic centers, all defined on U. Let W
  be finitely many real additive readouts of complete finite ternary DFAs
  on canonical words, in either reading direction, with finite boundary
  weights. If Psi(f,.) is Lambda-Lipschitz in the maximum norm with one
  finite Lambda independent of f, there is no delta>0 such that
  Psi(f(n),W(n))-Psi(f(T(n)),W(T(n)))>=delta for every n in U above one.
  No lower-bound hypothesis is needed. In particular this excludes a scalar
  rank on a fixed discrete lattice, but does not assert a nonlinear
  lexicographic-tuple exclusion.
status: proved
tier: 0
lean: Collatz.L9886.claim
depends_on: []
created: 2026-10-28T04:00:00Z
updated: 2026-11-10T01:57:08Z
---

# theory/models_computation/L9886_uniform_lipschitz_readout_barrier

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9886_uniform_lipschitz_readout_barrier/_proof|_proof]]: Author-recorded argument, with exact scope and remaining limitations.

[[theory/models_computation/L9886_uniform_lipschitz_readout_barrier/joint_windows|joint_windows]]: Elementary counting bounds for two digit windows, including the transition between low, high and separated positions.

[[theory/models_computation/L9886_uniform_lipschitz_readout_barrier/literal_climbs|literal_climbs]]: One composed parity residue and a canonical mantissa interval fix all actual endpoint guards while producing growing ternary tails.

[[theory/models_computation/L9886_uniform_lipschitz_readout_barrier/periodic_tails|periodic_tails]]: Exact dyadic remainder counts and extremal block bounds control periodic readout rates without a reset assumption.

[[theory/models_computation/L9886_uniform_lipschitz_readout_barrier/word_concentration|word_concentration]]: Finite Poisson equations, extremal block costs and joint digit-window counts give a uniform sublinear head error.

***

The [proof](_proof.md) balances long even descents and odd climbs on
one ordinary integer. At two endpoints the local data agree while all
additive readout displacements are smaller than any fixed multiple of
their native separation. Uniform Lipschitzness contradicts strict payment.

**Standing: author-recorded, tier 0.** The analytic estimates and literal
construction are retained here. They have not received an independent
examination. The declaration named in the `lean:` field,
`Collatz.L9886.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the tier stays author-recorded (tier 0).
The finite native witness is corroboration, not an asymptotic proof or a
proof of Collatz.

The auxiliary [joint-window estimate](joint_windows.md),
[deterministic concentration argument](word_concentration.md), and
[periodic-tail estimate](periodic_tails.md) are restated self-containedly
from the elementary derivations associated with L7716. No min-plus or
random-orbit mixing premise is consumed.

## Verification

Read the proof and its three analytic supporting pages. The native finite
witness is replayed by [[theory/models_computation/L9884_joint_halving_reserve/_index|L9884’s evidence driver]]. That input is
not a premise of the universal limiting argument.

## Roadmap

The scalar theorem is author-proved. Unbounded slopes, quadratic count
interactions, and finite lexicographic tuples of nonlinear coordinates
are outside its hypotheses; the [[research/models_computation/nonlinear_divisibility_reserves/_index|joint reserve sketch]] attacks those distinctions.
