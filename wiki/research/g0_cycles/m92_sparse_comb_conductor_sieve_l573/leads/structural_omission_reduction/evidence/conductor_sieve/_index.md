---
name: research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/structural_omission_reduction/evidence/conductor_sieve
desc: |
  The extended conductor sieve: segmented prime sieve plus two modexps
  per prime (2^A mod q vs 3^K mod q), scanning [2e8, 1e11] for further
  prime divisors of Delta. Result: 4,106,975,876 primes tested, 0
  divisors -- p = 17218217 is the only prime factor of Delta below
  1e11. Enumeration completeness: the count equals pi(1e11) - pi(2e8)
  exactly (cited published constants). Both in-run controls pass on
  every invocation: p itself is HIT when in range; the planted
  neighbor 17218219 is not.
tags: []
sources: []
created: 2026-07-30T15:16:56Z
updated: 2026-09-05T01:00:21Z
---

# research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/structural_omission_reduction/evidence/conductor_sieve

[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/structural_omission_reduction/evidence/_index|..]]

[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/structural_omission_reduction/evidence/conductor_sieve/completeness.txt|completeness.txt]]: ...

[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/structural_omission_reduction/evidence/conductor_sieve/conductor_sieve_ext.c|conductor_sieve_ext.c]]: ...

***

The extended conductor sieve for the structural-omission lead:
conductor_sieve_ext.c is the instrument (compile and run it over
[2e8, 1e11] in any splitting into disjoint ranges; two in-run controls
print on every invocation), and completeness.txt is the retained
reconciliation of the summed prime counts over the nine splits of
[1e9, 1e11] plus [2e8, 1e9) against pi(1e11) - pi(2e8) exactly. The
per-split stdout logs are not retained and carry no evidentiary
weight — re-run the sieve over [2e8, 1e11] to regenerate them.
