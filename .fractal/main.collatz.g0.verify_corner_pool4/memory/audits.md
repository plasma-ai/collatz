---
name: audits
desc: Per-iteration AUDIT verdicts on the node's central products.
tags: [audit]
sources: []
created: 2026-07-30T14:02:28Z
updated: 2026-07-30T14:02:28Z
---

# audits

***

**Model: Claude Fable 5 (claude-fable-5).** 2026-07-30T14:02:28Z — 49.1 —
Central product: the lot-1 (L575) section of `report/report.md`
(pre-adjudication verdict `refuted-as-stated` on two exact surfaces: the
frozen `_index.md:135–137` twin-duty consequence sentence, and the
15+12=27 advertised-check reproducibility notes contradicted by the fresh
28-row author run) plus the preserved five-leg harness
`harness/lot1_l575/`. Verdict: **SURVIVED** — not refuted by this pass.
Reasons, each re-derived fresh in `tmp/audit/`: (1) contract completeness
checked clause-by-clause against frozen `wiki/nodes/verify.md` — header
block, six-fact independence section, (a)–(e) with all sixteen checklist
items filed as verdicts, three weakest steps re-derived, runnable attack
exhibits, verdict words spelled in full, lots 2–6 explicitly pending;
(2) both attack legs re-run fresh from the preserved harness at their
stated commands — `TWIN VERBATIM ATTACK HIT True` and
`REPRODUCIBILITY MISMATCH FOUND True` reproduced, both controls flipped;
(3) the five-leg battery re-run — all five real legs PASS, all five
planted controls flipped (no decorative leg; each control names the
input that fails its leg); (4) the twin witness and both G2 endpoint
margins recomputed by hand in an independent python stanza — twin orbit
5 →(a=1)→ 7 →(a=2)→ 5 with 5 ≡ 1 (mod 4) and v_2(5−1) = 2 confirmed, and
both exact margin integers match the report to the last digit; (5) the
frozen bytes carry the refuted sentences verbatim ("hold verbatim on the
3x-1 twin" at `_index.md:135`; "12 checks" at `_index.md:108`,
`evidence/main.py:18`, `evidence/_index.md:14`); (6) the (e) verdict-time
read re-run — parent `88a7966938475d1a5adb3c57bcbbafb88436a75a`, ledger
SHA-256 prefix `94858031974c82a4cafe` matching the report, all seven
consumed rows tier ≥ 1, zero `standing: stale` marks in the ledger.
No tracked-file label correction needed: the refuted sentences live in
the FROZEN artifact (judged, not repaired — repairs are the
commissioner's), and this node's own report states only what the
evidence supports.

Audited-state token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the
empty-input hash — the corpus surface outside memory and the node tree
is untouched, exactly as a verify steward's must be), produced by:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool4/.fractal/main.collatz.g0.verify_corner_pool4/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_pool4/.fractal/main.collatz.g0.verify_corner_pool4/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
