---
name: theory/g2_divergence/L4700_square_band_seed_irrationality/_proof
title: Two-place carry proof for the arbitrary-swap square bands
desc: Small binary-kernel vectors have a ternary nonvanishing certificate at each depth transition, and their binary precision outruns the height of one fixed rational source.
tags: []
sources: []
created: 2026-10-27T08:58:52Z
updated: 2026-12-09T08:21:53Z
---

# Two-place carry proof for the arbitrary-swap square bands

***

This proves the exact statement of
[[theory/g2_divergence/L4700_square_band_seed_irrationality/_index|L4700]].
The proof is author-recorded; its verification scope is stated on that card.

## Affine words and the single source

For a binary word of length t with O ones, direct composition of the branches
gives

$$2^t x_t=3^O x_0+B_t,$$

where B starts at zero and an appended bit v replaces it by
`3^v B+v 2^t`. The unique admissible source class is
`-3^(-O) B_t modulo 2^t`. These classes are compatible, and hence determine
one element of the two-adic integers. Conversely each compatible class
realizes the finite word: its two lifts have endpoints of opposite parity.
(This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)
This also proves that the least nonnegative residues stabilize precisely
when that one source is an ordinary nonnegative integer.

All rational-source arguments below retain one fixed rational number
`n=a/b`, with b positive and odd. They do not use a sequence of different
finite positive realizers.

## Stage data and uniform real bounds

Let W_0(D) have the low middle order `(D+2,D+1)` and W_1(D) the high order
`(D+1,D+2)`. Their affine data are

$$
A=3^O,\quad O=6D+8,\quad q=2^\ell,\quad
\ell=7D+13+e_D,
$$

with constants B and B+delta. Direct composition gives

$$\delta=3^{4D+6}2^{2D+2}. \tag{1}$$

For clarity, the deep block `1^d0` has map
`V_d(x)=[3^d(x+1)-2^d]/2^(d+1)`, and `110` has map
`U(x)=(9x+5)/8`. Interchanging the two middle deep blocks changes the
numerator of the middle pair by `3^(D+1)2^(D+1)`; including the
first block and the suffix yields (1).

The padding exists already at D=8. Its maximality gives

$$\frac43\le\lambda=\frac Aq<\frac{256}{3},\qquad
e_D-e_{D-1}\in\{0,6\}. \tag{2}$$

Indeed the upper permitted padding is the real number
`(6D+9)log_2(3)-7D-15`, whose increment `6log_2(3)-7` lies between zero
and six. Taking the greatest integer congruent to two modulo six proves
the second assertion. Each partial multiplier inside a stage is at least
one: the deep blocks and the bank blocks expand, and the final zeros
decrease only to lambda, which is at least 4/3.

At a binary prefix write

$$P_t=\frac{3^{O_t}}{2^t},\qquad S_t=\frac{B_t}{3^{O_t}}.$$

The contribution of each odd bit to the local S is at most 1/3, so
`B/A<=O/3` on a stage. At the beginning t of band
`j=m^2,...,(m+1)^2-1`, with m>=1, there are r=2m+1 stages of depth
D=m+8. Therefore

$$
P_t\ge(4/3)^{m^2},\quad \log_2P_t<\frac{13}{2}m^2,
\quad S_t\le\frac13\sum_{j\ge0}(6j+56)(3/4)^j=\frac{296}{3}.
\tag{3}
$$

The logarithm bound follows from `256/3<2^(13/2)`. These estimates hold
for every choice sequence. Also `delta/A=(4/9)^(D+1)<1`.

## Macro cancellation and a small integer vector

In one band let its choices be `epsilon_0,...,epsilon_(r-1)`, each zero or
one. Set K=A-q, alpha=q/A, and F_i=K x_i+B, where x_i is the carry at
the ith stage boundary of this band. The affine recurrence gives

