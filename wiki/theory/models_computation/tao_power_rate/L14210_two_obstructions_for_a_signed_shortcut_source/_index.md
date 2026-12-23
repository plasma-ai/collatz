---
name: theory/models_computation/tao_power_rate/L14210_two_obstructions_for_a_signed_shortcut_source
desc: |
  On pairs in opposite invariant sets, two bounded positive
  shortcut durations have a sharp cost in negative divergence.
  Widely separated pairs alone force the full cost. Separately,
  visitor sets with one outgoing exception approach the signed
  identity for invariant sets even near a growing minimum.
  Neither estimate rules out a miss.
tags: []
sources: []
id: L14210
statement: |
  On positive integers use T(2u)=u, T(2u+1)=3u+2. For independent
  gaps with Pr(g_i=g)=2^(-g), g>=1, put h_i=sum_(a=1)^i g_a,
  R_j(v)=3^j Pr(sum_(i=1)^j 3^(i-1) 2^(-h_i)=v mod 3^j) using
  modular inverses, R_0=1. Put k(v)=floor(sqrt(log_2 v)),
  A(v)=R_(k(v))(v)/v, d(v)=A(v)-sum_(Tx=v) A(x),
  c=ln(4/3)/2 and L=ln X. Use
  u_+=max(u,0), u_-=max(-u,0). Then d is absolutely summable.
  (a) Let T^(-1)E=E, F its complement and r,s their natural
  densities. Then sum_E d=-cr. Fix integers 1<=p0,q0<=H and
  a real K>=1. On E times F let nonnegative masses M_pq(x,y)
  for p0<=p<=H, q0<=q<=H have sum M(x,y)<=K A(x)A(y).
  Require sum (A(x)A(y)-M(x,y))_+=o(L^2) over this orientation
  with x,y<=X as X tends to infinity. Send M_pq to (T^p x,T^q y)
  and let D be outgoing minus incoming with no cutoff on origins.
  For each fixed 0<eta<1 the lower limits of sum D_-/L in this
  square on x<=y^eta and y<=x^eta are at least p0 c r s and
  q0 c r s respectively. One choice with K=1 and durations p0,q0
  attains their sum as a limit even on the whole square. For the
  raw product M=A(x)A(y) at unit durations the whole-square limit
  is s sum_E d_- + r sum_F d_-.
  (b) There is a sequence of odd y>1 prime to three reaching 1
  with visitor sets V_y={x:T^i x=y for some i>=0} of densities
  r_y>0 and minima m_y tending to infinity. Membership changes
  only along y to Ty. Uniformly over these targets and U>=1,
  the count in V_y in [U,2U) is O(r_y U). On the same sequence
  sum_(V_y) d=A(y)-c r_y, A(y)=o(r_y), sum_(V_y) d_->c r_y,
  and sum_(v in V_y, v>m_y 2^(C sqrt(log_2 m_y))) abs(d(v))
  is o(r_y) for some absolute C>0. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13756, L13778, L13808, L13814]
created: 2026-12-22T23:04:38Z
updated: 2026-12-22T23:11:14Z
---

# theory/models_computation/tao_power_rate/L14210_two_obstructions_for_a_signed_shortcut_source

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14210_two_obstructions_for_a_signed_shortcut_source/_proof|_proof]]: Compute the source by counting crossings. Average parity
over the individual departures in each bounded move, then
trim the scalar weight for equality. For the visitor sets,
stop the tilted minimum at the target and sum the exceptional
costs over all candidates before choosing a target.

***

**Pairs in opposite invariant sets incur a sharp minimum cost
even when each coordinate can advance by a different bounded
number of steps. A visitor set with one outgoing exception can
approximate the signed mass of an invariant set to vanishing
relative error.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on the positive integers and write
$Pf(v)=\sum_{Tx=v}f(x)$. Take independent positive integer gaps
with $\Pr(g_i=g)=2^{-g}$. Put $h_i=\sum_{a=1}^i g_a$ and
$$
 R_j(v)=3^j\Pr\left(\sum_{i=1}^j3^{i-1}2^{-h_i}
                            \equiv v\pmod{3^j}\right),\qquad R_0=1,
$$
using modular inverses. Define
$$
 k(v)=\lfloor\sqrt{\log_2 v}\rfloor,\qquad A(v)=R_{k(v)}(v)/v,
 \qquad d=A-PA,\qquad c=\tfrac12\ln(4/3).
$$
Write $u_\pm=\max(\pm u,0)$. The signed source $d$ is absolutely
summable.

### (a) Opposite invariant sets

Let $T^{-1}E=E$ and $F=E^c$. Let $r$ be the natural density
of $E$ and $s=1-r$ that of $F$. Then $\sum_E d=-cr$. Use the orientation
$E\times F$ and write $Q_X=(E\times F)\cap[1,X]^2$, $L=\ln X$.
Fix integers $1\le p_0,q_0\le H$ and a real $K\ge1$. At each pair
split the outgoing mass into nonnegative amounts $M_{pq}(x,y)$
sent to $(T^p x,T^q y)$ for $p_0\le p\le H$, $q_0\le q\le H$.
Require
$$
 M(x,y)=\sum_{p,q}M_{pq}(x,y)\le K A(x)A(y),\qquad
 \sum_{Q_X}(A(x)A(y)-M(x,y))_+=o(L^2).
