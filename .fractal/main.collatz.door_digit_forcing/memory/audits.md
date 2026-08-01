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

## 141.1

Model stamp: Claude Fable 5 (`claude-fable-5`) — this session's stated
identity, seat 06-REVIEW.

Timestamp: Sat Aug  1 00:29:45 UTC 2026

Central claim: the graduation package this iteration files — the four
drafted claims of record (L696 THEOREM W, L697 LEMMA P1, L698 PROPOSITION
K, L699 THEOREM NT) state exactly what the filed 117.1/122.1 bar-met
Mahler package proves, with no strengthening anywhere, green re-runnable
evidence at every row, and a filing map that lands them without touching
the fixed bar, the door's `open` status, or any banked surface.

Verdict: **SURVIVED** — not refuted by this pass (own-chain hygiene, no
tier asserted). Refutation attempt: (a) fresh re-run of the L696 core
driver from a REVIEW-scratch copy (`tmp/review_141_1/rerun_w/main.py`,
SHA-256 `b2ba8b28…56433b` matching the filed driver), printed output read
this pass: `16 checks, 0 failures`; (b) hand re-derivation of LEMMA P1's
load-bearing steps — expanding `H_g = x² + 2^g x³ + 4^g H_g(x²)` and
forming `B·H_g − A` with `B = 1 − 2^g x`, `A = x²` gives
`−2^{3g}x⁵ + 2^{3g}x⁶ − 2^{4g}x⁷ + …`: order exactly 5, leading
coefficient `−2^{3g}`, valuation equality exactly at `j ∈ {5,6}` — as the
drafted row states; certificates `2^10 = 1024 > 243 = 3^5` and
`2^18 = 262144 > 177147 = 3^11` re-checked by hand; L698's threshold
`3^k > 2^{k+1}` iff `k ≥ 2` re-checked at `k = 1, 2` with the monotone
step; L699's dimension count `ω ≥ 2L + floor(p/s) + 1` walked from the
Padé linear system, the drafted lower-bound form confirmed as the
supported (weaker) clause. (c) The four statement blocks read in full at
this seat against the door page's filed descriptions — every honesty
clause present (tier 0, own chain, no novelty assertion, `w*` NOT
covered, NT's open sub-questions on the row, R2 context-not-support).
No break found.

Record integrity this iteration: all three records stamped 141.1 at the
plan-directed homes (`*/graduation_141_1/`); CONVERGE model stamp
`claude-opus-5` matches the deployed 04-CONVERGE pin, RESOLVE
`claude-fable-5` matches 05-RESOLVE; canonical-path records carry 117.1
BY DESIGN (byte-sacred landed record, per the plan's stale-scratch
adjudication — same pattern audits 122.1 recorded). ATTACK's serving
model remains unattributable from the activity ledger — record gap
carried forward, not a stamp failure. CONVERGE re-derived P1/K/NT
independently and dry-executed the whole filing map in a `git archive
HEAD` tree (every gate clean); RESOLVE re-ran all five legs from
digest-verified copies (byte-identical reports across three seats),
settled the three ATTACK/CONVERGE discrepancies conservatively, adopted
M1–M3 memory repairs into `tmp/resolve/graduation_141_1/memory_final/`,
and marked the map EXECUTABLE with that single sourcing amendment.
RESOLUTION.md spot-check at this seat: its recorded staged-driver digest
for L696 `main.py` (`b2ba8b28…56433b`) reproduced exactly by my own
`shasum` above — the artifact says what the record says. One undeclared
meaning-preserving typo repair (derivation `3 > 4` → draft `3 < 4` at
the k=1 falsity clause) is RESOLVE's §3.6 finding, adopted: the draft is
correct and stands; the fidelity table is complete-minus-that-one.

Adjudication note: the filing this verdict authorizes mints tier-0 rows
only; the independent verification of the four rows is the root's staged
$250 pooled fresh-context pass, released by this filing's merge-up —
deliberately not re-purchased on this chain.

### Fingerprint addendum (141.1, computed after all writes)

Audited-state token, computed LAST — after the filing commit `50d7af6c`
(the graduation: L696-L699 minted, ladder promoted whole, door card
rewritten, memory terminal, plan + post-mortem): 
**`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`**.

This is the hash of the EMPTY surface: the plan's REVIEW step 5
authorizes the mid-iteration commit, so every claim-bearing write is
already committed and the tracked-diff-plus-untracked surface the
command hashes is empty. COMMIT's byte-for-byte re-run must reproduce
exactly this value; any other value means a claim-bearing edit landed
after this review and blocks the finish.

Exact command run, from the worktree root (`NODE_DIR` as exported by the
loop, `${NODE_DIR%/*}` =
`/Users/aturner/plasma/collatz/.worktrees/main.collatz.door_digit_forcing/.fractal`):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.door_digit_forcing/.fractal/main.collatz.door_digit_forcing/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.door_digit_forcing/.fractal/main.collatz.door_digit_forcing/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

FINISH-GATE NOTE FOR COMMIT: the node battery (`scripts/test.sh`) runs
detached since this REVIEW (launched after the filing, before the
commit); the authoritative log is `tmp/review_141_1/battery_141_1.log`,
ending with the appended `test.sh exit:` line. COMMIT waits for that
line and gates on `test.sh exit: 0` before `fractal node finish` —
requirement #2. A red leg outside this node's pen is a finish-blocker
to radio, not to repair.
