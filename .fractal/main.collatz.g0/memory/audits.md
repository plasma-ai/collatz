---
name: audits
desc: |
  The REVIEW seat's adversarial audit ledger: one entry per iteration
  -- model stamp, timestamp, iteration ref, central claim, verdict
  (REFUTED / SURVIVED / UNRESOLVED / NO-OP) with concrete reason, and
  the audited-state fingerprint addendum.
tags: []
sources: []
created: 2026-07-29T13:41:03Z
updated: 2026-07-29T13:41:03Z
---

# audits

## 2.1

**Model stamp:** Claude (Fable 5) — `claude-fable-5`, this REVIEW
session's own stated identity.

**Timestamp:** Wed Jul 29 13:32:55 UTC 2026

**Central claim:** L573 (M92+-SC, the sparse-comb conductor sieve) — at
the m = 92 corner cell, every one of the 69431718702602833040578557
sparse-comb words has nonintegral rational fixed point in
(F + 2^58, 3T/2), hence none is a cycle word — together with the L575
deviation-gap fence its candidate-relevance scope clause leans on
(s_1 = v_2(n+1); s_2 <= 114 for s_1 <= 26; the prime carries 100% of
the candidate-relevant content on <= 328389 words).

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.

**Reason.** (a) Fresh re-run this step of the staged whole-claim
certificate (`tmp/review_rerun/l573_main.py`, byte-identical by sha256
`f0229a5c…` to both the staged `evidence/main.py` and the attack
probe): printed output read — all 30 checks PASS, including primality
and primitivity certificates, all 337650 exception-class substitution
certificates, the 25 base floors reproducing floor(T) =
11235001691093021257301 (matches L370's printed corner floor), the
r >= 145 tail guard, the saturation fixture at (5,8), the twin controls
((3,3), (2,3), the 17-cycle's seven rotations), and the docket-measure
reconciliation against L370's printed count. (b) The fence's laws and
caps re-derived by hand this step from L45(i)'s drop identity (read
live, tier 1): the run law by v_2(3x+1) induction; v_2(nΔ − 3^K) =
v_2(n+1) via nΔ − 3^K = n·2^A − (n+1)3^K; the element bound
x_{s+1} < 3^s(n + 2^m)/2^{s+m} from rho <= 2^d(3^s − 2^s), d >= m; the
t = 26 cap landing at s_2 <= 114 and the h <= 138 gap cap at r = 114 —
all sound. (c) Statement fidelity: L229's hypotheses ride verbatim on
every conditional clause; honesty clauses (zero integer measure, the
h-cutoff as proof-method frontier) present and correct.

**One defect found, prose not mathematics, corrected at filing:** the
restaged L574/L575 desc-and-significance prose broadens CONVERGE's
depth-1 vacuity finding ("Theorem G needs s_2 >= 150 > 114") to all of
L574. Corollary G2 (depth 2) covers patterns with s_2 = t' <= 114 and
s_3 in [163, 252], which the fence allows (gap cap at s_2 = 114 is
138, so s_3 <= 252 >= P_3 = 163): G2's candidate-vacuity is via its
own conclusion (tautological, like any valid exclusion), not
fence-proved. The blanket phrase overstates the fence's verdict; the
filed cards qualify it to depth 1 explicitly. Zero-integer-measure
clauses are unaffected (airtight at both depths: every covered x lies
strictly inside a certified unit interval).

**Record integrity:** all three records current (`2.1` first lines);
CONVERGENCE.md model stamp matches the deployed 04-CONVERGE pin
(claude-opus-5); RESOLUTION.md matches 05-RESOLVE (claude-fable-5);
ATTACK served by codex under its pinned seat per CONVERGENCE.md's
corroboration (activity table carries no model field — recorded
operator fact). No record failures; no stale scratch adopted.

**Fingerprint addendum (computed after all writes):**
`0093a0e34b8de6de0cc39cc7248df474a3b53dcc`, from the worktree root via
exactly:

```bash
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 2.2

**Model stamp:** Claude (Fable 5) — `claude-fable-5`, this REVIEW
session's own stated identity.

**Timestamp:** Wed Jul 29 16:40:03 UTC 2026

**Central claim:** Theorem A2 / the L576 mint candidate — the uniform
two-defect exclusion: for every convergent level j >= 4, no word
obtained from a rotation of the standard necklace s_j by two distinct
signed unit height defects (any seams, any signs, letter-valid or not)
has D_j | rho(w'); at j = 3 the same for every letter-valid word
(RESOLVE's finishing attack, standing on ATTACK's verified C1 collapse
and CONVERGE's Lemma N / staircase instrument).

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
One real defect found in the proof dossier's level-closure leg,
repaired at filing with verified arithmetic (below).

**Reason.** (a) Record integrity: all three records current (`2.2`
first lines); CONVERGENCE.md stamp claude-opus-5 matches the deployed
04-CONVERGE pin; RESOLUTION.md stamp claude-fable-5 matches 05-RESOLVE;
ATTACK's codex rollout carries gpt-5.6-sol per CONVERGENCE.md's
corroboration (activity rows carry no model field — recorded tooling
gap, not a finding). (b) Fresh re-runs this step from a copied driver
(sha256 `325827da…` equal both sides): `uniform_check.py --conds`
reproduces the Cond table (True at j = 6..13, False at 4, 5);
`--sample 1 5 6` closes 3280/3280 and 5512/5512 (100%) with
per-configuration soundness (direct rho nonzero, D|C <-> D|rho,
0 < |C'| < |D|), zero failures, j = 6 through the D''-collapse;
`7 8` closes 186660/186660 and 883120/883120 with the analytic cover
tree at uncovered=0, predicted-case-not-fired=0, witness failures 0.
(c) Independent re-derivations by this seat: Lemma W2S hand-walked
whole (concatenation identity, geometric unroll of rho(u^a),
difference-of-powers factorization, reindex Shat_a = S_a, level-(j−1)
Wronskian substitution, gcd corollary) and machine-verified at
j = 3..10 by `tmp/review_rerun/review_w2s_check.py` — own CF by exact
power comparison, own words, own rho, zero failures; witness lemma W4
hand-checked including the sgn(D') = −1 case (±2|U|3^{f_2} ≡ 2 mod 4
both ways); Lemma CV's interlock arithmetic hand-verified on both
branches (a_j >= 2: q−2q' >= 3Q+11 covers both H2 fallbacks; a_j = 1:
q'−q'' >= 3Q+12 covers the T2''/X2'' interlocks).

**The defect (named precisely, with the repair executed at filing):**
`uniform_area2.md` §5's EIM tail applies L328 "three times ... to
reach q_{j−3}" — three applications reach q_{j−2}, not q_{j−3}; the
constant for q_{j−3} is 13.3^4 = 31,290.07 (not 2,352.64), the
additive term 13,660.35 (not 1,026.74), and the corrected closure
threshold is q_{j−3} >= ~1.43e6 — which q_12 = 111,202 fails, so
"Cond2/Cond2'' hold for all j >= 15" is unsupported as displayed.
Repair (this seat's, verified): exact CF extension gives a_13 = 1,
a_14 = 55, q_13 = 190,537, q_14 = 10,590,737 (two independent
implementations agree); j = 14: LHS >= 10,209,663 >= 3·201.19+11;
j = 15: LHS >= q_13 = 190,537 >= 3·2,681.2+12 = 8,056 (both a_15
branches); j = 16: LHS >= q_13 >= 3·35,665.3+12 = 107,008 (both
branches); j >= 17: q_{j−3} >= q_14 = 10,590,737 >= 93,870.2·14.724 +
40,993 = 1,423,104, monotone above 85,444. The theorem's statement
survives with the corrected §5; the filed claim carries the repaired
arithmetic and the roadmap names the independent audit as the open
act.

**Also confirmed en route:** C2/C5's live corrections to tracked prose
(the "4-term" count and the unsupported 92.8/76.0 pair) verified by
CONVERGE and spot-checked by RESOLVE — both repairs are executed in
this filing pass. C3's rename kill (L372 regime W on a new input;
coverage law = (1 − q_{j−1}/q_j)^2) stands. No claim in the product
leans on L568 (fence held).

**Record integrity addendum:** no stale scratch adopted (both detached
seats archived the 2.1 records before writing); no compute left
running (checked at RESOLVE, re-checked here: no venv python
processes).

**Filing note:** the evidence port surfaced one further arithmetic
nit in this seat's own repair — the coarse ln-3 lower bound (1.0986)
is too loose to certify the monotonicity threshold for the constant
93871 — resolved by replacing the calculus step with a discrete
staircase closure (x = q_14 3^t s gives log3 x <= 15.724 + t against
x >= q_14 (1 + 2t); base and step are two integer comparisons), which
is what the filed proof and evidence carry. The REVIEW filing commit
is `92e35f0` (made before this token, so the token certifies the
post-filing surface COMMIT re-verifies).

**Fingerprint addendum (computed after all writes):**
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash: the
claim-bearing surface was filed and committed at 92e35f0, leaving no
uncommitted claim-bearing diff), from the worktree root via exactly:

```bash
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 2.3

**Model stamp:** Claude (Fable 5) — `claude-fable-5`, this REVIEW
session's own stated identity.

**Timestamp:** Wed Jul 29 19:34:36 UTC 2026

**Central claim:** L587 (the staged mint of record,
`tmp/resolve/promote/staged_single_seam_all_magnitudes/`) — the
single-seam shell exclusion at every magnitude: at every convergent
level j with L372's Cond+(j) (j = 5 and every j >= 7), every rotation
of s_j, every absolute seam (wrap included), both signs, and every
magnitude mu <= mu_max(j) = (q_j − q_{j-1} − 2Q_j − 7)/(2 log_3 2),
D_j does not divide rho of the moved formal word; j in {3, 4, 6}
scoped to mu = 2 by exhaustive scan, with the j = 3 formal statement
FALSE (one canonical letter-invalid hit) and only the letter-valid
clause holding there, vacuously — on tier-1 inputs [L328, L372] only.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.

**Reason.** (a) Record integrity: all three records current (`2.3`
first lines); CONVERGENCE.md stamp claude-opus-5 matches the deployed
04-CONVERGE pin; RESOLUTION.md stamp claude-fable-5 matches 05-RESOLVE;
ATTACK's codex seat attribution recorded in CONVERGENCE.md from the
activity table (no model column — recorded tooling fact). (b) Fresh
re-run this step of the staged claim's full evidence tree from a copy
in `tmp/review_rerun_23/l587_ev/` (aggregator + cover + mag2_census):
80 PASS, `FAILS: none`, both probes `ALL_CLOSED=True`,
`ALL PROBES GREEN`, exit 0 — printed rows read: 612/612 at j = 7,
1330/1330 at j = 8, zero valid hits everywhere, the single j = 3
canonical formal hit letter-invalid, raw rotation-cut controls
mismatch-free at j = 3..6, twin-17-cycle and loophole fixtures not
excluded (the mechanism correctly does not reach them). (c) This
seat's own re-derivations: the perturbation law (only E_s moves at an
interior seam, so exactly one summand of rho moves by
3^{q−1−s}2^{E_s}(2^delta − 1)); the (C1) collapse via the D' unit
multiplication and L372 (4); and the dependency cut's crux — the
two-step identity rho_j D'' − rho'' D_j = 3^{q''}(rho' D'' − rho'' D')
= (−1)^{j−1}3^{q''}2^{p'+p''−2} from the concatenation split at
a_j = 1, with gcd(D_j, D_{j−2}) = 1 through 3 ∤ D_j — all sound, so
the claim's `depends_on: [L328, L372]` (no L576 input) is warranted.
(d) Statement fidelity: scope honesty is in the claim text (the j = 3
falsity, the mu >= 2 letter-invalidity and cycle-vacuity, the
not-claimed sharp constant, the j in {3,4,6} mu = 2 scan scope).

**Chain verdicts adopted after spot-verification:** CONVERGE's
novelty downgrade (the mechanism is L372's H/T/W transported by
D' -> (2^mu − 1)D'; the attack's kill test (vi) never ran its L372
leg — the exact failure mode 2.2's lesson warned against) and
RESOLVE's three textual repairs (the wrap-seam Lemma-1 clause, the
mu-dependent T-case/H-low display bounds, the degenerate-witness
clause) are consistent with everything this pass re-ran; RESOLVE's
scoped correction of CONVERGE's blanket letter-validity sentence
(mixed-magnitude witness at j = 4: (2,1,2,3,1,1,1,2,1,2,2,1),
letter-valid, area 3) stands.

**Separate verified findings of this pass (movement-two license for
the four-row label corrections):** the verify steward's docket #1
verdicts — L575, L573, L574 refuted-as-stated and L576's dossier
refuted-as-stated (report at steward commit `39ca84d5`) — were
re-verified in THIS seat's hands before any label moved:
(i) my own arithmetic: v_2(7·5 − 3) = v_2(32) = 5 ≠ 3 = v_2(8) kills
L575's unconditional cell identity at (K, A, n) = (1, 3, 7); exact
integer comparison 40^300·2^55 > 3^1041 with 300·3.47 = 1041 confirms
L576's Lemma-SZ margin deficit (c must exceed 3.4734 > 3.47); exact
rationals give 2^74(3^{−28} + 2·3^{−400}) + 1/2 < 2^58, killing
L574's (28, 400) liveness against the L369-cleared slice; (ii) the
steward's preserved harness re-run whole in my scratch
(`tmp/review_rerun_23/steward_harness/`): all legs PASS including the
L573 member (2, 2, 16) escaping all 25 unit intervals (tail lower
bound 1472594141654944482236956672/43046721 > 1) and the planted
negative controls that flip each leg's verdict (non-decorative
harness). The refutations file as this seat's verified findings; the
steward report's formal grading and the root countersign remain
pending and no tier is asserted anywhere.

**Fingerprint addendum (computed after all writes):**
`ed1b43f594b635da6ed6a275e9802bd31a737066`, from the worktree root
via exactly:

```bash
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 2.4 — the SZ bridge repair (pose 1 of two_defect_frontier)

**Model stamp:** Claude (Fable 5) — `claude-fable-5`, this REVIEW
session's identity. **Timestamp:** 2026-07-29T22:23:16Z (`date -u`).
**Iteration:** 2.4.

**Central claim audited:** the repaired Lemma SZ — L576's uniform
bridge re-derived at the exact integer predicates 3^x >= 49·q_{j+1}
and 3^x >= 16·q_{j+1} — closes the whole two-distinct-unit-defect
family at every level (Cond2/Cond2'' cover for 6 <= j <= 13, L328
tail for j >= 14, finite scans at j = 3, 4, 5), restoring the L576
dossier to candidate proof awaiting adversarial audit (tier 0).

**Verdict: SURVIVED** — not refuted by this pass; not "verified", no
tier asserted. The hunt, in this seat's own hands (all fresh, logs in
`tmp/review/`): (i) `audit_constants.py` — 12/12 exact-integer checks
of the load-bearing constants from witnesses I derived myself,
including the killing-witness pair (3.47 fails by 40^300·2^55 >
3^1041; 3.474 clears by 40^1500·2^275 < 3^5211), the binding two-θ
line (K1) 40^15·2^4 < 49^15 with margin < 26/1500 in log3, the alpha
soundness flip (15^500 < 3^1237 < 16^500 — the old machine predicate
was genuinely unsound, so the repair is a real mathematical change),
the three interlocks, and both EIM ceilings as exact rationals;
(ii) the staged evidence (tracked evidence + RESOLVE's three edits,
diff-confirmed to be exactly three) re-run whole in my scratch
(`evidence_check_run.log`): census closed 186660/186660 and
883120/883120 by predicate, zero witness failures, cover tree
uncovered=0 at j = 6, 7, 8, cond table matches the expected pattern,
tail 7/7, finite scans 4/0/0 hits none letter-valid, ALL GREEN, exit
0 — judged on printed output; (iii) the binding derivation step
walked fresh from the stated rule: |θ| <= 1/12 twice + 0.1 = 4/15
exactly, closed by (K1); (iv) the captain's minting-rule lens
(F0A5A162 part 4): every proof-prose fence appears in the statement
(convergent levels j >= 4; j = 3 scoped letter-valid with the four
formal hits named; magnitude-2 component excluded by name; imports
declared) — statement block byte-identical to the tracked page, id
and status unmoved. Chain concurrence: CONVERGE (Opus 5) re-derived
all ten monomial rows + both λ-tie exception tables from Lemma N and
exhausted the theorem definition-first to j = 8; RESOLVE (Fable 5)
25/25 constants + spliced-page fidelity (R3). Three independent
hands, zero discrepancies.

**Also of record:** the lead finding (CONVERGE §6.2, the r-free
staircase cover; r = 3 closed at Cond3 levels, candidate; W_mS the
named gap) is NOT the audited central claim — it files as a tier-0
lead on its own evidence (re-run green by RESOLVE; 37.5M-config
direct exhaustion at j = 7 recorded in its logs). The `cond_check`
decoration leg the commissioned audit flagged is closed by the staged
evidence edits (verified in my re-run: leg 2's verdict now threads
into the driver verdict).

**Fingerprint addendum (computed after all writes):**
`1f230961a6cede6848e44242a4bf5e7359581215`, from the worktree root
via exactly:

```bash
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 2.5 — the depth-m collapse identity package (the area-3/W_mS re-pose)

