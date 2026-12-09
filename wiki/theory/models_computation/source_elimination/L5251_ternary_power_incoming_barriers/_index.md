---
name: theory/models_computation/source_elimination/L5251_ternary_power_incoming_barriers
desc: "Powers of three have no smaller direct quotient parents, and their other fiber endpoint needs more than d+1 inverse odd letters."
tags: []
sources: []
id: L5251
statement: "For every odd integer d>=1, pi(3^d) has no direct Q predecessor p with rho(p)<3^d+1, for any incoming valuation. For every integer d>=1, any positive integer m<3^d whose shortcut trajectory reaches (3^(d+1)+1)/2 uses more than d+1 odd steps, with no bound on its total clock. Here pi, Q and rho are the positive burst-fiber quotient and canonical rank defined in the proof."
status: proved
tier: 0
lean: Collatz.L5251.claim
depends_on: []
created: 2026-10-26T17:30:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/source_elimination/L5251_ternary_power_incoming_barriers

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5251_ternary_power_incoming_barriers/_proof|_proof]]: All direct incoming valuations and an unrestricted-clock inverse odd-count boundary.

***

The [proof](_proof.md) is author-recorded, tier 0. The inverse boundary depends on integrality of a transported shadow. Paths with more odd letters are not excluded.

**Standing.** The declaration named in the `lean:` field,
`Collatz.L5251.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide).
No `Fidelity.lean` pins and no independent whole-statement fidelity audit
of that declaration are retained, so the tier stays as recorded.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/_index|source-elimination argument]] states the consumer,
the failed suppliers and the exact remaining extinction problem.
The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|finite evidence account]] separates
exact regression checks from the universal deductions.

From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/main.py

## Roadmap

The stated incoming-parent and inverse-depth barriers for powers of three are closed at author standing (tier 0), with `Collatz.L5251.claim` landed in the Lean corpus.

- [ ] Independent adversarial verification (tier 1) or whole-statement fidelity audit with a non-author clean Lean gate (tier 2).
- [ ] Address longer inverse paths and the global extinction problem in [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/_index|the source-elimination sketch]].
