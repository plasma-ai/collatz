---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/selector_limits
desc: "Exact failures of local and unrestricted selectors, with the source-conditioned disjunctive repair."
tags: []
sources: []
created: 2026-10-27T20:45:00Z
updated: 2026-10-27T20:45:00Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/selector_limits

***

For gamma=(a,2,c), a,c>H, let T=a+c+2, X=2^T, D_0=X-27,
M=X^2+729 and P=9+7*2^a. With flags {0,3,5}, complete composition gives

    S_old=f(B+1)P/D_0,
    W_old=f(B-1)D_0(P-18)/M.

Let s=D_0/gcd(D_0,f(B+1)) and m=M/gcd(M,f(B-1)). They are coprime.
A replacement (a',b',c') with total T, c'>H, and sole flag {2} is
ordinary at the same f exactly when

    s*m divides 9+3*2^a'+2^(a'+b').

Its numerator must come from that word. For imbalance u=c-a>=0,
elimination gives s dividing 3*2^(u+2)-49 and m dividing
9*2^(2u+4)+2401, after removing harmless powers of two and three.
For u<0, clear the powers of two before the elimination. These exact
small-imbalance moduli suggest a selector, but no uniform admissible
rank-decreasing selector is proved for arbitrary a,c.

The sufficient maximum certificate a',b'>=3,c'>=H+3 is false as a
universal selector. At H=3, gamma=(4,2,8), f=399164607095, the residuals
are s=11,m=1. Every replacement meeting that certificate fails its sum
congruence. The actual replacement (1,6,7) is ordinary and lowers the full
maximum. Exact rank comparison can therefore repair a failed sufficient
exponent bound.

## A complete head changes the residual moduli

For gamma=head+(a,2,c), n=len(gamma), let R=R(head), E=sum(head),
and use old flags {n-3,2n-3,2n-1}. Then

    P=27R+2^E(9+7*2^a), V=14*2^(E+a)-P,
    S_old=f(B+1)P/(X-Y), W_old=f(B-1)(X-Y)V/(X^2+Y^2).

At H=3, head=(1), a=c=5, f=41874862475, the residuals are s=1,m=13.
The fixed triple (4,3,5), with sole flag {3}, has signed remainder 7 and
is not ordinary. The context-dependent triple (2,5,5) is ordinary and
reduces the full maximum from 48824738599 to 41271467975 at period 16.

The head=(2) examples instead have a shorter sum root. At H=3 the sum
residual is 959, which protects the interval (5,2) of total 7: its entire
unsigned range has width only 62. The sharp-width theorem forbids a change
of that single interval at fixed clock. It says nothing against longer or
separated compensation. In the H=6 and H=10 members, the true sum fold has
denominator 5 or 25, but the respective forcings have smaller fixed cycles
f/29=1099511634337 (exponent 5) and f/5=9439544818969419107 (exponent 3).
Those two changed-forcing controls fail the difference gcd guard.

## The universal selector needs the fold alternative

L2369 gives a primitive length-four sum root at H=3 and total 16 whose
complete same-height, same-total two-copy replacement class has no lower
rank at fixed f. Exactly 4936 word/flag choices are checked; eight are
ordinary. The actual source folds to a period-four ordinary sum cycle.
Thus primitivity alone does not repair the unconditional selector, but the
counterexample does not refute the sum-fold-or-compensate disjunction.

The nonfolding mixed context has both residuals active and a successful
compensation. These two tests retain a live disjunction. Its existence
on arbitrary actual-height sources is still unknown. A replacement
may have to change a large enough part of the original word; the width
condition rules out only precisely stated short-interval versions.
