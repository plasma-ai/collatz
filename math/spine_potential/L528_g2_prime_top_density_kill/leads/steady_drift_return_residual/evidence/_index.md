---
name: spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence
desc: |
  Exact stdlib-only drivers for the steady-drift return system, the
  zero-run laws, the instrument walls, the two-shell weld and Theorem W,
  each (except offset_window.py) taking its output-report path as an
  argument; main.py is the exit-determining green gate. It runs all
  twelve drivers with pinned arguments, sends every JSON report to a
  fresh temporary directory outside evidence/ (nothing writes into
  evidence/ at run time), and exits 0 iff every driver exits 0 and
  prints its verdict line. p5_steady_drift_return.py: the 18-block
  cylinder tree, seeds through 2^20, residue tables, two mutations.
  p5_zero_run_counterfamily.py: the steering counterfamily r <= 64, full
  integers through r = 6, finite-horizon universality, one mutation.
  nw_zero_run_law.py: the zero-run law, the steering family J = 1..399,
  the level-K census through 18. nw_run_calculus.py: the unified run and
  run-exit laws, periodic fixed points. nw_switch_renewal.py: the switch
  renewal law R23/R32, the continuation gates, and the renewal census. r10_triadic_memory.py: the
  3-adic finite-memory lemma with 400/400 mutation control.
  q1_crt_wall.py: the fifth wall's CRT grid, two mutations.
  q2_adaptive_dichotomy.py: the decoder and sixth wall, two mutations.
  q3_weld_check.py: the weld's tau = H packets, Lemma E0, run endpoints,
  three mutations. independent_bruteforce.py: a shared-nothing brute
  audit of the cylinder/decoder claims. offset_window.py: Theorem W's
  window on seven germ families. resolve_check.py: the independent
  Theorem W implementation that located the endpoint defect, plus the
  collapse/conversion/constants sections.
tags: []
sources: []
created: 2026-08-01T01:50:00Z
updated: 2026-08-03T17:09:37Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence/exact_word_tools.py|exact_word_tools.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence/independent_bruteforce.py|independent_bruteforce.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence/main.py|main.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence/nw_run_calculus.py|nw_run_calculus.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence/nw_switch_renewal.py|nw_switch_renewal.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence/nw_zero_run_law.py|nw_zero_run_law.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence/offset_window.py|offset_window.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence/p5_steady_drift_return.py|p5_steady_drift_return.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence/p5_zero_run_counterfamily.py|p5_zero_run_counterfamily.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence/q1_crt_wall.py|q1_crt_wall.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence/q2_adaptive_dichotomy.py|q2_adaptive_dichotomy.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence/q3_weld_check.py|q3_weld_check.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence/r10_triadic_memory.py|r10_triadic_memory.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence/resolve_check.py|resolve_check.py]]: ...

***

The green gate, run from anywhere with any Python 3 interpreter (no
third-party dependencies):

    python3 <path>/main.py

`main.py` runs the twelve drivers below with pinned arguments, pointing
every output report at a fresh `tempfile.mkdtemp()` directory and running
each driver with that directory as its working directory, so nothing writes
into `evidence/` at run time (bytecode caching is disabled with `-B`). It
exits 0 iff every driver exits 0 and prints its verdict line. Committed
outputs carry zero evidentiary weight; all drivers are deterministic.

The drivers and their verdict lines:

- `p5_steady_drift_return.py --max-blocks 18 --seed-limit 1048576 --output
  <out>/p5_steady_drift_return.json` — exhausts all 262,144 18-block depth
  cylinders with literal shortcut-orbit cross-checks on every cylinder
  through 10 blocks and on all recorded minima, walks all positive seeds
  `z0 <= 2^20` (longest survival: seven blocks, `z0 = 393212`), rebuilds
  the raw and joint residue tables, and rejects two mutations (the `+1`
  deposit flipped; exact depth relaxed to `v2 >= 3`). Prints
  `P5 DRIVER PASS: tree through 18 blocks; seeds z<= 1048576;
  2/2 mutations rejected; finite scope only`. Uses `exact_word_tools.py`
  (exact helpers, integer power comparisons only).

- `p5_zero_run_counterfamily.py --max-r 64 --full-r 6 --output
  <out>/p5_zero_run_counterfamily.json` — checks the steering
  counterfamily's modular construction for `r <= 64` with full integer
  witnesses through `r = 6`, the order lemma `v2(9^(2^q) - 1) = q + 3` for
  `q < 18`, finite-horizon universality for all depth words through 4
  blocks, and a half-period exponent mutation per `r`. Prints
  `P5 ZERO-RUN FAMILY PASS: r=1..64; full integers through r=6` and
  `mutations detected: 64/64`.

