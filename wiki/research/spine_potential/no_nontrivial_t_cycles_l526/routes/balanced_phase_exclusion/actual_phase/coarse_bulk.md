---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/coarse_bulk
desc: |
  A coarse ternary kernel retains the full positive conductor. Its
  decorated-word consumer covers all nontrivial cycles, conditional on
  a uniform signed estimate; inverse integer trajectories expose the
  arithmetic needed by a proposed supplier.
tags: []
sources: []
created: 2026-10-21T05:29:39Z
updated: 2026-12-05T10:34:48Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/coarse_bulk

***

This is a coarse alternative to the atom endpoint of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/_index|actual-phase
sketch]]. Its purpose is the full statement of L526. The required
estimate is open. The argument below is elementary author work by
Plasma AI, without independent verification. All words, including
repetitions, retain their original fixed-weight probabilities.

## Target and proof map

Use the literal carry `S`, positive conductor `D=2^A-3^K`, and
`N=binom(A,K)` from the balanced route. For `q=3^m`, define

\[
 \theta_q(w)=\frac{S(w)q^{-1}\bmod D}{D}.
\]

For `q>=4`, put `n=floor(q/4)` and

\[
 F_n(t)=\frac{\sin^2(\pi(n+1)t)}{(n+1)\sin^2(\pi t)},
 \qquad J_q(t)=\frac{F_n(t)^4}{(n+1)^3},
 \qquad G_q=\frac1N\sum_w J_q(\theta_q(w)).             \tag{25}
\]

At integer `t`, take `F_n(t)=n+1`. Define `J_3=1` separately,
so `G_3=1`. This treats the first ternary level explicitly.
Let

\[
 p=\frac1{\log_2 3+1/(600000\ln 2)},\qquad
 \alpha_*=1-\frac{h_2(p)}{p\log_2 3}>0.                \tag{26}
\]

The proposed estimate, denoted `BULK`, asks for fixed `C>=1`,
`d>=0`, and `0<=epsilon<alpha_*` such that

\[
 G_{3^m}(A,K)\le C A^d3^{\epsilon m}                   \tag{27}
\]

whenever `2^A>=2*3^K`, `K/A>=p`, and the integer level satisfies
`1<=m<=sqrt(K)`. Its modulus is the entire conductor, never a
divisor or a ternary replacement.

The implication to the target has these links. A finite verification
that every positive start at most 200000 reaches one places every
nontrivial cycle above that threshold. Its product identity puts its
density at least `p`. Repeated copies of its word, appended to many
free prefixes, then give a lower bound
`16 q^alpha/(pi^8 A)` at levels `m<=sqrt(K)`, where
`alpha>=alpha_*`. This contradicts (27). The finite input and
consumer are checked separately from the open supplier; no cached
source execution supplies the finite input.

The supplier under examination is a real and ternary transfer
estimate, with the ternary address converted into the actual positive
integer inverse branches. It must charge modular wraps and must fail
on negative cycles. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/inverse_renewal|inverse
construction]] tests finite residue and pole certificates, then
constructs an infinite-address Green potential. Its proved critical
bound falls short of its cycle consumer by an explicit exponent.

## The balanced merge is still literal

At a cut `A=a+b`, condition on first weight `j`. The contribution to
(25) is exactly

\[
 \sum_j\frac{\binom aj\binom b{K-j}}{\binom AK}
  \mathbb E_{u,v}J_q\!\left(
   \frac{q^{-1}(3^{K-j}S(u)+2^aS(v))\bmod D}{D}
  \right).                                           \tag{28}
\]

The expectation uses the independent uniform half-words only after
conditioning on `j`. No zero-event conditioning is used. In centered
coordinates `T=2S-3Delta`, both local conductor terms remain until

\[
 D=3^{K-j}\Delta_u+2^a\Delta_v,
 \qquad T(uv)=3^{K-j}T(u)+2^aT(v).
\]

Thus (28) keeps both dilations and the actual additive offsets.
The Fourier coefficients of `J_q` are nonnegative, but the carry
coefficients against which they are summed remain complex and signed.
Taking their absolute values is not a proof of (27).

## Real and ternary coordinates

Write `x=S(w)/D` and let `[x]_q` be its residue in `{0,...,q-1}`,
using the inverse of `D` modulo `q`. Directly from `q q^{-1}=1`
modulo `D`,

\[
 \theta_q(w)=\frac{x-[x]_q}{q}\pmod1.                  \tag{29}
\]

When `m<=K`, reduction of the carry and `D` modulo `3^m` shows
that `[x]_q` depends only on the last `m` ones and their distances
from the end. It is not an independent uniform residue.

If `z` is an integer congruent to `x` modulo `3^m`, reversing the
suffix through its last `m` odd branches gives integer values from
`z`. An even reverse step is `z -> 2z`; an odd reverse step is
`z -> (2z-1)/3`. Integrality of the odd steps follows successively
from the consumed ternary congruences. Every reverse odd output is
odd and every reverse even output is even, so these are actual
integer branches of the literal map. If `z>0`, every value is
positive. After reversing `ell` bits with `h` ones, the error
between the real and integer values is exactly `2^ell/3^h` times
the original error. This observation gives an arithmetic use for
the address in (29); it does not bound the number or weights of
such trajectories.

