---
name: state
desc: Current docket state of the verify steward — what is adjudicated, what remains, where artifacts live.
tags: []
sources: []
created: 2026-07-29T18:30:58Z
updated: 2026-07-29T18:30:58Z
---

# state

Pooled five-row docket on the frozen pin
`a5e5451d0d6605183beb2ce10b43ca6afa5ae0de` (branch `main.collatz.g1`),
worked strictly in binding order.

## Adjudicated

- **L577 — refuted-as-stated** (report section filed in `$NODE_DIR/REPORT.md`;
  audit verdict SURVIVED in `memory/audits.md`). The defect: leg (C)'s
  advertised CARRY/RESET DICHOTOMY is not exclusive — the frozen `_proof.md`
  sentence "so exactly one of two things happens" is false at ties. Certified
  witness: seed 27, anchor r=18 (x=175, d=4, e=22), next anchor r'=23 (d'=1,
  g=1): Q_r = 1 = reset demand max(0,3d'−2g) while simultaneously
  Q_{r'} = 5 = Q_r + 2(d'+g). Everything else SURVIVED attack: the recursion
  display itself, legs (A), (B), (D), and the load-bearing leg (E)
  H1 ⟺ clearance-tending equivalence. Finding radioed to the commissioning
  parent (outbound UUID `51236B77`, priority 8).
- Artifacts: independent harness (anchor-map jump route, exact integers,
  saturation skeletons, mutation controls) at `$NODE_DIR/tmp/harness/L577/`;
  audit-seat third-route tie check at `$NODE_DIR/tmp/audit/tie_check_27.py`;
  author evidence re-run outputs under `$NODE_DIR/tmp/execute/`.

## Remaining, in binding order

1. **L578** — next. Its (e) cites L577 batch-internally: state the ordering
   AND state precisely which L577 legs it leans on — L577's verdict fell on
   the leg (C) exclusivity clause ONLY; L578(e) consumes L577's leg (E)
   equivalence and the anchor vocabulary, which survived. The dual reading
   (with/without the refuted clause) should be filed if any L578 step leans
   on carry/reset exclusivity.
2. **L579**.
3. **L428-repair** (subject: the statement repair + record-margin
   separations, not the open claim).
4. **L580** (subject: the reduction to the Evertse import + hypothesis
   audit, never the published proof).

Then: final (e) live-ledger re-read at filing
(`git show main.collatz.g1:math/lemmas.md`), the `## Batch ordering` closing
section, report-ready radio to parent at priority 7 with per-claim verdicts
in the subject, gates, commit, `node finish`.

## Standing observations

- Consumed-row tier snapshot (live read): L29, L134, L305, L328, L376,
  L378, L379, L381, L521 proved tier 1; L315 tier 2; L527/L528/L428 open.
  No movement since the freeze; re-read at every filing.
- Corpus gates all green on this surface; `wiki lint --path=math` prints
  8 advisory notes (pre-existing, not ours).
- Inbox 0 total at every listing so far; subscriptions empty; seal intact.

***
