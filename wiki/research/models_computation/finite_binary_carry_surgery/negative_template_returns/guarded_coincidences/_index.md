---
name: research/models_computation/finite_binary_carry_surgery/negative_template_returns/guarded_coincidences
desc: "Native negative-template coincidences give a complete changed-clock control and literal unit guards; universal source occurrence and cyclic attachment remain open."
tags: []
sources: []
created: 2026-10-28T10:35:19Z
updated: 2026-10-28T12:34:11Z
---

# research/models_computation/finite_binary_carry_surgery/negative_template_returns/guarded_coincidences

[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/guarded_coincidences/boundary_coverage|boundary_coverage]]: Permitted endpoint charts need not extend to intermediate source rows, even with a full native affine transport or a closed offset control.

[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/guarded_coincidences/evidence/_index|evidence/]]: Self-contained exact checks of source means, bounded native controls, changed-clock certificates, denominator completions and literal unit coincidence guards.

[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/guarded_coincidences/source_arithmetic|source_arithmetic]]: Fixed-schedule covariance, exact residual denominators, capped offset controls and finite-window thresholds delimit what source arithmetic still has to supply.

***

## Target and current argument

The target is that every positive ordinary integer shortcut unit cycle is
terminal. Suppose a nonterminal source X of least whole maximum M exists.
Every guard and chart below uses actual rows of this one source, with
literal offset +1 and physical parity. Its minimum is at least 3 and its
excess 2K-N is positive.

The fixed positive phase-mean construction has a precise limit:
[[theory/models_computation/L8436_positive_phase_mean_saturation/_index|unrestricted weights represent every interior integer]],
and allowing arbitrary merged returns merely characterizes smaller
already-existing cycles of the same odd-step ratio. The
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/guarded_coincidences/source_arithmetic|source arithmetic analysis]]
retains the exact denominator, finite-window and offset controls behind
this obstruction. It does not exclude changed clocks or source-dependent
template switches.

Use charts F_(a,rho)(x)=-a+rho*(x+a), with -a a native phase of the
negative cycles through -1, -5 or -17. Transport by full affine identities,
and change charts only where two formulas give the same ordinary output
at the same actual source row. A switch changes neither row nor clock;
its arithmetic guard can change the total type of a subsequent closed
schedule.

1. The native source and output paths and both affine coefficients must be
   supplied. The [[theory/models_computation/L8437_guarded_coincidence_clock_balance/_index|clock ledger]]
   permits changed total type. Separate input/output anchors are also allowed
   in the bounds below; every switch still occurs at the same original row.
2. Classify a smaller closed output as terminal, equal-ratio nonterminal,
   or different-ratio nonterminal. **[GAP H]** In the equal-ratio case,
   [[theory/models_computation/L8440_equal_ratio_chart_return_selection/_index|one periodic chart seed supplies all affine attachment]].
   Its original-unit occurrence is open; merely entering a cycle is insufficient.
3. **[GAP C]** A different-ratio nonterminal output requires productive
   content circulation, native guards, compatible transports and every height
   cap. [[theory/models_computation/L8438_content_cycle_switch_rigidity/_index|Distinct-content rigidity]] bounds that circulation;
   repetitions cannot repair a palette that is too small. It supplies no guard.
4. **[GAP L]** A terminal output obeys the
   [[theory/models_computation/L8439_terminal_boundary_excess_budget/_index|weighted boundary excess budget]]. Conditional on every
   positive integer below 2^71 reaching 1, terminal output is excluded for
   M<=2^8933 in the declared classes. Above that range faithful recovery
   remains open. The [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/guarded_coincidences/boundary_coverage|false intermediate-row propagation premise]] is not used.
5. **[GAP 1]** The independent first-crossing/source-language supplier also
   remains open. A complete smaller nonterminal ordinary unit output would
   contradict the chosen least maximum; no universal supplier is proved.

The combined supplier at the least-maximum source is target-equivalent by
minimality and vacuity. No assertion of a strictly weaker keystone is made,
and no frame-wide impossibility follows from a fixed-schedule covariance
law. All retained results are author-recorded; L526 remains open.

## Exact finite chart graph

The negative phase catalogue, in absolute values, is

    1,5,7,10,17,25,37,55,82,41,61,91,136,68,34.

For an actual source cycle X of type (N,K) and a native candidate output
Y of type (P,H), a state is (i,j,a,rho), where

    v=-qa,             rho=(Y_j-v)/(X_i-v).

Two states with the same i,j can switch at their actual common point.
A transport edge must satisfy the full affine identity. For unequal
odd-step ratios, all nonnegative clocks can be checked without a horizon
cutoff. Write n0,m0 for the least source/output phase advances, k0,h0
for their odd counts, and rho_new/rho_old=2^u*3^v. Extra complete windings
r,s must satisfy

    N*r-P*s = u-n0+m0,
    -K*r+H*s = v-h0+k0.

The determinant NH-PK is nonzero. The unique rational solution is tested
for nonnegative integrality. Both affine coefficients are then checked.
Zero clocks on one side are allowed; both clocks zero is a point switch.
Directed reachability tracks two flags, positive input and positive
output clocks, so a switch-only loop cannot be mistaken for a cyclic
construction. This exact criterion concerns only the finite specified
phase and slope catalogue.

