---
name: theory/models_computation/L10907_logarithmic_switch_compression/_proof
title: "Logarithmic switch compression with full prices \u2014 proof"
desc: "Grouping switches into logarithmic time bins reduces dimension while preserving endpoint nonunits and charging the exact coefficient height."
tags: []
sources: []
created: 2026-10-29T05:20:00Z
updated: 2026-10-29T05:20:00Z
---

# Logarithmic switch compression with full prices — proof

***

Use the complete primitive identity and notation of
[[theory/models_computation/L10906_boundary_run_content/_index|L10906]].
Within a bin, factor the smallest powers of q and p from its terms.
This gives exactly C_jX_j. Its first summand is uniquely odd and its
last uniquely prime to 3, proving gcd(C_j,6)=1. Consecutive switch
coefficients alternate in sign and decrease in magnitude by at least
q/p, so their alternating sum is nonzero with magnitude at most
p^(beta_j-alpha_j)<=p^(k-1). The binning discards no term; a zero subsum
of weighted grouped terms would be a zero subsum of the original tuple.

The first unit variable is a pure power of p and the last a pure power
of q. If there is just one bin its variable equals 1. Thus the variable
vector is primitive. All X_j<A, so its archimedean height is A.
The weighted tuple can acquire odd content from the C_j: this is not
content of the variable vector, and is not removed. For example one
native B=8,r=4 input gives k=4, C_1=C_2=42665 and weighted content 7.
The exact test retains that 7 without changing the price.

The matrix of the n coordinate forms and the last form has all maximal
minors 1 or +/-C_j. Their projective determinant height is exactly
max(1,|C_j|), since the minor 1 fixes every finite-place maximum at 1.
At infinity omit D if D>=A, otherwise omit A. At 2 omit A (odd), and
at 3 omit D (3-free). Every selected basis determinant is 1 in absolute
value at its place: replacement of coordinate A by D has coefficient 1.
The X_j are {2,3}-units. Multiplying the selected values at the three
places cancels their unit parts and gives

```text
product_(v=infinity,2,3) product_i |L_i(x)|_v=P/M.
```

Here the forms evaluate to the unweighted variables X_j; the coefficients
are paid in H, not spuriously added to P or discarded. Outside these
places the primitive variable vector has local norm 1.

There are at most ceil(B/k) bins. For B>=4, n<=B/k+2 and n<=B, while
log2 B<=k. Hence

```text
n log2 n <= (B/k+2)log2 B <= B+2log2 B <= 2B.
```

The last inequality follows at B=4 with equality and stays true since
2log2 B/B decreases for B>=4. This construction is uniform in the
number of switches and uses no bounded-run or complexity assumption.
It is an identity and price lemma, not a uniform S-unit height theorem.
