---
name: research/spine_potential/reachable_pair_potential/boundary_counts/returns
desc: "Complete return graphs and maximal-run arithmetic retain a rate-free trace certificate; charging changes of word for a fixed original source remains open."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T23:04:13Z
---

# research/spine_potential/reachable_pair_potential/boundary_counts/returns

[[research/spine_potential/reachable_pair_potential/boundary_counts/_index|..]]

[[research/spine_potential/reachable_pair_potential/boundary_counts/returns/evidence/_index|evidence/]]: Recomputable exact return prices, buffered record cuts, original-source residuals and large-integer mixed-word counterexamples.

***

## Exact consumer and remaining link

The target is boundedness of every positive integer shortcut orbit.
[[theory/models_computation/pair_trace/L7847_complete_return_trace_certificate/_index|L7847 gives the exact finite return certificate]]:
start with the first-exit forest on [1,N], inspect each root for a finite H,
and retain its full return path and next component. Unresolved rows have
price one, certified bounded components price zero, and known transfers
multiply by their exact normalized trace ratios. No original source is
reborn at a reentry. All source weights and both affine coordinates remain.

With tau_y the first visit to the root p of y, the envelope is

    R_(N,H)=1/N+sum_p h_p sum_(y assigned to p)(c_tau_y(y)/p)^2.

It bounds the surviving original trace. If P bounds all certified paths
and cycles, M=ceil((3P+1)/2) gives D_M<=R_(N,H) for the complete paid
optimum. The buffer is needed because D charges the last interior record,
not the exit predecessor. No prescribed excursion rate or logarithmic
inspection horizon is imposed.

**[GAP RETURN]** Prove inf_(N,H) R_(N,H)=0 by arithmetic of the exact
reachable states. This is equivalent to L529 at L7552's retained scope.
It is not proved by return frequencies, small finite residuals, or the
existence of finite certificates. The open link is control of the residual
of fixed original cohorts after all certified transfers.

## Finite failure and repair

At N=32 the actual source 27 follows 27,41,62,31 and returns to a different
open root. Its coordinates are (A,B,Q)=(9,5,8), its remaining normalized
trace is 81/61504, and its relative multiplier is 59049/61504. It exits
again. Treating the first reentry as absorption drops this positive term.

The rational return graph instead composes every known edge. At N=32,
its original-cohort charges for H=2,4,16,64 are respectively

    57038869/5929616016, 311189/32535616, 145/61504, 0,

with a separate tail bound 1/32 in each case. The source-27 term is still
81/61504 at H=4 and H=16. The independently computed buffered boundaries
for these four tests are 67,94,121,6925.

Complete step-return scans give:

| N | Original sources in open components | Maximum first reentry time | Maximum known root-chain length | Sources still open after their first return |
| --- | --- | --- | --- | --- |
| 32 | 8 | 56 | 3 | 3 |
| 4096 | 2496 | 51 | 11 | 1032 |
| 1048576 | 423768 | 183 | 19 | 240772 |

At N=2^20 and H=2,16,64,128,256, composing every certified return leaves
283429,43609,1423,55,0 unresolved original labels, respectively. These
are finite counts, not uniform return estimates. Exact prefix fractions
are retained separately from optional floating full-weight diagnostics.

## Maximal runs and arithmetic budgets

[[theory/models_computation/pair_trace/L7848_maximal_run_arithmetic_limits/_index|L7848 compresses an unrestricted odd run and its halving run exactly]].
It retains the actual integer endpoint and affine coefficients. A finite
macro cutoff J leaves the other rows unknown. The counts after composing
all certified transfers are:

| N | First-exit roots | Largest tested return-block count | Unresolved at J=1 | J=4 | J=16 | J=32 | J=64 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 32 | 5 | 14 | 2 | 2 | 0 | 0 | 0 |
| 4096 | 683 | 14 | 523 | 120 | 0 | 0 | 0 |
| 65536 | 10923 | 29 | 8783 | 2574 | 26 | 0 | 0 |
| 1048576 | 174763 | 44 | 144298 | 35903 | 954 | 39 | 0 |

For N=32 and J<=8, unresolved original mass is exactly
1/27^2+1/31^2=1690/700569. At N>=4096 in this table, the original prefix
<=128 is certified bounded already at J=1. These are undiscounted source
weights, hence conservative trace bounds, not the priced trace above.

No fixed J can settle every first return. With W=110, choose
9^r*b=2^h+5 and p=8^r*b-5. This convergent source needs exactly r maximal
blocks to return to [1,p], with relative trace loss less than 10/p.
For a fixed p, however, W repetition forces 8^r to divide p+5. The
positive original integer has finite fixed-word divisibility fuel.

A mixed-word repair using E=10 descends for E W^s between E inputs when
s<=2. It fails at E W^3: 36857 reaches 39361 and eventually 1. A second
repair, F(p)=v_2(p+1)+v_2(p+5), fails because E sends 2^(h+2)-7 to
3*2^h-5, replenishing F from 2 to h+2 while contracting height by a ratio
tending to 3/4. These reject specified local budgets, not every nonlocal
source-conditioned potential.

For the word V=E W^3, repeating V r times requires
2^(11*r) to divide 139*p+5069. At a state p=(A*n+B)/Q reached from one
fixed original n, the available fuel is exactly

    v_2(139*(A*n+B)+5069*Q)-v_2(Q).

**Next arithmetic test.** Retain this original-label expression when
eliminating repeated subwords, and try to charge changes of word using
the coupled merger intervals and both affine coordinates. The local
height and valuation budgets already fail. No summable charge for the
changing expression is currently known; discarding n or resetting the
source would invalidate the proposed repair.

## Controls and relation to the counting routes

The minus cycle 5,7,10 has clock 9/8, so the positive-carry trace domination
does not transfer. The five cycle 1,3,8,4,2 has clock 25/32 and is
preserved; its squared diagonal is 3/2. The five-map step inspection at
N=256 leaves 18 first-return rows and 65 root chains unresolved; no
five-map divergence is inferred. The growing map U(x)=2x+1 has surviving
normalized trace zeta(2)-1 and no returns, defeating strict-loss-only
closures.

The [[research/spine_potential/reachable_pair_potential/boundary_counts/consumer_scope|counting scope account]] keeps both the
qualified confined-bank route and the separate unconfined incidence
route open. [[theory/models_computation/pair_trace/L7849_rate_free_finite_source_escape/_index|L7849 shows that finite-level consumers can be qualitative]];
it refutes a structural inference from finite observations to a mandatory
polynomial excursion bound. No universal prohibition on exact arithmetic
or stopped joint-law estimates is established.

The [[research/spine_potential/reachable_pair_potential/boundary_counts/returns/evidence/_index|reproduction page]] states full finite coverage.
All arguments here have author standing. No decay theorem or target proof
is claimed.
