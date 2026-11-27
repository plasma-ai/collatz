---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/even_budget_grammar
title: "Complete inverse minima and the strict-improvement gap"
desc: "Safe inverse pruning and a complete weighted rank grammar retain every positive candidate but leave pointwise strict improvement equivalent to Collatz."
tags: []
sources: []
created: 2026-10-27T03:40:00Z
updated: 2026-10-27T09:12:49Z
---

# Complete inverse minima and the strict-improvement gap

***

The target is termination of every positive integer under
T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n. The frame is positive
source elimination by literal incoming words and proper canonical rank.
The complete finite constructions below are author-recorded. The
pointwise supplier is open and equivalent to the target; no keystone
or independent standing is claimed.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/inverse_word_selection|clock-and-valuation envelope]]
retains normalization and comparisons at fixed total and odd counts.
An even-letter budget allows arbitrary odd work, then canonically
compresses that work without discarding the interrupted branches.

## Whole argument and the exact open link

For a positive odd n define kappa(a)=2^v3(a)*a/3^v3(a) and
rho(n)=kappa(n+1); extend rho through the odd part for even n.
The rank set S consists of positive even integers prime to3. A rank
R=2^i*w has canonical head R-1 and odd fiber

    h_j=2^(i-j)*3^j*w-1,  0<=j<i,  gcd(w,6)=1.

All these heads lie on the same initial odd run, ending at 3^i*w-1.
This is the faithful positive quotient of
[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150]].
The rank is proper on its fibers, not on all even multiples regarded
as separate integers.

1. [GAP 1 closed at author standing.] Strong induction on the integer
   rank reduces termination to a literal merger from each canonical
   original R0-1>1 into a smaller canonical rank, or an ordinary forward
   rank payment. A smaller co-orbiting head terminates by induction and
   forces the original to terminate. The base is rank2. This direct
   consumer needs no uniform bound on total correction cost.
2. [GAP 2 false at the stated scopes.] Greedy saturation, its fixed
   last-two-position repair, and the two restricted sibling constructors
   fail. Their exact counterexamples below do not exclude full incoming
   search or changing the actual meeting.
3. [GAP 3a closed.] The full positive inverse minimum F_d is finite when
   nonempty and has an exact recurrence. Adaptive shadow pruning
   preserves that minimum. At complete return meetings, the rank
   grammar M_d gives exactly the same answer with finite branching and
   edge costs1 and2.
4. [GAP 3b open, equivalent to C.] Fix the ORIGINAL R0 throughout.
   For A_k=P^k(R0), D_k=sum_(j<k)c(A_j), prove that some finite k,b>=0
   satisfies M_(D_k+b)(A_k)<R0. The minima persist and do not increase;
   the missing step is forced strict improvement. Termination would
   give A_k=2, so the converse is immediate. The acting tool on this
   equivalent statement is the complete weighted descendant envelope,
   preserving compatible paths and the unchanged threshold.
5. [GAP 4 open through GAP 3b.] The analytic source argument has the
   same remaining obligation. The exact finite-stage interfaces in
   [[theory/models_computation/source_elimination/L5250_finite_source_stages/_index|L5250]]
   and [[theory/models_computation/source_elimination/L5486_finite_clock_stages/_index|L5486]]
   permit source reassignment. The occupation consumer is
   norm_1(sum_(j<N)L^j a)/N <= norm_1(b_J)+2 norm_1(H_J)/N.
   It implies vanishing occupation only after original residual
   extinction. Neither the finite grammar nor summability proves that
   extinction.

## Full minima, failed saturation, and the safe cutoff

Let inverse E(z)=2z and inverse O(z)=(2z-1)/3, legal for z=2 mod3.
F_d(z) is the least h+1 among positive odd incoming heads with at most
d inverse E letters; an empty minimum is infinity. With v=v3(z+1),
q_j=2^j(z+1)/3^j-1 and B(z)=min{q_j+1:q_j odd},

    F_0(z)=B(z),
    F_d(z)=min(B(z), min_(0<=j<=v) F_(d-1)(2q_j)).

[[theory/models_computation/source_elimination/L5268_complete_even_budget_minimum/_index|L5268 proves finiteness, canonical attainment and this recurrence]].
It also gives the complete one-doubling formula. For canonical odd q>1,
its new term improves q+1 exactly when q=4 mod9. This guard is not
proved to be hit by every unresolved original.

