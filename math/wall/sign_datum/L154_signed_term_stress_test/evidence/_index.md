---
name: wall/sign_datum/L154_signed_term_stress_test/evidence
desc: |
  Machine evidence for L154 (exact integer/rational arithmetic,
  exit 0 = green; --quick ~1 s, full ~9 s, 32 checks): covariance
  and the k = 2 numerator; cycle inventory with closure law and
  margin identity (full: |x_0| <= 200000 both signs); the
  congruence-leg dichotomy, separators, and p = 7; the
  integrality-floor crossover at K = 53/54 with the closed
  dominance chain and vacuity grid; floor-tracking on the pinned
  window data (assets/, 42 MITM windows); the calibration
  brackets.
tags: []
sources: []
created: 2026-07-23T21:07:18Z
updated: 2026-07-28T10:09:56Z
---

# wall/sign_datum/L154_signed_term_stress_test/evidence

[[wall/sign_datum/L154_signed_term_stress_test/_index|..]]

[[wall/sign_datum/L154_signed_term_stress_test/evidence/main.py|main.py]]: Deterministic
verifier (exit 0 = green; --quick ~1 s, full ~9 s, 32 checks): the signed-term
covariance and the k = 2 numerator, the cycle inventory with closure law and
margin identity (full: |x_0| <= 200000 both signs), the congruence-leg
dichotomy with its separators and p = 7, the integrality-floor crossover at K =
53/54 with the closed dominance chain and vacuity grid, floor-tracking on the
pinned 42 MITM windows, and the calibration brackets.

[[wall/sign_datum/L154_signed_term_stress_test/evidence/verify/_index|verify/]]:
Independent second verification route for L154: the campaign's
loud-cap cycle enumerator -- both eps and both signs to
|x0| <= 400000 (twice the main suite's bound), an unresolved
start exits loud instead of being silently skipped -- with the
closure, sign, and margin laws and step-by-step covariance exact
on every cycle, mirror transport cycle-by-cycle with identical
words, and two planted mutants each detected. Shares no code
with main.py; same law (deterministic, exact arithmetic,
exit 0).

***

`main.py` (shared tools harness, exact integer/rational arithmetic,
deterministic, exit 0 = green; `--quick` ~1 s, full ~9 s, 32 checks)
checks, in order: the signed-term covariance 2^j x_j = 3^{a_j} x_0 +
eps rho_j along replayed orbits at both signs and the k = 2
numerator; the cycle inventory with the closure law and margin
identity (full: |x_0| <= 200000 both signs); the congruence-leg
dichotomy with its separators and the p = 7 instance; the
integrality-floor crossover at K = 53/54 with the closed dominance
chain and the vacuity grid; floor-tracking on the pinned window data
(assets/, 42 MITM windows, exact hunt CSVs) with the ratio-to-floor
band endpoints pinned to [2.0e-3, 1.16] at printed precision; and the
calibration brackets.

Enumeration-cap disclosure: `main.py`'s cycle sweep (`find_cycles`,
step cap 256, value cap 64 x bound) silently drops any start that
hits a cap, so a hypothetical cycle of period beyond the step cap or
excursion beyond the value cap would be missed with the inventory
check still green. The independent enumeration in
[verify/](verify/_index.md) carries LOUD cap semantics
(an unresolved start aborts the run) and re-pins the inventory to
twice this suite's bound; the caps here bound the main suite's
sweep, not the claim.
