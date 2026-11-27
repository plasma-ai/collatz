---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/occurrence
title: Forward occurrence of inverse-carry certificates
desc: Unique forward carry maps, finite-cap saturation, adaptive source covers and complete all-length negatives at specified finite sources.
tags: []
sources: []
created: 2026-10-28T07:20:21Z
updated: 2026-10-28T07:20:21Z
---

# Forward occurrence of inverse-carry certificates

***

For the shortcut map, F denotes concatenations of blocks 2=110 and
3=1110. A positive integer F-infinite orbit diverges and has infinitely
many block-3 starts, each pd of depth three. An all-2 tail would require
8^j to divide one fixed positive x+5 for every j. No reduction from
general H2 to F is assumed. H2 has the meaning in the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/_index|target sketch]]. All complete arguments here are
author-recorded; open implications and finite tests have their stated scope. The [[theory/g2_divergence/L4723_positive_source_carry_saturation/_index|finite-cap saturation theorem]] records its precise claim scope.

## Repetition at one anchor

For a prefix F_t(n)=(3^o n+B)/2^t, set tau(x)=(3x-1)/4. Directly,

    F_t^(-1) tau^r F_t(n)
      = (3/4)^r n - [1-(3/4)^r](B+2^t)/3^o.

Since 4^r-3^r is a 3-adic unit, the same obstruction
3^o divides B+2^t remains, independently of r. Thus repeated trimming at
that same anchor cannot clear a failed ternary guard. This is only a
statement about this repeated conjugate, not about different-anchor
rewrites. The exact witness 411 -> 463 from the original-prefix example in the potential page still fails it.

The repair pursued below composes genuinely different equal-odd inverse
paths. Its state keeps the original source phase and the whole word.

## The bank predecessor is deterministic

At an odd-clock cut, compare the original odd state x and an alternate
odd state y by

    y=2^s x+K,  s>=0.

Suppose the next original odd step has total halving exponent a and the
alternate one has exponent e. Writing x'=(3x+1)/2^a gives

    s'=s+a-e,
    K'=[3K-2^s+1]/2^e.                              (P1)

For a nonnegative-excess step s'>=0, oddness determines e uniquely.
Put N=3K-2^s+1. If N!=0, the candidate is
e=min(v2(N),s+a). If v2(N)=s+a, it would give s'=0 and odd K',
contrary to the difference of two odd states; discard it. If N=0,
the only possibility is e=s+a, s'=K'=0. Discard negative K', e<1,
and parity-invalid states. At s'>0, K' must be positive odd; at
s'=0 it must be even. At a whole F-block boundary also require
s'=0 => K'=0 and 0<=K'<5*2^s', as in L4714--L4715.

For a forward block d, apply (P1) with a=1 repeated d-1 times and
then a=2. Call the resulting partial map D_d. It is exactly the unique
preimage under the reverse-block bank relation T_d. The uniqueness uses
the ordinary odd-state parity, not an independence assumption about
binary and ternary residues.

If A is a finite target set of bank states, after an original forward
word w its remaining state set is

    A_w=T_w^(-1)(A),
    A_(wd)=T_d^(-1)(A_w)=D_d(A_w),

discarding undefined transitions. The word bank B_w intersects A exactly
when (0,0) belongs to A_w. An empty A_w means this fixed target set can
never accept after any further F suffix. This is an exact occurrence
automaton, retaining the original forward order.

`evidence/util/occurrence.py` compares this identity with direct reverse banks
on every word through eight blocks at caps 3--8. The separate deterministic
calculation verifies every edge and its unique predecessor through cap 14;
the sparse implementation then computes complete reachable graphs at
caps 15--17. No finite-word truncation is used for those graph closures.

## A positive-source saturation result at the tested caps

For each cap S from 3 through 17, every recurrent component in the
nonzero D-graph on U_S is a simple directed cycle. At S=17, U_S has
227049 states, with eight cyclic components; the largest has twelve
vertices. No component with a choice of two internal continuations was
found because the entire finite graph was exhausted, not sampled.
This is a finite computational certificate, not a theorem for every S.

Consequently, at each of these fixed caps, every hypothetical positive
integer F-infinite source eventually satisfies the saturation equality
B_w=T_w(U_S). For each target state, its preimage either reaches zero,
becomes empty, or follows a finite nonzero graph forever. The last case
would force the actual F word to be eventually periodic. If a nonempty
period has affine data (3^O,B,2^L), then 3^O>2^L and B>0, and h
repetitions at a fixed positive integer x require

    2^(Lh) divides (3^O-2^L)x+B.

The right side is one fixed positive integer. Infinite repetition is
impossible. Finitely many target states therefore all resolve. This is
where one ordinary positive source enters this saturation argument.

It removes the formal all-3 obstruction at these fixed caps. It does
not imply useful acceptance: a target can become empty, and an accepting
target may not belong to U_S in the first place. No source-independent
word horizon, all-cap theorem, or target proof follows.

## The adaptive cover beats the universal intersection

An extra tail of r odd inverse steps, total exponent E and offset D,
appended to state (s,K), gives

    m=[2^(s+E)n+2^E K-D]/3^r,
    improving price iff 3^r>2^(s+E).                 (P2)

The original equal-count bank costs 2^s, so (P2) pays the whole
original prefix. Integrality is its exact ternary congruence on n.
For a positive integer bank value, complete integrality forces positive
integer intermediate inverse values; positivity is not supplied by a
density model. At a positive potential-minimal divergent source the
improving multiplier itself gives the contradiction.

