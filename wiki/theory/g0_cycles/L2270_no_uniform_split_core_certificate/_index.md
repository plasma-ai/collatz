---
name: theory/g0_cycles/L2270_no_uniform_split_core_certificate
desc: "Explicit primitive near and far A/B words whose every cyclic split fails the original core certificate, with exact initial-cell and delayed-tail repairs."
tags: []
sources: []
id: L2270
statement: |
  Put A(Y)=(531441Y+607537)/131072 and
  B(Y)=(59049Y+70025)/65536. There exist primitive mixed cyclic
  A/B words W, with positive conductor D=2^a-3^v and v>=60,
  for which every split of every cyclic rotation into nonempty P,Q
  has nonzero kappa=c_P*(q_Q-p_Q)-c_Q*(q_P-p_P), and its full
  2/3-free core K fails 2^(95v)>[720^2*K^2*v^30]^30. Here
  a counts 17 per A and 16 per B, and v counts 12 per A and
  10 per B. Explicit witnesses have (v,a)=(2408448,3817472)
  and (4793996,7598304); the latter satisfies 0<D<2^(a-1).
status: proved
tier: 0
depends_on: []
created: 2026-10-26T12:38:12Z
updated: 2026-10-26T12:38:12Z
---

# theory/g0_cycles/L2270_no_uniform_split_core_certificate

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2270_no_uniform_split_core_certificate/_proof|_proof]]: Actual cyclic phase differences, exact valuations from shared contexts, and dyadic separation of two complete counterwords.

[[theory/g0_cycles/L2270_no_uniform_split_core_certificate/evidence/_index|evidence/]]: Complete word inputs, exact cyclic contexts and dyadic phase enclosures, full-core repair pairs, and sign and multiplier controls.

***

The [proof](_proof.md) refutes the uniform favorable-split assertion, including
its restriction to near cells. A finite cyclic-context check bounds both
small-prime valuations for every phase pair. Exact dyadic enclosures separate
all phases and yield a lower bound on every full core. Neither a chosen split
nor a sampled set of pairs carries the conclusion.

**Scope.** The sufficient certificate in
[[theory/g0_cycles/L2906_unequal_seed_regrouping_nonintegrality/_index|L2906 remains valid for pairs that satisfy it]].
This result refutes its proposed uniform supplier. Both displayed rational
words have nonintegral closure. Their
[[research/g0_cycles/small_seed_return_composition/split_certificate_failure|exact initial-cell and delayed-tail repairs]]
exclude specified recursive families under the qualified L328 consequence.
Thus they do not refute that repaired supplier, or give an integer cycle.
Both also pass a sharper certificate retaining 3^(2v), whose conditional
consumer and exact first tests are recorded in the same research argument.

**Standing.** Author-recorded, tier 0. The proof uses a required finite exact
computation and elementary algebra, with no external logarithm premise. No
independent audit, Lean warrant, K strength, or change to L526 is claimed.
Only the separate analytic repairs consume L328, whose published-source
proof qualification remains in force.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2270_no_uniform_split_core_certificate/evidence/main.py`.
It reads both complete words, checks every cyclic context and macro phase,
proves the all-pair core bounds, and recomputes the repair pairs. It also
checks the valuation formulas, three finite successful near-cell calibrations,
and the signed and alternate-multiplier controls.

## Roadmap

The all-splits counterexamples have no remaining author-level mathematical
gap. The repaired uniform supplier and the separate representation of arbitrary
original cycle intervals by this alphabet remain open in the
[[research/g0_cycles/small_seed_return_composition/split_certificate_failure|revised selection argument]].
