---
name: theory/g2_divergence/L873_bounded_depth_sat_face_identification/evidence
desc: |
  Exact controls for L873: pd times within floor(3B/2) steps of every
  time on complete convergent orbits with a full depth ceiling, and the
  tail-base product formula consumed through L785(c). Finite checks do
  not prove the clause or exclude any orbit.
tags: []
sources: []
created: 2026-10-20T23:14:52Z
updated: 2026-10-20T23:14:52Z
---

# theory/g2_divergence/L873_bounded_depth_sat_face_identification/evidence

[[theory/g2_divergence/L873_bounded_depth_sat_face_identification/_index|..]]

[[theory/g2_divergence/L873_bounded_depth_sat_face_identification/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python`.
The default and `--quick` runs have the same coverage: every `n` below
`2^12` whose complete orbit keeps every depth at most `B`, for
`B=1,...,4`, with the pinned counts 184, 768, 1727 and 2093. On these
orbits the future is known exactly, so the pd predicate is decided
without truncation, and every time is tested. The driver also checks that
every maximizer of `3d_(t+s)-2s` lies in the window and that the pd
predicate fails somewhere, and it compares the tail-base product formula
exactly on four orbits, including the even seed 40 before its first odd
point. It runs in a few seconds and writes no files.
