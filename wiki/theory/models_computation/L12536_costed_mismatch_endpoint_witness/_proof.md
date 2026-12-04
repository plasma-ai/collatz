---
name: theory/models_computation/L12536_costed_mismatch_endpoint_witness/_proof
desc: "An explicit complete-source mismatch witness has even literal mass 210, height 34 and support eighteen."
tags: []
sources: []
created: 2026-10-29T13:40:00Z
updated: 2026-10-29T13:40:00Z
---

# theory/models_computation/L12536_costed_mismatch_endpoint_witness/_proof

***

## Fixed source and complete-word interval

The exponent array is retained at
`wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/evidence/assets/near_critical_word.json`.
Derive its original D=2^24727-3^15601 and all original rho_i by
2^{e_i}rho_{i+1}=3rho_i+D, including closure. The actual minimum
index is 160. Rotate the word to that index; put E_j=sum_{i<j}e_i.
The cyclic numerator formula gives

    m=(3^{K-1}/D) Sigma,
    Sigma=sum_{j=0}^{K-1} 2^{E_j}/3^j.

Keep every summand at least 1/(2K); let s be their sum and q the
number of omitted summands. Then the exact closed interval

    J=(3^{K-1}/D)[s,s+q/(2K)]

contains m and has width at most 3^{K-1}/(2D). Its endpoints are
computed as rationals, not decimal approximations. Every later affine
path uses the actual forward or backward recurrence from this same
minimum. No independent residue realization is substituted.

## Exposed row coefficients and literal witness

The nonzero coefficients of the zero combination of actual unit rows
R_i=2^{e_i}E_{i+1}-3E_i are

| i | 3 | 153 | 154 | 155 | 158 | 162 | 163 | 166 | 167 | 170 | 171 | 174 | 176 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| c_i | 4 | 1 | 1 | -2 | -1 | 4 | -3 | 4 | -7 | -7 | 4 | -2 | 4 |

Their sum is zero. Expanding V=sum c_i R_i gives the retained
mass-288 zero, with sum 6 and support 21.
[[theory/models_computation/L12533_source_row_mismatch_transport/_index|L12533 identifies its shifted image as sum c_i H_i]].
The full numerator of that image is 2 modulo 4. Division by two
therefore gives a nonzero odd numerator over the original odd D.
Substituting the actual affine paths gives exactly

    Phi=(65m-4665007)/509607936.

Rational evaluation at both endpoints of J proves
0<Phi<3593/10^6. This is a bound on the complete interval, not
only at the rational source point.

[[theory/models_computation/L9679_native_smooth_literal_compiler/_index|L9679 compiles the division and unit subtraction using actual rows]].
The coefficient vector for 1-Phi, its original zero vector, and its
row coefficients are retained together in
`affine_bands/evidence/assets/mismatch_flux.json` at the research owner.
The replay checks their full integer identities against every needed
original numerator, verifies even coefficient sum, and computes mass
210, height 34 and support eighteen. Thus its actual image lies
strictly between 1-3593/10^6 and one.

The finite witness is a rational source certificate, not an ordinary
integer cycle. Its small image would be impossible on an ordinary
source because all its coordinates would be odd integers. Neither this
witness nor its discovery by joint endpoint reduction supplies a
universal selection theorem. Standing is author-recorded; the replay
is verification of this witness, not independent review or optimality.
