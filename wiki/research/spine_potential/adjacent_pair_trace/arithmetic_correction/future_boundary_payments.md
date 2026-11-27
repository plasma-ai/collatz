---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/future_boundary_payments
desc: "Compensated energy, failed minimum-endpoint foresight, and the open payment for records exposed by a larger-endpoint horizon."
tags: []
sources: []
created: 2026-10-24T20:45:00Z
updated: 2026-10-25T00:49:58Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/future_boundary_payments

***

The target is convergence of every positive integer under shortcut 3x+1.
The end-to-end reduction is the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/_index|fixed
original-annulus signed-reset argument]]. Its late payment remains open
and equivalent to convergence. The constructions below attempt to supply
it; their identities and exclusions have author standing only.

## What has to be supplied

For one fixed original adjacent pair, let d_t be its odd-count difference.
A finite potential V_t with V_t>=c*d_t^2-C_0 and uniform upper drift C_1
would give d_H^2=O_n(H). The least bad positive integer and its good
neighbor instead have linearly separated counts, so such a supplier would
prove convergence. Existence of an unrestricted supplier is itself
equivalent to convergence: conditional on convergence, the future supremum
of the raw corrected energy is finite and nonincreasing. That construction
does not establish its own unresolved finiteness.

On a fixed finite annulus a bound on the mean of a nonnegative energy is
equivalent to a bound on each of its finitely many terms. This does not
preclude proving it by signed cancellation of resets before telescoping.
All averages below retain their original starts and weights.

The forecast in
[[theory/models_computation/pair_trace/L1405_future_valuation_obstruction/_index|L1405
fails for every constant signed binary/ternary correction]]. Its
[[theory/models_computation/pair_trace/L1405_future_valuation_obstruction/reset_formulas|full
parameter interface]]
must be retained for adaptive discounts. A fixed fraction of the endpoint
parity bits, or continuous fixed-discount reservoir data under the stated
remainder conditions, is excluded by
[[theory/models_computation/pair_trace/L1406_prefix_coefficient_obstruction/_index|L1406's
prefixed-shadow and return obstruction]]. A complete parity word of input
bit length determines the integer; there is no general lack-of-information
theorem for full endpoint data.

## Compensating the known local costs

Let a(x)=v_2(x+1), r=a(X)-a(Y), z=q(X)-q(Y), and
w=b_reset(X)-b_reset(Y), where b_reset(x)=0 for odd x and a(x/2) for
even x. Put

~~~text
Qhat=d^2+dr+r^2/2>=d^2/2,
H(x)=log(x+1)+log(3/2)*a(x), P=H(X)+H(Y).
~~~

The [[theory/models_computation/pair_trace/L1407_minimum_clock_obstruction/calculus|exact
calculus gives]] Delta Qhat=d(z+w)+rw+(z^2+w^2)/2. It is zero on
common-odd steps and whenever both endpoints lie in {1,2}. H is unchanged
on odd steps. Its even reset is

~~~text
Delta H=h*log(3/2)-log 2+log(1+1/(x+1)), h=a(x/2).
~~~

This is nonpositive for h<=1 and positive for h>=2. It pays the large
ternary reset locally, but every constant Qhat+beta P^2 is false as a
uniform supplier: n=2^K-5 gives an unpaid quadratic revelation cost.

A large local cost can be canceled immediately, which is why signed
amortization is not excluded. For the mirror start n=2^K-4, K>=3,
the raw Q values at times 1,2,3 are

~~~text
1, (K-3)^2+(K-2)^2, 0.
~~~

At time 2 the pair is (2^(K-2)-1,3*2^(K-2)-2,-1). At the next step
the endpoints merge with discrepancy zero. This exact cancellation is
consistent with failure of every proposed uniform local payment.

## An inside-window height term and its clock failure

The concrete attempt is W_t=max_(0<=j<=h_t)[Qhat_(t+j)+beta P_(t+j)^2-j]
with fixed beta>=0 and h_t=2 bit_length(min(X_t,Y_t)). Its finiteness and
coercivity are automatic. It anticipates some individual revelations, but
[[theory/models_computation/pair_trace/L1407_minimum_clock_obstruction/_index|L1407
refutes uniform drift for every fixed beta and every finite minimum-only
clock with a fixed waiting penalty]].

Its witness is n=2^K-1, K=15154 modulo 16384. At time K+3 the pair is
((3^K-1)/8,2,K-2), with the first endpoint congruent to -7 modulo 2^13.
The smaller endpoint is already terminal, so the two horizons six steps
apart both equal four. Every corresponding future score increases by at
least 2K-2. This proves a uniform failure without asserting that one fixed
positive orbit follows the shadow forever.

The smaller witness n=27 also shows the distinction between a finite and
an infinite envelope. For beta=0 and the doubled minimum clock, the time-zero
window gives 11/2, while the full future penalized maximum is 187/2 at lag
41. Both endpoints are terminal by time 69, so that maximum is exactly
certified over the whole future of this one input. Unit drift fails at
times 29 and 30, where W changes from 64 to 227/2.

The direct repair replaces min by max. It is the precise open claim
[[theory/models_computation/pair_trace/L1408_maximum_clock_payment/_index|L1408]].
The bounded-shadow proof no longer covers its whole window. The pair 27,28
still gives an exact failure of unit drift for every beta>=0, but no
counterfamily excluding every larger uniform constant is held.

## Exact newly exposed record term

For either clock, fix beta>=0 and put S_t=Qhat_t+beta P_t^2. More generally
allow any finite horizon h_t and a positive constant lambda_0. Define

