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
