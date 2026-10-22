---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/proportional_prefix_phase
desc: |
  Exact length weights and a half-density proportional prefix preserve a
  complete conditional cycle consumer. Literal first entrances have an
  exponential coarse-phase bound, but possible returns remain unpaid;
  their central windows contain almost all balanced-prefix mass.
tags: []
sources: []
created: 2026-10-21T16:06:21Z
updated: 2026-10-21T16:06:21Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/proportional_prefix_phase

***

This tests a proportional-prefix supplier for the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/compact_positive_phase|compact
actual phase]]. The identities, moment estimate, first-entrance bound
and conditional consumer below are Plasma AI author arguments. They
do not exclude a nontrivial positive cycle. The attempted gain from
a balanced prefix fails at its actual central scale: whenever a low
literal predecessor exists, the tent contains almost all prefix mass.
The first-entrance estimate pays a genuine part of the sum, but the
possible return to the endpoint remains exactly the cycle question.

## Exact length weights, including their atomic tails

Use `F_0(t)=t/2`, `F_1(t)=(3t+1)/2`, with a word read in forward
order, and write

\[
 F_w(t)=\frac{3^Kt+S(w)}{2^A},\quad
 D=2^A-3^K>0,\quad\delta=D/2^A,\quad N=\binom AK,
 \quad q=3^m,\quad k=K-m.
 \tag{1}
\]

Take `1<=m<=K`. The formal fixed point is `x(w)=S(w)/D`, and
`r_q(w)=S(w) D^(-1) mod q` is the actual closing residue used by
the compact phase. The inverse exists because `3` does not divide `D`.

Fix odd `y`, with `3` not dividing `y`, `1<=y<A`, and `0<tau<=1`.
Let `Z^y_(b,m)(y)` be the actual positive odd predecessors of `y`
whose `b` shortcut steps contain `m` odd steps and stay at least `y`.
Their words begin with one. Each predecessor determines its word
uniquely. Let `mu_(a,k)^y` be the uniform formal-prefix law `F_u(y)`
for length `a` and weight `k`, and put

\[
 H_b=\delta\tau 2^b/q,\qquad
 J_b(y)=\int\sum_{z\in Z^y_{b,m}(y)}
            \varphi_{H_b}(t-z)\,d\mu_{A-b,k}^y(t),\qquad
 \varphi_H(v)=(1-|v|/H)_+.
 \tag{2}
\]

The restricted phase average is `q/N` times the sum of
`varphi_tau(x(w)-y)` over words with `r_q(w)=y mod q`,
`0<x(w)<=A`, and a chosen literal suffix staying at least `y`.
The cut immediately before the last `m` ones is unique. For its
suffix `v`, the literal predecessor is `z=(2^b y-S(v))/q`, and

\[
 x(uv)-y=\frac{q/2^b}{\delta}\bigl(F_u(y)-z\bigr).
 \tag{3}
\]

This retains the prefix dilation, suffix dilation and both literal
additive offsets. The conductor residue selects these same integer
predecessors. On positive tent support the real cut `0<x(uv)<=A`
is automatic: `|x(uv)-y|<tau<=1`, and the word has positive carry.
Consequently the fixed-endpoint minimum-floor slice is exactly

\[
 E_y^{\rm floor}=\frac qN\sum_b\binom{A-b}{k}J_b(y)
      =\frac{\delta\tau2^A}{N}\Xi_y,\qquad
 \Xi_y=\sum_{a=k}^{A-m}\binom ak2^{-a}
                      \frac{J_{A-a}(y)}{H_{A-a}}.
 \tag{4}
\]

No suffix multiplicity is lost: the original conditional-cut weight is
`binom(a,k) binom(b-1,m-1)/N`, and (4) sums the individual literal
suffixes instead of normalizing them a second time. All extreme and
singleton fibers remain.

The coefficient identity

