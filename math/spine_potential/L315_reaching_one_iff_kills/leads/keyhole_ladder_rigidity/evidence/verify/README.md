---
name: spine_potential/L315_reaching_one_iff_kills/leads/keyhole_ladder_rigidity/evidence/verify/README
title: Independent keyhole-rigidity verification harness
desc: |
  Rerun and discipline notes for the adopted rigidity verification
  harness: the exact command for main.py (the vehicle's run_all.py) and
  the eight independent legs, the frozen pin they attack, the
  exact-integer/Fraction arithmetic discipline, the structurally
  disjoint interval/lattice leg design, and the negative controls that
  make each leg fail.
tags: []
sources: []
created: 2026-08-05T00:00:00Z
updated: 2026-08-05T00:00:00Z
---

# Independent keyhole-rigidity verification harness

This harness belongs to verify vehicle `main.collatz.port.verify_rigidity`.
It attacks the `keyhole_ladder_rigidity` lead card and evidence tree frozen
at commit `a765a146c9ce460af63d4f3568339b40999d2188`.  It does not import or
execute author code.

## Exact rerun

Adopted home (this directory; `main.py` is the vehicle's `run_all.py`
byte-unchanged apart from its filename). From this directory:

```sh
python3 main.py
```

The aggregate runs every leg twice.  The ordinary run must exit zero.  Its
`--negative-control` run deliberately corrupts a load-bearing boundary or
identity and must exit nonzero; a surviving mutation fails the aggregate.
Each leg's module docstring names the corrupt input and the check expected to
fail, and each leg has a 300-second subprocess bound in `main.py`.  The
`leg_evidence_coverage.py` leg re-archives the frozen pin from git history,
so it runs from any checkout of this repository.  The steward's preserved
transcripts remain with the vehicle's committed seed tree in branch history;
the report of record beside this file quotes every verdict row.

## Arithmetic discipline

The harness uses only Python's standard library.  All mathematical decisions
use integers or `fractions.Fraction`; no floating-point comparison occurs.

## Structurally disjoint legs

The structurally disjoint reproduction leg is `leg_fiber_interval.py`.
The author's route enumerated every seed at fixed moduli and bucketed residue
tuples.  This leg instead solves

```text
h = floor(D R / 2^A),        r == -2^A h (mod D)
```

for `h`, then reconstructs the complete fiber from two exact ceiling
divisions.  It includes `A=11`, outside the author's fixed exhaustive moduli,
and a 149-bit endpoint probe.  A seed-table off-by-one, wraparound, or scan
truncation cannot be shared with this lattice/interval derivation.

`leg_chaining.py` also records the decisive C4 attack: noninjectivity of a
coordinate does not logically imply noninvariance of a predicate, and the
frozen card supplied no witness or theorem establishing the asserted
"Collatz-truth is not invariant" step.

`leg_evidence_coverage.py` is the C7 killing exhibit.  It independently
extracts the frozen author bytes with `git archive` and AST-parses both
drivers.  It verifies that the frozen sharp driver's purported whole-spine
L** omits five rungs in `main.py`'s pinned `SPINE`, and that the frozen
card's advertised `evidence/main.py` rerun never invokes
`question3_sharp.py`.  (Both defects were repaired by the owning lane after
grading; the leg attacks the pin, not the working tree, so it stays green.)
