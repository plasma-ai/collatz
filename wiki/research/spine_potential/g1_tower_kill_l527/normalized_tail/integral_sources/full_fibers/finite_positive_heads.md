---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/finite_positive_heads
desc: |
  Finite positive heads require no real convergence; distinct integer
  banks bound the entire literal weighted prefix by a square root.
tags: []
sources: []
created: 2026-10-28T04:06:00Z
updated: 2026-10-28T05:05:42Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/finite_positive_heads

***

These are author-derived bounds for the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/_index|complete literal source]].
They remove a real-convergence premise from one positive-head construction.
The denominator height of such a head, its source membership and cofinal
selection remain open. No arbitrary-H1 supplier follows.

## Positivity uses only a finite prefix

Let Phi have nonnegative coefficients, let xi=2/3, and define
Phi_D=[Phi]_(<=D). For a rational polynomial B of degree at most D
with constant coefficient one, put epsilon=||B-1||_xi and
A=[B Phi]_(<=D). Since no source term of degree greater than D
can contribute to A,

$$
 A=\Phi_D+[(B-1)\Phi_D]_{\le D},\qquad
 |A(\xi)-\Phi_D(\xi)|\le\epsilon\Phi_D(\xi).
 \tag{1}
$$

If epsilon<1 and Phi_D is nonzero, both B(xi) and A(xi) are
positive. This requires neither convergence of Phi_R(xi) nor a
tail bound. Also ||A||_xi<=(1+epsilon)Phi_D(xi) and
||B||_xi<=1+epsilon.

For a fixed nonnegative integral prefix f=F+2^e Z^k Phi and
deg F<=k, define C=BF+2^e Z^k A and n=D+k. Clear the rational
coefficients of B by a positive integer d. The full original
coefficient price of (dB,dC) is bounded by

$$
 d3^n(1+\epsilon)
       \bigl(1+F(\xi)+2^e\xi^k\Phi_D(\xi)\bigr). \tag{2}
$$

All original-prefix terms are included. If this pair has contact L,
its actual dyadic precision is still computed from the entire tail;
(1) does not infer any contact or precision. Clearing a power of two
in d raises price and precision by the same amount. The uncancelled
odd part of d can still defeat the margin.

## A short polynomial head can replace constant-term dominance

Write B=H+T with deg H<m, ord T>=K>=m and deg B<=D. Set
M=Phi_D(xi)>0 and E=Phi_D(xi)-Phi_(D-m+1)(xi). Finite
convolution gives

$$
 |B(\xi)-H(\xi)|\le\|T\|_\xi,\qquad
 |A(\xi)-H(\xi)M|\le\|H\|_\xi E+\|T\|_\xi M.
$$

Indeed [H Phi]_(<=D)(xi)=sum_i H_i xi^i Phi_(D-i)(xi),
and each omitted terminal mass is at most E. Thus

$$
 \|T\|_\xi+\|H\|_\xi E/M<|H(\xi)|                 \tag{P1}
$$

makes B(xi),A(xi) have the same nonzero sign as H(xi). This
still uses only a finite prefix. The full original price is bounded
by 3^(D+k)||B||_xi(1+F(xi)+2^e xi^k M), including a clearing
factor if B is rational. Contact, dyadic precision and evaluated
content remain separate obligations.

Two exact literal examples use p_0=0, clock g_j=1 and support
increments p_i-p_(i-1)=i+6+eta_i. Both keep prefix Z^6 and
K=2D+2-L=14. Their integral denominators are retained with
[[theory/g1_tower/L3319_odd_unit_head_obstruction/evidence/_index|re-runnable exact evidence]].

| Defects eta_i | D,L | Allowed head degrees | Certified paid margin |
|---|---|---|---|
| One at i=12 | 93,174 | 0 through 7 | More than 39 bits |
| One at every multiple of 12 | 96,180 | 0 through 1 | More than 17 bits |

The retained rows fail constant-term dominance but pass (P1).
These are finite members of literal coefficient lattices, with no
claim that either infinite word is realized by a positive integer.
They show why fixing the head to (1,0,...,0) can miss paid forms.

## The exact legal-head index is not a directional height bound

Put t=L-D-1 and K=D+1-t. Keep head coefficients 0,...,m-1,
set m,...,K-1 to zero, and keep every tail coefficient K,...,D.
Write the contact matrix as (F E), with E a nonsingular t by t
integer matrix. The legal integral heads form

$$
 \Lambda_m=\{h\in\mathbb Z^m:E^{-1}Fh\in\mathbb Z^t\},\qquad
 [\mathbb Z^m:\Lambda_m]=\frac{|\det E|}{\Delta(E\ F)},       \tag{P2}
$$

where Delta is the gcd of the full-size minors. To prove the index,
map h to Fh modulo EZ^t. Its image is (EZ^t+FZ^m)/EZ^t;
the index of EZ^t+FZ^m in Z^t is Delta. This includes the actual
odd index. It does not bound the height of a head outside H(xi)=0,
even when the finite odd quotient is cyclic or its evaluated image
has index one.