**Model stamp:** Claude (Fable 5) — `claude-fable-5`, this REVIEW
session's own stated identity.

**Timestamp:** 2026-07-30T02:10:44Z (`date -u`). **Iteration:** 2.5.

**Central claim audited:** the depth-m collapse identity package — the
load-bearing result of the RE-POSED branch, staged as mint L618: for
the standard ladder with L337(N1)'s continuant coefficients
A_n = 3^{q_{n-2}} H_n, B_n = 2^{a_n p_{n-1}}, and the depth continuant
K_{r,r} = 0, K_{r,r+1} = 1, K_{r,n} = A_n K_{r,n-1} + B_n K_{r,n-2}:
(i) rho_j D_r − rho_r D_j = (−1)^{r+1} 2^{p_{r+1}+p_r−2} K_{r,j} at
every 0 <= r < j (W2S = the m = 2 instance); (iii) gcd(K_{r,j}, D_j)
= gcd(D_r, D_j) — the transfer cofactor's gcd is EXACTLY
cross-conductor coprimality; (iv) the depth-3 closed form
3^{q_{j-2}+q_{j-3}} H_j H_{j-1} + 2^{a_j p_{j-1}}, odd and prime to 3.
The door bar, the cell A re-aim, and the UC_mS re-pose all lean on it.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.

**Reason.** (a) The whole derivation chain re-derived by hand this
seat: the concatenation law rho(uv) = 3^{q_v} rho(u) + 2^{p_u} rho(v)
from the literal Böhm–Sontacchi sum split at i = q_u; the same law for
D as a one-line identity; the power law by induction; the shared
recurrence for both G in {rho, D}; the determinant by the
two-dimensional solution-space argument (W_{r,·} and K_{r,·} satisfy
the same two-term recurrence, W_{r,r} = 0 forces W_{r,j} =
W_{r,r+1} K_{r,j}); the adjacent Wronskian by sign-alternating
induction from the base W_{0,1} = −2 with the ratio
−2^{p_{r+2}−p_r} = −B_{r+2} confirming the exponent law; the gcd law
by three standard steps (D_j odd makes 2^b a unit; gcd(rho_j, D_j) = 1
by L375(i), read live at tier 2). Every step sound; no division, no
modular inverse anywhere in the identity's derivation. (b) Fresh
re-run in this seat's own hands with code sharing nothing with the
three prior implementations
(`tmp/review_rerun_25/audit_identity.py`, Horner rho, K recovered
independently by exact rational elimination Fraction(W_{r,j}, W_{r,r+1})
— a fourth methodologically distinct implementation): 18/18 checks
PASS, exit 0, ~4.7 s, printed output read — CF certification
(alternation + mediant crossing), identity at all 91 pairs
0 <= r < j <= 13, elimination recovery of K at all pairs, gcd
equivalence at all pairs, the (j,r) = (11,4) counterexample = 23,
depth-3 gcds all 1 at j = 3..13, both closed forms, coprimality to 6,
the W2S anchor at every a_j = 1 level {2, 6, 12, 13}, the Cond_3
truth set {7, 9} and the horizon {8, 10, 11, 12} (+13). (c) The
minting lens (captain F0A5A162 part 4) applied to the staged L618
statement: every fence in the proof prose is in the statement block —
the no-Archimedean-bound disclaimer with the exact j = 14 bit counts,
the universal-coprimality falsity with its exact instance, the
m = 1/m = 2 anchors, the j <= 13 evidence scope with j = 14 routed to
the door's evidence. (d) Record integrity: all three records current
(`2.5` first lines); CONVERGENCE.md stamp claude-opus-5 matches the
deployed 04-CONVERGE pin; RESOLUTION.md stamp claude-fable-5 matches
05-RESOLVE; both seats archived the 2.4 leftovers before writing
(verified paths `tmp/converge/prev/2.4_run/`, `tmp/resolve/prev/2.4/`);
ATTACK's activity row carries no model column (recorded operator
fact; pinned codex/gpt-5.6-sol; $15.57, 59.0 min — clears the
sub-$15 novelty tripwire narrowly, and the anchor/rename test was
genuinely RUN inside the wms probe, verified by CONVERGE and
reproduced by my leg (b)).

**Chain verdicts adopted after spot-verification:** CONVERGE's five
claim verdicts (C1 HELD; C2 HELD three-way with the gcd-headline
nuance — the pose died on size, not gcd; C3 HELD with the
census-convention defect + novelty downgrade; C4 HELD at candidate on
the unverified generalized size/witness lemma; C5 HELD 9/10 with the
kill-test bullet downgraded to 3-RUN/1-elsewhere/1-prose) and its §10
horizon inversion (797/797 at j = 8 full-rebuild-checked, 120/120 at
each of j = 10..13 cross-depth-checked — sample rung, honestly
labeled); RESOLVE's exact byte-equal reproductions of all of it and
its 12-check independent verifier. The census-convention defect is
REPAIRED in the filed bar item 2 (both conventions, both counts, the
wrap-cut relabeling of two of L576's four j = 3 hits); the m = 3
fixation is REPAIRED in bar item 3 + the cell A charge (depth-free
m >= 2, rule-first at j = 8). Also absorbed: the scout's independent
falsification of the universal gcd clause (radio 2B23373F, same
resonance (11,7) = 23) — three independent finders agree exactly.

**Also of record:** r1's bar-defect adjudication (radio 3F45E865)
verified at its central arithmetic in this seat's own hands (the odd
window floor 11235001691093021257303 exceeds X_w = 8.32e21 by factor
~1.3504, so the unframed threshold parenthesis implies the bar's own
main sentence — unsatisfiable as written; the framed form mu >= x is
what L2's tier-2 minimum rotation delivers to the census route) — the
replacement prose files this pass on the full_window door and the
return_time_census_path gap r1. The corner leaf's L588:194
display-gate offense (\ldots vs the gate's literal-... marker grammar)
verified and repaired one-character upstream this pass.

**Fingerprint addendum (computed after all writes):**
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash: the
claim-bearing surface was filed and committed at 525fb7c4 — the
REVIEW filing commit, made before this token so the cells MANAGE
spawns pin committed bytes — leaving no uncommitted claim-bearing
diff), from the worktree root via exactly:

```bash
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 2.6 — the corner-prefix budget exclusion (census r2's first construction step)

**Model stamp:** Claude (Fable 5) — `claude-fable-5`, this REVIEW
session's own stated identity.

**Timestamp:** Thu Jul 30 05:41:06 UTC 2026. **Iteration:** 2.6.

**Central claim audited:** L619, the staged mint of record
(`tmp/resolve/promote/01_L619_mint_package.md`) — the corner-prefix
budget exclusion, unconditional at the m = 92 corner cell: for every odd
x in (T, X*] whose T-orbit closes at the cell and every 2 <= k <= 122,
the exact prefix carry budget obeys B_k <= x/T − 1 + 2^{k−f}(2/3)^K
< (D+1)/t_0, so the strict integer class predicate b·t_0 > (D+1)·3^f
kills whole shared-prefix classes of candidate cycle elements (not just
minima) — with the chain's surrounding products (the sound door
figures, N1's no-finite-horizon theorem, the price bracket
[2^56.15, 2^64.44]) audited beside it.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.

**Reason.** (a) The whole proof chain re-derived by hand this seat: the
Y_i = 2^i(x_i+1)/3^{f_i} invariance on odd steps (2^{i+1}·3(x_i+1)/2 /
3^{f_i+1} = Y_i exactly) and the 2^i/3^{f_i} gain on even steps, giving
the sign-sensitive identity 2^k(x_k+1)/3^f = x + 1 + B_k; closure
B_A = (x+1)Δ/3^K = (x+1)/T via L371(i) (read live, tier 1); the
adjacent-swap argument (an even,odd → odd,even swap multiplies exactly
that even term by 2/3 and leaves all later terms unchanged — both
orders exit position i+1 at the same time and odd count), so odds-first
attains the exact tail minimum R_min = (2^A − 2^{k+K−f})/3^K by
geometric sum; the expansion B_A − R_min = x/T − 1 + 2^{k−f}(2/3)^K
re-done by hand; the cap chain (x ≤ X* and T > t_0 strict give
x/T − 1 < D/t_0; (2/3)^3 < 1/2, K > 591, k ≤ 122, t_0 < 2^74 give the
tail term < 1/t_0); the constant facts (K even ⟹ 3^K ≡ 1 mod 8 ⟹
Δ ≡ 7 mod 8 ⟹ Δ > 1; A odd ⟹ Δ ≡ 2 mod 3 ⟹ gcd(Δ,3) = 1 ⟹ T
non-integer); and the mod-4 minimality residue (x ≡ 1 mod 4, x > 1 ⟹
T²(x) = (3x+1)/4 < x since 3x+1 ≡ 4 mod 8). Every step sound; the
"moreover any cycle element" strengthening is warranted (the argument
consumes only orbit closure). (b) Fresh re-run this step of the staged
evidence from a digest-identical copy
(`tmp/review_rerun_26/l619_main.py`, sha256 e071f539… equal to the
staged file): **16/16 checks PASS, exit 0, printed output read** —
458,748 prefixes with the swap lower bound (130,913 equality cases),
163,840 budget+rho identity checks, odds-first attainment witnessed,
the trivial-cycle closure, and all derived constant facts (Δ residues
via modular exponentiation, 3^K never formed). (c) RESOLUTION.md
spot-checked at its D1 correction in this seat's own exact arithmetic:
fragments 12,699,861 + 12,543,673 = 25,243,534, cross-check
raw_odd − nblocks·2^24 = 25,243,534 exactly, and CONVERGE's overcount
isolated to precisely the t_0-inclusion (my [t_0, first_base) count
reproduces its 12,699,862) — RESOLVE's numbers win, as its record
claims. raw_odd = 2,999,278,727,230,463,750,030 reproduced (matches
L370's carried count).

**Chain verdicts adopted after spot-verification:** C2's cycle-minimum
FAILURE (the pathmerge/mod-9 predicates are prior-art-correct algebra
but unsound as census exclusions — the odd-step-into-y branch is
provably unreachable before descent fires; files as the binding fence
on r2); C4's sound re-basing (E_raw = 8.2510e19, E_live ≥ 8.2366e19,
f ≥ 0.0274631378, ratio 0.1766 — the attack's 0.2373 was computed on a
base the pathmerge cut is not entitled to produce); N1 (RIGOROUS: no
finite shortcut horizon 2 ≤ h ≤ 72 empties the window — the all-odd
class n ≡ −1 mod 2^h is budget-blind (B_h = 0) and descent-blind
((3/2)^h > 1), inhabited through h = 72; h ≥ 73 classes have ≤ 1 window
representative — so the census CLOSE is a purchase, never a
finite-horizon theorem); N3 (the door bar as written is
non-discriminating — the mod-4 remark already scores f = 1/2 at cost 0;
the total-cost-to-finish restatement is the repair); N6/N7 (the
unconditional two-sided price bracket [2^56.15, 2^64.44] class-ops).
Radio hygiene verified: ATTACK's premature p8 (CF3A56F9) was corrected
on-thread by CONVERGE at p8 (DD4E7C81 + two follow-ups); nothing
radioed as a kill.

**Also of record (inbox, provisional child results — noted, not
adjudicated here):** pool #2 steward verdicts arrived (L587
refuted-as-stated on three statement-surface witnesses with the
exclusion core surviving; L576 refutation-failed; L588
refuted-as-stated on the unqualified descent-index sentence — exact
witness x = 1, repair shape = the x > X_w frame qualifier its own proof
derives; note the corner window (T, X*] sits entirely above X_w, so
L619's dossier-fenced conditional branch cites the FRAMED use).
Adjudication follows the steward branch merge at 2.7 PREPARE. The
corner child completed (L573/L574/L575 re-confirmed, finishing);
`uck_one_defect_probe` reported COMPLETE at p7 (hardened-for-minting
skeleton); wms 32.1 reports (S1) proved at candidate with a mandatory
pre-mint statement repair — all 2.7 intake.

**Fingerprint addendum (computed after all writes):**
`6760b683e9eaf04e438f0a4556ef2ae695b226c3`, from the worktree root via
exactly:

```bash
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 2.7 — the corrected obstruction package (fixed-conductor route dead) + the deep all-odd sweep

**Model stamp:** Claude (Fable 5) — `claude-fable-5`, this REVIEW
session's own stated identity.

**Timestamp:** Thu Jul 30 09:29:05 UTC 2026. **Iteration:** 2.7.

**Central claim audited:** the corrected obstruction package that kills
the fixed-conductor class-instrument route on corner_integrality_path
gap g1, together with the deep all-odd sweep — the load-bearing legs:
(1) the x-free identity b_A(ε) − S(ε) = 2^A − 3^K on EVERY parity word
(closure-free telescope), hence closure forces d | b_A for every
d | Delta with x cancelling exactly — counting over the admissible
completion set is the demand's ONLY lever; (2) conductor uniqueness —
p = 17218217 is the only prime divisor of Delta below 2·10^8 and
v_p(Delta) = 1, so the whole x-free modulus at the cell is 2^24.04
against an exhibited admissible sub-family of 2^28 completions
surjective onto Z/p; (3) the reach bound |R_k| ≤ 2^{72.345−k} with the
dominance crossover at k ≈ 48.3 — every enumerative fixed-conductor
certificate is dominated at every depth; (4) the deep all-odd sweep:
every one of the 340,978,513 corner-window integers with
v_2(n+1) ≥ 44 descends below itself, so no corner-cell cycle minimum
has s_1 ≥ 44 (with s_1 ≤ 72 PROVED by the window's strict sub-octave,
and s_1 = 72 pinning the single integer 3·2^72 − 1); and beside them
the ATTACK's instrument C1 (the exact class-level forced-residue map)
HELD at candidate with its scope fences.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.

**Reason.** (a) This seat's own audit script
(`tmp/review_rerun_27/review_audit.py`, implementations shared with
none of the three prior seats): **ALL 17 CHECKS PASSED**, printed
output read — the identity on all 8190 words through A = 12 (own
recursions from the statement blocks); 21 closing orbits both signs
at A ≤ 13 with ZERO divisor violations (the x-freeness consequence);
the strict sub-octave 2^73 < t_0 < X* < 2^74; the v = 73 stratum
empty and v = 72 pinning n = 3·2^72 − 1 = 14167099448608935641087
(exact enumeration over odd u); the class-size formula reproducing
340,978,513 exactly (brute-force-validated counter); a FRESH
exhaustive sweep of strata v = 58..74 in this seat's own code (20,811
integers, no jump identity, all killed, max 539 T-steps) — the third
independent implementation of the sweep, agreeing with CONVERGE's
Python run and RESOLVE's C shards; the punt integer
12992257939453257973759 re-descended (325 odd steps, peak 127 bits —
RESOLVE's overflow-guard finding confirmed); p | Delta and
v_p(Delta) = 1 by own modular exponentiation plus an independent
no-hit sieve below 3·10^6. (b) The repair witnesses re-verified in
this seat's hands: L588's x = 1 (word-descent at j = 1, no integer
descent — by hand); L587's witness 3 by exact integers via lower
convergents (2^1054 < 3^665, 2^30 < 3^19, exponent bookkeeping
1054·9487 + 30·27 = 10000108 > 10^7) — note this seat's own first
attempt used 485/306 in the wrong direction (it is an UPPER
convergent) and was corrected in-pass; the witness itself is sound.
(c) CONVERGE's downgrade of the ATTACK's bar inference verified at
its crux in my own arithmetic (C2's family pinned at s_1 = 73; no
window integer has v_2(n+1) = 73 — my check C2), and its in-pass
CORRECTION withdrawing the two-completion-lens over-claim was checked
against `wiki/approach_vetting.md`'s scoping paragraph read live —
the corrected reading (x-free ⟹ counting is the only lever; the twin
control at (7,11) PASSES with teeth) is the reading of record.
(d) Record integrity: all three records current (`2.7` first lines);
CONVERGENCE.md stamp claude-opus-5 matches the deployed 04-CONVERGE
pin; RESOLUTION.md stamp claude-fable-5 matches 05-RESOLVE; RESOLVE
archived a dead same-iteration predecessor before writing
(`tmp/resolve/prev/2.7_dead/`, verified present) and adopted nothing;
ATTACK's activity row carries no model field (recorded operator fact;
pinned codex; $10.23, 46 min — under the plan's $15 novelty alarm,
and the mandatory rename/anchor test was RUN and is decisive: the
mechanism IS L573's conductor test re-coordinatized, which the attack
itself declared).

**Chain verdicts adopted after spot-verification:** C1 HELD at
candidate (CONVERGE's closure-free telescope is the cleaner proof and
is what files); C2 HELD as a finite computation with its bar
inference DOWNGRADED (candidate-empty relaxation — the non-kill does
not transfer; adopted, my own arithmetic at the crux); kill test 3
vacuous-as-run/passes-with-teeth and kill test 5 downgraded
(adopted); NW2 (s_1 ≤ 72, repair-grade sharpening of L575(ii) with
in-tree prior art named); NW3 with RESOLVE's independent C
re-implementation (340,978,512 killed in-C + 1 punt resolved big-int,
zero survivors, zero caps) and my third partial implementation;
NW4/RESOLVE-R2 adverse selection at production scale (h = 70 marginal
17.199 ± 0.046, 250M samples — r2's projected interior invalidated,
rigorous endpoints untouched); NW5 conductor uniqueness (RESOLVE V5
plus my F-leg); NW6 reach/dominance (RESOLVE V6 plus my C4/C5 window
arithmetic). RESOLVE's L575 clause-(ii) hypothesis catch (the staged
cap-72 needs the window FLOOR t_0 < n, which the current clause
lacks) verified by construction: without the floor, n + 1 = 2^73
would be admissible and s_1 = 73 attained — the manifest's hypothesis
edit is mandatory, and the filing executes it.

