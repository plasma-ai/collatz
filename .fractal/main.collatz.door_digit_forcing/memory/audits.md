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

## 141.2

Model stamp: Claude Fable 5 (`claude-fable-5`) — this session's stated
identity, seat 06-REVIEW.

Timestamp: Sat Aug  1 02:19:52 UTC 2026

Central claim: the close-out filing package this iteration stages — the
gap-coordinate reach pair (THEOREM Y1: every bounded gap sequence keeps
aperiodicity, H1-TENDING, DIV*, and strict sub-criticality on `W_{D,g}`;
THEOREM Y2: the filed Mahler instrument applies exactly when the gaps are
eventually periodic, extending digit forcing to every eventually-periodic
gap sequence, conditional on L699 at its filed tier) — plus the w*
raw/normalized-termwise fixed-base grammar obstruction (the increment law
`E_{j+R} = sE_j` on sorted finite-ray support, against
`S_{j_i+R} − sS_{j_i} → −∞` at block starts) that the frontier deltas and
completion radio carry.

Verdict: **SURVIVED** — not refuted by this pass (own-chain hygiene, no
tier asserted). Refutation attempt: (a) fresh re-run of BOTH staged filed
drivers from REVIEW-scratch copies (SHA-256 `efa2d94b…35ade7` and
`45172bcf…2e63bd` matching the staged evidence exactly), printed output
read this pass: `691 checks, 0 failures` (Y1 battery, six families + the
geometric-gap mutation control naming L698 sub-criticality as its failing
predicate) and `206 checks, 0 failures` (shared-nothing telescope/grammar
check, six telescope families + L696 coefficient specialisation + the w*
companion table with the `r_i > R+1` threshold face visible at
`(R,s) = (12,2), i = 10, defect +566`); both reports byte-identical to the
staged committed outputs. (b) Hand re-derivation of the load-bearing
steps at this seat: the B-score formulas from `t_i = S_{i−1} + G_i`
(`B_{2m} = −D2^m + 4D − 2G_{2m}`, `B_{2m+1} = −3D2^m + 4D − 2G_{2m+1}`,
adjacent differences checked); every-even-run-pd and the exact odd rule
`D2^m ≤ 2g_{2m+1}`; the always-max at `B_{2m+2}` among all later scores;
the clearance closed form `Q = 4D2^m − 2(g_{2m}+g_{2m+1})` under the
large-m qualifier; worst-window monotonicity (coefficient `log₂3 > 0` in
`l`) and both exact deficit certificates `9 > 8`, `27 > 16` (= L698's
k = 2 threshold); Y2's support-closure step (`3·2^t` would put `9·2^k` in
neither ray, so `s = 2^t`), the `v₂` differencing to `g_{i+2t} = g_i`
(Mersenne oddness load-bearing), `P ≠ 0` via least exponent `3` vs
`3·2^t`, and nonrationality via unbounded zero blocks against a
fixed-order recurrence; C1's tail-ray structure (descent terminates at
indices ≤ deg P, deduped rays disjoint, one point per ray per s-annulus,
hence `E_{j+R} = sE_j` EXACT); C4's divergence from `Σ_{h<i} L_h =
L_i − 32` and the `(5/3)^h` reversed window bound. No break found.

Record integrity: all three records stamped `141.2` at the canonical
paths (stale predecessors archived by their seats under `prev/`, nothing
adopted); CONVERGE model stamp `claude-opus-5` matches the deployed
04-CONVERGE pin, RESOLVE `claude-fable-5` matches 05-RESOLVE; ATTACK's
serving model remains unattributable from the activity ledger — record
gap carried forward, not a stamp failure. CONVERGE verified all six
attack claims HELD (its own independent 206-check instrument encoded from
live rows) and authored the CX1/CX2/CX3 lead finding; RESOLVE re-ran all
three drivers from digest-verified copies (byte-identical reports),
walked C1/C3/C4 and CX1/CX2 at full depth against the live L577, L601,
L696, L698, L699 rows and THEOREM G's and w*'s live text, settled ten
grade/fence repairs into the staged final drafts (weaker-supported-form
rule throughout), and recommended FILE at lead form. RESOLUTION.md
spot-check at this seat: its staged-driver digests reproduced exactly by
my own `shasum` above, and its two re-run reports byte-match my fresh
ones — the artifacts say what the record says.

Adjudication notes: (1) The finish-gate battery fact is confirmed with my
own eyes: `tmp/review_141_1/battery_141_1.log` ends `gate battery: all
green` / `test.sh exit: 0` (landed 2026-08-01T01:07Z, during ATTACK). A
fresh battery covering this iteration's filings is relaunched detached at
this seat after the filing writes (see the finish-gate note below).
(2) The lead files at LEAD form on the door's ladder, per RESOLVE's
recommendation adopted at this seat: `tmp/` is git-excluded so an unfiled
proof dies with the node; the commission routes door products to the
door's ladder lead-first; no claim id mints, no ledger row, so the
terminal standing rule's target (no further claim chain before the pooled
pass) is untouched. (3) CX1/CX2 carry TWO non-author walks on this chain
(CONVERGE authored; RESOLVE and this audit walked independently) — still
own-chain tier 0, nothing promotes. (4) The THEOREM G reconciliation and
the w* genre closure travel as frontier prose and radio content, not
claims; the w* brick is lead-adjacent prose at the door's pen with its
reopening condition stated (non-termwise exact repackaging preserving the
+1 sign-site).

## 141.3

Model stamp: Claude Fable 5 (`claude-fable-5`) — this session's stated
identity, seat 06-REVIEW.

Timestamp: Sat Aug  1 03:48:49 UTC 2026

Central claim: the confirm-and-close refutation pass — (1) L699's
general-auxiliary-degree Padé existence/nonvanishing joint and (2) the
2-adic-versus-real place seam across L696/L697/L699 both SURVIVED the posed
refutation (no break; candidate-proof rung unchanged, no tier asserted),
and the pass's one positive finding: the L699 card's `For n>=1` valuation
sentence is a statement-fidelity defect — false at an exact sub-threshold
witness cell — harmless to the theorem, repaired by re-quantification plus
the sufficiency clause CRITERION (P) (2-adic primitivity of the Padé
remainder).

Verdict: **SURVIVED** — not refuted by this pass (own-chain hygiene, no
tier asserted). Refutation attempt at this seat: (a) fresh independent
witness computation, method FOUR (no code shared with the attack driver,
CONVERGE's two instruments, or RESOLVE's check):
`tmp/review_141_3/witness_review.py`, printed output read this pass — the
pair `B=-1+12x+144x^3`, `A=-x+24x^2-144x^3` at cell
`s=2, p=1, c=-12, L=3, D=1` is a valid Padé datum (`ord(BH-A)=7=L+M+1`),
`r=20736` with `v2(r)=8`, primitivity violated at `j=8` (`v2(R_8)=6<8`),
exact `v2(R(q_1))=24` against the card formula's `22` (sub-threshold
`Ds=2<=8`), and the formula exact above threshold at `n=4` (`120=120`);
`FAILURES: none`. (b) Hand-walk of the amendment's replacement text: the
above-threshold clause is the proof's own unique-minimum argument
(`j>=omega+1` gives `v2 >= v2(r_j)+jDs^n > v2(r)+omega*Ds^n` exactly when
`Ds^n > v2(r)`); the (P) clause is sufficient at every `n>=1`
(`v2(r_j)>=v2(r)` plus `jDs^n > omega*Ds^n`); the "if moreover" phrasing
asserts sufficiency only — RESOLVE's two drafting corrections (trailing
period, biconditional removed) are both real and both fixed in its splice
block. (c) One filed driver re-run from a digest-checked scratch copy
(`e00d07c9…72e073` matching the committed
`L699/evidence/main.py` exactly): printed `5 checks, 0 failures`.
(d) Committed surfaces match audits.md ## 141.2's subject: the
periodic_gap_family_reach lead is on disk with its evidence, and the door
page carries the w* raw-genre closure prose (walked at PLAN this
iteration). No break found anywhere; the severity-upgrade adjudication
(ATTACK's "no failing witness" vs CONVERGE's exact witness) is settled in
CONVERGE's favor on my own evidence.

Record integrity: all three records stamped `141.3` at the canonical
paths (stale 141.2 predecessors archived by their seats under `prev/`,
nothing adopted); CONVERGE model stamp `claude-opus-5` matches the
deployed 04-CONVERGE pin, RESOLVE `claude-fable-5` matches 05-RESOLVE;
ATTACK's serving model remains unattributable from the activity rows
(step pinned `codex/gpt-5.6-sol`; codex.err places a codex agent inside
the window) — the same record gap as 141.2, carried, not a stamp failure.
Containment divergence (plan named `tmp/attack_141_3/` etc., seats used
the step canon's `tmp/attack/` etc.) adjudicated by all three seats the
same way: containment wins; recorded as plan-authoring calibration, not a
defect. G3 of the plan's finish gate: SATISFIED (no break survived
CONVERGE; my pass concurs).

Adjudication notes: (1) The finish-gate battery fact, adjudicated at
this seat: the authoritative log `tmp/review_141_2/battery_141_2.log`
ends `gate battery: all green` / `test.sh exit: 0` (4,468 lines; process
complete) — G1 of the plan is SATISFIED as written. NO relaunch is owed,
and none is made: the 141.2 relaunch precedent applied because that
iteration's filings added new evidence legs to the battery's touched
set; this iteration's filings are prose-only — no evidence leg, driver,
or driver input changed, so the leg set and every leg's bytes are
identical to what the green log witnessed — and every file-dependent
gate (tools ledger + --check, wiki update/lint on math, reflint,
display-gate) was re-run green AT THIS SEAT after the filing writes
(`INLINE GATES: all green`, this session). A relaunch would add no
information, would re-churn the probe-output JSONs after the
fingerprint (breaking COMMIT's re-run by construction), and would
re-open the mid-wait session-death mode that blocked 141.2's finish.
The two probe JSONs currently modified in the tree are the green
battery's own churn and commit with the iteration, per the standing
141.2 charge. (2) Filing decisions
at this pen, per the verdicts: the L699 amendment FILES from RESOLVE's
corrected splice block (a fidelity repair our own chain owes before the
pooled pass spends verifier attention on it — the wind-down order's
"cheap owed repairs land now" concurs), with the two-line (P) argument
appended to the card's `_proof.md` so the new clause is claim-complete;
frontier drafts 1 and 3 FILE on the door page (corpus-law PASS at two
seats); draft 2 is HELD (dead citation on this branch — its substance
travels in the completion radio's outstanding-items line and the estate
map, and it becomes filable when g1's 134.1 merges through the root's
tree). (3) The p9 WIND-DOWN ORDER (BA01EC3F, sponsor-directed) is read
and in force at this seat: no spawns/re-arms (none planned), file
everything valuable from scratch (executed via the filings above; the
refutation record's durable content lands in this entry and the plan
post-mortem, the rest recorded discarded), estate map at
memory/state.md (this seat), DRAINED radio to the operator at COMMIT
(staged in the radio annotation). (4) CRITERION (P) is routine 2-adic
bookkeeping — both detached seats flag "no breakthrough" and this seat
concurs; it lands inside L699's card, no new claim, no id minted.

### Fingerprint addendum (141.3, computed after all writes)

Audited-state token, computed LAST — after the four tracked filings
(L699 `_index.md` re-quantification + `_proof.md` primitivity remark,
door-page frontier insertions, `math/lemmas.md` regeneration), the
memory fold (state.md estate map, verify_pool audit aid, this ledger),
the radio-draft 141.3 annotation, and the plan post-mortem:
**`f52528cb6b7c2e15b93ba9c6d0b3dac55030a7b1`**.

This is the hash of the LIVE uncommitted surface (no mid-iteration
commit this iteration): the tracked math/ diff — the four filed pages,
the regenerated ledger, and the green battery's own churn of the two
tschakaloff probe JSONs — with node memory and the node tree excluded
by the command itself. COMMIT re-runs the command byte-for-byte from
the worktree root BEFORE committing and must reproduce exactly this
value; any other value means a claim-bearing edit landed after this
review and blocks the finish, never the commit.

Exact command run, from the worktree root (`NODE_DIR` as exported by the
loop, `${NODE_DIR%/*}` =
`/Users/aturner/plasma/collatz/.worktrees/main.collatz.door_digit_forcing/.fractal`):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.door_digit_forcing/.fractal/main.collatz.door_digit_forcing/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.door_digit_forcing/.fractal/main.collatz.door_digit_forcing/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

FINISH-GATE NOTE FOR COMMIT: the gate facts are settled — G1: the
authoritative log `tmp/review_141_2/battery_141_2.log` ends
`gate battery: all green` / `test.sh exit: 0` (confirm with your own
eyes; NO new battery — adjudication note (1) above); G2: this entry,
verdict SURVIVED, this addendum; G3: satisfied at three seats. Execute
the radio_draft.md "REVIEW 141.3 annotation" instruction set: commit
everything (probe JSONs included), p8 completion radio to
`main.collatz`, outbox one-liner, DRAINED radio to the OPERATOR (node
`main`) per wind-down order BA01EC3F, then
`fractal node finish --reason="digit_forcing door: bar met"` — same
iteration.
