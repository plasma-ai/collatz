---
name: theory/g1_tower/L3349_weighted_pade_h1_reduction/_proof
desc: Telescoping positive-state factors control the source norm; full Pade contact and exact odd saturation isolate the remaining cofinal arithmetic estimate.
tags: []
sources: []
created: 2026-10-27T03:05:00Z
updated: 2026-10-27T03:05:00Z
---

# theory/g1_tower/L3349_weighted_pade_h1_reduction/_proof

***

## Standing and the single integer bank

This is an author-recorded proof of
[[theory/g1_tower/L3349_weighted_pade_h1_reduction/_index|L3349]].
The upper estimate identified below remains open. The argument never
assumes that the real source has a finite infinite sum. Its constants
may depend on the one fixed original chart bank Y=x_0+1.

H1 supplies unbounded odd-run lengths by L577 and an injective positive
integer trajectory by L601. It has infinitely many odd and even steps:
an eventually even positive trajectory cannot continue halving forever,
and an eventually odd one would require a fixed positive chart bank
to have arbitrarily large two-valuation.

## Positive injectivity pays the entire source norm

Let s_t be the number of odd steps before time t and put

    Z_t=2^t Y_t/3^(s_t).

An odd step leaves Z unchanged. An even step multiplies it by
1+1/Y_t. Because the Y_t are distinct positive integers, any product
over at most t of them is bounded by the product for 1,...,t. Hence

    Y <= Z_t <= Y product_(j=1..t)(1+1/j)=Y(t+1).            (1)

Also Y_t>=1 implies

    2^t <= 3^(s_t) Y(t+1),
    t <= s_t log2(3)+log2 Y+log2(t+1).                      (2)

For t>=6, log2(t+1)<=t/2, so first t=O_Y(s_t+1), and then
substitution in (2) gives t<=s_t log2(3)+O_Y(log(s_t+2)).

Let T_n be the time just before the (n+1)-st odd step. It includes
the entire even run at odd ordinal n, not merely the preceding odd
endpoint. Summing the even-step increments of Z gives exactly

    Z_(T_n)=Y+sum_(s_j<=n)2^j(2/3)^(s_j)=Y+S_n.

Equations (1)-(2) show S_n<=Y T_n=O_Y(n+1). Thus its logarithmic
price is O_Y(log(n+2)) even with arbitrary shallow intermediate bursts.
The same calculation with 3 replaced by 5 works for an injective
positive 5x+1 orbit in the chart Y_t=3x_t+1. It is not by itself a
multiplier-three exclusion.

## The specialized kernel and its cofinal rank

The full source has infinitely many nonzero coefficients and arbitrarily
long zero strings. L3348's rational recurrence argument therefore gives
unbounded complexity jumps. At each jump order n its leading Hankel
matrix is nonsingular. With N=2n and q_0=2/3, the full Pade space

    deg P<=n,  C=[Pf]_(<=n),  [Pf]_k=0 for n<k<2n          (3)

has dimension two and its evaluation image has dimension two.
The equations have integer coefficients, so their integer kernel K_n
has rank two and spans that rational space. This applies equally to
sources with unbounded multiplier-prime content orders.

This is the fully specialized source equation. Requiring polynomial
cancellation before x=2 is a stronger, different kernel condition.
No surjectivity of a bounded polynomial band is assumed here. The cost
of every numerical coefficient in P is retained by the weights

    omega_l=2^l 3^(n-l),
    D_n(P)=sum_(l=0..n) |P_l| omega_l.                      (4)

## Complete primitive cost and the fixed-bank ceiling

The affine image is

    (u,v)=3^n(P(2/3),C(2/3)).

The full two-adic source identity is Y=-f(2/3). By (3) every
remaining term of P f-C has q-degree at least 2n. Its source and
polynomial coefficients are integers and the denominator three is
odd. Thus

    2^(2n) divides uY+v,
    |u|+|v| <= D_n(P)(1+S_n).                              (5)

