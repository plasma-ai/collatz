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