$$
Form outgoing minus incoming **before** restricting to $Q_X$,
$$
 D(x,y)=M(x,y)-
    \sum_{p,q}\ \sum_{\substack{T^p a=x\\T^q b=y}}M_{pq}(a,b).
$$
For every fixed $0<\eta<1$,
$$
 \begin{aligned}
 \liminf_{X\to\infty}\frac1L
   \sum_{\substack{(x,y)\in Q_X\\x\le y^\eta}}D_-(x,y)
      &\ge p_0crs,\\
 \liminf_{X\to\infty}\frac1L
   \sum_{\substack{(x,y)\in Q_X\\y\le x^\eta}}D_-(x,y)
      &\ge q_0crs .
 \end{aligned}                                                   \tag{1}
$$
One choice with $K=1$ and constant durations $p_0,q_0$ has
$$
            \lim_{X\to\infty}\frac1L\sum_{Q_X}D_-=(p_0+q_0)crs .
                                                                    \tag{2}
$$
For comparison, when $p_0=q_0=1$ and all the product mass
$A(x)A(y)$ moves with $p=q=1$, the limit of the left side
of (2) is
$$
                    s\sum_E d_-+r\sum_F d_- .                    \tag{3}
$$

### (b) Visitors with one outgoing exception

There is a sequence of odd $y>1$ prime to three reaching one
such that
$$
 V_y=\{x\ge1\mid T^i x=y\text{ for some }i\ge0\}
$$
has minimum $m_y\to\infty$ and positive natural density $r_y$.
Membership changes only on $y\to Ty$.
Uniformly in these targets and $U\ge1$,
$\#(V_y\cap[U,2U))\ll r_y U$. For one absolute $C>0$ the same
sequence satisfies
$$
 \begin{aligned}
 \sum_{V_y} d&=A(y)-cr_y,& A(y)&=o(r_y),\\
 \sum_{V_y} d_-&>cr_y,&
 \sum_{\substack{v\in V_y\\v>m_y2^{C\sqrt{\log_2 m_y}}}}
                    |d(v)|&=o(r_y).
 \end{aligned}                                                   \tag{4}
$$

## What it says

In (1) the two regions are disjoint on this orientation.
Together they force the whole cost in (2), even when both
durations depend on the pair. The lower bound is positive
when both densities are positive. The attaining weights are
obtained by trimming $A$ independently of the two sets.

In (4) every predecessor of a visitor is still a visitor. The
signed sum through the indicated cutoff is $-cr_y+o(r_y)$.
Thus predecessor closure and the count on each doubling
interval allow this value even with the mass concentrated
near a growing minimum on a logarithmic scale.

## What it does not give

Part (a) does not cover a coupling concentrated on translates
without the product bound and coverage, a frozen coordinate
or growing durations. Part (b) uses the original shortcut but
its visitor sets fail invariance. Its strict inequality is for
the full negative part. Neither part excludes escape or another
cycle.

## Comparison

The weights use the geometric gap law of L13779. On multiples
of three $R_1$ vanishes while the first shortcut weight $K_1$
of L13901 equals $1/2$. L14039 groups sources by odd count and
L14170 takes differences at successive odd returns. L13875
compares pairs at fixed spacing. L14121 and L14122 study
prescribed translates under additional assumptions. Here the
cost is minimized over bounded positive durations on both
coordinates with a product bound. The separate visitor
construction combines the small exit weight, strict negative
part and relative tail at the same targets.

## Standing

Proved, tier 0, recorded by Plasma AI. The two arguments come
from working proofs on product weights and visitors. An Astra
reader independent of those proofs and this account checked
the arguments, including the boundary estimates and the
summation of exceptions over targets. The
[[theory/models_computation/tao_power_rate/L14210_two_obstructions_for_a_signed_shortcut_source/_proof|proof]]
derives the source identity, the lower bounds and their
attainment, and the simultaneous visitor estimates. The input
estimates below are used at tier 0 without rederiving them.
No formal verification is claimed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (a1), (E3)]]
controls absolute differences of successive ternary densities.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (b)]]
gives natural densities for invariant sets.
[[theory/models_computation/tao_power_rate/L13808_losses_on_ternary_lifts/_index|L13808 (1) and (2)]]
supplies a ternary lift with a drop bounded below.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1) to (3)]]
counts strict arrivals in progressions, bounds their reciprocal
mass and gives the residue estimates on invariant sets.

## How to verify

Check the incoming strip from above the cutoff and the parity
average over individual departures for variable durations.
For (2) check the sign of the total divergence of the removed
weight. For (4) stop the minimum at the target and sum the
exceptional tail over all candidate targets before selecting
one. No finite search is needed.

## Roadmap

The estimates hold on the stated inputs. An argument ruling
out an invariant set missing one by a strict bound on its
negative part would have to use more than the incoming
conditions in (4). Such a bound remains open.
