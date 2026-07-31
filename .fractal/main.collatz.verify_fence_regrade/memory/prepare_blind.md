---
name: prepare_blind
desc: PREPARE blind-check record — merge-base pin, isolation results, seed-defect log.
tags: []
sources: []
created: 2026-07-31T18:12:41Z
updated: 2026-07-31T18:12:41Z
---

# prepare_blind

Blind-check record, read from command output (first recorded iteration 116.1).

## Invariants (compare literally every later iteration)

- **Merge-base** `git merge-base HEAD main.collatz` =
  `7840f2ce30cbd07cdf88029c005e29590e612c18` (recorded iteration 116.1; a
  moved base is drift — but see the pre-adjudication term in NODE.md).
- **Freeze pin** = `7840f2ce30cbd07cdf88029c005e29590e612c18` (mission text;
  ALL pinned reads via `git archive`/`git show` at this hash, never a working
  tree).

## Iteration 116.1 results

- Worktree committed-clean: `git status` → "nothing to commit, working tree
  clean"; no MERGE_HEAD; `git log --merges main.collatz..HEAD` printed
  nothing.
- Base: `7840f2ce30cbd07cdf88029c005e29590e612c18` (first recording).
- Pin resolves: `git cat-file -e 7840f2ce…` OK (also `-t` → commit);
  `git archive 7840f2ce… <lot2 path> | tar -t` extracted, exit 0.
- Subscription table: two auto-wired rows found (main.collatz public + outbox,
  created at node init, nothing ever read from them) — both unsubscribed;
  `fractal radio subs` now prints an empty table.
- Inbox: 0 unread, 0 total — no arrivals to log.
- Seed integrity grep for unfilled `{{` slots: printed nothing.
- **SEED DEFECT (radioed, UUID 105D47E4, priority 9)**: PREPARE boilerplate
  pin slot names `009a3af4…` (1.19 REVIEW) vs mission freeze `7840f2ce…`
  (1.20 REVIEW). Probes: 009a3af4 is an ancestor of 7840f2ce; both lot dirs
  byte-identical under either pin (last touched 448c4451, the 1.18
  fence-repair commit); divergent surfaces = math/lemmas.md (4 lines) + L528
  leads incl. escape_time_complexity_floor/evidence (cross-lot Theorem A
  edge, last touched at 7840f2ce itself). Resolution adopted: read everything
  from 7840f2ce per mission text + repairs-in-pinned-bytes premise.
  Proceeding; seal opens only for KILL/STOP.
- Budget read back from config.json: max_cost 150.0, max_iter_cost 60.0,
  step_timeout 90m, reserve_budget 15.0.
