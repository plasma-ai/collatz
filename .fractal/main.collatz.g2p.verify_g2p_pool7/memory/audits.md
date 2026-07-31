---
name: audits
desc: |
  The attached AUDIT seat's verdict ledger: one entry per iteration,
  landed before COMMIT consumes it — model stamp, timestamp, iteration
  label, central product, verdict, reason, and the audited-state
  fingerprint.
tags: []
sources: []
created: 2026-07-31T13:53:04Z
updated: 2026-07-31T13:53:04Z
---

# audits

## 105.1 — report.md lots 1–2 (filed verdicts) — SURVIVED

- Model stamp: Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
- Timestamp: 2026-07-31T13:52:22Z
- Iteration label: 105.1
- Central product: the verdict-bearing report at
  `.fractal/main.collatz.g2p.verify_g2p_pool7/report.md` — lots 1
  (`goc_T1_coset_clause_and_bridge`) and 2 (`goc_period32_boundary`) filed
  `refuted-as-stated`, lots 3–6 pending with no verdict tokens — plus the
  harness under `.fractal/main.collatz.g2p.verify_g2p_pool7/harness/`.
- Verdict: **SURVIVED** — not refuted by this pass, never "verified".
- Reason, from fresh artifacts and re-runs (all printed output produced
  this AUDIT, under `tmp/audit/`):
  1. Contract check clause by clause: header block (vehicle/branch/pin/
     rooted paths) present; (a) own-words restatements; (b) 16 checklist
     items per filed lot covering all 8 canonical modes + 8 named
     patterns, n/a filed as verdicts, the two pointed-elsewhere
     disciplines addressed; (c) three weakest steps re-derived with the
     actual algebra per lot; (d) strongest attacks exhibited with
     concrete witnesses, not asserted; (e) live-ledger reads quoted
     (parent commit `612956f914b9df5efccc34c33508f15a4df57634`),
     batch-internal ordering stated (lot 2 cites failed lot 1 and
     pending lot 3); Independence section carries the four isolation
     results + empty inbox UUID log; Harness index names every path
     with exact rerun commands and the exact-arithmetic discipline;
     verdict words spelled in full, exactly one per filed lot, none in
     pending lots. Mechanical checker re-run fresh: PASS (38 headings).
  2. Load-bearing legs re-run fresh, exit 0 with the exact claimed
     summaries: lot 1 `independent_coset_bridge.py` (378 bridge blocks,
     14 patterns, 10,108 reachable-state checks, 5 proper-coset
     patterns, ord_{3^v}(2) v=1..9); lot 2
     `independent_period15_boundary.py` (census match L=15..32, 8,100
     transversal cases, brute 2^15 masks reproducing
     129/116/756/506/250/4176, zero survivors/unresolved). Both
     mutation teeth re-run fresh and exit 1 at their named failure
     points (lot 1: coset membership at (1,2,2,2,2), M=3299; lot 2:
     census falsification 1934 vs 1935) — the legs are
     exit-determining, not decoration. All five pinned author gates
     re-run green via `rerun_pinned_author_gates.py`.
  3. The verdicts' load-bearing FACTS verified from committed bytes by
     this seat directly: (i) the actual bridge page
     `shift_coordinate_constant2_kill` (sibling lead, §5 = the
     corrected periodic bridge) declares "(PT) governs the canonical
     representative unconditionally" as a STANDING HYPOTHESIS consumed
     from the out-of-batch `parity_transfer_law` lead, which has no
     live-ledger row (0 grep hits in
     `git show main.collatz.g2p:math/lemmas.md`) — lot 1's (e) failure
     is real; (ii) the criterion page's own Evidence block confirms the
     committed gates stop at the full period-15 row + period-16 census,
     with the 9–14 full sweeps and all 16–32 heavy sweeps "the campaign
     scratch records'" / "exceed any bounded gate" — lot 2's missing
     committed proof object for the period-32 product is real; (iii)
     the period-30 figures the attack cites (975,915 exact pairs,
     233,539,848 candidate orbits) are on the frozen page (line 210);
     (iv) `periodic_conductor_order_import` has no numbered §5 — the
     PLAN's bridge-page misidentification was real, and EXECUTE
     disclosed it in the report header and audited the semantic
     dependency instead of silently substituting or papering.
  4. Verdict-word logic audited: both `refuted-as-stated` tokens rest
     on the contract's own rules — (e)'s "a tier-0 load-bearing
     citation fails the claim's audit outright" and the mission's
     "unproved load-bearing step" success criterion — with each verdict
     sentence honestly separating what survived (the conditional coset
     algebra; the full period-15 row and procedure) from what fell (the
     stated products at their commissioned strength). The report
     exhibits real attacks that failed and names why; it is not void.
  5. Fence check: tracked diff touches only
     `.fractal/main.collatz.g2p.verify_g2p_pool7/memory/_index.md`;
     all untracked files live under the node tree; no `math/`, `wiki/`,
     `helm/` writes; subscriptions empty; inbox 0 total, seal intact.
