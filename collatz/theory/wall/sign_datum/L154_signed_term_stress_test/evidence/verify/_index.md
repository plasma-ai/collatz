---
name: theory/wall/sign_datum/L154_signed_term_stress_test/evidence/verify
desc: |
  Independent second verification route for L154: the verifier's
  loud-cap cycle enumerator -- both eps and both signs to
  |x0| <= 400000 (twice the main suite's bound), an unresolved
  start exits loud instead of being silently skipped -- with the
  closure, sign, and margin laws and step-by-step covariance exact
  on every cycle, mirror transport cycle-by-cycle with identical
  words, and two planted mutants each detected. Shares no code
  with main.py; same law (deterministic, exact arithmetic,
  exit 0).
tags: []
sources: []
created: 2026-07-24T04:00:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/sign_datum/L154_signed_term_stress_test/evidence/verify

[[theory/wall/sign_datum/L154_signed_term_stress_test/evidence/_index|..]]

[[theory/wall/sign_datum/L154_signed_term_stress_test/evidence/verify/main.py|main.py]]: ...

***

`main.py` preserves the independent verification's surviving attack
leg runnable, adopted under the anatomy's second-route provision:
an independent cycle enumerator with LOUD cap semantics -- the
min-abs-member walk discards a start only when its orbit drops
strictly below |x0|, and a start that neither drops nor returns
within the step cap aborts the run (exit 2) instead of being
silently skipped, the robustness property the main suite's
`find_cycles` (step_cap = 256, val_cap = 64 * bound, silent skip)
does not carry. It pins the full inventory {1} / {1, 5, 17} /
{-1, -5, -17} / {-1} to |x0| <= 400000 (twice the main suite's
bound), checks the closure law, sign law, margin identity, and
step-by-step covariance exactly on every cycle, transports the
inventories cycle-by-cycle under the mirror x -> -x with identical
(n, k, odd positions) hence identical words, and demands detection
of two planted mutants (the eps flip in the margin product; the
rho-recursion flip at eps = -1). Run it exactly like a main
evidence leg: `--quick` (bound 20000, ~0.03 s) or full (bound
400000, ~0.45 s); exit 0 = green. It is a frozen verification
record: the per-commit battery runs the claim's primary `main.py`
only, and this leg re-runs at the ceremonies that touch the claim.

**Statement rewording after the review.** The claim's `statement:`
field was reworded once after the review this leg survives from, to
remove a bare predecessor claim identifier that named the verified
floor's record (the clause now reads "the verified floor's
mechanism"). This record names no audited revision; the statement
text is unchanged from the card's first revision in this repository
through revision `e5da114b8a51fbf58695844b79608aa523b9191e`, the
last before the rewording, so that text is the audited one, and the
reworded statement is mathematically identical to it -- no
hypothesis, conclusion, quantifier, convention or constant changed --
so the review's object is unchanged.
