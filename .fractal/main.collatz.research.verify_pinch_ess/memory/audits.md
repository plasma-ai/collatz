---
name: audits
desc: |
  The node's audit ledger: one entry per iteration, appended by the attached
  AUDIT seat, each opening with the auditing model stamp and closing with the
  audited-state fingerprint token.
tags: []
sources: []
created: 2026-07-30T09:03:11Z
updated: 2026-07-30T09:03:11Z
---

# audits

## Claude (Fable 5) — 2026-07-30T09:02:45Z — 41.1

- **Central product:** the two-lot verify report at `memory/report.md`
  (PINCH candidate verdict: refutation-failed; ESSCOUNT candidate verdict:
  refutation-failed; both conditional on L580 as the commissioned named
  condition), with the preserved disjoint harness under `memory/harness/`.
- **Verdict: SURVIVED** — not refuted by this pass.
- **Reason.** The report was checked clause by clause against the report
  contract in `wiki/nodes/verify.md`: all ten mandated skeleton headings
  present in order; (a)–(e) per claim with every checklist mode and named
  pattern filed (not-applicable as a verdict, never silence; the two
  pointed-elsewhere disciplines pointed, not restated); header block with
  vehicle, branch, pin, and rooted paths; independence section carrying the
  four isolation facts, the empty-subscription check, and the empty inbox;
  verdict words spelled in full; batch ordering stated (lots independent).
  The load-bearing legs were re-run fresh in `tmp/audit/` at the stated rerun
  commands: lot A printed 16/16 positive cutoff margins with positive
  propagated slopes, 5,242,722 reverse candidates, six modular survivors, the
  exact claimed six-hop list, five `q<=0` corners with zero solutions, the
  firing fabricated-seventh-hop mutation, and `LOT_A_REVERSE_CENSUS_PASS`;
  lot B printed 5,000 distinct chains at each W=1..4, symbolic ranks 3/5/7/9
  with injective recovery, the exact B_W exponents (B_1 exponent
  793437161472), both firing mutations, and `LOT_B_ESS_STRUCTURE_PASS`. Both
  fresh outputs are byte-identical to the preserved `results.json` files,
  whose SHA-256 values match the report. Report-killer hunt: the claimed
  attacks are exhibited (the `q>=1` size argument was re-derived
  independently at this seat and is sound; the BL96 object identity
  `v_2(3^d - 1/m) = v_2(m 3^d - 1)` for odd `m` is sound), and neither leg is
  decoration — code inspection confirmed every sentinel is unreachable past a
  raising guard (census-set mismatch in either direction, any `q<=0`
  solution, subsum vanishing, rank/homomorphism/recovery failure, and
  non-firing mutations all raise). Independent spot re-derivations agree: the
  16-cell inventory (8 diagonal + 8 cross), source anchors 1, 3, 15, 5, 23,
  35, their finite trajectories to 1, and LTE values. The (e) rows were
  re-read live at this seat: L29 tier 1, L328 tier 1, no stale mark (the
  ledger's two stale marks sit on L302/L303, unrelated); L580 tier 0, filed
  as the named condition in a dual reading, never graded. The report's two
  artifact findings verified true at the pin: the lot B evidence home is
  absent (`git ls-tree -r` prints only `_index.md`), and both cited primary
  PDFs exist at the pin with the recorded hashes.
- **Fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input
  hash: the claim-bearing corpus surface outside memory and the node tree is
  untouched — no tracked diff, no untracked project file). Exact command run:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_pinch_ess/.fractal/main.collatz.research.verify_pinch_ess/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_pinch_ess/.fractal/main.collatz.research.verify_pinch_ess/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
