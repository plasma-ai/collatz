---
name: state
title: verify_pool9 — node state
desc: ...
tags: []
sources: []
created: 2026-07-31T15:25:27Z
updated: 2026-07-31T15:25:27Z
---

# verify_pool9 — node state

## Standing rules (read first every PREPARE)

1. **Isolation fence (overrides everything but a parent KILL/STOP).** This
   node is a verify steward commissioned in ISOLATION by `main.collatz.g0`.
   NEVER merge upstream — not the parent, not mainline, not a sibling. The
   frozen artifact is commit `fcd08fb40b8834aa267eda51b37269f495dc6fba`
   (branch `main.collatz.g0`, the 2.15 iteration commit). Read every docket
   lot from committed bytes via `git archive fcd08fb4...` extraction, never
   from any working tree.
2. **Inbox sealed until the verdict is filed.** Do not open, reply to, or act
   on inbox messages; log arrivals by UUID in prepare notes for the report's
   independence section. Sole exception: KILL/STOP from `main.collatz.g0`.
   Outbound sends (per-lot completion notes, breach radios) are allowed.
3. **Subscriptions stay EMPTY** until the verdict is filed. Check `fractal
   radio subs` every PREPARE (correct subcommand is `subs`, not
   `subscriptions`).
4. **PREPARE order of acts:** (1) read this file's standing rules, (2)
   `fractal node list` for active children (this node has max children 0 —
   the act still runs and goes on the record), THEN the four isolation
   checks. No merge sweep ever on this seat.
5. **Four isolation checks every PREPARE**, each read from command output,
   recorded in prepare notes and carried into the report's independence
   section: (a) committed-clean + no MERGE_HEAD + empty
   `git log --merges main.collatz.g0..HEAD`; (b) merge-base unmoved (compare
   literal hash against the record below); (c) pin resolves
   (`git cat-file -e fcd08fb4...`) + `git archive` extraction works; (d)
   `fractal radio subs` empty. Any failed check = ISOLATION BREACH: fail-loud
   stop, radio the commissioner, no verification work over it. Exception
   (operator splice, binding): a moved merge-base whose cause my own probes
   establish as outward integration of my own commits (my commits ancestors
   of the parent branch, nothing upstream entered, blind checks green) is
   pre-adjudicated — record the cause, re-record the base, PROCEED without a
   hold.
6. **One lot per EXECUTE pass, docket order binding** (five lots; see
   NODE.md). A lot ballooning past two passes is a radio event to the
   commissioner, never a silent overrun.
7. **Report contract:** per `wiki/nodes/verify.md` READ AT THE FROZEN STATE
   (own worktree bytes / archive extraction). Parts (a)–(e) per lot, verdicts
   spelled in full (refutation-failed vs refuted-as-stated, exact witnesses
   when refuted), disjoint-reproduction harness leg per lot with planted
   negative controls that flip each leg's verdict, RECORD.md current.
   Verdicts move no tiers.
8. **Foundations read-only dependency check** is sanctioned:
   `git show main.collatz.g0:math/lemmas.md` at the frozen merge-base only.
   The ledger row always wins; cite, never re-prove.
9. **Budget:** $250 tranche, reserve $25; observed steward price ~$23–27/lot;
   five lots + wrap should land inside ~$160. Honest headroom, never a
   target.

## Isolation record

- PRE_MERGE / merge-base with `main.collatz.g0` (first-iteration record,
  invariant reference): `1e851280c914a128a068a7a82fccfd129f5d9e4b`
- Frozen artifact pin: `fcd08fb40b8834aa267eda51b37269f495dc6fba` — resolves,
  `git archive --list` extraction OK (first iteration).
- First-iteration checks: worktree committed-clean (only own untracked node
  seed dir at spawn, committed same step), NO_MERGE_HEAD, merges log empty,
  subs table empty (nothing auto-wired, nothing consumed), inbox 0 total —
  zero arrivals to log.
- Every PREPARE since: all four checks re-run GREEN, base hash a literal
  match, subs still empty, inbox still 0 total (seal never tested).
