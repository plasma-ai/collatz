---
name: research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/stopped_pressure/finite_windows
desc: Complete finite source-price exclusions and normalized run charges constrain local admission rules without refuting H1-dependent suppliers.
tags: []
sources: []
created: 2026-10-28T12:31:54Z
updated: 2026-10-28T12:31:54Z
---

# research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/stopped_pressure/finite_windows

***

The target is still
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]. These author-recorded
finite controls concern the
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/stopped_pressure/stopping|missing positive first-hit pressure]]
on one least positive H1 source. They are not ordinary H1 realizations.
Every source, donor clock and affine offset in the stated finite
exclusions is retained. No bounded search failure is used as an
all-endpoint obstruction.

## Exact finite source bound

Write x_t=T^t(n), s_t for its odd count and A_t=3^s_t/2^t.
For any finite positive path starting at v define

```text
Q_v(k) = product_(j<k, x_j odd) (1+1/(3*x_j)).
x_k = v*(3^s_k/2^k)*Q_v(k).
```

For an integral join T^L(u)=T^t(n), division of the two product
identities gives the full relative price

```text
lambda = 2^(L-t)*3^(s_t-S) = (u/n)*Q_u(L)/Q_n(t).
```

Since Q_u(L)>=1 and Q_n is nondecreasing, every join at t<=T
with lambda<1 satisfies

```text
u < n*Q_n(T) = x_T*2^T/3^s_T.                       (1)
```

This is a necessary source bound, not an admission theorem. It caps
no donor clock, odd count or excursion height. It uses positivity
and the +1 term and requires no infinite completion premise.

## Admission-free deep pd windows

For each integer 1<=u<200000, follow its entire orbit until it joins
a previously processed orbit, processing sources in increasing order.
The first chain closes at 1,2. Inductively every omitted continuation
is already certified, and the least visitor of each encountered state
is known. A trajectory limit is a failed check, never an absence result.

Among odd n in this range having no smaller ancestor at the initial
point and first numerical descent time sigma>=25, there are 1814
sources. Exactly 542 have no smaller-source admission at any original
clock before sigma. These are minima of their initial predecessor
sets, not minima of their entire common-future components.

Three of their deep maximal-run starts are:

| n | tau | depth D | x_tau | sigma | x_sigma |
|---|---|---|---|---|---|
| 4255 | 26 | 13 | 8191 | 70 | 3551 |
| 60975 | 40 | 10 | 422911 | 127 | 52975 |
| 105639 | 39 | 10 | 162815 | 104 | 53654 |

Each tau is pd on its full infinite tail. The finite verification
includes the eventual 1,2 cycle; each subsequent repetition lowers
its scores 3d_t-2t by four. Thus no unexamined future score can spoil
these suffix maxima. The maxima before sigma are respectively
3405068, 296639576 and 32932736.

If WFA(D,J) asks for a smaller-source admission somewhere from tau
through tau+D+J inclusive, these examples refute respectively
WFA(13,J) for 0<=J<=30, WFA(10,J) for 0<=J<=76, and WFA(10,J)
for 0<=J<=54. This refutes only statements whose hypotheses and
parameter ranges contain these examples. It does not refute a rule
above an unknown eventual depth threshold, an arbitrary larger lag,
a specified number of good windows not exhibited here, or a rule
requiring the tending-depth tail of one divergent integer.

For each of the 542 sources, (1) at T=sigma-1 leaves only

```text
n < u <= ceil(x_T*2^T/3^s_T)-1
```

as possible numerically larger strict-price donors. There are 898
candidate integers in total, with at most five per source. Every
candidate is followed to its known cycle. At its first contact with
the original finite prefix, its exact price is computed; a common
suffix preserves this price. None has price below one. Smaller
sources were already excluded by the least-visitor computation, and
the self-head has price one. This excludes every positive source and
every donor clock at those endpoints, without a height truncation.

These convergent sources have no finite divergent-orbit completion
Phi to compare. The test concerns exact finite relative prices.
For the infinite consumer, numerical minimality and a minimum of
(Phi(n),n) remain separate choices, as in the
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/persistent_frontier/_index|three distinct consumers]].
A price below one alone need not contradict numerical minimality.

## Cofactor height does not follow from a small first core