This uses the complete infinite source, whose terms converge two-adically
because j+s_j tends to infinity. It does not evaluate a divergent
real tail. Let g=gcd(u,v), and impose the primitive guard
3|u/g and 3 not dividing v/g. Then uY+v is nonzero. The same
fixed integer Y bounds its primitive gain, so (5) gives

    D_n(P)/odd(g) >= 4^n/[Y(1+S_n)].                        (6)

Let mu_n be L3348's exact Euclidean quotient for the weights (4).
Its weighted one-norm infimum is at most sqrt(n+1)mu_n. Taking
the infimum in (6) gives

    mu_n >= 4^n/[Y(1+S_n)sqrt(n+1)].                        (7)

Dividing by 3^n proves the stated lower bound. In particular

    log2(bar_mu_n)>=(2-log2(3))n-O_Y(log(n+2)).              (8)

If the cofinal upper estimate log2(bar_mu_n)<=2n/5+o(n)
were available on each such orbit, (8) would contradict
2-log2(3)>2/5, which follows from 3^5<2^8. This proves the
conditional L527 implication. A real lattice minimum, a finite table
or a residue family does not supply that upper estimate.

## The exact contact coefficient and metric area

Let P_1,P_2 be any integer basis of K_n and put C_i=[P_i f]_(<=n).
The polynomial P_1 C_2-P_2 C_1 has degree at most 2n, while
using C_i=P_i f modulo q^(2n) shows that its coefficients below
2n vanish. Hence

    P_1 C_2-P_2 C_1=kappa q^(2n).                          (9)

The integer kappa is nonzero, since otherwise the two affine images
at 2/3 would be dependent, contrary to the rank theorem. For their
integer image matrix J, (9) yields

    det J=2^(2n) kappa.                                   (10)

Let E be the two by two weighted coefficient Gram matrix of this
basis. As J is square, L3348's quotient metric obeys
det Q=det E/(det J)^2. Its odd-saturated image has ordinary
covolume 2^v2(det J), and the slope-divisibility sublattice has
index three in that lattice. Its metric covolume d_Q therefore has

    d_Q^2=9 det E/odd(kappa)^2.                            (11)

Every odd factor is included; no chosen prime support or endpoint
valuation is substituted for this divisor. Formula (11) does not
control a reduced direction. If the first reduced vector is in the
zero-character class, the admissible minimum still depends on the
ratio of this area to that vector's norm, as L3348 states.

## Controls and the exact remaining input

All quotient algebra and the contact identity work with a=5, and the
coefficient weights become 2^l 5^(n-l). The same proposed normalized
rate 2n/5 would not contradict that map's ceiling: 2-log2(5)<0.
Thus a useful multiplier-three upper estimate must pay its actual
weights; no common positive rate for the two multipliers proves both.
The quotient and contact identities also transport to eta=-1; its
even-step normalization factor is 1-1/Y_t. Known positive 3x-1
cycles fail the injectivity and unbounded-jump premises.

At the actual 3x+1 seed 27 and n=24, the first reduced guarded-lattice
vector is (-3,84), whose primitive direction has the exact root Y=28.
The admissible second vector has log2(bar_mu_n) about 22.370,
well above 2n/5=9.6. This finite control refutes an all-prefix upper
bound of the proposed form. It does not refute the cofinal H1 estimate.
At the 5x+1 seed seven the corresponding first direction is (-20,440),
with root Y=22=3*7+1. Both exact ceilings are retained in the tests.

On the formal curved source the specialized kernel supplies finite
certificates at n=32 and 40, where the particular polynomial bands
have no kernel. Through n=96 the tested normalized minima are small,
but no limiting bound is inferred. The unresolved statement is now
an all-order arithmetic estimate for the actual weighted quotient
on a single positive-integer H1 source. Rank existence, fixed-prime
rigidity and the real-source cost are not additional premises of this
specialized reduction. L527 remains open.
