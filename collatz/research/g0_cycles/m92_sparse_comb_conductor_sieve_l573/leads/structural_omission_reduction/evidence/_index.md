---
name: research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/structural_omission_reduction/evidence
desc: |
  One aggregated entry point (main.py) running five legs -- the
  defect-frame algebra and twin controls (14), the candidate-legal
  2^28-word family construction (22), its no-import normalized-q
  verifier (16), the planted-control mutation audit (6), and the
  demand-exactness / margin-deficit / sieve-control checks (20) --
  plus the extended conductor sieve (C source, in-run controls).
  Python legs are stdlib-only exact integers; printed verdict lines
  decide, never exit codes alone.
tags: []
sources: []
created: 2026-07-30T15:16:56Z
updated: 2026-09-05T00:54:50Z
---

# research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/structural_omission_reduction/evidence

[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/structural_omission_reduction/_index|..]]

[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/structural_omission_reduction/evidence/candidate_legal_word_probe.py|candidate_legal_word_probe.py]]: ...

[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/structural_omission_reduction/evidence/conductor_sieve/_index|conductor_sieve/]]: The extended conductor sieve: segmented prime sieve plus two modexps
per prime (2^A mod q vs 3^K mod q), scanning [2e8, 1e11] for further
prime divisors of Delta. Result: 4,106,975,876 primes tested, 0
divisors -- p = 17218217 is the only prime factor of Delta below
1e11. Enumeration completeness: the count equals pi(1e11) - pi(2e8)
exactly (cited published constants). Both in-run controls pass on
every invocation: p itself is HIT when in range; the planted
neighbour 17218219 is not.

[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/structural_omission_reduction/evidence/defect_reduction.py|defect_reduction.py]]: ...

[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/structural_omission_reduction/evidence/exactness_and_margin.py|exactness_and_margin.py]]: ...

[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/structural_omission_reduction/evidence/independent_word_verify.py|independent_word_verify.py]]: ...

[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/structural_omission_reduction/evidence/main.py|main.py]]: ...

[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/structural_omission_reduction/evidence/mutation_audit.py|mutation_audit.py]]: ...

***

Run order: `main.py --output-dir <scratch>` runs everything and is the
lead's green gate. Individual legs run as documented in main.py's
command table (each is `--output-dir`-scoped;
`independent_word_verify.py` consumes the driver's output directory;
`mutation_audit.py` takes `--driver`). The sieve is separate:
`cc -O2 -o conductor_sieve_ext conductor_sieve_ext.c`, then
`./conductor_sieve_ext <lo> <hi>` (controls print on every
invocation; the recorded full range is nine worker splits of
[1e9, 1e11] plus [2e8, 1e9]).
