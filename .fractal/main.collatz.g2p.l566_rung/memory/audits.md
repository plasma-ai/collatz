---
name: audits
desc: |
  REVIEW's audit ledger: one entry per iteration -- model stamp,
  timestamp, iteration label, central claim, verdict
  (REFUTED/SURVIVED/UNRESOLVED/NO-OP) with reason, and the
  audited-state fingerprint appended after all writes.
created: 2026-07-29T18:45:28Z
updated: 2026-07-29T18:45:28Z
---

# audits

## 13.1

Model: claude-fable-5 (REVIEW seat; session identity states Fable 5).
Timestamp: 2026-07-29T18:45:03Z. Label: 13.1.

**Central claim audited**: the rung-quantifier determination — no consumer
clause demands Q1 (L568 MISSING and L567 CONSEQUENCE are first-increment
consumers one rung satisfies; L566 DEEP/REDUCTION fix no rung quantifier);
Q3U with quantifier order ∃k\*,Θ ∀O is the weakest potentially sufficient
kill form; Q2 splits into Q2F/Q2-infinite; every reading owes the same four
base debts; both surcharge bridges are not-yet-stateable ahead of the
depth-to-rung weld.

**Verdict: SURVIVED** (not refuted by this pass — hygiene, not a tier).
Reasons: (1) all three records current (`13.1`) and pin-true
(CONVERGE = claude-opus-5, RESOLVE = claude-fable-5, ATTACK = gpt-5.6-sol);
(2) clause readings re-checked against the live rows read in this session's
own PLAN pass — none strengthens a row; (3) the analytic core (the Q3U
quantifier-order pin, the evens/odds non-incidence model, Q1 ⇒ Q2F ⇒
nonexceptional-rung with ladder-infinitude as a named hypothesis, the
partial-order/not-yet-stateable finding) re-derived here as pure quantifier
logic — sound; (4) fresh re-run of the staged driver from review scratch:
`ALL CHECKS PASS (32 checks)` printed, true exit 0; `coset_label` mutant
printed `FAILURES (1 of 33 checks): ACTIVATED MUTANT coset_label (must
fail)`, true exit 1; (5) independent recomputation with fresh code (no
attack machinery): least witnesses a = 78 (r > 10^4), a = 7747 (r > 10^8),
r(3) = 45/4, ord_2 = 354294 = 2·3^11 vs ord_8 = 118098 = 2·3^10 (index 3)
at k1 = 6, 5/4 ≡ 8 and 2/4 ≡ 5 (mod 9) against ⟨8⟩ mod 9 = {1,8}, dyadic
block [2,4) = 7/12, supply partial < 3/20, sharpness 3 = |2²−3⁰| and
5 = |2³−3¹| — all agree with the records digit for digit; (6) one refutation
angle none of the three records weighed, checked here: L568 (BOTH PRIMES)
"consumers price the coset FAMILY" constrains the pricing DOMAIN (the
family the readings range over — already fixed by the card's domain
paragraph), not the rung quantifier — not a break; recorded as a possible
one-clause future improvement to the card's domain paragraph, not a filing
blocker.

**Fingerprint addendum** (computed after all writes):
token `709fa03553376366f41696d443bf0a5fea31c657`, produced by exactly this
command from the worktree root:

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.l566_rung/.fractal/main.collatz.g2p.l566_rung; cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.l566_rung/.fractal/main.collatz.g2p.l566_rung/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.l566_rung/.fractal/main.collatz.g2p.l566_rung/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Filing state at token time: determination + evidence leg filed at the route
path with the three generated-view changes; gates green except test.sh
(pre-existing out-of-surface display-gate offense in L547, radioed
2D40CC86); finish gate therefore NOT fired this iteration.
