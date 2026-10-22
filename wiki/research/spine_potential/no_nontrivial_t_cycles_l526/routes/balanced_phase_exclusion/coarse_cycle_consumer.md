---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_cycle_consumer
desc: |
  A coarse ternary kernel bound would exclude every nontrivial positive
  cycle. An exact finite descent check supplies the minimum fence;
  decorated words give the lower bound and an explicit repetition
  parameter closes the conditional implication. The upper bound is open.
tags: []
sources: []
created: 2026-10-21T05:43:10Z
updated: 2026-10-21T05:43:10Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_cycle_consumer

***

This is an author-recorded conditional argument toward
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526's exclusion
of nontrivial positive cycles]]. Its coarse upper estimate is unproved.
The finite minimum input, normalization, repeated-word multiplicities and
parameter choice below do not supply that estimate. No source theorem or
Diophantine approximation bound is used in this implication.

## The actual coarse quantity

Use the literal carry and composition convention of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/_index|balanced
route]]. For the uniform law on words of length `A` and weight `K`, put

\[
 D=2^A-3^K>0,\quad N=\binom AK,\quad x(w)=S(w)/D,
 \quad \theta_q(w)=\frac{S(w)q^{-1}\bmod D}{D}.
 \tag{1}
\]

Here `q=3^m`, so both modular inverses used below exist. If
`r_q(w)=S(w)D^{-1} mod q`, then

\[
 \theta_q(w)=\frac{x(w)-r_q(w)}q\pmod1.                 \tag{2}
\]

To check (2), write `qh=1+jD`, where `h=q^{-1} mod D`.
Then `hS/D=x/q+jS/q` and `jS=-r_q(w) mod q`. This keeps the
literal offset and the whole conductor.

For every `q=3^m`, `m>=1`, define `n=floor(q/4)` and

\[
 F_n(t)=\frac{\sin^2(\pi(n+1)t)}{(n+1)\sin^2(\pi t)},
 \qquad J_q(t)=\frac{F_n(t)^4}{(n+1)^3},\qquad
 G_q(A,K)=\frac1N\sum_w J_q(\theta_q(w)).                \tag{3}
\]

Values at integers are defined by continuity. In particular `J_3=1`,
because `n=0`. This explicit extension includes the smallest level.
For `q>=9` and `dist(t,Z)<=1/(4q)`, the inequalities
`sin(pi u)>=2u` for `0<=u<=1/2` and `sin(pi u)<=pi u` give

\[
 J_q(t)\ge\frac{256(n+1)}{\pi^8}\ge\frac{64q}{\pi^8}.
 \tag{4}
\]

The kernel is nonnegative everywhere. No cancellation or independence
after conditioning on a small real value is assumed.

## Minimum and density

Let `X0=200000`, and put

\[
 p_c=\frac{\ln2}{\ln3},\qquad
 \kappa_1=\frac{\ln2}{\ln3+1/(3X_0)},\qquad
 \alpha_* =1-\frac{h_2(\kappa_1)}{\kappa_1\log_2 3}.
 \tag{5}
\]

The retained finite checker applies the literal shortcut map to every
integer `2<=n<=X0`, until it first reaches a positive integer below `n`.
Every one of these checks terminates successfully. Induction on `n`,
starting with the cycle `1,2`, therefore proves that every start at most
`X0` reaches that cycle. The checker recomputes these descents; it reads
no cached convergence report. Its step limit is a failing guard, never a
successful outcome.

Consequently a nontrivial positive cycle has every point greater than
`X0`. Let its word be `w0`, with length `A0`, weight `K0`, and a point
`x0`. Write

\[
 d_0=A_0-K_0\log_2 3>0,\qquad
 \rho=3^{K_0}/2^{A_0}=2^{-d_0},\qquad p_0=K_0/A_0.
\]

Multiplying its affine steps gives

\[
 2^{d_0}=\prod_{\text{odd steps }i}
       \left(1+\frac1{3x_i}\right),\qquad
 d_0<\frac{K_0}{3X_0\ln2}.
 \tag{6}
\]

Thus `kappa_1<=p0<pc`. The function
`alpha(p)=1-h2(p)/(p log2 3)` is strictly increasing: in natural
logarithms, the derivative of the entropy divided by `p` is
`ln(1-p)/p^2<0`. Hence `alpha(p0)>=alpha_star`.

The exact rational logarithm enclosures in the evidence give
`alpha_star>1/20`. Their formula is

\[
 \ln x=2\sum_{j=0}^{M-1}\frac{z^{2j+1}}{2j+1}+E_M,
 \quad z=\frac{x-1}{x+1},\quad
 |E_M|\le\frac{2|z|^{2M+1}}{(2M+1)(1-z^2)}.             \tag{7}
\]

They use rational arguments and `M=96`, not floating-point comparisons.
This numerical separation is convenient for a proposed supplier with
exponent `1/25`; the general implication only needs `epsilon<alpha_star`.

## The open estimate and the decorated lower bound

The sufficient coarse estimate is the following single uniform statement:
there exist explicit `C>=1`, `d>=0` and `0<=epsilon<alpha_star` such
that

\[
 G_{3^m}(A,K)\le C A^d3^{\epsilon m}                    \tag{BULK}
\]

for every integer cell satisfying

