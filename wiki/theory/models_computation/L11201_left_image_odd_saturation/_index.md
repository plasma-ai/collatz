---
name: theory/models_computation/L11201_left_image_odd_saturation
title: "Odd saturation of the complete left correction"
desc: "Explicit lifts refund every odd image factor, and the left corrected image has the exact binary source congruence lattice."
tags: []
sources: []
id: L11201
statement: |
  Use the complete paired source, heads, weights W' and conductor nu'
  of L11198. Put e_k=g_k-b_k. For n>=1, d>=n+1 and J>=0 define
  A_(tj)=Q^(tj)g_(J+t+j), E_(tj)=Q^(tj)e_(J+t+j), t<n, j<=d.
  Let Pi(v)=v-A_left^(-1)(A-E)v on the leftmost n coordinates of
  v in ker_Z(E), leaving its free coordinates unchanged. Evaluate
  C(v)=(27U',35U'+cV') at lambda=Pi(v). Choose any integral
  basis v_i of ker_Z(E), let D clear all C(v_i), let g be their entire
  integral coordinate gcd, and put Lambda=sum_i Z*(D/g)C(v_i).
  Then Lambda^(odd)={x in Z^2: mx in Lambda for some positive odd m}
  is exactly {(a,b) in Z^2: a*xi+b=0 mod 2^kappa}, where
  kappa=40[binom(d,2)+Jd]+nu'+11. Every nonzero x in Lambda^(odd)
  has an explicit rational corrected-kernel lift; clearing its entire
  vector denominator and then primitively normalizing its entire source
  pair yields prim(x), up to sign. No weighted coefficient bound or
  equality of the global integral image with the full kernel image follows.
status: proved
tier: 0
depends_on: [L11198]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T20:07:08Z
---

# Odd saturation of the complete left correction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11201_left_image_odd_saturation/_proof|_proof]]: Explicit lifts refund every odd image factor, and the left corrected image has the exact binary source congruence lattice.

***

**Standing.** Author-recorded, tier 0; no independent whole-statement review.

[[theory/models_computation/L11198_paired_quadratic_conductor/_index|The complete paired conductor]]
supplies the local Cramer bases and exact tail valuations used in the
[proof](_proof.md). Odd saturation is justified by explicit rational
coordinates and their odd denominator, followed by the full individual
pair-content refund. The original source is unchanged.

The argument is universal. Thirty-six small boundary shapes are also
reconstructed by `--part local_image` of the
[[research/models_computation/source_arithmetic_tools/mahler/evidence/_index|shared evidence entry point]].
These finite checks do not establish the universal quantifiers.

## Roadmap

The image reduction is complete. The
[[research/models_computation/source_arithmetic_tools/mahler/refunded_images|source-sensitive first-minimum input]]
remains open. This result does not prove the weighted odd-coset bound.
