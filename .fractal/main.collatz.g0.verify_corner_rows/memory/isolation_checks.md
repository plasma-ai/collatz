---
name: isolation_checks
desc: PREPARE isolation-check record per iteration — feeds the report's independence section.
tags: []
sources: []
created: 2026-07-29T18:00:00Z
updated: 2026-07-29T18:00:00Z
---

# isolation_checks

Per-iteration isolation record, each fact read from command output. The
report's independence section is assembled from these rows.

## Iteration 12.1 (first iteration)

- **Committed-clean / no merge residue**: `git status` — "nothing to
  commit, working tree clean"; no `.git/MERGE_HEAD`;
  `git log --merges main.collatz.g0..HEAD` printed nothing.
- **Merge-base (first-iteration record, compare literal hash every later
  iteration)**: `git merge-base HEAD main.collatz.g0` =
  `92e35f094817736fc7c8477bb1625e92b324b4b0` — identical to the seed pin.
- **Pin resolves**: `git cat-file -e 92e35f094817736fc7c8477bb1625e92b324b4b0`
  exit 0. Artifact reads go through `git archive 92e35f09...` into
  scratch (extraction to be performed at EXECUTE; recorded there).
- **Subscription table**: first `fractal radio subs` listing showed two
  auto-wired rows (sub 45: main.collatz.g0/outbox, sub 46:
  main.collatz.g0/public, both created 2026-07-29T17:02:18Z). Every
  subsequent listing printed an empty table, and an explicit
  `fractal radio unsub --node=main.collatz.g0` removed 0 subscriptions
  — table EMPTY at check time. No `feed` listing and no `read` was ever
  issued, so no message was consumed through them.
- **Inbox**: `fractal radio messages` — 0 unread, 0 total. No arrival
  UUIDs to log. No KILL/STOP. Seal intact.
- **Seed integrity**: `grep -rn '{{' .fractal/<node>/steps/` printed
  nothing (exit 1) — no unfilled commissioning slots.

- **Fail-loud drift before artifact work**:
  a fresh `git merge-base HEAD main.collatz.g0` returned
  `6b82e35420571a4c8d0253e04c83dffd267b504e`, not the recorded
  `92e35f094817736fc7c8477bb1625e92b324b4b0`. Fresh ref output showed
  `HEAD=6b82e35420571a4c8d0253e04c83dffd267b504e` and parent
  `406528d3d5afdfdc1c49ca04dfdfd316c2f9bd31`; the graph showed the
  parent had merged this verifier's init commit. Under the verify profile,
  literal merge-base movement is an isolation breach even though this branch
  itself did not merge upstream. No artifact was extracted or judged. The
  commissioning parent was notified at priority 9 (radio UUID `3CF97CBA`);
  reset versus replacement remains commissioner-owned.

## Adjudication and re-based baseline (standing seed term applied)

- The seed now carries a standing Pre-adjudication term (NODE.md, edited
  2026-07-29T17:22:28Z, after the breach radio): a moved merge-base whose
  cause probes show ONLY the parent's outward merge of this node's own
  commits, with every blind check green, is recorded and PROCEEDED
  THROUGH. Fresh AUDIT-seat probes matched that class exactly: parent
  commit `0934113` merged only this node's init commit `6b82e354...`; zero
  merge commits on this branch; HEAD unmoved; pin
  `92e35f094817736fc7c8477bb1625e92b324b4b0` resolves; no foreign bytes.
