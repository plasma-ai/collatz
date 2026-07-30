---
name: audits
desc: Audit ledger — one verdict entry per iteration, appended at AUDIT.
tags: []
sources: []
created: 2026-07-30T10:26:09Z
updated: 2026-07-30T10:26:09Z
---

# audits

***

## 43.1

- **Model stamp:** Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
- **Timestamp:** 2026-07-30T10:26:09Z
- **Iteration:** 43.1
- **Central product:** the verdict-bearing verification report at
  `memory/report/_index.md` (node-root symlink `REPORT.md`), with the
  preserved exact harness at `memory/report/harness/` — all three docket rows
  filed in binding order: L600 refuted-as-stated, L601 refuted-as-stated,
  L599 refuted-as-stated.
- **Verdict: SURVIVED** — not refuted by this pass. Reasons, each read from
  artifacts or fresh output this seat produced:
  - Contract walk: all 21 mandated headings present in exact order; (a)–(e)
    plus a full-word verdict per claim; header block and independence section
    carry the four isolation facts, the subscription check, and the sealed
    arrival UUID `5CC529CC`; `## Batch ordering` states L600 before L601,
    L599 last, no citation cycles. No abbreviation of verdict words; no tier
    asserted anywhere in the report (grep clean).
  - Checklist fidelity: (b) per claim walks all 8 canonical modes + 8 named
    patterns from the pinned `wiki/nodes/verify.md` section, N/A filed as
    verdicts; the two pointed-elsewhere disciplines are pointed, not
    restated.
  - Whole-statement fidelity of the refutations, checked at the pin: L600's
    attacked clause ("…pd flag and clearance in the window takes its
    positional value — the same values for all large `t`") is verbatim in the
    pinned statement, and LEMMA B's "window long enough to contain the
    attaining index" qualifier is dropped by THEOREM 2 exactly as the report
    says; L599's "twin-symmetric throughout" is verbatim on the pinned card
    (statement and notes).
  - Attack exhibition: L600's construction re-verified by hand (D3 from time
    1 with the depth-r anchor at k=2 gives Q0 ≥ 3r−4; unboundedness along
    arbitrarily large t contradicts any eventual constant); L599's twin hop
    equation re-verified by hand (3²·1 − (2¹−1) = 8 = 1·2³, factor 8/9 < 1
    against the displayed 10/9 > 1).
  - Fresh re-runs in `tmp/audit/` at this seat's own bounded parameters, all
    printed outputs read: `l600_clearance_refutation.py --max-depth 32`
    (Q0 ≥ 92 certified, flipped q-bit rejected at every depth);
    `l600_reproduction.py --max-h 6 --boundary-max-n 32` (63 words, boundary
    seeds, flipped first letter rejected);
    `l601_reproduction.py --boundary-max-n 32 --linear-length 128` (boundary
    words/seeds, shifted carry rejected, linear corner);
    `l601_h1_weakening.py --max-peak 64` (ramp witness, forbidden jump 2→5
    rejected); and `l599_direct_pairs.py` at seed cap 200, boundary N ≤ 32,
    step cap 2000000, tail steps 96 (seed-3/seed-27 controls, twin refutation
    line, drop-growth mutation failing); every leg names and fires a failing
    input — no decoration leg.
  - Verdict-law fidelity: the L599 dependency reading, that a tier-0
    load-bearing citation fails the claim's audit outright, and the L601
    batch-internal rule, that a batch citation satisfies the dependency check
    if and only if the cited claim itself passes in that report, are the
    pinned `verify.md` law verbatim, not inventions; L601's refutation
    additionally stands on the card's own template-note overclaim independent
    of the batch edge.
  - Radios verified in the sent log: findings `411A0366` (L600, prio 8),
    `10605F1E` (L601, prio 8), `D936FD15` (L599, prio 8, tripwire explicitly
    not fired), report-ready `832ECBA0` (prio 7, all three full-word verdicts
    in the subject).
  - Record integrity: `tmp/execute/RECORD.md` stamped `43.1`; tracked project
    surface untouched (git status shows only this node's untracked seed
    scaffold); memory wiki update/lint clean.
  - No REFUTED-label correction needed: no tracked text overstates — the
    report's surviving-fragment language is calibrated, and the L577(C)/(D)
    tripwire is correctly reported as not fired.

### Fingerprint (43.1, recorded after all writes)

- **Token:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-input
  hash: the tracked project diff and untracked project files (memory wiki and
  node tree excluded) are empty; every product of this iteration lives under
  the node's own tree, so the token certifies the corpus surface alone.
- **Exact command run:**

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_tape_pair/.fractal/main.collatz.g1.verify_tape_pair/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_tape_pair/.fractal/main.collatz.g1.verify_tape_pair/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
