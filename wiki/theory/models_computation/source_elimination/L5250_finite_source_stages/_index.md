---
name: theory/models_computation/source_elimination/L5250_finite_source_stages
desc: "Canonical-rank source normalization has summable finite-stage corrections and an exact residual limit."
tags: []
sources: []
id: L5250
statement: "Let Q, rho, a, L, and the increasing deterministic catalogue N_K be as defined in the proof: A/B mergers, all incoming D folds, the guarded two-burst merger, and at most K induced returns ending at absorption or at rank at most (8/9) of the initial rank. With b_0=a and b_K=N_K b_(K-1), every finite J has b_J>=0 and H_J in ell1 with a-b_J=(I-L)H_J. The original log-square moment is at most 66. The sequence b_J converges in ell1 to b_infinity>=0, whose mass is exactly the original a-mass of Q-nonterminating states. Consequently residual extinction is equivalent to termination of every positive integer."
status: proved
tier: 0
lean: Collatz.L5250.claim
depends_on: [L5150, L5151]
created: 2026-10-26T17:30:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/source_elimination/L5250_finite_source_stages

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5250_finite_source_stages/_proof|_proof]]: Exact rank-contracting mergers, summable logarithmic costs, and the original-source residual limit.

***

The [proof](_proof.md) is author-recorded, tier 0. The finite-stage theorem and limit identification do not prove extinction. The proof defines every local rule and retains all unequal clocks and original source labels.

**Standing.** The declaration named in the `lean:` field, `Collatz.L5250.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide); its proof uses the Lean modules of L5150 and L5151. No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, so the card stays author-recorded (tier 0).

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/_index|source-elimination argument]] states the consumer,
the failed suppliers and the exact remaining extinction problem.
The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|finite evidence account]] separates
exact regression checks from the universal deductions.

From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/main.py

## Roadmap

The stated finite-stage normalization summability and residual-limit identification are closed at author standing (tier 0), with `Collatz.L5250.claim` landed in the Lean corpus.

- [ ] Independent adversarial verification (tier 1) or whole-statement fidelity audit with a non-author clean Lean gate (tier 2).
- [ ] Resolve the global residual-extinction problem in [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/_index|the source-elimination sketch]].
