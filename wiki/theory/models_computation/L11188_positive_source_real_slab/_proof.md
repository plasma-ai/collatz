---
name: theory/models_computation/L11188_positive_source_real_slab/_proof
title: "Positive-source separation using the real completion"
desc: "A rational zero relation and the real tail identity bound U without identifying real and dyadic values."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Positive-source separation using the real completion

***

Suppose Z_M=(27M+35)U+cV=0. This is an equality of rational
numbers, so V=-(27M+35)U/c also holds in the real embedding.
The absolutely convergent real identity from L11187 gives

```text
[S_inf+(27M+35)/c]U
 = S_inf U-V
 = sum_(t>=n)sum_(j=0..d)mu_j f_(J+t+j),
mu_j=W_j lambda_j.
```

Every f_k is positive, and hence the absolute value of the right
side is at most (d+1)T_inf(J+n)||mu||. Moreover S_inf>0 and
M>=1, so the bracket on the left is at least 62/c. The real tail
bound T_inf(J+n)<=B_(J+n) in L11187 now proves both inequalities.

The contrapositive holds for every positive M with the same final
threshold. No rationality statement about S_2 was used. In the
intended contradiction, the additional hypothesis xi=M identifies
Z_M=-c(S_2 U-V), enabling L11178's dyadic conductor. Clearing the
whole pair (27U,35U+cV), dividing its entire individual content and
charging M+1 are still required, exactly as on the construction page.

The fixed-positive-integer controls demonstrate that such slabs can
contain all affordable useful coefficient directions. The displayed
identity is therefore a reduction to a selection problem, not a
proof that a required vector escapes the slab.
