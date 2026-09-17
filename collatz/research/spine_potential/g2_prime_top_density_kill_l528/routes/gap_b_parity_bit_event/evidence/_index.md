---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_b_parity_bit_event/evidence
desc: >
  main.py is the route's green gate. util/ carries the primary exact
  probes for (T3b)–(T16), including T16's deposit-ledger and
  post-verification repair drivers with five mutation teeth, beside the
  corner-reduction bank's 14-tooth run_mutations battery for
  (T11)-(T13). verify/t16_salvage/ is the shared-nothing exact
  cylinder/carry/forecast and reduced-value audit with five
  discriminating witnesses. Every driver takes an explicit scratch
  output destination; committed outputs carry no evidentiary weight.
tags: []
sources: []
created: 2026-07-31T15:21:56Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_b_parity_bit_event/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_b_parity_bit_event/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_b_parity_bit_event/evidence/main.py|main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_b_parity_bit_event/evidence/verify/_index|verify/]]: Independent verification paths for the GAP-B route.  The T16 salvage
package rebuilds the cylinder, tape carry, Phi, raw carry, forecast, and
reduced value ledger without importing the primary probe.

***

util/ holds the primary probes and verify/ the shared-nothing
rebuilds; main.py gates the subject. Point every driver at a scratch
output destination and require exit 0 — committed outputs carry zero
evidentiary weight.

File names. The route's own counterexample driver
`util/pool8_counterexample_check.py` is filed as
`util/verifier_counterexample_check.py`, named for the batch verification it
re-implements; its `--run-stamp` option and the `run_stamp` field of its JSON
record are dropped. The `util/t16_run_mutations.py` and
`util/deposit_ledger_probe.py` drivers and the `verify/t16_salvage/` legs drop
the same option and field.
