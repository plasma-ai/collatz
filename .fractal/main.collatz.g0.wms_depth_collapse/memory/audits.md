---
name: audits
desc: |
  REVIEW audit ledger — one entry per iteration: model stamp, timestamp,
  iteration label, central claim, verdict (REFUTED / SURVIVED /
  UNRESOLVED / NO-OP) with concrete reason, and the audited-state
  fingerprint addendum.
created: 2026-07-30T05:37:35Z
updated: 2026-07-30T05:37:35Z
---

# audits

## 32.2

**Model stamp:** Claude Fable 5 (`claude-fable-5`), REVIEW seat, attached.
**Timestamp:** Thu Jul 30 09:13:52 UTC 2026.
**Central claim audited:** C1, the conditional uniform selector theorem as
STAGED to file (`tmp/resolve/promote/door_pages/selector_theorem.md`,
digest `925634a3…`): for every convergent level j >= 8 and depth
3 <= r <= j-2 with gcd(D_r, D_j) = 1 (H2), the finite tie datum (H4), and
the exact ladder conditions (W) N = 2(p_{r+1}-p_r)-b-23 >= 0 with
2^N q_{r+1}^4 > (q_j(q_j+q_{j+1})9^{m-2})^4 and (G) q_j > 2^{m+1}, the
single-parameter selector A = min{a >= 2 : 3^{a+1}|D_j| > 2^{b+5}K_{r,j}},
B = 2A, C = 3A with the disjoint total rule F_0/F_3/F_2/F_1 satisfies all
three UC_mS(j,3) clauses — 0 < |C'| < |D_j|, D_j !| rho(w') — for every
letter-valid interior three-unit configuration (candidate proof,
author-recorded, tier 0).
**Verdict: SURVIVED** (not refuted by this pass — hygiene, not a tier).
Concrete basis: (1) this seat's fresh re-run of the byte-verified staged
certifier against the STAGED statement bytes in `tmp/review/32.2/`
(digests matched the manifest before running) — printed output read:
`SELECTOR CERTIFICATION PASSED`, 11/11 families and the dossier's five
triples at every level, 797/797 + 4x120/120 controls, `kill tests: 5/5
PASS`, EXIT=0 — the certifier's fourth independent reproduction and the
first against the staged bytes outside RESOLVE's mock; (2) this seat's
own independent recomputation (`review_independent_check.py`, own code,
sixth implementation lineage: CF digits certified by an exact
Stern-Brocot 2^p-vs-3^q walk, never a pinned list) — q_0..q_14 confirmed
(q_9 = 15,601, independently corroborating C5's FAILED constant), the
words/heights identities, L618(i) exact at (r,j) = (6,8) with b = 567,
all five selector triples reproduced from rule (A) alone, (W)/(G) with
N = 212/21,544, and the F_0.base chain (height slack 2^{E_A} > 3^{A+1}/4,
E_A = 102, plus the rule-(A) closure 4K·2^{b+3} < 3^{A+1}|D_8|) —
`REVIEW INDEPENDENT CHECK PASSED`; (3) this seat's hand walk of the
valuation-witness trichotomy (u_1 = u_2 forces adjacent seams
double-decrementing a letter of value 1 to -1, letter-invalid; unique
3-adic minimum off the S_3 = tau slice; the slice closed by (H4)) — no
disagreement with the dossier or CONVERGE's item 10; (4) one defect found
by this audit was in this seat's OWN scratch walker (run-length alignment
dropping a_1) — repaired with the a_1 = 1 bracket 8 < 9 made explicit;
no defect found in the audited product. Both inherited records valid
(`32.2` stamps; CONVERGE `claude-opus-5` and RESOLVE `claude-fable-5`
match the deployed step pins). Inherited findings honored: (H1)
scoping-only and the r-notation parenthetical are IN the staged
statement; the FAILED `q_9 = 15,426` constant reaches no staged byte
(adversarial_audit.md not staged); C6's obstruction-direction downgrade
is superseded by the staged depth_reach page.

**Fingerprint addendum (computed after all 32.2 REVIEW writes):**
token `0a4e599b075f5e069eca41c2fd806606fe223b75` — the claim-bearing
surface is the filed verdict package: the tracked door/`_index` diffs
(four manifest-D edits + `wiki update` link-row regeneration) and the
untracked six door pages, six checkers, and six report snapshots; every
other write lives in the excluded memory wiki or node tree. Exact
command run, from the worktree root:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.wms_depth_collapse/.fractal/main.collatz.g0.wms_depth_collapse/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.wms_depth_collapse/.fractal/main.collatz.g0.wms_depth_collapse/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 32.1

**Model stamp:** Claude Fable 5 (`claude-fable-5`), REVIEW seat, attached.
**Timestamp:** Thu Jul 30 05:34:14 UTC 2026.
**Central claim audited:** the exact j = 8 finite frame rule R_8 — four
cases F_0/F_3/F_2/F_1 at depth r = 6 (m = 2), gcd(D_6, D_8) = 1, base
kept whole as K_{6,8}, one-step trades, every normalized monomial
< |D_8|/4 and C' != 0 by explicit valuation witnesses, hence
D_8 does not divide rho(w') for every letter-valid interior three-unit
configuration at j = 8 (candidate proof, author-recorded, tier 0).
**Verdict: SURVIVED** (not refuted by this pass — hygiene, not a tier).
Concrete basis: (1) this seat's own fresh re-run of
`rule_certify_j8.py` (digest `6f8bded1…` matched before running) into
`tmp/review/` — EXIT=0, report canonically identical to the booked
`rule_certify_j8_output.json`, `failures: []`, endpoint rows
599/291/84,588/27,342, 600/600 LCG + 4,449/4,449 structured rebuilds,
zero self-check failures — the fourth independent reproduction (ATTACK,
CONVERGE, RESOLVE, REVIEW); (2) this seat's own re-derivation of the
load-bearing steps: the Delta-rho seam-move formula (confirming
u_i = E_{S_i} - [d_i = -1] and CONVERGE's off-by-one finding against the
committed instrument convention), the m_2/m_3 minima table, the F_2
Archimedean bound row, and the F_2 unique-3-adic-minimum witness —
no disagreement found; (3) both inherited records valid (`32.1` stamps,
model stamps matching the deployed CONVERGE/RESOLVE pins). The verdict
is conditional on CONVERGE's mandatory statement repair (move-line
convention `(e_{S_i}, e_{S_i+1})`; tie-argument `e_{S_2} = 1`), which
this seat confirmed independently and applies in the staged dossier
this same step — the mathematics, terms, code, and numbers are
unaffected by the repair.

**Fingerprint addendum (computed after all 32.1 REVIEW writes):**
token `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-surface
hash: tracked project diff empty; every untracked file lives under the
excluded node tree — this iteration filed nothing into the corpus by
design, per the plan's continuation). Exact command run, from the
worktree root:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.wms_depth_collapse/.fractal/main.collatz.g0.wms_depth_collapse/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.wms_depth_collapse/.fractal/main.collatz.g0.wms_depth_collapse/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
