---
name: audits
desc: The audit ledger — one verdict entry per iteration's central product.
tags: [audit]
sources: []
created: 2026-07-31T03:11:53Z
updated: 2026-07-31T03:52:25Z
---

# audits

***

## 80.1

- Model stamp: Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
- Timestamp: `date -u` → 2026-07-31T03:11:53Z.
- Label: 80.1.
- Central product: none of record — the iteration ran the parked isolation
  breach hold per plan `2026-07-31T03:03:26.341Z-80.1-breach_hold_forensics.md`
  (uncommitted foreign residue in `scripts/test.sh`; breach radioed to the
  commissioning parent as `970D57C5`, priority 9). No lot was read, no harness
  authored, no verdict-bearing report exists yet; the report contract is not in
  scope this iteration.
- Verdict: NO-OP — a parked stop yields no claim of record to refute; the
  iteration instead delivered breach forensics and record hygiene, which this
  audit re-derived fresh from disk rather than from the record's
  self-assessment: (1) EXECUTE record stamp `80.1` confirmed fresh; (2) the
  forensic page's fenced diff is byte-identical to a fresh `git diff` (cmp
  clean); (3) both blob identities reproduce (`a74f91a3…` committed 245 B,
  `9faa1797…` working 912 B); (4) the page's RECHECK block, extracted from the
  committed page bytes and executed verbatim, printed `BREACH PRESENT`, and
  substituted-input runs exercised its other branches — committed bytes →
  `BREACH CLEARED`, other foreign bytes → `BREACH CHANGED` exit 3 — so the leg
  discriminates and cannot pass vacuously; (5) `wiki lint --path=<node>/memory`
  fresh run printed `No issues found.`, exit 0; (6) `git status --porcelain`
  shows only node-seed paths plus the untouched foreign `scripts/test.sh` edit
  — no `math/`, `wiki/`, `helm/` writes; (7) subscription table empty and inbox
  0 total, re-read this step. Plan fences held; done-conditions met on disk.
  The breach itself remains open by design, awaiting the commissioner.
- Audited-state token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the
  empty-input blob hash, read from the command's printed output), produced by
  the exact command:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool6/.fractal/main.collatz.g2p.verify_g2p_pool6/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool6/.fractal/main.collatz.g2p.verify_g2p_pool6/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool6/.fractal/main.collatz.g2p.verify_g2p_pool6`
  (the session export). The token hashes empty input: the corpus surface
  carries no tracked diff and no untracked files outside the excluded node
  tree — the foreign `scripts/test.sh` edit lives inside the node tree, under
  `${NODE_DIR%/*}`, hence outside this hash by construction.

## 80.2

- Model stamp: Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
- Timestamp: `date -u` → 2026-07-31T03:52:25Z.
- Label: 80.2.
- Central product: the Lot 1 (`parity_transfer_law`) verdict-bearing report at
  `memory/report.md` (header block, Independence, Harness index, six mandated
  Lot 1 sections, verdict `refutation-failed`) with the independent harness at
  `harness/lot1_parity_transfer/`.
- Verdict: SURVIVED — not refuted by this pass. What this audit re-derived
  fresh from disk, never from the record's self-assessment: (1) EXECUTE record
  stamp `80.2` fresh; (2) contract completeness read clause-by-clause against
  `wiki/nodes/verify.md` — header block echoes the frozen-artifact block; all
  8 canonical modes and all 8 named patterns carry per-item verdicts with
  not-applicable filed as verdicts; the two pointed-elsewhere disciplines are
  filed where they bite (the own-clause discipline names a real author-gate
  coverage gap: no red-capable nonclosure witness at the pin — a finding the
  report carries honestly with the keeper-leg recommendation); three weakest
  steps re-derived; strongest attack exhibited with explicit state witnesses;
  (e) filed with the live command and log preserved; (3) verdict-word count:
  `refutation-failed` exactly once, `refuted-as-stated` zero; (4) fresh
  harness rerun in `tmp/audit/harness_rerun.log` via the exact README command
  (fresh venv) printed the exact claimed counts — 2,040 transitions, 2,040
  twins, 160 normalized + 256 fixed keys, 20,184 odd-representative attacks,
  160-row carrier at digest `b62e948f…e6989f`, 160+170 lift-uniqueness, both
  nonclosure witness pairs with next residues 10/14 and 5/13 mod 16, matching
  the report byte-for-value — and BOTH mutations exited 1 with the named
  failures (parity flip at word `(1,1,1)`; 159-row census), aggregate exit 0;
  (5) fresh author-gate rerun from a fresh `git archive` pin extraction in
  `tmp/audit/` printed exactly the four documented lines, exit 0; (6) the
  hand instance `(A,P',e)=(4,9,2)` re-derived analytically at this seat:
  `j=0` (9≡1 mod 4), `ĵ=4` (mod 8), `b=1`, `η=1` — agrees with the report;
  (7) the frozen page's L-mentions ({L146,L147,L260,L261,L34,L683,L528}) match
  the report's (e) enumeration exactly; live tiers re-read from
  `git show main.collatz.g2p:math/lemmas.md`: L34/1, L146/1, L147/1, L260/2,
  L261/2, L683/1, all proved, L528 open as the non-premise target — no
  load-bearing citation below tier 1; (8) report-killer hunt: the claimed
  attacks are exhibited (witness states re-computed by the harness from the
  words via the direct recurrence, `require`d against pinned exact values),
  and no leg passes vacuously (every leg names a red input; two exercised
  fresh); (9) `verify.py` static check: stdlib only, no floats, fixed seed on
  the command line; (10) `wiki lint --path memory` fresh: `No issues found.`;
  (11) fences: `git status --porcelain` shows only node-scope paths — no
  `math/`, `wiki/`, `helm/` writes; subscription table empty; inbox seal held
  — sole arrival UUID `143BA9B4` (parent, priority 7, subject
  `Re: breach resolved - proceeding`, not KILL/STOP) logged unopened in the
  report's Independence section. Plan fences held; done-conditions met on
  disk. SURVIVED means "not refuted by this pass", never "verified"; the
  tier action belongs to the commissioning chain.
- Audited-state token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the
  empty-input blob hash, read from the command's printed output), produced by
  the exact command:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool6/.fractal/main.collatz.g2p.verify_g2p_pool6/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool6/.fractal/main.collatz.g2p.verify_g2p_pool6/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool6/.fractal/main.collatz.g2p.verify_g2p_pool6`
  (the session export). The token hashes empty input: the corpus surface
  carries no tracked diff and no untracked files outside the excluded node
  tree — this iteration's products (`memory/report.md`,
  `harness/lot1_parity_transfer/`, the plan) all live under `${NODE_DIR%/*}`,
  hence outside this hash by construction; their post-audit integrity is the
  commissioner's to grade, per the step charter.
