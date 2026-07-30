---
name: audits
desc: |
  The node's in-loop audit ledger: one entry per iteration, the central
  product named, exactly one verdict with the concrete reason, and the
  audited-state fingerprint token.
tags: []
sources: []
created: 2026-07-30T00:47:48Z
updated: 2026-07-30T00:47:48Z
---

# audits

## 27.1 — two-lot refutation report (lot B L586 + lot A A1–A6)

- Model stamp: Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
- Timestamp: Thu Jul 30 00:47:26 UTC 2026 (`date -u`).
- Iteration label: 27.1.
- Central product: the verdict-bearing report at
  `.fractal/main.collatz.research.verify_capacity_l586/memory/report.md`
  with its independent harness at
  `.fractal/main.collatz.research.verify_capacity_l586/memory/harness/`
  (candidate verdicts: L586 whole statement refutation-failed; A1, A2, A3
  refutation-failed; A4 refuted-as-stated; A5 refutation-failed
  conditional on L586; A6 refuted-as-stated).

**Verdict: SURVIVED** — not refuted by this pass, never "verified".
Reasons, each from fresh output or my own re-derivation:

- Contract mechanics: all 15 mandated second-level headings present in
  exact order (grep of `^## `); every claim section carries labeled
  (a)–(e); all 16 canonical checklist modes filed per claim; verdict
  words spelled in full everywhere (grep for abbreviations empty);
  header block echoes the freeze with pin
  `a5b4ddfd544f175e325795dcfcf16897d5141646` and rooted paths; the
  independence section carries the four isolation facts, the empty
  subscription table, and the no-arrivals inbox log.
- Fresh rerun: I re-ran the exact stated harness command from
  `tmp/audit/` (log `tmp/audit/harness_rerun.log`). Final sentinel
  `VERIFY_CAPACITY_ALL_INDEPENDENT_LEGS_PASS`; every count matches the
  report byte-for-byte (words=2097150, realized_phases=178,
  peeled=131070, backward_vertices=2276, pairs=5762400, deep=1280,
  cut=15265, flux=25, patterns=8166, crt=5184, collisions=242, run
  counts 160/1430/13166, 143/1350/13027, 151/1456/14004,
  plus_prefix_runs=1 at N=100000).
- No decoration: I read all five harness sources. Every leg has a named
  failing input and an inline planted-mutation rejection that fired in
  my rerun (peel-order witness `11`, reversed mark law, strict D<ν₂ at
  (0,2), bare-translation cut mutation, flipped net-flux, all-ones
  pattern, wrong collision sign, deleted run end). Source-isolation AST
  check passed; the harness imports only stdlib + local `common.py`.
- The two refuted-as-stated verdicts are exhibited, not asserted, and I
  re-derived both independently: A6's "whenever another nonzero cycle
  component exists" is sign-blind while its inline proof consumes a
  disjoint infinite SAME-RAY component (instance: c=+1, C = the
  {1,2}-component, other component {−1}; the claim's truth there would
  decide the positive-connectedness question). A4's "globally it leaves
  an infinite defect" for Q_C has the unexcluded case
  Z_{>0}\C = ∅ (i.e. Q_C = P_+), whose exclusion is exactly the same
  open question; the empty-or-infinite complement argument in the
  report is correct (doubling chain + halving edges).
- Spot-checked refutation-failed verdicts against my own derivations:
  the ν₂ ladder (D = ν₂ exactly), sign purity + backward invariance,
  valuation peeling, germ telescoping, negation conjugacy and
  I_{+1} = I_{−1}; A1 centrality membership via the strong sum of
  positive component projections; A2's classical-input hypotheses; A3's
  compression *-homomorphism and net-flux formula (kernel/cokernel
  counts re-derived). All sound.
- (e) re-read at audit time: `git show main.collatz.research:math/lemmas.md`
  → L16, L30, L146, L147 proved tier 1, no stale mark; L586 proved
  tier 0. Matches the report's dependency sections and the A5 dual
  reading; batch ordering (L586, then A2, A3, then A5) stated.
- Gates: `wiki update`/`wiki lint` on the memory root clean; git status
  shows only node-seed paths — no write-surface breach.
- Minor non-blocking observations, no label correction needed: (1) the
  harness's `crt_pair` reaches `math.gcd` via `__import__`, which its
  own AST isolation check does not see (stdlib, so no substantive
  breach); (2) the report's "Outcome label: Partial result" is a
  preflight formality on a verification report; (3) the dedupe
  pointed-elsewhere discipline is unaddressed because no orbit-ensemble
  statistics occur in either lot — nothing bites.

- No tracked-text correction required: every label in the report matches
  what the reruns and re-derivations support; candidate-verdict language
  is used throughout; no tier assertion anywhere.
- Fingerprint (recorded after all writes; exact command text beside it
  below):

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_capacity_l586/.fractal/main.collatz.research.verify_capacity_l586/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_capacity_l586/.fractal/main.collatz.research.verify_capacity_l586/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_capacity_l586/.fractal/main.collatz.research.verify_capacity_l586`.
  Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-blob
  hash: the claim-bearing corpus surface outside the excluded node tree
  carries no diff and no untracked file, as required for a verify leaf).
