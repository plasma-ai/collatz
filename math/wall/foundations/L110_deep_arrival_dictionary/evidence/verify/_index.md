---
name: wall/foundations/L110_deep_arrival_dictionary/evidence/verify
desc: |
  Independent second verification route for L110: an own-design
  rational-germ sweep (21020 arrivals at denominators q > 1,
  checking lock, floor, and ceiling where the main suite's q = 1
  checks are definitional) plus the BP^k BM^k supersession family
  realizing v_2(x_k - 1) = 2k + 1 -> infinity, certifying that
  clause (iv)'s deferral to L155 is forced. Shares no code with
  main.py; same law (deterministic, exact arithmetic, exit 0).
tags: []
sources: []
created: 2026-07-24T00:00:31Z
updated: 2026-07-24T00:03:17Z
---

# wall/foundations/L110_deep_arrival_dictionary/evidence/verify

[[wall/foundations/L110_deep_arrival_dictionary/evidence/_index|..]]

[[wall/foundations/L110_deep_arrival_dictionary/evidence/verify/main.py|main.py]]:
Own-design rational-germ sweep at denominators q in {3, 5, 7, 9,
11, 25}: at every arrival it verifies the lock equality computed
both ways, divisibility, the cap chain, the germ-sign floors and
caps, and the unconditional ceiling (iii)(b) — the one machine
check of the ceiling at q > 1 germs, where ../main.py works at
integer germs only. Also rebuilds the supersession witness family
(expanding charter words with v2(x_k - 1) -> infinity against the
bounded orbit 1 -> 4 -> 2), certifying that clause (iv)'s deferral
to L155 is forced; exact integer/Fraction arithmetic,
deterministic.

***

`main.py` is the verification campaign's own-design leg, adopted
runnable under the anatomy's second-route provision. It exercises
the statement's full rational-germ generality — the stratum where
`../main.py` is definitional — and independently re-derives the
supersession witness family. Run it exactly like a main evidence
leg: `--quick` (~0.05 s) or full (~0.1 s); exit 0 = green. It is
a frozen verification record: per-commit batteries run the
primary `main.py` only, and this leg re-runs at the ceremonies
that touch the claim.
