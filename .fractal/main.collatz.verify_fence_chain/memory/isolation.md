---
name: isolation
desc: PREPARE isolation ledger — blind checks recorded per iteration, first recorded 84.1.
tags: []
sources: []
created: 2026-07-31T05:00:00Z
updated: 2026-07-31T05:00:00Z
---

# isolation

Blind/isolation record for `main.collatz.verify_fence_chain` (verify steward,
docket #5: schedule family + positional fence). All values read from command
output, never recollection.

## Invariants (fixed at first iteration, 84.1)

- **Merge-base (must never move):** `git merge-base HEAD main.collatz` =
  `e6870cdc2986eeecde8f1314de3e7c2674313b85`
- **Mission freeze pin:** `e6870cdc` → full hash
  `e6870cdc2986eeecde8f1314de3e7c2674313b85` (branch `main.collatz`,
  "docket #4 intake + FROZEN corrections, SPI dead-route filings (fence
  FHI/dictionary sharpening + signed_presentation_inequality dead lead),
  display-gate repairs (1.16 REVIEW)"). All artifact reads via
  `git show e6870cdc:<path>`.
- **PREPARE-template secondary pin:** `363fde285d4b853069cfe1c820ea5d7b50278498`
  ("reconcile math index link rows after child merges (1.13 PREPARE)",
  2026-07-30 10:21 -0600) — resolves (`git cat-file -e` exit 0), and is an
  ancestor of the mission freeze. DISCREPANCY NOTED: the mission section
  explicitly pins `e6870cdc` and instructs `git show e6870cdc:<path>`; the
  freeze commit carries the docket-relevant FROZEN corrections (fence
  FHI/dictionary sharpening, corrected RESIDUAL block). The mission pin
  governs; both hashes recorded and both resolve.

## Iteration 84.1 PREPARE results (2026-07-30, first iteration)

1. **Committed-clean / no merge:** `git status` → only untracked
   `.fractal/main.collatz.verify_fence_chain/` (this node's own directory);
   no uncommitted tracked edits; `git rev-parse -q --verify MERGE_HEAD`
   exit 1 (absent); `git log --merges main.collatz..HEAD` printed nothing.
   PASS.
2. **Base unmoved:** first iteration — recorded above
   (`e6870cdc2986eeecde8f1314de3e7c2674313b85`). PASS (baseline).
3. **Seed pins intact:**
   `git cat-file -e 363fde285d4b853069cfe1c820ea5d7b50278498` → exit 0;
   `git archive e6870cdc2986eeecde8f1314de3e7c2674313b85 <lot-2 path>` →
   listed the lead's files, exit 0. Artifact reads are from committed bytes
   only. PASS.
4. **Subscription table EMPTY:** `fractal radio subs` → header only, zero
   rows; nothing auto-wired, nothing to unsubscribe. PASS.

**Inbox seal:** `fractal radio messages` → 0 unread (0 total). No arrivals
to log by UUID. Seal holds.

**Seed integrity:** `grep -rn '{{' .fractal/main.collatz.verify_fence_chain/steps/`
printed nothing (exit 1). No unfilled slots.

**Budget read-back from `config.json`:** max_cost 250.0, max_iter_cost 60.0,
reserve_budget 25.0, step_timeout 90m, blind true, max_children 0.

## Iteration 84.2 PREPARE results

1. **Committed-clean / no merge:** initial `git status --short` printed only
   the current node-local 84.2 plan; `MERGE_HEAD absent`; the merge-commit
   query above the base printed nothing. PASS.
2. **Base unmoved:** `git merge-base HEAD main.collatz` printed
   `e6870cdc2986eeecde8f1314de3e7c2674313b85`, equal to the first-iteration
   baseline. PASS.
3. **Mission pin/archive:** `git rev-parse e6870cdc` printed the same full
   hash. The scoped archive listed the schedule-family page and
   `family_certificate.py`, the positional-fence page, the named firing and
   cylinder dependencies, and pinned `math/lemmas.md`. All frozen reads came
   from that pin. PASS.
4. **Subscription table empty:** `fractal radio subs` printed its header and
   no rows. PASS.

**Inbox seal:** the mandated radio-first check printed zero unread messages.
The one historical message was the already-disclosed procedural pin
resolution from the commissioner; it carried no author proof, sibling
verdict, or attack narrative.

**Live-ledger read:** the read-only parent was
`5b452fa9fb5e61463189df82519fdd0ab2ec0603`. No merge followed.
