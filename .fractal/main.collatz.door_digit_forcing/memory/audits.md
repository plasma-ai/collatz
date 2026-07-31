---
name: audits
desc: |
  REVIEW's audit ledger: one entry per iteration — model stamp, timestamp,
  iteration label, the central claim audited, exactly one verdict
  (REFUTED / SURVIVED / UNRESOLVED / NO-OP) with its concrete reason, and
  the audited-state fingerprint appended after all writes.
created: 2026-07-31T21:47:13Z
updated: 2026-07-31T21:47:13Z
---

# audits

## 122.1

Model stamp: Claude Fable 5 (`claude-fable-5`) — this session's stated
identity, seat 06-REVIEW.

Timestamp: Fri Jul 31 21:46:43 UTC 2026

Central claim: the bar-met core this iteration files from 117.1 staging —
irrationality of `ν(W_D)` (hence unbounded digit support, `β(N) → ∞`) on
the stated sub-critical family `W_{D,g}`, via the doubling-ladder Mahler
argument (`tmp/attack/proof.md` + CONVERGE 117.1's widening), the
load-bearing result the door frontier, the pooled-verify pool, and the
completion all lean on.

Verdict: **SURVIVED** — not refuted by this pass (own-chain hygiene, no
tier asserted). Refutation attempt: (a) fresh re-run of the widened
`W_{D,g}` driver from a copy in REVIEW scratch
(`tmp/review_122_1/widened_copy.py fresh_widened_report.json`), printed
output read this pass: `13 checks, 0 failures`; (b) hand re-derivation of
the lemma's load-bearing steps — the [4/4] Padé cancellation through
degree 8 with degree-9 coefficient exactly 32 (computed coefficient by
coefficient from `H = x² + 2x³ + 4x⁴ + 8x⁶ + 16x⁸ + …`), the integrality
exponent `E_n = 11·2^{n−1}` (max exponent of `B(q_n)U_n` is
`4·2ⁿ + 3·2^{n−1}`), the unique-minimum 2-adic valuation at k = 9 once
`D·2ⁿ > 5`, the rational-vs-real place discipline in the archimedean
bound (the bound reads (14), which contains only integers and honest
rationals, never a real evaluation of the 2-adic `H(q)`), the closing
pinch `D·2^{n−1}(18 − 11·log₂3) → ∞` with exact certificate
`3¹¹ = 177147 < 2¹⁸ = 262144`, and the collapse identity (10) re-derived
via `2F(q⁴) = (F(q²) − q²)/2`. No break found.

Secondary subject (this iteration's own attack product): the triage of
the three routed routes. All three 122.1 records stamped current with
model pins matching the deployed step files (CONVERGE `claude-opus-5` ✓,
RESOLVE `claude-fable-5` ✓); no record failure. CONVERGE's grade
correction — (RH) provably vacuous on w* (odd zero-run forces
`v₃(G) = 0`; every w* zero-run has length 1; η run-invariance;
`η = η₀ ≤ −δ+1 → −∞` at the nine anchors, exactly the negatives of
N1(5)'s published margins) — was independently reproduced by RESOLVE
(byte-identical probe outputs, digest-proved copies, symbolic walks) and
is adopted by this audit; settlement items 1–6 of RESOLUTION.md 122.1
adjudicated the wording defects and the record is consistent. ATTACK
122.1's serving model is unattributable from the step row (activity emits
no model column; config pins model=None) — carried forward as a record
gap, not a stamp failure.

Adjudication note: the canonical-path records (`tmp/attack/SUMMARY.md`,
`tmp/converge/CONVERGENCE.md`, `tmp/resolve/RESOLUTION.md`) carry `117.1`
stamps BY DESIGN this iteration — the plan's stale-scratch adjudication
adopts them as byte-sacred filing input (the unlanded 117.1 bar-met
package), and this run's records live under `*/triage_122_1/`. Not a
record failure; verification of the adopted input is the evidence
protocol's fresh re-runs, per the plan.

### Fingerprint addendum (122.1, computed after all writes)

Audited-state token, computed LAST — after the filing commits `b173cffb`
(the 117.1 package + frontier + triage fold + memory drain) and `29de9466`
(the NT driver's default-destination repair, made after the node battery's
argument-free invocation exposed a `sys.argv[1]` crash; both invocation
modes re-verified 5/0): **`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`**.

This is the hash of the EMPTY surface: the plan's REVIEW step 5 authorizes
the mid-iteration commit, so every claim-bearing write is already
committed and the tracked-diff-plus-untracked surface the command hashes
is empty. COMMIT's byte-for-byte re-run must reproduce exactly this value;
any other value means a claim-bearing edit landed after this review and
blocks the finish.

Exact command run, from the worktree root (`NODE_DIR` as exported by the
loop, `${NODE_DIR%/*}` =
`/Users/aturner/plasma/collatz/.worktrees/main.collatz.door_digit_forcing/.fractal`):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.door_digit_forcing/.fractal/main.collatz.door_digit_forcing/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.door_digit_forcing/.fractal/main.collatz.door_digit_forcing/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Superseded intermediate token `786f92be50997d7e7e27549f97c819e82dc5037e`
(computed pre-commit, before the battery exposed the driver repair) is
recorded here only so no other record's mention of it dangles.

FINISH-GATE NOTE FOR COMMIT: the node battery (`scripts/test.sh`) must
end `gate battery: all green` with `test.sh exit: 0` before
`fractal node finish` — requirement #2. Its first full run failed ONLY on
the now-repaired NT argv crash; every other leg printed green. The first
re-run (REVIEW's background task, log `tmp/review_122_1/battery_rerun.log`)
was orphaned by the session teardown and died mid-run — that log is
PARTIAL, do not gate on it. MANAGE relaunched the battery detached
(nohup, survives seat transitions); the authoritative log is
`tmp/review_122_1/battery_rerun2.log`, ending with the appended
`test.sh exit:` line. COMMIT waits for that line and gates on it.
