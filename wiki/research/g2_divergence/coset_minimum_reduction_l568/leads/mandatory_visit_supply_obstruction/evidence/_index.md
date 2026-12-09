---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/mandatory_visit_supply_obstruction/evidence
desc: |
  Five exit-bound legs: the exhaustive census over all 2048 threads
  (the three full height-window censuses, the joint
  class/sheet/dip/read tables, the thread sweep, the witnesses
  end-to-end), an independent modular replay computing every aggregate
  a second way, five named census mutation controls each of which must
  die, the all-visits recount producing the 83 (with witness pins), and
  the recount's own planted quantifier-collapse control.  main.py
  dispatches all five.
tags: []
sources: []
created: 2026-07-31T22:34:59Z
updated: 2026-12-09T06:13:26Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/mandatory_visit_supply_obstruction/evidence

[[research/g2_divergence/coset_minimum_reduction_l568/leads/mandatory_visit_supply_obstruction/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/mandatory_visit_supply_obstruction/evidence/all_visits_recount.py|all_visits_recount.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/mandatory_visit_supply_obstruction/evidence/independent_verify.py|independent_verify.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/mandatory_visit_supply_obstruction/evidence/main.py|main.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/mandatory_visit_supply_obstruction/evidence/mandatory_visit_census.py|mandatory_visit_census.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/mandatory_visit_supply_obstruction/evidence/mutation_controls.py|mutation_controls.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/mandatory_visit_supply_obstruction/evidence/verify/_index|verify/]]: The independent blind-verifier refutation harness for the
supply-persistence commission (this card whole, and clauses 1-4 of
zero_read_depth_persistence), preserved runnable: four exit-bound
legs recompute the lowest-endpoint pinch and its sharp witnesses,
the 1968-head tape family and depth rows, the 100/92/83
two-quantifier split with both terminating witnesses, and the
parity-cylinder/nonlocal-selection inference.  Exact integer
arithmetic throughout; exit 0 = all four legs pass.

***

Exact standard library integer arithmetic throughout; every printed
claim is exit-determining; no floating-point value decides any verdict.

- `mandatory_visit_census.py` — the exhaustive census: all 2048 threads
  of `F`; the three full height-window censuses with 296 nonzero joint
  `(class, sheet, dip endpoints, read endpoints)` rows and their digests;
  the thread sweep (admissible 100, designated zero-read 92, ambient
  designated zero-read 1973, sheet patterns, read histograms); and the
  all-plus / all-twin witnesses end-to-end (seeds, steps, designated
  bases, per-visit read-freeness).  `MANDATORY VISIT CENSUS: PASS
  checks=42`.
- `independent_verify.py` — the independent modular replay: recomputes
  every census aggregate from the closed form `B_h = [b 2^{-h}]_D` and
  separate sheet code, agreeing cell by cell.  `INDEPENDENT MODULAR
  REPLAY: PASS checks=27`.
- `mutation_controls.py` — five named census mutations (`threshold_half`,
  `sheet_collapse`, `read_top_zero`, `proxy_odd`, `thread_stride`), each
  of which must die while the baseline survives.  `MUTATION CONTROLS:
  PASS killed=5/5`.
- `all_visits_recount.py` — the second quantifier, produced rather than
  quoted: walks each admissible orbit from `N = 2M` to 1, evaluates reads
  at EVERY state of height 19, 13 or 12, and pins admissible 100 /
  designated 92 / all-visits 83, the strict-subset relation, the witness
  memberships, the all-twin bases `(2517, 797, 1770)`, and the step
  counts 90 and 24.  `ALL-VISITS RECOUNT: PASS checks=8`.  Its planted
  `--mutate designated_only` control collapses the recount to the
  designated quantifier and must FAIL (83 becomes 92).

Re-run: `uv run --no-sync python wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/mandatory_visit_supply_obstruction/evidence/main.py` (optionally `--output-dir OUT`); each leg can
also be run alone.  The full battery runs in about two minutes on one
core.
