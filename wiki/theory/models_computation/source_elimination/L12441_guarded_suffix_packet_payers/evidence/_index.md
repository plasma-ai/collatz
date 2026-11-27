---
name: theory/models_computation/source_elimination/L12441_guarded_suffix_packet_payers/evidence
title: "Exact evidence for L12441"
desc: "Replays both guarded suffixes, the full source divisor and prices, and the canonical nonpower entrance."
tags: []
sources: []
created: 2026-10-29T22:55:00Z
updated: 2026-10-29T23:24:41Z
---

# Exact evidence for L12441

[[theory/models_computation/source_elimination/L12441_guarded_suffix_packet_payers/_index|..]]

[[theory/models_computation/source_elimination/L12441_guarded_suffix_packet_payers/evidence/main.py|main.py]]: ...

***

Checks both retained suffix words at two representatives of each guard,
the full source divisor and prefix, canonical power/nonpower prices, and all
four complete control cycles. Expected runtime below two seconds.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12441_guarded_suffix_packet_payers/evidence/main.py
```

The program uses exact integers and fractions and fails on exhausted bounds
or mismatched witnesses. It writes no files. Its mathematical scope is the
stated finite check, with the infinite bridge supplied by the proof page.
No independent verification or formal tier is claimed.