- Archive-check syntax note: the extraction check is
  `git archive <pin> | tar -t` (exit codes via pipestatus) —
  `git archive <pin> --list` is malformed and a trailing `head` masks the
  failure in an `&&` chain.

## Docket position

- Lot 1 (degree_two_carry_forms decision page): FILED — verdict
  **refuted-as-stated** (Theorem D composite-modulus witness at N=175;
  universal wall, Lemma A, E/E', F, G/H, empty-Z vacuity all survived
  attack). Report section complete; harness
  `harness/lot1_degree_two_carry_forms/rerun.sh` green; AUDIT verdict
  SURVIVED (see memory/audits.md). Completion note SENT to the parent
  (outbox msg 1805, uuid 701D6590, priority 7) — no obligation outstanding.
- Lot 2 (relative_phase_wall page): FILED — verdict **refutation-failed**
  (whole page survived: dual-lattice equality via containment + covolume,
  W6 strengthened certificate closes the window arithmetic, Theorem 6
  Parseval chain, (7,5) exemplar reproduced disjointly — 32,444 triples,
  31,939 residues, zero in the width-203,490 window; author 95/0 + 8/8
  controls, verifier 5 legs/0 + 5/5 controls). Report section complete;
  harness `harness/lot2_relative_phase_wall/rerun.sh` green; AUDIT verdict
  SURVIVED (see memory/audits.md). Completion note SENT to the parent
  (outbox msg 1848, uuid 8BF77C3F, priority 7) — no obligation outstanding.
- Lot 3 (certificate_admission_price criterion + state-interval law):
  FILED — verdict **refuted-as-stated** (the page's evidence-contract
  sentence "four planted controls flip its verdicts" falls on the
  `--control twin` no-mutation witness: the frozen engine assigns the
  clean `all_inhabited=true` fact to `control_detected` with payload
  byte-equal to clean after removing only mode/status fields; the
  mathematical core — gap identity, admission iff, r>=1 state-interval
  law, (7,5)/(9,5)/(9,6) figures — survived attack). Report section
  complete; harness `harness/lot3_certificate_admission_price/rerun.sh`
  green; AUDIT verdict SURVIVED (see memory/audits.md). Completion note
  SENT to the parent (msg 1886, uuid B51566FF, priority 7; confirmed in
  `fractal radio sent`) — no obligation outstanding.
- Lot 4 (small_order_strata_sieve succinct gcd identity + corner
  elimination): FILED — verdict **refuted-as-stated** (the mathematical core
  survived: arbitrary-divisor/prime-power identity, exact `d <= 20000` scan,
  joint-order scope, and the `p = 17218217` anchor; the frozen scan engine's
  exit gate falls because line 142 ignores `corner_nontrivial_G_d`, and the
  exact `CORNER_A + 1`, `d = 6` witness prints `G_6 = 7` with exit 0). Report
  section complete; harness
  `harness/lot4_small_order_strata_sieve/rerun.sh` green; AUDIT verdict
  SURVIVED (see memory/audits.md). Completion note SENT to the parent
  (uuid 07477085, priority 7) plus outbox status post (CFD53489) — no
  obligation outstanding.
- Lot 5 (m=3 corner pin): not started — NEXT.
- Report skeleton: `report/report.md` live (header + independence filled,
  lots 1–4 complete, lot 5 honest pending); root `RECORD.md` current (lots
  1–4 under Filed, 5 under Pending).
- Subscription self-check at first PLAN: DONE — `fractal radio subs` printed
  header only (`sub_id,node,target,channel,created_at`), zero rows, nothing
  auto-wired, nothing consumed; inbox 0 unread / 0 total at the same read.
  Record verbatim in the report's independence section.
- Report home decided (prior-pool precedent read from the pin's committed
  bytes): `report/report.md` (pool7 heading skeleton), `RECORD.md` at node
  root (de_pool5 format), `harness/extract.sh` + `harness/lot<N>_<name>/`
  legs. Frozen-geometry fact: fork point `1e851280` is the pin's direct
  parent (pin = fork + 1, the 2.15 auto commit).
