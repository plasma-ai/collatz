---
name: audits
desc: The attached AUDIT seat's verdict ledger — one entry per iteration, appended at verdict time, fingerprint last.
tags: []
sources: []
created: 2026-07-30T02:35:48Z
updated: 2026-07-30T02:35:48Z
---

# audits

## 30.1

- **Model stamp:** Claude (Fable 5), attached AUDIT seat.
- **Timestamp:** 2026-07-30T02:35:48Z.
- **Label:** 30.1.
- **Central product:** the verdict-bearing pooled report `$NODE_DIR/REPORT.md`
  carrying two filed verdicts — Lot 1 (L565) `refuted-as-stated`, Lot 5 (L582)
  `refutation-failed` — with preserved harnesses `harness/l565/verify_l565.py`
  and `harness/l582/verify_l582.py` and the witness table
  `harness/l582/completion_table.jsonl`.
- **Verdict: SURVIVED** — not refuted by this pass. Reason, from fresh re-runs
  in `tmp/audit/`, never recorded output:
  - Contract check clause by clause, both delivered lots: header block
    (vehicle/branch/pin/rooted paths/batch order) present; (a) restatements in
    the verifier's own words; (b) all 8 canonical + 8 named checklist items
    each carrying a filed verdict, pointed-elsewhere disciplines handled under
    their home pages; (c) three weakest steps re-derived per lot (Lot 5's
    primitive-root and tail derivations verified sound; Lot 1's exact
    fractions 41/1250, crossover j=31 recomputed independently); (d) strongest
    attacks exhibited in preserved code, not asserted; (e) dependency checks
    against the live ledger with dual reading filed for Lot 1. Verdict words
    spelled in full, exactly one per delivered lot; 18 PENDING stubs for Lots
    2–4 (in-plan); 32 mandated headings.
  - Fresh frozen-byte extraction (own `git archive` into `tmp/audit/`)
    confirmed the Lot 1 verdict's textual pillars: `status: proved`,
    `tier: 0`, universal (KS-MASS) statement, `depends_on` L536–L539, all
    four doors `status: open`, and the card's own line "The composite has
    never been written as ONE verified argument".
  - Load-bearing legs re-run fresh, judged by printed output: L565 harness
    24/24 PASS + `FINDING CONFIRMED`, exit 0; its negative control
    `FINDING NOT REPRODUCED`, exit 1 (verified unpiped). L582 harness 9/9
    PASS over 2,036 words, exit 0, regenerated JSONL SHA-256
    `aa36d1fd8689fe03b6017ab76713f28b25851bc651b56c481105c2e1709fde77`
    byte-identical to the preserved product; its negative control prints the
    injected N=1 carry mismatch and exits 1. Both author-evidence rerun
    commands validated verbatim (15/15; 502/502 + O=3039), exit 0.

  - Countermodel arithmetic recomputed independently in exact arithmetic:
    ceil(6637·40/10000) = floor(6309·40/10000)+2 = 27 (strict comparison
    fails at the proxy level at j=40) and the abstract tail term exceeds
    83/250 (divergent mass), confirming the exhibited entailment
    countermodels.
  - Independent live-ledger read: parent at
    `c194372133602612a412d3101d74840c0a661b7d`, ledger SHA-256
    `5848a86fab1a44bf4ca085ceb35a49739ee94e7363a5f33e61fd78ff4449f63e`
    (matches the report); tiers confirmed L325/L330/L343 = 1,
    L341/L536/L537/L538/L539/L565/L582 = 0, L260 = 2, no stale marks — the
    Lot 1 (e) failure and Lot 5 (e) pass are both correctly graded.

  - Report-killer hunt: no claimed-but-unexhibited attack (both re-ran); no
    decoration leg (both negative controls exit 1 and each leg's failing
    inputs are named). Fences held: tracked tree clean outside the node dir;
    `math/`, `wiki/`, `helm/` untouched; no merge; inbox sealed (0 messages,
    re-listed this step); subscriptions empty.

- **Fingerprint (audited-state token, recorded after all writes):**
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-surface hash: the
  tracked project diff (memory and node tree excluded) is empty and no
  untracked project files exist outside the node tree. Exact command run:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool2/.fractal/main.collatz.g2p.verify_g2p_pool2/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool2/.fractal/main.collatz.g2p.verify_g2p_pool2/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## 30.2

