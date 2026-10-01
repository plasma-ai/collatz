---
name: research/spine_potential/g1_tower_kill_l527/routes/tracking_dictionary_excess_census/evidence/verify/README
title: RECURRENCE independent attack harness
desc: |
  Exact rerun commands, the structural-disjointness rationale, and the
  named failing inputs of the independent recurrence legs: the exact
  reproduction, the deliberately red-capable as-stated nested-hit
  companion (green only under co-terminality), and the pinned-defect
  gating reproducer.
tags: []
sources: []
created: 2026-08-04T23:27:19Z
updated: 2026-09-05T00:54:50Z
---

# RECURRENCE independent attack harness

***

All decisions use Python integers or `fractions.Fraction`; no
floating-point value enters a claim-bearing check; stdlib only. Exact
reruns from the repository root:

```sh
python3 collatz/research/spine_potential/g1_tower_kill_l527/routes/tracking_dictionary_excess_census/evidence/verify/check_recurrence.py
python3 collatz/research/spine_potential/g1_tower_kill_l527/routes/tracking_dictionary_excess_census/evidence/verify/check_recurrence.py --scope-probe
python3 collatz/research/spine_potential/g1_tower_kill_l527/routes/tracking_dictionary_excess_census/evidence/verify/check_nested_hit_as_stated.py --coterminal
```

The as-stated companion is deliberately red-capable: its default mode
tests the nested-hit clause over ALL merely-forced nested windows and
must exit nonzero, its first printed counterexample being seed 7 with
`(t,L) = (0,2)`, `(t',L') = (1,2)`; the `--coterminal` mode imposes
the missing co-terminality condition and must exit zero:

```sh
! python3 collatz/research/spine_potential/g1_tower_kill_l527/routes/tracking_dictionary_excess_census/evidence/verify/check_nested_hit_as_stated.py
```

## Structural disjointness

The author starts from positive seeds, advances whole orbits, finds pd
pairs, and evaluates them. `check_recurrence.py` instead enumerates
words in reverse lexicographic order, constructs their cylinders by the
closed inverse residue, and checks the rational transfer identities
before realizing selected cylinders; its integer-wall leg includes
`2^N − 1`, `2^N − 3`, `2^N − 5` at `N = 32, 64, 96`. The nested-hit
companion enumerates positive seeds and all-odd windows directly rather
than using the author's pd-pair inventory, so it does not share the
author's pd-filter bug class.

## Named failing inputs

The sign control uses the one-letter word `(0)`, which refutes the
false sign `delta = +K_0`, and must exit nonzero:

```sh
! python3 collatz/research/spine_potential/g1_tower_kill_l527/routes/tracking_dictionary_excess_census/evidence/verify/check_recurrence.py --negative-control
```

## The pinned-defect gating reproducer

`audit_author_gating.py` takes an evidence directory, copies it to a
temporary tree, doubles the computed boundary-pair increment, and runs
the copied `main.py`. It exits 0 exactly while the ungated-count defect
reproduces — i.e. against the pre-repair evidence extracted from the
pin (`git archive aca633b3f2da7d2e677e98f97ccf10bf3372f157 -- <this
route's evidence path> | tar -x`). Against the live, repaired evidence
it goes red ("author driver rejected the mutation; defect repaired") —
that red is the repair's firing control, not a harness failure.
