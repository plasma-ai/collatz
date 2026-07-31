---
name: audits
desc: |
  The node's audit ledger: one entry per REVIEW pass — model stamp,
  timestamp, iteration label, central claim, verdict
  (REFUTED/SURVIVED/UNRESOLVED/NO-OP) with concrete reason, and the
  audited-state fingerprint addendum.
tags: []
sources: []
created: 2026-07-30T23:53:58Z
updated: 2026-07-30T23:53:58Z
---

# audits

## 66.1 — the (v,B)-grid finite-to-asymptotic bridge adjudication

model: Claude Fable 5 (claude-fable-5) — REVIEW seat, attached
date: Thu Jul 30 23:53:06 UTC 2026
iteration: 66.1

**Central claim audited:** C1, the rate theorem with its obstruction
witnesses — lim (1/h) log2 N_h = H_2(log_3 2) for the (v,B)-grid survivor
counts, all-depth ceiling N_h <= (h+1) mu^h, certified band
9659065/5000000 < mu < 9659066/5000000, submultiplicativity refuted by
exact witness M_8 = 31 > 25 = M_4^2 (supermultiplicativity by
M_2 = 3 < 4 = M_1^2) — the load-bearing core of the obstruction-horn
filing.

**Verdict: SURVIVED** (not refuted by this pass — hygiene, not a tier).

Reason, concrete: (1) I wrote a fourth independent implementation
(`tmp/review/review_audit.py`, from the L619 ledger row's recursion alone,
no engine source read) — it reproduces N_2..N_12 = 1,2,3,4,5,8,13,19,31,
53,85, both witnesses, the mission-literal N_10 = 31 > 15 = N_6*N_4, the
depth-6 endpoint table (5,108)->2 (5,72)->4 (5,48)->5 (5,32)->6 (6,0)->14,
the K1 anchor N_25 = 111623 by pruned tree walk, the depth-6 budget kill
of 110110, and at 60-digit precision mu = 1.9318131064668754472... strictly
inside the certified band, mu < 1.931888, H_2(p*) = 0.9499555271... >
0.9499555, log2(19/10) > 0.8477509, beta = 0.533916916026502614 matching
the L619 row. Exit 0, printed output read. (2) I re-ran the staged
`evidence/main.py` (digest f82735b6..., byte-identical across
ATTACK/CONVERGE/RESOLVE/my copy) full-scope: exit 0, 44 [PASS] / 0 FAIL,
`[BAND] mu in [1931813/1000000, 4829533/2500000]`; planted control exit 1
naming `PLANTED mutated K1 anchor`. (3) I walked the proof's pinch points
myself: the payment identity 2^k/3^{f_k} = 2^{-v_k}, monotone domination,
the upper type-bound chain (single-binomial-term bound, no Stirling — no
L5/L118/L167 relaxation breach), the cycle-lemma rotation including the
wrap case, and the climb-prefix payment bound (2/3)^m with the exact
integer threshold check. No gap found; rungs as labeled (candidate proof
on the author chain — no tier asserted anywhere in the filing).

Record notes: ATTACK's artifacts landed at repo-root `tmp/attack/` instead
of `$NODE_DIR/tmp/attack/` (fence-5 location deviation; git-excluded, no
tracked-path violation; stamp 66.1 verified, digests match CONVERGE's).
ATTACK's serving model is unrecoverable from the activity row (codex agent
per disk evidence; plan intent gpt-5.6-sol). CONVERGE stamped 66.1 /
claude-opus-5 (matches pin); RESOLVE stamped 66.1 / claude-fable-5
(matches pin). Both downstream records' known defects (CONVERGENCE §5 N2
table cells; the h=40 slack row's R; the overbroad "no renormalization
bridge" sentence; assert-free uniform_c) were already fixed in the staged
packet; I verified the fixes are in the filed text.

## 66.2 — confirm-and-close: the battery adjudication (C2 overturn + repair)

model: Claude Fable 5 (claude-fable-5) — REVIEW seat, attached
date: Fri Jul 31 01:16:49 UTC 2026
iteration: 66.2