- **Model stamp:** Claude (Fable 5), attached AUDIT seat.
- **Timestamp:** 2026-07-30T03:19:09Z.
- **Label:** 30.2.
- **Central product:** REPORT.md's two newly filed verdicts — Lot 4 (L568)
  `refuted-as-stated`, Lot 3 (L567) `refuted-as-stated` — with preserved
  harnesses `harness/l568/verify_l568.py` and `harness/l567/verify_l567.py`,
  the statement/warrant attack artifacts under `tmp/execute/`, and the
  updated header block, Independence section, and Harness index.
- **Verdict: SURVIVED** — not refuted by this pass. Reason, from fresh
  re-runs in `tmp/audit/30.2/` and fresh command output, never recorded
  exit codes:
  - Contract check clause by clause, both lots: (a) restatements in the
    verifier's own words; (b) all 8 canonical + 8 named checklist items
    verdicted per lot, pointed-elsewhere disciplines handled under their
    home rules; (c) three weakest steps re-derived per lot — I re-derived
    the rider arithmetic myself (mod-3/mod-8 kill of 3^{2k} = |2^A − 3^K|;
    LTE giving ord_{3^{2k}}(2) = 2·3^{2k−1} hence index 3; the sieve lemma's
    minimality contradiction; the zero-run/z_max dictionary) and all are
    sound; (d) strongest attacks exhibited in preserved artifacts, not
    asserted; (e) dual-reading dependency checks against the live ledger.
    Verdict words spelled in full, exactly one per newly filed lot; Lot 2's
    six PENDING stubs intact per the plan's fence; 32 mandated headings
    stand.
  - Every quoted textual pillar verified against a fresh `git archive`
    extraction into `tmp/audit/30.2/`: L568's statement asserts the
    reduction "exactly and bidirectionally" and the transport/nine-minima
    clauses while its own standing paragraph reads "the scope fences do not
    yet overlap cleanly", its roadmap reads "the full-period-to-windowed
    transport corollary unwritten", and its evidence card reads "This leg
    certifies exactly the elementary identity layer" with the composed
    clauses excluded; the float conjunct `int(math.log2(d_mod / m_c))`
    sits in `evidence/main.py` against the card's "Exact integer arithmetic
    in every verdict" (correctly scoped in the report as false-negative-only
    beside the exact bracket). L567's "are ONE object" clause coexists with
    its rider's "only as residual NAMING ... not as an identity" and
    "neither exists in this corpus", and `doors/identity_weld/` is
    `status: open`.
  - Load-bearing legs re-run fresh, judged by printed output: author L568
    `main.py --quick` 8/8 PASS exit 0; independent L568 quick (13,230 unit
    pairs exhaustive, (19,12)+ coset m=1 confirming the principal-coset
    pin) exit 0; the indexed FULL rerun command verbatim — including the
    (27,17) rung, period 1,001,140 per sign = the report's 2,002,280
    digits — exit 0; L568 negative control detects its corrupted digit;
    independent L567 leg (523,776 pairs, 344,405 expulsion scales, 104,661
    S-unit cells, subgroup index 3 at k = 1..5, 125-byte L566/L567 rider
    byte-identity) exit 0; L567 negative control detects its valuation
    mutant. Both controls are real mutants: each returns 1 with a printed
    FAIL if detection does not fire — no decoration legs. The l568 harness's
    only `math.` use is `math.gcd` — exact.
  - Independent live-ledger read at audit time: L402/L543/L544/L545/L568
    tier 0, L548 tier 1, and zero ledger rows for L385/L406/L408/L409/L410 —
    matching both (e) sections; batch ordering (L568 before L567) stated in
    the header and honored.
  - Report-killer hunt: no claimed-but-unexhibited attack (attack artifacts
    exist with substance and every quoted line reproduced from frozen
    bytes); no decoration leg (above). Fences held: tracked changes only
    under the node tree; `math/`, `wiki/`, `helm/` untouched; no merge;
    inbox re-listed this step — 0 messages, no UUIDs to log, seal intact;
    subscriptions empty.
- No label corrections owed: no tracked text overstates the evidence.
- **Fingerprint (audited-state token, recorded after all writes):**
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-surface hash: the
  tracked project diff (memory and node tree excluded) is empty and no
  untracked project files exist outside the node tree. Exact command run:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool2/.fractal/main.collatz.g2p.verify_g2p_pool2/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool2/.fractal/main.collatz.g2p.verify_g2p_pool2/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
