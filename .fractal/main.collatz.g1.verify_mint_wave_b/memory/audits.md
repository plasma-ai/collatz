---
name: audits
desc: The audit ledger, one verdict entry per iteration's central product.
tags: []
sources: []
created: 2026-07-30T03:53:04Z
updated: 2026-07-30T03:53:04Z
---

# audits

## Fable 5 (claude-fable-5) — 2026-07-30T03:53:04Z — 37.1

**Central product:** the DRAFT verdict-bearing report `memory/report.md`
(infrastructure + L594 sections), with the preserved harness `harness/` and
the two finding radios (UUIDs `D9FC74A6`, `469272FB`).

**Verdict: REFUTED** — one overstated label; everything beneath it survived.

Concrete reason: the draft's `## L594 Verdict` word `refuted-as-stated`
(and the `(d)` opener "The strongest attack succeeded under the report
contract") overstates what the exhibited evidence supports. The decisive
ground cited is clause (e) against L579's live tier cell `0` — but that is
the unmoved freeze state the commissioning terms themselves disclose
(NODE.md's foundations block lists L577/L578/L579/L580/L591 at tier 0 as of
the freeze, prescribes re-reading at filing time with the dual reading
filed for the commissioner to classify, and models exactly this treatment
for L591's outside-docket citation; the pinned card's standing section
names this steward's pass as the commissioned outside audit of a disclosed
tier-0 chain). `refuted-as-stated` is defined as "the pinned statement
fell" — the report's own (c)/(d) verify R-1 as proved outright and R-2 as a
sound composition conditional on L579(iv), with the strongest
counterattacks failed. A warrant-state observation routed by the seed to
dual reading is not a fall of the pinned statement. The secondary ground
(the consequence-sentence scope finding) is a real, exhibited, contestable
finding — the card's own colon clause supplies the narrow operational
reading the report concedes is entailed — and cannot alone carry a
refutation verdict.

What survived my attacks, re-run fresh in `tmp/audit/` and judged by
printed output produced this pass: the gap-1 coprimality leg (GREEN;
injected pair `(3,3)` goes RED, exit 1); the reverse-witness leg (GREEN at
all seven depths; `--target-shift 1` goes RED, exit 1); the structurally
disjoint direct-anchor census (GREEN — all pinned full-corpus counts
reproduced, 100,554 seeds, 2.25s; `--expect-anchor-hops 1888644` goes RED,
exit 1). Fresh ledger reads confirm the report's (e) facts: L379 proved
tier 1, L579 proved tier 0. Heading precheck: exactly the 21 mandated
second-level headings. Memory pages carry no iteration numbers. Disclosure
handling of the 16,632/152,980 wild-subcorpus figure is honest (audited as
a disclosure, not reproduced). Disjointness of the census route is named
concretely and is real (author: pointwise orbit lists + suffix maxima +
time-index scan; verifier: direct anchor jumps with single-shot power-of-2
stripping). The corpus surface is untouched; the inbox seal held; the
subscription table is empty; the L577 tripwire is not triggered.

For the next PLAN: the two outbound radios carry the uncalibrated
"(e) fails outright / independently decisive" framing; a short calibrating
line to the commissioning parent (dual reading filed, commissioner
classifies) belongs in the next outbound update. The filing-pass verdict
word for L594 remains to be chosen at filing time against the
then-current ledger and the commissioner's classification order.

**Correction extension (REFUTED label corrected in tracked files):**
`memory/report.md` — `## L594 Verdict` rewritten to the dual-reading form
(mathematics: refutation attacks failed conditional on L579(iv); warrant
state: (e) fails under a strict standalone reading of the current tier-0
cell, filed dual per the commissioning terms for the commissioner to
classify at filing; scope finding filed as a finding); `## L594 (d)` opener
recalibrated from "succeeded under the report contract" to the
warrant-state-finding form. No other text touched; the findings themselves,
the checklist verdicts, and all factual counts stand as written.

**Fingerprint (last addendum, after all writes):** audited-state token
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-blob hash — the
claim-bearing corpus surface carries no tracked diff and no untracked file
outside the excluded node tree and memory wiki). Exact command run:

```bash
NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_wave_b/.fractal/main.collatz.g1.verify_mint_wave_b"; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_wave_b/.fractal/main.collatz.g1.verify_mint_wave_b/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_mint_wave_b/.fractal/main.collatz.g1.verify_mint_wave_b/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
