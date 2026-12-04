---
name: research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/additional_blocks
desc: "Least-lift and repetition attempts for two additional block exclusions; all-depth growth and positive aperiodic exclusion remain missing."
tags: []
sources: []
created: "2026-10-28T20:15:00Z"
updated: "2026-10-28T20:15:00Z"
---

# research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/additional_blocks

***

## Attempted exclusion and its exact failure

For each of the maps put d=p-q. Every length-n branch word determines

    h_0=-d*sum_(i<n) epsilon_i*q^i/p^(i+1) mod q^n,

together with h=0 mod d when d=139. CRT yields a positive integral lift for
every finite word. The least positive permitted lift m_n is nondecreasing;
m_n tending to infinity is equivalent to the absence of an infinite positive
survivor, by eventual constancy if the integer minima stay bounded.

the common evidence entry point enumerates all 2^n words at each depth through n=16 and
replays each minimizing word. At depth 16 the minima are

    9/8:       891711488,
    2187/2048: 327492379906455598604195840176449561296826625759231.

The table is a finite first test. It proves neither m_n->infinity nor a
uniform positive-original exclusion. The auxiliary native test checks 100
positive representatives per family against the actual shortcut map.

The periodic repair does not settle the task. An eventually periodic branch
word fixes a rational 2-adic initial value in [-1,0], by its geometric series,
and so cannot have a positive h. This excludes periodic words only. A positive
aperiodic survivor is precisely the missing case; real growth is compatible
with that case rather than a contradiction.

The repeated-word repair from
[[theory/models_computation/source_elimination/L10015_binary_block_repetition/_index|L10015's repeated-factor argument]]
applies to both recurrences. Let P(L) count distinct length-L factors in
the branch word of a hypothetical survivor. A positive
survivor has h_n+theta_n=xi*(p/q)^n with 0<theta_n<1. Repeated length-L
factors at i<j force q^L | h_j-h_i, hence

    liminf P(L)/L >= log(q)/log(p/q).

The lower slopes are 17.654847577... and 116.110298603..., respectively.
There is no proved upper complexity bound that conflicts with them. Transport
to an interior split again multiplies the same difference by (p/q)^k and
cancels the apparent second divisibility; it yields no independent factor.
The small-arc estimates already checked for GE_bin do not bridge this
remaining positive-integer gap. None of these finite or periodic arguments
settles either new exclusion.

The exact conjugacies, periodic exclusion and one-way generalized
Z-number bridge are proved at author standing in [[theory/models_computation/source_elimination/L10018_additional_block_reductions/_index|L10018]].
The positive aperiodic exclusions remain [[theory/models_computation/source_elimination/L10019_nine_eighths_block_exclusion/_index|L10019]] and
[[theory/models_computation/source_elimination/L10020_long_block_exclusion/_index|L10020]]. No arbitrary positive block path is embedded in
the L5511 progression. Thus a complete Collatz supplier must account for
these targets separately from its special-family payment theorem.
