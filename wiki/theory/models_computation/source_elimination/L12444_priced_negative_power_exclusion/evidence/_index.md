---
name: theory/models_computation/source_elimination/L12444_priced_negative_power_exclusion/evidence
title: "Exact evidence for L12444"
desc: "Replays all 106 canonical heads below 320 and the complete residual negative-exponent prelude domain."
tags: []
sources: []
created: 2026-10-29T22:55:00Z
updated: 2026-10-29T23:24:41Z
---

# Exact evidence for L12444

[[theory/models_computation/source_elimination/L12444_priced_negative_power_exclusion/_index|..]]

[[theory/models_computation/source_elimination/L12444_priced_negative_power_exclusion/evidence/main.py|main.py]]: ...

***

Completely replays all 106 cheaper canonical heads below 320, the
source 719 and the only three possible rational preludes. Checks retained
literal words and all four complete controls. Runtime below one second.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12444_priced_negative_power_exclusion/evidence/main.py
```

The program uses exact integers and fractions and fails on exhausted bounds
or mismatched witnesses. It writes no files. Its mathematical scope is the
stated finite check, with the infinite bridge supplied by the proof page.
No independent verification or formal tier is claimed.
