---
name: research/g0_cycles/nonone_returns/crossing_seeds
desc: "Two-sided ordinary gap pinching, a unique carry crossing, exact free-regime accounting and the open confinement of paired crossing seeds."
created: 2026-10-28T09:48:51Z
updated: 2026-10-28T09:48:51Z
---

# research/g0_cycles/nonone_returns/crossing_seeds

## Target and standing

The [[research/g0_cycles/nonone_returns/paired_return_order|balanced-antipode argument]] reduces the
least-rank paired-source residual to
[[theory/g0_cycles/L8622_paired_fragment_return_order/_index|native paired order]].
Both antipodes are points of one ordinary primitive closed source.
The reductions below are author arguments and complete finite tests;
the uniform confinement step is open.

For a word $e$ of length $k$ and division sum $a$, write
$F^e(x)=(3^kx+\rho(e))/2^a$ and
$\sigma_s(e)=\rho(e)/2^a$. The paired grammar has states
$B,O1,O2,T$ and edges $B\xrightarrow1O1\xrightarrow1O2$,
$B/O1/O2\xrightarrow2T\xrightarrow2B$. Every state may be an
initial or final cut of a fragment.

## Two ordinary gaps

For equal-count native words $\alpha,\beta$ on odd integers $X<Y$,
put $u=Y-X$, $v=F^\alpha(X)-F^\beta(Y)$ and
$D=\rho(\alpha)-\rho(\beta)$. Subtraction gives

$$
D=3^ku+2^av.
$$

A reversal requires positive even integers $u,v$. Conversely, a
representation by such integers supplies native ordinary pairs: choose
$X$ in the exact cylinder
$X\equiv(2^a-\rho(\alpha))3^{-k}\pmod{2^{a+1}}$.
The displayed identity then puts $X+u$ in the cylinder for $\beta$.
Translations by the common modulus make both inputs positive.

Consequently $v<D/2^a<\sigma_s(\alpha)$. For the actual cyclic
antipodes $u=v$, so this identity alone is vacuous as an exclusion.
Its force here is the positive even *integer* gap, which rational
scaling does not preserve.

## One crossing, two necessary returns

The [[research/g0_cycles/nonone_returns/inverse_excursions|positive-excursion reduction]] uses

$$
Y=2^dX+L,\qquad d'=d+a-b,\qquad
L'=\frac{3L+1-2^d}{2^b}.
$$

A negative-debt excursion cannot reverse order. For nonnegative debt,
$\ell=L/2^d$ obeys
$\ell'=(3\ell-1+2^{-d})/2^a$, so negative carry remains negative.
At positive debt the carry is odd and cannot vanish. A reversing
excursion therefore passes exactly once from positive to negative
carry. Its last positive state is a crossing seed

$$
d\ge3,\qquad L>0\text{ odd},\qquad 3L+1<2^d.
$$

It must have both a backward native paired path to positive carry at
zero debt and a forward path, crossing on its first row, to negative
carry at zero debt. Conversely these two paths at the same seed can
be concatenated and lifted to ordinary pairs. Full native dyadic
cylinders and the finite ternary inverse conditions are compatible;
this finite-path lifting does not supply cyclic source closure.
Either uniform one-sided exclusion would suffice. The required
condition for reversal is the conjunction at the same seed.

## The free regime

Start at debt $d$ and carry $L>0$. Let $A_t,B_t$ be the left and right
division sums. Exact composition gives

$$
L_t=z_t-2^{d-B_t}\rho(\alpha_{<t}),\qquad
z_t=\frac{3^tL+\rho(\beta_{<t})}{2^{B_t}}.
$$

As long as $B_t\le d-3$, induction makes $z_t$ the actual positive
integer iterate of $L$, with $L_t\equiv z_t\pmod8$ and
$d_t=d+A_t-B_t\ge3$. Thus the right exponents are that integer's
native exponents throughout this regime. The paired grammar gives
$A_t\ge3t/2-1$, while $B_t\le2t$. Hence

$$
B_t-A_t\le B_t/4+1\le(d+1)/4.
$$

This controls the initial regime only. Its height hypothesis cannot
be restarted after a sign change or a mode switch. The
[[research/g0_cycles/nonone_returns/seed_tail_obstructions|ordinary tail counterexamples]] identify
the failed phase-only extension and the limits of periodic-mode repairs.

## Suffix budget and exact finite scopes

Let $G(m)$ be the maximum $\sigma_s$ over paired fragments of length
$m$, any endpoint phases. An exact dynamic program builds fragments
from the back. For a suffix of length $m-1$, division sum $S$ and
value $s$, prepending a permitted edge $p\xrightarrow e q$ gives
$s+3^{m-1}/2^{S+e}$. Keeping the maximum for each $(p,S+e)$ is exact,
because every later contribution depends only on these retained data.

The shared evidence verifies the following finite scopes separately:

- All 19242 distinct ordered equal-count fragment pairs through
  length 12 agree with the two-gap criterion.
- All four endpoint-phase components of $(0,-2n)$ for
  $1\le n\le10^6$ close with no positive zero-debt boundary:
  four million components, largest size 210 and maximum debt eight.
- The exact suffix table has $G(m)\le2000002$ for every $m<210$,
  and $G(210)>2000002$. A reversing excursion has
  $2n< G(m)$ and $n>10^6$, so it must have length at least 210.
  This proves the corresponding finite-length order statement,
  not uniform paired order.
- All 1397952 crossing seeds through debt 18, including all 16
  phase pairs, have complete forward and backward components with
  no zero-debt boundary. The largest component has 838 states.
  Forward expansion retains only first rows that cross the carry.

The default evidence checks the pinch and suffix table. The
`--extended` entry point on
[[theory/g0_cycles/L8624_inverse_paired_r2_chain/evidence/_index|the shared seed evidence]]
recomputes both large censuses. A guard is an error, never a certificate.
No input-height cutoff is used in the component reduction.

## Remaining implication and controls

**Open:** exclude a backward or forward zero-debt return from every
crossing seed, with both phases and the full native arithmetic history.
The [[research/g0_cycles/nonone_returns/inverse_seed_cones|seeded debt-height bound and inverse reduction]]
give a precise sufficient alternative to the failed phase argument.
An all-length bound on *closing* inverse paths is another open route;
shortest breadth-first-search depth does not supply it.

Constant-debt common loops already exist in the native carry graph:
$L=1-2^d$ supports common $22$; when $4\mid d$, the three values
$L=(1-2^d)c/5$, $c\in\{23,37,29\}$, support common $122$.
They need not connect to the specified zero-debt endpoint, so they
neither prove nor refute a bound restricted to closing paths.

The one-crossing direction uses positive unit forcing; under $3x-1$
its normalized sign reverses. The free estimate uses multiplier three
and ordinary integer residues. Signed $3x-1$ and negative $3x+1$
control cycles have words outside this paired grammar; $5x+1$ has no
contracting counts with exponents at most two. Literal native control
cycles and the retained S2/V7 calibrations remain part of the evidence.
No open-pair test supplies a full conductor or primitive target rank.
