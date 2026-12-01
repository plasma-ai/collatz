---
name: theory/models_computation/non_well_founded_loop_exclusion/L13517_signed_loop_certificate_obstruction/evidence
desc: |
  Exact checks of the finite facts of the proof: the numeral system and
  its derivations, the orbit segments and rule counts of the three direct
  proofs, the matrix tests of dimension four on every support, the packet
  of section 4, the examples and the three control systems, and a search
  of two small boxes by a solver.
tags: []
sources: []
created: 2026-12-01T01:55:02Z
updated: 2026-12-01T02:14:21Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L13517_signed_loop_certificate_obstruction/evidence

[[theory/models_computation/non_well_founded_loop_exclusion/L13517_signed_loop_certificate_obstruction/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L13517_signed_loop_certificate_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/models_computation/non_well_founded_loop_exclusion/L13517_signed_loop_certificate_obstruction/evidence/main.py

Exit status 0 means every check passed. All arithmetic is exact, in
integers and rationals. The last check uses a solver on bit-vectors and
is left out under `--quick`.

**What the checks can and cannot show.** The claim is about every
assignment in every dimension, and no finite run tests it. Sections 2
to 6 of the [proof page](../_proof.md) are limiting arguments; of them
the run checks only the finite facts they state: the inverse blocks,
the packet and its carries, the numerical inequalities, and formulas (3)
and (4) on sampled parity words. For the three direct proofs the run
checks every finite fact: each displayed orbit segment, each table of
rules, each count, and the identities of sections 7, 8 and 9 on random
assignments. The case analysis of section 9 on the supports of a matrix
is an argument; the run samples natural matrices on each of the 512
supports and finds that each passes one of the two tests. The solver
check searches two boxes in dimension two and says nothing outside them.
