---
name: theory/models_computation/L11875_coprime_native_filters_without_overlap/_refutation
desc: "Coprimality alone does not discharge two cheap native filters sharing one positive integer affine root. Argument."
tags: []
sources: []
created: 2026-10-29T16:59:40Z
updated: 2026-10-29T16:59:40Z
---

# theory/models_computation/L11875_coprime_native_filters_without_overlap/_refutation

***

Take m=6, source g_0=434769975929407 and the23-digit word
11010011111011011100100. In ascending coefficient order use

    c=[1,2,5,-4,0,3,-6,2,-2,4,0,-3,-4,5,-2,0,1],
    d=[1,2,-4,4,0,3,-6,-7,6,4,0,-3,-4,-4,6,0,1].

The retained exact calculation checks every native guard, rational
coprimality, c(9/8)=d(9/8)=2^(-48), U_c<6 and U_d<6. Both claimed floors
exceed5*10^20, hence exceed g_0. The filtered states at starts0,...,7 are
respectively1 and3; the filtered digit outputs at starts0,...,6 are-1
and-3. Both entrance differences vanish at this SAME positive source.
The last state is6527810845554849, whose residue1 modulo8 stops the binary
native path. This is a finite counterexample, not an infinite source.

Both polynomials have degree16. Their Bezout multipliers of degrees below16
have degree15, while only starts0,...,6 are available for the vanishing
relations. Coprimality is not a license to apply that identity outside the
retained window. The overlap hypotheses of L11873 repair precisely this
failure. The full source, word and coefficient vectors are retained as an
exact fixture, rather than as a search success flag.


## Verification record

Author-recorded argument only. The retained executable evidence checks the stated finite fixtures; no independent or formal verification is claimed.