## Consumer from a positive cycle

Suppose a nontrivial positive cycle has word `w_0`, length `A_0`,
weight `K_0`, point `x_0`, and
`delta_0=A_0-K_0 log_2(3)>0`. The finite input used here is:
every positive integer at most 200000 reaches one. The local checker
establishes it by induction: for each `2<=x<=200000`, it iterates
the literal shortcut map until reaching a positive integer smaller
than `x`. Thus any nontrivial cycle has all its points above 200000.
Multiplying the ratios of successive cycle points gives

\[
 2^{\delta_0}
   =\prod_{\substack{x\text{ on the cycle}\\x\text{ odd}}}
       \left(1+\frac1{3x}\right),\qquad
 0<\delta_0<\frac{K_0}{600000\ln2}.
\]

Consequently `kappa=K_0/A_0>=p`, and `kappa<log_3(2)`.
The function `1-h_2(t)/(t log_2(3))` is increasing for
`1/2<t<1`: differentiating `h_2(t)/t` gives
`(t h_2'(t)-h_2(t))/t^2<0`. Put
`alpha=1-h_2(kappa)/(kappa log_2(3))>=alpha_*`.

For completeness, the threshold is positive without relying on a
decimal display. The elementary bounds `3^41<2^65`, `ln2>1/2`,
and `65/41+1/300000<100/63` give `p>63/100`.
Also `3^7>2^11`, and
`100^100<2^96 63^63 37^37` gives `h_2(63/100)<24/25`.
Hence `p log_2(3)>99/100>h_2(p)`.

Choose an integer `r` and put

\[
 R=r^2A_0,\quad (A,K)=(RA_0,RK_0),\quad
 (L,k)=((R-r)A_0,(R-r)K_0),\quad q=3^{rK_0},
 \quad B=x_0+\frac{RK_0}{3\ln2}.
\]

Take `r` large enough that `rA_0>=2` and
`r delta_0>=log_2(8B)`. Such integers exist because `B` is
quadratic in `r`. Both the whole cell and the prefix cell are deep:
`R-r>=r`, so their logarithmic defects are at least `r delta_0`.
The level `m=rK_0` satisfies
`m^2<=r^2 A_0K_0=K`, including when the original word is repeated.

For each prefix `u` of shape `(L,k)`, set `w=u w_0^r` and
`xi(u)=S(u)/(2^L-3^k)`. Its real periodic orbit consists of the
positive fixed points of its rotations. Write `xi_i(u)` for the
value immediately before the bit `u_i`. The product identity for
that real orbit gives

\[
 \sum_{i:\,u_i=1}\ln\left(1+\frac1{3\xi_i(u)}\right)
     =\ln(2^L/3^k)\ge\ln2.
\]

At least one point before a 1-branch is at most `k/(3 ln2)`, since otherwise
`ln(1+t)<t` would make the sum smaller than `ln2`. Each rotation
class has at most `L` distinct words. Therefore at least
`binom(L,k)/L` prefixes satisfy `xi(u)<=k/(3 ln2)`.
Smaller periods only improve this lower bound.

The suffix fixes `x_0` and has multiplier
`rho^r=2^(-r delta_0)`. Direct use of both carry and conductor
merge identities gives

\[
 \xi(w)-x_0
 =\frac{\rho^r(1-\lambda_u)}{1-\lambda_u\rho^r}
       (\xi(u)-x_0),\qquad \lambda_u=3^k/2^L.
\]

On the selected prefixes the absolute value is at most
`2 rho^r B<=1/4`. Reducing the same merge modulo `q` shows
`[xi(w)]_q=x_0 mod q`: the suffix carry satisfies
`S(w_0^r)=x_0(2^(rA_0)-q)`. Thus (29) places the actual phase
within `1/(4q)` of an integer.

In this interval `sin(pi(n+1)|t|)>=2(n+1)|t|` and
`sin(pi|t|)<=pi|t|`, so

\[
 J_q(t)\ge\frac{256(n+1)}{\pi^8}\ge\frac{64q}{\pi^8}.
\]

The exact binomial ratio, as a quotient of falling factorials,
satisfies

\[
 \frac{\binom Lk}{\binom AK}
 \ge(1-r/R)^{rA_0}
       \kappa^{rK_0}(1-\kappa)^{r(A_0-K_0)}
 \ge\frac14\,2^{-rA_0h_2(\kappa)}.                    \tag{30}
\]

The first inequality bounds each numerator factor below by its
initial value times `1-r/R`, and each denominator factor above
by `A`. The second uses `(1-1/t)^t>=1/4` for `t>=2`.
Consequently

\[
 G_q(A,K)\ge\frac{16q^\alpha}{\pi^8 A}.               \tag{31}
\]

Combining (31) with (27) would give

\[
 3^{rK_0(\alpha-\epsilon)}
 \le\frac{\pi^8C}{16}(r^2A_0^2)^{d+1},                \tag{32}
\]