\[
 \sum_{a\ge k}\binom ak2^{-a}=2
 \tag{5}
\]

follows from the binomial generating function. Dividing the coefficients
by two gives a negative-binomial length law with mean `2k+1`, variance
`2(k+1)`, and, for `k>=1`, modes `2k-1,2k`. This is not the law of
an actual suffix after closure conditioning. In particular its small
tails cannot be discarded without bounding `J/H`. Indeed, if
`h=delta tau 2^A/q`, (4) is also exactly

\[
 \Xi_y=\frac1h\sum_{a=k}^{A-m}
       \sum_{|u|=a,\ |u|_1=k}\ \sum_{z\in Z^y_{A-a,m}(y)}
       \varphi_h\bigl(3^k y+S(u)-2^a z\bigr).
 \tag{6}
\]

The apparent factor `2^(-a)` cancels against `1/H`. It supplies no
free saving for the atomic tails.

For example, if a decoration of length `L` is constrained to have the
same density `p>1/2` as its suffix, then `k=pL`. The cycle signal is
at `a=L`, away from the coefficient modes near `2pL`, and its length
coefficient lies between `exp(-c(p)L)/(L+1)` and `exp(-c(p)L)`, where
`c(p)=ln2+p ln p+(1-p)ln(1-p)>0`. A central-band argument must pay
this tail before claiming a net saving. This observation does not
refute a signed estimate at the actual conductor.

## A half-density prefix and a fixed suffix length

Separate the suffix density from the full-cell density. Fix rational
`0<theta<pc=ln2/ln3`, put `eta=ln2/theta-ln3>0`, and take

\[
 b=m/\theta,\quad L=2k,\quad A=b+L,\quad K=m+k,
 \quad\rho=3^m/2^b=e^{-\eta m}.
 \tag{7}
\]

All lengths and weights are integers. Here `theta` need not equal
`K/A`. Round `8A rho` upward to a dyadic radius, capped at one.
In its uncapped regime,

\[
 8A\rho\le\tau<16A\rho,\qquad
 \lambda=3^K/2^A=(3/4)^k\rho,\qquad
 H=H_b=\delta\tau/\rho.
 \tag{8}
\]

This radius uses the suffix slope `rho`, not the full-cell expression
`lambda^(m/K)` from the quadratic-padding consumer. If `delta>=1/2`,
then

\[
 4A\le H<16A,\qquad D\tau/q\ge4A2^L.
 \tag{9}
\]

Thus both windows are genuinely coarser than the respective atomic
grids. The selected cut is at the coefficient mode `a=L=2k`.

It is legitimate to retain just this fixed cut, without renormalizing
the full word measure. Define its phase contribution and normalized sum by

\[
 E_{y,b}^{\rm floor}=\frac qN\binom Lk J_b(y)
       =\frac{\delta\tau2^A}{N}\Xi_{y,b},\qquad
 \Xi_{y,b}=\binom Lk2^{-L}\frac{J_b(y)}H.
 \tag{10}
\]

Repeated cycle words belong to this cut. This restriction removes
the other lengths from the new observable; it does not bound their
contributions to (4). Either a bound for (4) or one for (10) can be
used in the conditional consumer below.

## A fixed-count fractional moment, with the literal offsets

For `0<s<1`, a uniform word of length `a>=1` and weight `k`, and
`r=k/a`, set

\[
 R_s(r)=\frac{1+r(3^s-1)}{2^s},\qquad
 C_s(r)=\frac{r2^{-s}}{1-R_s(r)}.
\]

When `R_s(r)<1`, for every `y>=0` one has

\[
 \mathbb E F_u(y)^s\le(3^k/2^a)^s y^s+C_s(r).
 \tag{11}
\]

To prove this without a conditioning loss, let `M_i` be the number
of ones strictly after position `i`. Expand the actual affine map as

\[
 F_u(y)=\frac{3^k}{2^a}y+
        \sum_{i=1}^a\frac{u_i3^{M_i}}{2^{a-i+1}}.
\]

