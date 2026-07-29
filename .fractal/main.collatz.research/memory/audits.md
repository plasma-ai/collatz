---
name: audits
desc: |
  The audit ledger: one entry per iteration, appended at REVIEW —
  model stamp, timestamp, iteration label, central claim, verdict
  (REFUTED / SURVIVED / UNRESOLVED / NO-OP) with concrete reason,
  and the audited-state fingerprint addendum.
tags: []
sources: []
created: 2026-07-29T13:18:34Z
updated: 2026-07-29T13:18:34Z
---

# audits

## 5.1 — 2026-07-29T13:18:06Z

**Model stamp:** Claude Fable 5 (`claude-fable-5`), the REVIEW seat.

**Central claim audited:** the subsumption verdict — the L529 dissipative
skew-product frame's entire bridge content (both directions, the price, the
sign story) is carried at tier 1 by L31(i)–(ii), L44(v), L63(i),(ii),(v),
and L189(1)–(3); consequently L585 does not mint and the lead dies as
redundant. (CONVERGE's C5 finding, RESOLVE's Settlements 1–3.)

**Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
Grounds, all first-hand this step: (1) the cited rows read verbatim from the
live `math/lemmas.md` — L29/L31/L44/L63/L189 all `proved` tier 1, and the
quoted clauses (L63(i) `n_p = n_0 M_p P_p`; L63(ii) `E_p <= 1/2 +
(1/6) log k_p`; L63(v) sign direction; L189(1) `sup_j R_j = +infinity`;
L189(2) `p^{5/6}` corridor with `e^{1/2}` analytic constant; L189(3) regime
consequence) all present as quoted. (2) The transport identity re-derived by
my own algebra: after m T-steps with r odd, the fiber coordinate is
log n_0 + r log(3/2) − (m−r) log 2 = log(n_0 · 3^r/2^m) = log(n_0 M_p) at
the C-cut k = m + r — L63's window multiplier exactly. (3) Both bridge
directions checked against the row statements: fiber-unbounded ⟹ divergence
via L63(i) (P_p ≥ 1) + L29's unbounded⟺divergent dichotomy; divergence ⟹
fiber-unbounded via L189(1) at Syracuse arrival cuts (each a T-cut with
R_j = M). (4) One computation re-run fresh by me with my own output path:
`tmp/resolve/promote/main.py` → printed the transport certificate (130
pairs), the L189 corridor replay, the C6 dichotomy legs (dense-return,
wandering intervals at word-length radii 2/3/4, {2,3}/{2,6} basis shear),
and the negation-conjugacy legs; `PASS C5 and C6 exact legs`, judged from
printed output. (5) The staged drafts carry honest scope: the two
fiber-escape readings split, the full-limit direction recorded open, RESOLVE's
sufficient-not-equivalent correction incorporated, no tier asserted above
the ledger.

Chain provenance: ATTACK (gpt-5.6-sol per pin + codex rollout; step row
carries no served-model field — recorded gap), CONVERGE (opus-5, matches
pin), RESOLVE (fable-5, matches pin); all three records stamped 5.1. All
five executables of the iteration re-ran byte-identical under three seats;
this pass's fresh re-run makes the fourth.

Secondary claims spot-checked: none refuted. RESOLVE's one recorded
disagreement with CONVERGE (the open-remainder bullet's "equivalently" —
actually sufficient-not-equivalent) verified correct by inspection of the
packing-cap direction: bounded D_k with sub-(1/6)-log growth of log n_k is
the counterexample shape.

**Fingerprint addendum (computed after all writes, 2026-07-29T13:32Z):**
token `a27874b15ae8eb8a1b2c44ef6c380aad77c30701`, from the worktree root,
exact command as run:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research/.fractal/main.collatz.research/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
