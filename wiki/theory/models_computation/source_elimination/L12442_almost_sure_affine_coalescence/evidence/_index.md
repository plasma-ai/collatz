---
name: theory/models_computation/source_elimination/L12442_almost_sure_affine_coalescence/evidence
title: "Exact evidence for L12442"
desc: "Checks native transitions, explicit carry-decrease words, holding-time identities and complete control cycles."
tags: []
sources: []
created: 2026-10-29T22:55:00Z
updated: 2026-10-29T23:24:41Z
---

# Exact evidence for L12442

[[theory/models_computation/source_elimination/L12442_almost_sure_affine_coalescence/_index|..]]

[[theory/models_computation/source_elimination/L12442_almost_sure_affine_coalescence/evidence/main.py|main.py]]: ...

***

Checks the native normalized transitions, 100000 explicit carry-decrease
words, 9184 exact holding-time identities and the complete controls. These
are finite interfaces of the prose hitting proof. Runtime below two seconds.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12442_almost_sure_affine_coalescence/evidence/main.py
```

The program uses exact integers and fractions and fails on exhausted bounds
or mismatched witnesses. It writes no files. Its mathematical scope is the
stated finite check, with the infinite bridge supplied by the proof page.
No independent verification or formal tier is claimed.
