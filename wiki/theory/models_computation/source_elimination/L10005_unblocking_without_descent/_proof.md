---
name: theory/models_computation/source_elimination/L10005_unblocking_without_descent/_proof
desc: "One fixed positive original clears its affine floor with no multiplicative or value descent, and remains without a formal meeting through 212 terminal letters."
tags: []
sources: []
created: "2026-10-28T10:00:00Z"
updated: 2026-10-28T11:05:44Z
---

# theory/models_computation/source_elimination/L10005_unblocking_without_descent/_proof

***

The evidence replays this one prescribed exponent modulo 2^221,
checks all 213 affine states through the pinned odd endpoint, and
compares every possible formal companion offset -212 through 212.
It does not choose another lift after any exit. Equal affine
coefficients require |d|<=s, so the exclusion is complete within
these terminal clocks.

For the displayed word, exact summation gives the first S_s>=9 at
s=204 and mu_s>=1 through that time. L10001 then gives

    x_s+1=mu_s*(3^A-9+S_s)>=3^A-9=x0+1.

At the first exit v=10, S_v=2^9/3^9 and mu_v=19683/1024.
Thus B=mu_v*(9-S_v)=176635/1024. Exact rational comparison
of the finite multipliers gives the strict minimum inequality in
the statement. Every number used in this comparison is regenerated
from the native word by the evidence.

The correct local sum relation is

    S_t=S_v+U_t/mu_v,

where U_t sums the reciprocal local multiplier at every E after v.
Thus clearance requires U_t>=B. If there are m such E terms,
one can infer only that some local multiplier is at most m/B.
Discarding the factor m was the invalid step; the displayed original
contradicts the stronger inference with 1/B.

All relevant ranks remain priced at the original R. The checks
1<=A-212<A+212<N-1 and 2*212+10<floor(N/35) place the
finite compiler search in the short original window. This claim
states an exclusion of formal equal-clock meetings, not an exclusion
of every numerical meeting with arbitrarily long companion clocks.
