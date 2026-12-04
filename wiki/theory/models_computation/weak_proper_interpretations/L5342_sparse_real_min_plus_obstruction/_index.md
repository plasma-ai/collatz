---
name: theory/models_computation/weak_proper_interpretations/L5342_sparse_real_min_plus_obstruction
desc: "Arbitrary-support finite real min-plus values cannot be both weak and canonically proper."
tags: []
sources: []
id: L5342
statement: |
  Let A0,A1 be finite-dimensional min-plus matrices with entries in R union {+infinity}, and let alpha,beta be initial and terminal weights with nonempty finite support. Suppose W(n)=alpha A_b(n) beta is finite for every positive integer n, where b(n) omits its actual leading binary 1. Then W cannot be both uniformly proper with |b(n)| and weak under W(2m)>=W(m), W(2m+1)>=W(3m+2) for every m>=1.
status: proved
tier: 0
lean: Collatz.L5342.claim
depends_on: [L5354]
created: 2026-10-27T03:07:43Z
updated: 2026-12-04T02:20:51Z
---

# theory/models_computation/weak_proper_interpretations/L5342_sparse_real_min_plus_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5342_sparse_real_min_plus_obstruction/_proof|_proof]]: Author argument with exact hypotheses, positive-integer comparisons, and explicit scope.

[[theory/models_computation/weak_proper_interpretations/L5342_sparse_real_min_plus_obstruction/evidence/_index|evidence/]]: Finite support monoids, terminal alignment, actual integer pairs, and exact swap identities.

***

## Meaning

Missing edges, reducible support, arbitrary real weights, and arbitrary terminal support are permitted. Properness first forces every trimmed cycle to have positive weight. The proof then matches an actual source support configuration to a minimal eligible rate and builds finite expanding integer comparisons with the same terminal word. No bounded or finite normalized-state hypothesis is used.

The support, common-entry-rate, and arithmetic smoothing arguments are developed in the proof rather than assumed from a guarded rewrite theorem. They are substantial author arguments requiring independent scrutiny before downstream reliance at a higher standing.

The related [[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_index|guarded sparse arctic argument]]
provides context for the support and finite-segment mechanisms. The proof
here re-derives them for the canonical weak consumer and uses an arbitrary
fixed parity prefix. It does not claim that this prefix satisfies the
guarded theorem's hypotheses.

## Standing and verification

Author-recorded, tier 0. The [proof](_proof.md) has no independent whole-statement examination. No proof of orbit boundedness or refutation of it is claimed. One adversarial reading of the proof, charged to break it, found no fault. It was not a review under the verification rules, no record of it is filed, and it gives no tier.

The declaration named in the `lean:` field, `Collatz.L5342.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, so the card stays author-recorded (tier 0). The Lean proof follows the proof's sections 1 to 6 and 8 but draws the parity words from independent bits that are odd with probability 3/4, using [[theory/models_computation/non_well_founded_loop_exclusion/L5354_biased_parity_block_mixing/_index|claim L5354]] for the near-uniformity of their high residue bits in place of the section 7 smoothing.

The finite evidence checks the stated identities and witnesses; it does not certify the universal prose argument. Run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5342_sparse_real_min_plus_obstruction/evidence/main.py`
from the repository root. Inputs are resolved relative to the checker, and the checks remain active under `python -O`.

## Roadmap

The stated result has no remaining mathematical gap at author standing. The [[research/models_computation/weak_proper_interpretations/_index|weak proper value construction]] remains open.
