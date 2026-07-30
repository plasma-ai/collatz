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

## 42.2

**Model:** Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
**Timestamp:** 2026-07-30T10:50:50Z (`date -u`).
**Label:** 42.2.
**Central product:** the verdict-bearing three-lot report extension
(`REPORT.md` sections `Lot 3 — cofinal_clearance_inventory_fence`,
`Lot 4 — near_critical_sparse_selection_fence`,
`Lot 5 — aggregate_clearance_is_ledger_visible`, with the updated
`RECORD.md` and `harness/lot{3,4,5}/verify_lot{3,4,5}.py`) filed by the
detached EXECUTE seat, closing the five-lot docket.

**Verdict: SURVIVED** — not refuted by this pass.

Reason, from artifacts re-derived fresh under `tmp/audit/`:

- **Contract, clause by clause (`wiki/nodes/verify.md`):** all three new lot
  sections carry (a)–(e) plus Independence in the exact skeleton; (b) files
  all 8 canonical modes and all 8 named patterns item by item (16 items
  counted in each lot, not-applicable filed as verdicts, defects filed where
  found); (c) re-derives the docket-named weakest steps (Lot 3's global-score
  dominance and Q=0 boundary; Lot 4's clearance/pd set, the `aΔ ≥ 41/20`
  reachability reduction, the growth invariant re-derived to exactly
  `3^220 > 2^341` at `Δ_n = 7`, and both `Δ_0 ∈ {3,4}` mutations to exact
  false certificates `3^60 ≥ 2^101` / `3^100 ≥ 2^161`; Lot 5's identity,
  completion, and window steps); (d) exhibits every attack with the exact
  rerun command beside printed output; (e) reads the live parent ledger; all
  three verdict words are spelled in full; the report-level Independence
  section carries the iteration-42.2 isolation refresh; `RECORD.md` points at
  all five sections and legs with no unadjudicated remainder. No missing
  part; not void.
- **Load-bearing evidence re-run fresh (audit scratch, exact stated commands
  `ulimit -t 600; python3 harness/lot{3,4,5}/verify_lot{3,4,5}.py`):** all
  three legs completed and their printed outputs match the report's quoted
  blocks byte-for-byte (mechanical comparison printed `lot3 match: True`,
  `lot4 match: True`, `lot5 match: True`; captures
  `tmp/audit/lot{3,4,5}_rerun.txt`).
- **The Lot 4 refutation is exhibited, not asserted:** the frozen bytes at
  the cited location (lines 132–137 of the pinned page) carry the sentence
  "the selected density vanishes exactly when `G_n + L_n → ∞`"; the harness
  builds the countermodel `G_n=0, L_(2k)=1, L_(2k+1)=2k+2, Δ_0=3` with its
  own suffix-max ledger machinery and `require`-gates every structural fact
  (pd exactly at the deep anchors, anchor count `M²+4M`, density `2/(M+4)`,
  `L_(2k)=1` for all k) before printing the refutation — density tends to
  zero while `G_n+L_n` does not tend to infinity, a genuine failing input for
  the page's iff, with the Cesàro repair named.
- **The Lot 5 refutation is exhibited, not asserted — all four defects
  verified against frozen bytes at this seat:** (1) the page's
  `(= 0.29047…)` display is false — I re-derived the bracketing certificates
  independently (`3^21369 > 2^33869` and `3^170951 < 2^270951` both re-run
  as exact big-integer comparisons, and the Fraction algebra mapping them to
  `0.29048 < 2−1/(log₂3−1) < 0.29049` re-checked exactly); (2) the two
  H1-scoped `L578(e)` labels sit at exactly frozen `evidence/main.py` lines
  17 and 297; (3) the advertised 20,200-seed / 105,792-chain /
  433,757-window second implementation exists nowhere at the pin (my own
  `git grep` sweep over the pinned `math/spine_potential/` tree returned
  only the Lot 5 page itself and an unrelated L526 stdout dump; the
  `repetition_length_rigidity` evidence tree contains no such driver);
  (4) frozen line 157 literally claims to close "any non-pointwise clearance
  budget" derivable from the ledger alone, while the family itself satisfies
  the ledger-derivable non-pointwise law `ΣQ_i ≤ 4N` — the literal-scope
  defect is real and the qualifier repair is the right shape.
- **Tautology hunt over verdict-carrying legs:** Lot 3's leg carries 36
  `require` gates plus scan-cap raises and names its mutation inputs
  (`P(1,2)`, `Z(1,2)`, the 20-block density floor, alternating slope
  targets); Lot 4's and Lot 5's legs are `require`/`need`-gated with named
  failure tags throughout, and Lot 5's frozen-surface checks are anchored to
  pinned bytes via `git show`/`git ls-tree` at the pin (each would fail if
  the frozen text differed). No leg passes independent of the claims.
- **Report hash integrity:** all eleven quoted SHA-256 hashes (three pages,
  six evidence files, two committed logs) reproduce exactly from the pinned
  bytes.
- **(e) live-ledger fidelity:** my own `git rev-parse` reads give parent head
  `91c1fca6f2386723ecd7151886b2c49aaa4deac2` and ledger blob
  `1c8ff2c6ceefc1c8c4ca6110e450f1d65beb9051`, matching the report; live
  tiers re-read at this seat (L577/L578/L579/L580/L393 tier 0,
  L379/L325/L683/L11/L35 tier 1, L428/L527 open) match every (e) row.
- **Disclosure handled honestly:** the accidental worktree context query is
  disclosed in Lot 5's Independence with a blob-id MATCH audit against the
  pin for all seven touched files; all adjudicative reads used pinned bytes.
- **Surfaces:** `git status` shows nothing tracked touched outside the node
  directory; the work record carries the current `42.2` stamp.

No label correction required: no tracked text overstates what the evidence
supports (the report promotes nothing, states the tier-0 holds explicitly,
and each refuted lot's surviving fragments are named as survivals, not
promoted).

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
report extension and the three new harness legs live entirely under this
node's own tree, outside the hash by the verify profile's rule.