- Note for the next PLAN (not a defect in this product): the lot-1
  section of the 105.1 plan misnamed the bridge page
  (`periodic_conductor_order_import`); the report's header carries the
  dual reading. Future lot briefs should name subjects from the frozen
  Dependencies blocks, verified at PLAN time.
- Fingerprint (audited-state token, recorded after all writes):
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-stream hash,
  correct here: every product of this iteration lives under the node
  tree, which the token excludes by design, so the corpus claim-bearing
  surface is certified untouched. Exact command run from the worktree
  root:

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool7/.fractal/main.collatz.g2p.verify_g2p_pool7 && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool7/.fractal/main.collatz.g2p.verify_g2p_pool7/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool7/.fractal/main.collatz.g2p.verify_g2p_pool7/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 105.2 — report.md lots 3–4 (filed verdicts) — SURVIVED

- Model stamp: Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
- Timestamp: 2026-07-31T15:05:48Z
- Iteration label: 105.2
- Central product: the verdict-bearing report at
  `.fractal/main.collatz.g2p.verify_g2p_pool7/report.md` — lot 3
  (`goc_T7_phase_cover_P1`) and lot 4 (`L647`) filed
  `refutation-failed`, lots 5–6 pending with no verdict tokens — plus
  the new harness trees `harness/lot3/` and `harness/lot4/`.
