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

## 12.3

- **Model stamp**: Claude (Fable 5), `claude-fable-5` (attached AUDIT seat).
- **Timestamp**: 2026-07-29T19:05:56Z (`date -u`).
- **Iteration label**: 12.3.
- **Central product**: the completed verdict-bearing report
  `.fractal/main.collatz.g0.verify_corner_rows/report/report.md` — all
  four docket rows now carry parts (a)-(e) and full-word verdicts
  (L575, L573, L574 `refuted-as-stated`, unchanged from the 12.2-audited
  bytes; L576 `refuted-as-stated (dossier verdict)` newly filed) — with
  the new preserved legs `harness/l576/check.py` and
  `harness/l576/proof_gap.py` wired into `run_all.py`, the author L576
  rerun log, and the priority-7 report-ready radio.
- **Verdict**: SURVIVED — not refuted by this pass; never "verified".
- **Reason**, each fact re-derived at this seat from disk and fresh
  command output, never from the record's self-assessment:
  - Record integrity: `tmp/execute/RECORD.md` first line stamps `12.3`.
    `git status` lists changes only under the node tree — no `math/`,
    `wiki/`, `helm/`, `lean/`, or `tools/` path; no fence violation.
    The report diff against HEAD removes ONLY the L576 PENDING
    placeholders and 12.2-era caveat sentences; the three
    already-audited verdict bodies are untouched.
  - Contract, clause by clause: 27/27 mandated second-level headings in
    exact order (fresh grep); `PENDING` count 0; 16 checklist bullets
    per claim with labels matching the frozen
    `wiki/nodes/verify.md` canon verbatim; verdict words spelled in
    full; header block and independence section complete (four
    isolation facts from command output, adjudicated re-based
    merge-base history, subscription history including the
    auto-wired-then-removed rows, sealed inbox UUID `07A6E4EA`);
    `## Batch ordering` closed with the strict rule stated and L576
    correctly recorded as having no batch-internal edge.
  - Fresh (e) re-read at this seat
    (`git show main.collatz.g0:math/lemmas.md`): L2 tier 2;
    L45/L229/L328/L370/L372 tier 1; zero `standing: stale` marks —
    matching every (e) section.
  - Fresh re-run by this seat (printed output read):
    `(ulimit -t 1200; tmp/venv_12_3/bin/python harness/run_all.py)` →
    `tmp/audit/12.3-audit-harness-rerun.log`, exit 0, every leg PASS —
    including L576's exhaustive j=3 boundary (20 rotation-labelled
    formal hits, 4 per rotation, 0 letter-valid), j=4/5/6 exhaustive
    no-hit enumeration (3,168 / 134,480 / 292,136 configurations), the
    planted `D_4=1` negative control, and proof_gap's nine exact
    comparisons with the planted 3.48 repair control.
  - Independent third-route verification by this seat (neither author
    nor harness code): direct Python bigint comparison reproduces
    `40^300 * 2^55 > 3^1041` AND `< 3^1044` — the needed SZ constant
    lies strictly between 3.47 and 3.48; the H2a obligation was
    re-derived by hand from the pinned declared imports ((S) 0.3
    coefficient at `_proof.md:48`, (V) −2.1 at `:51`, |theta| <= 1/12
    at `:53`) as c >= 1 + log_3(10/3) + (2.1 + 1/12) log_3 2 —
    algebraically identical to the report's
    1 + log_3(40/3) + (11/60) log_3 2 = 3.473433... > 3.47; the EIM
    coefficients reproduce exactly (A = 312900721/10000 > 31290.07,
    B = 1366035099/100000 > 13660.35) with the report's "ceilings
    remain safe" reading confirmed (3A < 93871, 3B+12 < 40994).
  - Attack surfaces anchored on the pinned bytes: `_proof.md:255-262`
    carry the 3.47/2.47 margins; `:241` heads Lemma SZ with constants
    asserted "derived from (S), (V), theta" and NO derivation
    following, machine validation finite (j = 6, 7, 8);
    `evidence/util/uniform_check.py:209-220` implements the STRONGER
    threshold `3^x >= 49 q_{j+1}` (log_3 49 ~ 3.543), confirming the
    report's finding that the code evades the prose constant; the
    author rerun log shows closure at j=5..8 only — no j=3/j=4 census,
    as the reproducibility hit states.
  - Byte fidelity: all six pinned L576 sources SHA-256-match
    `git show` of the pin. The fresh extraction now holds 3,910 files
    = 3,908 archive regular files + 1 archive symlink is excluded from
    `find -type f` + 2 `__pycache__/*.pyc` compiled into the scratch
    copy by the author rerun — judged bytes unaffected; the report's
    "3,908 regular files" is the count as printed at extraction time.
  - Radio verification: sent listing shows finding UUID `7A6B6C8E`
    (priority 6, SZ constant gap) and report-ready UUID `B4C66F0D`
    (priority 7, target `main.collatz.g0`, subject carrying all four
    per-claim verdicts in binding order), matching the record. Inbox
    still lists only sealed `07A6E4EA`; subscription table prints its
    header only.
  - Report-killer hunt: no claimed-but-unexhibited attack — the SZ-gap
    attack is a preserved runnable leg plus this seat's independent
    hand re-derivation, and the exhaustive boundary enumeration is
    preserved; no always-green leg — both new legs carry planted
    controls that flip their verdicts, the README names a concrete
    failing input per leg and explicitly states the exit-0 semantics
    (counterexample legs pass exactly when the pinned statements are
    false).
  - No tier asserted anywhere; L576's verdict is filed on the dossier
    with the underlying proposition explicitly left open; no claim id
    minted.
- **For the next step**: nothing to repair from this seat. COMMIT lands
  the surviving bytes (force-add past the machine-local `/.fractal/`
  exclude), restates the standing preamble-swap flag on the outbox
  line, and fires `node finish` — the docket is discharged.
- **Fingerprint** (recorded after all writes; exact command text ran):

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_rows/.fractal/main.collatz.g0.verify_corner_rows/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_corner_rows/.fractal/main.collatz.g0.verify_corner_rows/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input
  hash again: the claim-bearing corpus surface outside memory and the
  node tree has zero tracked diff and zero untracked files — the whole
  12.3 product lives under the node's own tree, whose post-audit
  integrity is the commissioner's to grade; `/.fractal/` in
  `.git/info/exclude` removes node-tree files from the untracked
  stream by construction).

***