Use subadditivity of the `s` power. Given `u_i=1`, the other `a-1`
positions contain `k-1` ones. For `j=a-i` and `t=3^s-1`, subset
expansion gives

\[
 \mathbb E(1+t)^{M_i}\mid u_i=1
 =\sum_{h=0}^j\binom jh t^h\frac{(k-1)_h}{(a-1)_h}
 \le(1+tr)^j.
 \tag{12}
\]

Terms with `h>k-1` vanish, and each other falling-factor ratio is
at most `r^h`. The cases `k=0` and `a=1` follow directly. Since
`Pr(u_i=1)=r`, summing the geometric series proves (11). Its finite
sum version also holds when `R_s(r)>=1`.

At half density strict concavity gives `R_s(1/2)<1`. In particular,

\[
 \mathbb E\sqrt{F_u(y)}
 \le(3/4)^{k/2}\sqrt y+C,
 \qquad C=\frac1{2\sqrt2-1-\sqrt3}<11.
 \tag{13}
\]

The rational bounds `sqrt2>1414213/1000000` and
`sqrt3<1732051/1000000` certify the last inequality by squaring.
Thus `Pr(F_u(y)>A/4)<=2(sqrt y+C)/sqrt A`.

This concentration persists through one genuine balanced merge.
Take `L=4n`, `k=2n` and split into halves of length `2n`. Conditional
on `j` ones in the first half the weight is exactly

\[
 \pi_j=\frac{\binom{2n}j\binom{2n}{2n-j}}{\binom{4n}{2n}}.
 \tag{14}
\]

For `|j-n|<=n/20` both half-densities are at most `21/40`.
With `X=F_(u1)(y)`, `B=F_(u2)(0)` and
`lambda2=3^(2n-j)/2^(2n)<=1`, the exact convolution is
`lambda2 X+B`. Equations (11)--(12) give

\[
 \mathbb E[\sqrt{\lambda_2X+B}\mid j]
 \le(3/4)^n\sqrt y+2\overline C,\qquad
 \overline C=C_{1/2}(21/40)<84.
 \tag{15}
\]

For the elementary constant bound, `sqrt2>7/5` and `sqrt3<7/4`
give `R_(1/2)(21/40)<223/224`. The fixed second-half target is
still centered at `(z-B)/lambda2` with radius `H/lambda2`.
No translation supremum or independence after that event is used.
The variance of `j` is `n^2/(4n-1)`, so the original weight of these
central fibers is at least `[1-400/(4n-1)]_+`. Outer and singleton
fibers remain nonnegative terms, without an assigned gain.

There is also a direct norm test at this scale. Choose a dyadic width
`H/2<W<=H` and coarsen the two independent nonnegative factors
`lambda2 X` and `B` to the integer bins `floor(t/W)`, with laws
`mu` and `nu`. Since `W>=2A`, (11) gives

\[
 \mu(0)\ge\left[1-\frac{\sqrt y+\overline C}{\sqrt{2A}}\right]_+,
 \qquad
 \nu(0)\ge\left[1-\frac{\overline C}{\sqrt{2A}}\right]_+.
\]

For every norm order `v>1`, positivity and `||mu||_v<=1` imply
`||mu*nu||_v/||mu||_v>=mu(0)nu(0)`. This tends to one at fixed
`y`, uniformly over the central fibers. Thus these marginal coarse
norms cannot yield an exponential saving in `L`. This is a statement
about the convolution of the coarsened factors; no false commutation
between coarsening and real addition is needed.

## The complete conditional cycle consumer

Suppose that for every fixed odd `y>200000`, with `3` not dividing
`y`, and rational `theta` in the nontrivial-cycle strip
`kappa_1<=theta<pc`, where `kappa_1=ln2/(ln3+1/600000)`,
one can choose a positive
rational `ell=L/m` and controlled constants `C_y>=1`, `d>=0`,
`epsilon>0`, with an explicit validity threshold, such that

