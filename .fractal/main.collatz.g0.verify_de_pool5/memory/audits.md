---
name: audits
desc: >
  The attached AUDIT seat's verdict ledger: one entry per iteration, model
  stamp, timestamp, central product, verdict (REFUTED / SURVIVED / UNRESOLVED /
  NO-OP), reason, and the audited-state fingerprint.
tags: []
sources: []
created: 2026-07-30T18:33:26Z
updated: 2026-07-30T18:33:26Z
---

# audits

## 55.1

**Model:** Claude Fable 5 (`claude-fable-5`, attached AUDIT seat)
**Timestamp:** 2026-07-30T18:32:52Z
**Central product:** the lot-1 (`s1_size_lemma`) verdict section of
`report/report.md` — verdict `refuted-as-stated` on the pinned page's
reproducibility-note surface, mathematical S1/S2/Corollary-D package surviving
— plus the report scaffold (header, independence, six-lot skeleton) and the
`harness/lot1/` exhibit.

**Verdict: SURVIVED** — not refuted by this pass.

Reason, from fresh artifacts, never the record's self-assessment:

- **Contract check (verify.md, clause by clause).** Header block carries
  vehicle, branch, pin, and the rooted read set. Independence section carries
  all four isolation facts as command output, the subscription self-check
  (two auto-wired rows removed before any read; `[]` at filing), and the
  empty-inbox log. Lot 1 files substantive (a)–(e); parts (b) covers all eight
  canonical modes and all eight named patterns item-by-item with
  not-applicable filed as verdicts, plus the two pointed-elsewhere
  disciplines; (c) re-derives three weakest steps in the verifier's own words
  (the matching-dominance route, S2's exact constants from 2/3 < ln 2 < 3/4
  and 3^5 < 2^8, Corollary D's cancellation and the m = 2 shape — each checked
  by this seat and sound); (d) exhibits the strongest attack with a stated
  rerun command; (e) reads `git show main.collatz.g0:math/lemmas.md`. Lots 2–6
  are explicit NOT-YET-AUDITED skeletons. Verdict words spelled in full
  throughout.
- **The refutation witness verified at source.** Frozen page
  `s1_size_lemma.md` glue item 1 states "The checker now pins this EXACTLY
  ... E_s - alpha·s ∈ (alpha-2, alpha-1) ... for the horizon it is now
  exact"; the frozen checker's section 3b sets `ALPHA = math.log2(3)` and
  gates only `-1.0 < mn and mx < 1.0`, and a grep of the whole frozen checker
  finds no exact-interval gate anywhere. The witness d = 9/10 is exact:
  3^5 < 2^8 gives alpha − 1 < 3/5 < 9/10 < 1. The classification
  `refuted-as-stated` is correct under the checklist's
  reproducibility-notes-are-claims mode, and the report scopes it honestly
  (not a counterexample to the three inequalities; lots 2/4 may not treat the
  page as verified support).
- **Load-bearing evidence re-run fresh** (`tmp/audit/rerun_lot1.txt`, printed
  output read this pass):
  `tmp/venv/bin/python harness/lot1/run_all.py --frozen-root tmp/frozen`
  ended `LOT1 HARNESS PASSED: 4/4 clean/finding legs passed and 4/4 planted
  controls/repairs flipped to nonzero`, exit 0. The verifier's exact-gate
  replacement leg passed all 429,614 seams; the independently certified CF
  digits match the known expansion of log2 3.
- **No decorative leg.** Each control fails at its named witness (S1 mutant
  first fails n = 4; S2 mutant fails from j = 2 across all rows; Corollary-D
  cap 5 fails at eps_0 = 6; the `exact_gate` planted repair flips
  `evidence_gate_gap.py` to exit 1 — the leg fails exactly when the defect is
  absent, including if the frozen carrier line were repaired). No floats in
  any verifier leg (grep clean).
- **Part (e) re-read this pass:** L328 tier 1, L372 tier 1, L375 tier 2,
  L337 tier 0, L618 tier 0, zero stale marks — identical to the report's
  claims.
- **Fences held.** `git status` shows only the node dir untracked; no tracked
  corpus file touched; no merge; inbox `0 unread (0 total)`; subscriptions
  `[]`. RECORD.md at the node root is current and names lot 2 next.

No tracked-text correction needed: no overstated label found — the report,
RECORD.md, and the execute record all state exactly what the reruns support.

**Fingerprint** (command run verbatim as recorded below; the whole product
lives under the node tree, so the token certifies the corpus surface alone):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_de_pool5/.fractal/main.collatz.g0.verify_de_pool5/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_de_pool5/.fractal/main.collatz.g0.verify_de_pool5/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash — the
claim-bearing corpus surface is untouched, as the verify fence requires; the
entire product lives under the excluded node tree).
