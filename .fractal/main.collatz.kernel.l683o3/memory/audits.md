---
name: audits
desc: REVIEW audit ledger — per-iteration central-claim verdicts and audited-state fingerprints.
created: 2026-07-31T08:23:03Z
updated: 2026-07-31T08:23:03Z
---

# audits

***

## Entry

Model stamp: Claude Fable 5 (`claude-fable-5`), REVIEW seat, attached.
Timestamp: `2026-07-31T08:22:28Z`. Iteration label: **89.2**.

**Central claim audited:** the complete GT6 chain — all three seed targets
(`Collatz.o3d_gt6Census : GT6Census`, `Collatz.cvg_gt6Dyadic : GT6Dyadic`,
`Collatz.cvg_gt6DyadicEventual : GT6DyadicEventual`, plus the independent
`cvg_gt6Census`) and both composition routes to `Collatz.GarciaTalFloor` —
compiles sorry-free at merged HEAD `7be0bafc` with axiom closure exactly
within `[propext, Classical.choice, Quot.sound]`, statement-faithful to the
pinned seed targets and the filed L683 row, with the staging mirror
byte-identical to its digest-pinned sources.

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.

**Reason (this seat's own re-runs, printed output read):**

- Purged-clone driver re-run by this seat
  (`bash tmp/converge/promote/check.sh <worktree> /tmp/l683o3-89.2-review`,
  console at `tmp/review_checksh_89.2_console.log`): exit 0, clone HEAD read
  from the clone = `7be0bafcc858aca72dae76a59148ad4947571b15`, terminal line
  `PASS: all targets compiled, axioms within [propext, Classical.choice, Quot.sound]`;
  37 axiom lines, the only two outside the full trio being
  `o3d_exists_anchor` and `o3d_interval_residual_dichotomy` at the strict
  subset `[propext, Quot.sound]`; zero `error`/`sorry` hits; all six named
  targets present. This is the fourth independent purged-clone reproduction
  at this HEAD (attack, converge, resolve, review).
- `ResolveProbe.lean` against this seat's own oleans: exit 0, six
  restatement lines, each exactly the trio. `ResolveAntiProbe.lean`
  (threshold 29→28): exit 1, `error: Type mismatch` on `cvg_gt6Dyadic` —
  the control is live, probe acceptance non-vacuous.
- `CVG892ScopeNote.lean` against this seat's own oleans: exit 0, four axiom
  lines exactly as `CVG892_README.md` records them.
- Staging-mirror digests re-verified by this seat (top 15/15 incl. self-hash
  `c3c6ae84…a552b` matching the attack record's citation; nested converge
  7/7, resolve 3/3; `CVG892_DIGESTS.sha256` 2/2 with ScopeNote sha
  `319b70ec…babd`).
- RESOLUTION.md spot-check (detached-to-attached boundary rule): CONVERGE
  finding F1's confirming computation re-implemented independently by this
  seat from its stated rule — printed `pairs: 7140 disagreements: 0`, first
  collision-free pair `(4096, 4098)` (τ = 12 vs 101), no collision-free
  triple among the first 60 — matching both detached records exactly.

**Record stamps:** all three records carry `89.2` line 1; CONVERGE model
stamp `claude-opus-5` = pin; RESOLVE model stamp `claude-fable-5` = pin.
No record failures; nothing left the audit subject.

### Addendum — audited-state fingerprint

Recorded at the COMMIT seat of the same attached thread, completing this
entry's one permitted addendum. Context: the battery run launched at REVIEW
was orphaned at step teardown before its verdict printed; it was re-run to
completion at COMMIT — `gate battery: all green`, exit 0, no display-gate
exception needed. Its only tracked side-effect (timing-field churn in
`math/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/out/results.json`,
re-audited: identical values, `failures: []`, only `elapsed_s` and per-check
timings differ) was reverted to HEAD bytes per the out-of-scope rule, so the
claim-bearing project surface is untouched — exactly what the node's
staged-only fence demands.

Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`

Exact command run (from the worktree root):

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel.l683o3/.fractal/main.collatz.kernel.l683o3 && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel.l683o3/.fractal/main.collatz.kernel.l683o3/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel.l683o3/.fractal/main.collatz.kernel.l683o3/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