- Verdict: **SURVIVED** — not refuted by this pass, never "verified".
- Reason, from fresh artifacts and re-runs (all printed output produced
  this AUDIT, under `tmp/audit/`):
  1. Contract check clause by clause: the 38-heading skeleton intact;
     exactly one full-spelled verdict token per lot 1–4, zero in lots
     5–6; checklists 1–16 per filed lot covering the contract's
     canonical modes + named patterns with n/a filed as verdicts; (a)
     restatements verified FAITHFUL against the frozen bytes read this
     seat — §9b's (T7) statement, the all-`r` stabilization at
     `r = 1 + v_3(S)`, the ceiling (`g | S ≤ 3L`; `g > L` ⇒ `g = S` or
     `S/2` when `S > 2L`), Lemma P1 at `m = ℓ^e` with degree `mφ(m)`
     and density its reciprocal (`1/(S(S−1))` at prime `S`), the
     expected-breaking-primes paragraph correctly classified as the
     page's own express heuristic; L647's conventions/hypotheses-bank/
     mechanisms/monotonicity/two-directions restated whole. Weakest
     steps re-derived with actual algebra (Z_2 block expansion; order
     lcm formula; generator argument + `x^m − 3` irreducibility incl.
     `ℓ = 3` and the Capelli `4 | m` case; A1 negative-translate
     no-wrap; nesting/stabilization; both directions). Mechanical
     checker re-run fresh: 4 PASS lines. The checker's diff inspected:
     only the FILED_LOTS 2→4 bump, not weakened.
  2. Load-bearing legs re-run fresh by this seat, exit 0 with the exact
     claimed summaries: lot 3 `independent_t7_cover.py --max-period 26`
     (subtotal 92,671 classes / 70,081 (T7)-killed, per-period counts
     matching the frozen §1 table), `independent_p1_splitting.py
     --prime-bound 20000` (three frozen P1 instances residue 1; split
     counts 115/51/17/7 among 2,260 unramified for ℓ = 5,7,11,19 with
     exact-Fraction density comparisons), `independent_no_exact_rows.py
     --periods 27,31` (1,914 and 456,064 pairs, zero exact-needed),
     pinned `t7_main.py` (129/116, the 91-class prime-S layer, full
     period-15 row); lot 4 pinned `main.py` (exit 0, five legs) and
     `independent_anchor_coordinate.py` (526,287 words / 2,662,854
     block prefixes / 10,501,048 parity letters, all mechanisms). All
     four mutation teeth re-run fresh and exit 1 at their named failure
     points (116→117 census; 0→1 exact pairs; P1 residue 1→2 expected;
     one-unit deposit) — every leg is exit-determining and compares
     independent computation against FROZEN constants.
  3. Custody verified: both pinned drivers' SHA-256 match
     `git show 9b36b5b9:<path>` exactly (`2f228a11…` for `t7_main.py`,
     `7ba63303…` for L647's `main.py`). The preserved
     `independent_t7_cover_L32.log` rows for L = 27–32 match the frozen
     table column-for-column (patterns/classes/(T7) classes), so the
     verdict's "every T7 table column through 32" is backed by a
     preserved 501 s run whose shared rows this seat reproduced fresh
     through 26.
  4. (e) legs verified: live parent ledger read at commit
     `612956f914b9df5efccc34c33508f15a4df57634`; L10/L115/L325/L379/
     L577/L683 all tier 1 as the report states; the frozen L647 prose's
     "L577(C)(D) tier 0" vs the ledger's tier-1 row is a real dual
     reading resolved conservatively per the sentinel; lot 3's (e)
     honestly fences the failed lots 1–2 (no revival of the period-32
     boundary product; the stronger reading is explicitly filed as NOT
     passing (e)). Verdict-word logic sound: both `refutation-failed`
     tokens rest on exhibited attacks that failed, with real
     structurally disjoint legs (FKM necklaces + suffix-sum + Brent rho
     vs the author's method; parity-prefix enumeration + extended
     Euclid + direct T simulation vs block products; a no-walk leg for
     the zero-exact rows).
  5. Fence check: tracked diff touches only node-tree files
     (`check_report_contract.py`, `report_contract_check.log`,
     `memory/`, `report.md`); untracked additions all under
     `harness/lot3/`, `harness/lot4/`, `plans/`; no `math/`, `wiki/`,
     `helm/` writes; subscriptions empty; inbox 0 total, seal intact;
     Independence section carries the four 105.2 isolation results +
     empty UUID log consistent with `memory/isolation_log.md`.
- Fingerprint (audited-state token, recorded after all writes):
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-stream hash,
  correct here: every product of this iteration lives under the node
  tree, which the token excludes by design, so the corpus
  claim-bearing surface is certified untouched. Exact command run from
  the worktree root:

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool7/.fractal/main.collatz.g2p.verify_g2p_pool7 && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool7/.fractal/main.collatz.g2p.verify_g2p_pool7/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool7/.fractal/main.collatz.g2p.verify_g2p_pool7/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 105.3 — report.md lots 5–6 (filed verdicts, docket complete) — SURVIVED

- Model stamp: Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
- Timestamp: 2026-07-31T15:52:08Z
- Iteration label: 105.3
- Central product: the verdict-bearing report at
  `.fractal/main.collatz.g2p.verify_g2p_pool7/report.md` — lot 5
  (`L582_record`) and lot 6 (`L643_L646`) filed `refuted-as-stated`,
  completing all six docket lots — plus the new harness trees
  `harness/lot5/` and `harness/lot6/`, the six-lot contract checker, the
  completed Independence and Harness-index sections, and the parent
  summary draft `tmp/verdict_summary_105.3.txt`.
- Verdict: **SURVIVED** — not refuted by this pass, never "verified".
- Reason, from fresh artifacts and re-runs (all printed output produced
  this AUDIT, under `tmp/audit/`):
  1. Contract check: the checker re-run fresh printed all four PASS
     lines (38 exact H2 headings; exactly one full-spelled verdict token
     per lot 1–6; checklists 1–16 per lot; every harness path indexed
     and existing). The report diff touches only the header's
     frozen-reads list, the lots 5–6 PENDING bodies, one
     Independence sentence, and the Harness-index additions — lots 1–4
     verdict bodies untouched. The 16 checklist items map onto
     `wiki/nodes/verify.md`'s 8 canonical modes + 8 named patterns with
     n/a filed as verdicts; the summary draft has six lines, lots 1–2
     first, tokens matching the filed verdicts exactly.
  2. Lot 6's decisive attack INDEPENDENTLY RE-DERIVED by this seat: a
     fresh script written from the frozen L645 statement text alone
     (`tmp/audit/audit_head137_t1.py`, no shared code with the harness)
     reproduces the full head-137 l=2 trace — T1 HOLDS on all six
     pre-event transitions, the first margin event fires at epoch 6 with
     m = −1 and eta_6 = 561/512 (matching the author's own event of
     record), and T1 FAILS on the 6→7 transition: formula 6535/6144 vs
     actual eta_7 = −30655/2048 (companion's legal gap is 1, forced by
     24625 ≡ 1 mod 9; the recurrence needs 2). The frozen statement
     carries NO pre-event fence on T1 and its "head does not appear"
     clause falls with it. The frozen gate's `walk()` (read from pinned
     bytes) breaks at the first event — and the pinned gate re-run fresh
     by this seat still exits 0, confirming the coverage-gap diagnosis:
     the gate passes while T1 is false in the region it never visits.
  3. Lot 5's record finding verified from pinned bytes directly: the
     frozen `evidence/verify/` tree contains exactly four files (no
     verdict-bearing report, no grading record), and the frozen card's
     tier paragraph itself admits "The grading record is incomplete:
     ... the second grader is unnamed, and no durable pass/void grading
     record accompanies the move". The verdict honestly separates the
     surviving theorem: this seat re-ran fresh the pinned author gate
     (502/502 + primitive-root certificate at O = 3039, exit 0), the
     keeper gate against the reconstructed `dc7eab8c` pin (9/9 over
     2,036 words; regenerated table SHA-256 `aa36d1fd…` byte-identical
     to the recorded hash), and both record pins resolve.
  4. Load-bearing independent legs re-run fresh, exit 0 with the exact
     claimed summaries: lot 6 `independent_wall_chain.py --t-max 14
     --family-t-max 48` (finding line verbatim; 69,904 recurrence words,
     501 forward prefixes with 55 genuine events, 12 family members);
     lot 5 `independent_l582_record.py --max-length 9 --sample-length 12`
     from a fresh pin extraction (1,013 exhaustive words, 34 length-12
     samples, max E = 177,159). Both mutation teeth re-run fresh exit 1
     at their named failure points (event epoch 6 ≠ 7; carry-mutation
     parity mismatch at N = 1) — the legs are exit-determining. Pinned
     L646 gate also re-run fresh: all legs passed (the surviving-fragment
     fences are real).
  5. (e) legs verified fresh: `git rev-parse main.collatz.g2p` still
     `612956f914b9df5efccc34c33508f15a4df57634` — audit-time and
     filing-time reads coincide; L260 proved tier 2, L582 tier 1, L247
     and L643–L646 tier 0, exactly as filed; no row moved, dual readings
     correctly confined to the strict-vs-charitable L247 readings, and
     the lot-6 verdict does not depend on the contestable strict-L247
     point (the batch fails through the exhibited T1 refutation under
     both readings). Fence check: tracked diff and untracked additions
     all under the node tree; no `math/`, `wiki/`, `helm/` writes;
     subscriptions empty; inbox 0 total, seal intact; summary radio
     correctly deferred to COMMIT (not yet sent — `fractal radio sent`
     shows no 105.3 send).
- Note for COMMIT: the send precondition is met — this verdict is
  SURVIVED, so the six-line summary at `tmp/verdict_summary_105.3.txt`
  goes to `--parent` at priority 6 this iteration, per the plan.
- Fingerprint (audited-state token, recorded after all writes):
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-stream hash,
  correct here: every product of this iteration lives under the node
  tree, which the token excludes by design, so the corpus claim-bearing
  surface is certified untouched. Exact command run from the worktree
  root:

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool7/.fractal/main.collatz.g2p.verify_g2p_pool7 && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool7/.fractal/main.collatz.g2p.verify_g2p_pool7/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool7/.fractal/main.collatz.g2p.verify_g2p_pool7/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
