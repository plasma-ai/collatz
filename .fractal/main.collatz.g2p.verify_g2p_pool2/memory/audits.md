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
