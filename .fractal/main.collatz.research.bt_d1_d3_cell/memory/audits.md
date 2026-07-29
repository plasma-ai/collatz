---
name: audits
desc: |
  The node's REVIEW audit ledger: one entry per iteration — model stamp,
  timestamp, iteration label, central claim, verdict
  (REFUTED/SURVIVED/UNRESOLVED/NO-OP) with the concrete reason, and the
  audited-state fingerprint appended as the entry's one addendum.
tags: []
sources: []
created: 2026-07-29T15:07:21Z
updated: 2026-07-29T15:07:21Z
---

# audits

## 8.1 — D1–D3 enrichment build-and-adjudicate

Model stamp: Claude Fable 5 (`claude-fable-5`), REVIEW, node
`main.collatz.research.bt_d1_d3_cell`, iteration 1.
Timestamp: Wed Jul 29 15:06:50 UTC 2026.

**Central claim audited.** The interface-level obstruction assembled by the
chain (ATTACK C1 → CONVERGE Lemmas 1–4 / Theorem O and O′ → RESOLVE R1): the
germ displacement telescopes (D = n_r − M·n_0, so a closed germ's fixed point
IS its base vertex), and consequently the recorded D1→D3 transport interface,
read name-blind on its cyclic part, is exactly the set of realized cyclic
parity words plus the single global bit sign(c) — every invariant factoring
through it is component-partition-determined in word coordinates, killing the
K1/K2/K3 candidate stack wholesale (verdict line ALL KILLED; cell not
unilaterally declared dead).

**Verdict: SURVIVED.**

Reason, concretely: (1) all three records stamped `8.1` with model stamps
matching the deployed step pins; (2) fourth byte-exact reproduction of the
attack driver run fresh this pass in `tmp/review/repro/` and judged by printed
output (`ALL CHECKS PASS`, verdict `ALL KILLED`, audit `160` determinant
evaluations PASS; sha256 of the recheck JSON byte-identical `b17767…44c82d`);
(3) C1's induction walked independently (single-edge identity
d_i = n_i − m_i·n_{i−1} exact because a class transposition's germ carries the
whole class; telescoping is one line) — no gap; (4) a refutation probe written
fresh this pass (`tmp/review/repro/review_probe.py`, no shared code or
conventions, broader realization criterion, window L ≤ 11 both signs)
independently confirmed ρ_w > 0 for k ≥ 1, the end-bit formula
sign(x_c) = sign(c)·sign(2^E − 3^k), rotation-class coherence, and exact twin
realized-word-set equality — 0 failures on all four checks.

**Defect found (D5, statement precision; recorded, corrected in the drained
prose, not load-bearing).** The probe realizes POWER words too (the −1 loop
realizes (1), (1,1), (1,1,1), …: 20 rotation classes map to 5 cycles at
c = +1, L ≤ 11), so RESOLUTION's consequence sentence and the staged prose's
"map from components carrying a cycle to realized rotation classes is a
bijection" hold only for PRIMITIVE words (word length = cycle length) — the
unqualified map is not even single-valued. RESOLVE's own check code already
filters primitives (`len(cyc) != E` guard in `lemma3_injectivity.py`), so the
check is sound and only prose overstates; "at most one realization per word"
and "every component-local datum is a function of the cycle word" are
unaffected, hence Theorem O′ and R1 stand. Same defect class as RESOLVE's D1
(k ≥ 1 qualifier). Corrected in the memory copies of the walling prose; the
detached records stand as evidence, uneditied per the record law.

Chain defects inherited and verified handled: D1 (k ≥ 1 qualifier — staged
fix present), D2 (vacuous assert — replaced by a real check, re-run green),
D3 (duplicated block — absent from resolve-staged prose), D4 (stale frontier
paragraph — corrected in resolve-staged door note). ATTACK model attribution
gap (empty step-row metadata) stands radioed to the parent by CONVERGE.

**Fingerprint addendum.** Audited-state token
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the claim-bearing surface outside
the node tree and memory is empty: this iteration files nothing into the
project by design — the product is drained to node memory, the filing is the
chartroom's). Command run, byte-exact, from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.bt_d1_d3_cell/.fractal/main.collatz.research.bt_d1_d3_cell`:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.bt_d1_d3_cell/.fractal/main.collatz.research.bt_d1_d3_cell/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.bt_d1_d3_cell/.fractal/main.collatz.research.bt_d1_d3_cell/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
