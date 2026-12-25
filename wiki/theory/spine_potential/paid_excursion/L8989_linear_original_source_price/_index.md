---
name: theory/spine_potential/paid_excursion/L8989_linear_original_source_price
desc: "Open source-linear bound for every prefix before the original coefficient dip."
tags: []
sources: []
id: L8989
statement: |
  For every positive integer m and every integer 0<=u<sigma(m), where
  sigma(m) is the first time the shortcut 3x+1 coefficient lambda_u=3^o_u/2^u
  falls below one, lambda_u<=(m+1)(u+1).
status: open
depends_on: []
created: 2026-10-28T02:25:59Z
updated: 2026-12-24T10:51:36Z
---

# theory/spine_potential/paid_excursion/L8989_linear_original_source_price

[[theory/spine_potential/paid_excursion/_index|..]]

***

This predetermined finite original-source price would bound the paid maximum
at all horizons. Its necessity is not claimed. [[theory/spine_potential/paid_excursion/L8983_literal_source_carry_calculus/_index|The exact source-defect recurrence]]
encodes the inequality, but does not prove its sign. [[theory/spine_potential/paid_excursion/L8985_fixed_prefix_carry_envelope_barrier/_index|The carry-envelope barrier]]
and [[theory/spine_potential/paid_excursion/L8986_positive_restart_price_barrier/_index|the restart barrier]] refute specified attempts to prove it.
The alternative [[theory/spine_potential/paid_excursion/L8988_original_source_core_price/_index|source-core price]] is refuted; no implication from this open linear price to that distinct
price is claimed. The clock-relaxed [[theory/spine_potential/paid_excursion/L8996_calibrated_linear_source_price/_index|L8996]] also remains open.


## Verification

Open; no proof or verification tier is asserted. Finite witnesses are replayed by [[research/spine_potential/paid_excursion/evidence/_index|the shared exact evidence]], whose scope is finite. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/evidence/main.py`.

## Roadmap

The universal inequality remains open. [[research/spine_potential/paid_excursion/_index|The whole-target sketch]] keeps the missing original-source upper charge separate from these results.

The inequality implies the clock-free price L9002, by
[[theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/_index|L15002 (tier 0), which removes the clock factor]],
with exponent 39 and an explicit constant, or with exponent 19 and an
ineffective constant.
