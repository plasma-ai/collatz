---
name: audits
desc: The audit ledger — one entry per iteration, verdict-first, fingerprint last.
tags: []
sources: []
created: 2026-07-31T12:10:11Z
updated: 2026-07-31T12:10:11Z
---

# audits

## Claude (Fable 5) — 2026-07-31T12:09:43Z — 99.1

**Central product:** the verdict-bearing verification report
`report/_index.md` (with `report/attack_notes.md`, `harness/` incl. logs,
`RECORD.md` pointer) — nine per-component verdicts over the D1–D9 docket
pinned at `fefd0171547395d888c6c7c82e43a5f1462ac5a1`.

**Verdict: SURVIVED** — not refuted by this pass.

Grounds, each re-derived from artifacts or reproduced fresh in `tmp/audit/`:

- **Contract compliance:** all 48 mandated anchors present (`## Header
  block`, `## Independence`, 45 `## C<n> (a)–(e)`, `## Verdicts`); 16
  checklist items per (b) with explicit not-applicable verdicts; verdict
  words spelled in full; header block carries vehicle/branch/pin/rooted
  paths; Independence carries the four command-backed isolation facts,
  the subscription check, and inbox UUIDs (none). Dual L601 readings filed
  in C3(e) and C6(e) as the seed mandates. No tier asserted.
- **Fresh re-run of the load-bearing evidence:** `python3
  harness/run_all.py` → `PASS independent harness battery`, wrapper exit 0
  (`tmp/audit/run_all_fresh.log`), substantively identical to the preserved
  transcript (differences are wrapper annotation lines only). Author
  intrinsics driver re-run from archived bytes → exit 0 and prints
  `PASS N1_rung_A0_admissible_by_the_lead_s_own_definition` (the C7
  contradiction's driver half). All eight preserved author logs end
  `exit_code=0`.
- **C7 refuted-as-stated verified from frozen bytes:** intrinsics card §1
  Proposition asserts "(A,0) … is admissible" and frontmatter asserts the
  single-rung optimum "under the rung definition as filed", while the same
  component's ruling of record fixes the rung definition as carrying
  K_j ≥ 1 (under which (A,0) is not a rung). Statement-level internal
  contradiction; `FINDING N1_K0_excluded_by_ruling` reproduces fresh.
- **C6 refuted-as-stated verified from frozen bytes + live ledger:** the
  composition's in-statement conditionality names only the Proposition and
  the three renderings; L684–L689 are consumed as "kernel-checked" bridges
  (standing inheritance disclosed, not conditionalized). My own
  `git show main.collatz.port:math/lemmas.md` read: L601, L684, L685,
  L686, L687, L688, L689 all print tier 0 → (e) fails outright at current
  and post-L601-repair standing per the contract's tier-≥1 rule. The
  report files the dual reading and leaves classification to the chain.
- **No decoration legs:** every failing input named in `harness/README.md`
  fires as a printed NEGATIVE_CONTROL in the fresh run (constant anchor,
  minima-congruence z=2049, (5,0) admissibility, lossy-family seed 2, K=1
  target 13, seed 1/3, flipped bit / suppressed carry, convention
  equality, rung (10,1) above the height bound).
- **No claimed-but-unexhibited attack:** every (d) names a log; the
  claimed outputs (6,974 N2 edges with counterexample 2049; 12 CF blocks
  of width 665 with (T)/(S) exact; 2,046 periods; 200-bit positional
  decodes; four adversarial finite families) all appear in my fresh run.
- **C3 disclosure adequacy:** card lines 256–264 disclose the pd-free
  vacuity convention and state the witnesses decide H1 at recurring pd
  positions — matching the report's materiality probe and its
  refutation-failed verdict with dual (e) reading.

No tracked-file label corrections required: report text, RECORD.md, and
harness README match the evidence as re-run.

**Fingerprint (recorded after all writes):** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
— the empty-surface token: this node's products live under the node tree,
which the hash excludes by design, and the corpus surface (math/, wiki/,
helm/, lean/, tools/) is untouched. Exact command run from the worktree
root:

```bash
export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.verify_renderings/.fractal/main.collatz.port.verify_renderings"
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.verify_renderings/.fractal/main.collatz.port.verify_renderings/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.port.verify_renderings/.fractal/main.collatz.port.verify_renderings/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
