---
name: theory/models_computation/weak_proper_interpretations/L5989_state_transfer_closure/specializations
desc: "Common-reset counter maps and digit statistics admit explicit repeatable transfer pumps."
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T15:00:00Z
---

# theory/models_computation/weak_proper_interpretations/L5989_state_transfer_closure/specializations

***

## 1. Common reset specialization

Suppose G0(q)=q and the zero iterates of both actual prefix states p(H)
and p(AH) reach q after finitely many steps. Let Q(v) mean: start at q
and read every digit of v, including its first 1. Leading zeros do nothing.
If Q(v)=Q(c), then for all large b both lifted states equal that vector.
The [recurrent-lift proof](_proof.md) applies to every readout R(L,p).

Two retained failed models have such a pump. The model data are the first
two entries of the `evidence/assets/failed_models.json` file of [[theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/_index|L5985]]. The
conclusion excludes every readout using these same state maps, not just
the particular length-plus-first-coordinate readout.

| Map | v,c | s,o | H | delta | Sufficient B |
|---|---|---|---|---|---|
| genuine_min | 22,26 | 3,2 | 15 | 1 | 38530 |
| chain_fit_1 | 27,283 | 30,21 | 2^34-1 | 4 | 222 |

For genuine_min, in scale 8,

    G0(a,b,c)=(max(0,a-8), max(0,b-8),
              max(0,a-294257,b+13814,c-8)).

Every state eventually reaches q=(0,0,13814): the first two coordinates
reach zero and the last then reaches 13814. The prefix reset times for
H and AH are respectively 38525 and 38521. Direct exact calculation gives
Q(22)=Q(26).

For chain_fit_1, in scale 12,

    G0(a,b,c)=(max(0,a-12), max(0,b-12), max(0,c-98)).

Thus every state reaches zero. The two prefix reset times are 217 and 6,
and Q(27)=Q(283). The script checks the actual 30-step segment and the
lifted identities, not just its endpoints as unrelated numbers.

## 2. A uniform reset chamber in every dimension

In a finite-dimensional floored min/max system with nonempty supports,
suppose for some eps>0 every enabled zero-digit weight is at most -eps
and every enabled one-digit weight is at most 2eps. Then no R(L,p) is
weak and proper, for any finite initial state.

Indeed ||G0(x)||_infinity <= max(0,||x||_infinity-eps), so every state
reaches the fixed point q=0. Also ||G1(0)||_infinity<=2eps, whence
G0^2(G1(0))=0. Consequently

    Q(9)=G1 G0^2 G1(0)=G1(0)=G1 G0^3 G1(0)=Q(17).

The genuine segment 9 -> 14 -> 7 -> 11 -> 17 has s=4,o=3,A=27.
Take H=31. Then K(27*31)-K(31)-4=1, giving the preceding pump.
The proof allows arbitrary dimension, supports, and min/max operations.
It does not rely on a typical-word rate or on L5342. Exact first tests cover
64 varying maps in dimensions 1 through 8 and their lifted comparisons.

This is a parameter-chamber exclusion, not a proof for all negative zero
weights or all 385 supports with arbitrary weights.

## 3. Popcount, exact trailing ones, and a residue

Let p(n)=(popcount(n), trailing_ones(n), n mod M). A finite segment v->c
with A>2^s, equal popcount, equal trailing ones, and v=c mod M supplies
a pump. Write M=2^e m with m odd. Choose j>=K(A) with m dividing 2^j-1
and H=2^j-1. For b-s sufficiently large, both high terms vanish modulo M.
For every odd A and j>=K(A),

    popcount(A*(2^j-1))=j.

To see this, split A*(2^j-1)=(A-1)*2^j+(2^j-A); the second low j-bit
word is the complement of A-1. Thus both lifted high parts contribute j
ones, and the low parts contribute the equal popcounts of v and c. A zero
gap leaves trailing ones unchanged. This proves equality of all three
statistics and the infinite closure.

A combined witness is

    M=1728,
    3311 -> 4967 -> 7451 -> 11177 -> 16766 -> 8383 -> 12575 -> 18863.

Here s=7,o=6,A=729, both endpoints have nine ones and four trailing ones,
and their difference is 15552=9*1728. Take j=18, H=262143, B=23 and
delta=3. Therefore the closure of H*2^23+3311 is infinite for this exact
combined state map. The exact checker also reconstructs witnesses for M=1,8,64,27.

## 4. Popcount pumps from a whole range of initial classes

For the state p(n)=popcount(n), every n of bit length K and popcount k
with 13<=k<=K-8 has infinite closure. Its class contains

    z=64*(2^(k-5)-1)*2^(K-1-k)+31.

This is a K-bit integer with k ones. Five odd steps give

    T^5(z)=243*(2^(k-5)-1)*2^(K-k)+242.

The complement identity of Section 3 gives k-5 ones in the high factor;
242 has five ones, and the intervening shift K-k>=8 prevents a carry.
The target has K+3 bits and the same k. Repeating this construction
therefore reaches unbounded lengths in that one transfer closure.

For the combined state (popcount,trailing_ones), the same assertion holds
when the starting trailing-ones count is zero and 13<=k<=K-9. Use

    z=128*(2^(k-5)-1)*2^(K-2-k)+62.

There is one halving followed by five odd steps, six steps in total.
The result is

    T^6(z)=243*(2^(k-5)-1)*2^(K-k-1)+242.

It has K+2 bits, k ones, and trailing-ones count zero. The same transfer
can be repeated. These identities do not assert an unbounded native orbit.
