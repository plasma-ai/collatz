---
name: g1_tower/L580_bounded_bank_sunit_exclusion/leads/smooth_support_exclusion/evidence
desc: |
  Four exact-arithmetic legs: smooth_prime_price.py checks the
  four-term reduction, all 14 subsums, reconstruction, injection seam
  and pd/J bookkeeping on 1,807 dedup hops; staircase_completion.py
  certifies the near-critical staircase completions and lifts;
  independent_audit.py adversarially audits both result files (a
  dependent leg); independent_check.py re-derives everything on a
  disjoint battery including the full 2,177-event psi_O audit, the
  large-J staircase witnesses, and the O = 13 even-tail completion.
  main.py runs all four and exits 0 iff every RESULT GREEN prints.
tags: []
sources: []
created: 2026-07-30T15:57:22Z
updated: 2026-07-30T16:13:53Z
---

# g1_tower/L580_bounded_bank_sunit_exclusion/leads/smooth_support_exclusion/evidence

[[g1_tower/L580_bounded_bank_sunit_exclusion/leads/smooth_support_exclusion/_index|..]]

[[g1_tower/L580_bounded_bank_sunit_exclusion/leads/smooth_support_exclusion/evidence/main.py|main.py]]: ...

***

Run `python3 main.py` (no arguments; about a minute — the independent
re-derivation's 713,686-bit even-tail completion dominates; `--quick`
skips that leg). It launches the four `util/` legs with the running
interpreter, writes their JSONs under `output/`, and exits 0 only if
every leg prints `RESULT GREEN`.

Leg order and dependence, stated so nothing reads as more independent
than it is:

1. `util/smooth_prime_price.py` — the primary battery (odd seeds
   1..3000 plus fixed extras, deduplicated by source anchor; exact
   integers).
2. `util/staircase_completion.py` — the staircase certificate battery
   (actual completions `d_0 = 20, 40, 5`; cylinder lifts `10^{12}`,
   `10^{30}`; one executed `O = 3` even-tail completion). Consumed by
   the coset-codimension obstruction record on
   [[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/_index|L527's
   break_ledger_rate door]].
3. `util/independent_audit.py` — DEPENDENT on legs 1 and 2: it reads
   their result JSONs (`source_artifacts_pass`,
   `completion_output_rechecked`, and the finite-inverse check on the
   primary battery's 12-event `pd_event_samples` slice) while
   re-deriving the raw-hop algebra itself on its own 2,400-hop grid.
   Its mutation counters are executed mutants, `drop_constant_mutation`
   included (the four-term identity re-evaluated with the `−1`
   deleted).
4. `util/independent_check.py` — fully independent: fresh disjoint seed
   battery (odd 3001..4001 plus extras), own anchor/pd/clearance
   implementation, the full-event `ψ_O` audit (all 2,177 positive-J
   events — the honest coverage behind leg 3's 12-sample slice), the
   `pd(r+t) ⟺ t ≤ J` equivalence at every internal run index, large-J
   staircase witnesses (`maxJ = 24` at `d_0 = 200`, `maxJ = 77` at
   `d_0 = 1000`), and even-tail completions at `O = 8` and `O = 13`
   (the 713,686-bit seed, 713,706 steps to 1).

`output/` holds one run's artifacts as a courtesy snapshot, zero
evidentiary weight.
