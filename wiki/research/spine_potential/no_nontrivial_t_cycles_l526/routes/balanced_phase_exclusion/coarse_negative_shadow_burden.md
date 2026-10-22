---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_negative_shadow_burden
desc: |
  The positive-cell coarse kernel also detects shallow expanding
  negative cycles. A finite rotation argument escapes its oscillating
  zeros. At exponent 1/25 the proposed bound would classify negative
  cycles as well as exclude nontrivial positive cycles.
tags: []
sources: []
created: 2026-10-21T06:18:48Z
updated: 2026-10-21T06:18:48Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_negative_shadow_burden

***

The sufficient estimate (BULK) in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_cycle_consumer|coarse
cycle consumer]] has an additional obligation. The argument here proves,
at author standing, the necessary exponent inequality for every negative
integer cycle filed as
[[theory/g0_cycles/L905_coarse_negative_cycle_burden/_index|L905]].
In particular, (BULK) with exponent `1/25` would imply
that the only negative cycles are the three through `-1`, `-5` and
`-17`. This is a conditional implication, not a classification or a
refutation of (BULK). No existence or absence of another negative cycle
is assumed.

## The negative suffix and its original probability

Fix `p=kappa_1`, with the notation of the consumer, and an arbitrary
negative integer cycle word `v`, of length `a`, weight `k`, fixed point
`x0=-M<0`, and slope

\[
 \rho=3^k/2^a>1,\quad
 \gamma=\frac{\ln\rho}{k\ln3}
        =1-\frac ak\log_3 2\in(0,1).
 \tag{1}
\]

Take `x0` at the point with smallest absolute value in this cycle.
For a large integer `r` put

\[
 A=16r^2a^2,\quad K=\lceil pA\rceil,\quad
 L=A-ra,\quad h=K-rk,\quad q=3^{rk}.
 \tag{2}
\]

The whole cell is deep for all sufficiently large `r`, and its
prefix cell is deeper because removing the expanding suffix increases
the logarithmic contraction. Its density is at least `kappa_1`, and
`(rk)^2<=K`. The real rotation argument supplies at least
`binom(L,h)/L` prefixes `u` with `0<x(u)<=A`. Write `w=u v^r`.
The exact composition and residue identities are

\[
 d_0:=x(w)-x_0
   =\frac{\rho^r(1-\lambda_u)}{1-\lambda_w}(x(u)-x_0),
 \quad 0<d_0\le B\rho^r,\quad B=2(A+M),
 \quad x(w)=x_0\pmod q.
 \tag{3}
\]

The original suffix probability satisfies

\[
 \frac{\binom Lh}{\binom AK}
 \ge\tfrac12[p^k(1-p)^{a-k}]^r.                         \tag{4}
\]

For example, the falling-factorial proof in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_shadow_windows|window
calculation]] bounds its cumulative loss by
`3(ra)(ra+1)/A<=3/8`. No suffix law is renormalized in (4).

Define its mass exponent

\[
 e_v(p)=1+\log_3p+(a/k-1)\log_3(1-p).
 \tag{5}
\]

## Escaping the kernel zeros with finitely many rotations

A large distance alone gives no lower bound for the oscillating
kernel. The following finite argument pays for that issue.
Put `c=3^k`, `b=2^a`, and

\[
 \eta=\frac1{8(b+c)}.
\]

Let `J` be the least nonnegative integer for which

\[
 c^J>B\rho^r+4.
 \tag{6}
\]

Thus

\[
 c^J\le c(B+4)\rho^r,\qquad J/r\longrightarrow\gamma<1.
 \tag{7}
\]

Choose `r` large enough that `J<r` and
`B 2^{-a(r-J)}<=2 eta/3`. These are explicit inequalities in integers
and rational numbers, and hold eventually by (7). For each
`0<=j<=J`, move the last `j` copies of `v` to the front:

\[
 w_j=v^j u v^{r-j},\quad
 q_j=3^{(r-j)k},\quad
 d_j=x(w_j)-x_0=\rho^{-j}d_0.
 \tag{8}
\]

The last identity follows either by cyclic affine composition or by
applying the last `j` copies to the corresponding fixed point. The
suffix gives the actual address `x0 mod q_j`, and

\[
 0<\frac{d_j}{q_j}\le B2^{-a(r-J)}\le2\eta/3<1/2.
 \tag{9}
\]

There is some `j<=J` with `dist(d_j/4,Z)>=eta`. Otherwise choose
integers `l_j` at distance less than `eta` from `d_j/4`. Since
`c d_(j+1)=b d_j`,

\[
 |c l_{j+1}-b l_j|<(b+c)\eta<1.
\]

The integer on the left is zero. As `b` and `c` are coprime,
`c^J` divides `l_0`. But (3) and (6) give `|l_0|<c^J`, so
`l_0=0` and `d_0<4 eta<1`. This is impossible: `x(w)>0` and
`x0=-M<=-1` give `d_0>1`.

