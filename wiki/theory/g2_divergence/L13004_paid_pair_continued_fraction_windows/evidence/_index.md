---
name: theory/g2_divergence/L13004_paid_pair_continued_fraction_windows/evidence
title: "Evidence for L13004"
desc: "Regenerating exact checks for the declared scope of L13004."
tags: []
sources: []
created: 2026-10-30T12:18:36Z
updated: 2026-10-30T12:26:40Z
---

# Evidence for L13004

[[theory/g2_divergence/L13004_paid_pair_continued_fraction_windows/_index|..]]

[[theory/g2_divergence/L13004_paid_pair_continued_fraction_windows/evidence/main.py|main.py]]: ...

***

`main.py` compiles the retained C source into ignored `output/`, regenerates
both quotient tables, and runs the exact Python certificate checks. The
full run covers3648385 pairs and601 buckets through2405 bits, usually in about
a minute; `--quick` covers6363 pairs through101 bits only. Requires a C
compiler, pkg-config, GMP development files and the project Python environment.
All comparisons use integers; no floating logarithm decides a bound. The
entry point fails if compilation, pair coverage or a certificate test fails,
also under `python -O`. Generated maxima and binaries are not retained inputs.

The entry point and command are on the [claim card](../_index.md). The
continued-fraction reduction and finite-window scope are in the proof.
