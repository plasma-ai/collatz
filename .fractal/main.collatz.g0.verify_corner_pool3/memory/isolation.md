---
name: isolation
desc: PREPARE isolation-check ledger — the blind's record across iterations.
tags: []
sources: []
created: 2026-07-30T06:21:55Z
updated: 2026-07-30T10:43:52Z
---

# isolation

Per-iteration isolation checks, each read from command output. These four
results feed the report's independence section verbatim.

## Iteration 40.1 (2026-07-30T06:21:55Z)

1. **Committed-clean / no merge.** `git status`: clean — only untracked
   `.fractal/main.collatz.g0.verify_corner_pool3/` (the node's own scaffold);
   no `MERGE_HEAD` (`ls .git/MERGE_HEAD` → nothing); no conflict markers.
   `git log --merges main.collatz.g0..HEAD` → printed nothing.
2. **Base (first-iteration record).**
   `git merge-base HEAD main.collatz.g0` →
   `cc80536bce517002b68f5ef7319a0ccdbaa940da` (== `git rev-parse HEAD`).
   Every later iteration compares against this literal hash.
3. **Seed pins.** `git cat-file -e 2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa`
   → resolves; `git cat-file -e cc80536bce517002b68f5ef7319a0ccdbaa940da`
   → resolves. **PIN DISCREPANCY (parked, radioed):** the PREPARE profile's
   pin literal `2d3af2e8` is a 2026-07-29 merge commit, an ancestor of HEAD,
   whose docket dirs L573/L574/L575 are PRE-REPAIR
   (`git diff --stat 2d3af2e8 cc80536b -- <four docket dirs>` shows 22 files
   changed; L618 identical). NODE.md names the frozen artifact as
   `cc80536bce517002b68f5ef7319a0ccdbaa940da` three times, it equals HEAD and
   the merge-base, and every audit brief matches its content (repairs in
   place; stale `classes.tsv` blob present). Resolution: judge `cc80536b` via
   `git archive cc80536bce517002b68f5ef7319a0ccdbaa940da`; discrepancy radioed
   to the commissioning parent at priority 7 (send only; inbox stays sealed —
   KILL/STOP from the parent overrides).
4. **Subscriptions.** `fractal radio subs` found two auto-wired rows
   (main.collatz.g0 public + outbox, created at node setup
   2026-07-30T06:15:06Z); inbox at check time: 0 total, no feed reads, so
   nothing consumed. Both removed (`fractal radio unsub`); table now prints
   empty. Check: not contamination — subs never consumed a message.

Inbox arrivals to log for the independence section: none (0 total).

## Iteration 40.2 (2026-07-30T07:04:52Z)

1. **Committed-clean / no merge.** `git status`: "nothing to commit, working
   tree clean" (the 40.1 scaffold, report, and harness are now committed at
   `1171b539`); no `MERGE_HEAD` (git-dir listing → nothing); no conflict
   markers. `git log --merges main.collatz.g0..HEAD` → printed nothing.
2. **Base unmoved.** `git merge-base HEAD main.collatz.g0` →
   `cc80536bce517002b68f5ef7319a0ccdbaa940da` — literal match against the
   iteration-40.1 record above. No upstream integration.
3. **Seed pins.** `git cat-file -e 2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa`
   → resolves; `git cat-file -e cc80536bce517002b68f5ef7319a0ccdbaa940da`
   → resolves. Extraction live:
   `git archive cc80536b… math/g0_cycles/L573_m92_sparse_comb_conductor_sieve | tar -t`
   lists the claim dir (including the committed
   `evidence/output/classes.tsv` — the KNOWN stale blob, per the seed, cited
   as context only). Pin-discrepancy resolution from 40.1 stands: judge
   `cc80536b` (radioed to the parent at priority 7 in 40.1; no reply read —
   seal intact).
4. **Subscriptions.** `fractal radio subs` → header row only, table EMPTY
   (both auto-wired rows removed in 40.1; nothing re-wired).

Inbox at check time: `fractal radio messages` → "0 unread (0 total)" — no
arrivals to log for the independence section.

## Iteration 40.3 (2026-07-30T07:51:48Z)

1. **Committed-clean / no merge.** `git status`: "nothing to commit, working
   tree clean" (the 40.2 report extension and `harness/L573/` committed at
   `3ca12525`); no `MERGE_HEAD` (git-dir listing → nothing); no conflict
   markers. `git log --merges main.collatz.g0..HEAD` → printed nothing.
