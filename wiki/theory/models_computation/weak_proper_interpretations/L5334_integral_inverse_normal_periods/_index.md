---
name: theory/models_computation/weak_proper_interpretations/L5334_integral_inverse_normal_periods
desc: "Actual integer inverse segments whose rational binary periods approach fair Bernoulli uniformly in the numerator."
tags: []
sources: []
id: L5334
statement: |
  For fixed binary words p,v,s with l=|v|>0, write n_k=value(1pv^ks)=A*2^(lk)+B. On any infinite set of indices with 3 not dividing n_k, each fixed depth t admits a fixed j and an infinite subset such that x_k=2^t(2^j*n_k+1)/3^t-1 is a positive unit for all sufficiently large k and makes t odd shortcut steps followed by j even steps to n_k. For sufficiently large t, b(x_k) has bounded beginning and ending pieces around the periodic binary expansion of 2^(t+j)*A/3^t. The stationary period measures tend to fair Bernoulli as t tends to infinity, uniformly in the unit numerator; the bounds on the end pieces may depend on t.
status: proved
tier: 0
lean: Collatz.L5334.claim
depends_on: []
created: 2026-10-27T00:20:00Z
updated: 2026-11-10T01:57:08Z
---

# theory/models_computation/weak_proper_interpretations/L5334_integral_inverse_normal_periods

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5334_integral_inverse_normal_periods/_proof|_proof]]: Author proof with exact hypotheses, integral comparisons, and stated limits.

[[theory/models_computation/weak_proper_interpretations/L5334_integral_inverse_normal_periods/evidence/_index|evidence/]]: Exact finite arithmetic, structural identities and negative controls; the universal proof remains a prose argument.

***

## Statement and conventions

C(n)=n/2 for even n and (3n+1)/2 for odd n. The canonical word b(n)
omits the actual leading binary 1. The frontmatter states the arithmetic
lemma, including the order of its limits. The inverse sources and all
intermediate values are positive and coprime to 3 once k is large.

The lemma supplies observable spectral bounds for nonnegative, quadratic
and max-plus values. It does not assert that any such value is proper,
nor that a sampled sequence is one infinite Collatz orbit.


## Standing and verification

Author-recorded, tier 0. The [proof](_proof.md) has no independent
whole-statement examination. Its finite evidence tests the explicitly
described identities and examples; it does not verify the asymptotic proof.
From the repository root run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5334_integral_inverse_normal_periods/evidence/main.py`.
The checker also works under `python -O` and resolves inputs relative to
its own file. It uses no solver or cached success record. The
declaration named in the `lean:` field, `Collatz.L5334.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier stays as recorded (tier 0).

## Roadmap

The stated result has no remaining mathematical gap at author standing.
The [[research/models_computation/weak_proper_interpretations/_index|boundedness construction]] remains open.
