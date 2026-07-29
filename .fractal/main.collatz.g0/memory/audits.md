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