**Central claim audited:** the detached chain's adjudication of the red
gate battery — (a) the battery at `55299e5e` is red at `tools reflint`
(exit 1, 11 dangling wikilinks to extensionless `SHA256SUMS` under the
foreign L573 lead's `evidence/aggregate_output/`); (b) ATTACK's C1
("foreign owner adjudicates") is wrong on provenance and C2 governs: the
66-file `aggregate_output/` tree entered the tracked tree via THIS NODE's
own 66.1 commit `fd738ad2` and exists at no comparison base (main 0,
merge-base `7794e60b` 0); (c) the staged repair
(`tmp/converge/promote/repair_reflint.sh`, SHA-256 `44304acc…66e95f`) is
sufficient — remove the swept-in tree, restore the lead's parent index to
its HEAD bytes — verified in an isolated copy with control; (d) the 66.1
mathematics of record is byte-unchanged since the SURVIVED audit.

**Verdict: SURVIVED** (not refuted by this pass — hygiene, not a tier).

Reason, concrete: (1) I re-ran `tools reflint` fresh: exit 1, the same 11
dangling-wikilink diagnostics verbatim, same paths and order — the red
leg reproduces. (2) I re-ran the provenance computation myself:
`git ls-tree -r -- <lead>/evidence/aggregate_output | wc -l` → main 0,
merge-base 0, HEAD 66; `git log --all --diff-filter=A -- …/SHA256SUMS`
attributes the addition to `fd738ad2`. C2 governs; the plan's C1
escalation/hold path does not apply to this leg. (3) I read the repair
script whole and verified its digest against RESOLVE's pin (`44304acc…`
match); it uses `rm` and `git show HEAD:<path> > <path>` only — no
staging-area command; HEAD's parent index references the subtree nowhere
(re-checked). (4) Own-lead surface: `git diff 178bc77a..HEAD -- <lead>`
= 0 lines; `evidence/output/result.json` on disk ≡ HEAD blob
(`e00d487d…a69ad0` both) — the audited 66.1 filing is untouched.
(5) One stale fact in the records, corrected here, not a defect:
CONVERGE/RESOLVE measured `main.collatz.g0` at 0 files; the parent tip
moved AFTER RESOLVE closed (19:10 local) — `b5cc88cc` (19:12:49, parent's
2.12 PREPARE) merged this node's branch, inheriting fd738ad2's 66 files,
and `586007ed` (root 1.15 PREPARE reconcile sweep, in the history of
main.collatz, g0, g1, g2p, kernel and their scouts) committed the 12
generated `_index.md` files with the 11 dangling links. The parent and
root branches now carry the 78-file tree; only `main` is clean. The
records were true at their timestamps; the propagation they warned of has
since happened upstream and rides the completion radio at its measured
scope.

Contingencies of record: C2 + C3 taken (repair mine to execute and
commit); C4 triggers on the repair (full battery re-run below); C1
reserved for a different foreign leg reddening on the re-run. The
post-repair battery's final line and the audited-state token land in the
fingerprint addendum below, computed last after all writes.

Addendum (closed at 66.3): the post-repair battery and the token were
killed by the 66.2 session teardown before landing — the debt was named
on the record and discharged by the 66.3 battery of record and the 66.3
entry's fingerprint below.

## 66.3 — confirm-and-close: the 93-leg battery of record and the deferred finish

model: Claude Fable 5 (claude-fable-5) — REVIEW seat, attached
date: Fri Jul 31 02:54:39 UTC 2026
iteration: 66.3

**Central claim audited:** the close-out adjudication — (a) the full node
gate battery (93 evidence legs in FULL mode plus the ledger/wiki/reflint/
display gates) ran green over exactly this tree, terminal line
`gate battery: all green`, log of record
`$NODE_DIR/tmp/battery_66_3.log` (5,121 lines, 316,908 bytes, SHA-256
`509ec8aed290035748d134f2908cc72f6a48159dcf18134c65bda4c68e8ac44e`);
(b) the 66.1 mathematics of record on the lead
`adverse_selection_wald_mechanism` is byte-intact since the SURVIVED
audit; (c) the staged close-out (10 tracked-output restores, the churn
classification, the memory drafts) accurately mirrors the tree — jointly
licensing the deferred finish.

**Verdict: SURVIVED** (not refuted by this pass — hygiene, not a tier).

