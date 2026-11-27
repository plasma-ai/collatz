---
name: theory/models_computation/weak_proper_interpretations/L5304_quartic_subsequence_properness_obstruction
desc: "Exact rational identities exclude all real subsequence potentials of degree at most four."
tags: []
sources: []
id: L5304
statement: |
  For the alphabet {f,t,0,1,2}, let N_p(w) count scattered occurrences of p and let P(w)=c_empty+sum_{1<=|p|<=4} c_p N_p(w), with arbitrary real coefficients. If P is nonincreasing at every canonical occurrence of each of the eleven rules specified in L5300, then P(t^k) does not tend to positive infinity. Consequently P is not uniformly proper on canonical binary words.
status: proved
tier: 0
depends_on: ["L5300"]
created: 2026-10-26T16:30:00Z
updated: 2026-10-26T19:30:38Z
---

# theory/models_computation/weak_proper_interpretations/L5304_quartic_subsequence_properness_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5304_quartic_subsequence_properness_obstruction/_proof|_proof]]: Leading-context degree bounds and four exact Farkas identities force a nonproper pure-t pump.

[[theory/models_computation/weak_proper_interpretations/L5304_quartic_subsequence_properness_obstruction/elementary_subcases|elementary_subcases]]: Order-insensitive weak values fail properness, and every real quadratic weak subsequence potential is constant.

[[theory/models_computation/weak_proper_interpretations/L5304_quartic_subsequence_properness_obstruction/evidence/_index|evidence/]]: Exact input and independent row reconstruction for all four quartic dual identities.

***

## Scope and dependency roles

[[theory/models_computation/weak_proper_interpretations/L5300_weak_properness_consumer/_index|L5300 fixes the eleven canonical rule contexts]]. Coefficients
are arbitrary real numbers; neither a coefficient box nor a bound on the
contexts is part of the theorem. Constants cancel from all inequalities.

The [proof](_proof.md) reduces nonproperness to four exact rational linear
identities. Its polynomial degree lemma justifies the leading-context rows.
[Elementary subcases](elementary_subcases.md) give the order-insensitive
obstruction and the stronger fact that every quadratic weak member is constant.

## Standing

Author-recorded, tier 0, with exact executable certificate checks. The checker
is structurally different from the discovery counter: it enumerates index
subsets instead of propagating streaming counts. This is an author check,
not an independent review or a verification tier.

## How to verify

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5304_quartic_subsequence_properness_obstruction/evidence/main.py`.
It reconstructs every row and verifies all four identities over rational
arithmetic. The separately justified degree reduction is in the proof.
No optimizer status is accepted as a certificate.

## Roadmap

The degree-four exclusion is complete as recorded. The stronger
[[theory/models_computation/weak_proper_interpretations/L5309_all_degree_subsequence_collapse/_index|all-degree collapse theorem]]
removes mixed coefficients as well as pure-t coefficients in every finite
degree. The exact quartic certificates remain valid finite arguments;
their proof does not depend on that stronger result.
