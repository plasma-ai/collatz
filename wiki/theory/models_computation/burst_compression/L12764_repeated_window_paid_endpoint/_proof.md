---
name: theory/models_computation/burst_compression/L12764_repeated_window_paid_endpoint/_proof
title: "Repeated-window paid endpoint supplier — proof"
desc: "Complete author-recorded argument at the stated scope."
tags: []
sources: []
created: "2026-10-30T11:40:00Z"
updated: 2026-10-30T11:58:25Z
---

# Repeated-window paid endpoint supplier — proof

***

Use [the statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/conventions|the full conventions]].

Put q=8/9, z=128/243, D_L=product_(j=1)^L(9^j-8^j), m=n(n-1)/2 and G=8^(m+n)9^(m+3n)D_(2n). Define B as in the statement.

## Exact Vandermonde reduction

Let rho_j, 0<=j<=n-1, be the cumulative sums of the shared window, with
rho_0=0. Define

    c_k=C_(M+1-k)-C_(M+1),
    t_j=C_(M+j+1)-C_(M+1)-rho_j,
    x_k=q^(-k),
    y_k=r_k q^(binom(k,2)),  r_k=8^(o_k)Z_k/9^(s_k).

The n complete equations, after dividing by their nonzero row factors,
are exactly

    sum_(k in K) q^(c_k)y_k x_k^j = -r_0 q^(t_j),  0<=j<n.

Here -2n<=c_k<=0 and -(n-1)<=t_j<=n-1. This is a square Vandermonde
system on distinct positive rational nodes. No positivity assertion about
the original even-column determinant is needed.

For each k in K, let L_k(X) be its Lagrange polynomial at these nodes,
and write L_k(X)=sum_j d_(k,j)X^j. Its unique solution is

    y_k/r_0 = -sum_j d_(k,j) q^(t_j-c_k).

This formula defines the asserted row; r_0=q^(n^2)G.

## Nonnative multiplicities

For k in K put

    V_k=sum_(l in K,l<k)(k-l),
    U_k=sum_(l in K,l!=k)min(k,l)=(n-1)k-V_k,
    J_k=product_(l in K,l!=k)(9^abs(k-l)-8^abs(k-l)).

Up to sign,

    L_k(X)=8^(V_k) product_(l!=k)(8^l X-9^l)/(9^(U_k) J_k).

For each d>=1 the exponent of the homogeneous cyclotomic factor Phi_d(9,8)
in J_k is at most

    floor((k-min K)/d)+floor((max K-k)/d)
      <=floor((max K-min K)/d)<=floor(2n/d).

Consequently J_k divides D_(2n) as an integer, before specialization one
can already divide the corresponding homogeneous integer polynomials.
This accounts for all nonnative prime powers, including primes dividing
several specialized cyclotomic factors. It is not a rational-polynomial
Smith argument followed by an unjustified specialization.

Over R=Z[1/6], the displayed inverse has denominator dividing D_(2n).
Thus D_(2n)R^n is contained in the image of the selected columns after
the unit row scalings. The full deletion image contains this block image.
Its quotient exponent therefore divides D_(2n), and the endpoint class
has order dividing that exponent. This proves the nonnative divisibility assertion.

## Native and binary clearing

Put d_k=floor((k-1)^2/4) and v_k=nk-floor((k+1)^2/4). The exact profile
conversion is

    Z_k/G = (9^(v_k)/8^(d_k))(y_k/r_0).

Since -(n-1)<=t_j-c_k<=3n-1, every summand in the Lagrange formula has
binary valuation at least 3(V_k-n) and native valuation at least
-2(U_k+3n), apart from the nonnative J_k already accounted for.

For any n chosen nodes in {1,...,2n},

    d_k-V_k <= m=n(n-1)/2.

Indeed, if a chosen nodes precede k, then V_k>=a(a+1)/2 and
a>=max(0,k-n-1). Substitution gives the displayed inequality; its largest
value is attained at k=2n-1 or 2n for the last n consecutive nodes.
Also U_k-v_k=d_k-V_k. Thus the powers 8^(m+n) and 9^(m+3n) clear all
remaining denominators in every coordinate. This proves complete
integrality at G, not just integrality after localization.

## Real bounds

The moment bound |q^(t_j)|<=q^(-n) and q^(-c_k)<=1 imply

    |y_k/r_0| <= q^(-n) |L_k(-1)|.

Here the coefficients of L_k alternate in sign, since all its roots are
positive. The equality between its absolute coefficient sum and |L_k(-1)|
is exact. For an ordered node k with a preceding chosen nodes,

    |L_k(-1)|
       <=q^(V_k) product_(r>=1)(1+q^r)
                      / product_(r>=1)(1-q^r)^2,
    V_k>=a(a+1)/2>=a.

Since q^25/(1-q)<1/2, the tails of the positive and negative products
are bounded above by 2 and below by 1/2, respectively. Summing q^a gives
sum_k |L_k(-1)|<=B with the rational B above.

The evaluated Q-tail factor is q^(8nk-binom(k,2))z^k. For 1<=k<=2n its
q exponent is at least 7nk. Therefore

    t(Z)/G <= q^(-n) B z q^(7n)=B z q^(6n).

The coefficient norm follows from

    |Z_k|/9^(w_k)=G q^(-d_k)|y_k/r_0|
       <=B G q^(-n^2),

using d_k<=n(n-1). Coordinate zero is G, which satisfies the same bound.
All estimates use the same unchanged full word and complete row.


## Paid original and exact scope

The exact rational inequality B z q^(282)<beta proves weak-tail escape
for n>=47 by L12763. Since D_(2n)<9^(n(2n+1)),

    log2 G<=(1.5+2.5 log2 9)n^2+(1.5+3.5 log2 9)n,
    log2 F_3<=(-1.5+3.5 log2 9)n^2
                   +(1.5+3.5 log2 9)n+log2 B.

The leading constants are 9.4248125... and 9.5947375..., below the full
ternary credit 13.892475... . The coefficient lift still costs
H<=F_3+4n^2. For cofinally many qualifying prefixes of one unchanged
eligible source, L12760 supplies the integer contradiction at its one
fixed pin. The native and binary parts in the divisibility assertion
come from L12762; no prime-power factor was dropped.

All single defects in a constant local word and their complements qualify:
at most n-1 of the 2n windows contain the defect. Alternating words have
n windows of each phase. Arbitrary changes confined to positions 8n
through 9n-1 leave n identical windows at k=n+1,...,2n. None of these
facts acquires the hypothesis on an arbitrary positive integer source.
