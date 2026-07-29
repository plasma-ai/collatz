---
name: wall/wallb/d2_d3/L198_coupled_perk_sweep/evidence/verify
desc: |
  Adopted keeper harness from the fresh-context whole-row
  verification of L198 (charged to refute; verdict
  refutation-failed): three structurally disjoint reproductions of
  the coupled per-K sweep — closed-form by-K enumeration, a
  bit_length-schedule orbit route, first-principles LTE valuations
  to j = 3000 with tight cases, and cone-admissible survival
  domination with explicit n0 to K = 2000 — plus the author-evidence
  rerun from pinned bytes. Exit 0 = all legs green.
tags: []
sources: []
created: 2026-07-27T14:40:00Z
updated: 2026-07-27T14:32:30Z
---

# wall/wallb/d2_d3/L198_coupled_perk_sweep/evidence/verify

[[wall/wallb/d2_d3/L198_coupled_perk_sweep/evidence/_index|..]]

[[wall/wallb/d2_d3/L198_coupled_perk_sweep/evidence/verify/README.txt|README.txt]]:
harness overview: rerun instructions, the exact-arithmetic discipline,
per-leg route summaries, and the MUTATE=1 red-under-mutation contract.

[[wall/wallb/d2_d3/L198_coupled_perk_sweep/evidence/verify/leg1_closedform_by_K.py|leg1_closedform_by_K.py]]:
structurally disjoint reproduction enumerating by K: traversing anchors
derived from the fiber inequalities solved at the boundaries, every window
quantity from the closed form x_j = 3^j 2^(t-j) - 1; no orbit iteration,
no k search.

[[wall/wallb/d2_d3/L198_coupled_perk_sweep/evidence/verify/leg2_simulation_scan.py|leg2_simulation_scan.py]]:
exhaustive t-scan (t <= 60) by direct orbit simulation with a third
schedule primitive (bit_length plus integer division); cross-checks leg 1
and the statement's traversal sets and response vectors.

[[wall/wallb/d2_d3/L198_coupled_perk_sweep/evidence/verify/leg3_lte_firstprinciples.py|leg3_lte_firstprinciples.py]]:
LTE closed forms by direct big-integer valuation to j = 3000 and the
symbolic bound in exact integer form 2^v <= 4(K+1), with the K + 1 = 2^s
tight cases confirmed to bite.

[[wall/wallb/d2_d3/L198_coupled_perk_sweep/evidence/verify/leg4_survival_cone.py|leg4_survival_cone.py]]:
the c = 1 survival clause: both interior points against every constraint
of the L301(ii) cone, Delta R <= -1 along the coupled sequence to
K = 2000, and the domination clause on adversarial weight families with
the explicit n0 asserted.

[[wall/wallb/d2_d3/L198_coupled_perk_sweep/evidence/verify/report.txt|report.txt]]:
the verifier's graded report: verdict refutation-failed on the
mathematics, the dual-reading dependency check on L196, and findings
F-1 to F-5.

[[wall/wallb/d2_d3/L198_coupled_perk_sweep/evidence/verify/run_all.sh|run_all.sh]]:
runs legs 1-4, re-runs each under MUTATE=1 asserting it goes red, and
replays the author evidence verbatim from pinned bytes in an isolated
venv; exit 0 = all legs green.

***

**Provenance.** Written by an isolated fresh-context verifier
commissioned to refute the whole displayed L198 statement at frozen pin
`9c3fef71fe7d43a7af769ad3548a15c6e2575d9d`, reading committed bytes only
(`git archive` from the pin, never a working tree), with an empty
subscription table and zero inbox arrivals for its whole life to verdict.
Adopted here verbatim by the commissioning manager, with two
location-adaptations: the repo root is resolved via
`git rev-parse --show-toplevel` where the seed layout used a relative
climb, and the printed rerun instructions (`README.txt` and
`run_all.sh`'s header comment) name the adopted committed path where
the seed named the verifier workspace path. The graded report is
preserved beside the legs as `report.txt`.

**What it re-establishes.** Exact traversal completeness at the fiber
boundaries for all three s1 schedules (three independent routes agreeing
on the traversal sets and response vectors); the LTE closed forms by
direct valuation with the tight cases K + 1 = 2^s; survival
satisfiability inside the alpha = 0 cone at both interior points with
cone admissibility checked against the pinned cone and domination with
an explicit n0 asserted to K = 2000; the c = 2 non-instantiation; and
the author evidence green from pinned bytes. Each leg names its failing
inputs and goes red under one-constant mutation.

**Verdict context.** The verification verdict is refutation-failed on
the mathematics; the report's dependency check files dual readings — the
c = 1/2 FAIL clause consumes L196, which stands at tier 0 in the live
ledger, so the row's audit does not pass (e) at the current state and
L198 remains at tier 0. The report (`report.txt`) carries findings
F-1–F-5 (provenance, narrative, an erratum in `_proof.md`'s anchor
formula, the refuted-row "(L301)" descriptor, a notation collision) —
none felling the mathematical content.

**Running it.** `bash run_all.sh` (exit 0 = all legs pass; exact integer
arithmetic on every claim-bearing path; per-leg rerun instructions in
`README.txt`).
