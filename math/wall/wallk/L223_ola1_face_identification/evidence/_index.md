---
name: wall/wallk/L223_ola1_face_identification/evidence
desc: |
  Machine evidence for L223: exact P2/P3 periodicities, the suffix
  margin identity and annotation formula at every census step (1073
  chains, 5370 steps at full caps), the face theorem through the
  k = 8 transfer table with exact escalations and the loud tie
  fence, the window lemma on realized suffixes and on free words
  with index wrap, depth uniformity on the freshly regenerated
  table, the sign-at-the-index counts (8192/8192 cells, 5289/5370
  steps), and the table artifact written to output/.
tags: []
sources: []
created: 2026-07-23T21:05:00Z
updated: 2026-07-28T10:09:56Z
---

# wall/wallk/L223_ola1_face_identification/evidence

[[wall/wallk/L223_ola1_face_identification/_index|..]]

[[wall/wallk/L223_ola1_face_identification/evidence/main.py|main.py]]: Exact
integer verifier (deterministic, ~0.1 s): the P2 tower and ord_{2^k}(3)
orders with the P3 orders, the suffix margin identity and annotation formula
at every step of every census chain (full caps: 1073 chains, 5370 steps,
both signs), the face theorem through the k = 8 transfer table with exact
escalations and the loud tie fence, the window lemma on all realized
suffixes and on 496 free words including index wrap, depth uniformity on the
freshly regenerated table, the sign-at-the-index counts (8192/8192 cells,
5289/5370 steps), and the round-tripping table artifact in output/.

***

`main.py` (shared tools harness, exact integer arithmetic,
deterministic, exit 0 = green; `--quick` ~0.1 s over caps r <= 6,
E <= 16, 13 checks; full ~0.1 s over the claim's caps r <= 8,
E <= 20, 14 checks) checks, in order: the census enumeration (full
caps: 475 chains at c = +1, 598 at c = -1); the exact P2 tower
v_2(3^(2^j) - 1) = j + 2 and orders ord_{2^k}(3) = 2^(k-2) for
k = 3..14; the exact P3 orders ord_{3^j}(2) = 2*3^(j-1) for
j = 1..9; the suffix margin identity 3^m v_t + c rho_t = 2^(S_t)
with rho_t odd at every step of every chain, both signs; the
annotation formula v_2(v_t + 1) = v_2(2^(S_t) + D_t) with D_t even
at every step; the face theorem via the k = 8 table -- every
min/tie/flag path agrees with the true annotation and escalations
recompute exactly (full caps: min-path 5369, tie-path 0, flag-path
1), with the loud fence check that the tie path is unexercised
in-caps; the window lemma on every realized suffix at k in {6, 10}
(full caps: 10740 suffix checks); the window lemma on 496
deterministic free words including 8 with m >= 2^(k-2), where the
periodic index wraps (word-level scope); depth uniformity -- the
identical table object serves the shallow and deep bands (full:
r <= 4 with 1357 steps, r >= 7 with 1731 steps; quick shrinks the
bands to r <= 3 / r >= 5), the table regenerated from scratch on
every run; the forced one-bit
skeleton (8192/8192 cells sign-differ) together with the realized
counterfactual count (full: 5289/5370 steps read differently under
the flipped index sign at fixed word data); and the k = 8 table
artifact written to `output/transfer_table_k8.json` with a
semantics header, round-tripping on re-read. The artifact is
regenerated on every run -- nothing under `output/` is hand-placed.
