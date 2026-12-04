---
name: theory/models_computation/weak_proper_interpretations/L8287_binary_subsequence_degree_four_obstruction
desc: "Subsequence states through degree four cannot make length plus a squared norm weak on every odd Collatz edge."
tags: []
sources: []
id: L8287
statement: |
  Remove the leading one from the canonical binary numeral of n, and let
  S_w(n) count its ordered scattered occurrences of the binary word w,
  with S_empty(n)=1. For any finite real dimension and any vector
  coefficients c_w for words of length at most four, put
  z(n)=sum_w c_w S_w(n) and W(n)=floor(log_2 n)+||z(n)||^2.
  Some odd integer n>=3 satisfies W((3n+1)/2)>W(n). Consequently no
  affine digit representation whose homogeneous maps B_b=I+N_b have
  every product of five N-matrices zero supplies a weak value of this
  form. The norm may be any fixed positive definite quadratic norm.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:25:00Z
updated: 2026-10-27T20:29:14Z
---

# theory/models_computation/weak_proper_interpretations/L8287_binary_subsequence_degree_four_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8287_binary_subsequence_degree_four_obstruction/_proof|_proof]]: Leading long-ones profiles reduce to exact finite covariance and scalar contradictions.

[[theory/models_computation/weak_proper_interpretations/L8287_binary_subsequence_degree_four_obstruction/evidence/_index|evidence/]]: Exact rational covariance and scalar-tail certificates, with finite numeral interface checks.

***

The [proof](_proof.md) uses actual finite long-ones suffixes. Their leading
vector profile is forced to be constant by three positive rational
covariance identities. The next coefficient would give a scalar profile
contradicted by sixteen positive rationally weighted comparisons. The
required inputs are retained in `evidence/assets/certificates.json`.

This excludes a specified critical class in the
[[research/models_computation/weak_proper_interpretations/signed_affine_construction|signed affine construction]].
It does not exclude higher-degree subsequence states, arbitrary unipotent
pairs, noncommuting rotations, or singular affine maps. General critical
affine maps need not have a jointly nilpotent increment algebra.

## Standing and verification

Author-recorded proof, tier 0. No independent review or Lean verification
is claimed. The finite identities are checked by exact rational arithmetic
without a solver. The all-word coefficient reduction is the written proof;
the executable also checks its finite counting and integer interfaces.

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L8287_binary_subsequence_degree_four_obstruction/evidence/main.py`.

## Roadmap

The stated exclusion has no remaining mathematical gap. Constructing the
four actual joint invariant sets in the linked research remains open.

## Integrality and controls

Every suffix begins at an actual positive integer with its leading one.
The comparison m to 3m+2 concerns the profile extracted from the native
odd edge 2m+1 to 3m+2; it is not itself declared a Collatz step. Constant
values on bounded 3x-1 and 5x+1 cycles remain weak. The growing segments
used in the proof do not assert the existence of any divergent orbit.
