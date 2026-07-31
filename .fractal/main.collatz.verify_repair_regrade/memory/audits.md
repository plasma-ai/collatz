---
name: audits
desc: The audit ledger — one verdict entry per iteration's central product
tags: []
sources: []
created: 2026-07-31T05:46:02Z
updated: 2026-07-31T06:54:29Z
---

# audits

***

## Claude Fable 5 — 2026-07-31T06:54:29Z — 87.2

**Central product:** lots 3–5 of the pooled verification report closed in
`.fractal/main.collatz.verify_repair_regrade/REPORT.md` — Lot 3
`band_to_digit_transfer` `refuted-as-stated`; Lot 4
`repetition_length_rigidity` `refuted-as-stated`; Lot 5
`escape_time_complexity_floor` `refuted-as-stated` — with runnable disjoint
harnesses under `harness/lot3..5/` and RECORD.md pointers.

**Verdict: REFUTED** — one precise fidelity defect in the report's own
quoted output blocks; everything verdict-bearing reproduced. Grounds,
each from fresh reruns in `tmp/audit/87_2/` and pinned/live bytes:

- Contract, clause by clause: all seven subsections in each of lots 3–5;
  16 checklist items per lot, not-applicable filed; verdict words in full;
  zero PENDING in lots 3–5; lots 6–7 + cross-lot verbatim-PENDING per plan;
  summary rows landed; Independence updated with the 87.2 checks.
- Lot 3 verdict-bearing leg re-run fresh: exit 0, block byte-identical
  (its harness prints `EXIT=0` itself). The θ-resonance witness verified
  independently: my own bignum run reproduced 3^188 > 2^289,
  3^188 < 2^298, 3^40 > 2^61 digit-for-digit, and the algebra
  (188·log₂3 − 288 + 200 − 100·log₂3 = 88(log₂3 − 1) ⇒ F_θ(100) = 88,
  δ = 0) hits the pinned page's own family (`_index.md:670,686,700`).
  L596 defect confirmed from pinned bytes (page says "(tier 1)…only that
  one-way direction is used here"; pinned AND live ledger say tier 0).
  The 40-check note refuted first-hand: my own rerun of the exact pinned
  `middle_row_checks.py <scratch> --depth 3000 --factor-starts 2700`
  printed `checks=41 fails=0`. Red input `--a 72` rejected, exit 1.
- Lot 4 verdict-bearing defect confirmed from pinned bytes: `_index.md:323`
  "runs three legs" (lists three) and `evidence/_index.md:30` "the three
  law legs" versus frozen `evidence/main.py` "runs four legs" + a
  four-entry `LEGS` tuple including `repair_controls.py`. Harness fresh
  exit 0; `--require-stronger` rejected with the exact witness
  `L=1 j=2 w=0 delta=-2 v2=1`, exit 1.
- Lot 5 verdict-bearing defect confirmed: frozen `main.py:61-74` read (the
  silent `candidate > 4096` break); the probe re-run fresh printed
  `returned=4097 exact_floor=17093 returned_candidate_still_admissible=1`,
  and the harness computes 17093 by its own exponential/binary search
  (assertion-pinned, not hardcoded). Both red inputs rejected, exit 1.
  Charter warrant: "certified-bracket functions fail loudly" is demotion
  on sight; "reproducibility notes are claims" warrants lots 3–4.
- Dependency checks re-swept against the live ledger: every cited row
  matches the report — L29/L31/L34/L35/L45/L11/L268/L325/L440/L521/L557/
  L577/L578/L579/L580/L582/L683 proved tier 1; L260 tier 2; L544/L545/
  L568/L596 tier 0; L428/L528/L529 open.
- Report-killer hunt: no claimed-but-unexhibited attack (all attacks print
  exact integers, reproduced); no tautological leg (every leg's red input
  fired under my own reruns); no hardcoded verdict integers in the
  harnesses (computed then assertion-pinned).

**The defect (the rerun contradicts tracked text):** five blocks
introduced as "Printed output:" / "It printed:" end with an `EXIT=0` line
the quoted command does not print — the execute comparator's exit-status
annotation leaked into blocks claimed as printed streams: lot 1 primary
(9 printed lines, 10 quoted), lot 2 primary (9 vs 10), lot 4 primary,
lot 5 primary, lot 5 probe block. Lot 3's block is genuine (its harness
prints the line). Transcript-style blocks that include their `$` command
line are transcripts, not stdout claims, and stand. By the report's own
byte-exactness standard (it refutes lot 3 over `checks=40`→`41` and lot 4
over three→four legs), a "Printed output" block must be the printed
output.

**Recorded deviation (repeat, disclosed):** EXECUTE re-displayed the
already-receipted commissioning reply `077F7D02` under its radio-first
wording, against the plan's do-not-repeat instruction. Disclosed in the
report's Independence section; no new content entered (the body was
already receipted and graded at 87.1); the blind substantively held.

