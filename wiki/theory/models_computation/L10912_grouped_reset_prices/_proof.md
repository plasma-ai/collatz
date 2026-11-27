---
name: theory/models_computation/L10912_grouped_reset_prices/_proof
title: "Complete grouped reset prices and paired series \u2014 proof"
desc: "Logarithmic bins retain all reset unit terms and nonunit endpoints with subquadratic coefficient cost; an exact paired-series identity retains its Thue component."
tags: []
sources: []
created: 2026-10-29T05:20:00Z
updated: 2026-10-29T05:20:00Z
---

# Complete grouped reset prices and paired series — proof

***

Induction in the displayed reset recurrence gives the expanded sum.
For a bin, extract its smallest powers of 2 and 3 to obtain C_jX_j.
The first summand in C_j is uniquely odd and the last uniquely prime
to 3. Consecutive summands have ratio 2(2/3)^d_(h+1)<1/2.
Therefore their sum is less than twice the first one, at most
2*3^((k-1)(i+6)). This is O(i log i) bits, not a free coefficient.
The first variable is a pure power of 3 since T_0=0; the last is a pure
power of 2. Thus the variable vector is primitive. Any new weighted
content is recorded without division.

E_i is prime to 3. Under the exact reset endpoint convention, M_i is
odd and 3-free, so its entire value is charged. To see why the next
integrality implies oddness, write
2^(T_(i+1)-T_i)M_(i+1)=3^d_i M_i+1; the exponent is d_(i+1)+1>0.
The primitive expanded tuple has content 1 and is nondegenerate:
all summands except its negative final endpoint are positive. Its
nonunit product is exactly (M)_* M_i.

Put t_j=Thue(j). The pair relations t_(2j)=t_j and
 t_(2j+1)=1-t_j yield S_(2j)=2j^2+12j. The normalized even and odd
summands 2^T_j/3^S_(j+1) are, respectively,

```text
Q^(j^2) z^j (5+(-1)^t_j)/(6*3^6),
(2^9/3^14) Q^(j^2)(Qz)^j.
```

Summing j<N proves the paired identity. This keeps the weighted series
G; it does not turn the tape into an ordinary unweighted theta series.

For a hypothetical fixed M, beta_i=E_i/3^S_i converges, and

```text
log2 M_i=(log2 3-1)S_i-i-d_i+6+O_M(1).
```

The complete maximum is Mmax_i=3^S_i M+E_i. Hence
log2 Mmax_i-(3/2)log2((M)_* M_i) has leading term
(3/2-log2(3)/2)i^2/2. A bound
Mmax_i<=C(M)16^n H_i^2((M)_* M_i)^(3/2) with finite fixed C(M)
would contradict this growth: n=O(i/log i) and log2 H_i=O(i log i).
This conditional calculation retains the whole quadratic-height
endpoint. No such bound, and no transfer from the native GE bound,
is proved here.