At S=8 and r<=12 the strict price inequality bounds every tail exponent;
107093 tail words are enumerated without a separate exponent cutoff.
Modulo 3^12=531441 there are 168 distinct accepting-state sets. The
universal intersection of the four two-block banks covers 268710 classes.
The forward occurrence test covers 268712. Of the remaining classes,
260851 have no accepting state in U_8, and 1878 have a nonempty target
set that some F prefix extinguishes. The shortest such extinction words
have length at most three in this calculation.

The two extra classes are explicit:

* n=166074 mod 531441: targets (5,41),(6,83),(7,167). They have
  all-one extra tails of lengths 9,11,12 respectively. Every F word
  of four blocks exposes one of them.
* n=494073 mod 531441: targets (4,17),(6,67), with extra tails
  (1,1,2,1,1,1,1,1,1) and (2,1,1,1,1,1,1,1,1,1,1,1).
  Whichever first block occurs, the surviving set is {(3,5)}, then
  {(2,1)}, then {(0,0)}. Every three-block word accepts.

For example the second class has complete affine source maps
(16384n-2403)/19683 and (524288n+21519)/531441. The first class's
three maps are (16384n+1821)/19683, (131072n-5115)/177147 and
(524288n+156687)/531441. Each has slope strictly below one.

`evidence/util/controls.py` constructs the least positive CRT source for each
of all 16 four-block and eight three-block words, replays the original
positive history, and checks every inverse step and the full multiplier.
These 24 ordinary-source witnesses test the actual construction. The small
cover increase is not offered as a solution; its consequence is that a
choice of witnesses depending on the word can succeed when an intersection
of universal witnesses fails.

## Removing the extra-tail length at fixed sources

### A source-height bound for improving tails

For any state 0<=K<5*2^s and a tail satisfying (P2), its positive source
satisfies

    0<m=(2^E/3^r)(2^s n+K)-D/3^r<n+5.            (P3)

Here D>0. This removes r entirely from the possible *ordinary source
values*. It does not assert that all those finitely many sources have
known terminating histories. An even source can first shed its initial
halvings, giving an odd source below n+5 with an even larger multiplier.

For n=1,3,27,39,1275 the program follows every odd m<n+5 to its first
repeated odd state. It verifies each cycle multiplier is below one.
Subsequent repetitions only lower the multiplier at already seen values,
so cannot add a new improving tail. Thus the resulting target sets are
complete at all extra-tail lengths for these particular n. This finite
completion is proved by the checked ordinary histories, not by a search
cutoff or an unproved global termination premise.

There are no targets at n=1 or 3. At n=27 the complete target set is

    {(1,7),(2,13),(3,17),(3,35),(4,47)}.

At n=39 it is

    {(2,5),(2,11),(2,19),(3,7),(3,13),(5,119)}.

Every target for the latter two sources is witnessed by a forward
segment from 27; the complete checks cover 16 and 22 ordinary histories,
with 147 and 230 odd steps in total. The use of n+5 is the price
consumer's bound; it is not a relaxation of the original-source price.

### An infinite carry ray can be closed symbolically

For every s>=1 set R_s=(s,5*2^s-1). Formula (P1) gives exactly

    D_2(R_s)=R_(s+1),       D_3(R_s) undefined.       (P4)

For D_2 the alternate exponents are (1,1). For D_3 and s>=2 all three
exponents would be one, but the resulting K exceeds 5*2^s at its final
boundary. At s=1 the final step instead fails the zero-excess parity
condition. Thus no
R_s can reach zero under any finite F word. This handles the whole
unbounded family, rather than replacing it by an exponent cutoff.

With (P4) treated as a symbolic closed family, the complete predecessor
closure of each of the n=27 and n=39 target sets has 31 encountered states: 29 explicitly processed states and two entries into that family. It excludes
(0,0) and is closed under both exact maps D_2,D_3. The evidence recomputes every edge and writes the full graph in its ignored output. Therefore none of their
all-length targets lies in the union of *any* equal-count F word bank,
with any intermediate excess cap.

This refutes the stronger source-only proposal that every positive
source with an F prefix has an improving bank-and-tail certificate
after some formal F extension, even with arbitrary extra-tail length.
Both 27 and 39 are ordinary finite F histories (one and two blocks),
and neither satisfies the target's infinite divergence/H2 hypotheses.
It refutes neither the target supplier under those hypotheses nor
general inverse constructions outside the specified comparison. No
all-q conclusion about a hypothetical divergent H2 source is made.

As a positive control, n=1275 has targets (1,1),(1,5),(3,5); the first
reaches zero on word 22 and supplies the actual ancestor 447. This is
an additional witness, not a claim to improve the previously shortest
odd-count witness 1007.

The closure uses the symbolic family (P4), not a truncated list of its states. Work guards report incompleteness if a different unclosed family is encountered; the declared negative cases complete.

### Source-dependent repair of the ray

An actual positive original source cannot follow the ray indefinitely:
its only original continuation is all blocks 2, and j such blocks
require 8^j to divide n+5. The companion is the single ordinary
integer 2^s(n+5)-1; the output odd-run budget is its valuation
v2(m+1)=s+v2(n+5). Both histories remain fixed while this budget is used.
Twelve complete finite block prefixes n=8^k-5, 1<=k<=12, replay this
coupling exactly and leave the all-2 language at its computed endpoint.

This repairs an unbounded formal path with one source's arithmetic.
It does not control a path that passes through infinitely many different
expanding and contracting runs. L4719's source-dependent run budget
still needs a finite run count on that competing path. The finite
counterexamples above therefore do not end the line.