\[
 \Xi_{y,b}\le C_y A^d e^{-\epsilon L}.
 \tag{P}
\]

This is an unproved estimate. Unlike the same-density decoration,
it needs no entropy payment `c(p)` per prefix bit.
The constants may depend on the fixed `y`, `theta` and `ell`;
no uniform growth bound in the endpoint is required.

Assume a nontrivial cycle exists, and rotate it to its least odd
point `y`, with shortcut period `A0` and odd count `K0`. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_cycle_consumer|finite
first-descent input]] puts `y>200000` and
`theta=K0/A0` in the stated strip. Choose positive integers `P,Q`
so that `ell=4P/(Q K0)`. For each positive integer `n` use

\[
 m=QK_0n,\quad b=QA_0n,\quad L=4Pn,\quad k=2Pn,
 \quad A=a_0n,\quad a_0=QA_0+4P.
 \tag{16}
\]

The repeated literal suffix has predecessor `z=y` and stays above
`y`. If `A>=32y+3872`, (13) gives
`Pr(F_u(y)<=A/4)>=1/2`. On this event, `y<=A` and (9) imply
`varphi_H(F_u(y)-y)>=3/4`. Therefore

\[
 J_b(y)\ge3/8,\qquad
 \Xi_{y,b}\ge\frac3{128A(L+1)},
 \tag{17}
\]

using `binom(L,L/2)>=2^L/(L+1)`. This also proves the lower bound
for the full sum (4). It needs no formal prefix to be an actual orbit.
Together (P) and (17) would force

\[
 e^{\epsilon L}\le(256/3)C_y A^{d+2}.
 \tag{18}
\]

There is an explicit finite parameter contradicting this. Put

\[
 v=d+2,\quad g=4P\epsilon,\quad
 B=(256/3)C_y a_0^v,\quad
 c_0=\eta QK_0,\quad c_p=2P\ln(4/3).
\]

Take an integer `n` at least the ceiling of

\[
 \max\left\{16,\ (4v/g)^2,\ 4\max(\ln B,0)/g,
 (4/c_0)^2,\ 4\ln(8a_0)/c_0,\ \ln2/c_p,
 (32y+3872)/a_0,\ n_{\rm supplier}\right\}.
 \tag{19}
\]

Here `n_supplier` is the explicit threshold supplied with (P).
The inequality `ln n<=sqrt n` gives
`ln B+v ln n<=gn/2<gn`. The `c0` terms give `8A rho<1`, the
`cp` term gives `(3/4)^k<=1/2` and hence `delta>=1/2`, and the
height term gives both (17) and the real-cut margin. Thus (18) is
impossible. This covers every original cycle and its finite remainder
conditionally on (P); no estimate is assumed as a theorem.

Changing the prefix density also does not make the already proved
critical inverse bound sufficient. Keep `theta` in this cycle strip.
For `L=ell m`, put
`a=1/theta+ell` and `p=K/A=(1+ell/2)/a`. The exponential rate
per suffix odd step of `q binom(L,L/2)/binom(A,K)` is

\[
 \gamma=\ln3+\ell\ln2-a h(p),\qquad
 h(p)=-p\ln p-(1-p)\ln(1-p).
\]

The binomial mode bounds put only polynomial factors around this
rate. L908's transfer, valid also for the selected subset, gives
`E_(y,b)^floor<=(A+1)f_(p,m)(y)`. The held critical bound from
[[theory/g0_cycles/L902_positive_inverse_green_potential/_proof|L902]]
has rate `ln Lambda(p)`, with
`Lambda(p)=3p(2/3)^(sigma(p))` and
`sigma(p)=-ln(1-p)/ln2`. Direct expansion yields

