---
name: theory/spine_potential/paid_excursion/L9017_unique_primitive_ancestry
desc: "Unique primitive factorization and disjoint ancestry under a nonrepeating future."
tags: []
sources: []
id: L9017
statement: |
  Every finite native-three parity word with all nonempty prefix coefficients
  greater than one has exactly one factorization into primitive words.
  In the positive primitive graph of L9003, if the forward orbit of z
  never repeats a state, the ancestor sets of its distinct direct
  primitive predecessors are disjoint. Including z itself, the ancestor
  count obeys A(z)=1+sum_p A(p)<=z. No exponential rank price is asserted.
status: proved
tier: 0
lean: Collatz.L9017.claim
depends_on: [L9003]
created: 2026-10-28T00:00:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/spine_potential/paid_excursion/L9017_unique_primitive_ancestry

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9017_unique_primitive_ancestry/_proof|_proof]]: Author proof of L9017 with its native admission hypotheses.

***

Author-recorded result; no independent verification is asserted.
Read [the proof](_proof.md). The statement does not supply the open
uniform source price. The declaration named in the `lean:` field,
`Collatz.L9017.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); no
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the tier stays as recorded (tier 0). The Lean
proof uses L9003.

## Verification

From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/arithmetic/admission/evidence/main.py`.
The [[research/spine_potential/paid_excursion/arithmetic/admission/evidence/_index|evidence owner states the exact finite coverage]].
Finite tests do not replace the mathematical proof.

## Roadmap

The stated implication is proved at author standing. The
[[research/spine_potential/paid_excursion/arithmetic/admission/ancestry|admission analysis explains the unpaid price and tested repairs]].

**Dependency role.** [[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_index|L9003 supplies the positive primitive graph and strict increase of every edge]].
