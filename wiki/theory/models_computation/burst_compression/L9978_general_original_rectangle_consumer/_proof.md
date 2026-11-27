---
name: theory/models_computation/burst_compression/L9978_general_original_rectangle_consumer/_proof
title: "The original integer consumer for a general rectangle \u2014 argument"
desc: "Exact author argument, with its mathematical scope and controls."
tags: []
sources: []
created: 2026-10-29T05:10:00Z
updated: 2026-10-29T05:10:00Z
---

# The original integer consumer for a general rectangle — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/conventions|the fixed-word conventions]].

Let n>=1, d>=n+2, M>=d be integers. For every integral row of the n
original equations, use the actual original polynomials

    Q(X)=sum_(k=0)^d r_k q^(Mk) X^k,
    P=[QF]_(degree<=M), t=q^M z,
    E(M,d)=M^2+d^2+6M-d,
    V(M,n)=(3M^2+6Mn+17M+14n+14)/2.

Then A=3^E P(z), B=3^E Q(z) are integers,

    max(|A|,|B|)<=5 ||r||_infinity 3^E,
    v2(B F_2(z)-A)>=V(M,n).                         (RC)

For integrality, a term r_k q^(Mk)z^k a_j z^j with 0<=j<=M-k
has denominator exponent at most

    2Mk+5k+j(j-1)+2j+5j
      <=M^2+k^2+6M-k<=E(M,d).

For height, q,z are between zero and one at the real place, every
prefix S_j is at most 1/(1-z), and t<=z. Thus |P(z)| is bounded by
||r||/(1-z)^2<5||r||, and the bound for Q is smaller. This uses real
absolute values of the rational partial sums, not an identification of
the real and two-adic infinite sums.

The first n coefficients of QF beyond M vanish exactly. For the first
remaining coefficient, at ell=M+n+1, a term's two-adic valuation is at
least

    3Mk+3 binom(ell-k,2)+7ell.

Its minimum occurs at k=n or n+1 and equals V(M,n). Subsequent ell
increase every term's lower bound because M>=d. This proves the
two-adic tail estimate, including infinite valuation if it cancels.

The full point kernel has dimension d+1-n and original-pair rank two.
Here is the exact extension of L4471's zero-block argument. The slopes
3(j+epsilon_j) are nondecreasing, with no value occurring more than
twice. The lower Newton polygon of U F, for deg U<=h, therefore has
faces of length at most h+2; at the smallest and largest minimizing
indices there is a unique extreme term, so cancellation cannot change
those endpoints. It follows that U F cannot have h+2 consecutive zero
coefficients beyond its first nonzero coefficient.

For completeness, set a_j=q^(binom(j,2)+C_j), and make the invertible coordinate change c_k=r_k q^(Mk). A row relation gamma gives U(X)=sum_{j=0}^{n-1}gamma_{n-j}X^j, for which [X^(M+n-k)]UF=0 for k=0,...,d. This is a block of d+1>=n+3 zeros starting at M+n-d>=n, beyond the initial coefficient of UF, whose index is at most n-1. The zero-block lemma forbids it.

If P(z)-wQ(z) vanishes on the full kernel, row-space duality gives

    z^k(S_(M-k)-w)=sum_(i=1)^n gamma_i a_(M+i-k), 0<=k<=d.

Subtract z times the previous column. For 1<=k<=d this gives sum_(i=1)^(n+1) beta_i a_(M+i-k)=0, where beta_1=gamma_1+z^(M+1), beta_i=gamma_i-z gamma_(i-1) for 2<=i<=n, and beta_(n+1)=-z gamma_n. This vector is nonzero by back substitution from its last coordinate. Reversing it produces a polynomial U of degree at most n with d>=n+2 consecutive zeros in UF, starting at M+n+1-d>=n+1, beyond its initial coefficient. This is impossible. If Q(z) alone vanishes, the same calculation has beta_1=gamma_1; the representing gamma is nonzero and back substitution again excludes beta=0. These two cases exclude every nonzero rational relation between P(z) and Q(z).

Finally, if the fixed F_2(z)=u/v is rational, then vA-uB is an integer
with two-adic valuation at least V+v2(v) and real absolute value at most
(|u|+|v|) times the complete price. A surplus tending to infinity forces
vA-uB=0 for every supplied row at all sufficiently large orders. A full
point span with original-pair rank two contradicts this. The original
source and the entire prefix have remained unchanged throughout.