\[
 \ln\Lambda(p)-\gamma
 =\sigma(p)\eta+\ell\,\mathcal D(1/2\Vert p)>0,
 \quad
 \mathcal D(1/2\Vert p)=-\tfrac12\ln(4p(1-p)).
 \tag{IC}
\]

Here `1/2<p<theta<pc`, so both the critical Green hypothesis
`sigma(p)>1` and the strict sign apply. This is the exact unpaid
rate for that supplier. No choice of a fixed positive padding ratio
turns the critical inverse bound into the required strict estimate.

## An actual exponential estimate for strict first entrances

Restrict (2) to `z>y` whose odd path reaches `y` for the first time
after `m` odd steps and stays above `y` before that hit. Denote this
sum by `J_b^hit`. Its preterminal odd values are distinct. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/minimum_floor_excursions|first-passage
product bound]] therefore gives, with `G_m=(1+2m/y)^(1/6)`,

\[
 \sum_{i<m}\ln(1+1/(3U^i(z)))\le\tfrac16\ln(1+2m/y),
 \qquad z\ge\frac{y}{\rho G_m}=Z_m.
 \tag{20}
\]

The telescope is `y=rho z product_i(1+1/(3U^i(z)))`.
Distinctness, not a probabilistic model of the inverse addresses,
supplies (20).

If `Z_m>=2H`, at most `H+1` odd integers have a nonzero tent at
any fixed `t`, and every such `t` is at least `Z_m/2`. Markov's
inequality and (13) consequently prove the unconditional bound

\[
 \frac{J_b^{\rm hit}}H
 \le2\sqrt2\left(1+\frac C{\sqrt y}\right)
       e^{-\eta m/2}(1+2m/y)^{1/12}.
 \tag{21}
\]

Here `H>=1`, as follows from (9). A sufficient separation condition
is `32A rho G_m<=y`. It has an explicit threshold. If `L=ell m`
and `a=1/theta+ell`, then `A=am`; for `y>=1`, it suffices to take

\[
 m\ge\left\lceil\max\left\{16,
          (14/(3\eta))^2,\ 4\ln(64a)/\eta,
          \frac{2\ln2}{\ell\ln(4/3)},\ \frac{y+1}{a}
          \right\}\right\rceil.
 \tag{22}
\]

Indeed `G_m<2m^(1/6)` and `ln m<=sqrt m` make
`32A rho G_m<64a m^(7/6)e^(-eta m)<1<=y`. This also makes
the radius uncapped. The last two terms supply the depth and height
conditions for (9) and the phase identity. Since
`(1+2m/y)^(1/12)<=3A`, (21) has the form (P), for this strict
first-entrance part, with `d=1`, `epsilon=eta/(2ell)` and
`C_y=6sqrt2(1+C/sqrt y)`. This is a proved estimate on literal
addresses, not an odd-lattice replacement of the suffix set.

## What the first-entrance estimate does not pay

Let `N_low=|Z^y_(b,m)(y) intersect [y,A]|`. Equations (9) and
(13), without assuming a cycle, give

\[
 J_b(y)\ge\frac34N_{\rm low}
       \left[1-\frac{2((3/4)^{k/2}\sqrt y+C)}{\sqrt A}\right]_+.
 \tag{23}
\]

In particular, for `A>=32y+3872`,
`Xi_(y,b)>=3 N_low/[128A(L+1)]`. The same concentration holds
on every central balanced fiber by (15). Thus central-prefix
smoothing cannot manufacture (P) in the presence of even one low
literal predecessor. High microscopic prefix entropy does not
contradict the structured alternative of a convolution inverse
theorem at this growing target scale.

The remaining terms have visited `y` before their final endpoint.
Such a path contains an actual return from `y` to itself, staying
above `y`. This statement does not assert that such a return exists.
To make the precise accounting explicit, let `nu_(b,m)` be the
counting measure on `Z^y_(b,m)(y)`, let `f_(b,m)` count strict first
entrances, and set `f_(0,0)=delta_y`. If a primitive floor return has
lengths `(A0,K0)`, determinism gives exactly

