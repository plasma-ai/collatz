---
name: theory/g1_tower/L12071_coherent_positive_affine_prices/_proof
desc: "Author proof of L12071."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L12071_coherent_positive_affine_prices/_proof

***

The positive-cone comparison and polynomial ceiling (9)--(12) are supplied by [[theory/g1_tower/L12070_positive_polynomial_affine_ceiling/_index|L12070]].

Let rho_j mod 2^(K_j), K_j tending to infinity, be nested source classes,
and let alpha in Z_2 be their common odd source. For their minima h_j,

    B_(1,j)=K_j-log2 h_j

is nondecreasing: multiplying a feasible old pair by
2^(K_(j+1)-K_j) gives a feasible new pair of exactly that scaled height.

Moreover,

    B_(1,j) tends to infinity
      iff alpha is not a positive rational number.      (13)

If B_(1,j) is bounded, (9) bounds the positive witness heights t_j.
Only finitely many pairs (p,s) are possible; one recurs at arbitrarily
large K_j. The congruences then force s*alpha=p, so alpha=p/s>0.
The pair need not be reduced for this argument.

Conversely, suppose alpha=p/s>0 in lowest terms. Since alpha is an odd
binary-adic integer, p,s are odd. For every affine pair,

    0<a*p+b*s == 0 mod 2^(K_j),

so h_j>=2^(K_j)/max(p,s), and B_(1,j)<=log2 max(p,s).
There is also an exact limit:

    B_(1,j) -> log2 max(p,s).                            (14)

For example, if p>=s, solve b*s==2^(K_j) mod p with 1<=b<=p and set
a=(2^(K_j)-b*s)/p. For sufficiently large K_j this is positive and
a+b=2^(K_j)/p+O(p+s). The case s>p is symmetric. Together with the
lower bound on h_j this proves (14).

It follows from (12) that a cofinal unbounded family of positive
polynomial certificates exists precisely when the positive affine
prices are unbounded, if arbitrary positive polynomials are allowed.
For the **specified word-compression subfamily**, only the necessary
implication follows: (11)'s affine minimizer need not be representable by
the retained compressor. We do not silently replace its word module.

Equation (13) is a characterization, not the missing actual-word
estimate. In particular it does not identify the real value of the run
series with its binary-adic value. A supplier relying only on formal word
conditions, without the ordinary-integer premise, would also exclude
positive rational realizers. The commissioned integer-only supplier is
not required to accept that stronger quantifier. Under one hypothetical
integer history alpha=M, the existing norm obstruction remains exactly
where it was.
