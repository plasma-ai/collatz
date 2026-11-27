---
name: theory/models_computation/source_elimination/L12443_negative_carry_completion/evidence
title: "Exact evidence for L12443"
desc: "Checks the complete finite-region certificate, small terminal range, Cantor macros and actual escape and price failures."
tags: []
sources: []
created: 2026-10-29T22:55:00Z
updated: 2026-10-29T23:24:41Z
---

# Exact evidence for L12443

[[theory/models_computation/source_elimination/L12443_negative_carry_completion/_index|..]]

[[theory/models_computation/source_elimination/L12443_negative_carry_completion/evidence/main.py|main.py]]: ...

***

Checks all edges of the retained 328-state potential/affine-bound
certificate, all ordinary inputs through 242, the complete 719 calibration,
18 Cantor macro words, actual packet exits and reanchoring price, and four
full sign/multiplier controls. Runtime below two seconds.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12443_negative_carry_completion/evidence/main.py
```

The program uses exact integers and fractions and fails on exhausted bounds
or mismatched witnesses. It writes no files. Its mathematical scope is the
stated finite check, with the infinite bridge supplied by the proof page.
No independent verification or formal tier is claimed.
