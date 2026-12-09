---
name: theory/g2_divergence/L4887_bounded_lag_formal_carry_controls/_proof
title: "Finite control and its two infinite continuations"
desc: "Residue lifting, positive block forcing, and feedback estimates for formal integer carries."
tags: []
sources: []
created: 2026-10-28T05:50:00Z
updated: 2026-12-09T08:21:53Z
---

# Finite control and its two infinite continuations

***

## Exact interface and potential comparison

At a state (a,c), choose e in {0,1}, and set

    f=(e+c) mod 2, a'=a+f-e,
    k=f+min(a,0)-min(a',0) in {0,1},
    c'=[3^k c+q'(1-f)-p'(1-e)]/2,
    p=3^max(a,0), q=3^max(-a,0).

This is the recurrence of L4873. It preserves integral c. For ordinary
half-sources e is an actual parity; here it is a control choice.
With E=c/q it gives

    E'=(3^f/2)E+eta,
    eta=[(1-f)-3^a'(1-e)]/2.

For either formal track define P_Z and tau_Z as in the statement.
For finite H>=t, write tau_Z^H for the sum ending before H and
w_Z(u)=P_Z(t)/P_Z(u). At a one w changes by a factor 2/3; at
a zero by a factor 2. Summing these increments proves

    sum_(t<=u<H) w_Z(u)+3w_Z(H)=3+4tau_Z^H(t).       (1)

Since a=1+s_X-s_Y, at every u, including H,

    w_Y(u)/w_X(u)=3^(a_u-a_t).

Thus if A_min<=a_u<=A_max throughout [t,H],

    3^(A_min-a_t)(3+4tau_X^H)
      <=3+4tau_Y^H
      <=3^(A_max-a_t)(3+4tau_X^H).                 (2)

The terminal term in (1) is retained in this comparison. When the
reciprocal multipliers are summable, its limit is zero and (2) holds
for infinite potentials. In particular a tail bound |a|<=K gives

    tau_Y <= (3/4)(9^K-1)+9^K tau_X,
    tau_X <= (3/4)(9^K-1)+9^K tau_Y.               (3)

For positive real affine shadows starting at Y_0=h and X_0=3h+2,
composition of the prescribed branches gives

    Lambda_Z=lim (Z_t+1)/P_Z(t),
    Z_t+1=P_Z(t)Lambda_Z-tau_Z(t),
    c_t=q_t G_t Delta+p_t tau_Y(t)-q_t tau_X(t),   (4)
    Delta=Lambda_X-3Lambda_Y=lim E_t/G_t.

These formulas follow by summing the positive even-step kick in the
coordinate Z+1. Convergence follows whenever sum 1/P_Z is finite;
no ordinary-orbit result is being imported for formal paths.

## Finite controller and all integer lifts

For every a in {-5,-4,-3}, every residue c modulo 512, and each
r in {5,6}, the retained table supplies a nine-letter output word
whose forced input has weight r and whose every lag stays in that band.
There are exactly 3*512*2=3072 rows. The checker replays every row,
checks every intermediate lag, verifies the forcing, and independently
realizes its labels at positive ordinary endpoint values. These freely
chosen endpoints are not identified with the initial half-source pair.

The certificate applies to all integer lifts. If entering carries differ
by 512v, then after j prescribed steps their difference is

    2^(9-j) 3^(sum of the first j transition exponents) v.

For j<9 this is even. Induction forces equal parities and lag labels
throughout the row. The finite certificate and this induction prove
the unbounded integer assertion; finite sampling of large carries is
not the justification.

For a word w of length L let Cplus(w) satisfy

    2^L(Z_L+1)=3^|w|_1(Z_0+1)+Cplus(w).

It is computed left to right by multiplying by 3 at a one and adding
2^j at a zero in position j. Each controller row gives

    E_next=lambda_r E+beta,
    lambda_5=243/512, lambda_6=729/512,
    beta=[Cplus(f)-3^a_next Cplus(e)]/512.         (5)

Among length-nine words of weight r the minimum numerator is
2^r(2^(9-r)-1), and the maximum is 3^r(2^(9-r)-1): exchanging
an adjacent 10 for 01 increases the numerator. For r=5,6 this
puts the input numerator between 448 and 5103. The unrestricted
length-nine maximum is 6561. Since a_next<=-3,

    delta=205/512 <= beta <= B=5103/512.          (6)

The endpoint exponents in (5) matter; replacing them by an entry
exponent would give an incorrect forcing.

## Entry and feedback

From (1,0), the following output word reaches (-4,-69201):

    001111111111111111111111011110111010110110111011101111010111

Its normalized negative carry is C_0=-E_0=2563/3. The finite entry
is directly checked. Initial common odd letters leave (1,0) fixed.

At controller block j let R_j=1000+floor(sqrt(j)). Choose weight six
if C_j<R_j and weight five otherwise. Then (5) says

    C_(j+1)=lambda_r C_j-beta_j.

The interval

    (2/5)R_j <= C_j <= (3/2)R_j                   (7)

is invariant. Indeed R increases by at most one. For the lower bound
use (2/5)lambda_6 R-B >= (2/5)(R+1) in the expanding case,
and lambda_5 R-B >= (2/5)(R+1) in the contracting case. Both
hold for R>=1000. For the upper bound use lambda_6<3/2 and
lambda_5<1. The initial C_0 is inside the interval.

There are at most four input zeros in a block, so every partial
multiplier is at least 1/16. Throughout this band |eta|<=1/2.
The accumulated forcing divided by the partial multiplier therefore
has absolute value at most 9*16/2=72. Consequently the normalized
negative carry inside a block lies between

    (C_j-72)/16 and (3/2)^6(C_j+72).              (8)

In particular it stays strictly positive and is of order sqrt(j)
on the whole tail, not merely at block endpoints. The q factors are
between 27 and 243, giving |c_t|=Theta(sqrt(t)).

Let G_j now denote the multiplier from the controller entry to block
j. Dividing the recurrence by G gives

    C_J/G_J=C_0 product_(j<J)(1-v_j),
    v_j=beta_j/(lambda_r C_j).

There are constants d,D>0 such that d/R_j<=v_j<=D/R_j, and
0<v_j<1/10. Thus

    log G_J=log(C_J/C_0)+Theta(sum_(j<J)1/R_j)
           =Theta(sqrt(J)),
    C_J/G_J -> 0.                               (9)

The partial-block estimates extend these facts to all clocks.
Hence sum_t 1/G_t converges, while E_t/G_t tends to zero.
Bounded lag makes P_Y comparable with P_X, so both completions
in (4) exist and are finite positive for positive initial shadows.
Equation (4) with Delta=0 gives

    tau_X=C+3^a tau_Y >= C -> infinity.

Comparison (2) forces tau_Y to infinity as well.

For J_t=q_t(1-f_t)-p_t(1-e_t), the exact step product is

    (E_N/G_N)/(E_T/G_T)=product_(T<=t<N)(1+J_t/c_t).

On the escaping tail each factor is positive and J_t/c_t tends to
zero. If the sum of negative parts were finite, the negative part
of the logarithm would be summable, so this positive product could
not tend to zero. By (9) it does tend to zero. Therefore the inward
sum in the statement diverges. Also sum 1/|c_t| diverges directly
from its square-root order.

## Constant growth, formal depth, and shadows

Choose the weight-six row forever from the same entry. Then

    E_j/lambda_6^j
      -> E_0+sum_(i>=0) beta_i/lambda_6^(i+1)
      <= -2563/3+B/(lambda_6-1)<0.               (10)

The limiting value is finite and negative, and the finite entry
multiplier preserves its sign. Carry therefore escapes exponentially
and Delta<0. The uniform partial-block bounds again give reciprocal
summability for both tracks.

In either mode each input block has five or six ones and length nine.
An input odd run crosses at most one block boundary and has length
at most twelve. The output weight is r+a_start-a_end, between
three and eight, so its odd runs have length at most sixteen.
Define the formal depth as the number of remaining consecutive ones
at a clock. The full future envelopes after the entry satisfy

    D_X(t)=sup_(u>=0)(3d_X(t+u)-2u)<=36,
    D_Y(t)<=48.

Both formal words are H2. They do not give an H1 companion.

Choose a positive irrational h and set n=2h+1. Apply the prescribed
affine branches to Y_0=h and X_0=3h+2. Positivity and P_Z->infinity
give positive divergent shadows. At distinct clocks the coefficients
of h are distinct: equality would require a nontrivial equality of
a power of three and a power of two. Their other coefficients are
rational, so irrational h prevents repeated values on each track.
The branch labels here are formal, not integer parities.

For the constant-growth path, Delta is fixed by the words while
Lambda_Y grows with h. For sufficiently large positive irrational h,

    Lambda_X/Lambda_Y=3+Delta/Lambda_Y in (1,3),

which is outside 3^Z. Thus an integer-carry parity link does not
force a ternary-power completion ratio for positive real shadows.

## Finite ordinary realizations and exact scope

Each finite input parity word determines a unique residue modulo its
power of two. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) Choosing its positive representative, including n's
initial odd step, gives an ordinary n and h=(n-1)/2. The carry
recurrence forces the prescribed output parities. The checker includes
one common initial odd letter, reconstructs such sources at horizons
256,512,1024,2048 in each mode, and checks every displayed input
value is at least n. It also replays 4096 feedback blocks and 1024
growth blocks. These checks supplement the analytic proof; they do
not assert a common ordinary source across unbounded horizons.

The infinite words define 2-adic sources. No positive ordinary source
for either infinite word is provided. Ordinary determinism and fixed
original binary lifts cannot be replaced by integrality of c: the
formal carry has two controlled successors, and a repeated carry state
does not require repeated endpoint values.

The sign controls remain distinct. The j-fold odd inverse is
(2/3)^j(y+1)-1 for 3x+1, eventually negative at fixed positive y;
for 3x-1 it is (2/3)^j(y-1)+1, positive when y>=1. The latter
map's cycle 5,7,10 has multiplier 9/8; in coordinate x-1 its
even-step kick is negative. It does not supply the nonnegative
potential used in (1)-(4). Projection operations also survive 5x+1.
No cycle exclusion or quinary convergence follows from this theorem.
