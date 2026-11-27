---
name: theory/models_computation/weak_proper_interpretations/L5340_zero_rate_bounded_word
desc: "Zero fair rate and bounded concatenation defect force a bounded infinite prefix path."
tags: []
sources: []
id: L5340
statement: |
  Let V map finite binary words to R^r, with V(empty)=0 and a uniformly bounded Euclidean concatenation defect. If E V(U_N)/N tends to zero for uniform length-N words, some infinite binary word has all prefix values in a bounded set. Consequently a uniformly proper finite min/max lattice expression in scalar functions of bounded concatenation defect has strictly positive fair lattice rate.
status: proved
tier: 0
lean: Collatz.L5340.claim
depends_on: []
created: 2026-10-27T03:07:43Z
updated: 2026-11-22T20:45:43Z
---

# theory/models_computation/weak_proper_interpretations/L5340_zero_rate_bounded_word

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5340_zero_rate_bounded_word/_proof|_proof]]: Author argument with exact hypotheses, positive-integer comparisons, and explicit scope.

[[theory/models_computation/weak_proper_interpretations/L5340_zero_rate_bounded_word/evidence/_index|evidence/]]: Exact pattern-count defects and bounded words illustrating the vector lemma.

***

## Meaning

The bounded path is deterministic after a finite collection of inward blocks has been chosen. Finite-dimensional separation and a scalar rigidity estimate replace any recurrence premise. The consequence applies even when none of the individual coordinates is proper. An infinite family is outside the statement.

## Standing and verification

Author-recorded, tier 0. The [proof](_proof.md) has no independent whole-statement examination. The declaration named in the `lean:` field, `Collatz.L5340.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, and the tier stays as recorded. No proof of orbit boundedness or refutation of it is claimed.

The finite evidence checks the stated identities and witnesses; it does not certify the universal prose argument. Run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5340_zero_rate_bounded_word/evidence/main.py`
from the repository root. Inputs are resolved relative to the checker, and the checks remain active under `python -O`.

## Roadmap

The stated result has no remaining mathematical gap at author standing. The [[research/models_computation/weak_proper_interpretations/_index|weak proper value construction]] remains open.
