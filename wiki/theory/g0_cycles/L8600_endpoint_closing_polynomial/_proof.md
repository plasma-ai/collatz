---
name: theory/g0_cycles/L8600_endpoint_closing_polynomial/_proof
desc: "Complete quadratic closing-polynomial representation for actual canonical norm gaps. Author argument."
tags: []
sources: []
created: 2026-10-28T11:08:15Z
updated: 2026-10-28T11:08:15Z
---

# theory/g0_cycles/L8600_endpoint_closing_polynomial/_proof

***

Use h_i=floorlog2(x_i), a common H=max h_i, and canonical weights
l_i=2^(H-h_i). A genuine triple is the vector
(l_j-l_k,l_k-l_i,l_i-l_j) divided by its actual integer gcd. Its normalized
value is u*T, where u=sign(T)2^-v2(DT)3^-v3(DT). Overall orientation is
irrelevant. Pair reductions and the all-equal fallback are retained.

The backward last-row identity is x_(K-1)=(Q*x0-1)/3. Iterating the fixed
terminal word backward gives the terminal coefficients below; iterating
the fixed initial word forward gives the initial coefficients. Since the
source minimum tends to infinity, the initial weights have the form Q*L_i
and terminal weights H_i, with L_i,H_i dyadic and of O(L+1) bit height.
Taking cross differences therefore gives coefficients linear in Q.

For the algebraic representation no content bound is required. Suppose every active
label lies in the first or last L=O(log K) rows. Fix their local words,
proposed height offsets, units and primitive-divisor branches, leaving
realization in the event. For Q=2^k,

```text
x_i = mu_i*x0+b_i              in the initial cluster,
x_i = Q*v_i*x0+a_i             in the terminal cluster.
```

All coefficients on the right depend only on the fixed endpoint words and
have O(L) bits. The normalized gap has the exact representation

```text
Z = A(Q)*x0+B(Q),  deg A<=2, deg B<=1.                 (WP)
```

After removing formal common Q factors and pair reductions, each genuine
crossing canonical coefficient has degree at most one. Its actual gcd has
the form of the dyadic common factor times 2^g-1; the same-side height gap
bounds g by O(L). There are only O(L) divisor-exponent choices, and all
remaining rational polynomial coefficients have height
O(L+s1+s2+t1+t2). When both contents are O(log K), this is O(log K). The representation
itself does not assume a probabilistic content estimate.
Fallback and pair cases have constant primitive coefficients. The preceding
state identities prove (WP) without discarding any affine constants.
