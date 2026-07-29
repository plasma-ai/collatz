---
name: audits
desc: Audit ledger — one verdict entry per iteration, landed before COMMIT consumes it.
tags: []
sources: []
created: 2026-07-29T17:25:00Z
updated: 2026-07-29T17:25:00Z
---

# audits

## 12.1

- **Model stamp**: Claude (Fable 5), `claude-fable-5` (attached AUDIT seat).
- **Timestamp**: 2026-07-29T17:24:44Z (`date -u`).
- **Iteration label**: 12.1.
- **Central product**: none of record — a parked fail-loud stop. EXECUTE
  performed no mission work: no artifact extraction, no evidence re-run, no
  harness, no report section. The iteration's actual output is the
  isolation-breach diagnosis, its forensics, and the priority-9 parent
  notification.
- **Verdict**: NO-OP.
- **Reason**: there is no claim of record to refute or bless. What the
  iteration did instead, each fact re-derived fresh at this seat from command
  output, never from the record's self-assessment:
  - `tmp/execute/RECORD.md` first line stamps `12.1` — the record is this
    run's, not a stale impersonation.
  - Breach re-derivation: `git merge-base HEAD main.collatz.g0` =
    `6b82e35420571a4c8d0253e04c83dffd267b504e` (= HEAD), not the
    first-iteration record `92e35f094817736fc7c8477bb1625e92b324b4b0`;
    parent graph shows commit `0934113` "merge
    main.collatz.g0.verify_corner_rows" — the parent merged THIS node's own
    init commit outward, parent HEAD now `406528d`. Our branch shows zero
    merge commits (`git log --merges main.collatz.g0..HEAD` empty), HEAD
    unmoved at the init commit, pin `92e35f09...` still resolves. Cause
    probes show ONLY the parent's outward merge of this node's own commit;
    no foreign bytes entered this worktree.
  - Radio verification: sent listing shows UUID `3CF97CBA`, priority 9,
    subject "isolation breach: merge-base moved", to `main.collatz.g0`
    inbox at 2026-07-29T17:20:15Z — the record's claimed send is real.
  - No-artifact verification: no untracked project files, no
    `tmp/frozen_92e35f0/`, no `harness/`, no `report/` under the node tree.
    The only tracked diffs are the node's own memory `_index.md` link row
    and the commissioner's NODE.md edit (below).
- **Addendum — environment drifts observed at this seat, material to the
  next PLAN**:
  1. NODE.md was edited at 2026-07-29T17:22:28Z — two minutes AFTER the
     breach radio — adding a standing "Pre-adjudication term (from the
     commissioning root's mitigation)": a moved merge-base whose cause
     probes show ONLY the parent's outward merge of this node's own
     commits, with every blind check green, is recorded and PROCEEDED
     THROUGH (re-based merge-base recorded with cause noted; no hold).
     This seat's fresh probes match that class exactly, so the next PLAN
     resumes the docket: record the re-based merge-base
     (`6b82e35420571a4c8d0253e04c83dffd267b504e`, cause: parent outward
     merge `0934113` of our own init) in `memory/isolation_checks.md` and
     proceed with the full 12.1 plan (L575 -> L573 -> L574). EXECUTE's stop
     was procedurally correct at its read time; the term postdates it.
     The seed edit also swapped the preamble's binding-context block to
     the generic steward form (it now lists `helm/chart.md`); the verify
     charter's judge-the-artifact isolation still governs this profile —
     flag to the commissioner at COMMIT rather than silently adopting the
     chart read.
  2. `/.fractal/` was added to the machine-local `.git/info/exclude`
     (line 92) during EXECUTE's window. New node-tree files (the plan,
     the future report and harness) no longer appear as untracked and
     will need `git add -f` to commit; already-tracked node files
     (NODE.md, memory/_index.md) still diff normally. Completion
     requirements still demand the report and harness committed on this
     branch — COMMIT must force-add or the commissioner must rule the
     exclusion supersedes; flag on COMMIT's outbox line.
- **Fingerprint** (recorded after all writes; exact command text ran):

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_rows/.fractal/main.collatz.g0.verify_corner_rows/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_rows/.fractal/main.collatz.g0.verify_corner_rows/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash:
  outside memory and the node tree the claim-bearing surface has zero diff
  and zero untracked files — consistent with the no-mission-work finding;
  note `/.fractal/` in `.git/info/exclude` also removes node-tree files
  from the untracked stream by construction).

## 12.2

- **Model stamp**: Claude (Fable 5), `claude-fable-5` (attached AUDIT seat).
- **Timestamp**: 2026-07-29T18:18:06Z (`date -u`).
- **Iteration label**: 12.2.
- **Central product**: the verdict-bearing report
  `.fractal/main.collatz.g0.verify_corner_rows/report/report.md` carrying
  final `refuted-as-stated` verdicts for L575, L573, and L574 (L576
  explicitly `PENDING — iteration 12.3`), with the preserved
  exact-arithmetic harness at
  `.fractal/main.collatz.g0.verify_corner_rows/harness/` and the author
  rerun logs under the node's `tmp/run_logs/`.
