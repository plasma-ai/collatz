---
name: audits
desc: |
  The audit ledger: one entry per iteration, the AUDIT seat's verdict on
  the iteration's central product, landed before COMMIT consumes it.
created: 2026-07-30T02:02:04Z
updated: 2026-07-30T02:02:04Z
---

# audits

## 29.1 — GT-FLOOR rungs 1–4 findings + harness

Model stamp: Claude Fable 5 (claude-fable-5), attached AUDIT seat.
Timestamp: 2026-07-30T02:01:30Z. Label: 29.1.

Central product: `memory/findings.md` (attack-ladder rungs 1–4 verdicts,
plus stretch rungs 5–6) with keeper harness legs under `memory/harness/`
(b1_bound_summation, b2_chernoff, d1_reverse_lift, r5_twin), per the plan
`plans/2026-07-30T01:19:00.255Z-29.1-gt_floor_iter1_rungs_1_4.md`.

**VERDICT: SURVIVED** — not refuted by this pass; never "verified".

Reason, from my own re-derivations and fresh re-runs (scratch under
`tmp/audit/`):

- Source fidelity re-checked against the frozen
  `source_numbered.txt` read whole by this seat: Theorem 1 is literally
  Banach-density-zero for every complete transversal P of N*/~ (line
  185); the uniform bound (6) is in its proof with an explicit "for all
  a and k in N*" (lines 190–191); Corollary 1's own proof (lines
  196–200) is the embed-the-infinite-orbit-in-a-transversal transport.
  The findings' rung-1/2 restatement is faithful; the historic
  seed-census-to-orbit killer genuinely does not bite here.
- Hand re-derived by this seat: Lemma 1's induction, Lemma 2, the z1=0
  boundary repair and two-translate cover (including x <= beta, k=1),
  Proposition 2's pigeonhole, the Theorem-1 assembly, and the full
  Heppner-replacement chain (3^10<2^17, 3^5<2^8, the 7N>200 depth
  threshold, word<->residue bijection, Hoeffding tail, the k>=2^29
  conversions, g(k) <= 3k^(199/200)). All correct as exhibited.
- Fresh re-runs, byte-identical to frozen outputs: B1
  (`--start-j 29 --partial-end 400`), B2 (`--min-depth 29
  --max-depth 200`), D1 (`--max-depth 12 --max-k 128 --max-x 512`);
  author rerun's `substantive_diff.txt` is 0 bytes with `OVERALL PASS`.
- Tautology hunt: fresh negative controls fail as designed (B1
  `--delta2-num 200` ValueError exit 1; D1 `--branch-shift-multiplier 2`
  AssertionError exit 1). Legs are not decorative.
- Independent certificate check (my own code, `tmp/audit/a_cert_check.py`,
  exact Fractions): A = 10^20/(9^9·11^11), tilt identity
  ((1+y)/2)^20/y^11 = A at y=11/9 exact, and A·e^(1/10) <= 1 via a
  rational Taylor upper bracket (margin ~1.7e-4) — B2's all-depth
  certificate is real and tight.
- Done-condition met item by item: findings.md stamped 29.1 with all
  mandated sections and non-provisional RUNG-1..4 verdict lines (5–6
  stretch also non-provisional); manifest output recorded verbatim, all
  13 files OK; READMEs present on all four keeper legs, no __pycache__;
  reading order states PDF-before-AUDIT.md. Fences held: no report.md,
  no radio sent, no commits, no subscriptions, `out_of_fence_status.txt`
  empty.

Defects noted (label-level, none refutation-grade, none in tracked
corpus files — no correction pen needed):

1. `memory/findings.md` rung 2(iv) displayed inequality drops the "+"
   between `2^{-delta_1 j}` and `C_0 2^{-(1-delta_2)j}` (LaTeX typo; the
   surrounding text "Both series" and leg B1 implement the correct sum).
   Iteration 2's report must not inherit the typo.
2. `tmp/execute/RECORD.md` preflight cites crew-vocabulary outcome
   labels (cosmetic; the product uses the plan's rung-verdict grammar).

Open by design for iteration 2 (queued, not defects): rungs 5–6 at
report strength, the full item-by-item checklist sweep, report.md with
the (e) dual reading on tier-0 L393(a), and the verdict radio.

Fingerprint (audited-state token), command run exactly as recorded:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_garcia_tal/.fractal/main.collatz.verify_garcia_tal/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_garcia_tal/.fractal/main.collatz.verify_garcia_tal/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-blob hash:
the tracked project diff and untracked project surface outside the
excluded node tree and memory are both empty — the corpus surface is
untouched, as the verify fences require). Recorded after all writes;
`NODE_DIR` was exported to this node's path before the run.
