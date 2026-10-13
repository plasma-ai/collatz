---
name: research/models_computation/carry_language_nonregular_l114/doors/nonregular_exact_tools
desc: |
  Open door: with every fixed-C carry-bounded language non-regular,
  the surviving route to coverage laws beyond fixed depth is exact
  machinery ABOVE regular — visibly-pushdown languages, algebraic
  or holonomic series, or another decidable class that can carry
  the level-j first-dip coverage data at carry budgets growing with
  depth. Nothing is known to place W^(C) or the coverage family in
  any such class; the door is a program, not a result.
tags: []
sources: []
status: open
created: 2026-07-23T17:20:00Z
updated: 2026-10-07T21:00:58Z
---

# research/models_computation/carry_language_nonregular_l114/doors/nonregular_exact_tools

[[research/models_computation/carry_language_nonregular_l114/doors/_index|..]]

***

**Open.**

**The question.** The theorem walls off regular tools at every
fixed carry budget: no DFA recognizes W^(C), so no
finite-congruence argument that runs through W^(C) itself can carry
first-dip coverage uniformly over depth at fixed C (L114 says nothing
directly about the coverage predicates' own regularity). What survives
is (a) the per-depth slice family — each depth-j slice is finite and
automatic — and (b) coverage statements whose budget C grows with j.
The open program: find an exact, decidable formalism strictly above
regular that recognizes W^(C) or the level-j coverage predicates directly —
candidates are visibly-pushdown languages (the s-walk is
height-like but the letter-1 map is affine, not push/pop),
algebraic or holonomic power series over the word algebra, and
weighted automata over an exact semiring.

**What is known.** The non-regularity mechanism constrains
candidates: the Nerode classes of W^(C) are separated by
thresholds with denominators m^t of unbounded exponent, so any
recognizing device must carry unboundedly fine m-adic data — a
finite stack alphabet over a fixed height profile does not
obviously suffice, and no visibly-pushdown recognition is known
even at C = 1. On the positive side, membership in W^(C) is
decidable by the integer carry walk, one integer update per
letter (the carries grow to O(|p|) bits), and the
per-depth data (endpoint tables, coverage counts) is effectively
computable, so the obstruction is uniformity, not computability.

**A published candidate coordinate system.** The shelves already
record one exact formalism pitched at this terrain:
[[../library/anashin_2011_van_der_put_automata/_index|the p-adic dynamics shelf records
Anashin's automata-finiteness criterion — when a 1-Lipschitz map
Z_p -> Z_p is the function of a finite automaton, read purely off
its van der Put coefficients]]. The criterion is
machine-independent: the van der Put coefficient language is an
exact coordinate system in which the finite-state boundary is
characterized by two conditions on the normalized coefficient
sequence (finitely many values, all rational, and a finite p-kernel,
Theorem 4.2), so it is a candidate carrier for exact data above that
boundary on this door's carry-walk terrain. The criterion speaks of
1-Lipschitz maps, not languages: no bridge from W^(C) to such a map
is known. Literature context only, consumed nowhere.

**Why it matters.** This is the only surviving route to
coverage-law statements beyond bounded depth on this frontier:
every regular-tools program at fixed C is closed by the theorem,
and growing-C statements need a formalism that tracks the growth.
A positive result here would graduate to its own claim.