- **Verdict**: SURVIVED — not refuted by this pass; never "verified".
- **Reason**, each fact re-derived at this seat from disk and fresh command
  output, never from the record's self-assessment:
  - Record integrity: `tmp/execute/RECORD.md` first line stamps `12.2`.
    Tracked state shows changes only under the node tree — `git status`
    lists no `math/`, `wiki/`, `helm/`, `lean/`, or `tools/` path; no fence
    violation.
  - Contract, clause by clause: the report has all 27 mandated second-level
    headings in exact order (grep of `^## `); parts (a)-(e) plus Verdict
    filled for the three discharged rows; all 16 checklist items — the 8
    canonical modes and 8 named patterns, labels matching
    `wiki/nodes/verify.md` verbatim — carry explicit per-claim verdicts
    with not-applicable filed as a verdict; verdict words spelled in full;
    header block (vehicle, branch, pin, rooted paths) and independence
    section (four isolation facts from command output, merge-base history
    with the adjudicated re-base, subscription history, inbox UUID
    `07A6E4EA` sealed-unread) complete; `## Batch ordering` states the rule.
    The (e) sections evaluate against the parent branch's live bytes and
    rule the batch-internal L575 citations FAILING for L573/L574 (L575
    refuted in this report), filing the dual reading without using it to
    rescue either row — the contract's own when-in-doubt provision.
  - Fresh re-run by this seat (printed output read, not recorded greens):
    `(ulimit -t 1200; python3 harness/run_all.py)` →
    `tmp/audit/12.2-audit-harness-rerun.log`, exit 0, every leg PASS:
    L575 counterexample + caps 114/190/49/138/328389; L573 forward-log
    permutation closing at 1, 337,650 classes, minimum first
    representative 154 at (5846,11), exact family/exceptional totals,
    (2,2,16) tail lower bound > 1; L574 inventory 10,395 with 741 pairs
    ruled non-live sharp (368 coarse), explicit (28,400) non-live,
    staircase 150/302, 1692-digit coverage.
  - Independent third-route spot-checks by this seat (neither author nor
    harness code): 80-digit `decimal` computation reproduces
    floor(T) = 11235001691093021257301 exactly, certifies 3T/2 < X* and
    T < 2^74, and reproduces the report's quoted L574 upper bounds
    (sharp 1.3183...e17, coarse 2.2164...e17, both < 2^58); the L575
    counterexample re-done by hand (7*5-3 = 32, v2 = 5 vs v2(8) = 3); the
    L573 crossing identity x = T(1 + q^t + 2 q^r Σ(2q^h)^j - 2^91 q^K)
    re-derived from S(w) = Σ 3^{K-1-j} 2^{c_j} at this seat; the L574
    (28,400) membership in the card's inventory re-counted
    (Σ_{t=2}^{28}(400-t) = 10395).
  - Attack surfaces confirmed on the pinned bytes (whitespace-normalized
    grep of the frozen cards): "for every odd n" (L575), "Every member's x
    therefore lies in one of 25 unit intervals" (L573), "exactly 10395
    pairs (t, t') are live" (L574). The refutations attack the literal
    pinned statements.
  - Filed findings re-verified: L575 `gap_bound.py` fresh log has exactly
    14 leg PASS lines vs 15 advertised in the frozen evidence index and
    `main.py` (second leg 12 as advertised); L574 fresh log has 24 PASS
    vs 25 advertised; frozen `depth2.py:14` says verbatim "Exits 0
    always: this is a census, and its output IS the result." and contains
    zero PASS/FAIL strings — the decoration finding is real.
  - Report-killer hunt: no claimed-but-unexhibited attack (all three are
    runnable legs that this seat re-ran, plus hand re-derivations); no
    always-green leg (each harness leg pins expected values and exits 1 on
    mismatch; README names a concrete failing input per leg, e.g. n=1
    inside the missing L575 domain, the amended exceptional-only L573
    sentence, removal of (28,400) or a correctly filtered census for
    L574). The L573 counterexample's reliance on the author's base
    certificate is a sound refutation dichotomy: if b_2 > n_2 + 1/100
    holds the member escapes all 25 intervals; if it fails the card's own
    certificate clause is false — refuted-as-stated either way.
  - Radio verification: sent listing shows finding UUIDs `6BC75254`,
    `80F9720E`, `3254A7A2`, `8C3F6007` (priority 6) and status `602877FD`
    (priority 5, explicitly not report-ready), matching the record. Inbox
    still lists only sealed `07A6E4EA`; subscription table empty.
  - No tier is asserted anywhere in the report; surviving fragments are
    named without promotion; no claim id minted.
- **For the next PLAN**: nothing to repair from this seat. The 12.3
  remainder stands as `memory/state.md` records: L576 dossier audit, final
  assembly, priority-7 report-ready radio, `node finish`.
- **Fingerprint** (recorded after all writes; exact command text ran):

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_rows/.fractal/main.collatz.g0.verify_corner_rows/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_rows/.fractal/main.collatz.g0.verify_corner_rows/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash:
  the claim-bearing corpus surface outside memory and the node tree has
  zero tracked diff and zero untracked files — the entire product lives
  under the node's own tree, where the verify profile's report and harness
  belong; their post-audit integrity is the commissioner's to grade, and
  `/.fractal/` in `.git/info/exclude` removes node-tree files from the
  untracked stream by construction).

***