- `nw_zero_run_law.py --kmax 18 --output <out>/nw_zero_run_law.json` — the
  zero-run law against literal iteration on 49,999 terminals (required
  line: `49999 terminals tested, 0 mismatches`), the steering family's
  predicted-vs-literal run for `J = 1..399` (required: `all: True` with
  `least J for run r: {1: 3, 2: 31, 3: 255}`), and the level-`K` census
  through `K = 18`. The driver always exits 0, so the gate requires those
  printed lines.

- `nw_run_calculus.py --samples 200000 --output
  <out>/nw_run_calculus.json` — the unified run law on 49,999 depth-two
  and 24,999 depth-three terminals plus 8,000 random large `z` (required
  lines: the three `0 mismatches` counts), the exit table, and the six
  periodic fixed points computed exactly. The driver always exits 0, so
  the gate requires those printed lines.

- `nw_switch_renewal.py <out>/nw_switch_renewal.json` — the switch
  renewal law: R23/R32 with their `e = 2` exit hypotheses, both
  run-length laws, both continuation gates (the 2→3 iff and the 3→2
  necessity), and the renewal census over seeds below 3,000,000.
  198,803 exact checks (required line: `checks=198803 failures=0`);
  exits 1 on any failure.

- `r10_triadic_memory.py --words 400 --length 24 --mmax 8 --output
  <out>/r10_triadic_memory.json` — the 3-adic finite-memory lemma: 3,600
  cross-seed residue and suffix-window checks with 0 mismatches and a
  400/400 mutation control. Prints `R10 TRIADIC MEMORY: 3600 checks, 0
  mismatches; mutation detected 400/400` and `R10 PASS`; exits 1 on any
  failure.

- `q1_crt_wall.py <out>/q1_crt_wall.json` — the fifth wall: a
  deterministic grid of depth words through seven blocks, primes
  `{5, 7, 11, 13}`, exponents 1–3 and requested residue cells, verifying
  the literal recurrence, the cylinder class, the affine map and the CRT
  witnesses, with two corrupted formulas required to fail (required
  line: `PASS q1: 950736 checks, 237236 CRT cells, mutants
  234188/234685 detected`).

- `q2_adaptive_dichotomy.py <out>/q2_adaptive_dichotomy.json` — the
  decoder and the sixth wall: the effective-precision bijection on a
  word/modulus/residue grid including the fixed-`3^m` forgetting and the
  mixed 2-adic suffix factor, plus compatible multi-query CRT
  transcripts, with off-by-one precision and future-cylinder mutations
  required to fail (required line: `PASS q2: 1270066 checks, 422076
  decoder cells, 254 compatible transcripts`).

- `q3_weld_check.py <out>/q3_weld_check.json` — the two-shell weld:
  independent original-seed cylinders, `tau = H` against the closed
  packet formula, the block partition and Lemma E0 factorisation on
  literal integer prefixes, the depth-two run endpoint; three
  sign/endpoint mutations must fail (required line: `PASS q3: 8190
  packets, 3066 E0 factors, 50000 run endpoints`).

- `independent_bruteforce.py <out>/independent_bruteforce.json` — a
  shared-nothing small-domain brute audit: literal schedules and full
  residue scans against the cylinder, decoder and image-size statements
  (required line: `PASS independent brute: 346200 literal seeds, 14940
  odd-map points`).

- `offset_window.py` — Theorem W: seven germ families, 200-block words,
  600–800-bit cylinder seeds built by bit-lifting, exact `Fraction`
  tails bracketed exactly; both endpoints of `[8/11, 4]` attained and
  neither crossed. Takes no arguments and writes nothing (required
  lines: `total failures across all families: 0` and
  `PASS offset_window`).

- `resolve_check.py <out>/resolve_check.json` — the independent
  Theorem W implementation from the statements alone: section B's 6,752
  window checks locating the 123 all-2-suffix endpoint failures that
  Lemma T′ repairs, plus the collapse-identity, conversion-inequality
  and certified-constants sections consumed by the sibling
  collision-face lead (required lines: the section B tally and
  `PASS resolve_check`).

All scopes are finite identity, census and prefix checks only; no driver
asserts an infinite exclusion and none carries an L528 conclusion.