**Also of record:** the docket plan's A-items were staged exact by
RESOLVE (L587/L588 repaired statement blocks with witnesses
re-verified; L587's wrap ν = −1 repair carries an OPEN PROOF
OBLIGATION — the branch's size estimate is absent from the frozen
proof — named for the roadmap, not discharged). Post-plan radio logged
by RESOLVE: wms STEER correction 330F1427 (Cond_3 truth set inverted
in my 2.6 steer — {7,9,14} is the covered set; binding on grading and
future steers, folded into memory this pass); wms COMPLETION at
742B876C (bar 1–5 staged, no mint, grading intake = 2.8); scout 26.5
fan-out killed at step exit (infrastructure, 0 reports, debt booked,
verified fix recorded — relaunch rides its own tranche).

**Fingerprint addendum (computed after all writes):**
`e3959cd125194a0f8e9ad02581e463bd6bee32ef`, from the worktree root via
exactly:

```bash
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 2.8 — Theorem M21-X (door bar 6, the mixed 2+1 rung) + the corner docket's second repair wave

**Model stamp:** Claude (Fable 5) — `claude-fable-5`, this REVIEW
session's own stated identity.

**Timestamp:** Thu Jul 30 12:58:23 UTC 2026. **Iteration:** 2.8.

**Central claim audited:** Theorem M21-X, the ATTACK's candidate proof
of door bar item 6 (`tmp/attack/mixed_rung_proof.md`, staged corpus
form `tmp/resolve/promote/bar6_mixed_rung/mixed_rung.md`): for every
j >= 3, every rotation of s_j, and every letter-valid mixed 2+1
configuration on the cyclic standard necklace, D_j does not divide
rho(w'); uniform over every letter-valid site for j >= 7 via the
binomial coalescence (M+) = +13·2^{E_r}3^{q−r−2} /
(M−) = −2^{E_r−1}3^{q−r} and a two-frame T/H normalization on tier-1
L372 inputs only; j = 3..6 definition-first exact tables. Audited
beside it: the three riders (L618 self-containment, L587 wrap ν = −1
splice, independent_caps.py:167 repair) and the four pool #3
adjudication cruxes.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.

**Reason.** (a) The load-bearing steps re-derived by hand this seat:
the seam-move increment law (a move (r,d) changes only E_r, giving
Δρ = 3^{q−1−r}2^{E_r}(2^d−1)); both coalescence identities with the
exact 9+4 = 13 and −3−6 = −9 arithmetic, each consuming e_r = 2 —
letter-validity is load-bearing exactly as the attack's own retraction
records; the no-third-family classification (a |d| = 2 move drives a
letter of {1,2} nonpositive and only the adjacent unit seam on that
letter's other side repairs it); A − V >= 1 including all three lifted
endpoints; Frame T's exponent arithmetic (ℓ(θ_j+θ_{j−1}+1/10) < 4/15
< 1; 2/27 < 3/10) and nonvanishing (3-adic at B >= 1, parity at
B = 0); Frame H's trade/normalization split at λ = min(A, V+p), the
191/60 constant (66+120+5)/60, the (LC) closure
q−Q−(q'+Q+8) >= (6/5)Q+4 > 4, and 3-adic nonvanishing via
q−B = r+δ >= 1; the (2) ⟺ (4) reversibility (U a unit mod D via (W)
and D odd); T/H partition totality. All sound. (b) The four consumed
L372 facts read LIVE against `L372_area1_shell/_proof.md` (tier 1):
(S) at :44–48, (W) = eq (4) at :61, (V) balanced-path corollary with
v_m ∈ {E_m, E_m−1}, (LC) = Cond+(j) at :171 with 3.2 = 16/5 and +12
exact — no strengthened citation. (c) Fresh re-run in this seat's own
hands with code sharing nothing with the four prior implementations
(`tmp/review_rerun_28/review_audit.py` — direct-necklace method: no
lift coordinates, no frames; rebuild the perturbed word, compute rho
from its definition, test divisibility): **ALL PASS, printed output
read** — census counts 2/4/14/18/104/226 at j = 3..8 (total 368)
match the driver and CONVERGE's IND-4 exactly, zero hits, zero
coalescence-identity mismatches at every letter-valid site,
divisibility rotation-invariance confirmed directly (base + perturbed,
all cuts, j = 3..6), the (3,N,3) letter-invalid control reproduced
(word (2,1,1,0,4), rho = 325 = 13·25 IS a hit at every one of its 5
cuts while the coalesced M− value 277 is not — the fence is real), and
the planted coefficient-12 control mismatches everywhere. (d) The
pool #3 adjudication cruxes re-verified in this seat's own arithmetic
before any label motion: L575's necessity threshold (s = 138 fails
for every window T, s = 139 clears; the report's 67-digit value
reproduced digit-for-digit); L574's exact floor 221648310657874607 ∈
(2^57, 2^58) so "< 2^30" is false while the needed < 2^58 bound is
true; L573's false method sentence read live at `_proof.md:65` against
the actual `primitive_checks` prime-cofactor code at
`evidence/main.py:374`; L618's Imports paragraph read live at
`_proof.md:13–19` (names L337(N1)/(N2) tier 0, omits L372) with
`depends_on: [L337, L375]` at `_index.md:53` — the (e) failure is
exactly as filed. (e) Record integrity: all three records current
(`2.8` first lines); CONVERGENCE.md stamp claude-opus-5 matches the
deployed 04-CONVERGE pin; RESOLUTION.md stamp claude-fable-5 matches
05-RESOLVE; both detached seats archived the 2.7 leftovers before
writing; ATTACK's activity row: $16.32, 54.9 min — above the sub-$15
novelty alarm, and the L576 rename test was RUN with the answer
verified by CONVERGE (the coalescence-before-collapse step is not a
renamed L576 table; the honest novelty is the binomial reduction).

**Chain verdicts adopted after spot-verification:** CONVERGE's four
HELD verdicts and both label corrections (census-total phrasing;
per-LEVEL envelope vs per-site certificate — closed by IND-5, re-run
byte-identical by RESOLVE, 146,008 sites certified, 5 size failures
all at j ∈ {3,4,6} exactly below the analytic threshold); RESOLVE's
five prose-site completion of the L618 repair manifest; the
kill_tests.py relocatability repair (tested both modes); the (W2)→(WM)
label rename in the L587 splice (collision with Lemma 5's witness
name, verified in the live proof text); V2's wms-steer inversion
finding (the 2.6 steer was wrong, the child caught it — chain evidence
FOR the child; correction 330F1427 stands binding). CONVERGE's NEW
adjacent-cluster transport lemma files as a LEAD at tier 0 on its own
evidence (per-site certificate at j = 7,8 only; envelope closure
j = 7..13; j >= 14 via L328 — scope stated in the lead's own text).

**Also of record:** the (3,N,3) letter-invalid witness is the walling
brick for any future formal-site strengthening pose (theorem-grade
exact computation). The root ACKED the candidate at tier-0 with honest
fences (29DB0E95). Scout 26.6 delivered 4 worth-a-node leads (its
branch, unmerged — provisional, 2.9 intake).

**Fingerprint addendum (computed after all writes):**
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash: the
claim-bearing surface was filed and committed at 42d65f43 — the REVIEW
filing commit, made before this token so pool #4's freeze pins
committed bytes — leaving no uncommitted claim-bearing diff), from the
worktree root via exactly:

```bash
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 2.9 — the L328 wall (C2 + NEW-3) and the verified selector arc

**Model stamp:** Claude (Fable 5) — `claude-fable-5`, this REVIEW
session's own stated identity.

**Timestamp:** Thu Jul 30 17:22:21 UTC 2026. **Iteration:** 2.9.

