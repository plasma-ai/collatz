---
name: audits
desc: Per-iteration audit verdicts on this node's central products — model stamp, timestamp, iteration label, product, verdict, fingerprint.
tags: []
sources: []
created: 2026-07-31T04:06:24Z
updated: 2026-07-31T04:06:24Z
---

# audits

## Claude (Fable 5) — 2026-07-31T04:06:24Z — 81.1

**Central product:** the wave-1 verdict-bearing report
`report/report.md` (rows C0CHAIN, PROPW, PSILOCK, THMQ, each filed
refuted-as-stated) with the preserved harness `harness/` and the author
evidence re-runs under `harness/author_reruns/`.

**Verdict: SURVIVED** — not refuted by this pass.

Reasons, from my own fresh artifacts (scratch `tmp/audit/`):

- Contract check against `wiki/nodes/verify.md` clause by clause: parts
  (a)–(e) present per row; all 16 checklist items (8 canonical modes + 8
  named patterns) quoted verbatim per row with n/a filed as verdicts; the
  two pointed-elsewhere disciplines correctly absent from (b); header block
  and independence section complete (four isolation facts, inbox UUID log
  [none], subscription check); batch ordering present with pending rows
  named; verdict words spelled in full; no self-tier assertion.
- Fresh pin re-extraction (`git archive 879fe71b… | tar -x` into
  `tmp/audit/pin`, 58 files) confirms every attacked display in the frozen
  bytes: the unfenced `K(w↾N) ≤ log₂(M+1) + a·log₂N` (wall line 108, no
  N ≥ 2 fence on the page); the Ψ_desc row's "proved" unfenced coding
  inequality (door line 249); PROPW's `2d_i + 2 ≤ K` fence (line 158) and
  false equality `0.3·K²/8 − K = K²/26.7 − K` (line 163); PSILOCK's proof
  opening "L601's cylinder identity … gives" (line 258) and the
  "exactly the face L579 excludes" / "closes the LOCK axis" sentences;
  THMQ's `1.04·(25K²)^{1/3}` intermediate (line 267) and the "≈ 4.1K²/
  ≈ 16.3K²" approximate summation (lines 252–253).
- Independent arithmetic re-checks passed: 3·267 = 801 ≠ 800 (the equality
  is false, the inequality direction safe); (26/25)³ = 17576/15625 < 9/8
  (1.04 is not an upper bound for (9/8)^{1/3}); 225·20³ = 1,800,000 <
  8·61³ = 1,815,848 (the 3.05 repair is safe); corrected two-zero count at
  K = 2q is q(q−1)/2 − 10 = K²/8 − K/4 − 10 < K²/8 (the off-by-one is NOT
  benign for the displayed family alone — the repair needs the added
  one-zero family); at N = 1, R_1 = 0 the filed right side is 0 while
  prefix-free universality forces K ≥ 1.
- The L601 grounds are contractually sanctioned: report-contract (e) reads
  "a tier-0 load-bearing citation fails the claim's audit outright";
  live parent ledger holds L601 at proved|0; PSILOCK's dual reading is
  filed per the when-in-doubt clause. L579's pinned row requires a
  consecutive window with bounded gaps AND bounded banks, confirming the
  Observation-Z/consequence overreach finding.
- Load-bearing evidence re-run fresh by me:
  `python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/run_all.py`
  printed `LEGS=4 FAILURES=0` (full stdout `tmp/audit/run_all_audit.out`),
  with each leg's named failing input printed (C0CHAIN N=1/R_1=0 +
  zero-carry + non-strict-threshold mutations; PROPW d=4,K=10,offset=0 +
  constant-depth mutation; PSILOCK divisor-5 mutation at seed 27; THMQ
  1.04 catch + 0.7K² rejection + witness-substitution rejection) and the
  standing 2^N−1/2^N−3/2^N−5 family present. No decoration leg found; no
  claimed-but-unexhibited attack found. Both priority-9 findings radios
  (`6C27FD67`, `8591C46C`) verified present in `fractal radio sent` with
  bodies matching the report.

Minor non-refuting notes: (1) the report's C0CHAIN (a) quote elides the
pinned label suffix "tier 0." from "(W2) (candidate proof, tier 0.)"
without an ellipsis — part (a) is own-words restatement, so not voiding;
(2) C0CHAIN (e) treats W2's proof as riding on L601 although the pinned
parenthetical offers an L601-free equivalent route for the asymptotic
conclusion — the report already records that the conclusion survives
repair, and the N=1 counterexample ground is independent and sufficient,
so the verdict is unaffected.

**Fingerprint (audited-state token, recorded after all writes):**
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-input hash, correct
by design: all wave-1 products live under the node's own excluded seed
tree, so the claim-bearing corpus surface is untouched. Exact command run:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_demand_cluster/.fractal/main.collatz.g1.verify_demand_cluster/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_demand_cluster/.fractal/main.collatz.g1.verify_demand_cluster/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

(`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_demand_cluster/.fractal/main.collatz.g1.verify_demand_cluster`.)

***
