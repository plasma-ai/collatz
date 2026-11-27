---
name: theory/g0_cycles/L2558_finite_return_root_graph/_proof
desc: "Fixed-length positive return roots have an exact maximum and native root refinement has finitely many states."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2558_finite_return_root_graph/_proof

***

Fix an odd multiplier m>=3, integer forcing b!=0 and
word length d>=1. For a positive exponent word u of sum a, write

    N(u) = sum_{j=0}^{d-1} m^(d-1-j) 2^(u_0+...+u_{j-1}),
    z(u) = b N(u)/(2^a-m^d).

At fixed a, the largest numerator is attained by
u=(a-d+1,1,...,1). Indeed every proper prefix sum is at most a-d+j,
and this one word attains every bound simultaneously. Consequently

    N_max(a) = m^(d-1) + 2^(a-d+1) (m^(d-1)-2^(d-1))/(m-2).

For b>0 a positive root requires a>=a_*:=ceil(log_2(m^d)). The quotient
b N_max(a)/(2^a-m^d) strictly decreases with 2^a: writing its numerator
as b(alpha+beta 2^a), alpha>0 and beta>=0, the derivative has numerator
-b(alpha+beta m^d). Therefore every positive length-d root satisfies

    0 < z <= H_d := b N_max(a_*)/(2^a_*-m^d).

For b<0 use a_*=floor(log_2(m^d)); the positive quotient
|b| N_max(a)/(m^d-2^a) increases up to that last admissible exponent
sum. This gives the corresponding finite H_d as well. All exponents
used in the checks are determined by integer bit lengths, not floating
logarithms.

Every neighboring projection to an odd grid h/g is at most H_d+2/g,
hence at most H_d+2. When g divides a fixed original source conductor q,
all subsequent seeds lie in the finite common odd grid (2Z+1)/q in that
interval. The initial seed set is finite too. Thus a graph traversal
needs no arbitrary height or iteration cap. This is a bound for the
artificial root-refinement graph. It does not bound the full ordinary
Collatz orbit, establish a nontrivial return, or imply a lower rank.


The same conclusion holds if the original source grid is restored at
each step using gcd(q,|D_new|), rather than imposing the optional
monotonicity of the current reduced denominator. That restoration was
tested below. Neither variant permits a denominator outside the source
conductor, and q=1 stays ordinary throughout.

## Fixed projection

Suppose b>0, n>0, its actual d-wordhas positive fixed point z, and
projection returns n itself. Since z>0, its multiplier lambda=m^d/2^s
lies in (0,1). If T^d(n)!=n, their difference on the same odd numerator
grid has absolute value at least 2/q, q=denominator(n). The affine row
therefore gives

    abs(z-n) = abs(T^d(n)-n)/(1-lambda) > 2/q.

If n belongs to the projected grid g dividing q, reducedness forces
g=q. But either adjacent odd projection is within 2/q of z, a
contradiction. Thus a fixed state of this refinement is a literal return.
This does not exclude cycles of length two or more in the refinement
graph, wrong-sign exits, or trivial returns.
