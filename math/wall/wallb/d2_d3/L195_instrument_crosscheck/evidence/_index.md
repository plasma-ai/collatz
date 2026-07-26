---
name: wall/wallb/d2_d3/L195_instrument_crosscheck/evidence
desc: |
  Machine evidence for L195: the vendored fresh evaluator slice
  (map, nu2, window data with exact remainder, schedules, symbolic
  L3 arithmetic, kill-family constructors) cross-checked match-exact
  against the canonical evaluator, imported at run time from L167's
  evidence home (never copied) — 371 seeded-random + 192 kill-family
  windows, endpoint identity per random window, enclosure and
  schedule exactness. Exact arithmetic; quick = full, < 5 s.
tags: []
sources: []
created: 2026-07-24T02:19:15Z
updated: 2026-07-24T02:19:15Z
---

# wall/wallb/d2_d3/L195_instrument_crosscheck/evidence

[[wall/wallb/d2_d3/L195_instrument_crosscheck/_index|..]]

[[wall/wallb/d2_d3/L195_instrument_crosscheck/evidence/main.py|main.py]]:
Exact endpoint arithmetic and the core cross-check: match-exact
agreement of the fresh window evaluator with the canonical L167
evaluator on 371 seeded-random and 192 kill-family windows, plus the L3
enclosure, schedule exactness, and the endpoint identity.

***

One entry point, `main.py` (exit 0 = green): the full L195 battery in
exact integer arithmetic. `--quick` and the default full mode run the
identical battery (< 5 s): the whole check is endpoint arithmetic on
big ints, so nothing needs trimming. The canonical evaluator is
imported AT RUN TIME from L167's evidence home under `math/g0_cycles/`
— a deliberate, claim-bearing cross-estate read (never copied): the
claim is agreement between independently written evaluators, and
vendoring the canonical side would destroy its content.
