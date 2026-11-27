---
name: theory/g0_cycles/shifted_gcd/L10107_perturbed_mechanical_coprimality/_refutation
title: "The one-swap closing gcd is seven"
desc: "An exact eleven-letter counterexample to perturbed mechanical coprimality."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# The one-swap closing gcd is seven

***

Start with the mechanical word t_j=13+floor((j+1)5/11)-floor(j*5/11).
Exchanging its letters at positions three and four gives

    (13,13,14,14,13,13,14,13,14,13,14).

The total is T=148 and B=T+8*11=236. Apply the recurrence of L2760,
starting N=0 and b=0 and updating N<-3^t*N+2^(t+5+b), b<-b+t+8.
The exact values are

    D=69318109878079356940656006857355002329609621289201410014246564769483375,
    N=116640383993829369078144113346310848317947351163089637186557723473084416.

Their gcd is seven, and D>0. The original mechanical word has gcd one.
This directly refutes the stated universal supplier.

The physical interpretation is also retained as a scope control. The
fixed point is N/D, which is nonintegral. The two traversals in L2759
produce 296 distinct positive literal phases, all greater than one,
with common reduced denominator D/7 and G=6. The exact checker verifies
every row and closing valuation. Thus the counterexample concerns raw
coprimality; it does not refute nondivisibility of the whole denominator
or the global shifted-gcd inequality.