- **Re-based merge-base baseline for all later PREPARE comparisons**:
  `6b82e35420571a4c8d0253e04c83dffd267b504e` (cause: parent outward merge
  of this node's own init commit). If the base moves again, re-run the
  cause probes; the term proceeds ONLY when the cause is the parent's
  outward merge of this node's own commits with blind checks green —
  anything else holds and radios.
- The frozen artifact and its pin are unchanged by any of this; artifact
  reads remain `git archive 92e35f09...` into scratch, never a working
  tree.

## Inbox arrivals (logged by UUID, unread — seal holds)

- `07A6E4EA` — 2026-07-29T17:23:05Z, sender `main` (commissioning root),
  priority 8, subject: "SEED REPAIRED MID-RUN — pre-repair EXECUTE product
  VOID; re-run under the repaired seed before ANY verdict files". Not a
  KILL/STOP from the commissioning parent; body not read. Subject noted:
  consistent with the observed NODE.md repair; no verdict has been filed,
  and the pre-repair EXECUTE produced no verdict product to void.

## Environment notes bearing on commits

- `/.fractal/` was added to the machine-local `.git/info/exclude`
  (line 92) during this run. New node-tree files no longer appear as
  untracked; committing the node's plan, report, and harness requires
  force-adding or a commissioner ruling that the exclusion supersedes.

## Iteration 12.2

All four blind checks green, each read from command output:

- **Committed-clean / no merge residue**: `git status` — "nothing to
  commit, working tree clean"; no `.git/MERGE_HEAD`;
  `git log --merges main.collatz.g0..HEAD` printed nothing.
- **Merge-base**: `git merge-base HEAD main.collatz.g0` =
  `6b82e35420571a4c8d0253e04c83dffd267b504e` — equal to the re-based
  baseline above (standing pre-adjudication term; adjudicated in 12.1).
  Base unmoved since adjudication.
- **Pin resolves**: `git cat-file -e 92e35f094817736fc7c8477bb1625e92b324b4b0`
  exit 0. EXECUTE extracted exactly 3,908 regular files with
  `git archive 92e35f094817736fc7c8477bb1625e92b324b4b0` into
  `.fractal/main.collatz.g0.verify_corner_rows/tmp/frozen_92e35f0/`;
  every docket read and every author evidence rerun used that extraction,
  never the working-tree claim trees.
- **Subscription table**: `fractal radio subs` printed the header row
  only — EMPTY, nothing auto-wired to remove.
- **Inbox**: `fractal radio messages` — exactly one arrival, the
  already-logged `07A6E4EA` (see above); no new arrivals, no KILL/STOP.
  Seal intact, body unread.
- **Seed integrity**: `grep -rn '{{' .fractal/<node>/steps/` printed
  nothing (exit 1).
- **Final seal check after the three verdicts**: `fractal radio subs`
  again printed only its header (EMPTY), and `fractal radio messages`
  again listed only unread UUID `07A6E4EA`; no body was opened and no
  subscription was added.

## Iteration 12.3

All four blind checks green, each read from command output:

- **Committed-clean / no merge residue**: `git status` — "nothing to
  commit, working tree clean"; no `.git/MERGE_HEAD` (worktree gitdir
  `/Users/aturner/plasma/collatz/.git/worktrees/main.collatz.g0.verify_corner_rows`
  carries none); `git log --merges main.collatz.g0..HEAD` printed
  nothing (exit 0, empty output).

- **Merge-base**: `git merge-base HEAD main.collatz.g0` =
  `6b82e35420571a4c8d0253e04c83dffd267b504e` — equal to the re-based
  baseline recorded under the standing pre-adjudication term (12.1).
  Base unmoved.

- **Pin resolves**: `git cat-file -e 92e35f094817736fc7c8477bb1625e92b324b4b0`
  exit 0 ("PIN RESOLVES" echoed). The 12.2 scratch extraction
  `tmp/frozen_92e35f0/` no longer exists on disk — EXECUTE re-extracts
  fresh via `git archive 92e35f094817736fc7c8477bb1625e92b324b4b0`
  before any L576 read; no working-tree bytes are judged.

- **Subscription table**: `fractal radio subs` printed the header row
  only — EMPTY.

- **Inbox**: `fractal radio messages` — exactly one arrival, the
  already-logged `07A6E4EA` (priority 8, sender `main`, subject noted in
  12.1; body never opened); no new arrivals, no KILL/STOP. Seal intact.

- **Seed integrity**: `grep -rn '{{' .fractal/<node>/steps/` printed
  nothing (exit 1) — no unfilled commissioning slots.

***
