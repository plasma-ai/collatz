---
name: audits
desc: |
  The REVIEW seat's audit ledger: one entry per iteration — model stamp,
  timestamp, iteration label, the central claim audited, exactly one verdict
  (REFUTED / SURVIVED / UNRESOLVED / NO-OP) with a concrete reason, and the
  audited-state fingerprint addendum COMMIT re-checks.
created: 2026-07-30T06:36:06Z
updated: 2026-07-30T06:36:06Z
---

# audits

## 38.1

model: claude-fable-5 (REVIEW seat, this session's identity)
timestamp: 2026-07-30T06:35:40Z
label: 38.1

**Central claim audited:** the L610 package as staged — the two-sided pinch
(§2 Lemma: every bounded-bank hop has `d log3 < R_M(d)`), the displayed
ceiling `Ψ₀(M)` + the `9.4e13·λ_M` linear form, the orbit count
`⌈M/2⌉·Ψ₀(M)`, and the κ=1 single-sided source-bank floor — the result the
supply-channel lead and iteration 3's pose lean on.

**Verdict: SURVIVED** — not refuted by this pass (hygiene, not a tier).
Reason: (i) independent walk in this session of §0–§5 from the draft text
against L591/L328/L379/L29 as quoted — the display's sign and `f < 2` step,
the A.4 hypothesis-matching (coprime odd `a ≠ b`, height ≤ λ_M, coefficient
< B_M), the L328 face's 133/10 exponent, both carry-cap faces including
`m = 1 = 3^0` routed to C.3, the fixpoint lemma's side conditions
(`v ≥ log4 + 2·log v` at `v = 21`), the §5 case split, and the C→T transfer
lemma's induction — no break found; (ii) fresh re-run of the least-replicated
computation, `resolve_recheck.py` (digest `fad3d947…`, byte-identical in both
staged locations), from a review-owned copy: printed `36/36 certificates
hold`, `RESULT PASS`, exit 0, with both negative controls firing (the
plan-era `7.5e13` line refuted at M = 3; `γ = 5e11` fails the point step).
The probe's closed formula `⌊(2^H+5)/9⌋ + ⌊(2^H+4)/9⌋` re-derived
independently from the residue count. Records: ATTACK/CONVERGE/RESOLVE all
stamped 38.1, model stamps match the deployed pins (opus-5 at CONVERGE,
fable-5 at RESOLVE; codex serving-model verified by CONVERGE from the
session rollout).

**Fingerprint addendum (computed after all 38.1 writes):**
`af4a7c0093e9d2a1308381e1134554481e54c1ef`, from the worktree root via
exactly:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.supply/.fractal/main.collatz.g1.supply/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.supply/.fractal/main.collatz.g1.supply/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

(`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.supply/.fractal/main.collatz.g1.supply`
in the recording session's environment.)
