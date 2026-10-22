---
name: theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs
title: Exact h55 numerical inputs
desc: |
  Complete ordered h55 PINCH-complement inputs with 3,841,302 exact DIP/BUDGET
  witnesses, a separately computed congruence census, rejection controls,
  reproducible construction, and explicit incomplete-input semantics.
tags: []
sources: []
created: 2026-09-13T04:56:25Z
updated: 2026-10-19T19:53:44Z
---

# Exact h55 numerical inputs

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/_index|..]]

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/contract|contract]]: Exact h55 domain, shared numerical derivation, complete PINCH-complement
enumeration, DIP/BUDGET/S wire semantics, checker acceptance, bounded
discovery, incomplete custody, controls, and reproduction commands.

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/main.py|main.py]]: ...

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/test_execution.py|test_execution.py]]: ...

***

This input product retains all **3,841,302** candidates in the odd slice
`F < x <= F + 2^55`, where F = 11235001691093021257301. Every retained
candidate has an exact odd-orbit exclusion witness: **15 DIP and 3,841,287
BUDGET**, with no survivors and maximum witness depth **177**. The remaining
18,014,398,505,640,682 odd integers are excluded by the safe PINCH condition.

The [computational contract](contract.md) specifies the input format,
coverage, numerical premise, witness meanings, and failure behavior. The
[L369 proof supplies PINCH and DIP/BUDGET soundness](../../../_proof.md);
the numerical constants are rederived from the two shared source files in the
repository tree. The new generator and its separate checker are
author-recorded evidence, with no independent verification tier. This slice
is inside L369's existing 2^58 interval and does not extend its range.

The [metadata](assets/case_2e55.json) and
[compressed witness stream](assets/case_2e55.tsv.gz) are the actual numerical
inputs for a symbolic certificate consumer. A consumer must check their exact
content and complete membership in addition to binding their stored bytes.
These per-integer witnesses do not measure symbolic compression or establish a
bound on the number of symbolic objects needed.

From the repository root, with the repository-local environment installed:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/main.py
```

The default command replays all retained witnesses, compares the complete
ordered band and exact-z streams, rejects 28 planted faults, tests refusal
under Python optimization, and compares both legacy witness prefixes literally.
It takes about a minute on a contemporary workstation. `--quick` checks the
complete candidate census and short rejection controls, but does **not** replay
all retained witnesses. Every invocation runs to completion or stops on a stop
file (`--stop-file PATH`, checked before each child launch); interrupted work
is incomplete and is never reported as PASS.

To reconstruct the pair from source, choose a fresh destination directory:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/main.py --generate --output-dir wiki/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/output/regenerated
```

The commands require a POSIX system for process control.
Generation also requires a C11 compiler, GMP with `pkg-config`, and a platform
with 64-bit `unsigned long`; replay uses Python and the retained numerical source.
The generator first checks the complete dual census, then discovers witnesses,
replays them in a separate checker process, and publishes the pair together by
one directory rename. It refuses an existing destination. Construction takes
about a minute on the measured workstation; allow several minutes elsewhere.
Intermediate files and incomplete prefixes stay under ignored `output/`.

The [process runner](util/execution.py) protects receipt and diagnostic setup
after child creation. An execution event is `closed` only after the direct
child is reaped and its dedicated process group is observed absent, including
members surviving the leader. Failed creation or unobserved custody retains
an unknown disposition. Cleanup allows two seconds after TERM and two more
after KILL; interrupted work remains incomplete.
The [bounded process controls](test_execution.py) exercise injected receipt,
diagnostic and signal failures, unknown custody, and an exited leader with a
surviving group member. They perform no numerical census or witness discovery:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/test_execution.py
```

The optional `--legacy-source` argument takes a historical runner file for
the same injected receipt failure; the outer test guard closes that deliberately
exposed fixture. `--report` retains exact source hashes and process observations.
