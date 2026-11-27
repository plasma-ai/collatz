---
name: research/spine_potential/adjacent_pair_trace/actual_clock_repair
desc: "The exact integer holding clock leaves parity-direction bias uncontrolled; a stationary bounded-drift repair requires unbounded downward jumps in its initial budget."
tags: []
sources: []
created: 2026-10-24T16:36:00Z
updated: 2026-10-24T16:36:00Z
---

# research/spine_potential/adjacent_pair_trace/actual_clock_repair

***

The target is the actual quadratic trace estimate, which the
[[research/spine_potential/adjacent_pair_trace/quadratic_trace|whole-conjecture
argument]] proves equivalent to convergence. The proposed repair replaces
the fair holding clock in
[[theory/models_computation/L1000_fair_pair_absorption/_index|L1000's
absorption proof]] with a clock on the actual endpoints, then adds an
endpoint height reservoir to obtain a deterministic energy bound.
The clock is exact, but the proposed regular reservoir is impossible.
All conclusions here have author standing.

## The actual holding time

For unequal positive endpoints X,Y, ell(X,Y)=v_2(X-Y) is exactly the
number of transitions before their parities next differ. While the
parities agree, their difference is multiplied by 1/2 or 3/2, so its
valuation falls by one. When it reaches zero the parities differ.
The endpoints cannot meet during this interval because the nonzero
difference is multiplied by a nonzero factor. The same reasoning holds
for either odd offset and for multiplier five.

This clock need not equal the fair clock h(d,I). Start at the adjacent
pair n=2^(L+1)-2,n+1. After one step,

~~~text
X=2^L-1, Y=3*2^L-1, d=-1, I=3X-Y=-2.
~~~

There are L common odd steps followed by one common even step before
the next parity mismatch. Thus ell=L+1, while h(-1,-2)=2. The reduced
state (-1,-2) remains fixed throughout the common odd steps. Replacing
its conditional fair mean by the actual holding time is invalid.

## The clock does not pay for outward discrepancy

For L>=2 the different adjacent starts 2^L-1,2^L give

~~~text
X_t=3^t*2^(L-t)-1, Y_t=2^(L-t), d_t=t, I_t=-1,
ell(X_t,Y_t)=0,                    0<=t<=L.       (OUT)
~~~

Every transition before L uses an odd first endpoint and an even second
endpoint. The pair is active throughout. A true holding clock therefore
does not control the direction chosen at a parity mismatch.

Consequently no finite function of (d,I,ell), tending to infinity on
(t,-1,0), can be nonincreasing on every actual transition outside a fixed
finite exceptional set of these reduced states. The prefixes (OUT) have
arbitrary length, share all their displayed reduced states, and leave
any such exceptional set after a bounded number of steps. Nonincrease
would bound every later value by one fixed earlier value.

This only refutes the proposed deterministic replacement of the fair
Lyapunov drift. In the annulus 2^(L-1)<=n<2^L, the single start in
(OUT) has mass 2^(1-L). Its polynomial energy cost is summable
over these horizons. The family does not refute signed annular estimates.

## Adding a regular endpoint budget also fails

The next attempt allows arbitrary endpoint dependence and seeks a
stationary Phi(d,X,Y) with uniform constants a>0 and B,K>=0 such that

~~~text
Phi >= a*d^2-B,
Phi(next)-Phi(current) <= K
~~~

on active actual adjacent-pair trajectories. These inequalities would
rule out the least bad edge by quadratic discrepancy versus linear drift.
They include corrections depending on I or ell, since both are functions
of d,X,Y.

[[theory/models_computation/L1001_initial_budget_downward_jumps/_index|L1001]]
proves that its initial adjacent budget f(n)=Phi(0,n,n+1) must have

~~~text
sup_n [f(n)-f(n+1)] = infinity.                  (JUMP)
~~~

The proof has two exact inputs. Family (OUT) requires
f(2^L-1)>=aL^2-KL-B. The 22-step expanding adjacent return retained in
[[theory/models_computation/pair_trace/L1401_discounted_potential_obstruction/return_witnesses|L1401's
return witnesses]] gives

~~~text
f(2072698+4782969*j) <= f(1817598+4194304*j)+22K.
~~~

If the downward unit increments were uniformly bounded, every large
integer could move forward a bounded distance to the left side and then
backward by a fixed multiplicative factor to the right side. Iteration
forces f(n)=O(log n), contradicting the quadratic values. The proof
includes the exact integer selector; it does not assert that one positive
integer repeats an expanding word forever.

Thus an eventually monotone height budget cannot work, even with an
arbitrary additional correction whose initial adjacent value is constant.
Any initial budget with uniformly bounded downward unit increments fails.
This includes a reduced-clock correction plus a nondecreasing function
of the smaller endpoint. Taking a monotone envelope of an irregular
budget does not preserve the return inequality.

## Post-mortem and remaining input

The clock measures equal-parity waiting but fails to control mismatch
direction. The endpoint repair then fails at the initial budget's
regularity, by L1001. These are deciding tests of the proposed suppliers;
they do not refute the actual quadratic trace criterion.

A surviving stationary supplier must construct arithmetic downward jumps
at unbounded scales while proving coercivity and bounded drift. Its first
test is to reconcile the quadratic outward-prefix budget with expanding
return transport without replacing it by a monotone size majorant.
L1400 and L1401 impose additional, separately scoped pole and discount
constraints; L1001 does not inherit a blanket exclusion from them.

An alternative is a potential tied to the fixed original annulus or an
estimate proved only after signed averaging. The final adjacent pair of
a return then cannot be treated as a fresh initial pair with a new
annulus; this changes exactly the step used in L1001. The concrete next
test is signed payment through two residual generations with the original
weights, including all boundary terms. A time-dependent correction must
likewise pay its change in time or discount. None is supplied here.

Without the regularity restriction, existence of the stated stationary
potential is equivalent to convergence. Conditional on convergence, the
supremum of future squared discrepancy is a finite nonincreasing potential.
Its finiteness is the missing arithmetic fact, not a proof construction.
The tools still needing an estimate are a Bellman inequality with an
irregular arithmetic budget, or the fixed-annulus signed reset identity.
Neither is a strictly weaker keystone established by this attempt.

The 3x-1 and 5x+1 cyclic controls retain linearly separated odd counts on
actual adjacent pairs. The clock identity also holds for them and cannot
certify their convergence. The positive integer parameter families above
are finite witnesses to failed suppliers; no 2-adic path or family of
words substitutes for one divergent integer orbit.
