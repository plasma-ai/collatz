---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/arithmetic_profile
desc: "An explicit multiplier-gap profile pays canonical near-return chains; late prefixes and near-cancellation landings remain unpaid."
tags: []
sources: []
created: 2026-10-25T00:00:00Z
updated: 2026-10-25T00:00:00Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/arithmetic_profile

***

The target remains convergence of every positive integer, through the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/descent_stopped_payments|least-bad
adjacent pair with original weights]]. This page repairs a failed landing
formula without claiming that landing payment controls an infinite prefix.
Every result below has author standing.

## A specific cubic failure

The zero-allowance candidate f(x)=8*(log x)^3 is false by
[[theory/models_computation/pair_trace/L1411_cubic_landing_counterexample/_index|L1411]].
Its symbolic positive integer has first-descent length L>10^100 and
deficit greater than L/400. The exponents satisfy
1/100<L*(L log 2-A log 3)<11/1000, certified by rational series.
This is an actual finite first descent, not evidence from a varying
infinite word. A finite census through 10^8 cannot detect it.

The failure comes from a multiplier gap smaller than a fixed cubic
slope can accommodate. Merely increasing the cubic coefficient would
require a uniform lower bound on the appropriate one-sided approximation
constants, as L1411's proof quantifies; no such bound is proved here.

## An explicit arithmetic repair

Put rho=log(2)/log(3). For each integer j>=1 define

~~~text
delta_j=j log 2-floor(rho*j) log 3 > 0,
H(s)=max({j/delta_j: 1<=j<=floor(2s)} union {0}),
F(x)=8*(log x)^3+integral_0^(log x) H(s) ds,   x>=1.    (1)
~~~

Unique factorization makes every delta_j positive. On each interval
[j/2,(j+1)/2), H is a constant determined by finitely many powers of
two and three. Thus (1) is a finite, explicit, nondecreasing function of
an ordinary integer. It has no stopping-time or orbit-supremum parameter.
It depends on x beyond any fixed valuation or residue label; x is
recoverable from its complete (a,b,u) data as 2^a*3^b*u-1.

The new term responds to the actual small multiplier gaps rather than
assuming that a fixed power of log bounds them. It does not claim to
bound F itself by a fixed power of log.

## A proved conditional landing payment

Let m>=2 have finite first descent t, odd count A, and landing y<m.
Write x_j=T^j(m),

~~~text
delta=t log 2-A log 3,
E=sum_(0<=j<t, x_j odd) log(1+1/(3*x_j)).
~~~

Multiplying the exact step ratios gives

~~~text
log(m/y)=delta-E>0,       0<E<=A/(3m)<t/(3m),           (2)
~~~

when there is an odd input; with A=0, E=0. This uses x_j>=m before
the first descent of this same integer. In particular delta>0 and
delta_t<=delta.

Suppose also that

~~~text
t <= 2 log y,                  m*delta >= 2t/3.        (3)
~~~

For every s between log y and log m, H(s)>=t/delta_t. Equations
(2)-(3) give log(m/y)>=delta/2. Therefore the integral part alone pays

~~~text
integral_(log y)^(log m) H(s) ds
  >= (t/delta_t)*(delta/2) >= t/2 >= A-t/2.            (4)
~~~

So F(m)-F(y) pays the centered count whenever (3) holds. This is a
uniform conditional theorem, not a finite numerical observation. If
A-t/2<=0, monotonicity already pays the landing without (3).

## The canonical counterfamilies are paid

For the block of
[[theory/models_computation/pair_trace/L1410_near_return_chains/_index|L1410]],
write D=2^L and delta=L log 2-A log 3. Since D-3^A is a positive
integer, delta>1/D. Every block start in the stated chain satisfies
m>D^2/3, and its landing satisfies y>D^2/9. For L>=8, D>2L, so

~~~text
m*delta>D/3>2L/3,
log y>2L log 2-log 9>L/2.
~~~

Both conditions (3) hold at every block, independent of how unusually
small L*delta is. The inequalities at L=8 persist as L increases;
log 2>2/3 and log 3<11/10 suffice for the second. Thus (1) pays all
the consecutive descents in the stated L1410 family. This is a proved
repair of that obstruction, not an assertion about all possible lifts
of the block word.

It also pays L1411's cubic counterexample. There m>=D,
delta>1/(100L), and D>(200/3)L^2, so m*delta>2L/3.
The landing is greater than m/3 and L>=8, giving log y>L/2.