Reason, concrete, every check my own run: (1) Log integrity re-verified
fresh: byte count and SHA-256 reproduce bit-for-bit; final line literal
with clean newline; 93 `=== evidence leg:` markers, marker stream
byte-identical to the predicted `tmp/legs_66_3.txt` (my diff empty).
(2) The tree the log certifies is the tree on disk NOW: my fresh
`git status --porcelain` digest `8fce3b8c…b736` and `git diff` digest
`1d9c1141…b1f6` both equal the values ATTACK recorded at classification
and CONVERGE and RESOLVE re-measured — and they are UNCHANGED after my
own fresh engine run, which observes first-hand that the lead engine is
byte-deterministic. Index empty; HEAD `5b523e22`. (3) The one fresh
computation: I re-ran the mission lead's `evidence/main.py` whole
(exit 0, printed output read): 44 `[PASS]` rows counted by grep, the
obstruction witness row `M_8=31 > M_4^2=25`, the planted control firing
with returncode 1, the exact band
`[1931813/1000000, 4829533/2500000] = [1.9318130, 1.9318132]`, terminal
`[PASS] all requested full-scope checks completed`; my output diffs
empty against log lines 2,889–2,960 modulo the marker header. (4) My own
failure sweep over all 5,121 lines with fresh patterns (killed/aborted/
segfault/command not found/No such file/ModuleNotFoundError/timeout):
one hit, log line 802, a mathematical `PASS` sentence ("killed by the
conductor prime") read in context — benign. (5) Own-lead byte-intactness:
`git diff 178bc77a..HEAD -- <lead>` = 0 lines, third consecutive
measurement across 66.2/CONVERGE/me. (6) Chain intake: all three records
stamped `66.3`; CONVERGENCE.md's model stamp matches the 04-CONVERGE pin
(claude-opus-5), RESOLUTION.md's matches the 05-RESOLVE pin
(claude-fable-5); ATTACK's serving model recovered from the codex rollout
(`gpt-5.6-sol`, matches plan pin) — the 66.1/66.2 "unrecoverable" record
is corrected by method, not contradicted (the activity row indeed carries
no model column; the rollout does). Record failures: NONE.

Absorbed from the chain, checked for load-bearing weight: CONVERGE's
claim-1a finding — main advanced twice mid-run (`7794e60b` → `6b7f35fd`
01:57:02Z → `bdb90e5f` 02:00:44Z), so the enumeration base-identity
sub-claim is NOT VERIFIED and the 93-leg scope is a strict superset of
what the rule yields today (1 leg). Operational consequence, binding on
COMMIT: the 93-leg green line cannot be re-earned by a re-run; the log is
the sole artifact of record, and no leg re-runs are licensed between the
fingerprint token and the commit. CONVERGE's (d)(4) downgrade (script
digest, not log hash) and its foreign stale-digest finding
(`tape_weld_dichotomy` HEAD output misreports its own script's digest,
introduced by foreign `7947da8f`) are recorded: gate-invisible, another
node's surface, rides the completion radio as a courtesy flag — flag
first, fix never.

Wrap-up of record: the 10 staged restores applied by this seat (tracked
math/ modifications now 0; the only tracked diff is this memory page);
`tools reflint`, `tools ledger --check`, `tools display-gate` re-run
green post-restore; state.md drained (duties → close-out; the
model-attribution method correction applied); post-mortem appended to
the 66.3 plan; memory wiki lint clean; `scripts/lint.sh` exit 0. The
full battery was deliberately NOT re-run at this seat: a re-run would
certify only the 1-leg drifted scope and re-inject the convention-8
churn the restores cleaned — the judged deviation is named in the
post-mortem, never silent.

Fingerprint addendum (computed LAST, after all writes). Command, run
byte-for-byte with
`export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.p3_asymptotic_bridge/.fractal/main.collatz.g0.p3_asymptotic_bridge`:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.p3_asymptotic_bridge/.fractal/main.collatz.g0.p3_asymptotic_bridge/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.p3_asymptotic_bridge/.fractal/main.collatz.g0.p3_asymptotic_bridge/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Token: `99ebf47453bef6c01278c50c0ad385e6b653f9af`

No writes of any kind after this token; COMMIT re-runs the command as
recorded and stops on mismatch.