For that `j`, set `n_j=floor(q_j/4)` and
`theta_j=d_j/q_j`. Since `q_j` is odd,

\[
 (n_j+1)\theta_j=\frac{d_j}4+
        \frac{c_jd_j}{4q_j},\quad c_j\in\{1,3\}.
\]

By (9) the second term is at most `eta/2`. Hence the first sine
in the kernel has absolute value at least `eta`: use
`sin(pi t)>=2t` for `0<=t<=1/2`. Its denominator satisfies
`sin(pi theta_j)<=pi d_j/q_j` and `n_j+1<=q_j/2`.
Consequently

\[
 J_{q_j}(\theta_j)\ge
       \frac{128\eta^8}{\pi^8}\frac{q_j}{d_j^8}.
 \tag{10}
\]

This proof uses the actual phase. It neither replaces the kernel by
its absolute Fourier coefficients nor assumes that its zeros are rare.

## A necessary exponent for the coarse estimate

For a fixed `j`, rotation is a bijection on the full word cell. The
selected prefixes are distinct words. Sum the kernels over
`0<=j<=J` before applying the upper estimate, so each selected prefix
contributes at its good rotation without a choice of a new probability
law. Equations (3), (4), (7) and (10) give

\[
 \begin{split}
 \sum_{j=0}^J G_{q_j}(A,K)
 &\ge \frac{128\eta^8}{\pi^8}
    \frac{[p^k(1-p)^{a-k}]^r}{2A}
    \frac{q c^{-J}}{B^8\rho^{8r}}\\
 &\ge \frac{64\eta^8}{\pi^8 c A B^8(B+4)}
             q^{e_v(p)-9\gamma}.
 \end{split}                                            \tag{11}
\]

The denominator in the last line is at most a constant depending
only on the chosen cycle times `A^10`. Each `q_j` is permitted in
(BULK), since `1<=(r-j)k<=rk<=sqrt(K)`. If (BULK) held with
exponent `epsilon`, its sum would be at most
`(J+1) C A^d q^epsilon`. As `A` is polynomial in `r`, (11) proves
the necessary condition

\[
                 \epsilon\ge e_v(\kappa_1)-9\gamma
                 \qquad\text{for every negative cycle.} \tag{12}
\]

This bound pays a further `gamma` in addition to the kernel's eight
powers, to escape its zeros. No optimality of that loss is asserted.

## The hidden finite-minimum obligation

Set `sigma=-log2(1-p)>1` and
`beta(p)=1+log3(p)+(pc^{-1}-1)log3(1-p)`. Direct algebra gives

\[
 e_v(p)=\beta(p)+\sigma\gamma,\qquad
 \beta(\kappa_1)-\alpha_*
   =\frac{\sigma}{600000\ln3}>0.                        \tag{13}
\]

On a negative cycle, write its points as `-n_i`, `n_i>=M`.
Multiplying the actual steps yields

\[
 \rho=\prod_{\text{odd steps }i}
          (1-1/(3n_i))^{-1},\qquad
 \gamma\le\frac{-\ln(1-1/(3M))}{\ln3}
       <\frac1{(3M-1)\ln3}.
 \tag{14}
\]

In particular `ln3>1` and the certified `alpha_star>1/20` imply

\[
 e_v(\kappa_1)-9\gamma
       >\frac1{20}-\frac8{3M-1}>\frac1{25}
       \quad\text{when }M\ge268.                       \tag{15}
\]

Thus (BULK) at exponent `1/25` excludes every negative cycle whose
smallest absolute value exceeds 267. The retained literal checker
follows every negative start from `-1` through `-267` until it enters
one of the three cycles through `-1`, `-5` and `-17`. Their words are
checked separately. If another negative cycle met that finite range,
determinism would make it one of those cycles. This proves the stated
conditional classification.

More generally, (13)--(14) show that every allowed (BULK) exponent
`epsilon<alpha_star` excludes a negative cycle with `M>=1600001`:
use `sigma>1`, `9-sigma<8` and `3M-1>4800000`. This is only a
finite minimum bound, not a classification from an unchecked range.

The stronger window estimate `(W_4)` has the necessary condition
`epsilon>=e_v(p)-4 gamma` already proved in the window calculation.
At `epsilon=1/25`, it excludes `M>=101`, using
`1/20-3/302>1/25`; the same finite checker therefore gives the same
conditional three-cycle classification.

## Consequence for the live route

The tested negative words do not refute (BULK) or `(W_4)`. They
cannot certify that either estimate has only the positive-cycle burden.
Even though every averaged conductor here is positive, the expanding
negative cycles remain visible in its joint real and ternary phase.
The complete positive consumer is valid, but the broad upper estimate
must pay this extra arithmetic obligation.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/localized_coarse_phase|bounded
real refinement]] proves that the restriction `0<x(w)<=A` preserves
the complete positive-cycle consumer and removes these expanding suffix
families. Its upper estimate is still open. The argument above is a
scoped diagnostic for that choice; it does not initiate a separate
negative-cycle classification program.