For successive selected complete runs, the full gap word gives
2^A*m'=3^B*m+c and gcd(m,m')=gcd(m,c). The selected runs are
maximal odd runs containing pd points before admission. The exact
transitions after the three highlighted anchors are:

| n | D,D' | gap | A,B,c | m,m' |
|---|---|---|---|---|
| 4255 | 13,4 | 010 | 7,14,7 | 1,37367 |
| 60975 | 10,6 | 0010 | 10,11,17 | 413,71447 |
| 105639 | 10,2 | 0 | 3,10,1 | 159,1173599 |

Each displayed gcd is one. Their reduced logarithmic heights are
ln(37367), ln(71447) and ln(1173599). A tiny first core, even one,
does not control both sides of the rational height. These finite
values prove no eventual height law. The
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/cofactor_height|retained logarithmic comparison]]
still requires H=o(D/log D) on gaps g=o(D); no such actual-H1
input follows from these tests.

## Exact odd-run charge and two threshold failures

Put Psi_t=x_t/A_t. An even step leaves Psi unchanged; an odd
step adds 1/(3*A_t). Hence a full D-step odd run at tau has

```text
Delta(tau,D) = Psi_(tau+D)-Psi_tau
             = [1-(2/3)^D]/A_tau,
1/(3*A_tau) <= Delta(tau,D) < 1/A_tau.               (2)
```

Conditional on
[[theory/g1_tower/L3907_proper_completion_clock_spectrum/_index|L3907's finite completion]],
including its L6000 premise, disjoint such runs on one divergent
source satisfy

```text
sum_runs 1/A_tau <= 3*(Phi(n)-n) < infinity.         (3)
```

Indeed their positive increments are disjoint parts of the monotone
increase Psi_t -> Phi(n). The factor in brackets in (2) saturates
at one; a sum of depths is not a lower bound on normalized charge.

The integer-threshold proposal has two separate finite failures:

| n | tau,D | exact Delta | floor(Psi_(tau+D))-floor(Psi_tau) |
|---|---|---|---|
| 4255 | 26,13 | 106443449565184/205891132094649 | 1 |
| 60975 | 40,10 | 63799162201702400/450283905890997363 | 0 |
| 105639 | 39,10 | 31899581100851200/50031545098999707 | 0 |

A deep pd run need not cross an integer threshold. Conversely the
4255 run crosses one by clock 39 but has neither a smaller donor nor
a strict-price donor through clock 69. Enlarging a necessary source
interval does not supply its occupied head guards.

Accumulating the charges instead requires a source-specific lower
estimate or an arithmetic capture law. For the formal ramp D_j=j+3
with one-zero gaps, A_(j+1)/A_j>=27/16, so with A_0=1 the reciprocal
sum is at most 27/11. For D_j=j+4 with gaps 010 the multiplier ratio
is at least 243/128 and the reciprocal sum is at most 243/115.
These are infinite geometric bounds on formal schedules, whose
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/checkpoint_pins|positional tending-depth controls]]
do not assert one ordinary infinite realizer. They reject a purely
positional implication to divergent run charge, not an actual-H1
arithmetic theorem. Requiring such divergence on actual H1 sources
is another open P-level obligation by (3).

For the native map with multiplier a and offset b the corresponding
charge is b/(a-2)*[1-(2/a)^D]/A_tau. The signed control at x=5,
a=3,b=-1,D=2 gives -5/9; the quinary control at x=1,a=5,b=1,D=2
gives 7/25. These identities exclude neither control cycle. The
full native affine coordinates and seed-seven zero are retained.

## Remaining link and evidence

The actual-H1 pointwise supplier remains open: produce a fully
integral smaller original, or a strict improvement for a separately
chosen completion minimum, with every guard and offset retained.
The finite source cap and integer-threshold tests supply no such
construction and refute no eventual H1-only rule. A reciprocal lower
estimate needs ordinary-source arithmetic beyond window mass.

The
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/stopped_pressure/evidence/_index|exact evidence]]
runs the complete stated census, donor tests, full-tail pd checks,
cofactor equations, native controls and run-charge identities. The
geometric bounds and the conditional infinite conclusion (3) rest
on the arguments above, not on their finite calibrations. No result
here changes L527's standing or constitutes independent review.
