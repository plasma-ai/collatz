---
name: theory/g1_tower/L1450_unequal_toll_pair_exclusion/_proof
title: Proof
desc: |
  An unequal-Mersenne-toll determinant, its exact no-wrap and gcd
  estimates, and the carry-preserving composition excluding the
  fixed-gap schedule while proving its DIV* and TENDING properties.
tags: []
sources: []
created: 2026-10-24T17:12:54Z
updated: 2026-12-09T08:21:53Z
---

# Proof

***

Write `alpha = log_2 3`. The elementary certificates
`3^2 > 2^3`, `3^5 < 2^8` and `3^29 < 2^46` give

\[
3/2<\alpha<8/5,\qquad \alpha<46/29.
\]

## The unequal-toll determinant

Let `d,e,f,g,h` be positive integers with `e >= d`. Put

\[
A=2^g-1,\quad B=2^h-1,\quad s=e-d,\quad
K=\min(g+e,h+f),
\]
\[
r=[-A3^{-d}]_{2^{g+e}},\qquad
u=[-B3^{-e}]_{2^{h+f}}.
\]

Both residues are positive odd integers. Their defining congruences imply

\[
Br\equiv A3^s u\pmod {2^K}.                    \tag{1}
\]

Indeed, multiply `r3^d = -A` by `B`, multiply `u3^e = -B` by `A`, and
cancel the odd unit `3^d`, all modulo `2^K`.
If both positive products in (1) are below `2^K`, they are equal. Consequently

\[
r\ge \frac{A3^s}{\gcd(B,A3^s)}.                \tag{2}
\]

This is a divisibility statement: reduce the equality `Br=A3^su` by the
gcd of its two coefficients. It uses the actual tolls, without replacing
either gap by an alternative completion.

Two elementary facts price (2). Euclidean reduction of exponents gives
`gcd(2^g-1,2^h-1)=2^gcd(g,h)-1`. Also

\[
3^{v_3(2^h-1)}\le 3h.                         \tag{3}
\]

For odd `h` the valuation is zero. For `h=2k`, it is
`v_3(4^k-1)=1+v_3(k)`: a power of 4 with exponent prime to 3 gives a
geometric sum nonzero modulo 3, and replacing an exponent by three times
it increases the valuation by one, since for `z=1 mod 3`,
`v_3(z^2+z+1)=1`. This proves (3) and includes its exact justification.

## Adjacent exclusion for the prescribed schedule

Fix `d >= 500` and set

\[
e=\lceil6d/5\rceil,\quad f=\lceil6e/5\rceil,
\quad g=\lceil3d/10\rceil,\quad h=\lceil3e/10\rceil,
\quad j=\lceil d/2\rceil,\quad j'=\lceil e/2\rceil.
\]

Here `h>g`, `f>e`, and `K=g+e >= 3d/2`. The ceiling bounds are

\[
d/5\le s\le(d+4)/5,\quad
3d/10\le g\le(3d+9)/10,\quad
h\le(18d+57)/50,
\]
\[
j\le(d+1)/2,\qquad j'\le(6d+9)/10.
\]

If `r<2^j` and `u<2^j'`, then

\[
\log_2(Br)<h+j\le(43d+82)/50<3d/2\le K,
\]
\[
\log_2(A3^su)<g+(8/5)s+j'
 \le(61d+154)/50<3d/2\le K.                    \tag{4}
\]

Thus (2) applies. Write `D=gcd(A,B)`. Since
`gcd(g,h) <= h-g`,

\[
\frac{A}{D}>2^{2g-h-1},\qquad
\gcd(B,A3^s)\le D\,3^{v_3(B)}.
\]

Equations (2)--(3) and `alpha>3/2` therefore give

\[
r>\frac{2^{2g-h-1+(3/2)s}}{3h}
 \ge \frac{2^{(27d-107)/50}}{3h}.              \tag{5}
\]

For all integer `d>=500`, `3h<=2^floor(d/50)`. To check the whole range,
write `d=500+50k+a` with `0<=a<=49`. Then
`3h<597+54k<1024(1+k)<=2^(10+k)`.
Hence (5) implies

\[
r>2^{(26d-107)/50}>2^{(d+1)/2}\ge2^j,          \tag{6}
\]

contrary to the assumed failure. At least one residue in every adjacent
pair is saturated at its stated half-depth threshold. In particular,
infinitely many indices are saturated.

## Carry control and the finite-prefix seed bound

First suppose `d_0>=500`. At the start of run `i`, let
`t_i=sum_(a<i)(d_a+g_a)` and `O_i=sum_(a<i)d_a`. Write
`A_i=2^t_i/3^O_i` and `S_i=S_(t_i)`. Direct summation of the odd-step
deposits gives

\[
A_{i+1}=A_i\frac{2^{d_i+g_i}}{3^{d_i}},\qquad
S_{i+1}=S_i+A_i\bigl(1-(2/3)^{d_i}\bigr).     \tag{7}
\]

