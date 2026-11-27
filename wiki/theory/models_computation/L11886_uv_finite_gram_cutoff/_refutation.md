---
name: theory/models_computation/L11886_uv_finite_gram_cutoff/_refutation
desc: "A retained U/V word violates the finite Gram cutoff even after row-lattice saturation."
tags: []
sources: []
created: 2026-10-29T22:46:01Z
updated: 2026-10-29T22:46:01Z
---

# theory/models_computation/L11886_uv_finite_gram_cutoff/_refutation

***

Put U=(0011)^3 and V=(001011)^2. The accepted input in the research
owner's evidence/assets/uv_witness.json is a list of 300 U/V selectors,
so its word has 3600 digits. Take m=1200,n=2400 and form Q from every
required digit difference. The evidence recomputes the exact positive
integer G=det(QQ^T) and two displayed maximal column minors.

Their determinant gcd is I=236925. The index t of the Q row lattice in
its saturation divides every maximal minor, hence t|I. The primitive
orthogonal-lattice identity in L11884 gives

    det(Lambda)^2=G/t^2>=G/I^2.

Exact integer arithmetic on the retained witness verifies

    G*9^(4m)>I^2*8^(6m).

This is the refutation. The resulting lower bound on
(det(Lambda)^2)^(1/m) is 40.8610326200..., exceeding 8^6/9^4,
which is 39.9548849260.... The raw Gram rate is 41.7125771126....
The integer inequality, not these decimals, is the certificate.

The same full word's least positive source and endpoint are retained and
recomputed. Every native guard is checked at that one source; its B is
strictly below one. Thus this finite word refutes the claimed all-scale
symbolic inequality. It refutes neither an eventual bound for an individual
infinite tape, nor a bound with a prefactor, favorable-scale claims, or an
arithmetic bound restricted to a hypothetical eternal positive original.
No full Hermite calculation or estimated saturation is used.
