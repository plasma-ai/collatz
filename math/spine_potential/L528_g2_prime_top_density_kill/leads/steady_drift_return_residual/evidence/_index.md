---
name: spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence
desc: |
  Exact stdlib-only drivers for the steady-drift return system, the
  zero-run laws and the instrument fences, each taking its output-report
  path as an argument; main.py is the exit-determining green gate. It
  runs all five drivers with pinned arguments, sends every JSON report to
  a fresh temporary directory outside evidence/ (nothing writes into
  evidence/ at run time), and exits 0 iff every driver exits 0 and prints
  its verdict line. p5_steady_drift_return.py: the 18-block cylinder
  tree, seeds through 2^20, residue tables, two mutations.
  p5_zero_run_counterfamily.py: the steering counterfamily r <= 64, full
  integers through r = 6, finite-horizon universality, one mutation.
  nw_zero_run_law.py: the zero-run law, the steering family J = 1..399,
  the level-K census through 18. nw_run_calculus.py: the unified run and
  run-exit laws, periodic fixed points. r10_triadic_memory.py: the
  3-adic finite-memory lemma with 400/400 mutation control.
tags: []
sources: []
created: 2026-08-01T01:50:00Z
updated: 2026-08-01T01:50:00Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence/exact_word_tools.py|exact_word_tools.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence/main.py|main.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence/nw_run_calculus.py|nw_run_calculus.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence/nw_zero_run_law.py|nw_zero_run_law.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence/p5_steady_drift_return.py|p5_steady_drift_return.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence/p5_zero_run_counterfamily.py|p5_zero_run_counterfamily.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence/r10_triadic_memory.py|r10_triadic_memory.py]]: ...

***

The green gate, run from anywhere with any Python 3 interpreter (no
third-party dependencies):

    python3 <path>/main.py

`main.py` runs the five drivers below with pinned arguments, pointing every
`--output` report at a fresh `tempfile.mkdtemp()` directory and running each
driver with that directory as its working directory, so nothing writes into
`evidence/` at run time (bytecode caching is disabled with `-B`). It exits 0
iff every driver exits 0 and prints its verdict line. Committed outputs
carry zero evidentiary weight; all drivers are deterministic.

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

- `r10_triadic_memory.py --words 400 --length 24 --mmax 8 --output
  <out>/r10_triadic_memory.json` — the 3-adic finite-memory lemma: 3,600
  cross-seed residue and suffix-window checks with 0 mismatches and a
  400/400 mutation control. Prints `R10 TRIADIC MEMORY: 3600 checks, 0
  mismatches; mutation detected 400/400` and `R10 PASS`; exits 1 on any
  failure.

All scopes are finite identity, census and prefix checks only; no driver
asserts an infinite exclusion and none carries an L528 conclusion.