2. **Base unmoved.** `git merge-base HEAD main.collatz.g0` →
   `cc80536bce517002b68f5ef7319a0ccdbaa940da` — literal match against the
   iteration-40.1 record above. No upstream integration.
3. **Seed pins.** `git cat-file -e 2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa`
   → resolves; `git cat-file -e cc80536bce517002b68f5ef7319a0ccdbaa940da`
   → resolves. Extraction live:
   `git archive cc80536b… math/g0_cycles/L574_corner_unit_interval_certificate | tar -t`
   lists the claim dir (`_index.md`, `_proof.md`, `_refutation.md`,
   `evidence/` with `util/depth2.py`, `util/theorem_g.py`,
   `output/depth2.tsv`); same for `L618_depth_m_collapse_identity`.
   Pin-discrepancy resolution from 40.1 stands: judge `cc80536b` (radioed to
   the parent at priority 7 in 40.1; no reply read — seal intact).
4. **Subscriptions.** `fractal radio subs` → header row only, table EMPTY
   (nothing re-wired since the 40.1 removal).

Inbox at check time: `fractal radio messages` → "0 unread (0 total)" — no
arrivals to log for the independence section; KILL/STOP-only exception
unexercised.

## Iteration 40.4 (2026-07-30T08:46:33Z)

1. **Committed-clean / no merge.** `git status`: "nothing to commit, working
   tree clean" (the 40.3 report extension and `harness/L574/` committed at
   `5e651c46`); no `MERGE_HEAD` (git-dir listing → nothing); no conflict
   markers. `git log --merges main.collatz.g0..HEAD` → printed nothing.
2. **Base unmoved.** `git merge-base HEAD main.collatz.g0` →
   `cc80536bce517002b68f5ef7319a0ccdbaa940da` — literal match against the
   iteration-40.1 record above. No upstream integration.
3. **Seed pins.** `git cat-file -e 2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa`
   → resolves; `git cat-file -e cc80536bce517002b68f5ef7319a0ccdbaa940da`
   → resolves. Extraction live:
   `git archive cc80536b… math/g0_cycles/L618_depth_m_collapse_identity | tar -t`
   lists the claim dir (`_index.md`, `_proof.md`, `evidence/_index.md`,
   `evidence/main.py`, `evidence/output/` with `_index.md`,
   `python_version.txt`, `report.json`; no `_refutation.md`, no `util/`).
   Pin-discrepancy resolution from 40.1 stands: judge `cc80536b` (radioed to
   the parent at priority 7 in 40.1; no reply read — seal intact).
4. **Subscriptions.** `fractal radio subs` → header row only, table EMPTY
   (nothing re-wired since the 40.1 removal).

Inbox at check time: `fractal radio messages` → "0 unread (0 total)" — no
arrivals to log for the independence section; KILL/STOP-only exception
unexercised.

## Iteration 40.5 (2026-07-30T09:45:28Z)

1. **Committed-clean / no merge.** `git status`: "nothing to commit, working
   tree clean" (the 40.4 report extension, `harness/L618/`, and the
   post-audit mdformat reflow of `report/report.md` committed at `f205b0d6`);
   no `MERGE_HEAD` (git-dir listing → nothing); no conflict markers.
   `git log --merges main.collatz.g0..HEAD` → printed nothing.
2. **Base unmoved.** `git merge-base HEAD main.collatz.g0` →
   `cc80536bce517002b68f5ef7319a0ccdbaa940da` — literal match against the
   iteration-40.1 record above. No upstream integration.
3. **Seed pins.** `git cat-file -e 2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa`
   → resolves; `git cat-file -e cc80536bce517002b68f5ef7319a0ccdbaa940da`
   → resolves. Extraction live:
   `git archive cc80536b… math/g0_cycles/L618_depth_m_collapse_identity | tar -t`
   lists the claim dir from committed bytes. Pin-discrepancy resolution from
   40.1 stands: judge `cc80536b` (radioed to the parent at priority 7 in
   40.1; no reply read — seal intact).
4. **Subscriptions.** `fractal radio subs` → header row only, table EMPTY
   (nothing re-wired since the 40.1 removal).

Inbox at check time: `fractal radio messages` → "0 unread (0 total)" — no
arrivals to log for the independence section; KILL/STOP-only exception
unexercised.

## Iteration 40.6 (2026-07-30T10:14:59Z)

