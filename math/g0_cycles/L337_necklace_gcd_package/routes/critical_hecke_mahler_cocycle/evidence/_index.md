---
name: g0_cycles/L337_necklace_gcd_package/routes/critical_hecke_mahler_cocycle/evidence
desc: |
  Machine evidence for the dead Hecke-Mahler route: exact ladder
  regeneration against L261's certified convergents, L337 (N1)/(N2)
  replay, the phase law at all ten rungs and 243 auxiliary CF
  families, the area identity, the two recorded failed variants,
  and the asymptotic's numerical brackets.
tags: []
sources: []
created: 2026-07-26T09:23:52Z
updated: 2026-07-26T09:40:56Z
---

# g0_cycles/L337_necklace_gcd_package/routes/critical_hecke_mahler_cocycle/evidence

[[g0_cycles/L337_necklace_gcd_package/routes/critical_hecke_mahler_cocycle/_index|..]]

[[g0_cycles/L337_necklace_gcd_package/routes/critical_hecke_mahler_cocycle/evidence/main.py|main.py]]: Exact-integer
probe of the four Mahler-system candidates: replays L261's convergents
and L337's (N1)/(N2) recurrences, certifies the phase-corrected Hecke
boundary sum equal to rho and the area identity A = 2 rho + D at all
ten rungs (the identity also over every word of length <= 6), checks
the standard-word phase law and the L363 rotation bridge at the ten
rungs and across 243 auxiliary CF families plus a bounded exhaustive
adjacent-fraction factorization sweep, and pins the two failed
variants (the unphased e(n) comparison and the fixed Fibonacci
substitution) to their first failing rung, j = 3 for both.

***

main.py is deterministic, exact-integer, standard library, seconds;
exit 0 = every calibration and verdict check completes with the
recorded outcomes (the failed variants failing at their recorded
rungs included). Writes output/results.json.