$$
qF_{i+1}=AF_i+K\delta\epsilon_i,
\qquad
AF_0+K\delta\sum_{i<r}\epsilon_i\alpha^i=A\alpha^rF_r.
\tag{4}
$$

Put p=floor(3r/5), N=p+1 and M=r-p-1. There are M integer equations
in the N coefficients of Q, requiring the coefficients of
`Q(z) sum_(i<r) epsilon_i z^i` at degrees p+1 through r-1 to vanish.
Let P be its truncation through p. Each matrix entry is zero or one.

There is a nonzero integer Q satisfying these equations with

$$
\max|Q_i|\le4N^2,\quad \sum|Q_i|\le4N^3,
\quad \max|P_i|\le4N^3. \tag{5}
$$

To see this, let H=4N^2 and map the integer box `[0,H]^N` to its M
row sums. The image has at most `(NH+1)^M` possibilities. Since
`M<=2(N-M)`, one has `(H+1)^N>(NH+1)^M`. Two distinct box points
therefore have the same image. Their difference is Q; the bound for P
follows by convolution with zero-one coefficients. This includes M=0.

Homogenize at alpha:

$$Q_h=A^p Q(q/A),\qquad P_h=A^p P(q/A).$$

Multiplying (4) by Q(alpha), and using the cancelled coefficient interval,
proves that the integer-coefficient local form

$$
C x_t+E=A K Q_h x_t+A B Q_h+K\delta P_h,
\quad C=A K Q_h,\quad E=A B Q_h+K\delta P_h,
\tag{6}
$$

belongs to `2^(r ell) Z_2`. The discarded polynomial starts in degree r;
alpha has binary valuation ell, while all denominators here are odd.
At the original source, with `2^t x_t=A_0 n+B_0`, the pulled-back form is

$$
L_Q(n)=C A_0 n+C B_0+E2^t\in2^{t+r\ell}\mathbb Z_2. \tag{7}
$$

It remains essential to show that (7) is nonzero. Small height and high
divisibility alone do not do so.

## Backward ternary valuation at a band boundary

The negative periodic center of W_0(D) is z_D=-B/K. Since K is prime
to three, z_D and all its intermediate affine states are in the ternary
integers. Suppose x is the endpoint of either stage of depth D-1,
starting at any ternary integer. Then

$$
v_3(Kx+B)=\nu_D,
\qquad
\nu_D=\begin{cases}2,&e_D-e_{D-1}=6,\\2D+2,&e_D-e_{D-1}=0.
\end{cases} \tag{8}
$$

Here the entire earlier history is absorbed in ternary integers u and v:

$$
x=2^{-e_{D-1}}U^D(V_{D+2}(u)),\qquad
z_D=2^{-e_D}U^{D+1}(V_{D+3}(v)).
$$

These suffix formulas hold for either preceding middle order. Now

$$
U^j(y)=-5+(9/8)^j(y+5),\qquad
V_d(y)+5=9/2+3^d(y+1)/2^{d+1}.
$$

If the padding jumps by six, the difference of the constant terms is
`-5*2^(-e_D)*(2^6-1)`, of valuation two. Both bank corrections have
valuation at least 2D+2. If the padding is equal, factor
`2^(-e_D)*(9/8)^D` from x-z_D. The remaining leading term is
`(9/2)(1-9/8)=-9/16`, of valuation two, and the omitted terms have
valuation at least D+2>2. Since K is a ternary unit, (8) follows.

## Every small kernel vector is nonvanishing

For m>=1, N<=2m+2 and D=m+8 imply

$$4N^3\le32(m+1)^3<3^{2m+20}=3^{2D+4}. \tag{9}$$

The strict inequality holds at m=1 and persists: its right side grows by
a factor nine, while its left side grows by at most `(3/2)^3`.
Thus every nonzero coefficient of P and Q in (5) has ternary valuation
strictly below G=2D+4, and G<O.

If Q has actual degree d_Q and leading coefficient valuation a_Q, its
highest-degree term is the unique term of least ternary valuation in Q_h.
Consequently

