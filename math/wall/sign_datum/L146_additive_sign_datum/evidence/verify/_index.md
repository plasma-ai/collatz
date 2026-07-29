---
name: wall/sign_datum/L146_additive_sign_datum/evidence/verify
desc: |
  Independent second verification route for L146: a full-scope P2
  box (both root parities and sigma_j >= 0 — the stratum the main
  suite's enumerator does not generate), the matched-pair rho
  bit-identity past the filed cylinder fence (mod 2^16), and
  three-channel c-recovery at scale with delta_F distinctness.
  Shares no code with main.py; same law (deterministic, exact
  arithmetic, exit 0).
tags: []
sources: []
created: 2026-07-24T00:45:00Z
updated: 2026-07-24T00:45:00Z
---

# wall/sign_datum/L146_additive_sign_datum/evidence/verify

[[wall/sign_datum/L146_additive_sign_datum/evidence/_index|..]]

[[wall/sign_datum/L146_additive_sign_datum/evidence/verify/main.py|main.py]]:
shares no code with `../main.py` and exercises the strata that suite
never generates: a full-scope P2 box over BOTH root parities and
sigma_j >= 0 (the main enumerator roots at odd v_0, sigma_j >= 1)
checking the cleared law, cocycle side of 1, one-step recovery, and
forward retrace; the matched-pair rho bit-identity pushed past the
filed cylinder fence to mod 2^16; and three-channel c-recovery
(P1/P2/P3 agreement) along 1500-step orbits of 10^40 + 1 and
2^127 + 3 with delta_F pairwise distinct. Exact deterministic
arithmetic; `--quick` trims box and orbit sizes; exit 0 = green.

***

`main.py` is a verification campaign's adopted attack legs, preserved
runnable under the anatomy's second-route provision. It exercises the
filed P2 quantification at its full scope — both root parities and
sigma_j >= 0, where `../main.py` enumerates odd roots with
sigma_j >= 1 only — plus the matched-pair rho identity beyond the
main suite's cylinder fence and the three-channel sign recovery on
long orbits. Run it exactly like a main evidence leg: `--quick`
(~0.05 s) or full (~1.3 s); exit 0 = green. It is a frozen verification
record: the per-commit battery runs the claim's primary `main.py` only,
and this leg re-runs at the ceremonies that touch the claim — adoption,
promotion, re-verification, un-staling.
