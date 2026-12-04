---
name: research/record_depth_duality/ascent_chains
desc: |
  Exact ordered record excursions, a top-half start normalization and the unpriced cumulative endpoint charge.
tags: []
sources: []
created: 2026-10-27T21:14:19Z
updated: 2026-10-27T21:14:19Z
---

# research/record_depth_duality/ascent_chains

***

The target is the logarithmic literal depth bound in the
[[research/record_depth_duality/_index|complete bounded-orbit sketch]].

The [[research/record_depth_duality/band_state|full endpoint band state]] is exact.
Its positive budget bounds weighted inverse work by a quantity of order
y. It does not price arbitrary zero-lift excursions logarithmically.
The known local-charge counterexamples remain applicable.

The ascent-chain alternative has an exact finite first test. The inverse tree below y was computed completely
for y<=4096 at 3x+1, and y<=1024 at 3x-1 and 5x+1. A separate direct
forward check over every smaller starting integer agrees for y<=128 in
each map. The largest chosen depth witnesses were:

| Map | Endpoint | Start | Depth | First-record excursion lengths |
| --- | --- | --- | --- | --- |
| 3x+1 | 3644 | 2754 | 71 | 22, 3, 46 |
| 3x-1 | 820 | 618 | 17 | 3, 11, 3 |
| 5x+1 | 573 | 364 | 25 | 9, 14, 2 |

These are finite chosen maximum paths, not a statistical law about all
chains. In particular the tie-breaking choice of start is not a sample
of all maximum paths.

There is a useful elementary normalization: a maximum-depth sub-y path
starts at x>=y/2. Otherwise the even predecessor 2x<y extends it.
At plus-three that start also cannot be 2 modulo 3, since the odd
predecessor (2x-1)/3 would extend it. This does **not** make the whole
path stay above y/2.

A constant bound on the number of record excursions within this final
factor-two band is false even for backward-unextendible literal paths.
The word (011)^5 gives

    32758 -> ... -> 59039

in 15 steps, with successive strict record peaks

    32758, 36854, 41462, 46646, 52478, 59039.

All five intervening excursions have length three. The starting value
is above half the final record and has no sub-record predecessor.

The unbounded version is constructive. Given r, choose k such that

    1 < lambda=3^k/2^floor(k log2(3)) < min(3/2,2^(1/r)).

Such k exist by irrational rotation. Put e=floor(k log2(3))-k.
The block w=0^e 1^k has every proper pure prefix below one and total
multiplier lambda>1. For a sufficiently large ordinary integer in the
native cylinder of w^r, the additive terms preserve these strict
inequalities, so each copy has exactly its final step as first new
record. The total record ratio is below two. Among the same cylinder's
lifts choose the initial residue modulo three to avoid the odd
predecessor. It then also lacks the even predecessor below the final
record. This gives r excursions in the final factor-two band.

This construction does not refute D: the starting integer is allowed to
grow with r and the word. It identifies what the chain construction
still owes. The exact chain sum is available, but its cumulative charge
must use the original endpoint and the complete native cylinder; neither
a bounded number of pieces nor a positive charge at each crossing is
available. COV remains open at that cumulative arithmetic estimate.

**Post-mortem.** The top-half normalization is useful bookkeeping for a
fixed endpoint. It cannot replace the missing minimum hypothesis along
the actual path, and it supplies no reduction of every wide path to the
critical mechanical family. The attempt returns to the full ordered
crossing/residue state rather than discarding its zero lifts.