$$v_3(Q_h)=O(p-d_Q)+a_Q,$$

and the analogous formula holds for nonzero P. In particular Q_h is
nonzero. If P=0, (8) proves that (6) is nonzero. If P is nonzero, a zero
in (6) would force equal valuations of its two grouped summands
`A Q_h(Kx+B)` and `K delta P_h`, hence

$$4D+6-\nu_D=O(1+d_P-d_Q)+a_Q-a_P. \tag{10}$$

The left side is either 4D+4 or 2D+4; its distance from O times the
integers is exactly G=2D+4. But `|a_Q-a_P|<G`. Equation (10) is
impossible. This proves nonvanishing for every small vector from (5),
including those with Q(1)=0. It uses neither signs of fitted coefficients
nor positivity of a rational continuation.

## Rational-source contradiction

Suppose the entire tape has source n=a/b with b positive and odd. For
sufficiently large t, its affine state is ternary integral:
`x_t=(3^(O_t) a/b+B_t)/2^t`, and O_t eventually exceeds v_3(b).
Thus (8) applies at every sufficiently late band boundary. Equations
(7)--(10) show that b L_Q(n) is a nonzero ordinary integer divisible by
`2^(t+r ell)`. If H_Q is the sum of the absolute coefficients of Q and
H is the sum of the absolute coefficients of L_Q, it follows that

$$2^{t+r\ell}\le\max(|a|,b)H. \tag{11}$$

The bounds above give

$$
\begin{aligned}
H&\le2^t A^{p+2}P_tH_Q
 \left(1+S_t+\frac{O/3+N}{P_t}\right)\\
 &\le2^t A^{p+2}P_t\,4N^3(4m+121).
\end{aligned} \tag{12}
$$

Indeed `|Q_h|<=A^p H_Q`, `|P_h|<=A^p N H_Q`, K<A,
`B/A<=O/3` and `delta/A<1`. In the final line use (3), P_t>=1,
`O/3=2m+56/3` and `N<=6m/5+8/5`.

The integer comparisons `3^12>2^19` and `3^5<2^8` give
`19/12<log_2(3)<8/5`. From (2) one obtains
`ell>O log_2(3)-13/2>19D/2+6`. Since
`p+2<=6m/5+13/5`, expansion gives

$$
r\ell-(p+2)\log_2A-\log_2P_t
>\frac{49}{50}m^2+\frac{2051}{50}m-\frac{3774}{25}.
$$

Together with (12), this yields

$$
t+r\ell-\log_2H>
\frac{49}{50}m^2+\frac{2051}{50}m-\frac{3774}{25}
-\log_2\bigl(4N^3(4m+121)\bigr)\longrightarrow+\infty.
$$

This contradicts the fixed upper bound `log_2 max(|a|,b)` from (11).
The source is irrational, as claimed.

## Map controls and the limit of the conclusion

Replacing +1 by -1 negates B and delta and reflects the periodic centers.
The same boundary mismatch excludes this exact grammar for rational signed
sources. It does not exclude signed cycles: for `110`, the signed local
form is x-5 and vanishes on the cycle through 5, which has no increasing
depth-band boundaries.

For the same words under the five-map, the swap difference is
`5^(4D+6)2^(2D+2)`. The corresponding suffix calculation uses
`U=(25x+7)/8` and
`V_d=[5^d(3x+1)-2^d]/(3*2^(d+1))`; its boundary valuation is zero
when the padding jumps and 2D+2 otherwise. Such local nonvanishing does
not reproduce the contradiction: the prefix multiplier now acquires the
additional cost `O_t log_2(5/3)`, of order m^3, whereas the available band
precision is of order m^2. No assertion about quinary divergence follows.

The proof has used a prescribed depth transition, a long band of common
slopes, and the bounded ternary prefix cost. General H2 gives none of
these inputs as stated. Its implication to a useful same-source form is
the separate open link in the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/variable_forms|variable-block carry construction]].
