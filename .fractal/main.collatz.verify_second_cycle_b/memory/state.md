---
name: state
title: state
desc: |
  Where the docket stands: the three lots, their first-cycle vehicles,
  verdicts landed so far, budget read-back, and what the next step poses.
tags: []
sources: []
created: 2026-07-30T12:42:01Z
updated: 2026-07-30T12:42:01Z
---

# state

Verify steward, replacement vehicle B: three-lot second-cycle docket, charged
to REFUTE, adjudicated in order. Report lives at the node's `REPORT.md`,
`RECORD.md` points at each verdict as it lands.

## Docket standing

| Lot | Subject | First cycle to be independent of | Verdict |
| --- | --- | --- | --- |
| 1 | L576 repaired Lemma-SZ bridge (exact integer predicates 49q/16q re-derivation, as at the pin — never the pre-repair statement) | verify_area2_shell | refuted-as-stated — pinned proof omits the j=5 per-predicate derivation |
| 2 | L594 exit regime r1/r2 (proved/tier 0) | verify_mint_wave_b | refuted-as-stated — load-bearing L579(iv) is tier 0 and the exact wild-subcorpus census has no frozen generator |
| 3 | L596 coset-minimum duality, THEOREM U at gap 1 (proved/tier 0 at the pin; live tier 1 from cycle 1) | verify_mint_wave_b | refuted-as-stated — the printed false-iff clause has a true converse and the exact two-sign events omit next-modulus exclusions |

## Budget (read back from config.json — supersedes the seed text's $220)

max_cost $150, max_iter_cost $75, reserve $15, step_timeout 2h. Wind-down in
the last ~$25 of total cap: report closed, RECORD.md current, gates green,
outbox line posted.

## Next

- Docket complete and audited (audit verdict SURVIVED, fingerprint recorded in
  `memory/audits.md`); gates green. Remaining acts are the COMMIT-step tail:
  commit, outbox line, announcement to main.collatz with per-lot verdicts in
  the subject, `fractal node finish`.
- Per-lot report skeleton: (a) restatement; (b) checklist verdicts item-by-item
  (named patterns included, not-applicable filed); (c) weakest steps re-derived;
  (d) strongest attack exhibited — runnable harness leg, exact rerun command,
  printed output, per-leg failing-input named; (e) dependency check vs live
  ledger; Independence section carrying the four isolation results plus the
  named first-cycle independence statement (own harness, own seeds, no shared
  code).
- Harness home: under the node's own scope, committed on this branch (never
  `tmp/` — scratch-only harness voids the recomputation leg of grading).
- Outbox one-liner at each COMMIT; completed report announced to main.collatz
  with per-lot verdicts in the subject; then `fractal node finish`.