\[
 \nu_{b,m}=\sum_{j\ge0}f_{b-jA_0,m-jK_0},
 \tag{24}
\]

with negative indices omitted. If there is no such return,
`nu_(b,m)=f_(b,m)` for `m>=1`. A periodic orbit passing below `y`
does not supply a floor return. The summands in (24) must be integrated
against the original prefix law and width; they do not inherit the
first-entrance estimate at the original `m`. At `(b,m)=j(A0,K0)`
the `f_(0,0)` term is exactly the unattenuated predecessor `z=y`.
Equation (23) shows why that term survives.

As a result, the family of marked estimates (P), over every endpoint
and suffix density required by the consumer, is equivalent to L526
given the retained finite minimum input. One direction is (16)--(19).
For the other, absence of nontrivial cycles makes every allowed suffix
at `y>200000` a strict first entrance, so (21)--(22) give (P), with
the explicit depth and height thresholds. This equivalence is a
diagnosis of the remaining obligation, not a proof of either side.
It is not asserted for the full length sum (4).

## Post-mortem and revised live sketch

The same-density proportional decoration retains an entropy cost in
the length tail that carries its own cycle signal. Choosing a half-density
prefix removes that cost and retains a complete finite consumer, but
the proposed coarse balanced-merge gain then fails for a more concrete
reason: its actual central window has width comparable to `A`, whereas
the prefix has a uniformly bounded fractional moment. The window is
saturated whenever a low literal predecessor is present. Neither a
balanced recursive split nor a bound on its marginal norms removes
that contribution.

The strict first-entrance part now has the exponential estimate (21),
including its finite threshold. The possible endpoint return is still
unpaid. Substituting (21) for the whole suffix law would discard precisely
that term. The trivial cycle at `y=1`, outside the nontrivial domain,
is an exact control for this invalid substitution; no nontrivial
counterexample to (P) is known here.

The revised sketch therefore retains (3), (10), (11), (19) and (21)
as held interfaces, and keeps (P) open with its exact return obligation.
The first-entrance complement has moved; the cycle-excluding arithmetic
link has not. This calculation does not supply a credible independent
construction for that remaining term. Retrying prefix flattening at
the same scale is not justified. A reopening must supply arithmetic
on actual positive returns, or a genuinely signed conductor estimate
that survives (23), before it can compose with this consumer. The
separate nonmonotone inverse-occupation construction retains its own
unproved rate and is not refuted by this failed supplier.

A distinct candidate is a period-preserving local coalescence repair of
the full two-sided odd-orbit stream. A transformation commuting with
the shift preserves a periodic input's period. If its output is a
literal integer orbit and eventually coalesces with a shift of the
input, the two periodic streams describe the same cycle. A construction
that also strictly lowers the minimum on every nontrivial positive
periodic input would therefore contradict that input's existence.
This construction has not been supplied. A one-sided prefix repair
giving a smaller transient with the same future is insufficient.
The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_repair_boundary|periodic-boundary
calculation]] tests that missing completion directly. Repeating a finite
repair changes its fixed point. Switching among repairs into the same
endpoint does not transport a unit displacement, and padding a finite
catalog to obtain real contraction loses its integer guards. Explicit
phase-copying and nearest-predecessor selectors do not supply the proposed
bounded past. Same-phase surgery across repeated periods also fails
integer closure. An unrestricted off-address construction, with its
clock and minimum comparison proved, remains open; these scoped failures
are not a whole-route obstruction or a new estimate for (P).

The route's executable evidence checks the exact length normalization,
fixed-cut phase dictionary, uncapped half-density controls, balanced
weights, fractional-moment inequalities with rational enclosures, and
literal first-entrance/return witnesses. These finite checks support
the displayed arguments; they certify neither (P) nor L526.
