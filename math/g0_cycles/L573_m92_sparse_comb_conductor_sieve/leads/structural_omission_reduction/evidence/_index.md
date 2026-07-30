---
name: g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence
desc: |
  One aggregated entry point (main.py) running five legs -- the
  defect-frame algebra and twin controls (14), the candidate-legal
  2^28-word family construction with every word-grade certificate
  (22), its no-import normalized-q verifier (16), the planted-control
  mutation audit (6), and the demand-exactness / margin-deficit /
  sieve-control checks (20) -- plus the extended conductor sieve
  (C source, in-run controls, recorded logs). All python legs are
  stdlib-only exact integers; printed verdict lines decide, never
  exit codes alone.
tags: []
sources: []
created: 2026-07-30T15:16:56Z
updated: 2026-07-30T22:09:24Z
---

# g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/_index|..]]

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence/aggregate_output/_index|aggregate_output/]]: ...

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence/candidate_legal_word_probe.py|candidate_legal_word_probe.py]]: Section 3's family driver: constructs the 2^28-word family, certifies
every word-grade predicate in the scaled exact forms (proved strip and
sweep-provenance strip, L575 gaps at the shifted maximum, strict
min-rotation, word-rung 92, L574 avoidance, depth-20 door-bar ancestry
and population, fixed-point sandwich, L619 budgets through k = 122),
computes the residue reach (all 17218217 classes) and the 16
demanded-residue completions, and publishes witness mask 0x5280d7
with its scope guards. 22 checks.

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence/conductor_sieve/_index|conductor_sieve/]]: The extended conductor sieve: segmented prime sieve plus two modexps
per prime (2^A mod q vs 3^K mod q; __int128 modular multiplication),
scanning [2e8, 1e11] for further prime divisors of Delta. Result:
4,106,975,876 primes tested, 0 divisors -- p = 17218217 is the only
prime factor of Delta below 1e11. Enumeration completeness: the
count equals pi(1e11) - pi(2e8) exactly (cited published constants).
Both in-run controls pass on every invocation: p itself is HIT when
in range; the planted neighbour 17218219 is not.

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence/defect_reduction.py|defect_reduction.py]]: Section 2.1's checks: the closure-free identity b_A - S = 2^A - 3^K
on all 32766 words through A = 14; the affine and (x+1)-carry orbit
identities on 28672 actual odd-start segments; the defect congruence
at every small determinant prime (37013 cases); the floor nu >= -1
with its sharpness witnesses; the corner sign-site ratio
X* + 1 < 2 t_0; the same-window |nu| < 1 collapse; the (7,11) twin
closing at nu = 0 and attaining the demanded residue. Planted
mutations flip. 14 checks.

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence/exactness_and_margin.py|exactness_and_margin.py]]: The exactness theorem's two numeric inputs as exact integer
comparisons (X* + 1 < 2 t_0; X* - X_0* < 2(t_0 + 1), with L240's
certified width constant reproduced inside its printed truncation
bracket), the narrow-window sharpening D < t_0, the margin-deficit
brackets p 2^28 < pop(20) < p 2^29 with the exact multiplier
threshold, and the two conductor-sieve controls. Planted controls
flip (unit conductor, L240's own wider floor, a 2^28 multiplier).
20 checks.

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence/independent_word_verify.py|independent_word_verify.py]]: No-import normalized-q verifier of the driver's output (independent
formulas throughout): recurrence and endpoints, corner structure,
strip and avoidance, population, power margins, rotation margins,
live-window sandwich, direct-sum L619 budgets, base residue, seam
weights, full reach, zero-hit count, witness mask, scope text. Needs
`--construction-output` pointing at the driver's output directory.
16 checks.

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence/main.py|main.py]]: Aggregate entry point: runs the five legs below into fresh
`--output-dir` destinations, requires every process to exit 0 with
nonempty stdout, every JSON report to carry its full check count
(14/22/16/6/20), and the witness record to carry the published mask,
the full reach, the 16 zero-hits, and its scope guard. Exit 0 is
`AGGREGATE PASS`.

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/structural_omission_reduction/evidence/mutation_audit.py|mutation_audit.py]]: Planted-control audit of the driver via its own `--control` flags:
the baseline exits zero and each planted mutation (conductor, gap,
live-window, strip, witness) flips to a nonzero exit at the named
check. 6 checks.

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
