---
name: theory/g1_tower/L3431_sampled_primitive_cosets/_proof
desc: |
  Explicit jet witnesses and a small-character height dichotomy.
tags: []
sources: []
created: 2026-10-26T13:45:00Z
updated: 2026-10-26T13:45:00Z
---

# theory/g1_tower/L3431_sampled_primitive_cosets/_proof

***

Coefficient vectors run from constant to leading coefficient. The norm
is Euclidean. All valuations are dyadic, with v2(0)=infinity. The
variable is always the original X.

## Sampling and the exact sparse module

Starting with s_0=0, choose s_(j+1)>s_j so that
T_(s_(j+1))-T_(s_j) exceeds the preceding increment. Such an index exists
because the increasing integer sequence is unbounded. This gives the
strictly increasing, strictly convex integer clock tau_j=T_(s_j).

Write Y=X-rho and H_j(rho+Y)=a_jY+c_j, where a_j is odd and
v2(c_j)=tau_j. A contribution to the coefficient of Y^(n-l) in a
permutation product chooses l constants. Their row indices and column
indices are distinct, so their total index is at least l(l-1).
Convexity and monotonicity give valuation at least l tau_(l-1).
Equality for l>=1 requires precisely the first l rows and columns
paired in reverse order. For l=1 this means the cell (0,0); for l>=2
strict convexity forces every selected index to equal l-1. This proves
all the jet divisibilities.

For 1<=l<=n use the permutation reversing the first l indices and
fixing the rest. After dividing jet column n-h by 2^(h tau_(h-1)),
this row has an odd entry at h=l and even entries at every other h>=1.
Its minimum at h=l occurs in one summand. For other h, its first image
rules out equality. Its leading coefficient, the h=0 column, is odd.

The cycle (1,2,...,n-1,0) realizes none of the first-h reversals: its
first value would force h=2, whereas its second value is 2, not 0.
Here n>=3 is necessary. This row has an odd leading column and even
normalized entries in every other column. The normalized witness matrix
is invertible modulo two. Its determinant valuation is sum_k w_k;
translation by rho has determinant one over Z_2. Thus

    D_n tensor Z_2 = direct_sum_(k=0..n) 2^w_k Z_2 (X-rho)^k.       (1)

Only n+1 actual permutation products were used. No odd-index bound is
needed.

## A finite character dichotomy

The odd-saturation lemma in
[[theory/g1_tower/L3430_primitive_coset_rational_obstruction/_proof|L3430]]
identifies S_n with the integer vectors having completion (1), and
identifies primitive value-margin optimization in D_n with norm
optimization in S_n. Since S_n has dyadic index, its reduction modulo
three is the entire coefficient space. Every evaluation character is
therefore nonzero. Put

    V=n tau_(n-1),       F=(n-1)tau_(n-2),       Delta=V-F,
    A_n=sqrt(n+1) 2^((n-1)/2).

Every w in S_n* has dyadic rational coordinates. Module (1) contains
2^V X^j for j<=n and 2^F(X-rho)X^j for j<n, so

    v2(w_i)>=-V,          v2(w_(i+1)-rho w_i)>=-F.                (2)

Fix B>=0 and r in F_3, and suppose

    (V-log2 C_(n,r))/n <= B,
    Delta > 2nB+n+log2(9(n+1)).                                 (3)

The elementary character lemma of L3430 supplies
u in (1,r,...,r^n)/3+S_n* with ||u||<=A_n 2^(-V+nB).
Set w=3u. By (2), each minor w_i w_(j+1)-w_(i+1)w_j has valuation
at least -V-F. If this dyadic rational is nonzero, its absolute value
is at least 2^(-V-F). It is also at most 18||u||^2. Condition (3)
makes that upper bound smaller, so all these minors vanish.

The vector z=2^V w is integral and

    z_i = 2^V r^i modulo 3,
    max_i |z_i| <= 3A_n 2^(nB).                                 (4)

In particular z_0 is nonzero. The minors force z_i=z_0(a/b)^i,
with coprime integers a,b and b>0. Integrality of z_n gives

    z_i=t a^i b^(n-i),       |t| max(|a|,b)^n <= 3A_n 2^(nB)    (5)

for a nonzero integer t. Formula (4) makes t and b prime to three and
a/b=r mod 3. Formula (2) gives

    v2(t b^(n-1)(a-b rho)) >= Delta.                            (6)

If b were even, a-b rho would be odd, and the left side would be at
most log2 max_i |z_i|, hence at most nB+log2(3A_n)<Delta. Thus b is
odd. We have proved the explicit alternative

    H=max(|a|,b) <= 2^B (3A_n)^(1/n) <= 3*2^B,
    gcd(b,6)=1,       a/b=r mod 3,
    v2(rho-a/b) >= Delta-nB-log2(3A_n).                         (7)

The last height bound holds for n>=3. This is an estimate for a
specified nonzero character, not a product of successive minima.

## The infinite classification

The positive integer increments of tau increase by at least one, so

    Delta=tau_(n-2)+n(tau_(n-1)-tau_(n-2)),
    Delta/n >= n-1.

If the margins are at most some B along an unbounded sequence, (7)
applies on its tail. Finitely many reduced rationals have H<=3*2^B.
One recurs infinitely, and its approximation precision tends to
infinity, forcing it to equal rho in Q_2. It has the asserted residue
and denominator.

Conversely let rho=a/b have that residue and denominator. For Q in
S_n escaping r, the integer b^n Q(a/b) is nonzero: its reduction mod
three is b^n Q(r). It is divisible by 2^V. With H=max(|a|,b),

    2^V <= |b^n Q(a/b)| <= sqrt(n+1) H^n ||Q||,
    (V-log2 C_(n,r))/n <= log2 H+log2(n+1)/(2n).                 (8)

This proves the full limit assertion. Changing norm two to norm one
costs at most log2(n+1)/2 in the margin.

## Positive-integer root escape

First, an explicit transport is available. If P=a+bX is nonzero, integral, and
v2(P(rho))>=t=tau_(n-1), the kth Taylor coefficient of P^n has
valuation at least (n-k)t. This is at least w_k. Therefore P^n
belongs to (1), hence to S_n, and some odd multiple belongs to D_n.
Its coefficient norm one is ||P||_1^n. Removing the coefficient
content from that odd lift gives margin per n at least
t-log2(||P||_1). Escape of any residue is preserved by taking the
power and by primitive normalization. Thus affine certificates can
be transported without a per-degree loss of gain.

For irrational rho the three residue conclusions supply the required
family. If rho=a/b is rational but not a positive integer, the polynomial
(bX-a)^n belongs to (1), since its only nonzero Taylor coefficient is
the leading one. It belongs to S_n, has no positive-integer root, and
has norm one equal to (|a|+b)^n. An odd multiple belongs to D_n.
Primitive normalization preserves its margin, whose quotient by n is
at least tau_(n-1)-log2(|a|+b), tending to infinity.

If rho=M is a positive integer, any family with no common root there
contains a primitive member P with P(M) nonzero. Its value precision v
satisfies 2^v<=|P(M)|<=M^n||P||_1. Its margin per n is at most log2 M.
This proves the final equivalence. This inequality uses one actual
positive integer; a family of finite residues cannot replace it.
