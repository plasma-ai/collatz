---
name: theory/models_computation/weak_proper_interpretations/L5336_real_max_plus_obstruction
desc: "No finite real max-plus recognizable canonical value is both weak and uniformly proper, even with arbitrary missing edges and support."
tags: []
sources: []
id: L5336
statement: |
  For finite-dimensional max-plus matrices F,T with entries in R union {-infinity} and arbitrary initial and terminal weights in that set, suppose W(n)=alpha*A_b(n)*beta is finite for every positive integer. If W(n)>=W(C(n)) for every n>=2, then min_{|b(n)|=N} W(n) does not tend to positive infinity. Missing digit edges and restricted initial or terminal support are allowed; +infinity entries are excluded.
status: proved
tier: 0
lean: Collatz.L5336.claim
depends_on: ["L5334"]
created: 2026-10-27T00:20:00Z
updated: 2026-12-04T02:20:51Z
---

# theory/models_computation/weak_proper_interpretations/L5336_real_max_plus_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5336_real_max_plus_obstruction/_proof|_proof]]: Author proof with exact hypotheses, integral comparisons, and stated limits.

[[theory/models_computation/weak_proper_interpretations/L5336_real_max_plus_obstruction/evidence/_index|evidence/]]: Exact finite arithmetic, structural identities and negative controls; the universal proof remains a prose argument.

***

## Exact scope

All products and sums in the statement use max-plus arithmetic, in row
reading order. The exclusion covers real and algebraic weights in every
finite dimension, including sparse graphs. It is not conditional on the
support or rate interfaces of L5302. Those older conditional results
remain true within their hypotheses.

The proof uses an integral inverse-period comparison, a finite zero-path
cover, and two equal-length return words to satisfy arbitrarily deep
3-adic congruences while retaining an accepted high-weight path. Every
contradiction uses a finite segment of an actual positive integer.


## Standing and verification

Author-recorded, tier 0. The [proof](_proof.md) has no independent
whole-statement examination. Its finite evidence tests the explicitly
described identities and examples; it does not verify the asymptotic proof.
One adversarial reading of the proof, charged to break it, found no
fault. It was not a review under the verification rules, no record of
it is filed, and it gives no tier.
From the repository root run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5336_real_max_plus_obstruction/evidence/main.py`.
The checker also works under `python -O` and resolves inputs relative to
its own file. It uses no solver or cached success record. The
declaration named in the `lean:` field, `Collatz.L5336.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier stays as recorded (tier 0).

## Roadmap

The stated result has no remaining mathematical gap at author standing.
The [[research/models_computation/weak_proper_interpretations/_index|boundedness construction]] remains open.