The elementary two-step family with a large landing valuation has zero
tax and is paid by monotonicity. The explicit test m=47, y=46 has
tax seven, paid already by the cubic part (certified by rational log
bounds). For the active upper starts m=2^K-5 at
K=6,8,16,32,64,128,256,512, the evidence replays the actual first
descent. All except K=8 satisfy (3); at K=8 the cubic part pays the
landing by a certified inequality. These tests include the active
K=32 example on which the run-end correction increases.

## Where extension to every prefix fails

There are two exact gaps in extending (4) to every finite landing:

- The word may be longer than 2 log y. Then H on the actual landing
  interval need not contain its length. The small start m=47 has length
  54, so this is not a universally valid auxiliary inequality.
- The positive additive term E may consume more than half the
  multiplier gap delta. At m=47, y=46 one has
  2 log(47/46)<54 log 2-34 log 3, so E>delta/2. At m=251
  (K=8 of the active family), the sufficient small-carry condition in
  (3) fails as well. Keeping the literal carry is essential.

The cubic term pays these finite examples; that fact does not repair
either missing uniform estimate. A general finite-landing inequality
for F remains open. More fundamentally, (2) concerns a descent that
already occurs. On a hypothetical orbit never below its original
integer, delta need never be positive and (4) supplies no estimate.
A proof of finite F(m) bounding all centered prefix counts would
therefore need an additional argument.

Two natural attempts to supply that argument by a one-step potential
can be refuted exactly. Let a=v_2(x+1), b=v_3(x+1),
u=(x+1)/(2^a*3^b), and R=3^a*(x+1)/2^a. Both u and R are invariant
on odd steps. Thus

~~~text
G_unit(x)=F(u(x))+a(x)/2,
G_run(x)=F(R(x)-1)+a(x)/2                              (5)
~~~

each drops by exactly 1/2 on an odd step, paying its centered count.
Their even carries cannot be discarded:

- On L1409's descents with endpoint valuations (2,0) and (0,0),
  y>m/3 and consequently u(y)=y+1>(m+1)/4=u(m).
  Since F is nondecreasing, G_unit(m)-G_unit(y)<=1, whereas the
  tax tends to infinity. This also excludes F(u)+g(a,b) for any
  nondecreasing F and arbitrary fixed finite-valued g: its endpoint
  difference is at most the constant g(2,0)-g(0,0). It does not exclude
  joint dependence on u,a,b such as (1), or nonmonotone unit formulas.
- For x=2^(j+1)-2 and y=x/2=2^j-1, j>=3, one has a(x)=0,
  a(y)=j, R(x)-1=x, and R(y)-1=3^j-1>x. Hence
  G_run(x)-G_run(y)<=-j/2. The even step has centered count -1/2,
  so no fixed allowance repairs this one-step drift rule.

These are tests of the specific lifts (5), not refutations of all
prefix potentials. The exact residue evidence checks the unit lift's
endpoint comparison at lengths 8,65,485 and the run lift's carries
at j=3,5,10,20,40,80. Both lifts fail in actual positive-integer
arithmetic, before any statistical or control-map inference.

The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/full_unit_transport|landing/prefix
analysis]] shows why this gap matters: an unrestricted landing payment
exists even without convergence, whereas a finite bound on every prefix
before first descent is equivalent to convergence. The repair above
does not bypass that distinction. The whole target still needs an
original-weight all-horizon bound or a genuine prefix estimate.

## Controls and integrality

Equation (2) uses the literal positive +1 term along one original
integer. Replacing it by -1 changes the sign of the additive logarithm;
replacing three by five changes the multiplier gaps. Neither change
turns (4) into an unconditional prefix estimate. In particular the
3x-1 cycle 5,7,10 has centered count t/6 at multiples of three,
exceeding any fixed F(5), while having no first descent to which (4)
could apply. The stopped 3x-1 and 5x+1 quadratic-energy controls
remain as stated on the linked full-unit page.

All conditional payments use the original start and actual landing.
They neither change annulus weights nor replace a possible least bad
positive integer with a sequence of finite lifts.

## Verification and next input

The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/arithmetic_profile/_index|exact
evidence]] checks the finite examples, the carry comparison and the
elementary constants of the canonical-family proof. L1411 has its own
exponent certificate. No independent verification is claimed.

The next missing input is a bound retaining the additive carry and the
actual small parity residue once the word outgrows its start's size, or
an all-prefix argument not requiring a completed first descent. No such
estimate is proved here. The profile construction supplies a concrete
test object for that input, rather than a proof of it.
