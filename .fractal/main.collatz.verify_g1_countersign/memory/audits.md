---
name: audits
desc: The audit ledger — one entry per iteration's AUDIT verdict on the central product.
tags: []
sources: []
created: 2026-07-31T05:51:32Z
updated: 2026-07-31T05:51:32Z
---

# audits

## Claude Fable 5 (claude-fable-5) — 2026-07-31T05:51:32Z — 86.1

**Central product:** `REPORT.md` + `RECORD.md` + `harness/` — the
L578/L579/L580 booking-fidelity countersign report with per-lot verdicts
`countersign-defect` × 3.

**Verdict: SURVIVED** — not refuted by this pass. Reasons, each re-verified
from artifacts and fresh re-runs in `tmp/audit/`, never from the record's
self-assessment:

- Contract complete per `wiki/nodes/verify.md` clause by clause: header
  block, Independence (four isolation facts as command output, subscription
  check, inbox disclosure), per-lot (a)–(e), the four-check Walk in its own
  paragraphs, verdict words spelled in full, batch ordering stated.
- All three defect exhibits confirmed verbatim from pinned bytes at the
  exact cited lines: unchecked `- [ ] Independent fresh-context
  verification…` roadmap boxes plus Next items still demanding the
  re-verification pass (L578 `_index.md:209/219`, L579 `:249/264`, L580
  `:207/224`), and L580's sources note "(no frozen copy carried…)" at `:13`
  versus the statement's "(source-carried, cited…)" at `:23`. Charter
  backing verified: verify.md's grading clause — the tier assertion is not
  complete until the card's own prose agrees.
- Booking commit `73184aba` scope verified: within jurisdiction exactly the
  three cards + `math/lemmas.md`; hunks are the tier cell + Current-standing
  record; the roadmap sections are untouched by the booking — the defect is
  real. Steward verdict words at the pin: `refutation-failed` × 3, matching
  the booking's citations.
- Between-pins diff (751891a6 → e6870cdc) shows only the three `_index.md`
  booking surfaces + the disclosed L580 leads output file — byte-stability
  claims hold.
- Live-ledger (e) rows verified: L29, L63, L134, L379, L521, L577, L683 (and
  the three subjects) all `proved`, tier 1, no stale mark.
- Fresh re-runs, printed output judged: `booking_fidelity.py` exits 2 with
  the three defects at the cited lines digit-for-digit; all three
  `disjoint_reproduction.py` legs reproduce EXECUTE's preserved stdout
  byte-identically; the L578 keeper re-run is byte-identical three ways
  (fresh, preserved, committed pinned bytes), SHA-256 `e04c8e74…b170c`. No
  tautological legs: every leg names its failing input, and the L580 leg
  preserves a genuinely failed first run (`_failed_odd_support`).

**Label defect found and corrected (this seat's pen, disclosure for the
commissioner):** the Independence section called the read of commissioner
message `808A3970` "within the seed's KILL/STOP/commissioning-directive
exception"; the seed's seal names KILL/STOP only, so that characterization
overstated. Corrected in `REPORT.md` (and the matching line in
`memory/isolation.md`) to an honest deviation-with-mitigation disclosure:
the read was outside the seal's letter; it was the commissioning parent's
priority-8 voiding of its own defective seed pin literal — operationally a
partial stop of the defective pin — whose content the node had already
independently established from command output at PLAN before any read, and
which carries no verdict-bearing information; whether the blind held is the
commissioner's to grade. No other tracked text was changed by this seat.

**Audited-state fingerprint (recorded last, after all writes):**
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-input hash, correct
because the whole product lives under the node's own tree and the corpus
surface is untouched. Exact command run:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_g1_countersign/.fractal/main.collatz.verify_g1_countersign && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_g1_countersign/.fractal/main.collatz.verify_g1_countersign/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_g1_countersign/.fractal/main.collatz.verify_g1_countersign/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
