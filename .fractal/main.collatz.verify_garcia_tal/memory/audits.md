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

## 29.2 — GT-FLOOR verdict-bearing report (checklist sweep + report + dual reading)

Model stamp: Claude Fable 5 (claude-fable-5), attached AUDIT seat.
Timestamp: 2026-07-30T02:40:44Z. Label: 29.2.

Central product: `memory/report.md` (the verdict-bearing report, verdict
`refutation-failed`), per the plan
`plans/2026-07-30T02:08:54.184Z-29.2-gt_floor_iter2_checklist_report_verdict.md`,
with EXECUTE record `tmp/execute/29.2/RECORD.md` (stamp checked: 29.2).

**VERDICT: SURVIVED** — not refuted by this pass; never "verified".

Reason, from this seat's own reads and fresh re-runs (scratch under
`tmp/audit/29.2/`):

- Contract, clause by clause against the PINNED `wiki/nodes/verify.md`
  § "Report contract" (extracted myself via
  `git show 71976067...:wiki/nodes/verify.md`; EXECUTE's extraction diffs
  empty against mine): (a) restatement present and faithful — Theorem 1,
  bound (6) ("for all a and k in N*"), and Corollary 1's
  embed-orbit-in-transversal proof re-read by this seat from the frozen
  `source_numbered.txt` lines 180–200 and match the report's restatement;
  (b) 16/16 checklist verdicts, mapped one-to-one against the pinned
  section's 8 canonical bullets + 8 named patterns, the two
  pointed-elsewhere disciplines excluded exactly as the contract's (b)
  wording instructs; (c) weakest steps re-derived (bridge summation,
  z1=0 boundary, census chain — re-checked: 3^10<2^17, 3^5<2^8,
  7N/100>2 at N>=29, and 2^N e^{-N/200} = 2^{(1-log2(e)/200)N}
  <= 2^{199N/200}); (d) strongest attack exhibited (quantifier transport)
  with the two source facts that defeat it named; (e) dual reading filed
  on tier-0 L393 — live tier cells re-read by this seat at parent tip
  a4704788: L34 proved/1, L325 proved/1, L393 proved/0, matching the
  report.
- Mechanical anchors verified from disk: exactly four mandated H2
  headings; six non-provisional `RUNG-n VERDICT: holds` lines; verdict
  word `refutation-failed` spelled in full; manifest block in the report
  byte-matches `tmp/execute/29.2/manifest_check.txt`, and this seat's own
  fresh `shasum -c` printed 13 OK.
- Fresh re-runs by this seat: B1 and R5 byte-match their keeper
  `output.txt`; B1 negative control `--delta2-num 200` exits 1 with the
  declared ValueError. Report-killer hunt: no claimed-but-unexhibited
  attack found; no tautological leg found — with one minor note: R5's
  declared failing input (`--sign 0`) fails at the argparse layer, an
  interface control rather than a boundary control; rung 5's twin verdict
  does not ride on R5 alone (the signed-carrier inequality is hand-derived
  in the report), so this is a weakness note, not a defect.
- The report's new corpus finding verified by this seat: pinned
  `L393_exact_factorization/_index.md:34` asserts "equivalent" where only
  one direction is proved; the LIVE row at a4704788 now carries the
  one-direction-only repair verbatim. The report reports it and repairs
  nothing — fence held. No writes outside the node tree (git status:
  node-tree paths only).

Finding (label-level, corrected by this seat under the standing
pre-adjudication term — see extension below): the merge-base MOVED between
EXECUTE and AUDIT. Probes: `git merge-base HEAD main.collatz` now prints
`c8093002729991a5015e760efc9041ca4ce79ee5` (this node's own 29.1 commit);
`git merge-base --is-ancestor c8093002 main.collatz` confirms outward
integration (root's 1.8 PREPARE merge `29cf6ae8 merge
main.collatz.verify_garcia_tal`, tip `a4704788`); `git log
main.collatz..HEAD` empty — nothing upstream entered this branch; no merge
commits, no MERGE_HEAD, blind otherwise green. This is exactly the
commissioning parent's pre-adjudicated case: record the cause, re-record
the base, PROCEED without a hold. EXECUTE's reads were honest at their
read times (its recheck artifact shows parent tip 9ed677a6, base
d07c755a), but two sentences were overtaken: the RECORD's "parent advanced
... without moving this branch's merge-base" (scratch, noted only) and the
report's Independence sentence "the base did not move" (product — must be
corrected before the report files).

Extension (corrections executed, this seat's label pen only): (1)
`memory/report.md` § Independence — the sentence "the base did not move"
replaced with the full audit-time record: outward-integration cause
(root 1.8 PREPARE merge `29cf6ae8`, tip `a4704788`), the probes, and the
base re-recorded at `c8093002...` per the standing pre-adjudication term;
nothing read by the verifier changed. (2) `memory/blind_checks.md` — an
iteration-2 addendum re-records the base with the same probes, keeping the
blind record honest for later iterations. No other text was touched; the
mathematical content, checklist verdicts, rung verdicts, and the
`refutation-failed` verdict stand as EXECUTE drafted them. The RECORD's
overtaken sentence in `tmp/execute/29.2/RECORD.md` is scratch and is left
as-is, named here. Minor weakness noted, not corrected (harness design is
not this seat's pen): R5's declared failing input exercises the CLI layer;
flag for the root's keeper-adoption review.

Fingerprint (audited-state token), command run exactly as recorded:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_garcia_tal/.fractal/main.collatz.verify_garcia_tal/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_garcia_tal/.fractal/main.collatz.verify_garcia_tal/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-blob hash: the
tracked project diff and untracked project surface outside the excluded
node tree and memory are both empty — the corpus surface is untouched, as
the verify fences require). Recorded after all writes, corrections
included; `NODE_DIR` was exported to this node's path before the run.