The checks use smooth slopes, and separately slopes whose prime-to-six
numerator content divides |2^N-3^K| and whose prime-to-six denominator is
one. All smaller native cycles below the cap are found by the complete
bounded native graph, including multiples of q. At q=5 the output through
19 has a complete certificate. At q=71,149,1753 no closed construction
is found in these two catalogue classes with unequal odd-step ratios.
Equal-ratio candidates instead use the one-block equivalence of L8440.

## A selector taking only the source as input

Let core_6(n) be n with all factors of 2 and 3 removed. At an actual
source row x and negative phase v, all integral outputs of a smooth
positive chart below M are exactly

    z=v+core_6(x-v)*2^u*3^t,
    u,t>=0,                  0<z<M.

Indeed (z-v)/(x-v) is smooth exactly when the two positive integers
have the same core. The height cap makes the set finite, including
every allowed exponent. The algorithm enumerates these seeds, follows
their literal native futures to cap exit or repetition, and applies
the graph test to the cycles it discovers. No output cycle is supplied
as a premise. It may fail and is not a universal selector theorem.

| Source q | Source minimum | Source maximum | Chart states | Distinct seeds | Closed certificate |
| --- | ---: | ---: | ---: | ---: | --- |
| 5 | 187 | 4162 | 4487 | 1913 | output minimum 19, maximum 76 |
| 71 | 3985 | 52174 | 4110 | 2776 | none |
| 149 | 667 | 11596 | 3527 | 1753 | none |
| 1753 | 6431 | 25868 | 735 | 196 | none |

All counts include only the stated smooth catalogue. The seeds are a
proper subset of the positive integers below each cap in these tests.
This finite observation does not prove universal sparseness or coverage.

## Repairs and their exact failure points

A determinant-prime mean y=S/p can be completed using a native negative
phase v and a total weight C supported on 2 and 3:

    z = [S+(C-p)v]/C = v+(p/C)*(y-v).

Here S is a weighted sum of actual original source rows of total weight
p. Positivity of all weights and contraction require
p<C<(S-pv)/(-v), and integrality requires (S-pv)/C to be an integer.
Rational smooth C are allowed after a common smooth scaling makes all
weights integral. The complete integral contracting completion set is

    z=v+core_6(S-pv)*2^u*3^t,       u,t>=0,   0<z<S/p.

This formula describes exactly the completions with p/rho smooth, where
rho=(z-v)/(S/p-v); no independent source lift is used.

For the q=1753 source through 6431, S=3X_0+2X_11=40319. The choice
v=-5q, C=8 yields

    (3X_0+2X_11+3*(-5q))/8 = q.

The denominator five is paid, but the output is terminal. All five
contracting completions in the 15-phase catalogue have bounded native
futures entering (q,2q). The literal unit-prefix version is
(3*3+2*5-3)/8=2, using the actual consecutive rows 3,5.
Neither is a counterexample to a cycle-conditioned unit recovery
theorem; both defeat automatic nonterminality from local completion.

Point coincidences repair the fixed-ratio restriction: the complete
q=5 construction changes total type (27,17) to (30,18), retains the
original offset and has maximum 76<4162. Its switch costs one unit
of excess, taking 7 to 6. The graph restricted to nonnegative credit
at every switch has no complete certificate for any of the four
named sources. This refutes completeness of that greedy restriction
on this catalogue, not the cumulative positive-excess strategy.

## Unit occurrence test and the remaining construction

For fixed distinct centers -a,-b, positive integers x>z admit two
smooth charts exactly when

    core_6(x+a)=core_6(z+a),       core_6(x+b)=core_6(z+b).

The complete first test 1<=x<=50000 over the 105 center pairs finds
5563 coincidences, of which 5379 have z>=3 and 2674 also have x>=1000.
Counts refer to center-pair occurrences, not distinct source values.
The original row 4079 supplies the exact outputs 169 and 127 retained
in L8437. The actual unit paths from 4079,169,127 reach 1 in 44,33,31 steps; these literal guards cannot occur on a nonterminal unit cycle. They remain local calculus tests, not a universal occurrence theorem.

For the second center pair set rho=3^a/2^h, sigma=1/3^b,
k=a+b, a>=0, b>=1, and D=2^h-3^k>0. Its coincidence guard is

    x+17 = 8*2^h*(3^b-1)/D.

Because gcd(D,6)=1, this is integral exactly when D divides 3^b-1.
Then z+17=8*3^a*(3^b-1)/D is integral too. Since b<=k, divisibility
forces 3^k<2^h<2*3^k, leaving only h=ceil(log_2(3^k)).
The complete test k<=400 yields only the positive pair
(k,h,a,b,x,z)=(5,8,2,3,4079,127). No assertion is made for larger k.

A primitive offset-q source with q>1 cannot have any row divisible by
q: forward native iteration would make every cyclic row divisible by
q. Thus integer normalized coincidence guards can exclude these
primitive offset controls. Their occurrence on arbitrary ordinary
unit cycles is the missing additional premise.

The next construction is a source-conditioned scheduler combining
these original-unit guards, exact transport attachments and a
cumulative excess budget. It must force a closed walk, not just a
paid seed or a local equality. The existing source-only selector and
unit guards pass their first tests, so this direction is not refuted
by the fixed-weight saturation theorem or the offset controls.

The [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/guarded_coincidences/evidence/_index|re-runnable evidence]]
retains every input and checks the full scopes above.
