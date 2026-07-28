---
name: wall/wallk/L564_backward_walk_duality_certificates/leads/walk_survival_reformulation/evidence
desc: |
  Runnable check for the walk-survival reformulation: the
  reverse-reading mechanism by full enumeration at every tau <= 12
  (8,190 words, zero mismatches), and the census minimum re-derived
  by integer walk-survival records against L564's committed
  min-off-stem column (31 rows MATCH, tau = 1 vacuous by the
  y < 3^tau side condition). Exit 0 = green; pure stdout, writes
  nothing; runtime well under a minute.
tags: []
sources: []
created: 2026-07-27T14:31:14Z
updated: 2026-07-27T14:31:14Z
---

# wall/wallk/L564_backward_walk_duality_certificates/leads/walk_survival_reformulation/evidence

[[wall/wallk/L564_backward_walk_duality_certificates/leads/walk_survival_reformulation/_index|..]]

[[wall/wallk/L564_backward_walk_duality_certificates/leads/walk_survival_reformulation/evidence/main.py|main.py]]: The
check entry point: runs both legs and fails if either does.

***

The lead's runnable check, under the standard evidence contract:
deterministic, states what it checks, exit 0 = green. Two legs, both
exact integer arithmetic, pure stdout:

- `util/mechanism_check.py` — the reverse-reading identity, exhaustive
  at every `tau <= 12`: the walk started at `rep_{3^tau}(gamma_w)` takes
  minimal exponents `a_tau, ..., a_1` in exactly that order. Printed
  output to read: `words checked: 8190;  mismatches: 0` and
  `RESULT: PASS`.
- `util/check_walk_reformulation.py` — the census re-derivation:
  survival records of the integer walk scanned over `y in [3, 2*10^6]`,
  compared against the committed min-off-stem column of
  L564's `evidence/output/census_table_full.txt` (read at its tracked
  path, cite-never-copy). Printed output to read:
  `rows compared: 31   MATCH: 31   MISMATCH: 0   VACUOUS: 1` and
  `RESULT: PASS`. The single VACUOUS row is `tau = 1`, where the
  identity's `y < 3^tau` side condition empties both sides (both
  length-1 words are the stems); the comparison implements the side
  condition rather than special-casing the depth.
