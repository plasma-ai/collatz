---
name: theory/g0_cycles/L2807_relaxed_return_cap/_proof
desc: "Literal 18-state return, complete zero-transient exclusion, decorated source recovery and a second period decrease."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2807_relaxed_return_cap/_proof

***

Put p=186793 and b=13p=2428309. The source word w=(1^12,2,3,7)
has K=15, A=24, D=b and C_w=14455403. Direct literal reconstruction gives
X_11=1457971559/b and X_12=2188171493/b=max(X). All 15 phases are distinct.

For q=14348907 and c=5127742, exact substitution gives

    s=(c*X_11+(q-c)*X_12)/q=92857/117,
    s -> 2903/39 -> 729/13 -> 275/13,
    transient exponents (5,2,3).

The tail, written in numerator coordinates over 13, is

    (275,419,635,959,1445,1087,1637,1231,1853,1393,
     131,203,311,473,179),
    exponents (1,1,1,1,2,1,2,1,2,5,1,1,1,3,1).

Every edge has forcing one and its displayed valuation. The 18 visited
values are distinct before the first repeat. Their maximum is at most
max(X), and the 15 target phases have maximum 1853/13<max(X). Thus the
same primitive period pays a strict decrease in the original maximum.

To check that no other multiplier-power mean lies on this target, test
each of its 15 phases Y and each of the 105 unordered source pairs:

    theta=(Y-X_j)/(X_i-X_j).

A strict mean exists exactly when 0<theta<1 and the reduced denominator
of theta is a power of three. None of the 1575 exact rational tests passes.
This is a test of all h, not a cutoff on h. A 15-cycle in a family with
at most 15 distinct visited states would require zero transient, so this
excludes that entire restricted family for this particular target.

The bounded inverse-cylinder check also exhausts depths one and two.
Starting from all target phases, inverse branches are (2^e*Y-1)/3 with
e>=1, stopping each branch when it exceeds max(X) and omitting previously
visited states. Successive new layers have 15,66,237,775 states. The first
three layers have no admitted weight; depth three has the displayed one.
These finite depths establish the stated first-success property only.

The transient carry is 233, giving

    s=(2^10*(275/13)-233)/27.

The source arc X_11 to X_12 has one odd step, one binary step and carry
one, so its decorated inverse is

    X_11=(28697814*s-9221165)/37918979,
    37918979=203p.

It recovers 1457971559/b and the entire retained primitive source word.
Scaling every row by b gives positive integer source and target phases
with native forcing b. This is not an ordinary integer source at unit
forcing, and arbitrary inverse decorations still require full admission.

There is also a second genuine descent from the intermediate cycle.
In native forcing 13 use phases 275 and 635 and the seed

    (275+2*635)/3=515 ->779 ->1175 ->1769 ->665,
    transient exponents (1,1,1,3),
    target (665,251,383,581,439), exponents (3,1,1,2,1).

All states are at most 1853 and the new primitive period is five. The
source arc has (k,a,C)=(2,2,5), and the inverse (12*515-130)/22=275
recovers its starting phase. Dividing by 13 gives unit-normalized rows;
multiplying the native rows by p keeps the original forcing b. The paid
ranks are (15,max(X)), (15,1853/13), (5,665/13).

**Current verification.** Author-recorded exact finite checks only. The
[[research/g0_cycles/nonaffine_words/literal_returns/word_inverse/evidence/_index|evidence
entry point]] reconstructs every row from the retained return-chain input,
checks the original ranks and decorated inverses, and reruns the finite
inverse layers. No ordinary uniform supplier follows from this witness.
