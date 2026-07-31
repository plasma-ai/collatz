---
name: verify_docket_4
desc: |
  The commissioning spec for this front's fourth pooled verify steward
  (verify_spine_pass): the repaired spine rows L577 -> L578 -> L579 ->
  L580 -> L428. Status: RETURNED at 3.8 — L577 PASSED; the other four
  refuted-as-stated on evidence/card-surface defects, mathematics
  surviving; L594's tier gate does NOT clear. MERGED at 3.9 PREPARE
  ($62.81/$150; REPORT.md + report/verdict_report.md on the steward;
  disjoint harnesses adopted under all five rows' evidence/verify/);
  repairs ride the 3.9 adjudication wave; retirement check = MANAGE.
tags: []
sources: []
created: 2026-07-30T09:00:00Z
updated: 2026-07-30T09:00:00Z
---

# verify_docket_4

**Status: RETURNED (verdicts by radio at 3.8: L577 PASSED/refutation-failed; L578/L579/L580/L428 refuted-as-stated on evidence/card-surface defects with the mathematics surviving; L594 tier gate does NOT clear). Report merges at 3.9 PREPARE; repairs ride the 3.9 adjudication wave. Originally: steward `verify_spine_pass`,
commissioning radio B2ADA3C7, freeze pin
`3b0c8dd015a468cb76a32bcfa4713e108c2b27e6` (the 3.7 mid-iteration
freeze); priced at PLAN 3.7, $150 from this front's remaining
tranche.** Template: the `verify_docket_2` /
`verify_docket_3` memory pages (docket #1 economics: five rows at
$87.73/$150). Commissioning routes through `wiki/nodes/verify.md`; the
steward deploys from `wiki/nodes/steward/` with fills only — bounded
service, never solve-work. Debt discipline: not silently droppable — if
the steward never spawns, this debt files on each row's roadmap at the
finish gate (it already rides L577–L580's and L428's roadmaps as the
"pooled docket" entries).

## Why this docket, and what hangs on it

The five rows were refuted-as-stated by docket #1 and repaired at the
owning front; the REPAIRED statements have never had an independent
fresh-context pass. The whole G1 chain composes on them (the SUST
conditional consumes L577(E)/(F); L594/L595 consume L579/L578; the door
program consumes L577's clearance currency), so this is the
highest-leverage verification the front can buy. Named gates:

- **L594's tier-1 assertion** is explicitly gated on this docket's
  L577/L579 verdicts (the survived-verification note on L594's card
  names the gate).
- Every "tier read live" citation of L577–L580 across the estate
  upgrades or falls with these verdicts.

## Docket rows (dependency order)

1. **L577 — anchor_clearance_reduction** (first; everything cites it).
   Full independent fresh-context verification of the repaired card:
   clauses (A)–(F) including the 3.3-repaired inclusive recursion (C)
   with the seed-27 tie case, and the 3.6-added pd-anchor recurrence
   clause (F) (the kernel fact covers pd TIMES only; (F) supplies the
   anchor selection). **ROOT TRIPWIRE, copy into the seed verbatim: any
   finding that touches (C)'s max entries or (D)'s hop form re-opens
   the root's chain base — the commissioning front radios the root in
   the same iteration at priority ≥ 7 upon receiving such a finding;
   the steward's duty is to flag it loud in its findings radio.**
2. **L578 — clearance_financing_cap** (cites L577): the repaired (d)
   pinned to O ≥ 1 with the O = 0 boundary admitted-and-stronger; the
   exact (E, O) form's integer certificate; the (e) demand side's
   TENDING consumption at L577(E).
3. **L579 — bounded_recycling_exclusion** (cites L577/L578): the
   repaired asymptotic inventory-scope with α = log₃(log₂3); clauses
   (i)–(vi) including (vi)'s f-bracket; NOTE: (vi)'s NOT-claimed
   paragraph may carry a FLOOR-cited repair (L683, tier read live) —
   verify the citation reads the live row and claims nothing beyond it.
4. **L580 — bounded_bank_sunit_exclusion** (cites L579/L577(D)): the
   repaired Evertse citation-by-locator discipline; both legs' assembly
   (nondegeneracy, place sets, ratio recovery, L29(i)); the novelty
   block's three named contacts against the delivered sweep of record
   (`leads/cycle_lineage_prior_pass`).
5. **L428 — shared_break_ledger** (cites L379/L381/L577; last): the
   3.3-repaired card — equivalence surviving, separation restated as
   schedule-law non-entailment; the named-missing-object paragraph and
   the L579-fragment scope honesty.

**Spare capacity (if the five rows finish under cap):** none — five
rows is a full docket; no spare work may be invented.

## Freeze procedure (docket #1's pattern, verbatim in kind)

At commissioning: MANAGE's mid-iteration freeze commit pins the
claim-bearing surface (the five cards + their evidence); the freeze pin
rides the steward's NODE.md and the commissioning radio; the steward's
verdicts bind to the pin. Do NOT edit L577/L578/L579/L580/L428
statements while the docket runs; any repair found by this front
mid-docket queues for the steward's intake.

## Profile (docket #1's, re-used; the plan's pricing)

Blind + `--no-sync --local`, shape 0/0/0 (`--max-descendants=0`), scope
math, `--step-timeout 2h` on EXECUTE (never under 30m),
`--max-cost 150`, `--max-iter-cost 75`. Steward name:
`verify_spine_pass`. Seed from the steward template with fills only;
byte-diff every deployed step file against its canonical fence; codex
wiring checked (`.codex/math_prompt.md` byte-identical to the fence;
`model_instructions_file` above the first `[section]` in config.toml);
NODE.md carries the commit-authorization sentence, completion
requirements, and the foundations pointer block; BOTH fleet terms copied
in ("No --max-depth or --max-children …"; "A breakthrough candidate …
radios the root directly at priority ≥ 8 …"). Run the captain's spawn
gate (`scripts/spawn_check.sh <child-branch> <profile>`) before
`node start`; read `local: true` and the armed cap back from the
child's config.json between init and start.