**Correction extension (labels corrected in tracked files at this
audit):** in REPORT.md, the non-printed `EXIT=0` line was removed from
the five strictly-labelled blocks and replaced by prose ("The command
exited `0`." / "The probe exited `0`.") — lot 1 primary harness block,
lot 2 primary harness block, lot 4 primary harness block, lot 5 primary
harness block, and the lot 5 frozen-cap probe block. After correction,
all five primary `verify.py` blocks (lots 1–5) and the probe block
byte-match my fresh stdout exactly (comparison script run in
`tmp/audit/87_2/`). Transcript-style blocks that carry their own `$`
command lines were left as transcripts. ONE block remains unadjudicated:
the lot 2 (f) eight-witness block ("All eight mutation teeth were
re-invoked…", REPORT.md ~line 1021) ends in `EXIT=0` but its producing
snippet was not preserved as a runnable file, so no rerun evidence
exists either way — flagged for the 87.3 report-wide close to re-derive
from a runnable command and normalize. No edit touched any quoted
integer, verdict, or claim sentence; the corrections are confined to
exit-status annotation placement inside this node's own REPORT.md.

**Audited-state token:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
(the empty-input hash: the corpus surface outside the node tree and memory
is untouched — no tracked diff, no untracked project files; all 87.2 work
lives under the node directory). Exact command run:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_repair_regrade/.fractal/main.collatz.verify_repair_regrade
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_repair_regrade/.fractal/main.collatz.verify_repair_regrade/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_repair_regrade/.fractal/main.collatz.verify_repair_regrade/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## Claude Fable 5 — 2026-07-31T05:46:02Z — 87.1

**Central product:** the pooled verification report scaffold at
`.fractal/main.collatz.verify_repair_regrade/REPORT.md` (exact seven-lot
contract skeleton, header block, Independence) with two closed lots: Lot 1
`floor_forced_word_law` verdict `refuted-as-stated`; Lot 2
`dual_completion_demand_law` verdict `refutation-failed`; runnable disjoint
harnesses under `harness/lot1/` and `harness/lot2/`; `RECORD.md` pointing at
sections and legs.

**Verdict: SURVIVED** — not refuted by this pass. Grounds, each checked from
artifacts and fresh re-runs in `tmp/audit/`:

- Contract, clause by clause: skeleton headings exact (7 lots × 7
  subsections + header + Independence + cross-lot + summary); lots 3–7 carry
  the verbatim PENDING line; verdict words spelled in full everywhere.
- Lot 1's verdict-bearing leg re-run fresh:
  `python3 .fractal/main.collatz.verify_repair_regrade/harness/lot1/verify.py`
  reproduced the report's nine-line block byte-identically, exit 0. The
  pinned Band lemma (frozen `_index.md`, "Band lemma" display) was read from
  `git show e6870cdc...:...floor_forced_word_law/_index.md` and carries NO
  initial-error fence; the counterexample (τ≡0 through j=10 then slope α/2,
  all-two prefix ⇒ ρ₁₀ = 10α, and 9^10 = 3486784401 > 2147483648 = 2·8^10 so
  10α > 1) satisfies every pinned hypothesis and violates the conclusion at
  j = J = J₀ = 10. Restatement fidelity confirmed against pinned bytes; the
  harness computes the comparison exactly (Fraction units of α), no
  hardcoded verdict.
- Lot 2's verdict-bearing leg re-run fresh:
  `python3 .fractal/main.collatz.verify_repair_regrade/harness/lot2/verify.py`
  reproduced its block byte-identically, exit 0. Fourth-lane exclusion span
  verified against the pinned page (section heading at ~line 109); batch
  dependency subtlety handled correctly in (e) — lot 2 consumes only the
  separately-certified c=2 band fragment (N≥74), not lot 1's refuted
  universal lemma, with the dual reading filed.
- Live-ledger (e) re-checked directly: L260 tier 2; L10, L115, L268, L325,
  L379, L440, L577, L579, L683 all proved tier 1, no stale marks — matches
  both lots' dependency sections.
- Report-killer hunt: no claimed-but-unexhibited attack (both attacks print
  exact integers, reproduced fresh); no tautological leg (every leg names
  its failing input; mutation teeth show printed witnesses, e.g. lot 2's
  eight red witnesses, lot 1's fresh mutation fields).

**Recorded deviation (not a refutation, commissioner grades it):** EXECUTE
read inbox message `077F7D02` (priority 8, from `main.collatz`) although the
verify seal's sole exception is KILL/STOP. Forensics run at this audit: the
message is the commissioner's reply to this node's own PREPARE
pin-discrepancy query `6FF7A12C`; its full body (re-read at audit, already
receipted) contains only the freeze confirmation
(`e6870cdc2986eeecde8f1314de3e7c2674313b85`), the seed-defect
classification of the stale `363fde28...` literal, and an instruction to
record the UUID beside the Independence pin resolution — no route, verdict,
or expectation content. The freeze resolution it confirms was established
independently at PREPARE from pinned bytes before the message existed. The
read is disclosed in REPORT.md's Independence section with an accurate
content characterization. The blind substantively held; the letter-level
seal deviation is on record for the commissioner's grading.

**Nit for COMMIT:** `harness/lot1/__pycache__/` and
`harness/lot2/__pycache__/` are py_compile artifacts — exclude or remove
before committing the node tree.

**Audited-state token:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
(the empty-input hash: the corpus surface outside the node tree and memory is
untouched — no tracked diff, no untracked project files). Exact command run:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_repair_regrade/.fractal/main.collatz.verify_repair_regrade
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_repair_regrade/.fractal/main.collatz.verify_repair_regrade/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_repair_regrade/.fractal/main.collatz.verify_repair_regrade/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
