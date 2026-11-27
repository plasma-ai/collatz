---
name: theory/models_computation/source_elimination/L13123_all_continuation_pruning_failure/_proof
title: "Proof of failure with all alternative continuations"
desc: "A native paying branch and complete induction over smaller originals defeat the retained frontier at every future clock."
tags: []
sources: []
created: "2026-10-30T11:19:32Z"
updated: "2026-10-30T11:19:32Z"
---

# Proof of failure with all alternative continuations

***

Let

    z = 59273317 = (235*3^17-1)/2^9,
    n = z,
    E(x)=2x, O(x)=(2x-1)/3 when x=2 mod3.

Use z itself as the meeting, at source clock0. The complete inverse layer at
clock8 has exactly these15 values:

    187332950, 187332951,
    561998852, 561998853, 561998854,
    1685996560, 1685996564, 1685996565,
    1685996568, 1685996570,
    5057989696, 5057989712, 5057989716, 5057989717,
    15173969152.

Enumeration of all256 E/O words of length8, checking every native guard,
agrees with the independently generated complete layer. Its three smallest
values in each residue modulo3 form the nine-state set

    K = {187332950,187332951,
         561998852,561998853,561998854,
         1685996560,1685996564,1685996565,5057989696}.

The payer lies on the discarded branch

    z --E^7 O--> y=5057989717 --E O^16--> p=15400959.

Indeed 2*y+1=235*3^16, so every O in that tail is legal, and
p+1=235*2^16. Thus p<n and T^25(p)=n. Full independent forward replay
checks the clock25. No renormalized price or rational reference is used.

This is not a late pruning of an already-found inverse payer. The exact
layer minima at inverse clocks0 through8 are

    59273317,118546634,79031089,158062178,105374785,
    210749570,140499713,93666475,187332950.

All are at least n; the first inverse payer occurs at clock22. The original
itself has an easy forward descent, so it is not presented as an unresolved
Collatz input. The statement refuted is the generic frontier selector at a
fixed meeting. Restrictions to special source families or additional dynamic
invariants require a separate argument.

**No alternative continuation from K pays n, at any clock.** This last
assertion is a complete finite computation over possible original donors,
with a proof bridge removing any future-time cutoff. Every integer
1<=q<59273317 has been certified to avoid K as follows. For q=1,2 use their
explicit cycle. For q>=3, iterate T until it first falls below q, checking
every visited state against K. Induct on q: the checked prefix avoids K,
and its smaller endpoint's entire future avoids K by the earlier induction
hypothesis. Hence the whole future of q avoids K. Each target is larger than
all tested q, so an endpoint below q cannot itself be an unchecked target.
Every required first descent terminated. No general Collatz assertion is a premise of this finite induction.

Two distinct exact implementations agree:

- The scalar C++ checker visits59273316 starts and207017425 literal shortcut
  steps in their first-descent prefixes. Its maximum first-descent length is
  308, attained at56924955; maximum state is237318849425546. It checks128-bit
  overflow before multiplying and rejects a cycle or exhausted clock limit;
  none occurred. Seven small target sets were separately checked by literal
  Python trajectories, including both avoidance and positive hits.
- The Python arbitrary-integer checker covers the same donor interval by
  disjoint binary residue classes. A node has q=c mod2^r and
  T^r(q)=(Aq+B)/2^r. It excludes a target t by solving
  Aq+B=2^r*t inside that class. When A<2^r and the least q in the class
  descends, every q in that class descends. A singleton is followed literally
  to its first descent. The complete cover has2187335 nodes,164305
  multistart leaves and929363 singleton tails, with14910451 literal tail
  steps and maximum affine depth26. It covers59273316 donors and gives
  the same maximum state237318849425546. It reads no scalar-checker output.

Consequently every inverse descendant of K is at least n, whereas the full
frontier has descendant p<n. Keeping one or two minima per residue only
removes states from K, so those widths fail as well. This refutes a minimum
over **all** alternative continuations, not only reuse of the displayed
word, and not only a bounded-clock approximation. It does not refute all
possible adaptive frontier rules or every precision/width pair.


## Controls and standing

This is a positive3x+1 construction and exact finite induction. It asserts
no terminating behavior for the3x-1 or5x+1 maps and does not remove their
cycles. Every q in the avoidance cover is an ordinary positive integer,
with its entire checked prefix and a strictly smaller integer endpoint.
The bounded-odd-depth repair and its control tests are recorded in the
research account. The two computational methods are author checks, not
independent tier1 review. The source z itself has an easy forward descent;
the result concerns the proposed inverse-frontier selector.