Keeping only j=v before E is false even with unlimited allowance.
For every u>=0,

    n=111+26244u, z=T(n)=167+39366u, h=103+24576u.

The inverse word EEOEOOOOEOOO sends z to h, with four E and eight O,
and h+1<n+1 while rho(z)=n+1. Greedy saturation enters n, a multiple
of3 whose every inverse doubling has no odd inverse, so its minimum
stays n+1 at every budget. At z=167 no paying word with a single
uninterrupted E block exists at any clocks. The fixed last-two-position
rule also fails: at z=59273317,d=8 it gives59273318 while F gives15400960.
[[theory/models_computation/source_elimination/L5269_saturation_selector_failures/_index|L5269 retains the affine proof and the complete finite exclusions]].

The valid cutoff compares whole branches. At shifted reserve a=3^m*u,
interrupting with E gives an exact shadow b, starting at1 and changing
by b->2b+1 or b->2b/3. Before and through the m-th odd inverse,

    a_w=2^(e+k)*3^(m-k)*u-b>2^m*u,  k<=m.

Actual integrality makes the shadow integral through that cut. A winner
must cross it. If H(d) is the maximum legal shadow odd count from1
using at most d-1 shadow doublings, then m>H(d) safely discards the
whole branch. Thus retain j>=max(0,v-H(d)) in the recurrence.
[[theory/models_computation/source_elimination/L5270_adaptive_shadow_pruning/_index|L5270 proves this comparison and the exact H recurrence]].
For d=1,...,16,

    H(d)=0,1,1,1,2,2,3,4,5,6,9,9,12,13,13,14.

H is unbounded: k=2*3^(m-1) shadow doublings including the initial one
can create 2^k-1, of ternary valuation m. The cutoff is exact for
shadow feasibility, not asserted optimal among all retained comparisons.
The shadow, after x=b+1, is the native inverse 3x-1 system. Its validity
as a finite comparison cannot supply a 3x+1 cycle exclusion.

## What transport preserves and what it does not force

[[theory/models_computation/source_elimination/L5271_actual_minimum_transport/_index|L5271 proves the actual new-branch identities]].
For an odd forward edge x->y,

    F_d(y)=min(F_d(x),F_(d-1)(3x+1)), d>=1.

At d=1 the second term is infinity; at d>=2 it is F_(d-2)(6x+2).
Thus F_0 and F_1 are invariant through odd edges. For an even edge x=2y,

    F_(d+1)(y)=min(F_d(x), y+1 if y odd,
                  F_(d+1)((x-1)/3) if y=2 mod3).

Absent terms are infinity. These formulas propagate candidates and
nonpayment constraints, not a contradiction to persistent equality.
For n=2^N-1, bounded-budget minima stabilize along the initial odd run
once its length exceeds H(d). The stabilized value may already pay.
At n=3 the minimum is4 at meetings3,5,8,4 for every sufficient budget;
ordinary rank already pays at8, and inverse minimum pays only later at2.
An early incoming payment must not be made a necessary endpoint.

At the first reserve crossing the shifted state is
A=2^(e+m)*u-b. A subsequent odd tail of length s is legal exactly when
3^s divides A, and pays the unchanged original exactly when

    2^s*A < 3^s*R0.

The separate divisibility of leading term and shadow no longer holds
after the cut. If b is a ternary unit, the guard specifies a residue
of u modulo3^s. Choosing representatives constructs families but does
not make the unchanged original enter that guard. For example u=61 mod81
gives a legal E^2 O^5 word from z=3u-1 with final shifted value
32(4u-1)/81<2u. Other winners need further separated E blocks. The
cross-meeting complement remains open.

## Complete sibling graph and exact finite grammar

The deterministic Phi uses A(R)=4R-2 for R=1 mod3 and
B(R)=kappa(2R-1) for R=2 mod3. It is injective, with infinitely many
roots including48j+4. Adding canonical siblings
Sigma(R)=kappa(4R-2) still leaves indegree at most one and roots22 mod24.
Disjoint reachable sets have distinct attained minima, so neither
constructor can descend from every rank outside a finite base.
[[theory/models_computation/source_elimination/L5272_restricted_sibling_roots/_index|L5272 proves both graph obstructions]].

