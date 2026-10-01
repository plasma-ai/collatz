---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/evidence/verify/grading_record
title: Report-contract grading record
desc: |
  The report reviewer's report-contract grading record for the
  fresh-context adversarial pass over this lead's components C1–C7:
  per-component contract verdicts, the reproduced C4/C5
  evidence-gating exhibit with the repair applied on this tree, and
  both graders named.
tags: []
sources: []
created: 2026-07-31T02:57:14Z
updated: 2026-09-05T00:54:50Z
---

# Report-contract grading record

***

**Ladder label:** computational evidence for report-contract compliance
(tier 0). This is a grade of the report against the contract of
the frozen revision, not a tier move. The current repository standard is
`wiki/verification.md`; promotion requires independent verification.

Source report: `evidence/verify/report.md`, adopted from the independent
verifier (report commit `d4b2054`). Frozen subject: the author
branch at freeze, commit `8c826aa4b8410e5b7d226684be1f33d2228056a4` — this
lead's statement card, its five-probe evidence tree, and the sibling
`window_zone_localization` paragraph headed "Dlog-boundary resolution".
Verifier harness rerun, from the repository root (the verifier's timed
wrapper `bounded_run.py --seconds 1800` was removed at commit `ed130cb7`;
`run_all.py` runs the same legs):

```sh
python3 collatz/research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/evidence/verify/harness/run_all.py
```

final printed inventory `ZONE-II VERIFIER HARNESS: PASS (15 corroborations,
1 reproduced refutation)`.

## Contract verdict

Parts (a)–(e) present per component C1–C7 (headings `C<n> (a) restatement`
through `C<n> (e) dependency check`, verified against the committed report),
with the header block, independence section (no communication received,
frozen source unmoved at the pin), and the closing
verdict inventory (112 checklist verdicts). **Contract: PASS, all parts, no
void.**

## Per-component verdicts (consumed at filed standing)

| component | verdict |
|---|---|
| C1 coordinate | refutation-failed |
| C2 S1 kill | refutation-failed |
| C3 gap theorem | refutation-failed |
| C4 S2 refutation probe | **refuted-as-stated** (evidence gating, not the mathematics) |
| C5 rung-5 deep probe | **refuted-as-stated** (evidence gating, not the mathematics) |
| C6 census + pole | refutation-failed |
| C7 sibling dlog-boundary paragraph | refutation-failed |

The verifier's corroboration routes were structurally disjoint from the
author tree (Pohlig–Hellman/CRT digit lifting in place of BSGS and coset
enumeration; inverse binary long division for census/pole/witnesses; all
3,150 deep cells re-checked with `M = W·N^II`). The S2/S2′ mathematics
itself was independently corroborated in full.

## The C4/C5 exhibit, quoted, and the repair

Verdict-bearing exhibit (reproduced twice by the verifier from fresh
`git archive` copies of the pin): the evidence `_index.md` sentence
"`main.py` … exits 0 only if every one does" was false on the frozen tree —
`s2_refutation.py` computed its verdict but never propagated it to the exit
code, and `rung5_exact_deep.py` had no assert or exit path at all; mutating
`WITNESS[5]` from 7 to 1 made `main.py --quick` print
`CERTIFICATE VALID: False` then `ALL PROBES PASS` and exit 0.

Repair, applied on this tree in the same pass as this record:
`s2_refutation.py` now returns nonzero unless every rung certificate
validates, and `rung5_exact_deep.py` now returns nonzero unless both an S2
and an S2′ violation are found in its deep scan (its stated deciding
content). Re-checked here: the clean tree exits 0, and the verifier's exact
`WITNESS[5]` mutation in a scratch copy now fails at the named probe with
exit 1.

## Graders

- **Report reviewer:** the author-branch reviewer, the verifier's
  commissioner — contract graded PASS, per-component verdicts consumed
  at filed standing, the C4/C5 repair applied and re-verified as above.
- **Independent countersign:** root reviewer — grading upheld. The root's
  independent pass re-checked seed exclusion (blind refutation charge, no leaked
  verdicts; no communication received, frozen source unmoved at the pin),
  re-graded the report against the contract from its bytes, and re-tested the
  C4/C5 exhibit on a scratch copy of the live tree (clean run exits 0; the
  verifier's exact `WITNESS[5]` mutation exits 1 with the certificate failure
  surfaced — the repair holds as recorded above). Verdicts stand as consumed at
  filed standing; this grading record does not authorize a tier promotion.