which fails for all sufficiently large `r`. This proves the
conditional implication from `BULK` to all of L526. There is no
primitive-word restriction and no remaining finite range. No
converse from L526 to `BULK` is used or established.

## Why the sign matters, and why wraps still matter

For a cycle point `x_0` of either sign, with word `v` of shape
`(a_0,k_0)`, form `w=v^i u v^j`, where `j>=1` and
`q=3^(j k_0)`. With `D=abs(Delta(w))`, expanding the literal
carry twice and only then reducing modulo `D` gives

\[
 \theta_q(w)=
 \frac{2^{i a_0}(S(u)-x_0\Delta_u)}{D}\pmod1.          \tag{33}
\]

Indeed the two cycle carries are
`x_0(2^(t a_0)-3^(t k_0))`; the terms involving `x_0 2^A`
and `x_0 3^K` cancel only at the global conductor.

For the negative fixed point `x_0=-1`, use `v=1` and
`rho=3/2`. On a negative prefix cell with `3^k>=2*2^L`,
write `xi'(u)=S(u)/(3^k-2^L)>0`. Formula (33) implies

\[
 \|q\theta_q(w)\|_{q\mathbb Z}
 \le(2/3)^i|\xi'(u)-1|.                              \tag{34}
\]

Here `D>=3^(i+j)(3^k-2^L)`. The real `3x-1` orbit of
each prefix has an odd point at most `2k/3`: if all were larger,
its product of `1-1/(3x)` would exceed
`(1-1/(2k))^k>=1/2`, contrary to the depth assumption.
Thus at least `binom(L,k)/L` prefixes have that bound. Taking
`i=O(log L)` makes the right side of (34) at most `1/4`.

For an explicit asymptotic choice, take
`k=ceil((L+1)log_3(2))` and `j=floor(sqrt(L)/2)`.
Then `m=j<=sqrt(K)` and the whole density tends to `log_3(2)`
from above. For large `L`, `k/(L+i+j)>=3/5`; hence the ratio
of prefix to whole word counts is at least `(3/5)^(i+j)`.
The kernel lower bound yields

\[
 G_q\ge \frac{64}{\pi^8 L}(3/5)^i
                    q^{\log_3(9/5)}.                 \tag{35}
\]

Since `(9/5)^2>3`, this exponent exceeds `1/2`, whereas
`alpha_*<2/21`: use `p<log_3(2)<2/3`,
`h_2(p)>h_2(2/3)>19/21`, and `p log_2(3)<1`.
The prefactor in (35) is only polynomial in `L`. Thus a
sign-blind version of (27) is false even in the level range.
This comparison does not put a negative cell in the positive domain.
[[theory/g0_cycles/L13574_negative_conductor_bulk_mirror/_index|L13574 (tier 0) proves a stronger form of this, with explicit cells and constants]]:
on cells with `3^K>=2*2^A` and `K/A` in any window above `log_3(2)`,
the mirrored average exceeds `C A^d 3^(epsilon m)` at some level
`m<=sqrt(K)` for every `epsilon` below `0.5807...`, by the fixed point,
and for every `epsilon<alpha_*` also by the cycles through 5 and 17
of the map with `3x-1`. The estimate (27) itself stays open.

Nor does positive conductor justify discarding all negative-cycle
shadows. A fully positive-domain example is

\[
 v=110,\quad t=500024,\quad \ell=84968,\quad
 w=v^{t-1}0^\ell v,
 \quad (A,K,m)=(1585040,1000048,2).                    \tag{36}
\]

The word `v` is the cycle word at `x_0=-5`. Put

\[
 D=2^A-9^t,\qquad X=5\,2^{3(t-1)}(2^\ell-1).
\]

Its carry satisfies `S(w)=9X-5D`. Exact integer and rational
logarithm checks establish

\[
 2^A\ge2\cdot9^t,\quad
 A\ln2<K\ln3+K/600000,\quad
 36|X-D|<D,\quad D\nmid S(w).                         \tag{37}
\]

Thus this is an actual `BULK` cell and
`||theta_9(w)||<1/36`. The unreduced displacement
`Y=9X/D` lies near nine, rather than near zero; its reduction is
in the kernel peak. In real coordinates `S/D` lies between
`15/4` and `17/4`, near the positive integer four, congruent to
`-5` modulo nine. The suffix reverses four to the positive integer
three along its actual `110` trajectory. This is a modular wrap,
not a negative integer entering the positive domain.

The example refutes zero contribution from negative decorations
based only on a positive lower bound for their unreduced displacement.
It does not refute (27): it is one word of a very large cell at
fixed level two. The next estimate must charge the full weighted
set of wrapped addresses.

## Current implication and gap

The conditional consumer (30)-(32), the mirror comparison, and the
literal wrap (36) are held at author standing. The finite entry
verification is part of the local evidence, not a premise imported
from an outside computation. None supplies (27). The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/inverse_renewal|inverse
replacement]] retains the positive integer domain and full ternary
address. Its estimate sums over lengths with geometric weights;
no bound for the original conditioned kernel follows automatically.
The separate cycle consumer there includes every repetition but
still lacks the stated exponent improvement. A primitive-only
estimate or an unlocated norm cannot be substituted in either
consumer.