~~~text
tau_t=t+h_t, F_s=S_s-lambda_0*s,
M_t=max_(t<=s<=tau_t) F_s, W_t=lambda_0*t+M_t,
B_t=max(0,max_(tau_t<s<=tau_(t+1)) F_s-M_t).
~~~

An empty newly exposed interval contributes zero. Removed old points can
only decrease the maximum, so

~~~text
W_(t+1)-W_t<=lambda_0+B_t.                              (B)
~~~

More precisely, B_t=[W_(t+1)-W_t-lambda_0]_+. If B_t>0, the new
record exceeds every old point and belongs to the next window, so equality
holds in (B). If B_t=0, the next maximum is at most the old maximum.
This proves the identity even when the horizon shrinks. Removing an old
maximizer can cause negative drift, but cannot offset a positive B_t.

For the doubled larger-endpoint clock, bit length changes by at most one,
so at most three new times appear. Their number does not bound their score.
Let delta_P be the sum of the two H increments displayed above. The local
arithmetic at each new point is exactly

~~~text
S_(s+1)-S_s=d(z+w)+rw+(z^2+w^2)/2
             +beta*delta_P*(2P+delta_P).
~~~

Since the old boundary point belongs to the old window, one has the
valid coarse estimate

~~~text
B_t<=sum_(s=tau_t to tau_(t+1)-1)
                   [S_(s+1)-S_s-lambda_0]_+
~~~

when the boundary expands. Absolute-value bounds on these terms grow
quadratically with height and discrepancy. They discard the previous record
M_t, the very credit supplied by the maximum. No upper estimate comparing
the new record with M_t is established here.

There are three distinct possible inputs:

1. A uniform bound on the larger-clock B_t is equivalent to uniform
   upper drift, up to the additive constant lambda_0, by the exact identity
   above. This is the same unpaid input in different coordinates.
2. For every fixed original n, a finite C_n with
   sum_(t<H) B_t(n)<=C_n(1+H) for all H would suffice for convergence.
   This input is itself equivalent to convergence: if all starts converge,
   Qhat and P eventually become constant, F_s decreases, and B_t vanishes
   after a finite time. No easier established theorem is substituted here.
3. An original-annulus signed comparison might avoid summing positive B_t.
   It must preserve the fixed original endpoints and all weights; the
   start-dependent horizons cannot be replaced by a common cutoff without
   accounting for their different boundary intervals.

## Controls, remaining attempt and post-mortem

For 3x-1 the fixed point 1 and the cycle 5,7,10 yield
E_4(H)/H^2 tending to 1/9. For 5x+1 the two explicit cycles reached
from 12 and 13 give liminf E_8(H)/H^2>=1/9800. On these periodic
endpoint pairs both clocks are bounded, whereas discrepancy energy grows
quadratically. Thus the maximum bookkeeping (B) alone cannot supply the
needed payment. The positive arithmetic in the H account is real but
does not bound its signed endpoint differences.

The forecast fails because an initially empty square reappears after a
long odd run. Run-end height pays that run but increases at a revelation.
Putting the height inside a finite maximum anticipates some revelations,
yet a minimum-only clock ignores the remaining large endpoint. The larger
clock is a concrete repaired function; its record-payment inequality is
still unknown. Its missing input is the full arithmetic boundary comparison,
retaining the prior maximum instead of dropping it in the coarse bound.
The required tests are n=27, the one-terminal-endpoint progression, both
revelation orientations, the complete common-odd run, the prefixed rational
shadows and returns, and the two cyclic controls. Fixed-prefix information
must not be asserted to cover an uncomputed longer window.

Adaptive coefficient laws, endpoint-dependent penalties and signed
original-annulus payment remain outside the proved exclusions. Each needs
a concrete inequality and its full parameter cost; the conditional future
supremum does not supply that law.

The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/descent_stopped_payments|first-descent
and discrepancy-clock attempt]] carries this comparison through positive
gate witnesses, a conditional surplus budget, stopped spatial averages
and coalescence censoring. The resulting broken link is signed payment
for surviving future records. Its exact local and block failures leave
the larger window and cumulative statements open; no concrete global
payment law is held.

An exact full-endpoint coordinate for such a law is
u(x)=(x+1)/(2^a(x)3^b(x)), a=v_2(x+1), b=v_3(x+1). It is a positive
integer coprime to 6 and is unchanged at odd steps. At an even x, put
h=v_2(3^b u+1) and e=v_3(3^b u+1). Then

~~~text
a(Tx)=h-1, b(Tx)=e, u(Tx)=(3^b u+1)/(2^h3^e).
~~~

For b>0, e=0. The exact unit carry retains arithmetic discarded by a
valuation-only state, but no inequality on it is held. A cofactor-only
coefficient stays fixed on an odd run, so it must still meet the incoming
forecast constraints. For the coordinate x+c of the 3x+c map the carry
is +c; shared common-odd algebra alone does not distinguish all controls.

The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/full_unit_transport|full-unit
payment analysis]] retains all lift parameters, constructs failed landing
corrections and separates fixed-modulus obstructions from unrestricted
unit dependence. It also checks the exact original-weight N=16 account
and explains why neither its later removals nor an unspecified
square-root counting error settles the late surviving-record payment.

As source-scope context,
[[../library/tao_2019_almost_all_orbits/theorem_1_3|Tao's almost-all descent
theorem concerns logarithmic density]], rather than the needed fixed-start
weighted two-orbit drift. The published argument explains why orbit images
can concentrate in later exceptional sets; no analytic theorem from it is
a premise here. Likewise,
[[../library/elia_tucker_2015_consecutive_integers_collatz/_index|the adjacent-stem
counterexample is a warning against importing an exhaustive stem rule]],
not an input to these elementary arguments. No missing source is needed to
formulate the remaining gap.
