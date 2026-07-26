---
name: wall/wallk/L284_diagonal_exact_mu/evidence
desc: |
  Machine evidence for L284: the one-word diagonal cell with its
  realization and mu values, the geometric telescope, the forced-v_0
  uniqueness sweep over realized cells, the empty +1 diagonal with
  the entry-letter parity split, both ladder-rung forms at
  big-integer depth, and the sign-split off-diagonal cell replay
  with exact witnesses.
tags: []
sources: []
created: 2026-07-23T21:54:06Z
updated: 2026-07-23T21:54:06Z
---

# wall/wallk/L284_diagonal_exact_mu/evidence

[[wall/wallk/L284_diagonal_exact_mu/_index|..]]

[[wall/wallk/L284_diagonal_exact_mu/evidence/main.py|main.py]]: Exact-integer
checks: complete cell enumeration pinning the c = -1 diagonal to the all-ones
word with mu_-(r, r) = 3^r - 2^r for r <= 10, the telescope to r = 200,
forced-v_0 uniqueness over every realized word (r <= 5, E <= 12, both signs),
the empty c = +1 diagonal with the exact entry-parity face, the ladder-rung
identities to r = 400, and the off-diagonal sign-split exhibit at (2, 10).
~0.1 s quick, ~0.5 s full.

***

`main.py` (shared tools harness, exact integer arithmetic,
deterministic, exit 0 = green; `--quick` ~0.1 s with cell sweeps
r <= 4, E <= 10 and rungs r <= 100/30; full ~0.5 s with sweeps
r <= 5, E <= 12 and rungs r <= 400/60) checks, in order: the
c = -1 diagonal by complete cell enumeration at every r <= 10 --
exactly the all-ones word, realized by v_0 = 1 with the constant
chain at 1, mu values 1, 5, 19, 65, 211, 665, 2059, 6305, 19171,
58025 equal to 3^r - 2^r; the geometric telescope
sum 3^(r-t) 2^(t-1) = 3^r - 2^r at r <= 200; the forced-v_0
uniqueness sweep -- every realized word's start equals
(2^E - c rho)/3^r (full: 102 words, both signs); the empty +1
diagonal at every r <= 10 together with the exact entry-letter
parity split over realized cells (full: 48 words at +1 all even,
54 at -1 all odd, zero breaks); the ladder rung in both forms, by
big-integer algebra at r <= 400 and by direct word arithmetic on
the extended all-ones words at r <= 60; and the off-diagonal
(2, 10) replay -- mu_- = 11 against mu_+ = 7 with witnesses
(3, 7)/v_0 = 115 and (2, 8)/v_0 = 113 and realized rho sets
{11, 515} vs {7, 259}. Nothing is written to `output/`.
