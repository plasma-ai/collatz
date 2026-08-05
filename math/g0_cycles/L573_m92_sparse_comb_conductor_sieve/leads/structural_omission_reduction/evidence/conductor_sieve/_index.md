---
name: g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence/conductor_sieve
desc: |
  The extended conductor sieve: segmented prime sieve plus two modexps
  per prime (2^A mod q vs 3^K mod q), scanning [2e8, 1e11] for further
  prime divisors of Delta. Result: 4,106,975,876 primes tested, 0
  divisors -- p = 17218217 is the only prime factor of Delta below
  1e11. Enumeration completeness: the count equals pi(1e11) - pi(2e8)
  exactly (cited published constants). Both in-run controls pass on
  every invocation: p itself is HIT when in range; the planted
  neighbour 17218219 is not.
tags: []
sources: []
created: 2026-07-30T15:16:56Z
updated: 2026-07-30T15:28:03Z
---

# g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence/conductor_sieve

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence/_index|..]]

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence/conductor_sieve/completeness.txt|completeness.txt]]: The enumeration-completeness record: per-range prime totals summed
against pi(1e11) - pi(2e8) = 4118054813 - 11078937 = 4106975876,
EXACT MATCH, divisors found 0 (zero evidentiary weight; recompute by
re-running the workers).

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence/conductor_sieve/conductor_sieve_ext.c|conductor_sieve_ext.c]]: The sieve source. Compile `cc -O2 -o conductor_sieve_ext
conductor_sieve_ext.c`; run `./conductor_sieve_ext <lo> <hi>`. Every
invocation first prints the two control lines (known divisor
p = 17218217 accepted, planted neighbour 17218219 rejected), then any
HIT lines, then a DONE line with the range's tested-prime count and
divisor count. A control-range run covering p (e.g.
`./conductor_sieve_ext 17000000 18000000`) must report exactly one
HIT.

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence/conductor_sieve/range_2e8_1e9.log|range_2e8_1e9.log]]: Recorded stdout, range [2e8, 1e9) — 39768597 primes tested, 0
divisors (zero evidentiary weight).

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence/conductor_sieve/worker_0.log|worker_0.log]]: Recorded stdout, worker range [1e9, 12e9) (zero evidentiary weight).

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence/conductor_sieve/worker_1.log|worker_1.log]]: Recorded stdout, worker range [12e9, 23e9) (zero evidentiary weight).

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence/conductor_sieve/worker_2.log|worker_2.log]]: Recorded stdout, worker range [23e9, 34e9) (zero evidentiary weight).

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence/conductor_sieve/worker_3.log|worker_3.log]]: Recorded stdout, worker range [34e9, 45e9) (zero evidentiary weight).

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence/conductor_sieve/worker_4.log|worker_4.log]]: Recorded stdout, worker range [45e9, 56e9) (zero evidentiary weight).

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence/conductor_sieve/worker_5.log|worker_5.log]]: Recorded stdout, worker range [56e9, 67e9) (zero evidentiary weight).

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence/conductor_sieve/worker_6.log|worker_6.log]]: Recorded stdout, worker range [67e9, 78e9) (zero evidentiary weight).

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence/conductor_sieve/worker_7.log|worker_7.log]]: Recorded stdout, worker range [78e9, 89e9) (zero evidentiary weight).

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence/conductor_sieve/worker_8.log|worker_8.log]]: Recorded stdout, worker range [89e9, 1e11) (zero evidentiary weight).

***

The extended conductor sieve for the structural-omission lead:
conductor_sieve_ext.c is the instrument (compile and run per its link
row; two in-run controls print on every invocation), the worker logs
are recorded stdout over the nine splits of [1e9, 1e11] plus
[2e8, 1e9), and completeness.txt reconciles the summed prime counts
against pi(1e11) - pi(2e8) exactly. Logs carry zero evidentiary
weight — re-run the workers to regenerate.
