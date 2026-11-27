---
name: research/models_computation/weak_proper_interpretations/positive_core_reading/evidence
desc: |
  Preserved subject extracts, section and cut provenance, and exact independent
  finite stress checks for the focused positive-core reading.
tags: []
sources: []
created: 2026-10-26T22:59:08Z
updated: 2026-10-26T22:59:08Z
---

# research/models_computation/weak_proper_interpretations/positive_core_reading/evidence

[[research/models_computation/weak_proper_interpretations/positive_core_reading/_index|..]]

[[research/models_computation/weak_proper_interpretations/positive_core_reading/evidence/verify/_index|verify/]]: Standard-library exact stress checks for finite phases, canonical products,
CRT prefixes, hidden Perron modes, stable images and the no-core boundary.

***

The [report](../report.md) supplies the universal mathematical reasoning.
The nine extracts under `assets/subject/` preserve the examined mathematical
text without modification. Their [manifest](assets/subject/manifest.json)
records source-relative paths, extraction time, sections and cuts. These
snapshots identify the subject independently of changes to live claim pages.

The standing-table snapshot is retained as `supporting_standing_rows.txt`,
keeping its original relative Markdown links inert. The manifest records the
filename mapping; the snapshot's bytes are unchanged.

The [independent program](verify/independent_checks.py) uses only Python's
standard library, exact integers and `fractions.Fraction`. It defines all its
finite inputs in the program; no installed repository module, author checker,
network input, private file or cached output is needed. From the repository
root, run:

```sh
env -u PYTHONPATH uv run --no-sync python -I -S wiki/research/models_computation/weak_proper_interpretations/positive_core_reading/evidence/verify/independent_checks.py
```

The default is the complete finite check. It checks 510 phase-sensitive word
products, 511 nonconstant polynomial word profiles, 3,984 finite CRT/prefix
instances, a hidden peripheral Jordan mode, both repeated stable-image
reductions, the supplied moving-image boundary and three bounded-cycle
controls. Expected runtime is under a minute. Every failed obligation raises
an exception; successful completion exits zero. The launch check requires
isolated mode, disabled site initialization and no checkout path in `sys.path`.

The deliberately corrupted order-five tuple is a failing input, not a second
accepted model. This command must exit nonzero with a carry-equality failure,
including when Python optimization is enabled:

```sh
env -u PYTHONPATH uv run --no-sync python -I -S -O wiki/research/models_computation/weak_proper_interpretations/positive_core_reading/evidence/verify/independent_checks.py --mutate-phase
```

The checked program is a retained independent verification leg. It is not a
proof by finite enumeration of L5330 and is not enrolled in the ordinary
repository gate. No claim tier follows from its exit status. The finite
computations and the mathematical arguments in the report have separate scopes.