1. **Committed-clean / no merge.** `git status`: "nothing to commit, working
   tree clean" (the 40.5 settled-text sweep and smoke committed at
   `32e44b75`); no `MERGE_HEAD`; no conflict markers. Merge commits on our
   own branch since the freeze: `git log --merges cc80536b..HEAD` → printed
   nothing (the profile's `main.collatz.g0..HEAD` range is no longer
   meaningful — see check 2).
2. **Base MOVED — check FAILED by literal comparison, parked fail-loud.**
   `git merge-base HEAD main.collatz.g0` →
   `f205b0d6c2943c135cd885d8225728af542a36cf` (this node's own 40.4
   docket-complete commit) vs the 40.1 record
   `cc80536bce517002b68f5ef7319a0ccdbaa940da`. Direction from command
   output: parent tip `2ee77c2b` ("2.8 PREPARE census update (children
   merged + trajectories recorded)") contains `f205b0d6`
   (`git merge-base --is-ancestor` → yes) — the PARENT merged OUR branch
   through 40.4 into itself; nothing entered this worktree (check 1; subs
   empty; inbox 0 total). All four verdicts were filed and committed at
   `f205b0d6` before the base moved. Radioed to the commissioning parent:
   message `82E0ED65`, priority 8. Parked at the top of the 40.6 prepare
   notes as PLAN's first order of business; reset versus replacement is the
   commissioner's call.
3. **Seed pins.** `git cat-file -e 2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa`
   → resolves; `git cat-file -e cc80536bce517002b68f5ef7319a0ccdbaa940da`
   → resolves. Extraction live:
   `git archive cc80536b… math/g0_cycles/L575_corner_deviation_gap_fence | tar -t`
   lists the claim dir from committed bytes. Pin-discrepancy resolution from
   40.1 stands: judge `cc80536b`.
4. **Subscriptions.** `fractal radio subs` → header row only, table EMPTY
   (nothing re-wired since the 40.1 removal).

Inbox at check time: `fractal radio messages` → "0 unread (0 total)" — no
arrivals to log for the independence section. The verdict-filed condition
(docket 4/4 committed at `f205b0d6`) has lifted the seal by its own terms;
nothing existed to read. Outbound this iteration: the check-2 breach radio
`82E0ED65`.

## Iteration 40.7 (2026-07-30T10:43:52Z)

1. **Committed-clean / no merge.** `git status`: "nothing to commit, working
   tree clean" (the 40.6 completion pass committed at `a5d9c478`); no
   `MERGE_HEAD` (git-dir listing → "No such file or directory"); no conflict
   markers. `git log --merges main.collatz.g0..HEAD` → printed nothing
   (range now spans only our unmerged tail past the parent's merge point;
   our whole branch since the freeze carries zero merge commits per the
   40.6 `cc80536b..HEAD` check, and no merge commit was added since).
2. **Base MOVED — unchanged from the 40.6 parked breach.**
   `git merge-base HEAD main.collatz.g0` →
   `f205b0d6c2943c135cd885d8225728af542a36cf` vs the 40.1 record
   `cc80536bce517002b68f5ef7319a0ccdbaa940da` — literally identical to the
   40.6 failed-check value. Direction re-confirmed from command output this
   iteration: parent tip still `2ee77c2b`;
   `git merge-base --is-ancestor f205b0d6… main.collatz.g0` → yes (the
   parent merged OUR filed docket through 40.4; nothing entered this
   worktree — check 1, subs empty, inbox 0 total). The standing
   priority-8 radio `82E0ED65` (sent 40.6) reports exactly this state; no
   duplicate sent — a re-send of a bit-identical fact adds noise, not
   information. Parked at the top of the 40.7 prepare notes as PLAN's
   first order of business; reset versus replacement remains the
   commissioner's call.
3. **Seed pins.** `git cat-file -e 2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa`
   → resolves; `git cat-file -e cc80536bce517002b68f5ef7319a0ccdbaa940da`
   → resolves. Extraction live:
   `git archive cc80536b… math/g0_cycles/L575_corner_deviation_gap_fence | tar -t`
   lists the claim dir from committed bytes. Pin-discrepancy resolution from
   40.1 stands: judge `cc80536b`.
4. **Subscriptions.** `fractal radio subs` → header row only, table EMPTY
   (nothing re-wired since the 40.1 removal).

Inbox at check time: `fractal radio messages` → "0 unread (0 total)" — no
arrivals to log for the independence section; no reply read to `82E0ED65`
or any earlier send. No KILL/STOP.

***