Multiplying both A,B by Z^s, and replacing the cut (D,L) by
(D+s,L+s), multiplies the original u,v and price by 2^s and
adds s to raw dyadic precision. Its primitive margin is unchanged.
Removing such a factor can therefore reveal a useful smaller
effective cut inside a larger complete source. It does not change
the original bank or omit an intervening part of the source.

## An integer orbit bounds the weighted prefix

At successive odd-run starts of one positive divergent shortcut orbit,
write Y_i=x_i+1, odd-run lengths d_i and following even lengths g_i.
Let S_0=G_0=0, S_(i+1)=S_i+d_i and G_(i+1)=G_i+g_i. The exact
recurrence is

$$
 Y_{i+1}=a_iY_i+b_i,\quad
 a_i=(3/2)^{d_i}2^{-g_i},\quad b_i=1-2^{-g_i}\in(0,1).
$$

Put A_j=product_(i<j)a_i and W_j=Y_j/A_j. Direct telescoping and
the same recurrence give the two equal expressions

$$
 \frac{W_j}{Y_0}
 =1+\frac1{Y_0}\sum_{i<j}(2^{g_i}-1)2^{G_i}\xi^{S_{i+1}}
 =\prod_{i<j}\frac{Y_{i+1}}{Y_{i+1}-b_i}.          \tag{3}
$$

The Y_i are distinct even positive integers: a repeated odd-start
state would make the deterministic orbit eventually periodic. Since
y/(y-1) decreases for y>1, for j>=1 equation (3) implies

$$
 \frac{W_j}{Y_0}
 \le\prod_{k=1}^j\frac{2k}{2k-1}
 =\frac{4^j}{\binom{2j}{j}}\le2\sqrt j.             \tag{4}
$$

The last inequality needs no asymptotic formula. It is equality at
j=1 as an upper bound, and the squared ratio of successive products
is at most (j+1)/j because 4j(j+1)<(2j+1)^2.

For the literal source normalized after the initial depth d_0,
p_i=S_(i+1)-d_0, c_i=(2^g_i-1)2^G_i and
f=Z^d_0 Phi, equation (3) reads
W_j=Y_0+xi^d_0 sum_(i<j)c_i xi^p_i. There are at most D+1
supported indices with p_i<=D. Thus

$$
 \Phi_D(\xi)\le2\xi^{-d_0}Y_0\sqrt{D+1}.          \tag{5}
$$

Every shallow burst is retained. For a fixed later prefix
decomposition, its nonnegative tail is a scaled subset of the same
sum, so an analogous bound holds with a prefix-dependent constant.
Combining (2) and (5) bounds the logarithmic full price by
log_2 d+log_2(3)D+O(log(D+2)) for epsilon bounded below one.
The constant may depend on the original bank and fixed prefix. It
does not vary with the chosen cut.

This is an arithmetic input absent from arbitrary formal words:
the sorted distinct even integers are used in (4). It strengthens
the [divergent-orbit drift bound](volume_duality/_index.md) to

$$
 0\le\log_2(Y_j/Y_0)
       -\bigl(\log_2(3/2)S_j-G_j\bigr)
 \le1+\tfrac12\log_2 j.                            \tag{6}
$$

The lower zero in (6) bounds the displayed difference, not
log_2(Y_j/Y0) separately. Neither (4) nor (6) proves that W_j
converges. A proof using a real infinite tail must still establish
its convergence; the finite-head argument (1) avoids that premise.

## Remaining arithmetic and controls

To use (2) at a hypothetical fixed integer bank one still needs a
source member B with epsilon<1 and an odd denominator small enough
for its actual dyadic precision. Fixed canonical heads have not
supplied that height bound, and full-source volume does not imply it.
This identifies the same unresolved supplier rather than declaring
its price paid from positivity alone.

[[theory/g1_tower/L3319_odd_unit_head_obstruction/_index|An explicit odd-unit countermodel]]
shows that coefficient positivity, quadratic support, clock-one
valuations, a bounded real prefix and Phi_2(1)=-1 do not suffice.
It has all those properties and (Z^3 Phi)_2(xi)=-8. For D>=256,
L=ceil(9D/5) and m=floor(D/32), every legal head of the form in
(P2) with coefficient height at most 2^(D/32) satisfies H(xi)=0.
Thus a generic small-vector argument may remain entirely in the
head-evaluation kernel. The countermodel fails the finite ordinary
identity 1+sum_(i<j)c_i=2^G_j. A supplier using the literal
cumulative powers and their coupling to support is still open.

For the minus-sign map the positive numerator conclusion used by the
consumer need not hold. An eventually cyclic positive orbit repeats
its even banks, so (4) is not available for arbitrarily many starts
of that cycle. No cyclic root is removed. The multiplier-five map
does not have this literal integer Y=x+1 recurrence. These bounds
therefore supply no transfer that excludes an admissible control.
