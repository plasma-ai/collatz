---
name: theory/g0_cycles/L2566_small_conductor_terminals/_proof
desc: "Exact bounded-period censuses give terminal rank controls for conductors 31 and 59."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:16:14Z
---

# theory/g0_cycles/L2566_small_conductor_terminals/_proof

***

For each primitive period r, [[theory/g0_cycles/L2558_finite_return_root_graph/_index|L2558's positive return-root bound]] bounds every phase of an actual r-cycle. Consequently all positive integer cycles of period at most k occur among the trajectories starting at each positive odd integer at most max_(r<=k) H_r. Inspect k steps and the resulting endpoint from every such start: any cycle of period at most k is detected when one of its own phases is the start. Extra transients cannot cause an unseen small-period cycle to be omitted, since its phases are already in the complete start range.

For b=31,k=12, the maximum bound is 76680701/6487, giving 5,910 odd starts. Exact iteration and rotation deduplication yield only the fixed point and the twelve-cycle in the statement. For b=59,k=6, the bound is 66139/13, giving 2,544 odd starts. Besides the fixed point, the complete nontrivial list is

    217,355,281,451,353,559       (121213)
    221,361,571,443,347,275       (112222)
    181,301,481,751,289,463       (111313)
    149,253,409,643,497,775       (111214)
    185,307,245,397,625,967       (121114)
    133,229,373,589,913,1399      (111115).

Parentheses give the exact exponent words. The evidence recomputes the bounds and exhausts every stated start using integer arithmetic. It checks every edge, seam, primitive period and maximum independently of the census metadata. The code has explicit failure conditions under Python optimization; no cached success output is a premise.

Dividing the 3x+31 cycle by 31 gives a unit-forcing odd-rational cycle of conductor 31. Any unit target with conductor dividing 31 scales back to an ordinary 3x+31 target with the same period and maximum multiplied by 31. Rank order is preserved, so the complete census excludes a lower nontrivial target in that conductor-divisor class. Its word rooted at 17/31 is 111312231413, with coprime totals (12,23). The offset-59 terminal word 121213 has totals (6,10); its obstruction must retain that scope. The separately tested offset-59 eleven-cycle has coprime totals (11,28), but is not asserted to be rank-terminal. The [[research/g0_cycles/higher_support_literal_descent/source_completion/controls|native control comparison]] keeps these roles distinct.

Neither conclusion prohibits a lower target with a new denominator, a different forcing, or a source-conditioned operation restricted to positive ordinary unit cycles. They refute precisely the corresponding rational/native-offset uniform descent extensions.
