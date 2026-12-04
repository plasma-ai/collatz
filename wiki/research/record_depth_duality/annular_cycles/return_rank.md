---
name: research/record_depth_duality/annular_cycles/return_rank
desc: |
  Finite ordered return-word rank loss, exact native first tests, and the open arithmetic rate for unconfined survival.
tags: []
sources: []
created: 2026-10-28T02:10:00Z
updated: 2026-10-28T02:10:00Z
---

# research/record_depth_duality/annular_cycles/return_rank

***

The [[theory/models_computation/L7959_bounded_ordered_sturmian_cocycles/return_rank|finite rank-loss argument]]
is an alternative proof of L7959's bounded ordered-cocycle statement
from a published return-word theorem. It avoids the canonical proof's
provisional infinite-fibre steps. Both remain author work, with no new
independent tier. The contribution is a source-preserving construction
of an empty-domain factor, not a logarithmic lifetime theorem.

## Construction and missing rate

For the [[theory/models_computation/L7972_native_a_return_maps/_index|native U/V maps]],
start with the empty word w and S={3,...,M}. Let D(w) be the
original entering states that can read w without leaving S. The two
left first returns r to the phase cylinder of w generate the free
group on U,V. At least one gives D(rw) properly contained in D(w).
Otherwise its ordered partial injection would fix every state of D(w),
and free reduction of return loops and their valid inverse edges would
force a common fixed point. There is no such point in S.

Each rw begins with w. Thus both the words and their phase cylinders
are nested, while the source sets decrease at the original entrance.
After at most M-2 strict drops the factor has empty domain. Uniform
recurrence then makes every sufficiently long confined path impossible.
For nondecreasing first-return and recurrence bounds rho,R, the proved
bound is the recursion L_0=0, L_(i+1)=L_i+rho(L_i), followed by
R(max(1,L_(M-2))). This gives finiteness of confined lifetime only.

**Open quantitative link.** Obtain a native arithmetic cost for rank
plateaus and for the final return-word wait, bounded cumulatively by
log(M+2) or by a sufficient effective sublinear power for the specified
consumer. One lost state per recurrence scale gives no such rate.
The native subword affine envelope permits escape at linear speed;
finite confinement cannot exclude it. Abstract increasing translation
maps have linear lifetime, so the ordered theorem alone cannot improve
the rate. A local logarithmic/valuation certificate is excluded by
[[theory/models_computation/L7973_local_return_potential_obstruction/_index|L7973]].
The next estimate must use the native affine maps and masks while
retaining the nested original-source sets and both first returns.

## First tests

The finite checks use rational phase partitions, not sampled floating
orbits. For every factor of lengths0..12, its first-return partition
is exhausted exactly, the cells cover the initial cylinder, and both
left return words are legal with the correct prefix. All91 factors
pass a separate Stallings-folding test that the return pair generates
the whole free group; a single periodic return UV fails that test.

Using those return partitions, and choosing the smaller child domain,
gives the following nested-domain construction. These words are not
asserted to be optimal lifetime certificates.

| M | selected word lengths | original-source ranks |
|---|---|---|
| 24 | 0,1,2,9,26,153 | 22,10,7,3,1,0 |
| 96 | 0,1,3,6,13,30,157 | 94,50,21,5,2,1,0 |
| 384 | 0,1,3,6,13,30,157 | 382,210,97,26,2,1,0 |
| 1536 | 0,1,3,6,13,30,157 | 1534,850,378,105,6,1,0 |

The selected return pairs all pass the same free-group test. The
construction keeps complete original-source domains and intermediate
confinement; no fresh source is selected at a return.

The exact state graph on3..1536 with true factors and the last k
letters retained has4 cyclic components for k=1,2; five for k=4;
three for k=8,12; and none for k=21. At k=8,12 the cycles have
three U's and two V's and lie within14..20. This is a finite grammar
calculation, not an all-height theorem.

Every pair of increasing partial self-maps of chains of sizes1..4
is also checked after deleting common fixed points. The complete pair
counts are4,36,400,4900; maximum successful lengths over the exact
phase language are2,7,12,17. Translation controls starting at phase1
and integers24,96,384 die at returns122,520,2110, consistent with
their proved linear lifetime. The tests support the construction's
implementation, not the infinite source theorem or its missing rate.

All inputs and algorithms live in
[[research/record_depth_duality/evidence/_index|the executable evidence]],
principally `util/ordered_returns.py`. No temporary output is needed.
Native triple masks, local contracting returns and valuation families
are retained alongside these tests. The exact continuation is unrefuted;
D, COV, CUT and FAST remain distinct unresolved parts of the target.
