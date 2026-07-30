---
name: audits
desc: |
  REVIEW's audit ledger: one entry per iteration -- model stamp,
  timestamp, iteration label, the central claim of record, exactly one
  verdict (REFUTED / SURVIVED / UNRESOLVED / NO-OP) with its concrete
  reason, and the audited-state fingerprint appended after all writes.
tags: []
sources: []
created: 2026-07-30T21:16:45Z
updated: 2026-07-30T21:16:45Z
---

# audits

## 61.1

- **Model stamp:** claude-fable-5 (Claude Fable 5) — REVIEW session identity
  as stated by this session.
- **Timestamp:** 2026-07-30T21:16:19Z
- **Iteration:** 61.1
- **Central claim:** the S2 Zone-II factor-two counting conjecture — the
  iteration's selected keyhole statement — is REFUTED on its own stated
  domain (fails at spine rungs k=5,6,7,8 while exact at the two enumerated
  rungs k=3,4), the S2′ repair and the whole f(P_k,v,W) counting-shape
  family are dead in the deep regime (M = W·N^II identically there), and
  with S1 (witness 25@261) and S3 (gap theorem: cyclic distance ≥ v+1
  unconditionally, attained) also dead, no statement of the three posed
  shapes survives on the pinned spine.
- **Verdict:** SURVIVED — not refuted by this pass. A fifth independent
  implementation (`tmp/review/review_probe_k5.py`, built from STATEMENT.md's
  text alone: own P₅ order proof with own factorization 2²·3²·821·1225303,
  own Q₅/ρ₅/mediant-translate reconstruction, value-space anchor-tube
  membership over 662 anchor values with |δ| ≤ 63) confirms the decisive
  k=5 cell: witness x=7 at v=37 is a genuine Zone-II v-bad chain head
  (zero anchor-tube hits on all three consecutive offsets), the S2 bound at
  (v,W)=(37,2) is exactly 1, and M ≥ 2 — printed output produced this
  session, all 19 checks PASS. One failing rung refutes the ∀-statement, so
  k=6..8 are confirmatory only. RESOLUTION.md spot-check: the completed
  base-rung census rows (73@779, 75@973, 25@261, 35@963, 1@370) pow-certify
  exactly (2^off ≡ 13·x mod 7153). The chain ATTACK→CONVERGE→RESOLVE made
  no false computational claim; the refutation record is the product, and
  the plan's done-condition explicitly admits this branch.
- **Fingerprint (computed after all writes):** `b1340e9dcc26f183a3addc5976267010eca56846`
  — exact command as run, from the worktree root:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port/.fractal/main.collatz.port/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
