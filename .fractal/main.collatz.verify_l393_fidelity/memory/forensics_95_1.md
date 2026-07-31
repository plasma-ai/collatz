---
name: forensics_95_1
desc: Byte-preserved 95.1 isolation-stop forensics record for replacement-verifier seeding.
tags: []
sources: []
created: 2026-07-31T08:11:44Z
updated: 2026-07-31T08:11:44Z
---

# forensics_95_1

This page preserves the voided seat's 95.1 isolation-stop forensics so the root
deck can fence the process-listing leak path before seeding the replacement
verifier. The originals remain under `tmp/execute/prev/`, but `tmp/` is
Git-excluded; this memory page is the durable committed copy of the record and
small checksum output.

## Archived-file SHA256

```text
3b20f02d479c1b7d0912fee37f5ac0ff7ba10e7ff7aa42e68975b2592d7fc900  tmp/execute/prev/RECORD.md
38e294a2beb5e38b267daa2841a780ba4218f9b6c9760e0390a305f92677b799  tmp/execute/prev/lake_build.txt
a6da28619142dd9dbdb98aa1f0baa12c45e4130c6a5547cbb57021f57c2eadfa  tmp/execute/prev/staging_sha_output.txt
```

## Verbatim 95.1 execute record

```text
95.1

# Execute record

## Preflight and orientation

- Mathematical-instructions preflight: PASS. The active instructions contain
  the lead → route → door claim ladder and all seven required final-outcome
  labels (`Proved`, `Disproved`, `Conditional`, `Partial result`,
  `Computational evidence`, `Candidate proof`, `No verified progress`).
- Radio listing run before mission work:
  `fractal radio messages --channel=inbox --json`.
  Printed result: `0 unread (0 total; --all shows everything)` and `[]`.
  No message was opened.
- `config.json` read from the node seed. Printed cap: `max_cost: 150.0`;
  reserve: `15.0`; step timeout: `90m`; all spawn allowances: `0`.
- Binding corpus context read live in the seed-prescribed order, including
  `README.md`, the complete steward canon, and `wiki/nodes/verify.md`.
- `fractal plan list` printed exactly the current `95.1` plan:
  `.fractal/main.collatz.verify_l393_fidelity/plans/2026-07-31T07:46:24.736Z-95.1-l393_ab_transcription_audit.md`.
- No predecessor artifact existed under `tmp/execute/`, so there was nothing
  to archive under `tmp/execute/prev/`.

## Attack-list freeze

- Own attack list fixed before any claim-lot `audit.md` read:
  `.fractal/main.collatz.verify_l393_fidelity/tmp/attack_list.md`.
- At this point no `audit.md` in the frozen claim lot has been opened.
- Next action: re-run the isolation probes, then extract the staging record
  from its pinned commit and verify `SHA256SUMS` before reading its bodies.

## Isolation and staging checks

- PREPARE's recorded merge-base baseline is
  `5b452fa9fb5e61463189df82519fdd0ab2ec0603`. A fresh recheck printed:
  branch `main.collatz.verify_l393_fidelity`; HEAD and merge-base both equal
  the freeze pin; tracked status empty; no merge commits in
  `main.collatz..HEAD`; no `MERGE_HEAD`; both freeze and staging pins resolve.
  The parent tip had moved to `c2fe0ed70cf35fe6ee5b58885980164934cd0195`,
  but the merge-base remained the recorded freeze and no upstream bytes entered
  this branch.
- `fractal radio subs` printed only its CSV header, confirming the subscription
  table remained empty.
- The staging record was extracted from committed bytes with:
  `git archive d058271760b9f342a0d1643258633452f47d7818 .fractal/main.collatz.kernel/staged/l393 | tar -x -C .fractal/main.collatz.verify_l393_fidelity/tmp/staged_l393 --strip-components=4`.
- The first content check on that extracted surface was:
  `cd .fractal/main.collatz.verify_l393_fidelity/tmp/staged_l393 && shasum -a 256 -c SHA256SUMS`.
  Printed output, preserved at `tmp/execute/staging_sha_output.txt`:
  `README.md: OK` and `l393_ab_correspondence.md: OK`.
  Neither staged body was opened.
- An early Lean availability probe ran
  `lake env lean --version` from `lean/`; because `.lake` was absent it began
  cloning the pinned mathlib dependency and returned before `lake build` or
  `lake exe audit --check` ran. No Lean-source bytes changed.

## ISOLATION STOP — verdict void

- While diagnosing the incomplete Lean probe, the command
  `ps -axo pid,etime,command | grep -E '[l]ake|[l]ean|[g]it clone.*mathlib'`
  printed full process command lines from sibling node sessions. Those command
  lines included sibling `.fractal` seed/prompt surfaces, including
  `main.collatz.g0.scout2` and `main.collatz.verify_repair_regrade`.
- This is exactly the mission's fail-loud condition: “Sibling or author
  verifier surfaces printed into your context void the verdict.” The
  contamination occurred after the own attack list and staging checksum were
  fixed, but before either staging body, the L393 claim page, the L393 ledger
  row, any fragment declaration, or any claim-lot `audit.md` was read.
- No transcription-fidelity adjudication follows. No `REPORT.md`, verdict,
  harness conclusion, tier statement, row move, or grant is filed from this
  contaminated vehicle.
- Commissioner notification command:
  `fractal radio send '<forensic summary>' --parent --subject='ISOLATION STOP: sibling surfaces printed during process check' --priority=8`.
  Printed message UUID: `B79E9B2D`; destination resolved to
  `main.collatz`'s `inbox`.

## Delivered versus open

- Delivered: exact contamination forensics, frozen attack list, clean
  pre-contamination isolation recheck, and successful staged checksum output.
- Open: the entire substantive L393(a)+(b) transcription audit. It requires a
  replacement fresh-context vehicle. Continuing here would violate the
  commission and produce a void verdict.
```

## Verbatim staging checksum output

```text
README.md: OK
l393_ab_correspondence.md: OK
```

The approximately 30 KB Lean build log, `tmp/execute/prev/lake_build.txt`,
remains on disk only at that archived path. Its bytes are covered by the SHA256
recorded above.
