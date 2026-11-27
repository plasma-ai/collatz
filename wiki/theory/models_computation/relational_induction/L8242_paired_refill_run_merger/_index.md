---
name: theory/models_computation/relational_induction/L8242_paired_refill_run_merger
title: "An original-priced merger through arbitrary compound refill runs"
desc: "A seven-state paired carry certificate produces mergers at unbounded altitude before physical descent."
id: L8242
statement: >-
  For the shortcut 3x+1 map let V=OOOOEOOOEEE, B=EO V^5, rho=2187/2048 and let P,Q,R_0,...,R_6 be the literal words specified in Conventions. For every r>=37, t>=0 and positive odd integer w with 2^(11r+3)w=47 mod27 such that OOE V^r B^(7t) P is native at n=(2^(11r+3)w-47)/3, the integer h=(8n+27)/9 satisfies 0<h<n and its native word OOEO V^r (R_0...R_6)^t Q reaches the same point x. Every nonempty source prefix exceeds n and x/n>(3^54/2^89)rho^r(3^36/2^57)^(7t). Such w exist for every r,t. The paired run uses exact affine carries and a finite integer valuation counter for each maximal B run; it supplies no global exit trace.
status: proved
tier: 0
lean: Collatz.L8242.claim
depends_on: []
created: 2026-10-28T01:11:29Z
updated: 2026-11-23T20:33:20Z
---

# An original-priced merger through arbitrary compound refill runs

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8242_paired_refill_run_merger/_proof|_proof]]: An exact seven-state word certificate preserves an original smaller head through arbitrary finite compound refill runs.

***

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md). The declaration named in the `lean:` field,
`Collatz.L8242.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). Its
module has no `Fidelity.lean` pins, and no independent whole-statement
fidelity audit of that declaration is retained (no report, grade or decision
record naming its subject date, paths, scope and verdict), so the card is
author-recorded (tier 0). No independent verification or solution of the
Collatz conjecture is claimed.

**Scope.** For the shortcut 3x+1 map let V=OOOOEOOOEEE, B=EO V^5, rho=2187/2048 and let P,Q,R_0,...,R_6 be the literal words specified in Conventions. For every r>=37, t>=0 and positive odd integer w with 2^(11r+3)w=47 mod27 such that OOE V^r B^(7t) P is native at n=(2^(11r+3)w-47)/3, the integer h=(8n+27)/9 satisfies 0<h<n and its native word OOEO V^r (R_0...R_6)^t Q reaches the same point x. Every nonempty source prefix exceeds n and x/n>(3^54/2^89)rho^r(3^36/2^57)^(7t). Such w exist for every r,t. The paired run uses exact affine carries and a finite integer valuation counter for each maximal B run; it supplies no global exit trace.

**Conventions.** The words P,Q are the `pair_merger` words and R_i are the ordered
`first_blocks` in the shared witness file. Their exact guard and carry
identities are displayed in the proof.

The shared exact input is
`wiki/research/models_computation/relational_induction/paired_refill/evidence/assets/words.json`.

**Consumer.** [[research/models_computation/relational_induction/paired_refill/_index|The paired-refill calculus]]
uses this result at its displayed scope and retains the open complete
guard-coverage and decreasing-trace obligations.

## Evidence

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/paired_refill/evidence/main.py
```

[[research/models_computation/relational_induction/paired_refill/evidence/_index|The exact evidence specification]]
distinguishes finite word certificates and calibrations from the mathematical
arguments that establish the unbounded quantifiers.

## Roadmap

The displayed proposition is complete at author standing. The linked
research explains the remaining coverage and trace problem; this card
asserts no solution of that problem.