The sibling V(h)=4h+1 satisfies T^3(V(h))=T(h). Applying it to every
head h_j in a fiber fills every missing root. The resulting unique
parent at Q=2^i*w is

    P(Q)=(3^i*w+1)/2,        if 3^i*w=3 mod4;
    P(Q)=(3^(i-1)*w+1)/2,    if i>=2 and 3^i*w=1 mod4;
    P(Q)=kappa((Q+2)/4),     if i=1 and w=3 mod4.

Its costs c(Q) are1 in the first case and2 otherwise. The bijection
Psi(Q)=3^i*w-1 conjugates P to the first positive-time return of T
to integers2 mod6, proved in
[[theory/models_computation/source_elimination/L5273_fiber_parent_first_return/_index|L5273]].
Its inverse kappa(y+1) is not rho(y), which first takes the odd part.
This is a structural equivalence to Collatz, not a weaker termination
problem or an unconditional finite stopping-clock measure.

Let Child(R) contain (B(R),1) where defined and

    (kappa(2^(i-j+2)*3^j*w-2),2), 0<=j<i.

Then

    M_d(R)=min(R, min_(Q,c in Child(R),c<=d) M_(d-c)(Q))
          =F_d(Psi(R)).

[[theory/models_computation/source_elimination/L5274_complete_rank_minimum_grammar/_index|L5274 proves completeness and exact cost preservation]].
Every candidate's first even endpoint is its Psi image, and every
later such meeting is a parent step. The finite recursion therefore
preserves arbitrary odd work and all separated doubling blocks.
The path104->176->446->112 in the parent direction has costs1,1,2 and
gives M_4(112)=104. The intermediate ranks exceed the original112;
pruning such an excursion merely for overshooting R0 is unsound.

## Exact limits of the remaining descent strategies

[[theory/models_computation/source_elimination/L5275_parent_descent_barriers/_index|L5275 excludes two proposed closures]].
For every fixed k, powers2^i with sufficiently large i=1 mod4^(k-1)
(odd i for k=1) satisfy

    P^j(2^i)=2+3^j*(3^(i-1)-1)/2^(2j-1)>2^i, 1<=j<=k.

No fixed parent horizon suffices. No proper monomial height
H(2^i*w)=a^i*w^beta, a>1,beta>0, decreases on every edge either:
the power-of-two family requires a>=3^beta, while the exact recharge
R=2*(2^(k+1)-1)/3 -> 2^k, k=6t+1, requires a<=2^beta.
At least one expansion ratio is unbounded; a bounded multiplicative
residue correction does not repair it. More general coupled heights
and comparisons of entire descendant envelopes are not excluded.

The post-mortem is precise. Restricted saturation loses genuine incoming
branches; full fiber information repairs completeness. The repaired
parent is an actual return map, so its convergence remains the target.
Fixed lookahead and separable heights fail because binary valuation
can be traded for a large odd unit and then recharged. The complete
weighted descendant envelope is available for a comparison at common
ancestors, but no argument forces strict improvement for every unchanged
original. More finite tables or a conditional remaining stopping clock
do not close that link.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_source_words|guarded source-word argument]]
acts on that complete envelope. It retains whole-subtree failures at
304 and 11548, unbounded inverse-only minima and positive-reference
lower bounds. Equal-constant word rescheduling, reserve-overflow cuts
and changed-unit endpoint matching supply conditional upper certificates.
The length-28 family pays one quarter of the original above twelve
actual ancestors that all exceed it. A finite-clock closure is false;
forcing the variable-length construction to pay every unchanged original
remains the same open strict-improvement link.

## Controls, integrality and reproducibility

The finite sets, well-ordered minima, exact valuations and literal guards
are those of positive integers. The original rank R0 never changes when
meetings or candidates change. Rational or adic paths, families of
different starting integers and densities do not satisfy that quantifier.

Native 3x-1 has the return10->5->7->10, and native 5x+1 has the return
208->104->52->26->13->33->83->208. Their positive return clocks do not
exclude these cycles. Both also give persistent raw odd-head minima6
from5, with lower heads1 and3 in a disjoint component. The specific
3x+1 sibling equation with4h+1 fails for both controls already at h=5.
The new finite comparisons use the coefficient3 and constant+1 exactly;
the unproved improvement statement is not inferred from generic
positivity, finite branching or clocks.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_minima/_index|reproducible evidence]]
retains every required exact input and distinguishes finite checks from
the written infinite arguments. The claims remain author-recorded tier0.
