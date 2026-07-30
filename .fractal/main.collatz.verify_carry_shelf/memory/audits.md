---
name: audits
desc: The audit ledger — one entry per iteration, appended by the attached AUDIT seat the moment its verdict lands.
tags: []
sources: []
created: 2026-07-30T09:39:49Z
updated: 2026-07-30T09:39:49Z
---

# audits

## 42.1

**Model:** Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
**Timestamp:** 2026-07-30T09:39:49Z (`date -u`).
**Label:** 42.1.
**Central product:** the verdict-bearing two-lot report
(`REPORT.md` sections `Lot 1 — reset_toll_ceiling` and
`Lot 2 — even_bank_ledger_cap`, with `RECORD.md`, `harness/lot1/verify_lot1.py`,
`harness/lot2/verify_lot2.py`) filed by the detached EXECUTE seat.

**Verdict: SURVIVED** — not refuted by this pass.

Reason, from artifacts re-derived fresh under `tmp/audit/`:

- **Contract, clause by clause (`wiki/nodes/verify.md`):** header block names
  vehicle, branch, pin `c94a7329...`, and every rooted path read; the
  report-level Independence section carries all four PREPARE isolation facts
  as command output plus the inbox log and subscription check; both lots carry
  (a)–(e) plus per-lot Independence in the exact skeleton; (b) files all 8
  canonical modes and all 8 named patterns item by item with not-applicable
  as explicit verdicts; (c) re-derives the named weakest steps (Lot 1's
  tie-INCLUSIVE L577(C) check under its own heading; Lot 2's adaptive-band
  induction walked line by line, both sides, base case, exact certificates);
  (d) exhibits the attacks with exact rerun commands beside printed output;
  (e) reads the live parent ledger (head `91c1fca6...`, blob `1c8ff2c6...`)
  and files the seed-required dual reading on the tier-0 g1 rows; both
  verdict words are spelled in full. No missing part; not void.
- **Load-bearing evidence re-run fresh (audit scratch, exact stated
  commands `ulimit -t 600; python3 harness/lot{1,2}/verify_lot{1,2}.py`):**
  both legs completed and their printed outputs match the report's quoted
  blocks byte-for-byte (mechanical comparison printed `lot1 match: True`,
  `lot2 match: True`; captures `tmp/audit/lot1_rerun.txt`,
  `tmp/audit/lot2_rerun.txt`).
- **The Lot 2 refutation is exhibited, not asserted:** the frozen bytes at
  the cited location (`git show c94a7329...:.../even_bank_ledger_cap/_index.md`,
  lines 244–251) carry the unqualified sentence "the greedy word … tracking
  `2 log_2(j+2)` within one …" under the page frame `D_0=E_0=0` hence
  `R_0=0`, where `|R_0 − 2 log_2 2| = 2`, not `< 1`. The harness leg encodes
  the band log-free in exact integers (`2·n3 > n2(j+2)^2` and
  `n3 < 2·n2(j+2)^2` ⟺ `|R_j − 2log_2(j+2)| < 1`, verified by hand at this
  seat) and pins entry at `j=66` / last bad index `65` with a `require` that
  fails under the all-index reading — a genuine failing input, not a
  tautology.
- **Tautology hunt over verdict-carrying legs:** Lot 1's tie leg exhausts
  13,968 integer boxes asserting every toll conclusion under reset-priority
  tie assignment (would fail on any box violating them); the three Lot 1
  mutations verify their named failing inputs `(1,1,5)`, `(1,0,4/3)`,
  seed `4` by exact arithmetic; Lot 2's certificates re-checked by hand
  (125<128, 531441>524288, 16<18, 81<192). No leg passes independent of the
  claims.
- **Report hash integrity:** the frozen page SHA-256 hashes quoted in the
  report reproduce exactly from the pinned bytes (`858dd73b…` for Lot 1,
  `daff2559…` for Lot 2).
- **Surfaces:** `git status` shows nothing tracked touched outside the node
  directory; `RECORD.md` points at both sections and legs and queues Lots
  3–5 by name; the work record carries the current `42.1` stamp.

No label correction required: no tracked text overstates what the evidence
supports (the report promotes nothing and states the dependency holds
explicitly).

**Fingerprint (last write):**

```text
$ cd "$(git rev-parse --show-toplevel)" &&
  NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_carry_shelf/.fractal/main.collatz.verify_carry_shelf;
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_carry_shelf/.fractal/main.collatz.verify_carry_shelf/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_carry_shelf/.fractal/main.collatz.verify_carry_shelf/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
e69de29bb2d1d6434b8b29ae775ad8c2e48c5391
```

The token is the empty-input hash: the claim-bearing corpus surface (tracked
diff plus untracked files, memory wiki and node tree excluded) is empty — the
report and harness live entirely under this node's own tree, outside the hash
by the verify profile's rule.
