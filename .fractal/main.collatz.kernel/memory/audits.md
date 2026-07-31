---
name: audits
desc: |
  The node's audit ledger: one entry per iteration from the REVIEW
  seat -- model stamp, timestamp, iteration label, the central claim
  audited, exactly one verdict (REFUTED / SURVIVED / UNRESOLVED /
  NO-OP) with its concrete reason, and the audited-state fingerprint
  appended as the entry's one addendum.
tags: []
sources: []
created: 2026-07-30T23:54:35Z
updated: 2026-07-30T23:54:35Z
---

# audits

## 70.1

Model stamp: Claude Fable 5 — model id `claude-fable-5` (this REVIEW
session's own identity; the deployed `steps/06-REVIEW.md` seat).

- **Timestamp:** 2026-07-30T23:54:10Z

- **Iteration:** 70.1

- **Central claim:** the exact four-clause L582 kernel lift is complete
  and gate-clean in both scratch variants (plain/filed and staged
  triple), and the Lean statement is faithful to the filed prose at
  `math/g2_divergence/div/L582_finite_word_convergent_completion/_index.md`
  — no clause rendered weaker, stronger, or other than filed.

- **Verdict:** SURVIVED — not refuted by this pass; hygiene, not a tier.

- **Reason:** three prior gate chains were already independent (ATTACK's
  own, CONVERGE's and RESOLVE's purged-clone rebuilds from byte-proven
  sources); this pass attacked the one failure mode a build cannot catch
  — statement drift — by re-deriving the correspondence from
  `Statement.lean` read fresh against the page prose, clause by clause:
  (i) verbatim (`Int.gcd (wordC 3 u) 3 = 1` under `1 ≤ wordK u`); (ii)
  generalized to all `O ≥ 1`, stronger never weaker, both equalities
  separate conjuncts; (iii) "arbitrarily large" as `∀ B ∃ E ≥ B`, both
  fences hypotheses under a universal `∀ u ∀ E`, endpoint and
  reaches-one literal; (iv) "nonzero" as `1 ≤ wordK u` (the strong
  reading), the tail as exact orbit values (`2^(E−s)` on the zero run,
  the `1,2` terminal cycle), both D3 and pd preservation, and the
  literal `3 − 2(E+2t−j) < 0`. The two standing fidelity notes
  (exactness-implicit in "is a positive integer"; the clause-(ii)
  proof-route substitution, disclosed) are notes, not drift. One fresh
  computation run by this seat (its own probe, not ATTACK's, in
  RESOLVE's built clone; printed output read): the surface's
  definitional shape kernel-accepted by `rfl`, `claim : statement`
  typechecks, axiom closure exactly `[propext, Classical.choice,
  Quot.sound]` — `tmp/review/review_probe_output.log`, exit 0.

- **Tier language:** kernel content verified in scratch; triple staged
  pending the cross-pen `lean:` pin; no tier asserted from this seat.

- **Fingerprint (addendum, computed after all writes):**
  `9e2aae37975583c3ac0d9c1da1ea65480e6beafa`, from the worktree root
  via exactly:

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel; cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.kernel/.fractal/main.collatz.kernel/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
