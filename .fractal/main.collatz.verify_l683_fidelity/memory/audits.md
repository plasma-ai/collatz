---
name: audits
desc: The audit-seat verdict ledger — one entry per iteration's central product.
tags: []
sources: []
created: 2026-07-31T19:07:51Z
updated: 2026-07-31T19:07:51Z
---

# audits

## Claude Fable 5 (claude-fable-5) — 2026-07-31T19:07:51Z — 114.1

- **Central product:** `REPORT.md` at the node root — the non-author
  whole-statement fidelity audit of the L683 kernel triple at frozen commit
  `7840f2ce30cbd07cdf88029c005e29590e612c18`, closing with the full verdict
  word `fidelity-confirmed`, with `RECORD.md` pointing at the verdict and the
  preserved harness under `tmp/execute/`.
- **Verdict: SURVIVED** — not refuted by this pass. Grounds, each from my own
  fresh work in `tmp/audit/`: (1) contract completeness — header block, (a)
  restatement, (b) all six named docket checks plus every one of the 16
  canonical/named checklist modes filed item by item (not-applicable as a
  verdict, never silence), (c) weakest steps re-derived (four — over the
  contract's "up to three", an over-delivery nit, not a gap), (d) strongest
  attack with exact rerun commands and printed output, (e) live-ledger
  dependency check, Independence with the four isolation facts, the seed-pin
  defect, and the fence statement; verdict word spelled in full. (2) The
  restatement byte-checks against pinned `math/lemmas.md:467` — all eight
  atoms including the three negative fences. (3) I re-derived the whole
  rendering chain from pinned bytes myself: `Statement.lean` (the exact
  `∀ n : ℕ, 1 ≤ n → TOrbitDiverges n → odd ∧ full` implication),
  `OddPointExtraction.lean:15-25` (Tendsto divergence, odd-time subtype, real
  reciprocal), `:303-310` (`ℕ ≃ OddTOrbitTime n` — kills empty/finite-domain
  vacuity), `:425-449` (odd-point reindex), `Core/Maps.lean:34-35` (the exact
  L260 shortcut branches), `QualitativeTarget.lean:46-65` (GarciaTalFloor +
  iterate positivity — kills inverse-at-zero), `Proof.lean` (`Iff.rfl` bridge,
  `claim : L683.statement`) — every quoted rendering exists at its cited line
  and matches the report's table. (4) Fresh re-runs, printed output read now:
  the author digest check (nine `OK`, status 0,
  `tmp/audit/digest_check.out`); the destructive docket checker (every PASS,
  all four author-record findings restated, mutation self-test caught, status
  0, `tmp/audit/docket_check.out`); the Lean probe after an empty delimited
  pin diff (independent `Iff.rfl` transcription elaborates, exact claim
  types, standard trio `[propext, Classical.choice, Quot.sound]` on all four
  declarations, status 0, `tmp/audit/lean_probe.out`). (5) Report-killer hunt
  negative: no claimed-but-unexhibited attack (three of four legs re-run by
  me; the fourth, the pinned evidence aggregator, is corroborative
  evidence-scope control, not verdict-load-bearing); no decorative leg — the
  probe's `Iff.rfl` fails on any rendering change, the docket checker
  demonstrates its failing input live, the digest leg fails on any byte
  mutation, and each leg's failing input is named in report section (d).
- The execute record `tmp/execute/RECORD.md` carries the fresh `114.1` stamp;
  tracked/untracked changes are confined to this node's own surfaces; no
  tracked-label overstatement was found, so no correction extension is
  needed. No tier is asserted by this pass.
- **Fingerprint (recorded after all writes):** token
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the corpus surface outside the
  node tree and memory is untouched — the hash of empty input). Exact command
  run:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_l683_fidelity/.fractal/main.collatz.verify_l683_fidelity/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_l683_fidelity/.fractal/main.collatz.verify_l683_fidelity/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