**Central claim audited:** the iteration's lead finding — C2 + NEW-3,
the L328 wall: no argument whose Diophantine input is L328's effective
measure (or anything it dominates) together with ANY finite certified
prefix of log_2 3's continued fraction can prove DE(b), witnessed by
beta_n = [certified prefix; 2,2,2,...] — beta_n satisfies L328's own
inequality STRICTLY more strongly than log_2 3 does (all digits <= 55
for n <= 120, so |beta − p/q| > 1/(57 q^2) > 1/(360 q^{143/10})),
agrees with log_2 3 on every certified digit, confines its
W1-admissible depths to the prefix (the 2-tail forces
N_r = p_{r−1} − p_r − 21 < 0), and has an explicit finite killing
level (j*(10) = 950) beyond which every depth fails (W) while (G)
holds and Cond_3 fails — exactly the levels the selector exists for.
Audited beside it: the surviving selector arc the wall reframes (C1
adjacent-depth window, C4 H4-deletion, C5–C7 renewal ladder, NEW-1/2/4,
RESOLVE's (S2) leg) and rider R1's j = 8 closure (C3).

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.

**Reason.** (a) Fresh computation in this seat's own hands
(`tmp/review_rerun_29/audit_c2_wall.py` — SIXTH methodologically
distinct implementation: own convergent recursion, own W/G transcribed
live from `selector_theorem.md:82–95` this step, 9^{m−2} materialised
exactly, no floats): ALL CHECKS PASSED, printed output read — the
ten-digit cylinder proved by two exact big-int power comparisons
(2^24727 > 3^15601, 2^25781 < 3^16266); admissible depths in 3..948
exactly {6, 8} with N_6 = 212, N_8 = 21544 (matching all five prior
implementations); W2's exact flip at r = 8 between j = 949 (pass) and
j = 950 (fail) and NO depth passing at 950; (G) holding at 950 for
both depths (the death is W, never G); Cond_3's first disjunct failing
identically on the tail (q_j − 3q_{j−1} = q_{j−2} − q_{j−1} < 0); the
L328 interface dominated with margin (q_{k+1} <= 25 q_k, exact
10th-power rows). Planted control (window widened one 9-step) exits 1.
(b) Hand re-derivations this seat: the (W)-to-W1 algebra
2(p'−p) − (p'+p−2) − 23 = p' − 3p − 21 (transcription verbatim-faithful
— no straw man); the 2-tail kill; the Cond_3 tail identity; the
badly-approximable domination; NEW-3's finite-prefix generalization
(finitely many admissible depths, each with fixed (W)-LHS, against a
strictly increasing unbounded RHS — a monotonicity argument, sound).
(c) Record integrity: all three records current (`2.9` first lines);
CONVERGENCE.md stamp claude-opus-5 matches the deployed 04-CONVERGE
pin; RESOLUTION.md stamp claude-fable-5 matches 05-RESOLVE; RESOLVE
archived the 2.8 leftover before writing; ATTACK's activity row
carries no model column (recorded operator gap — CONVERGE flagged it;
$28.40, 110 min, inside the plan's band, novelty alarm not fired).

**Adjudication of the one recorded disagreement (C1's seam-range
step):** RESOLVE's reading ADOPTED. The printed chain needs
p_j < alpha*q_j + (2 − alpha) with 2 − alpha ≈ 0.415; the classical
bracket |q_j alpha − p_j| < 1/q_{j+1} <= 1/5 (j >= 2) supplies it
amply, and "the standard convergent error" reads as that bracket —
the chain is sound as written; CONVERGE priced the error at the loose
|theta| < 1 form. Repair executed at filing: one display line naming
the 1/5 bracket (no (S2) dependency added). No verdict changes.

**Chain verdicts adopted after spot-verification:** CONVERGE's 7/7
HELD (its C4 walk includes exhaustive shape-uniqueness enumeration and
the (13,15) exception recomputed from the corpus A-rule; its C3
verification includes a fully independent reimplementation with the
floor-rule word construction); RESOLVE's spot-check of C4 (PASS), its
(S2) exact leg (11/11 rows, both controls flip, constants confirming
s1_size_lemma's Step 7 — honestly labelled NOT novel), and its
EDIT_MANIFEST. The four breakthrough flags stand as ranked: (1) the
wall, method-independent; (2) H4 deleted from a tracked hypothesis
set; (3) the binding constraint moved to (G) with the ceiling shown
intrinsic (~0.83 exponent slack read on the live page); (4) DE(b)
DECIDED on j = 8..117 (all 68 Cond_3-failing levels certified) with
the residue sharpened to 1-heavy runs vs the log_2 q ceiling.

**Also of record:** DE as posed is NOT proved — the done-condition
lands on its OR branch (exact obstruction filed with witness; partials
graded honestly); NEW-1/3/4 are single-mind material fenced
not-to-be-composed-on until pool #5's lot returns; the (S2)
self-containment gap is closed by RESOLVE's displayed leg; DE(c)
beyond m = 2 stays open (41/62 short tails coprime — failure of the
sufficient test is not a shared factor). RESOLVE's p8 root radio
(28197948) carried the win-shaped signal with tier honesty — correct
per the fleet term.

**Fingerprint addendum (computed after all writes):**
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash: the
claim-bearing surface was filed and committed at 89b835b8 — the REVIEW
filing commit, made before this token so pool #5's freeze pins
committed bytes — leaving no uncommitted claim-bearing diff), from the
worktree root via exactly:

```bash
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 2.10 — the demand-set theorem (HR ∧ WR ∧ CP) and the ladder-growth reframing

**Model stamp:** Claude (Fable 5) — `claude-fable-5`, this REVIEW
session's own stated identity.

**Timestamp:** 2026-07-30T21:01:56Z (`date -u`). **Iteration:** 2.10.

**Central claim audited:** the corrected demand-set package for door
bar 4 — the pose's OR branch fired: (claim 1) the 2.9 arithmetic-average
residue characterization is REFUTED by the exact periodic word
(2,2,1,2,1,2,1) (average 11/7 > 3/2, transfer trace 127, det −1,
f(2^7) = 127 > 0 so the Perron root is strictly below 2^7 — fails (G));
(claim 2) the corrected exact three-clause demand HR ∧ WR ∧ CP with
exact constants (the heavy-run recurrence, the all-1 Fibonacci ceiling
F_{t+1}q_h + F_t q_{h−1} > 2^{t+2}, coefficient 1/log_2(2/φ) exact);
(claim 3) the finite full-availability certificate — every level
8 ≤ j ≤ 117 has a common (W)/(G)/conductor-coprime depth (the new CP
leg via H_d = gcd(2^d−1,3^d−1) and the cross-powering identity (9));
(claim 4) the clause reconciliation — the 2-bar self-repairs (G)
forever and dies through (W) expiration (beta_10 at j = 950), while
1-heavy runs die through (G); (claim 5) the consecutive-semiconvergent
demand-shrink is DEAD (no new W1-active depth on digits 1–2; the
sign-uniform outer extension refuted by the (11,7) twin cell,
Δ = −139, carrying the realized 3n−1 seven-cycle of 17). On top:
CONVERGE's lead finding — the residue is a ladder-GROWTH demand
((A″): HR(j) ⟺ q_j·2^{r_j−1} > 2^j; one horn of a disjunction; the
target object is liminf(log₂q_j − j), Lévy growth, not run length) —
and RESOLVE's norm-bound theorem (λ(M(w)) ≤ (1+√2)^a φ^{t−a};
φ(1+√2) < 4; density ≤ 1/2 fails (G) at every word length; crossover
density certified in (σ*, 7/13], σ* ∈ (0.5296, 0.5297)).

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.

**Reason.** (a) Fresh computation in this seat's own hands
(`tmp/review_rerun_210/review_audit.py` — SEVENTH methodologically
distinct implementation: CF of log₂3 certified by directed-rounding
repeated squaring at scale 2^4200, 1300 certified binary digits, no
series and no library log — distinct from the attack's Fraction-atanh,
its independent 1000-term audit, CONVERGE's decimal.ln, RESOLVE's
scaled-integer atanh, and both 2.9 engines; predicates transcribed
live this seat from `selector_theorem.md:50-100`): **33/33 checks
PASS, printed output read, exit 0; planted control (tampered payload
digit) exits 1 with 2 named FAILs.** Highlights: 120 CF digits ==
attack payload; 68 Cond_3-failing levels; (A″) ⟺ raw (G) at all 110
levels; W&G&coprime witness at every level with max chosen determinant
667 (the attack's number, reproduced by my own smallest-determinant
search); the identity-(9) method == direct big-int gcd on all 45 pairs
3 ≤ r < j ≤ 12 including the (4,11) → 23 fixture; beta_10 first dead
level 950 with G(8) alive and W(8) dead there and Cond_3's first
disjunct firing on the whole tail; the r = 6 object-dependence
(W(6,14) alive by one bit, W(6,15) dead — RESOLVE's correction 4);
T_1(8) = 37 exactly with the t = 38 witness value (RESOLVE's
correction 3); zero survivors at 2-density ≤ 1/2 through t = 18;
(13,7) survivors exactly the 13 rotations of 2^7 1^6 (RESOLVE's
correction 2); (18,11) zero failures — band at 18 is {10} (RESOLVE's
correction 1); σ* certified in (0.5296, 0.5297) by my own
joint-squaring log brackets; the norm bound word-by-word at t ≤ 12;
the twin 17-orbit rebuilt (valuations (1,1,1,2,1,1,4), ρ = 2363 =
17·139, (3^7−2^11)·17 = ρ); (11,7) = (p_3+p_2, q_3+q_2) at a_4 = 2.
(b) Hand re-derivations this seat: the norm-bound proof whole
(symmetric transfer matrices so spectral norm = spectral radius —
eigenvalues (1±√5)/2 and 1±√2; submultiplicativity; the integer
certificate √2+√5+√10 < 7 ⟺ φ(1+√2) < 4; a ≤ t/2 ⟹ λ < 2^t);
the (A″) algebra (q_j > 2^{m+1} at the largest active depth, (G)
monotone in r); the cross-powering identity (9) (prime power ℓ^k
dividing D_r and D_j forces 2^d ≡ 1 and 3^d ≡ 1 mod ℓ^k at the
determinant d, so gcd | H_d — my derivation, then machine-validated);
claim 1's trace/det arithmetic (97·30 − 41·71 = −1; f(128) = 127).
(c) Record integrity: all three records current (`2.10` first lines);
CONVERGENCE.md stamp claude-opus-5 matches the deployed 04-CONVERGE
pin; RESOLUTION.md stamp claude-fable-5 matches 05-RESOLVE; both
detached seats archived the 2.9 leftovers before writing; ATTACK's
activity row $13.10/44 min — the plan's sub-$15 novelty alarm FIRED
and was DISCHARGED by CONVERGE's rename/anchor test with the right
answer (heavy 2.9-architecture reuse, genuinely new: the CP leg, the
exact HR constants, the average refutation, the semiconvergent
verdict; 950 inherited from 2.9 — the one thing SUMMARY.md omitted).
RESOLVE's engine-2 digest addendum (57b26076… final bytes) is
consistent as it sits.

**Chain verdicts adopted after spot-verification:** CONVERGE's five
HELD verdicts (its own engine + exact power-comparison CF
certification through i = 13) and its dossier_check NOT-VERIFIED
(path assumption; RESOLVE closed it with a digest-proven staged copy,
14/14 + control); RESOLVE's four exact-witness corrections to
CONVERGE's new-work numbers — ALL FOUR independently confirmed by my
engine ([R4e], [R4f], [R5b/c], [R3e]) — plus its two display notes;
the digest adjudication (66e943b5… is the staged engine; MANIFEST
item 6's 97b08d7c… matches nothing — dropped at filing). The one
chain disagreement of record ((D)'s weight framing) was settled
between the seats and the manifest carries the agreed form.

**Also of record:** pool #4 COMPLETED mid-iteration (radio 1BCF2415):
L575/L573/L574/L618 refuted-as-stated, L619 refutation-failed, M21-X
refuted-as-stated on exit contract with the math surviving — verdicts
on the steward branch, UNMERGED (completion-only rule; the captain's
merge-up hold 071D1582 binds the standings); intake = 2.11 after the
completion merge at MANAGE. Nothing in this iteration's chain leans
on those four rows (fence receipt verified). The frontier collision
CONVERGE named (CP's asymptotic form needs effective
gcd(2^d−1,3^d−1) — exactly the ineffective BCZ frontier) files as a
door fence line. The scout survey re-aim (Lévy growth, not run
length) is MANAGE's steer note.

**Fingerprint addendum (computed after all writes; recorded at the
2.10 MANAGE seat — the REVIEW session ended at its step boundary after
the filings, before the token landed; the claim-bearing surface was
then committed unchanged at f5846e4a, the REVIEW filing commit, so
pool #6's freeze pins committed bytes):**
`9f9065e0f866fdd04914afc2f5b2e77abccc6e72` — the non-empty residue is
exactly the pre-existing runtime-regenerated evidence-output diffs in
the L527/L528 commons (present since this iteration's start, outside
this node's filing surface), from the worktree root via exactly:

```bash
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Gate-battery note of record: the final battery run reached the
evidence-leg tail with every gate green (ledger, wiki update+lint ×3,
ledger --check, reflint, display-gate — `set -e` ordering proves it);
the run was cut by the session boundary mid-way through OTHER areas'
merged evidence legs. The two regenerate-on-demand output trees it
re-created were removed before the filing commit per the standing
rule.

## 2.11 — the pricing wall (Lemma C + Lemma D + R1) and the mod-Δ collider design

**Model stamp:** Claude (Fable 5) — `claude-fable-5`, this REVIEW
session's own stated identity.

**Timestamp:** Fri Jul 31 00:22:33 UTC 2026. **Iteration:** 2.11.

**Central claim audited:** the iteration's lead finding — the pricing
wall on the mod-Δ collider's covering mechanism: any RC92 certificate
whose leaves close by lattice-disjoint rational intervals (dossier
operation 5, first mode) carries at least ⌈N_occ/2⌉ total intervals
(Lemma C), and N_occ ≥ 2^70.02 is PROVED for the m=92 class (Lemma D:
the descending-comb family's residual closure is the full interval
I = [1995/601, 633/115] via the Hutchinson attractor of the rational
IFS f_{(k,e)}(x) = c_k + r_{(k,e)}x, 4δ-dense at depth 91; R1 closing
membership — no held predicate prunes the family), so the floor
≥ 2^67.09 leaves (depth-20-compliant) stands against the door's
2^64.44 census finishing ceiling: over the finish by 6.3–24×,
unconditionally for interval closure. Audited beside it: the signed
residual-carry first lemma (the design's brick), the four pre-kill
gates with CONVERGE's gate-4 downgrade, the horn-2 (parity-cylinder)
pricing at mixed rungs, and the full-modulus exponential-congruence
lead with its m=1 kill.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.

**Reason.** (a) Fresh audit in this seat's own hands
(`tmp/review_rerun_211/review_audit.py` — SEVENTH methodologically
distinct implementation; printed output read, `REVIEW AUDIT PASS: 0
failures`): the IFS covering step upgraded to EXACT RATIONALS — the
maps are rational (r_{(k,e)} = 2^{k+e}/3^k, c_k = 3(1−(2/3)^k)), the
extreme fixed points are exactly 1995/601 and 633/115, and the four
images of I cover I with strictly positive exact overlaps
(0.223894/0.152333/0.316101 as floats) — both prior implementations
used high-precision Decimal; this closes the covering step exactly.
N_cells = (X*−t₀)/4 = 1499639363615231875015 by exact integer
arithmetic; floor(T) reproduces the ledger t₀ at Decimal precisions
160 AND 320 from the L229 cell data (read live, tier 1);
log₂T = 73.25041842919433851; band top 1.53391691602650261472;
depth-91 truncation error 2^−83.03 ≪ 4δ = 2^−71.25; N_occ bound
2^70.0242, occupied fraction 80.06%, threshold 2·2^64.44 = 2^65.44
cleared by 4.58 bits. Lemma A verified exactly against a from-scratch
rational-orbit simulator on ALL 15 block words of the (5,8) cell —
definitional budget = block closed form = δ(x+1) at the true fixed
point (my own first ρ used 2^(evens-before) where the T convention
needs 2^(position); the bug was mine, caught by the closure check and
fixed — identity (10) is x₀-independent and correctly passed both
ways). The m=1 corollary's size relation verified
(A−K = 1.2e20 < log₂Δ ≈ 3.259e20). (b) The certificate-semantics
reading verified against the dossier's own schema text
(`design_dossier.md` ~:200): RC92's root is "the full
R⁹²_corner ∩ (1,2) state" — the cover must contain every class word's
residual, integral or not, so Lemma C is correctly aimed. (c) The
regrade premise verified in current bytes: all four corner rows carry
`status: proved` (L573:68, L574:81, L575:76, L618:57) while pool4's
refuted surfaces sit verbatim in the tree (L575's false twin-duty
sentence at `_index.md:135-137`; M21-X's
`per_site_certificate.py` has ZERO `sys.exit` occurrences and falls
off the end after printing failures — exactly pool4's lot-6 finding).
(d) RESOLUTION.md spot-checked per protocol: R1's engine re-run fresh
in my hands (`comb_membership.py` → `COMB MEMBERSHIP PASS: 0
failures`, planted control 64/64 displaced); its F1/F2 findings and
the staged manifest's hunks each verified against named bytes.

**Nit recorded, no defect:** my independent N_occ bound
(1200537821090292873156.6) differs from ifs_interval.py's printed
1200537821090292886602 at the 14th significant digit (relative
1.1e−14; an endpoint/rounding convention difference). Both equal
2^70.0242 and clear the threshold by the same 4.58-bit margin; the
filed page carries the engine's printed value as that engine's output
and this entry records the independent agreement to 13 digits.

**Chain verdicts adopted after spot-verification:** CONVERGE's claim-1
HELD (with its elementary injectivity repair — the argument that v₂
reads the first even symbol, which I re-walked and endorse), gates
1–3 HELD,
gate 4 DOWNGRADED (demand-inhabitedness, not a spend certificate —
the adverse table is right: every stated ingredient is inhabited on
the twin's realized 17-cycle in mirror form, so the twin-spend
obligation transfers whole to any future kill content on the
full-modulus lead), claims 3–4 HELD at computational evidence,
headline HELD; RESOLVE's R1 (min-rotation theorem for ascending
combs — hand-walked: block starts ascend strictly by
2^{λk_j−e_j} > 2^0.5, interiors exceed their block starts, block 92's
even run descends by exact halvings to x₀ itself), R2 (per-class
cylinder reading is the textual one — the dossier's operation-5 text
read directly), R3, and F2's direction correction (ψ ascends; minimum
at MINIMAL excess — conclusion unchanged). The horn-2 rungs adopted
as labelled: candidate proof for the depth-n floor P(n),
computational evidence for the extrapolated P(73) ≈ 2^60.8, prose
judgment for the L619-sweep identification — either reading kills the
bar claim. ATTACK's activity: $8.66, 39.2 min — UNDER the plan's
sub-$15 novelty alarm; the alarm fired and was DISCHARGED correctly
by CONVERGE (the first lemma is classical material assembled, the
dossier itself claims no novelty, and no published-frontier result
was re-derived; the design pose's cheapness reflects reuse of
Böhm–Sontacchi-era substrate, said so honestly).

**Also of record:** the plan's done-condition is MET on the OR branch
by economics — branch (a)'s dossier is complete (design exact, four
gate artifacts printed, first lemma green with five flipping mutants,
bar paragraph honestly scoring zero) AND the construction path is
priced out (both horns), which is the OR branch's obstruction outcome
with the walling brick Lemma C + Lemma D. The re-rank of map gap g1
onto its purchase branches files this pass. 2.12's pose candidate of
record: the full-modulus exponential-congruence lead (m ≥ 2), whose
m=1 instance is killed by the size relation at the full modulus —
exactly the Δ-consumption mode the redirect demands, unreachable by
door amendment 3 (no fixed conductor) and by this pass's pricing wall
(no covering statement).

**Fingerprint addendum (computed after all writes; seat note: the
REVIEW session ended at its step boundary before the filing commit —
the 2.10 precedent — so MANAGE commissioned pool #7 and COMMIT
executed the filing commit 95fc8d11302a29f2171f09b9a0c0d9e8fedb5c4d
and this token; the gate battery's full run was boundary-cut twice
with ZERO leg failures observed across 42+ legs, all g0-relevant
gates re-verified green individually, and p3's isolated-copy runs
confirm the L644 and display gates green — the touched-set scope debt
is 2.12's):**
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash: the
claim-bearing surface was filed and committed at 95fc8d11, leaving no
uncommitted claim-bearing diff), from the worktree root via exactly:

