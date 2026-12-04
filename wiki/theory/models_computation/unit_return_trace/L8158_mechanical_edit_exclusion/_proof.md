---
name: theory/models_computation/unit_return_trace/L8158_mechanical_edit_exclusion/_proof
title: "Cycle exclusions for specified mechanical edit classes \u2014 proof"
desc: "Exact argument, finite certificates, and scope."
created: "2026-10-28T05:30:00Z"
updated: 2026-10-28T05:34:54Z
---

# Cycle exclusions for specified mechanical edit classes — proof

***

Write a mechanical {1,2} base as

    a_j=1+floor((j+1)b/r)-floor(jb/r), 0<b<r.

Other intercepts are rotations of this base. If gcd(r,b)=1, the nonzero
shift K=-b^(-1) modulo r disagrees with the base in just one adjacent pair.
This follows by shifting the residues jb modulo r by -1: only the two
residues on either side of the coding interval's endpoints change letters.
If gcd(r,b)>1, the nonzero shift K=r/gcd(r,b) is a period of the base.

One exchange changes the word on an adjacent pair; comparing both copies
adds at most two further adjacent pairs. Their complement contains a cyclic
agreement run of length

    g >= ceil((r-6)/3).

Overlapping pairs only improve this lower bound. For k exchanges the same
argument uses at most 2k+1 adjacent-pair groups and gives
g>=ceil(r/(2k+1)-2), whenever the latter is positive. If no disagreements
remain, the agreement is unlimited and the same bound holds. Primitivity
ensures distinct phases at the nonzero shift K.

[[theory/models_computation/unit_return_trace/L8157_low_range_cycle_exclusion/_index|The finite height certificate gives h>=1025 for every nonterminal cycle]].
A mechanical word's cyclic walk range is less than 1+epsilon: relative
to its rational slope A/r, the fractional-part discrepancy is less than
one, and the drift over a cyclic arc is at most epsilon=A-r log_2(3).
One exchange perturbs a single walk value by one, allowing a constant
shift at the cyclic cut. Therefore Delta<3+epsilon. Also

    epsilon < r/(3075 ln(2)) < r/2000.

[[theory/models_computation/unit_return_trace/L8155_cyclic_height_ceiling/_index|The uniform height ceiling and integer factor separation now conflict]]
for every r>=256, since

    2*3^g > 174*2^(3+r/2000)*r^(143/10) > M.

At r=256, g>=84 and it is enough to check the stronger comparison with
the relaxed real lower bound g>83. The exact certificate checks

    3^(2000*83) > 696^2000*2^256*256^28600.

The logarithmic difference using g=(r-6)/3 increases for r>=256:
its derivative is ln(3)/3-ln(2)/2000-14.3/r>0.

For 2<=r<=255 the product identity at h>=1025 requires
1<2^A/3^r<(3076/3075)^r. This interval's base-two logarithmic width
is less than one, leaving only A=ceil(r log_2(3)). Exact powers leave
16 eligible (r,b=A-r) pairs. For each base the program checks every unequal
cyclic adjacent exchange, including wraparound, by exact numerator and
determinant arithmetic. All 2274 exchanged words have D not dividing C.
Rotating an input does not change integrality; the tested sites cover all
rotated mechanical bases. A gap-one base with all letters at least two
strictly decreases every positive phase above one; exchanging its letters
does not change that fact. Constant bases cannot have an unequal exchange.
[[theory/models_computation/unit_return_trace/L8151_mechanical_word_denominator/_index|The zero-exchange mechanical case is excluded separately by the exact rotation divisor]].

## Integer packing and growing edit count

The r distinct odd phases, in increasing order, are at least h+2j. Hence

    epsilon < (1/(3 ln(2))) sum_(j=0)^(r-1) 1/(h+2j)
       <= 1/(3h ln(2)) + ln(1+2(r-1)/h)/(6 ln(2))
       < 1/1000 + (1/6)log_2(r).

After k exchanges, Delta<1.001+2k+(1/6)log_2(r), so the unrounded
height-separation horizon is less than

    5+2k log_3(2)+(217/15)log_3(r).

For k<=sqrt(r)/2, the agreement length is at least sqrt(r)-3.
Put t=sqrt(r)>=1000 and use log_3(2)<2/3. It is enough that
t/3-8>(434/15)log_3(t). At t=1000 use log_3(1000)<7; the exact
inequality holds, and its derivative stays positive thereafter. Thus
the integer g is at least the ceiling horizon, a contradiction.

For pairwise disjoint exchanges, each affected cumulative walk value is
changed by at most one. The perturbation range is at most two independently
of k, so Delta<3+epsilon. Writing L=log_3(r), the horizon is less than
6+(217/15)L: indeed 87*2^3.001<696*(65/64)<729, using
2^(1/64)<65/64. For r>=10^6 we have r>=50L. If k<=r/(100L),
then 2k+1<=r/(25L), so g>=25L-2, greater than the stated horizon.
This proves the disjoint-exchange scope.

For unrestricted k of order r/log(r), the general range error 2k
dominates the agreement length of order r/k. That particular estimate
does not yield the disjoint-exchange conclusion without disjointness.
No structural cover of all remaining cycle words is proved.
