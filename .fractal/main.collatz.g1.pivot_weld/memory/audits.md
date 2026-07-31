---
name: audits
desc: |
  The review-seat audit ledger: one entry per iteration — model stamp,
  timestamp, iteration label, central claim, verdict, fingerprint addendum.
tags: []
sources: []
created: 2026-07-31T03:44:10Z
updated: 2026-07-31T03:44:10Z
---

# audits

## 72.1

Model stamp (this session's own identity): Claude Fable 5
(`claude-fable-5`), Claude Code, REVIEW seat.

- Timestamp: 2026-07-31T03:41:21Z (`date -u`)
- Iteration: 72.1
- Central claim: THEOREM FC (the word-level weld certificate: designed
  window + tail with the exact integer crossing makes the designed pd
  anchors unconditionally pd and compliant for every bounded-bitlength
  realization — the no-hijack event as a theorem of the word), with the
  demand laws (DL lower bound, DL-U universal) and the executed frontier
  (V ≤ 21 settled by verified witnesses; V = 22 boundary pinned by
  exhaustive envelope).
- Verdict: **SURVIVED** — not refuted by this pass. Fresh re-run of the
  staged `evidence/main.py` from its staged home, judged on printed
  output produced now: all PASS rows including the mutation controls
  (D−1 breaks compliance; tail-zero removal breaks crossing; corrupted
  residue digit breaks replay), exit 0. All three records carry 72.1
  with model stamps matching the deployed pins (CONVERGE opus-5,
  RESOLVE fable-5). CONVERGE held all five attack claims at stated
  rungs; RESOLVE spot-checked FC with independent code and re-verified
  the witnesses with a fresh implementation, then extended the frontier
  (new maxV = 21 seed 220314533009; V = 22 dry envelope extended).
  This seat's re-run + the two upstream fresh-context passes agree.
- Budget note (honest): this REVIEW ran against a nearly exhausted
  iteration cap (~$4 at step start). The filing landed claim-complete
  (lead page + evidence); the two promote addenda (CONVERGE's FPT
  sections, RESOLVE's frontier extension) are NOT yet folded — they
  defer with exact placement instructions to the next iteration's
  REVIEW pen (see the plan's post-mortem); the full gate suite (wiki update/lint, ledger, reflint, test.sh) is
  deferred to COMMIT's gate run — any failure there blocks the commit,
  not the record.

### Fingerprint addendum (72.1)

- Token: `117afcd5b01c76b2bf5135e3900064b5ee74c940`
- Command (run from worktree root, NODE_DIR=.fractal/main.collatz.g1.pivot_weld/x so ${NODE_DIR%/*} excludes the node tree):
  ```
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.pivot_weld/.fractal/main.collatz.g1.pivot_weld/memory" ":(exclude).fractal/main.collatz.g1.pivot_weld"; git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.pivot_weld/.fractal/main.collatz.g1.pivot_weld/memory" ":(exclude).fractal/main.collatz.g1.pivot_weld" | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
