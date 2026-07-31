---
name: audits
desc: |
  The node's audit ledger: one entry per REVIEW pass — model stamp, UTC
  timestamp, iteration label, the central claim audited, exactly one verdict
  (REFUTED / SURVIVED / UNRESOLVED / NO-OP) with its concrete reason, and the
  audited-state fingerprint appended after all writes.
tags: []
sources: []
created: 2026-07-31T01:45:32Z
updated: 2026-07-31T01:45:32Z
---

# audits

## 75.1 — L683 obligation dossier (lift-or-wall)

- **Model stamp:** Claude Fable 5 (claude-fable-5) — this REVIEW session's own
  stated identity.
- **Timestamp:** 2026-07-31T01:44:58Z
- **Iteration:** 75.1
- **Central claim audited:** the iteration's load-bearing result — the dossier
  verdict `WALLED at O3` as sharpened by CONVERGE's N1: the compiled
  conditional reduction `garciaTalFloor_of_gt6 : GT6Dyadic → GarciaTalFloor`
  (`tmp/converge/promote/L683Reduction.lean`) machine-certifies that O3 (the
  Garcia–Tal window estimate GT(6)) is the ONLY unproved obligation, with a
  statement-faithful `GarciaTalFloor` conclusion.
- **Verdict: SURVIVED** — not refuted by this pass (hygiene, not a tier).
  Concrete grounds, all produced fresh in this session: (1) statement
  fidelity re-derived by hand — `GarciaTalFloor` read clause-by-clause
  against the live ledger row `math/lemmas.md:465` (map convention verified
  at source: `lean/Collatz/Core/Maps.lean:34` is exactly T(x) = (3x+1)/2 odd,
  x/2 even; domain `1 ≤ n`; filed conjunct order; divergence rendered
  `Tendsto atTop atTop`, matching the corpus gloss "divergence gives values
  → ∞"; time-indexed odd points = the stronger safe-direction reading; no
  non-claim rendered). (2) `GT6Dyadic` honesty re-derived by hand: it is
  non-trivial (its factor undercuts the trivial block bound `card ≤ 2^j` as
  j grows) and is entailed by published GT(6) at dyadic windows via exactly
  the two printed B1 certificates (2·39^20 ≥ 40^20, 2·399^200 ≥ 400^200).
  (3) The one fresh computation: byte-identical copy (sha256
  `27f76107…ccb223b` both sides) recompiled under my own invocation —
  exit 0, printed `'Collatz.garciaTalFloor_of_gt6' depends on axioms:
  [propext, Classical.choice, Quot.sound]`, no sorryAx, no custom axiom
  (log: `tmp/review/scratch/reduction_recompile.log`). (4) No smuggling: the
  file's imports are `Collatz.Core` + Mathlib only; no `Collatz.L<m>.*`
  constant, no claim-surface name.
- **Record stamps:** all three records current (`75.1`) and model-pinned
  correctly (CONVERGE = claude-opus-5 per `steps/04-CONVERGE.md`; RESOLVE =
  claude-fable-5 per `steps/05-RESOLVE.md`). No record failures this
  iteration.

### Fingerprint addendum (computed after ALL writes)

- **Audited-state token:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the
  empty-input hash: the claim-bearing project surface outside the node tree
  is exactly HEAD (no tracked diff, no untracked files). All 75.1 products
  live under the node dir; the math/ gate-battery churn was repaired before
  hashing (see `gate_battery.md`).
- **Exact command run (from the worktree root):**

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel.l683/.fractal/main.collatz.kernel.l683 && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel.l683/.fractal/main.collatz.kernel.l683/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel.l683/.fractal/main.collatz.kernel.l683/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
