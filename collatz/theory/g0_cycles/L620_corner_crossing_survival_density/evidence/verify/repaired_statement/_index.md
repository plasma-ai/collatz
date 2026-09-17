---
name: theory/g0_cycles/L620_corner_crossing_survival_density/evidence/verify/repaired_statement
desc: |
  Independent examination of the repaired four-part L620 statement at
  revision 345444af, with its exact subject paths and runnable keeper legs.
  The report separately refutes a universal Scope gloss and leaves DP
  numerical provenance unverified.
tags: []
sources: []
created: 2026-09-13T05:31:00Z
updated: 2026-09-13T13:21:26Z
---

# theory/g0_cycles/L620_corner_crossing_survival_density/evidence/verify/repaired_statement

[[theory/g0_cycles/L620_corner_crossing_survival_density/evidence/verify/_index|..]]

[[theory/g0_cycles/L620_corner_crossing_survival_density/evidence/verify/repaired_statement/keepers/_index|keepers/]]: Unchanged independent L620 repaired-statement keeper and its discriminating negative controls.

[[theory/g0_cycles/L620_corner_crossing_survival_density/evidence/verify/repaired_statement/main.py|main.py]]: ...

***

The [examination report](assets/report.md) records a fresh-context attempt
to refute the repaired four-part statement of
[[theory/g0_cycles/L620_corner_crossing_survival_density/_index|L620, including the explicit threshold H in its conditional crossing certificate]].
Its exact mathematical subject consists of nine files at revision
`345444af43d907a6f5046a83cb12d469b1a6ff90`: the L2, L369 and L620 cards and
proofs, and L620's three author programs, at the paths the report names. The
examiner's rules and the independence facts are identified in the report.

The examiner reports **refutation-failed on (A)-(D)**, including the
geometric phase law and its depth-three Haar calculation. It separately
reports **refuted-as-stated** for the proof-end universal Scope gloss and
**unverified** for the dynamic-programming numerical provenance in Lemma E.
These are the report's dispositions, not a filing editor's grade or a tier
promotion. The report's exact subject is not silently replaced by later
claim repairs. Any independent grading or standing decision remains a
separate record.

## Exact subject and replay

The frozen subject is the committed content at revision
`345444af43d907a6f5046a83cb12d469b1a6ff90`, which is in this repository's
history. The examiner also read the seven repository instruction files at
that revision (`AGENTS.md`, `README.md`, `campaign/AGENTS.md`,
`campaign/guides/verification.md`, `wiki/anatomy.md`,
`wiki/approach_vetting.md`, `wiki/verification.md`). They are operating
context named in the report's independence section, not part of the
mathematical subject, and the filing keeps no separate copies of them.

The [keeper](keepers/v3_keeper.py) is the examiner's program, unchanged. The
[filing replay](main.py) extracts the nine mathematical inputs from the
pinned revision with `git archive`, then actually executes the frozen
programs. It runs the full keeper and its seven mutations, then all three
author programs and their three declared controls. Expected control failures
are checked by their nonzero exits and diagnostic markers. No captured
historical output substitutes for any of those executions.

From the repository root:

```sh
uv run --no-sync python collatz/theory/g0_cycles/L620_corner_crossing_survival_density/evidence/verify/repaired_statement/main.py
```

Expected runtime is about two minutes; each of eight invocations has a
180-second cap. `--extract PATH` writes the frozen subject to a new directory
for inspection before the replay. The keeper itself retains its original
`--quick` and `--negative` interfaces. The filing wrapper changes no keeper
check and asserts no independent grade.

## Filed edition

The report is filed as the examiner delivered it, with these editorial
changes: its subject block cites the reviewed revision and repository paths
in place of a per-file byte list; references to the examiner's delivery
package, its inventory and its captured outputs are dropped, since the filing
retains the subject by revision and re-executes every program; and the
runtime branch and session names are replaced by the revision they resolved
to. The examiner's delivery note recorded that the keeper reached its
delivered form after two reviewer-side corrections that never concerned the
subject, and that the full keeper ran in about 32 s. The examiner's
instrumented copy of the author's `main.py`, a scratch probe with three
counters that supports finding F7 and carries no independent evidentiary
weight, is kept as
[assets/main_instrumented_author_copy.py](assets/main_instrumented_author_copy.py);
run beside the extracted subject it prints
`seen 37 alpha>1 35 threshold applied 33`. The mathematics, findings, verdicts
and independence facts are unchanged.

## Scope when composing the report

Haar alpha-test survival, firing of the thresholded certificate, and finite
integer coverage are distinct events. The separate
[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/phase_scope|author phase-scope argument qualifies their implication directions and gives a direct exponential upper bound]].
In particular almost-everywhere alpha growth alone does not remove H.
That additional argument is not attributed to this examiner and does not
modify the frozen report. Exact finite occupancy and the appropriate
proper-prefix guards remain necessary for a finite exclusion application.
