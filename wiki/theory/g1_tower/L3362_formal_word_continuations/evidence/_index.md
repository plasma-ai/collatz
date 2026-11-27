---
name: theory/g1_tower/L3362_formal_word_continuations/evidence
desc: "Whole-prefix envelopes, controls and exact first parity disagreements."
tags: []
sources: []
created: 2026-10-27T15:56:59Z
updated: 2026-10-27T15:56:59Z
---

# theory/g1_tower/L3362_formal_word_continuations/evidence

[[theory/g1_tower/L3362_formal_word_continuations/_index|..]]

[[theory/g1_tower/L3362_formal_word_continuations/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g1_tower/L3362_formal_word_continuations/evidence/main.py`.
Exact Fraction arithmetic checks fourteen words: signed-three cycle
repetitions r=0,1,2,4,8,16; positive-five repetitions r=0,1,2,4,8;
and actual positive-three seed-27 prefixes ending at times 23,40,63.
Each is continued through depth twelve. Every state, original-prefix
affine map, full depth envelope, source sign/price condition and first
dyadic mismatch is recomputed. Expect a few seconds; only the repository
Python environment is needed. No reduced quick mode or cached success
is used. The infinite H1 and quantifier equivalence use the written
argument, not finite present-dominated tests.