\[
 2^A\ge2\,3^K,\qquad K/A\ge\kappa_1,\qquad
 1\le m\le\sqrt K.
 \tag{8}
\]

All words, including repetitions, are in the average. No converse from
L526 to this estimate is asserted.

Suppose a nontrivial cycle as above exists. Choose an integer `r>=16`,
and set

\[
 R=r^2A_0,\quad (A,K)=(RA_0,RK_0),\quad
 (L,k)=((R-r)A_0,(R-r)K_0),\quad m=rK_0,\quad q=3^m.
 \tag{9}
\]

For every `u` in the prefix cell form `w=u w0^r`. If
`lambda_u=3^k/2^L` and `lambda_w=3^K/2^A`, direct affine composition
gives

\[
 x(w)-x_0=
 \frac{\rho^r(1-\lambda_u)}{1-\lambda_w}
       (x(u)-x_0).                                      \tag{10}
\]

In the ring of rationals with denominator coprime to three, the suffix
slope is divisible by `q`, while its offset is
`x0(1-rho^r)=x0 mod q`. The total denominator `1-lambda_w` is
`1 mod q`. Therefore `r_q(w)=x0 mod q` exactly.

If the prefix cell is deep, every rotation class of its words contains
a word with

\[
 0<x(u)\le k/(3\ln2).                                   \tag{11}
\]

Indeed all its rotated real fixed points are positive. Their product
identity, derived exactly as in (6), has logarithm at least `ln 2`.
If every odd point exceeded the right side of (11), the bound
`ln(1+t)<t` would make that logarithm less than `ln 2`. Each rotation
class has at most `L` words, even for repeated words, so at least
`binom(L,k)/L` prefixes satisfy (11).

Put `B=x0+RK0/(3 ln 2)`. If

\[
 r d_0\ge\log_2(8B),                                    \tag{12}
\]

then both cells in (9) are deep and (10) places those selected words
within `1/4` of `x0`. Here `R-r>=r`, and (12) implies `rd0>3`.
Equations (2) and (4) yield

\[
 G_q(A,K)\ge\frac{64q}{\pi^8}
       \frac{\binom Lk}{L\binom AK}.                    \tag{13}
\]

The original word weights remain in (13). With falling factorials,

\[
 \frac{\binom Lk}{\binom AK}
 =\frac{(K)_{rK_0}(A-K)_{r(A_0-K_0)}}{(A)_{rA_0}}
 \ge(1-r/R)^{rA_0}p_0^{rK_0}(1-p_0)^{r(A_0-K_0)}
 \ge\tfrac14\,2^{-rA_0h_2(p_0)}.                         \tag{14}
\]

The last step uses `(1-1/t)^t>=1/4` for integers `t>=2`.
For example its logarithm is increasing for real `t>1`, since
`-ln(1-u)<u/(1-u)`. Thus

\[
 G_q(A,K)\ge\frac{16}{\pi^8 A}
                 q^{\alpha(p_0)}.                     \tag{15}
\]

These cells have density `p0`, and `m^2=r^2K0^2<=r^2A0K0=K`.
They are in every part of (8); no original small cell is discarded.

## An explicit choice of the repetition

Assume the constants of (BULK) are supplied. Let

\[
 g=(\alpha_*-\epsilon)K_0\log_2 3>0,\qquad t=d+1.
\]

Choose integers `h,j>=1` with

\[
 2^h\ge8(x_0+A_0^2),\qquad
 2^j\ge(\pi^8 C/16)A_0^{2t}.
\]

It suffices to take any integer

\[
 r\ge\max\left\{
 16,\ \left\lceil\frac{16}{d_0^2}\right\rceil,
 \left\lceil\frac{2h}{d_0}\right\rceil,
 \left\lceil\frac{64t^2}{g^2}\right\rceil,
 \left\lceil\frac{4j}{g}\right\rceil\right\}.             \tag{16}
\]

For `r>=16`, `log2 r<=sqrt(r)`. The first two nonconstant bounds give
`h+2log2 r<=rd0`. Since `B<=(x0+A0^2)r^2`, this proves (12).
Combining (BULK) with (15) would give

\[
 2^{gr}\le(\pi^8C/16)A_0^{2t}r^{2t}.
\]

The logarithm to base two of the right side is at most
`j+2t sqrt(r)<=gr/2`, by the last two bounds in (16). This is a
contradiction. Formula (16) supplies a finite parameter for every
hypothetical original cycle and every proposed set of upper-bound
constants. It uses neither an unspecified threshold nor a search through
the original cycle cells.

## What remains

The finite minimum input and the entire implication from (BULK) are
author-recorded. The upper estimate itself remains open. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_shadow_windows|suffix-selected
window attempt]] exposes an exact finite supplier, refutes its linear
window budget on positive cells, and identifies a further failed height
potential. Those failures do not refute (BULK). The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/evidence/_index|retained
evidence]] checks the finite descent input, rational constants and finite
identity controls; it does not prove a uniform phase estimate.

The broad estimate also carries a
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_negative_shadow_burden|negative-cycle
obligation]]. The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/localized_coarse_phase|bounded
real refinement]] preserves this consumer, with an explicit additional
repetition bound, while removing the exhibited expanding suffix family.
Its upper estimate remains open too.