```bash
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 2.12 — the unconditional corner m-floor (NEW-A + the L2 floor chain) and the saturation measurement

**Model stamp:** Claude (Fable 5) — `claude-fable-5`, this REVIEW
session's own stated identity.

**Timestamp:** Fri Jul 31 03:19:56 UTC 2026. **Iteration:** 2.12.

**Central claim audited:** the staged lead of record
(`tmp/resolve/promote/unconditional_corner_m_floor/`) — the
unconditional corner m-floor: every T-cycle at the corner cell
(K, A) = (q₄₃, p₄₃) has m ≥ 92 local minima, derived from L2's cycle
equation (tier 2), the +1 run law, and Θ computed at the cell ALONE —
no verification floor, no Hercher Thm 21/21′, no printed SdW 3(d), no
X* (whose consumption would be circular) — together with its
saturation half: the same counting family provably cannot output
m ≥ 93 at any admissible floor (threshold 49.4044 bits, deficit 23.85
bits against the L2(c)-forced floor x ≥ ⌈F⌉ = t₀+1 > Θ). Audited
beside it: the attack's Claim A (the m = 2 two-block kill, conditional
on the window) with CONVERGE's oddpart re-reading and RESOLVE's a ≤ 72
amendment, the D-identity family, the twin certificate, and the door
FOURTH AMENDMENT + map g1 text the manifest stages.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.

**Reason.** (a) Fresh computation in this seat's own hands
(`tmp/review_rerun_212/audit_212.py` — implementation sharing no code
with the three prior seats; own Decimal chain at precisions 120 AND
260, own CF reconstruction, own cap formula, own exact DP allocator,
own twin orbit in exact rationals): **REVIEW AUDIT PASS, 0 failures,
23 checks, printed output read.** Highlights: t₀ =
11235001691093021257301 at both precisions; frac(Θ) = 0.43887,
log₂(Θ−F) = −1.2029e20 (so ⌈F⌉ = t₀+1 > Θ — the floor chain is valid);
(K, A) = (q₄₃, p₄₃) by unique hit at index 43 in my own convergent
rebuild; the scan at Y = 2^84−1, ε = 2^−70: every m ∈ [1, 91] excluded
at every ν, m = 92 survivors exactly ν ∈ {1, 2} (RESOLVE's correction
confirmed against CONVERGE's ν = 1 prose), printed ratios reproduced
(0.947400 at m=91/ν=1; 1.501612 at m=92/ν=1); saturation table
1.499970 / 0.946375 / threshold 49.404414 / deficit 23.846 forced,
24.463 window-top (RESOLVE's relabeling confirmed); both verdicts
robust at the weaker (Θ−1)/2 floor (1.479003/0.933147); the twin's
mirrored product EXACTLY 2048/2187 = 2^11/3^7 in Fractions on my own
(3n−1)/2 orbit of 17 with run law v₂(x−1) at both block starts; (R2)
exact on 3,000 random segments. (b) Hand re-derivations this seat: the
run law (T(u)+1 = 3(u+1)/2 for odd u, so the run is v₂(u+1)); (R2)
from the run law plus e_j halvings; (R4) by multiplying (R2) around
the cycle (3^K Π z_j Π(1+ε_j) = 2^A Π z_j); the climb-cap iteration
W_{j+i} ≤ δ^i W − (1−ε)(δ^i−1)/(δ−1) summed to cap(w,n) = wG_n −
(G_n−n)(1−ε)/(δ−1); ρ_min = Σ 3^{K−i}2^{i−1} = 3^K − 2^K by geometric
sum, matching L2(c)'s equality clause read live (tier 2, all-odds-first);
the ν-split soundness (every assignment conservative: W₁ < log₂(x_cap+1),
other run starts ≤ log₂(Y+1), runs ≥ 1 summing to m); the threshold
guard Y ≥ m/ln(1+1/Θ) making ν ≥ 1; no circularity in the 2^{−73}
per-step slack (it consumes (R0)'s floor, which is climb-independent);
negative cycles impossible at the cell (Δ > 0 with ρ > 0 forces
x₀ > 0), so "every T-cycle" is warranted. (c) The cited rows read
live: L2(c)+(d) state exactly what (R0) consumes (3^k − 2^k ≤ ρ with
the equality shape; minimum rotation x = ρ/Δ) at tier 2; L3(i) is the
product identity the page honestly credits its (R4) to (regrouped by
block); L4's row carries "m ≥ 92 unconditional at the published floor
… m ≥ 93 is not free" and L119's row carries the three conditional
legs (floor, Thm 21/21′ via L183's gap record, printed SdW 3(d)) —
the hypothesis-reduction value claim is exactly right. (d) The
RESOLUTION spot-check (one verdict re-run): the staged evidence
engine copied to my scratch printed `RESULT PASS` exit 0 fresh this
session — the record says what the artifact says. (e) Record
integrity: all three records current (`2.12` first lines);
CONVERGENCE.md stamp claude-opus-5 matches the deployed 04-CONVERGE
pin; RESOLUTION.md stamp claude-fable-5 matches 05-RESOLVE; both
detached seats archived the 2.11 leftovers before writing; ATTACK's
activity row ($5.13, 26.7 min) fired the plan's sub-$15 novelty alarm
and CONVERGE ran the mandatory anchor test with the right answer (not
a bare m = 1 re-coordinatization, but the same shape; the honest
mechanism reading — the +1 run law re-encoded — is CONVERGE's §Claim A
disagreement, which I endorse after checking R = Δ·oddpart(y+1) on the
one existing integral closure via RESOLVE's leg 2 sweep).

**Chain verdicts adopted after spot-verification:** CONVERGE's five
per-claim verdicts (Claim A HELD at candidate; Claim B identities HELD
with the scaling diagnosis DOWNGRADED — confirmed wrong by RESOLVE's
DP and by my C-legs: the counting family alone kills every m ≤ 91, so
the D(Q) route is dominated below 92 and saturated at 92; twin HELD
strengthened; engine HELD; bar split — zero purchase HELD, "new lift"
DOWNGRADED); RESOLVE's three defect findings with exact fixes (NEW-A's
bare "x > 2^73" repaired by the L2(c)+(d) floor chain; NEW-B's
defective floor derivation replaced; the 24.46/23.85 deficit
relabeling) — all three verified in my own arithmetic; the manifest's
supersession (Item 1's staged page replaces CONVERGE's NEW_A/NEW_B
drafts with the fixes folded). Novelty facts of record: Claim A's
conclusion and NEW-A's conclusion are already published
(Simons 2005/Hercher 2023) and in-tree (L119/L4 tier 1); the
contribution is the hypothesis list at the one cell the corner map
needs, and both records say so plainly. Breakthrough flag: NONE,
concurred by all three seats and this one.

**Also of record:** the two walling bricks are theorem-grade — the
counting/climb route to m ≥ 93 at the corner is DEAD (Θ < x forced by
L2(c), cap(92, 73.2504)/K = 1.49997 > 1), and any m ≥ 92 derivation
consuming X* is CIRCULAR at this cell (X* = L240's
ceil(1/(Λ−wsum(q'))), computed under the m = 92 hypothesis — read
live). p3_asymptotic_bridge COMPLETED mid-iteration (32B0120C, p7):
MANAGE-of-record already provisioned; its FENCE-2 item proposes no
text change on this node's surface.

**Fingerprint addendum (computed after all writes — the filings from
both promote trees, the intake wave (a)–(d) repairs, the map
reconciliation edits, the memory fold, and the post-mortem; the full
gate battery ran to completion green before this token, paying the
2.11 boundary-cut debt, and the regenerate-on-demand trees were
verified absent):** `16ee025107f6e572b68158edcdc7524d42fc6863`, from
the worktree root via exactly:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 2.13 — the wall package (carry collapse + coupling faithfulness + the size wall) and the corrected walling form

**Model stamp:** Claude (Fable 5) — `claude-fable-5`, this REVIEW
session's own stated identity.

**Timestamp:** Fri Jul 31 06:32:54 UTC 2026. **Iteration:** 2.13.

**Central claim audited:** the 2.13 wall package staged for the
corner_window door — (1) the carry-collapse identity
S(V) = 2^{A(V)}z − 3^{K(V)}y on every contiguous cyclic factor, with
the bilinear collapse and the linear-instrument wall (every Z-linear
functional of factor carries reduces to endpoint data; CONVERGE,
subsuming the attack's boundary-determinant localization theorem);
(2) RESOLVE's R1 carry injectivity (2-adic unfolding decoder) and its
corollary that the posed branch (b) was UNMEETABLE — the congruence
residue is the fixed unit −3^{−K}S mod Δ, so the coupling class
separates every pair of corner words and inseparability witnesses
cannot exist; (3) the size wall: Δ = 2^A/(Θ+1) > 2^{A−74}, hence
Δ > (X*)^{c*} with c* = 4404315619654350922 (maximal for the bound's
shape), so every mod-Δ constraint routed through expressions of
magnitude < Δ is Δ-free (counting-class); plus the count margin
(no pigeonhole at any coarsening) and the enumeration pricing of the
terminal-cylinder mechanism (n₀ = 46, fence-2 class) with the r=1
HIT exhibit x₁ = 15505637205963202947134.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.

**Reason.** (a) Fresh computation in this seat's own hands
(`tmp/review_rerun_213/audit_213.py` — eighth methodologically
distinct implementation: realized-orbit factors of the TRUE +1 map
(not the chain's q-family bed), the twin 17-cycle via q=−1 affine
composition, own decoder, own Decimal chains at two precisions):
**REVIEW AUDIT PASS, 27 checks, printed output read.** Highlights:
carry collapse on 9,660 realized factors of random +1-map orbits and
all 125 cyclic factors of the {1,2} and twin cycles; the bilinear
collapse on all 14,641 ordered factor pairs of the twin cycle; the
complementary corollary = Δ(x−y) on all 110 rotation splits;
injectivity + decoder round-trip exhaustive on all 131,070 words of
length ≤ 16 (zero collisions) plus 60 random words to length 3,000;
the coupling unit ≡ −3^{−K}S verified word-by-word at cells (5,8)
and (7,12) (225 block words) with the cell relation; Θ ∈ (2^73, t₀+1)
stable at Decimal precisions 140/280 (so Θ+1 < 2^74 and
Δ = 2^A/(Θ+1) > 2^{A−74} — identity 2^A = (Θ+1)Δ hand-derived);
74c* = 325919355854421968228 ≤ A−74 < 74(c*+1) exact; X* < 2^74
exact; 2000K − 1261A = 280130014371090403735 > 0 exact;
H(1261/2000) = 0.950287405… at two precisions; **the r=1 exhibit
recomputed whole** (x₁ matches, in-window, 3^48 | 2^30·x₁+1,
z₁ = 208722497 odd, y₁ = 58750159982064966828031 > x₁; r=2 residue
matches the dossier's 45-digit value and exceeds X* by ~8.2e22;
D(P)X* ∈ [3^95, 3^96) — the exponent is not slack) — this closes the
one leg RESOLVE flagged as not independently recomputed. (b) Hand
re-derivations this seat: the carry collapse from the realized affine
equation; the bilinear expansion term-by-term with both mixed terms
vanishing at complementarity; R1's strictly-increasing 2-valuations
argument; the coupling unit from u−1 ≡ −3^{−1} (the lead page's own
proof line); the position-sum formula by the append recursion
(S' = 3S + 2^A on odd letters). (c) Both staged evidence engines
re-run fresh from digest-verified copies (5b8b9b92…, 16cee5a0…):
status=pass both, printed legs read (40 closed words, 6,568 factors,
3,258,446 pairs; E/F/H legs incl. F5 c*-maximality and F6 margin);
four controls run, ALL verdict-flipping (alter-period, twin-sign,
fake-collision, c-star-plus → status=control-detected, named leg
flipped).

**One defect found and corrected at filing (display-derivation gap,
mathematics unaffected):** the staged addendum's count-margin chain
cited "H(1261/2000) < 0.9504 certified" to display
#words ≤ Δ·2^{−1.6166×10^19} — the coarse constant supports only
2^{−1.61656×10^19} (fails the display by 4e14); the engine's own
certified bracket (H_hi ≈ 0.9502874) gives margin 1.6202×10^19 ≥ the
display. Filed page carries "H(1261/2000) < 0.950288 certified" so
the stated chain supports the stated number. My F3 check settles it:
exact-H margin = 1.620230e19.

**Chain verdicts adopted after spot-verification:** CONVERGE's four
HELD verdicts on the attack product (all at the attacker's own rungs;
overall `Partial result` held, under-claimed if anything) — its
branch-(a) split reading (exclusion clause MET on a nonempty
sub-family, anchor clause FAILED: the mechanism is a fixed-conductor
enumeration in disguise) adopted after my G-legs reproduced the
exhibit and the cylinder-equivalence; RESOLVE's acceptance of both
records, its spot-check (byte-identical outputs d3f566f8…/8a73c754…
in three locations), and its R1/R2/R3 rungs as stated (R3's
degree-2 class OPEN, conjecture labeled). ATTACK's activity row:
$14.58, 62.2 min — under the plan's $15 novelty alarm; the alarm
fired and was discharged correctly (the attack ran its own anchor
test and self-rejected branch (a); CONVERGE re-ran it independently
and at full grind). Model-attribution gap on the ATTACK row recorded
by CONVERGE (no model column; config pins none) — operator fact,
flagged upstream, not a record failure. Record integrity: all three
records current (`2.13` first lines); CONVERGENCE.md stamp matches
the deployed 04-CONVERGE pin (claude-opus-5); RESOLUTION.md matches
05-RESOLVE (claude-fable-5); both detached seats archived 2.12
leftovers before writing; no stale scratch adopted; no compute left
running (both seats state it; nothing observed).

**Also of record:** (i) the pose's done-condition is NOT met as
written on either branch — branch (a) failed its anchor honestly;
branch (b) demanded witnesses R1 proves cannot exist, a
pose-authoring defect of this thread's own PLAN (the walling form
should have been proof-route-shaped, as the plan's own Lemma-C+D
exemplar in fact was); the delivered product IS the corrected
walling form with two theorem bricks, the quantified
genuinely-new-input fence (the plan's post-mortem hook answered with
a theorem), and the seconds-cheap kill test that pre-kills all four
recorded dead ends. (ii) Breakthrough flag: NONE, all four seats
concur — the collapse is the affine equation read right to left; the
value is corrective and negative (where content is NOT), and the
distance to L526 is unchanged. (iii) scout2's p9 radio (71A4B8B3:
candidate elementary proof of the m=3 corner rung; certified
falsification of "universal m=92 completion") is provisional child
material on its branch — 2.14 intake, nothing here leans on it.

**Fingerprint addendum (computed after all writes — the wall-package
filing, the lead/map/route edits, the L618 repair execution, the
memory fold, and the post-mortem; gates green: ledger, wiki
update+lint on math/memory/wiki/helm, reflint, both filed evidence
engines green in place; the full battery's only red is the inherited
L528 display-gate pair, radioed to the root as owner-repair and
recorded in state.md):**
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash: the
claim-bearing surface was filed and committed at
5204a79cc259b282121763f233f2bc7486dde708 — the 2.13 REVIEW filing
commit, made before this token so pool8's freeze pins committed
bytes — leaving no uncommitted claim-bearing diff), from the worktree
root via exactly:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 2.14 — the degree-two carry-form decision (the universal wall, the trichotomy, the granularity closure)

**Model stamp:** Claude (Fable 5) — `claude-fable-5`, this REVIEW
session's own stated identity.

**Timestamp:** Fri Jul 31 09:05:18 UTC 2026. **Iteration:** 2.14.

**Central claim audited:** the degree-two decision, staged as
`tmp/resolve/promote/degree_two_carry_forms.md` — the S-degree-≤2
carry-form class as an instrument class for the corner closure
congruence is DECIDED at every conditioning granularity: (i) the
universal quadratic collapse (ATTACK) — a total-degree-≤2 polynomial
vanishing on the closure hyperplane mod N = |Δ| is closure × linear,
q = Lh, so the universal proof route is a re-encoding; (ii) the
fixed-partition-fiber trichotomy (CONVERGE C11) — re-encoding, pivot
realizability (a small-residue condition on the LINEAR closure form),
or frozen degeneration, with the vacuity trap making corner witness
search unfalsifiable; (iii) locally adaptive cut rules change nothing
(CONVERGE C12); (iv) word-measurable conditioning is
predicate-complete — the class degenerates, realizing every exclusion
predicate, so no mechanism and no wall exist there (RESOLVE Theorem
E/E′); (v) all mod-Δ content of any carry-form congruence at any
granularity and any S-degree factors through the single linear pivot
congruence (RESOLVE Theorem F). Net: no new arithmetic of Δ anywhere
in the class; the surviving Δ-consumption is the linear_form_kernel
lead's small-residue/closest-vector object.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.

**Reason.** (a) Fresh computation in this seat's own hands
(`tmp/review_rerun_214/audit_214.py` — NINTH methodologically distinct
implementation: carries via my own affine-composition state machine
S′ = 3S + 2^A cross-checked against the closed formula; the wall by
exhaustive SET equality on REAL cells with composite moduli no prior
seat used as cells — (2,6) with Δ = 55 = 5·11 and twin (4,5) with
N = 49 = 7², 3025 = 3025 and 2401 = 2401 — plus the INHOMOGENEOUS
total-degree-≤2 exhaustive case at real cell (2,4) (343 = 343, the
stronger statement the page's Note (i) claims); Lemma A on a real
(5,8) fiber built by cutting words, not concatenating; proj Z =
pivot-realizable; Theorem E re-implemented from the page statement at
(2,4) and twin (7,11) with two predicates each — exclusion set equals
¬P EXACTLY in all four runs, the unit first-carry claim asserted not
assumed; Theorem F on my own genuinely global rule, the
cut-at-the-LAST-one rule, 243 + 324 forms, valid ⟺ remainder-vanishes
with zero
mismatches; corner ε ∈ [1.284107e−22, 1.284108e−22] at Decimal
precisions 60 AND 130 and the bracket 2^{−74} < 1 − 2^{−ε} < 2^{−73},
i.e. 2^{A−74} < Δ < 2^{A−73}): **16/16 PASS, printed output read.**
(b) Hand re-derivations this seat: identity (1) from the affine
composition (deriving the odd-step update S′ = 3S + 2^A myself);
C1's proof whole (division at the unit pivot, the zero-function
evaluation lemma at 0/±e_i/e_i+e_j with 2 a unit, the homogeneity
grading argument h_0·u_m = 0 ⟹ h_0 = 0); C2's rotation invariance
(the difference is t(ca − db) and the cell relation IS ac ≡ bd);
Theorem E's three clauses from the page's own proof; Theorem F's
two-line algebra; Corollary C's max-carry geometric sum
2^{A−K}(3^K − 2^K). (c) All SEVEN staged engines re-run green from
digest-verified copies (every digest matches the records:
cdaf4d7c/da26478f/56fb314e/dd1756ed/6e1082ce/db572804/8f98a12a):
**121 checks, 0 failures**, and the three genuine controls
(add_remainder, drop_delta, wrong_relation) all flip to
control-detected. PROMOTE.SHA256SUMS 9/9 OK. (d) C8's downgrade
confirmed by my own code read (quadratic_wall.py:655 — the
even_modulus detection contains the tautology `14 % 2 == 0`; :659 —
anchor_mislabel restates the passing anchor-4 check); the staged
page's §10 carries the honest three-controls count and the
anchor-3-is-prose note, and the manifest bans the bad sentences from
filed pages. (e) The three manifest hunks' OLD anchors verified
present on the live tracked pages (carry_collapse.md:321, route
_index.md:169, door _index.md desc).

**Chain verdicts adopted after spot-verification:** CONVERGE's HELD
C1–C7/C10 and its three downgrades (C1b scope sentence → prose
judgment: no calculus is defined, nothing to prove; C8 five controls
→ three; C9's unnamed "globally coupled" escape → the named
pivot-realizability escape) — each independently confirmed;
RESOLVE's crosscheck finding that "fixed partition" means the FIBER
(cuts + per-block one-counts; the unfiltered reading falsifies
Lemma A) — the staged page states it loudly at §1 and §3; CONVERGE's
Theorem-D correction of the ATTACK's proposed next step (witness
search at the corner is unfalsifiable — only a proved containment
counts), which re-prices the 2.15 pose space; the anchor-4 verdict
(the instrument branch was the m=2 complement re-encoding — FOURTH
consecutive anchor-test kill, the door's one-sided kill test is not a
novelty gate). ATTACK's $9.22 fired the plan's sub-$15 novelty alarm;
the anchor test adjudicated it correctly and honestly (the attack
self-reported the re-encoding and re-aimed to the wall).

**Also of record:** scout2 RETIRED this iteration (radio B0F37649 p7:
graded ledger committed on its branch; Böhm–Sontacchi verdict — NO
published bilinear/quadratic layer, supporting the page's bespoke
standing; formal novelty re-check at the 2.15 completion-merge
intake). Breakthrough flag: **NONE**, all four seats concur and this
seat concurs — the value is decisive route-closing (the 2.11→2.14
residue line's class question answered whole) plus the g1 demand
re-price to one named object; every proof is elementary and the
records say so plainly. Record integrity: all three records current
(`2.14` first lines); CONVERGENCE.md stamp matches the deployed
04-CONVERGE pin (claude-opus-5); RESOLUTION.md matches 05-RESOLVE
(claude-fable-5); both detached seats archived the 2.13 leftovers
before writing; no stale scratch adopted; no compute left running.

**Fingerprint addendum (computed after all writes — the decision-page
filing with its 7-engine evidence tree and _index, the three manifest
hunks, the three repair-docket executions, the two lead rankings, the
route-unique confinement fold, the memory fold, and the post-mortem;
gates green: tools ledger --check, wiki update+lint on math and
memory, reflint, lint.sh, the FULL battery `gate battery: all green`
exit 0 — including the seven filed engines run in place — and the
L583 battery timing-churn restored to HEAD bytes):**
`3caacb1e9eda44c2dbfc46acf6f16edc1d03733f`, from the worktree root
via exactly:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 2.15 — the relative-phase wall at the corner's full modulus

**Model stamp:** Claude (Fable 5) — `claude-fable-5`, this REVIEW
session's own stated identity.

**Timestamp:** Fri Jul 31 11:19:32 UTC 2026. **Iteration:** 2.15.

**Central claim audited:** the relative-phase wall (branch (b) of the
posed OR; staged as `tmp/resolve/promote/relative_phase_wall.md`) —
at the corner cell (K, A), the corner carry census S = C(A,K) has at
most C(A,K) residues mod Δ with the exact scarcity chain
Π_i|C_i| ≤ C(A,K) ≤ 2^{3A}/(3^{A−K}5^K) < 2^{A−74} < Δ, so a hit
phase and an avoiding phase coexist with every phase-blind summary
held fixed (complete kernel/dual lattices, covering radius,
successive minima, short-vector data, Fourier magnitudes), walling
the phase-blind CVP/covering-radius/transference class AND the
absolute-value circle method (Σ_{ξ≠0}|f(ξ)| ≥ N − |S| makes the
triangle count bound ≥ 1 unconditionally) at the full modulus —
with the canonical 92-block instantiation (C2), the exact surplus
(C3), the partition-free form (W1), the all-profiles union (W2), the
density (W3), the Fourier form (W4), the pre-filter (W5), and the
non-wrap crack + closure (W6, CONVERGE's — the no-wrap hypothesis is
phase-sensitive and an m = 2 split at (⌊2A/3⌋, ⌊2K/3⌋) restores the
wall, exact a-fortiori count off RESOLVE's strengthened certificate
Δ > 2^{A−74} + 2^{A−100}).

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a
tier.

**Reason.** (a) Fresh computation in this seat's own hands
(`tmp/review_rerun_215/review_audit.py` — TENTH methodologically
distinct implementation: census built directly from position subsets;
exhaustive wall models at cells NO prior engine used — (10,5) with
N = 781 = 11·71 composite at both an m=2 and an m=3 split, and (13,8)
with N = 1631 = 7·233; the block-decomposition identity verified
STRUCTURALLY (union over all K-profiles of the u-weighted block sums
equals the whole census as exact integers, disjointly — 252/252 and
1287/1287) rather than re-deriving exponent bookkeeping; margins by my
own scaled-fraction reductions; libmpdec corroboration at precision
200 with the K-amplification error account): **44/44 checks PASS,
exit 0, printed output read.** The decisive audit exhibit the prior
seats did not produce: at (13,8) the ACTUAL phase t = 0 MISSES (no
formal closure) while t = 1 HITS, and at (10,5) the actual phase
HITS — two fresh cells, opposite actual-phase verdicts, identical
translation-invariant data (difference multisets verified equal,
target shapes equal) — the wall's content demonstrated live at cells
where both outcomes occur. Wrap analysis at all three models shows
wrapping hit phases AND non-wrap hits coexisting (7/93, 1/53, 71/391),
consistent with W6's crack and its closure. (b) Hand re-derivations
this seat: the pivot equivalence (u_m a unit ⟹ Δ | Σu_ix_i ⟺
x_m ≡ φ(x') with φ = −u_m^{-1}Σ_{i<m}u_ix_i — cross-checked
end-to-end by the d(0)-verdict == census-verdict checks); the hit-set
identity T = φ(P) − C_m from the definition with the off-T integer
disjointness giving d ≥ 1; the weighted-binomial reduction
C(A,K) ≤ (1+x)^A/x^K at x = 5/3 → 76(A−K)+111K > 96A+3552 ⟺
35K−20A−3552 > 0 (my arithmetic reproduces 678740543480511498108
exactly); RESOLVE's 1484-scaled route (1093K−616A−109816 =
23989692022300733085152 > 0, my arithmetic); the balanced no-wrap
scaled margin (20562450781348378940624, my arithmetic, off
3^200 < 2^317 verified exact); the canonical 92-block divmods with
admissibility (A_i − K_i − 1 ≥ 1.3e18); the (7,5) surplus
44835377399 − 31939·203490 = 38336110289 (my integers); Theorem 6's
proof (Parseval + max bound) walked whole. (c) Staged evidence
re-run from a fresh copy this step: `main.py` battery **10/10 engine
expectations, status=pass** — including all eight verdict-flipping
controls across the three independent engines (4 attack + 4 RESOLVE)
rejecting correctly. PROMOTE.SHA256SUMS verified OK (all rows).
(d) Record integrity: all three records current (`2.15` first
lines); CONVERGENCE.md stamp claude-opus-5 matches the deployed
04-CONVERGE pin; RESOLUTION.md stamp claude-fable-5 matches
05-RESOLVE; both detached seats archived the 2.14 leftovers before
writing (`tmp/converge/prev/2.14_run/`, `tmp/resolve/prev/2.14_run/`);
ATTACK's activity row carries no model field (recorded operator fact;
pinned codex/gpt-5.6-sol; $6.52, 24.9 min — fired the plan's sub-$15
novelty alarm, adjudicated at CONVERGE §4 on the mathematics: NOT a
re-encoding, all four anchors tested — the first non-re-encoding
branch verdict in five swings on this door; cheap because the
mathematics is elementary, not because it was recycled).

**Chain verdicts adopted after spot-verification:** CONVERGE's
C1/C2/C3 HELD at candidate-proof rung and its two record corrections
(the author audit's "54 cells" typo — engine's 55 is right; the
"independent" overreach on the I1 Δ-certificate — same mathematics in
second code, with CONVERGE's J-legs and the tracked degree-two
engine's 80-digit route supplying the genuinely distinct
confirmations); CONVERGE's depth-honesty finding (the lattice
apparatus is packaging for branch (a), NOT load-bearing for the wall —
W1 proves the wall partition-free; recorded on the staged page §4
verbatim); W6 as a REAL crack in the attack's central claim, found
and closed same-chain (the SUMMARY's "even given the complete kernel
and dual lattices" is short one datum — the no-wrap hypothesis —
until Theorem 7 supplies it; the staged page carries the repaired
form); RESOLVE's 9/9 HELD table, its RM1 strengthening (verified in
my R11 corroboration), and both rider verdicts — R3: L684 tape-form
ruled a RE-ENCODING of the cycle-equation stratum (ν(w) = ρ_p/(2^p−3^k)
IS L2's closure identity solved in Z₂; genuine value =
orbit-quantifier elimination for landing, not a rival map; one
sentence for the routes index, no new row) and R2: the
closure_principality_wall name RESOLVED to scout2's memory-ledger
lead, reconciled CONVERGENT-SUBSUMED under the degree-two decision's
Theorem F. R1 (CONVERGE): novelty re-check CONVERGENT with a filing
gap — the decision page carries no published-frontier line; the F5
hunk supplies it.

**Breakthrough flag: NONE** — all four seats concur and this seat
concurs against inflation: every result is elementary (a union bound,
an entropy/binomial estimate, a rational-log certificate, Parseval);
the value is decisive route-closing at the corner's own full modulus
— the front's first wall proved AT Δ rather than at a toy prime or a
fixed conductor (RESOLVE's under-sold fact, recorded plainly here) —
plus the exact surviving obligation: a phase-sensitive quantity
proved at t = 0 (Fourier basis: arg f(ξ), never |f(ξ)|).

**Also of record:** the staged FILING_MANIFEST's link verification
was spot-checked against the live tree — all OLD anchors present
(F6's wraps one word earlier than staged; executed against the actual
wrapping). The staged page's §3 exemplar figures verified against the
live linear_form_kernel lead page. No claim in the product leans on
any outside tier-0 row; the page's consumed identities cite L2
(tier 2) and the door's own standing certificates.

## 2.16 — the p-adic depth wall (Theorem 4's price + Theorem 3's identification) and the phase-decoder package

**Model stamp:** Claude (Fable 5) — `claude-fable-5`, this REVIEW
session's own stated identity.

**Timestamp:** Fri Jul 31 14:27:52 UTC 2026. **Iteration:** 2.16.

**Central claim audited:** the iteration's load-bearing pair after the
chain's own re-aim (CONVERGE's handoff guidance, adopted): **Theorem 4's
certified price of the 2-adic depth family** (one-block strength ≤ a =
3.5426e18 bits against a source side ≥ 2^{91k/2}, union-bound deficit
(91k−2a)/2 with RESOLVE's safe brackets 9.8155e19 < deficit < 9.8156e19,
shortfall 28.70 < 91k/(2a) < 28.71) and **Theorem 3's identification**
(the twisted peel decoding the carry code IS the forward shortcut orbit —
the classical Terras 1976/Everett 1977 parity-vector bijection in carry
coordinates), with the surrounding staged package (Theorems 1/2
support-multiplicity laws, Theorem 5 backward-orbit mirror, Theorem 6
saturation, RESOLVE's Theorem 7 covering) audited beside them.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.

**Reason.** (a) Fresh engine in this seat's own hands
(`tmp/review_rerun_216/review_audit.py` — TWELFTH methodologically
distinct implementation: the peel run LITERALLY with modular inverses
3^{-j} mod 2^N where all four prior engines avoided them; a
largest-first rank-descent enumerator for the multiplicity law; my own
level-DP for Theorem 6; exact integer brackets for every constant):
**36 checks, 0 failures, status=pass, printed output read** — the peel
equals the orbit's odd times on 1000 fresh rows (x in 401..799, N in
{4,7,11,16,23}), is bijective mod 2^n (n ≤ 10) with the G-inverse
identity; the multiplicity law at 46 fresh (cell,depth) pairs; the
Theorem-1 spine at the fresh cell (12,8) (mult-1 set, c_s formula,
J(0) ≡ −3^{k−1}); Theorem 4's every constant re-derived exactly (block
decomposition A = 92a+89, K = 92k+68; (6) = 2558389371806087854029259416928767809;
35k−20a; 35K−20A−3552; both power certificates; both binomial bounds
n ≤ 25) and both RESOLVE safe-form brackets pinned in integers; Theorem
6's saturation at the A = 6m boundary (m ≤ 5) with a too-small-A strict
control; Theorem 7's covering at 5 fresh (cell,M) instances with the
growth lemma exhaustive at M ≤ 13 and the (8,5)@13 non-covering
control; C4's scope correction confirmed ((3,2) degenerates J_+ = J_−,
(5,3) splits, corner has H < k). (b) Hand re-derivations this seat:
Theorem 3's substitution chain (u_j = 3^j w_j gives u_j = 3u_{j−1} −
2^{r_j}; on u = 2^v m the step is 2^v m ↦ 2^v(3m−1) so the odd part
runs the negative Syracuse orbit; u_0 = −x forces u_j = −2^{σ_j}x_{j+1}
and r_{j+1} = σ_j = the (j+1)-st odd time) — sound, no gap; Theorem 7's
growth lemma (S ∪ (S+v) smaller than min(M,|S|+1) forces S + v = S,
unit-translation invariance, S = Z/M) — sound; Theorem 4's strength
logic (support nonempty at every depth ⟹ allowed density ≥ 2^{−h} ⟹
strength ≤ h ≤ a) — sound, and the support-nonemptiness inequality
checked exhaustively at small cells. (c) All three STAGED evidence
engines re-run from the promote/ copies this step: main.py 19/19,
resolve_check.py 12/12, sieve_calibration.py status=pass with the
printed 15-cell table read (tail=cycles on all printed rows,
head/tail-synergy list empty). (d) Record integrity: all three records
current (`2.16` first lines); CONVERGENCE.md stamp claude-opus-5
matches the deployed 04-CONVERGE pin; RESOLUTION.md stamp
claude-fable-5 matches 05-RESOLVE; both detached seats archived the
2.15 leftovers before writing; ATTACK's activity row carries no model
column (recorded operator fact, pinned codex/gpt-5.6-sol; $9.94,
35.4 min — in the design band's lower half, novelty alarm not fired;
and the classical-identification finding shows the alarm would have
been the WRONG instrument here anyway: the attack's central bijection
priced as new-feeling work and was classical — the anchor test's
five-point slate also missed it; only CONVERGE's literature check
caught it. Lesson recorded in the steer: add a "named classical
object?" pass to the anchor test.)

**Chain verdicts adopted after spot-verification:** CONVERGE's four
HELD-as-arithmetic verdicts with C3 DOWNGRADED content-blind (my own
R10-analogue not re-run — RESOLVE's fresh-cell reproduction accepted on
its printed record plus CONVERGE's V7; the downgrade's crux — only
1 ≤ c < Δ2^{−E} is consumed — is visible in the proof text itself, read
this seat); the SUMMARY's anchor-test verdict 3 OVERTURNED to FAILED
(adopted — the (7,5) vacuity is content-blindness, and C3 has it);
C4 reduced to the sign-of-Δ fact with the twin test relocated to the
inhabited cells (adopted; my engine confirms the (3,2) degeneracy that
forces RESOLVE's 2 ≤ H < k scope correction); CONVERGE's Theorem A′
dominance over C2 (~10^17 bits, from the same bijection); RESOLVE's
constant corrections (my brackets agree exactly); the 15-for-15
tail-sufficiency reading verified from report.json semantics by
RESOLVE and reproduced in my sieve re-run's printed table.

**Also of record:** the done-condition is MET by both branches
(verified on disk by RESOLVE, spot-confirmed here — J defined, proved
at t = 0, violated on named translates, translated-target control
among 4/4 rejected mutations; walling theorems at the corner's exact
constants with green engines). The first-dip rule does NOT fire.
The iteration's value is branch (b): the phase-reading instrument
space, opened by the 2.15 wall, is now three families smaller by
theorem (2-adic decode = forward orbit + priced; 3-adic = backward
orbit + saturated; invertible moduli ≤ 1.2e20 = covered), and the
surviving object is exactly ONE: the global oriented comparison at the
full modulus between the pivot target's Fourier coefficient and the
91-block source push-forward, no absolute values, no p-adic decode —
attacked from both the Fourier side (CONVERGE) and the sumset side
(RESOLVE), unmoved both times, obstructions exact on both records.

**Fingerprint addendum (computed after all writes):**
`cd9194bf09937883264fb3df1c36091235f7e93d`, from the worktree root via
exactly:

```bash
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 2.17 — the theta overlap lemma + the zero-mode grading (the genre closed)

