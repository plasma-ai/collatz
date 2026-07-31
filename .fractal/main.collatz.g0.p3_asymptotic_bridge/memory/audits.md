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
