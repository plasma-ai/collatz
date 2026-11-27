---
name: research/g0_cycles/nonaffine_words/literal_returns/rounded_returns
desc: "Finite pair-mean graphs, their exact failure, and literal bounded returns with an arbitrary-cut inverse."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/nonaffine_words/literal_returns/rounded_returns

***

Consider the following finite alternative to an unbounded orbit-fate assertion. For every
unordered pair of distinct native odd source phases, take its integer mean
if odd and both nearest odd integers if even. Let B be the resulting
finite set, and retain the literal edge y->T_(m,d)(y) only when its image
is also in B.

For an ordinary source, every vertex is a positive odd integer in
[min X,max X]. An admitted cycle with one disjoint source pair per target
phase has period at most floor(K/2), hence strict original-rank descent;
it cannot contain 1. This is a proved conditional consumer, not an
existence theorem. Matching is tested jointly on the actual cycle.

**The first closure premise fails on native controls.** No useful cycle
occurs in this finite graph on forcing 5, 13, 59, 83, 295 or the native
p=186793 source, nor on the 5x+1 cycles through 13 and 17 or the minus
cycle through 17. The native minus-five graph consists of its original
cycle (5,7); the sole source pair cannot be used disjointly twice.
The negative-unit reflections give the same results.

In particular the forcing-83 graph has 136 vertices and 33 internal edges,
but no cycle. It contains the successful rounded seed 403 and omits its
successor 323. Thus literal means alone are not an invariant set, even on
the positive control where allowing a transient gives a strict descent.

This is an exact failure of the proposed invariant-set repair on that
control, not a refutation of an ordinary-only statement.

## Bounded transients and the arbitrary-cut inverse

Keep the pair-mean seeds, but follow actual native edges until the first
repeat. Reject as soon as a value leaves the source sign and absolute
maximum, or more than K distinct odd states would be needed. Upon a return,
compute the actual cycle, reject constants and the designated native
cycles containing absolute phase 1, and check the original rank.
For ordinary positive unit sources this is precisely the required
nontriviality test. For changed forcing, exclusion of all constants is an
explicitly stronger comparison convention.

This rule is defined for every primitive K>=2 and every cut, regardless of
count parity or balance. It is a genuinely finite source-only construction:
no target word, target seed, transient or target period is supplied as input.
Rejected caps mean only rejection by this rule.

**Proved inverse for every accepted row.** Suppose the seed uses phases
X_i and X_(i+k), a source arc u of counts (k,a), and rounding offset r in
{-1,0,1}. Write delta for native forcing and m for its multiplier. The
literal source arc gives

    X_(i+k)=(m^k X_i+delta C_u)/2^a,
    s=(X_i+X_(i+k))/2+r.

If a transient v of length t and total b reaches target anchor Y, then

    s=(2^b Y-delta C_v)/m^t,
    X_i=(2^(a+1)*(s-r)-delta C_u)/(2^a+m^k).

These equations recover X_i exactly, and the retained source word recovers
the whole source orbit. They require neither equal halves nor a repeated
source presentation. They are a source-conditioned inverse; arbitrary
decorations on a target are not promised to recover an integer source.

All literal edges, complete fixed-point equations, native integer phases,
primitive periods, rank and both inverse equations were checked. The rule
has the following successful tests:

| Source | Source-derived successful seed and return |
| --- | --- |
| Native 3x-1 through 17, (K,M)=(7,91) | Mean of 17 and 37 is 27; 27->5->7->5. Primitive period 2. The cut has (k,a)=(2,2). |
| Negative unit reflection | -27->-5->-7->-5, with the reflected exact inverse and absolute-maximum comparison. |
| Forcing 83, (14,2167) | Mean of phases 485 and 1417 is 951. Transient (951,367,37,97,187,161) reaches cycle (283,233,391,157,277,457,727). Six transient states plus seven cycle states fit below K. The cut (k,a)=(4,5) is unequal to its complement (10,19). |
| Same forcing-83 source | Mean 402 rounded to 403 gives transient (403,323), then cycle (263,109,205,349,565,889,1375), primitive period 7. |
| Native p=186793 source, forcing 2428309 | Mean of source phases 0 and 2 is 25007723, already on a primitive period-15 cycle of maximum 1052304929, below 2188171493. Its normalized denominator is 186793: this test removes 13, not 186793. |

For the last row the exact target word is

    (1,1,1,1,1,1,1,1,1,3,1,4,1,5,1),

and the cut inverse is

    X_0=(8*25007723-2428309*5)/13=14455403.

The count remains the actual primitive 15, so this is a maximum descent,
not a repeated-presentation period decrease. The distinct positive-convolution certificate cancels 186793; the
weighted construction described on the linked page also cancels it.

The least native minus-five and forcing-five controls are correctly
rejected. Forcing 59, native denominator 13 and both multiplier-five
controls give no accepted output. Forcing 295 gives none within this
maximum bound; its held period-three target of maximum 2891 exceeds the
source maximum 2567. That target is a legitimate original-rank descent,
so this extra maximum bound is a sufficient restriction, not a necessary
condition for the full win.

**Exact remaining failure point:** no consequence of D|C_w has been derived
that makes one seed pass both finite bounds and return nontrivially with
lower rank. The construction and its inverse are proved conditional on
acceptance. Uniform ordinary acceptance is unknown. The successful native
tests establish the displayed control constructions, not a complete supplier.



The normalization distinction and a different denominator mechanism are in
[[research/g0_cycles/nonaffine_words/literal_returns/weighted_means|the weighted return construction]].