**Model stamp:** Claude (Fable 5) — `claude-fable-5`, this REVIEW
session's own stated identity.

**Timestamp:** Fri Jul 31 16:44:42 UTC 2026. **Iteration:** 2.17.

**Central claim audited:** the composite product of the theta pose —
C1 (the uniform overlap lemma: every cyclic W = 203,490 window in
Z/P, P = 44,835,377,399, contains at most 1,653 = C(58,2) source
residues of the (7,5) admissible-triple model, proved census-free from
the 57-state alphabet's certified min cyclic gap 20,073,029 > W),
C2 (census-free literal-phase exclusion N(0) = 0 — the load-bearing
leg), C3 (the fully rational Q < 1 theta certificate), C4 (sign-site +
controls) — together with the grading verdict the chain stands on them:
the ZERO-MODE IDENTITY (F_s(0) = 1 exactly, hence Q(t) >= N(t)
identically, hence Q < 1 is never easier than emptiness itself), N1
(the posed 1,730 bound was never a requirement — free smoothing
parameter; trivial-bound closure at s = 9/20), N2 (dual expansion +
the T(k) squeeze), N3 (the normalized-kernel aggregate wall, the
eighth-amendment candidate: the theta certificate genre is a
re-encoding of the corner cell's question, not an instrument for it).

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.

**Reason.** (a) Fresh computation in this seat's own hands
(`tmp/review_rerun_217/review_audit.py` — THIRTEENTH methodologically
distinct implementation: w7 built as the Beatty mechanical word of
slope 485/306 with the rotation identified by b0 (unique, rotation
254); generator G re-derived from a SECOND Bezout pair (111,70) and
proved equal to the (46,29) generator through 2^65 ≡ 3^41; e^12 >
160,000 proved via e > 2718/1000 (8-term Taylor) + the exact integer
2718^12 > 16·10^40; N-counts by bisect on the sorted 31,998 distinct
pins; the twin rebuilt from this seat's own carry construction):
**ALL 47 CHECKS PASSED, exit 0, printed output read** — the 57-state
alphabet from the site rule with 356 occurrences and sound collapse,
z-ranges exact, min cyclic gap 20,073,029 > W with the 57 gaps summing
to P (true cyclic partition), N(0) = 0 census-free, 0 not a pin (the
`pin>0` blind spot verified empty), least pin 2,147,978 with the
translated target t = 2,147,977 flipping to HIT, all 92 signed-shift
overlaps ≤ 1,653 on the relaxed superset (actual max 1, mass 12 on the
census), global relaxed max_t N(t) = 4, the exact fine majorant
0.955733278814338995789… < 1 to 21 digits, the census-free per-shift
threshold 1,729 vs the census threshold 1,730 (CONVERGE's Disagreement
1 CONFIRMED in my own rationals: 92·1,730·x + other ≥ 1.0000082…
census-free — the certificate closes because 1,653 ≤ 1,729, never
because 1,730 was met), N1's s = 9/20 trivial-bound closure
(Q ≤ 0.5515… with NO overlap bound), the exhaustive twin (all 150
pairs, exactly 3 hits, carries 19/38/76 → 130/260/103 reproduced, twin
source min gap 4 — the spacing premise fails at the inhabited twin
exactly as demanded by the plan's fence-leg), and the D3 boundary
(trivial closure CLOSES at s = 0.4588, FAILS at 0.4589 on this
majorant). (b) Hand re-derivations this seat: the spacing pigeonhole
(min-gap > W ⟹ ≤ 1 alphabet residue per W-window; fixing a sorted
multiset's first two states pins the third into one cyclic W-interval;
C(58,2) = 1,653 prefixes; admissibility deletes, collisions shrink —
every step sound and genuinely uniform in t); the zero-mode identity
(F_s(0) = ρ_s(Λ)/ρ_s(Λ) = 1 definitional, F_s ≥ 0, so each
zero-difference pair contributes exactly 1 and Q(t) ≥ N(t); with the
nonzero-mode mass < 1 at the exemplar, Q < 1 ⟺ N(0) = 0 — CONVERGE's
lead finding is a theorem and its §3 walk is correct at every step).
(c) The staged filing surface run fresh from a digest-checked copy
(sha256 865b0fc3… equal across BOTH promote trees):
**34/34 PASS, exit 0** — including the DISCRIMINATING planted-hit
control (0 at the literal phase, 3 at t = 2,147,977) and the
exhaustive twin control the attack's own engines lacked.

**Chain verdicts adopted after spot-verification:** C1/C2/C3 HELD at
candidate-proof rungs with CONVERGE's two recorded disagreements
CONFIRMED (the "beats 1,730" framing inverted; C3 logically inert
given C2 — Q < 1 ⟺ N(0) = 0); C4 DOWNGRADED exactly as CONVERGE
ruled — the attack's planted-hit control is the literal tautology
`Fraction(1) >= 1` in BOTH engines (verified by reading
`overlap_certificate.py:303-305` and `independent_check.py:234`), so
one of the nine cross-engine comparisons is vacuous and the plan's
done-condition 1(c) is discharged only by the verifier seats'
discriminating re-implementations (CONVERGE's `controls_217.py` 12/12
re-run green by RESOLVE; RESOLVE's `spotcheck_217.py` 79/79; my own
leg (a)); N1/N2/N3 HELD at their stated rungs (N1's headline re-proved
in my own code; N2's identities re-run green by RESOLVE, its squeeze
measurement adopted as computational evidence; N3's reduction is the
zero-mode identity, hand-walked). RESOLVE's D1/D2/D3 defect findings
verified: D1 (CONVERGE's `verify_217.py` exits 1 as-written on the
disclosed mis-coded π-leg — record hygiene, leg re-proved thrice
elsewhere), D2 (the coarse-majorant printed float …708 is BELOW the
exact value …738087 — the staged pages carry the safe ceiling …739),
D3 (the "s ≤ 0.4589" rounding overstates the certified range — staged
pages say s ≤ 0.4588, and my leg (a) proves the boundary directly).
The done-condition: MET on exit 1 (PROVED) — B = 1,653 ≤ 1,729
census-free, independent engines plural, controls discriminating at
the verifier seats, the twin fence-leg closed.

**Separate verified finding (movement-two license for the page
annotation):** verify_pool9's lot-1 verdict — `degree_two_carry_forms`
REFUTED-AS-STATED on Theorem D's composite-modulus dimension clause
ONLY (Theorem F, C1, Lemma A, E/E′, G/H under K ≤ A−2, and D's
empty-Z vacuity warning all survived) — re-verified in THIS seat's
hands before any label moved: the lot-1 harness re-run whole from
git-archived branch bytes (commit 773697e2) in my scratch, exit 0,
printed witness read — at (K,A) = (4,8), N = 175 = Δ, the vanishing
coefficient set on the projection is {0,25,50,75,100,125,150},
cardinality 7, against free-module cardinalities 175^k ∈ {1, 175}:
the 7-element solution module is not free and no dimension formula
describes it (7 | 175 makes the structural point unconditional). The
2.17 chain rides NOTHING on Theorem D (RESOLVE's grep, re-confirmed).
Formal grading and the root countersign remain pending; no tier moves.
Also of record: pool9's lot-2 verdict (relative_phase_wall
refutation-failed WHOLE, W6 needing exactly the strengthened
certificate the page carries) arrived this step — provisional until
its branch merges; adjudication at 2.18 PREPARE.

**Record integrity:** all three records current (`2.17` first lines);
CONVERGENCE.md stamp claude-opus-5 matches the deployed 04-CONVERGE
pin; RESOLUTION.md stamp claude-fable-5 matches 05-RESOLVE; RESOLVE
archived the 2.16 leftovers before writing (`tmp/resolve/prev/2.16/`);
ATTACK's activity row carries no model field (recorded build gap;
pinned codex/gpt-5.6-sol; $7.03, 21.6 min — the sub-$15 novelty alarm
FIRED and was discharged with the honest answer: the frame is the
NAMED published Banaszczyk/Aharonov–Regev object, declared; the
counting step is textbook Sidon/B_h pigeonhole; the bespoke content is
the computed 57-state spacing certificate — and the grading outcome is
that the genre is closed, so the cheap swing priced the ground
correctly). No stale scratch adopted.

**Fingerprint addendum (computed after all writes):**
`7e78d135a9bfaa4dcc6040c20a810b666bb0f3dc`, from the worktree root via
exactly:

```bash
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 133.1 — the residual-tail decision (the moving-cofactor collapse package + the salvaged σ/law ground)

**Model stamp:** Claude (Fable 5) — `claude-fable-5`, this REVIEW
session's own stated identity.

**Timestamp:** Fri Jul 31 23:19:41 UTC 2026. **Iteration:** 133.1.

**Central claim audited:** the residual-tail decision package — the
moving-cofactor collapse: Theorem A (mixed 3-part/invertible-part
saturation of the carry image C(a,k) mod u = 3^bM under a ≥ 6b, k ≥ b,
a−k ≥ 5b, M ≤ min{k−b, a−k−5b}+1), Corollary A1 (the finite same-tail
residue language walled below its bar), Corollary B (the corner's deep
first crossing formally blind at every s ≥ 8, with the three exact
margins), Theorem C (rotation-defect collapse: 2^nD_n = 3^fD, the
moving-cofactor test at any rotation ⟺ c_n | D, every finite
conjunction = lcm_ν c_ν | D), Theorem D + N1 (the universal
crossing-collision law gcd(u_ν,u_μ) | oddpart(N(U))), and the salvaged
2.18 σ/law package (L620 parts (A)–(D), σ_1/σ_2 exact, σ_3 bracket)
they stand beside — with MCLD isolated as the sole open frontier.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.

**Reason.** (a) Fresh engine in this seat's own hands
(`tmp/review_rerun_1331/audit_1331.py` — fourteenth methodologically
distinct implementation lineage: own trajectory harness from the
shortcut-map definition, own carry sums from L2's sum, direct
combination enumeration for Theorem A, own crossing-pair harvest at
gap 8): **20/20 checks PASS, exit 0, printed output read** — Theorem
C's identity on 600 fresh rows (actual orbit prefixes, random tails,
both Δ signs) with the cofactor equivalence exact in both directions
and inhabited; Theorem A's image exactly as predicted on two fresh
in-hypothesis cells ((14,5,15) → the 10 units-mod-3 residues,
(12,6,7) → all 7) plus (12,2,9), and the beyond-bar (8,5,13) omission
REAL (12 of 13 — the bar is not decorative); every corner constant
exact (H = A−K, max s = 73, u8_max = 67318590412320112333, worst
3^s⌊(X*+1)/2^s⌋−1 at 116 bits so d ≤ 115, 3^41 ≤ u8_max < 3^42, and
all three margins digit-for-digit: slack 52968546568703259450, ones
138313628461078483761, positions 325919355854421967875); N1 verified
on 6,822 fresh crossing pairs (3,330 with nontrivial gcd, largest
46736562542985) — gcd | oddpart(N(U)) at every one; RESOLVE's
Disagreement-1 correction v_3(L_r) = max_ν(b_ν−f_ν)^+ confirmed on
120 fresh trajectories (48 with nontrivial 3-part) — the staged
collision page carries the corrected sentence; L620 part (A)'s
telescope and the census constant 42.7847. Mutation control: --mutate
flips exactly its two named checks (3^f transport factor; beyond-bar
coverage), exit 1 — the detection paths are live. (b) Hand
re-derivations this seat: Theorem C's cancellation — the S(U) terms
collect to (2^A − 3^K − Δ)S(U) = 0, which is the definition of Δ;
the cofactor bookkeeping u_n | 3^fD ⟺ c_n | D via
c_n = 3^{(b_n−f)^+}m_n; S(1^s0^d) = 3^s − 2^s by geometric sum;
N(U) as the affine image of −1 (reduce 2^nx_μ = 3^fx_ν + S(U) mod the
gcd). All sound. (c) Record integrity: all three records current
(`133.1` first lines); CONVERGENCE.md stamp claude-opus-5 matches the
deployed 04-CONVERGE pin; RESOLUTION.md stamp claude-fable-5 matches
05-RESOLVE; both detached seats archived the 2.18 leftovers before
writing; ATTACK's activity row carries no model column (recorded
operator fact; $15.07/60.6m — at the sub-$15 alarm line, discharged by
the anchor test's honest answer: the construction's novelty is the
MOVING modulus and the collapse, and the attack itself declared its
band table route-(i) aggregation). (d) The salvage-confirm leg ran
three independent times this iteration (ATTACK S0, CONVERGE §2,
RESOLVE §3) with zero scalar/byte divergence against the 2.18
records; my audit leans on those printed outputs plus my own
L620-part-(A)/census spot-checks — the σ chain itself carries three
prior independent implementations in triple exact agreement.

**Chain verdicts adopted after spot-verification:** CONVERGE's six
HELD verdicts (S0–S5) with its A1 bar-scope correction (kept verbatim
in the staged Result 3 — verified present); RESOLVE's two
disagreements, both verified in my own hands: (1) N8's unconditional
"L_r is 3-free" REFUTED-as-stated (37% of trajectories carry a
3-part; exact law = the max-deficit formula, bounded by 41 at the
corner, salvaged via the 3-free sub-lcm L′ with survivors(L) ⊆
survivors(L′)) — the staged page carries the correction; (2) the
corner pricing refined to ≈ 1.5–1.9 bits/crossing margin
(log_2 t_0 = 73.25 exact; r ≤ H rigorous vs K/2 estimate;
λ-threshold 4.4–5.10 stated as hypothesis) — the staged page carries
the honest range. Breakthrough flags concur (Theorem C the
structurally new object; the MCLD repricing to one moment + one
spectral gap) at candidate proof / reduction rungs, tier 0; the win
channel correctly NOT triggered — MCLD remains OPEN and nothing
touches L526's status.

**Done-condition check (the plan's, on disk):** exit (c) MET — the
decision reduced to ONE named checkable sub-lemma (MCLD, fully
quantified in residual_tail_frontier.md §6, further split by the
verified chain into P1 completion-side multiplicity + P2 moment
bound, analytic instrument named); partial (b) real — three
dead-route sectors closed by theorem (single moving-cofactor deep
strata; finite same-tail collections below the bar; independent-fibre
products). Salvage-confirm printed outputs on disk in all cases. No
prose-only exit.

**Fingerprint addendum (computed after all writes; seat-handoff
record):** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input
hash: the claim-bearing surface was filed and committed at
d4dcc55ec53b488eb8d590eaab41c065ebfebbc7 — the 133.1 REVIEW filing
commit — leaving no uncommitted claim-bearing diff). SEAT HANDOFF of
record (the 2.10/2.15 precedent): the REVIEW session ended at the step
boundary while the gate battery ran; MANAGE re-ran the battery,
executed the filing commit, and computed this token. The convention
gates (ledger --check, reflint, wiki math update+lint) were green at
REVIEW's own hands; every filed evidence leg ran green twice from its
filed location (REVIEW + the manifest re-run table). Computed from the
worktree root via exactly:

```bash
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 133.2 — the MCLD founding attack (the collapse + tail-target reduction)

**Model stamp:** Claude (Fable 5) — this REVIEW session's own identity;
exact model id `claude-fable-5`. **Timestamp:** Sat Aug 1 02:16:38 UTC
2026. **Iteration:** 133.2.

**Central claim audited (the load-bearing result the route now leans
on):** the collapse + tail-target reduction carried by the staged
`mcld_program` page — (i) C2's wall: no uniform multiplicity constant
exists for the exactly-k rank-weighted completion ensemble over all odd
3-free moduli (pigeonhole C >= L/M; the Mersenne family L = 2^B - 1,
B > a odd, has max fibre 1 and ord_L(2) = B > a, killing the
ord-hypothesis repair); (ii) NW4's collapse: for r >= r_2 =
ceil((2A-K)/8) = 55775811604430667560, under L'_r(x) >= 46^r the tail
carry map is injective mod L'_r(x) (S_max < 2^{2A-K}/6^r <= 46^r via
3^K < 2^A and 276 > 2^8), so the completion count is a 0/1 indicator;
(iii) RT1's transport: L' | S(W) - x*Delta <=> S(V) === t_x(r) :=
2^{A-n_r}x - 3^{k_r}x_{n_r} (mod L'), making route (ii)'s completion
side above the collapse a single interval-avoidance count for t_x(r) in
[S_min(a_r,k_r), S_max(a_r,k_r)] — and the drafted xDelta phase is the
WRONG residue (witnessed).

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Concrete grounds, my own hands: (1) hand re-derivation of the transport
identity whole (concatenation split S(W) = 3^{k_r}S(U_r) + 2^{n_r}S(V),
prefix law substitution, exact 3^K cancellation), of the collapse chain
(a_r - k_r <= H - r and k_r <= K - r from s_nu, d_nu >= 1; S_max <
2^{2A-K}/6^r; 46^r 6^r = 276^r >= 2^{8r}), and of C2's wall (parity
decode, endpoints 3^k-2^k / 2^{a-k}(3^k-2^k), Mersenne 3-freeness via
2^B === 2 mod 3, ord exhaustion); (2) my own fifteenth-lineage audit
engine (`tmp/review_rerun_1332/audit_engine.py`, exit 0 clean, control
exit 1 flipping 4 checks) on FRESH cells (13,8) and (16,10) no prior
lineage used: transport identity exact on 7,230 literal-trajectory rows
x 2,300,495 enumerated tails; 0/1 collapse + injectivity wherever
L' > S_max - S_min; interval membership; 39,075 witnesses that the
xDelta phase misreads survivors — RESOLVE's mandatory correction
confirmed independently; (3) threshold integers re-derived in closed
form (r_0, r_1, r_2, all four band counts, both NW exponents, lambda
rationals at the records' rounding); (4) RT2's certified sharpened
threshold 55029308379584078996 CONFIRMED least at 80-digit directional
brackets, and CONVERGE's NW6 constant 55029308384865200742 CONFIRMED
not-least (its predecessor satisfies) — RESOLVE's disagreement
adjudicated FOR RESOLVE in my own hands; (5) staged evidence re-run
fresh from the promote tree: `main.py` RESULT: PASS (40/40), exit 0;
`--control phase` exit 1 flipping TT_transport_identity — the printed
outputs read by this seat, not exit codes alone. Audit-honesty note:
my engine's first run failed 5 of MY OWN Section-A checks
(floor-vs-round on lambda digits; a 5e-5 log bracket against a ~4e10
margin);
all five were my-check defects, repaired and re-run green — the
product's numbers were right throughout.

**Chain-record integrity:** all three records stamped 133.2;
CONVERGENCE.md model stamp claude-opus-5 matches the 04-CONVERGE pin;
RESOLUTION.md stamp claude-fable-5 matches the 05-RESOLVE pin; ATTACK
model attribution is a recorded gap (activity table has no per-step
model column) — carried as a fact, not a defect. ATTACK $6.30/25.8m:
the sub-$15 novelty alarm FIRED and is DISCHARGED by the dossier's
novelty-facts section (transfer product = textbook machinery, already
the corpus's N9 in operator form; the walls and thresholds are
corpus-internal corrections; nothing published is re-derived-as-new).
Fence receipts verified by both detached seats (attack surface
byte-identical at both closes; scratch-only writes).

**Rungs at filing:** everything Tier 0, author-recorded; page sections
at candidate-proof / computational-evidence / reduction / heuristic per
section; no self-promotion. The win channel is correctly NOT triggered:
nothing here touches L526's status — the product corrects and
collapses one route's obligation.

**Fingerprint addendum (computed after all writes):**
`0b9bee3a20ae04273412946f06ec474232257d30`. The claim-bearing surface
at this token: 10 modified tracked pages (the five manifest hunks'
targets, the corner_integrality_path g1 update, the three pool10
annotation pages, the door-index pending-folds block + display fix,
and the two wiki-generated `_index` link-row files) plus the new
`mcld_program.md` page and its `evidence/mcld_program/` directory.
Computed from the worktree root via exactly:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Note for COMMIT: the full `test.sh` sweep was still running in the
background at this REVIEW's close (log
`tmp/review_rerun_1332/test_sh2.log`) — read its final verdict there
before the iteration commit; the display-gate offense it first caught
was repaired in-pass (`tools display-gate` now prints "Display
extinction passed"), all convention gates are green at this seat's
hands, and a red in an upstream-owned evidence leg is a note to the
owner, never a block on this filing.

## 133.3 — the clause-2 adjudication package (annealed verdict, collapse criterion, composition forcing)

**Model stamp:** Claude (Fable 5) — `claude-fable-5`, this REVIEW
session's own stated identity.

**Timestamp:** Sat Aug 1 05:45:47 UTC 2026. **Iteration:** 133.3.

**Central claim audited:** the clause-2 adjudication package staged for
the MCLD bar's grade correction — (i) the annealed verdict
UNDECIDED-WITH-EXACT-OBSTRUCTION with its two obstructions (C1 the
finite-horizon prefactor lemma with scope r <= min(K-1, A-K); C2
zero-mode non-entailment), (ii) CONVERGE §3's collapse-hypothesis
finding (section C's proof needs only the exact per-prefix criterion
L'_r(x)·2^{Σd}·3^{Σs} >= 2^{2A-K}; the pointwise scale 46^r is its
worst case; r_2 sharp to one band in the enumerable cell (41,65)),
(iii) the RESOLVE-corrected composition forcing (honest charge
I_x <= M_r(x), |R_r| normalisation: both clause-3 routes force
E_r = ∅ at every band in [r_2, r_max = ⌊K/3.5937⌋], allowance below
2^{-9e19}), (iv) C7's conductor-carrier defect in filed bytes with
Lemma 0's projection identity, and (v) the three L620 repairs with
RESOLVE's display-law correction and real bracket enumeration.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.

**Reason.** (a) Fresh audit engine in this seat's own hands,
methodologically distinct from all five prior implementations
(`tmp/review_rerun_1333/review_audit.py` — literal parity-discovered
block iteration, never the closed form; own admissibility predicate;
own bracket enumeration from L620(C)'s filed law; own forcing
arithmetic on certified log2(46) >= 55235/10000 by bigint power):
**24/24 checks PASS, exit 0, printed output read** — toy censuses
exact (|X_7| = 7236/7349, scaled means to 15+ shared digits, lower
medians 7313761985755225/16282899186404305), r_2 SHARPNESS reproduced
(criterion failures 9/4564 at r = 12, ZERO at every band 13..20,
scale failures 1627 — the 180.8x separation), the x = 17 carrier
witness (fully-3-free 1 vs block-budget 3), r_2/r_max/band-count
integers exact, the forcing inequality at both band ends with
~3.71e18 bits of margin, sigma_1/sigma_2 brackets re-enumerated with
survivor (91,1) mass 2^{-93}, and all four display-law verdicts
(drafted truncations lawful; filed digits round-up). Planted control
(criterion bound shifted one bit) flips the failure count 9 -> 7 and
exits 1 — the criterion test is live. (b) Two failures on my engine's
first run were MY OWN harness bugs, named and fixed in-pass: the
median convention (lower vs upper at even count) and a wrong assertion
that (91,2) does not survive (at g = 91 depth-1 survival holds to
d ~ 53; only the (91,1) lower-bound cell is claimed, and the 2^{-91}
upper tail absorbs the rest). Audit honesty: the record keeps both.
(c) Display-convention note (scratch-only, no staged text affected):
the attack SUMMARY's scaled-mean displays (…94/…91) are rounded, not
truncated — the true expansions begin …935/…905; the staged drafts'
own display-law note lists only lawful truncations and the scaled
means are not among them. (d) Record integrity: all three records
current (133.3 first lines); CONVERGENCE.md stamp claude-opus-5
matches the deployed 04-CONVERGE pin; RESOLUTION.md stamp
claude-fable-5 matches 05-RESOLVE; CONVERGE archived a dead
same-iteration predecessor (exit-143 at 896s) before writing and
adopted nothing; ATTACK's first attempt died exit-143 and the retry
delivered (rows on the activity ledger; pin codex/gpt-5.6-sol,
$17.51/54.7m — in the design band, novelty alarm not fired, and the
novelty facts are honest: the obstructions' mathematics is elementary,
their content is the application to this bar).

**Chain verdicts adopted after spot-verification:** CONVERGE's seven
HELD verdicts with both downgrades (C2 as bar-criticism — pre-empted
by clause 1, the clause-2 rider, and section X, confirmed against
live bytes; C6's checker tautology — confirmed in the checker's own
bytes at :103-104) and its §3/§8 lead finding; RESOLVE's R1-R6
including the corrected forcing charge (I_x <= M_r(x) — the 0/1
range is exactly what fails on E_r; my E3/E7 legs certify the
corrected arithmetic), the display-law defect (my F2-F7 legs), the
closure of CONVERGE remainders #1 (h-tail exact under the filed
2^{-k} law) and #5 (tracked evidence implements strip3). The
disagreement pattern this iteration — CONVERGE proposing, RESOLVE
strengthening-and-repairing, both recorded honestly — is the chain
working as designed.

**Fingerprint addendum (computed after all writes):**
`6a05d4028103bcc25f024187f3168036babb3e05` — the claim-bearing surface
was filed and committed at fd06746d (the REVIEW filing commit, made
before this token so pool11's freeze and the crew's charge pin
committed bytes); the residual hashed surface is exactly the
battery-artifact files deliberately left uncommitted (L527 tschakaloff
probe outputs ×2, L528 hecke probe_report, the L315 keyhole
mutation_results.json + its wiki-swept evidence index row — upstream
ground, note to owners, stable since battery_1333 terminated at
TEST_EXIT=0). From the worktree root via exactly:

```bash
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 154.1 — the fifth-map negative adjudication (displacement-coordinate collapse + the (TC) seam)

**Model stamp:** Claude (Fable 5) — `claude-fable-5`, this REVIEW
session's own stated identity.

**Timestamp:** Fri Aug 1 08:48:55 UTC 2026. **Iteration:** 154.1.

**Central claim audited:** ATTACK's branch-(b) adjudication that the
displacement layer against the tier-1 universal ladder does NOT compose
into a genuinely distinct fifth end-to-end map — keystone Claim 1 (the
displacement-coordinate collapse, adjudication.md eqs (1)–(3)): below
the held cap, a one-sided displacement lower bound at the full corner
target is exactly equivalent to carry non-membership, i.e. gap g1 in
ordered coordinates, no new transfer link; blocker (2) the unproved
tail-cap bridge (TC) with exact finite countermodels to the
unconditional and covariant forms.

**Verdict: SURVIVED** — not refuted by this pass. Reasons, all at this
seat's own hands: (1) the keystone equivalence RE-DERIVED from the live
lemma bytes — `universal_ladder_lemma.md`'s statement is full
ordered-set EQUALITY {(S−m_K)/2^{K−3} : S ∈ C(A,K), < B} = U ∩ [0,B)
(both inclusions in its proof: the e-sequence bijection + the B_H/B_L
obstructions), and the corner corollary places every live target plus
its eight nearest successors strictly below the cap, so g_C^+ is
computed wholly inside the equality's scope; with integer carries the
dichotomy g_C^+ > 0 ⟺ g_C^+ ≥ 1 ⟺ y_x ∉ C(A,K) follows — the
adjudication quotes the lemma's scope faithfully and the tautology
verdict holds. Had the lemma held only one inclusion (universality
without co-universality) the equivalence would fail and blocker (1)
would weaken — checked, it does not. (2) Fresh re-run at this seat:
`kill_tests.py` → `KILL_TESTS_PASS`, exit 0, output JSON
byte-identical to the preserved artifact (twin block: the eleven
positive twin closures 17…136 at (K,A)=(7,11), c=−1, all verified as
actual twin cycles); mutation control `--control twin` → printed
`KILL_TESTS_FAIL` naming the truncated hit list, exit 1 — the harness
is live in my hands. (3) The three kill-test verdicts (sign-blind
shape, twin zero-gap, affine covariance incl. conductor scaling
L' 1421→7105, t 98→490 at q=5) are what the artifacts print, and the
adjudication's honesty qualifiers are present (verdict on map status
NOW; exact two-part reopen condition in §5; no claim about L526).
Chain state consumed: CONVERGE HELD all five ATTACK claims and added
R1/R2/R3 (tier 0); RESOLVE re-ran all seven CONVERGE drivers
byte-identical (R1 census regenerated from scratch), walked R3's
algebra, closed the R3 driver's evidence-contract gap with a live
`--control band` (exit 1, 4,148 violations; 67 (TC)-false rows exposed
in-band), and recorded ZERO disagreements. The map shelf stays at
four; `carry_spectrum_order_gaps` remains a route study under g1.

**Fingerprint addendum (computed after all writes):**
`86506ab09482ba2baf1ab1ed45c31b4e303f2ea1` — the claim-bearing surface
is the full 154.1 filing wave: the tracked edits (routes coda +
carry_spectrum tier-language/A1/A2/three-gap-cross-ref + mcld_program
Frontier dispositions ×3 + relative_phase_wall D1/D2/D3 + the two
touched evidence indexes + leads/_index + corner_window door index) and
the untracked new files (the tail_cap_discrepancy_reduction lead page +
its 5-leg evidence home, the evidence/verify/ keeper home, the three
R1/R2 drivers with logs/JSONs in the route's evidence/). Battery note:
full test.sh running session-isolated at token time (writes only to
node tmp, excluded from the surface — its completion cannot move this
token); COMMIT reads TEST_EXIT from tmp/battery_1541/test_sh.log.
From the worktree root via exactly:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## Audit §154.2 — (TC) block-law dichotomy and the excursion bridge

**Model stamp:** this REVIEW seat's session identifies as **Claude Fable 5**
(exact model id `claude-fable-5`).

**Timestamp:** 2026-08-01T11:30:04Z. **Iteration:** 154.2.

**Records:** all three stamps CURRENT (`154.2` on attack/converge/resolve
first lines); CONVERGE's model stamp `claude-opus-5` and RESOLVE's
`claude-fable-5` both match the deployed step pins. No record failures.

**Central claim audited (the load-bearing result the iteration's routing
now leans on):** N3, the band–strip incompatibility — the block-carry
identity `S(W)/3^K = Σ_ν (1 − (2/3)^{s_ν})·2^{δ_{ν−1}}` (prior art in
this tree, 133.1 profile_family.py:10) turns the carry band
`S(W) ≤ (767/500)3^K` into the ℓ¹ budget `Σ_{ν=0}^{r−1} 2^{δ_ν} ≤
2301/500`, so at most `⌊(1801/500)(1250/267)⌋ = 16` crossings of ANY
band word lie in the 2.8443-bit strip; composed with the verified
excursion bridge (Claim 3: `x_n > x_0·2^{−δ}`, strict via the sign-site
`S(P) > 0`), any band-word corner cycle with `r_total ≥ r_2 + 24` (all
λ ≤ 3.686763…, the whole admitted range but a 1.59e−18 sliver) has a
crossing excursion `> (1250/267)x_0` — refuting the uniform excursion
cap and emptying Claim 5's corner repair and repose.md's rank-1 target.

**Verdict: SURVIVED** — not refuted by this pass. Grounds, at this
seat's own hands: (1) the identity re-derived by hand at three words
((1,1): 1=1; (2,1): 5=5; (1,1)²: 7=7 — exact geometric-regroup algebra
walked); (2) the budget, count, and pigeonhole constants re-derived by
hand (3·767/500 = 2301/500; 1801·1250/133500 = 16.86…→16; 500m/2301 >
1250/267 ⟺ m ≥ 22 ⟺ r_total ≥ r_2+24); (3) fresh re-run of N3's driver
from the staged home at this seat: printed `RESULT: PASS (23/23
checks)` exit 0, planted `--control shift` printed `FAIL (21/23)` exit
1 failing exactly the two identity groups; (4) N1's word totals
verified by hand against the L229 corner constants (22N+p+q = K,
6N+p+2q = A−K, both exact at the stated N, p, q); (5) the quantifier
care checked — the budget covers δ_0..δ_{r−1}, the terminal crossing is
excluded and has k_r < 3, outside (TC)'s filed scope, so the ≤16 count
is applied only where (TC) is stated. Scope honesty confirmed: N3 is a
theorem about words and carries; it excludes no cycle and does not
refute (TC) itself — it kills the availability of the filed
reduction's sufficient condition (the strip) and any uniform-cap route
to it. RESOLUTION.md spot-check: resolve_check.py re-run fresh printed
`RESULT: PASS (51/51 checks)`, its rows confirming the three staged
prose repairs (84/53-certified depth 3.2998e19 vs prose 3.2999e19;
λ_cut display rounding; sliver-width harmonization). Chain state
consumed: CONVERGE HELD all seven ATTACK claims (Claim 5 flagged
vacuous-premise by N3's corollary; Claim 7's rank-1 refuted); RESOLVE
confirmed N1/N2/N3 independently (858-band-word direct sweep, own
regrouping over 7,380 schedules), added R-1 (element-pin form of (TC):
per-crossing window of width < 3/2, ≤ 2 integers — proved, tier 0,
51/51), R-2 (W* window-admissible at the real level), R-3 (heuristic),
and its constraint hunt (L619 budget test passes on W*'s class with
max ratio 0.6235; L620 has no word-level clause; RC-0 open middle)
confirms the wall stands. All work tier 0, author-recorded; no mint
proposed by either seat; L621 unspent.

**Fingerprint addendum (computed after all writes):**
`79a0f7070c08b58a1ec4ea40399a3116f1a73b45` — the claim-bearing surface
is the full 154.2 filing wave: the tracked edits (the lead page
rewritten whole + its evidence index + the generated leads index row)
and the untracked new files (five drivers + six JSONs in the lead's
evidence/, the 154.2 plan file). Battery note: full test.sh running
session-isolated at token time (PID 377; writes only to node tmp,
excluded from the surface — its completion cannot move this token);
COMMIT reads TEST_EXIT from tmp/battery_1542/test_sh.log. From the
worktree root via exactly:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

**MANAGE addendum (154.2, seat-handoff repair — the 133.1 precedent):**
the full test.sh battery (still in flight at REVIEW's close) landed
`TEST_EXIT=1` at this MANAGE; the sole red was the display gate:
**3 offending displays, all this iteration's own filing** — the
ROUND-UP `211/179 = 1.1788` (exact 1.17877…, a lower value rounded up)
and two markerless truncations (`65/49 = 1.3265` on the same lead-page
line; `512/27 = 18.96` in a resolve_check.py check label). REPAIRED at
this seat: `1.1787…`/`1.3265…` on the page, `18.96...`/`4.68...` in
the driver string (cosmetic label, no check logic touched). Re-verified
after repair, printed output read: `resolve_check.py` from the filed
home `RESULT: PASS (51/51 checks)`; `tools display-gate` → `Display
extinction passed.`; wiki math update+lint clean. **Fingerprint
recomputed after the repair (same command as recorded above, from the
worktree root): `080efdbb965293caf112221d394612ef61e63a44` — this
token supersedes `79a0f707…` and is the one COMMIT verifies.** Battery
relaunched session-isolated post-repair; COMMIT reads TEST_EXIT from
`tmp/battery_1542b/test_sh.log`.

## Audit §154.3 — the closeout package's coverage-honesty and the depth-defect attestation

**Model stamp:** Claude (Fable 5) — `claude-fable-5`, this REVIEW
session's own stated identity.

**Timestamp:** Sat Aug  1 13:16:19 UTC 2026

**Central claim:** the closeout package (`tmp/resolve/promote/`:
ESTATE_MAP + HANDOFF + ATTEST + staged edits + radio drafts) accounts
for the whole owned ground honestly — 165 door/lead/route cards
covered, the claims table exact against the live ledger, the mint map
correct as folded (block of record L618–L642, 3/25 spent, next mint
L621), open items priced exactly — and the ATTEST finding is real: the
133.3 depth repair was limb-partial, leaving the live padic evidence
cluster internally self-contradictory, with a tested four-file
candidate repair staged.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.

**Reason.** (a) Fresh re-run at this seat of the hard done-condition
gate on the FINAL folded package
(`tmp/resolve/scratch/final_package/coverage_check.py`): printed
`COVERAGE_PASS checks=68 failures=0`, exit 0. (b) Independent
mint-map re-derivation at this seat (own parser over the live
`math/lemmas.md`): L618/L619/L620 present, L621–L642 absent (22 ids),
L643–L645 present as the upper fence — byte-exact agreement with the
folded correction, refuting ATTACK's original "L621 is the one spare
id" framing and confirming CONVERGE's defect call. (c) The
limb-partial contradiction re-read on live bytes at this seat's own
hands: `padic_depth_wall.md:37` states the least pinning depth is
"46, not 47" while its own engine
`evidence/padic_depth_wall/main.py:611` still gates
`pinning_depth_47_far_below_bound: 47 <= A // 6`, and the route page
`routes/corner_integrality_path/_index.md:206` still prints
"pinning depth m = 47" four lines below the repaired safe constant —
the defect is real, the blast radius matches CONVERGE's corpus sweep.
(d) Adversarial blind-spot hunt beyond the chain's checks: probed
whether the census's card classes miss owned ground — the ~99
`_proof.md` companions ride their claims' index pages and the area's
claim inventory is the ledger's (the map quotes and points to it,
claiming no area-completeness), so the coverage claim is honestly
scoped; no new gate blind spot found beyond the L621 string-presence
one CONVERGE already named and the fold repaired. The chain's records
are consistent end-to-end (ATTACK partial-result framing, CONVERGE
five HELD + three defects, RESOLVE nine-edit fold re-gated 68/68 with
fence intact); r3's mid-step terminal report is carried as intake at
its own rungs, not absorbed. No breakthrough claimed anywhere in the
package; L526 open, tier blank, verified live.

**Fingerprint addendum (computed after ALL writes: estate map installed
to state.md, handoff.md filed, five debt rows applied, MISSING_REPAIRS
patch + calibration prefix applied, wiki sweeps, post-mortem):**
`84d3e652b20f6ab1ea7feaf84bcee3935e3bd859`, from the worktree root via
the exact command text:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0/.fractal/main.collatz.g0/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

(`NODE_DIR` verified set to the node path in this shell; the exclusion
covers the whole `.fractal` tree, so the running battery log cannot
churn the token.) The full `test.sh` battery is running session-isolated
at `tmp/battery_1543/test_sh.log` on this exact audited tree; COMMIT
waits for its terminal `TEST_EXIT` line — and the named sequencing trap
holds: a post-patch `coverage_check.py` run against the tracked tree
flips its four stale-detection checks by design (the repair working),
never a battery defect.