Since `d+g+1 <= (13d+19)/10 < 3d/2 < alpha d`, we have
`A_(i+1)<A_i/2`. Thus `A_i<=2^(-i)` and `0<=S_i<2`.
For `H_i=3^O_i(1+S_i)/2^t_i`, this gives `H_i>=1` and

\[
\delta_i:=\log_2H_i-d_i
 <(\alpha-13/10)O_i-d_i+2
 <\frac{25}{58}d_i+2.                         \tag{8}
\]

Here `sum_(a<i)d_a<5d_i` follows from `d_(a+1)>=6d_a/5`, and
`5alpha-15/2<25/58` follows from the certificate `3^29<2^46`.
The positive deposits in (7) have been bounded, not discarded.

Now let one positive integer `M` realize a prefix through the next run
after run `i`. If `x=T^t_i(M)`, exactness of the current run gives
`x+1=2^d_i m` with positive odd integer `m`. Odd iteration sends
`x+1` to `3^d_i m`, and the following even gap gives

\[
2^{g_i+d_{i+1}}m'=3^{d_i}m+2^{g_i}-1.
\]

Thus `m>=r_i`. The full-prefix affine identity gives
`x=3^O_i(M+S_i)/2^t_i<=M H_i`. Since `H_i>=1`,

\[
M+1\ge\frac{2^{d_i}r_i}{H_i}.
\]

At every saturated index, (8) yields

\[
\log_2(M+1)>\frac{2}{29}d_i-2.                \tag{9}
\]

These finite-prefix lower bounds are unbounded. No fixed positive integer
realizes the entire word. The first letter excludes the seed zero.

For arbitrary `d_0>=1`, the strictly increasing depth sequence reaches 500.
An integer realizer of the whole word would give a positive integer
realizer of that tail, contradicting the preceding argument.

Each finite parity word has one residue class modulo `2^N`: appending a
letter chooses between the two lifts of the previous class, since adding
`2^N` changes the next state by the odd number `3^O_N`. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Therefore its least
representatives satisfy `R_(N+1)=R_N+epsilon_N 2^N`, with `epsilon_N` zero
or one. If they were bounded they would eventually be constant, producing
an integer realizer of the whole word. Their unboundedness and monotonicity
give `R_N -> infinity`.

## The positional horn and growth

For a run anchor put `B_i=3d_i-2t_i`. From depth 500 onward,

\[
B_{i+1}-B_i=3d_{i+1}-5d_i-2g_i
 \le-2d_i+12/5<0.
\]

Inside a run scores decrease by five per letter, and zero positions have
score `-2t`. The next anchor is consequently the highest later anchor.
At the even exit of run `i` its discounted clearance is

\[
Q_i=3d_{i+1}-2g_i\ge3d_i-9/5>0.
\]

A point of remaining run depth `a` is pd exactly when `5a>=Q_i`.
No gap point is pd. Every sufficiently late anchor is pd, and every late
pd depth is at least `Q_i/5 -> infinity`. This proves recurrence and the
tending, not merely unbounded, horn.

Equation (7) makes the anchor products `P_(t_i)` grow by more than two
per block. Within each block `P_N` first increases through the ones and
then decreases through the zeros to the next, larger anchor value.
Consequently `P_N -> infinity` at all positions, and
`P_N(1+S_N) -> infinity`. A finite initial segment changes the positive
multiplicative factor only, so this holds for every `d_0>=1`.

## Controls and exact scope

For `T_(q,c)(x)=(qx+c)/2` at odd `x` and `x/2` at even `x`, put
`y=(q-2)x+c`. An odd step sends `y` to `qy/2`, and an even step sends it
to `(y+c)/2`. At finite nonzero-depth anchors the reset identity becomes

\[
2^{d'+g}m'=q^dm+c(2^g-1).
\]

For `c=1` or `-1`, the determinant (1) holds with `q` replacing 3; the
common sign cancels. It is not a sign-specific exclusion by itself.
The estimates (3), (4), (7) and (8) specifically use multiplier 3, its
order at 3, and `log_2 3<46/29`. The positive offset makes `S_i>=0`, and
positive integer realization supplies the order bound `m>=r_i` and one
fixed finite `M` in (9).

The 3x-1 fixed point 1 has `y=0` and is outside the finite-depth reset
coordinates. Its other displayed cyclic controls, and the 5x+1 cycles,
obey their reset identities and have bounded periodic depths. They fail
the growing schedule hypotheses. The 5x+1 coordinate additionally requires
`y=1 mod 3`; its multiplier does not meet the proof's growth estimates.
No assertion of divergence for a particular 5x+1 seed is used.

The result excludes the specified words. It supplies no general selection
of affordable pairs on an orbit-selected H1 tape, especially across long
bursts of shallow runs.
