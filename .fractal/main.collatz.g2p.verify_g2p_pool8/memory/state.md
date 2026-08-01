---
name: state
title: State
desc: ...
tags: []
sources: []
created: 2026-07-31T23:30:56Z
updated: 2026-07-31T23:30:56Z
---

# State

Sealed verify node `main.collatz.g2p.verify_g2p_pool8` — six-lot pooled
refutation docket at pinned commit `a2bc488a065c1fc1c36a55e65b32f66ee06ea9fc`.

## Standing rules (read first every PREPARE)

1. PREPARE order of acts: (1) read this file's standing rules, (2)
   `fractal node list` and identify ACTIVE children — both BEFORE any git
   command beyond recording the PRE_MERGE hash. Never merge an active
   child's branch. (This node is a 0/0/0 leaf: no children ever.)
2. NEVER merge upstream — not parent, not mainline, not siblings. The
   frozen artifact is the world judged. Any failed isolation check is a
   fail-loud stop: park at top of notes, radio commissioning parent
   (`main.collatz.g2p`), pose no verification work over it.
3. Isolation checks every iteration, read from command output:
   committed-clean (own untracked seed dir is expected) + no MERGE_HEAD +
   no merge commits on `main.collatz.g2p..HEAD`; merge-base vs recorded
   hash below (moved base whose cause probes show ONLY parent's outward
   merge of this node's own commits, all blind checks green → record and
   PROCEED; any other cause → hold + radio); pin resolves
   (`git cat-file -e a2bc488a…`); subscription table EMPTY.
4. Inbox SEALED until verdict files: list metadata only, log UUIDs in
   notes, never read/reply/act — sole exception KILL/STOP from
   `main.collatz.g2p`. No subscriptions before verdict files.
5. Sealed-verifier fence: path-scoped searches only — no repo-wide
   rg/grep, no unfiltered process listings (pid-files or own job table
   only), no unscoped listing greps (sibling FILENAMES are seeded
   surfaces). Breach = isolation stop: record, radio commissioner
   priority 8, stop rather than file.
6. Read pinned bytes only: `git show a2bc488a:<path>` or the extraction
   at `tmp/frozen_a2bc488a/` (git-archived; never any working tree).
   Live-ledger reads for dependency checks use
   `git show main.collatz.g2p:math/lemmas.md` (read-only, never a merge).
7. No `math/`, `wiki/`, `helm/` writes ever. Report lives on this node's
   seed pages. Outbox: one progress line per COMMIT, no findings detail
   before verdict. Verdict summary radios parent priority 6, lot (e)
   (T6 parity-window transfer) named FIRST.
8. Seed-defect and custody-premise mismatches: radio, never repair.

## Isolation record

- Iteration 1 (2026-07-31T23:02Z): PRE_MERGE HEAD =
  `a2bc488a065c1fc1c36a55e65b32f66ee06ea9fc` (equals pin).
  MERGE-BASE RECORDED: `a2bc488a065c1fc1c36a55e65b32f66ee06ea9fc`
  (compare literal hash every later iteration).
  Status: only `?? .fractal/main.collatz.g2p.verify_g2p_pool8/` (own
  seed, untracked); no MERGE_HEAD; `git log --merges
  main.collatz.g2p..HEAD` empty. Pin resolves (`cat-file -e` exit 0).
  Subscriptions: two auto-wired subs found (main.collatz.g2p public +
  outbox, created 2026-07-31T22:55:27Z), REMOVED before any feed body
  was read; table now empty. Inbox: 0 total, no UUIDs to log.
  Seed integrity: `grep -rn '{{' steps/` printed nothing.
  Frozen artifact extracted via `git archive a2bc488a` (64 files) to
  `tmp/frozen_a2bc488a/` — the three lot trees (L583 z-page, L565 page +
  financing route, L528 gap_b_parity_bit_event route).

- Iteration 2 / 142.2 (2026-07-31T23:33Z): all four checks green from
  command output — status porcelain empty (seed dir committed at 142.1),
  no MERGE_HEAD, no merge commits on `main.collatz.g2p..HEAD`;
  merge-base `a2bc488a065c1fc1c36a55e65b32f66ee06ea9fc` literal match
  with recorded; pin resolves (exit 0); subs table EMPTY; inbox 0 total,
  no UUIDs. Seed grep `'{{' steps/` clean; `fractal node list` empty.

- Iteration 3 / 142.3 (2026-08-01T00:01Z): all four checks green from
  command output — status porcelain empty, no MERGE_HEAD, no merge
  commits on `main.collatz.g2p..HEAD`; merge-base
  `a2bc488a065c1fc1c36a55e65b32f66ee06ea9fc` literal match with
  recorded; pin resolves (exit 0); subs table EMPTY; inbox 0 total, no
  UUIDs. Seed grep `'{{' steps/` clean; `fractal node list` empty.
  PRE_MERGE HEAD `6228caa7d54f0618600bfa9ce48f3f21ad92f2c3`. Report:
  lots 1–2 filed refuted-as-stated; lots 3–6 unfiled — this iteration
  targets lot 3 (c) graved legs, pooling lot 4 (d) if budget allows.

## Docket (six lots, dependency-plus-priority order)

(a) L583 post-repair whole-page fidelity cycle — full claim page at pin.
(b) L565 clause (2) ST/LOW/HIGH split + route split section — first
    independent cycle.
(c) Graved-leg findings B (elementary-proved), C, D (candidate) +
    census_horizon leg on the financing route.
(d) Extended-census package j=16..30, two instruments, re-run both.
(e) gap_b (T6) parity-window transfer — b_N even IFF seed gap-window
    digit is 1; six agreeing code paths. Verdict named FIRST in summary.
(f) gap_b (T1)+(T3) — two-rail capital decision boundary + exact reload
    ledger corollary.

Per lot: ≥1 structurally disjoint reproduction leg (different
enumeration direction / generation method / primitive — never a re-run
or line-port of author code). Harness under node seed, preserved
runnable, exact arithmetic stated. Dependency check per lot against
LIVE parent ledger at filing time; in-flight rows (L683 tier 1→2
possible) → dual reading. Budget $300 total ≈ $50/lot; if cap nears,
file completed lots + radio shortfall rather than thin attacks.
