---
name: research/models_computation/recursive_source_guards/_carry_selection
desc: "Same-original carry comparisons, deep binary witnesses, finite dominance pruning and failures of proposed global coverage shortcuts."
tags: []
sources: []
created: 2026-10-26T23:20:00Z
updated: 2026-10-26T23:20:00Z
---

# research/models_computation/recursive_source_guards/_carry_selection

***

For a literal merger T_w(n)=T_u(m), write T_v(x)=d_v x+s_v and put

    m=delta n+beta,       delta=d_w/d_u,
    beta=(s_w-s_u)/d_u.

The conditions delta<1 and s_u>=s_w imply 0<m<n. Call this a
carry-dominant certificate. Positive beta can also pay, but requires the
actual threshold n>beta/(1-delta) and an independent canonical-rank test
unless n is the least representative of its quotient fiber. The
[critical-state compiler](_defect_recursion.md) retains those conditions.

[[theory/models_computation/source_elimination/L5485_binary_carry_coverage/_index|L5485 proves that binary carry-dominant coverage is equivalent to termination]].
The binary condition #O(u)<=#O(w) makes the entire binary lift literal
without an extra ternary subdivision. The constructive direction starts
from a terminating orbit, so it does not supply all-source coverage.

## Same-original witnesses

The following certificates are replayed in
[[theory/models_computation/source_elimination/L5485_binary_carry_coverage/evidence/_index|the retained exact evidence]].
The table states the displayed clock, not an optimality claim, except for
the separately exhausted n=27 case.

| Original n | Companion m | Clocks t/r | Odd counts q/k | Meeting | First forward rank decrease |
| --- | --- | --- | --- | --- | --- |
| 27 | 7 | 64/5 | 40/4 | 20 | 57 |
| 21351 | 9883 | 64/9 | 41/7 | 42221 | 65 |
| 41919 | 25179 | 26/11 | 17/8 | 80669 | 27 |
| 42111 | 29979 | 21/11 | 15/9 | 288137 | 33 |
| 866751 | 365659 | 28/22 | 19/16 | 3752831 | 62 |

For n=41919 the complete words and family are

    w=OOOOOOEOOEOOOOEOEOEOEEOOEE,       u=OOEOOOEOOEO,
    delta=19683/32768,                 beta=-26205/32768,
    N=41919+2^26 C,                    M=25179+2^11*3^9 C, C>=0.

The unchanged C=0 source is certified at clock 26, beyond its 16-bit
length and before forward rank decrease at 27. Its companion is a distinct
positive integer; choosing an integer coordinate at the meeting does not
remove this information. No uniform delay of forward descent over every
C is claimed. The n=866751 certificate has delta=27/64, beta=-101/64,
at clock 28 versus first rank decrease 62.

At n=27 no binary carry-dominant certificate occurs before clock 64,
whereas ordinary value descent occurs at 59 and rank descent at 57.
The complete absence test is finite: binary eligibility gives r<t, and
every possible companion lies in 1..26. Enumerating their literal paths
through clock 63, including loops, decides every earlier meeting. This
refutes universal early coverage, not eventual coverage.

## Finite dominance pruning

At a meeting y an actual incoming path from m has multiplier d=3^k/2^r
and product P=d m. Entry A dominates B if m_A<=m_B, d_A>=d_B and
P_A<=P_B; for binary queries also require k_A<=k_B. A common forward
suffix multiplies d and P by the same positive factor and adds the same
odd count to k. All comparisons persist.

A query from n at time t is served exactly when m<n, d>d_w and
P<=d_w n, with k<=q for binary queries. The product inequality is
beta=m-(d_w/d)n<=0. Thus a dominator serves every query served by B,
including after any common suffix. This is not a cylinder-mass estimate.

Process a finite set of possible companions in increasing order and
discard a path's remaining tail only when an earlier smaller source
dominates it. Transitivity and finite induction justify every discard.
Handle the literal 1,2 cycle with its possible loop counts; reaching it
does not make every incoming multiplier interchangeable. A cap exhaustion
or another repeated positive cycle is unresolved, never an absence answer.
This compression proves neither all-source coverage nor completion for
arbitrarily large source bounds.

## False global shortcuts

Finite binary expansion of n does not truncate the normalized carry. If
odd letters occupy zero-based positions i_1,...,i_q, then

    R_t=s_w/d_w=sum_(1<=j<=q) 2^i_j/3^j,
    n+R_t=2^t T^t(n)/3^q.

The latter expression tends to zero 2-adically, but each new odd letter
adds a nonzero term. Already n=2 has odd positions 1,3,5,..., beyond
its binary length. No positive path can eventually be all even. The
proposed finite carry-tail argument therefore fails.

Many residual cylinders at every depth need not leave a positive integer.
Require binary digits at positions 9,19,29,... to be one. Exactly 2^(9h)
cylinders survive at depth 10h, but every nonnegative integer eventually
has zero digits and is excluded. Negative integers such as -5 and -17
survive. Its complement is an increasing union of finite cylinder
collections covering all positive integers, with no finite collection
doing so. This is a logical countermodel to a counting inference, not a
Collatz orbit. Neither those counts nor sign covariance excludes all
source-dependent recursive selectors.

## Remaining recursive complement

At consecutive OOE/OOOE block boundaries M=(n+5)/4 is integral.
Requiring another block beginning OO gives

    OOE:   M -> 9M/8,             guard M=0 mod8,
    OOOE:  M -> 9(3M-1)/16,       guard M=11 mod16.

The first raises v3(M) by two; the second resets it to two. Neither
M nor its ternary valuation decreases. The inverse affine maps 8M/9
and 16M/27+1/3 preserve [0,9/11], but that real interval cannot
exclude an unbounded positive forward orbit. A positive integer following
these blocks forever is neither produced nor excluded here.

[[theory/models_computation/source_elimination/L5484_separated_even_reserve/_index|L5484 proves the inverse barrier inside the larger separated-even grammar]].
Broader greedy optimality is false: a no-EE word with EOE admits a
companion (3n+11)/4 although every forward prefix expands. The one-EOE
seed and its conditional tail compiler give a valid exit from the barrier.
The next construction carries (h,c,phase), the original rank threshold
and the same original's binary and ternary guards through changing EOE
or EE heads. A local decrease of H is not global across head changes.

[[theory/models_computation/source_elimination/L5486_finite_clock_stages/_index|Finite clock caps give summable stages]],
leaving fixed-original exhaustion as the global gap. For arbitrary odd
3|n, its original quotient weight is 2^v2(n+1)/(n+1)^2; the packet
class n=3 mod8 has weight 4/(n+1)^2. That same atom moves to the
companion, never the profile evaluated there. The exact +1 carry, inverse
residue 2 mod3 and full native control cycles remain essential checks.
