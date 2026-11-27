---
name: theory/g1_tower/L1451_affine_carry_certificates/_proof
desc: |
  Proof of the affine carry certificates, their zero exceptions and the
  exact endpoint factorizations that distinguish cancellation from saturation.
tags: []
sources: []
created: 2026-10-24T17:50:42Z
updated: 2026-10-24T17:50:42Z
---

# theory/g1_tower/L1451_affine_carry_certificates/_proof

[[theory/g1_tower/L1451_affine_carry_certificates/_index|..]]

***

**Verification record.** Complete author-recorded elementary argument, tier 0.
The statement concerns finite certificates. No assertion that H1 supplies
such certificates with unbounded lower bounds is proved here.

## Exact affine banks

For a prescribed parity prefix `w`, let `O_t` count its ones before `t`,
and set `C_0=0`,

\[
C_{t+1}=3^{w_t}C_t+w_t2^t.
\]

Direct induction in the shortcut map gives
`x_t=(3^O_t M+C_t)/2^t`. At an anchor whose complete odd run has depth `d`,

\[
m=\frac{x_t+1}{2^d}=aM+b,\qquad
a=\frac{3^{O_t}}{2^{t+d}},\quad
b=\frac{C_t+2^t}{2^{t+d}}.                    \tag{1}
\]

Every positive integer realizer of the prefix has a positive odd integer
bank there. The formulas themselves are rational identities for a formal
variable `M`; this alone does not make their banks integers.

A complete reset from depth `d` through a zero gap `g` to depth `e`
has `2^(e+g)m'=3^d m+2^g-1`. Composing windows retains all carries:
if the current composed data are `(D,K,A)` and the next reset has
depth `d`, gap `g` and next depth `e`, their update is

\[
(D,K,A)\longmapsto
(D+d,\ K+e+g,\ 3^d A+(2^g-1)2^K).
\]

Starting with `(0,0,0)`, any nonempty window has a positive odd carry.
The endpoint depth is part of the specified prefix.

## Carry annihilation and nonvanishing

Let window `j` have data `(D_j,K_j,A_j)`. For an integer vector `u`
with `sum u_j A_j=0`, summing the reset equations gives

\[
3^{D_*}\sum_j u_j3^{D_j-D_*}m_j
=\sum_j u_j2^{K_j}m'_j,\qquad D_*=\min_j D_j.
\]

The sum on the left after removing `3^D_*` is an integer. Since that
factor is odd, the sum is divisible by `2^K`, where `K=min K_j`.
Substituting (1) identifies it with `U_u M+V_u`.

If `U_u != 0`, the only possible zero is `M=-V_u/U_u`. A nonpositive
root, a noninteger root, or a root failing the specified parity prefix is
inadmissible. In these cases

\[
2^K\le |U_uM+V_u|\le |U_u|M+|V_u|,
\]

which proves the single-form bound. If the root is an admissible positive
integer, the bound has an exception at that integer and must not be used
there.

For two forms with `U_u V_v-U_v V_u != 0`, they cannot both vanish at
the same `M`. At least one consequently has absolute value at least `2^K`.
For `M>=1`, both absolute values are at most

\[
M\max(|U_u|+|V_u|,|U_v|+|V_v|)=MB.
\]

This proves the pair bound without a root exception. The same fixed
integer must realize every position used in the certificate; independently
chosen local realizers do not justify (1) with a common `M`.

## A full-rank root exception

The first five anchors of the orbit of 7 have `(t,d,g)` equal to
`(0,3,1)`, `(4,1,2)`, `(7,1,3)`, `(11,1,1)`, `(13,1,1)`.
The first four one-reset windows have

\[
(D_j,K_j,A_j)=(3,2,1),(1,3,3),(1,4,7),(1,2,1).
\]

Their bank coefficients `(a_j,b_j)` are

\[
(1/8,1/8),\quad(27/32,35/32),\quad
(81/256,201/256),\quad(243/4096,2395/4096).
\]

Here `D_*=1`, `K=2`. The vector
`u=(629,-963,295,195)` annihilates `(1,3,7,1)` and has

\[
U_u=9/4096,\qquad V_u=-63/4096.
\]

Its affine form vanishes at the actual seed 7. Omitting the root condition
would give the false bound `7 >= 16321/9`.
This is not explained by a rank-one image: the annihilators
`(3,-1,0,0)` and `(7,0,-1,0)` have affine determinant `45/64`.
Full rank does not make every individual form nonzero.

More generally, suppose two annihilators have independent affine images
`(U_1,V_1)`, `(U_2,V_2)`, and `R` is any positive integer realizer.
Their evaluations `h_j=U_j R+V_j` are integers. Then
`h_2 u_1-h_1 u_2` is another integer annihilator whose affine image is

\[
(U_1V_2-U_2V_1)(1,-R).
\]

It is a nonzero form vanishing at `R`. Thus an integer realizer itself
supplies a rational direction in the image lattice. Controlling two
independent directions, or checking the single-form root, is essential.

## Common-endpoint cancellation

Write three successive windows, for an odd multiplier `q` and common
offset sign `c`, as

\[
2^K m_1=q^D m_0+cA,\quad
2^L m_2=q^E m_1+cB,\quad
2^J m_3=q^F m_2+cC.
\]

Their unsigned composed carries are

\[
P=q^EA+2^KB,\quad Q=q^FB+2^LC,\quad
R=q^FP+2^{K+L}C.
\]

Direct expansion gives

\[
PQ-BR=2^Lq^EAC,\qquad
Bq^Dm_0-Pm_1=-A2^Lm_2,\qquad
Qq^Dm_0-Rm_1=-A2^{L+J}m_3.                  \tag{2}
\]

When the carries and banks are odd, the first two expressions have exact
2-adic valuation `L`, and the third has valuation `L+J`.
Dividing out common odd factors does not improve these valuations.
For example, the second expression's absolute lower bound `A2^L` is
exactly the old requirement `|m_2|>=1`. Cancelling a common-endpoint
carry therefore does not by itself provide extra saturation. Equations
(2) do not rule out disjoint-window annihilators or their affine reduction.

## Controls and scope

For `(q,c)=(3,1),(3,-1),(5,1)`, use `y=(q-2)x+c`.
An odd step sends `y` to `qy/2`; an even step sends it to `(y+c)/2`.
Hence the reset is `2^(e+g)m'=q^d m+c(2^g-1)` in this coordinate.
The carry annihilation proof is unchanged: the common sign cancels.
The affine bank coefficient is now computed from this coordinate and
the appropriate prefix map, not from the multiplier-3 formula (1).

The period maps of the positive-depth cycles through `1` for 3x+1,
`5` for 3x-1, and `1` for 5x+1 are respectively

\[
m'=(3m+1)/4,\qquad m'=(9m-1)/8,\qquad
m'=(25m+7)/32.
\]

All fix `m=1`. Equal-period annihilators vanish on these banks; the
single-form rule retains this exception and the independent-pair rule
cannot contradict it. The 3x-1 fixed point `x=1` has `y=0` and is
outside the positive-depth chart. For 5x+1 the coordinate must also
satisfy `y=1 (mod 3)`.

The finite criterion uses oddness of `q` for dyadic cancellation, common
offset for carry elimination, integer banks for divisibility, and `M>=1`
for the pair norm bound. Positive offset and multiplier 3 alone supply
no H1 growth theorem. The pair criterion is deliberately sign-insensitive.
If its normalized norms tend to zero, the same argument after clearing
a fixed odd denominator also excludes rational realizers. Such a supplier
may therefore demand more than positive-integer exclusion. No equivalence
or strict weakening of L527 is asserted for that particular supplier.
