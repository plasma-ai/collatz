---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/arithmetic_selection/self_offset_collisions
desc: "Local carry collisions omit the incoming conductor and do not improve the original completion order."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/arithmetic_selection/self_offset_collisions

***

The target is a smaller-source JOIN for every positive n>1. The
[Green boundary sketch](green_boundary.md) also considers a minimum
real-completion representative of a hypothetical divergent joining
class. Its order is completion, not the ordinary size of a source.
The conclusions below are author-recorded. They refute specific
local suppliers; universal JOIN and the early-head repair remain open.

## The order and the entire guard

Let x_t=T^t(n), O_t count odds, A_t=3^O_t/2^t and
L(n)=lim_t x_t/A_t on a divergent class. An actual incoming head
(M,P,C_v) from m has 2^M*x_t-C_v=3^P*m>0. Its relative clock is

```text
Theta=2^(t-M)*3^(P-O_t),   L(m)=L(n)/Theta.
```

Thus Theta>1 contradicts minimum completion. Theta=1 and m<n
also contradict it if n is chosen smallest among the completion
minimizers. There are finitely many such sources since m<=L(m).
Smaller m alone does not compare the two completions. A least
integer in a nonconvergent joining class instead excludes every
smaller-source JOIN, but that is a different normalization.

Let an incoming prefix a have length h, count Q and carry C_a,
ending at y=x_h(n). Suppose equal-length/count windows u,v have
length M, count P and C_v-C_u=3^P*d>0. The alternative local
source is y-d. To prepend the unchanged a one needs exactly

```text
3^Q divides d,   n'=n-2^h*d/3^Q>0,
2^(h+M)*x-2^h*C_v-3^P*C_a = 3^(P+Q)*n'.             (1)
```

The numerator must be positive and divisible by the *entire*
3^(P+Q); unit sources need a separate exact-valuation test.
Using v without a gives Theta=1/A_h. At a minimum-completion
representative A_h>=1; for h>0 equality is impossible since
3^Q!=2^h. Hence this direct local head has Theta<1.

## Actual original-source failure

Original 27 has x_23=445 and O_23=17, followed by

```text
445 --100--> 167,    444 --001--> 167.
```

The carries are 1 and 4, so M=3,P=1,d=1. The local source 444
exceeds 27 and 3^17 does not divide d. The relative clock of the
unprepended head is 2^23/3^17<1. Starting instead from 31 gives
the same window at h=20,Q=15. These are distinct original sources,
not interchangeable members of a word majorant.

Exact enumeration of all suffix widths 1..16 through time 59 on
27 finds the first local improvement at time 26. Widths 4,8,12,16
have respectively 9,15,15,14 improving windows; none lifts through
its unchanged prefix. [[theory/models_computation/pair_trace/L6006_predecessor_join_obstruction/_index|L6006 excludes every equal-time equal-count smaller-source join]] for
original 27, including the infinite cycle tail. Thus its complete
original prefixes are always maximal in their fixed-count carry
class among positive sources. This does not exclude unequal heads:

```text
T^59(27)=23=T(15),   2*23-1=3*15,
Theta=2^58/3^36>1.
```

This is the first unrestricted smaller-source JOIN. Visits to
31,47,251 occur at times 3,4,27 and are allowed. No pre-descent
deadline is imposed. The 39-symbol retained witness also allows
unequal lengths: the words
110110110110110110110110101010110110101 and
1111111111111111111101011000100100 both have 25 odds and reach
1641776823974 from 1065252552699 and 33289142271. Their lengths
are 39 and 34, and the relative clock is 32. This witness does not
give a universal source construction.

The valid repair must change an early bit: sources with the same
first h parity symbols agree modulo 2^h, so if 2^h>=n no smaller
positive source can keep that prefix. Unequal counts and lengths
escape the obstruction, but must still satisfy (1) or the full
replacement numerator. No improving head is supplied here.

## Window recurrence and its limited information

For a fixed-width shift, let d be the dropped first bit, e the
appended bit, and P,C the old count and carry. The correct formula is

```text
P'=P-d+e,
C'=3^e*(C-d*3^(P-1))/2 + e*2^(M-1),                 (2)
```

with zero dropped term for d=0. A suffix containing the last j
odd symbols determines the endpoint modulo 3^j. This deterministic
identity is not a distributional estimate. For unequal counts,
agreement modulo 3^min(P,P') leaves all extra digits unpaid.
Even expanding periodic words can have contracting fixed-width
windows; A_t tending to infinity alone supplies no such restriction.

For 1<eta<2 and R>=1, one does have the averaged high-clock bound

```text
sum_v 3^(-P_v)*1_(3^P_v/2^M_v>=R)
    <= R^(-eta)/(1-m_3(eta)).                         (3)
```

Apply 1_(A>=R)<=A^eta/R^eta, sum the binomial series at each
length, then the geometric series m_3(eta)^M. This counts a
high-clock subfamily, not every smaller-source head: carry can
lower source height without the threshold. Conditioning on an
actual endpoint that already has its original head is not Haar
conditioning. Neither (2) nor (3) proves a pointwise supplier.

## Controls and signed entry

For 3x-1 the affine numerator is 2^M*x+C. Increasing carry
increases the source, so the source-improvement order reverses.
The actual cycle 5,7,10 is maximal in positive carry magnitude at
every shift and length. To see this for all lengths, every ancestor
is at least 5, since the complete orbits of 1..4 miss the cycle;
every even ancestor is at least 10. With h=z-1, an odd step
multiplies h by 3/2, and an even step has ratio
(h-1)/(2h)>=4/9. The cycle attains equality on its even steps.
At the same endpoint, length and count, any incoming h is at most
the cycle's initial h, so its carry cannot be larger. For example,
9 --111001--> 10 has carry 89, whereas the cycle window from 10
has carry 170. This local improvement remains above the basin
minimum 5 and does not refute its cycle.

For 5x+1, finite tests through 600 steps from 7 and 9 have local
collisions too. At widths 8,12,16 their improving-window fractions
are respectively 47/593,70/589,87/585 and 47/593,71/589,87/585.
None passes the unchanged full-prefix guard. No infinite divergence
or limiting collision frequency is asserted by this finite test.

Finally, [[theory/models_computation/pair_trace/L6070_deep_occupation_split/_proof|L6070's exact canonical entry formula]] shows that equal endpoint-offset
classes have equal signed entry errors. Its 5/4-source collision
at endpoint 2 gives two positive errors, not cancellation. The
positive deep occupation input therefore remains open after these
local repairs fail.

## Executable scope

The [[theory/models_computation/pair_trace/L6070_deep_occupation_split/evidence/_index|L6070 executable evidence]]
replays (1)--(2), the stated finite windows, the original-27 JOIN
and equal-count tail, the exact 39-symbol witness, and both
control maps. The displayed proofs, rather than a finite census,
carry the all-length claims. The original 115/57 model failure,
N=16 removal deficit and stopped-energy controls remain prerequisites
of the original-annulus route and are not replaced by (3).
