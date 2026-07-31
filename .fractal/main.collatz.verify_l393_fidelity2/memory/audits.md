---
name: audits
desc: The node's audit ledger — per-iteration AUDIT verdicts on the central product.
tags: []
sources: []
created: 2026-07-31T11:34:12Z
updated: 2026-07-31T11:34:12Z
---

# audits

## 97.1

Model stamp: Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
Timestamp: `2026-07-31T11:34:12Z` (`date -u`). Label: 97.1.

**Central product:** `REPORT.md` — the L393(a)+(b) transcription-fidelity
audit, overall verdict `transcription-defect` (five attack points
`transcription-faithful`; attack point 5 `transcription-defect` on two
false module digests in the Pin B staging README), with `RECORD.md`
pointing at the verdict section and the disjoint harness leg.

**Verdict: SURVIVED** — not refuted by this pass.

Reason, concrete: (1) the decisive digest defect was re-derived by this
seat's own route in `tmp/audit/` — `git show 5b452fa9…:…/<file> | shasum
-a 256` gives `1e4fa2492ca57fcc…6bab3787` (Definitions.lean) and
`91113b98802a056b…68981b` (FakeDiv.lean), while a fresh
`git archive d0582717…` Pin B extraction passes `shasum -a 256 -c
SHA256SUMS` and its README records `1e4fa2498422a6ad…87ba3787` (line 31)
and `91113b98577677af…1194981b` (line 49) — the mismatch is in the
checksum-authenticated bytes, not a harness parsing artifact. (2) The
reproduction leg re-ran at its exact stated command with identical
printed output and exit 0; the `--expect-stale-digests none` failing
input exited 1; this seat's own third-side mutation (README with both
digests corrected, expect none) flipped the leg to
`STAGING_ACCURACY=PASS` — the leg fails on both sides of the boundary,
so it is not decoration. (3) The independent axiom probe re-ran clean
(17/17 declarations, each exactly `[propext, Classical.choice,
Quot.sound]`, `AXIOM_PROBE=PASS`, exit 0) and its `--inject-fourth-axiom`
failing input exited 1. (4) The quoted `l393_exact_factorization` and
`l393_quantified_dip_cost_syracuse` types match the pinned source bytes;
this seat's own header enumeration reproduces 14 public definitions, 22
public theorems, 1 private helper, the 17-member roster, no
converse-shaped header, and zero claim-surface tokens. (5) The live
ledger rows (L325 proved/1, L393 proved/0/no pin, L315 proved/2) match
the report's (e). (6) Contract check: header block, (a)–(e), 16
checklist items item-by-item, Independence with the four isolation facts
as command output, verdict words spelled in full per point and overall —
no missing part.

Observation for the commissioner (not a defect in the product): both
false README digests share an 8-hex prefix AND a 4-hex suffix with the
true Pin A hashes (`1e4fa249…3787`, `91113b98…981b`). Two SHA-256 values
of different byte strings share that much structure with probability
~2^-48, so the recorded strings are almost certainly not digests of any
earlier real revision — a corrupted/spliced transcription at authoring,
rather than digests gone stale. The report's exhibited values, defect
coordinates, and primary repair shape (regenerate the two lines from the
frozen bytes, refresh SHA256SUMS, re-audit) are unaffected and remain
exactly right; only its secondary alternative ("repin to the bytes those
old hashes really identify") is likely vacuous, since such bytes likely
never existed.

Audit re-runs live under `tmp/audit/` (`axiom_probe_rerun.txt`,
`README_corrected.md`, fresh Pin B extraction under `pinb/`).

**Fingerprint (recorded after all writes):** audited-state token
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-stream hash: the
tracked project diff and untracked project files (memory wiki and node
tree excluded) are empty, i.e. the corpus surface is untouched and every
product lives under this node's own tree. Exact command text run:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_l393_fidelity2/.fractal/main.collatz.verify_l393_fidelity2/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_l393_fidelity2/.fractal/main.collatz.verify_l393_fidelity2/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

(`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_l393_fidelity2/.fractal/main.collatz.verify_l393_fidelity2` at run time.)
