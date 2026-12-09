---
name: theory/spine_potential/L13700_prime_roth_fueter_polya_bombieri_lang_shafarevich_collatz/evidence
desc: |
  Exact integer and Fraction verification suite (10 checks) for L13700:
  L13650 dyadic factorization and 3 parity subcases, prime-degree-p L13651
  cyclotomic factorization with rothExplicitThreshold(7, 0) = 2^(2^74),
  L13658/L13657 odd-power sign reduction and fixed-point controls, zero
  Q-rational Fermat lines on S_(a, b; N), Shafarevich discriminant factors,
  Ptolemy cross-ratios, 2-twist smooth F_13 point-count distinction (10 != 18),
  4 r^(2|S|) even-r Kummer cosets, and L13662 growth/preimage bounds.
tags: []
sources: []
created: 2026-12-08T06:00:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13700_prime_roth_fueter_polya_bombieri_lang_shafarevich_collatz/evidence

[[theory/spine_potential/L13700_prime_roth_fueter_polya_bombieri_lang_shafarevich_collatz/_index|..]]

[[theory/spine_potential/L13700_prime_roth_fueter_polya_bombieri_lang_shafarevich_collatz/evidence/main.py|main.py]]: Executable verification suite (10 checks) for `L13700`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/spine_potential/L13700_prime_roth_fueter_polya_bombieri_lang_shafarevich_collatz/evidence/main.py

Exit status 0 means all 10 checks passed. Both the default run and `--quick`
complete in under one second using exact Python `int`, `Fraction`, and `math`
arithmetic. The program reads no external files and writes no files.

**What is checked.**

1. **Clause (a) `L13650` and prime-degree-`p` `L13651` (3 checks).**
   Verifies dyadic factorization and all 3 parity subcases,
   base-`p` cyclotomic factorization and Capelli irreducibility for `p in {5, 7, 11, 13}`,
   and the exact 4-way constant hierarchy on `log_2 log_2 N`
   (`L13651: 74.000... < L13637: 90/102 < L13653: 514.457.../524.552... < L13650: 7.8125 * 2^90`)
   plus the `L13637`/`L13653` crossover at `n_abc = 40`.
2. **Clause (b) `L13658`/`L13657` odd-power reduction (1 check).** Verifies
   `(-v)^n + 3 y^n = -d`, `d = m^n` trivial solution, and fixed-point
   controls `a in {1, 2} != 0 (mod n)`.
3. **Clause (c) general-type surfaces `S_(a, b; N)` (1 check).** Verifies
   that all 3 partitions of `{0, 1, 2, 3}` have a ratio `-c_i/c_j` with
   `v_3 = 1` across `(a, b)`, ruling out all `3 N^2` Fermat lines over `Q`.
4. **Clause (d1) Shafarevich/BMY moduli bounds (3 checks).** Verifies
   hyperelliptic discriminant factors, Ptolemy `u + (1 - u) = 1` cross-ratio
   identity, the `2^(sum t_i mod 2)` quadratic-twist distinction over the good
   prime `F_13` (five distinct roots, `#H_tilde(F_13) = 10 != #H(F_13) = 18` at
   `sum t_i = 15`), and exact `4 r^(2|S|)` Kummer coset count
   for even `r`.
5. **Clause (d2) `L13662` zero-density slices (2 checks).** Verifies exact
   growth `T^k(n) + 1 <= (3/2)^k (n + 1)` and branching `|T^(-k)(m)| <= 2^k`.

**What the run cannot show.** The provisional statements-only imports are
assumed as hypotheses; this script verifies all algebraic factorizations,
constant comparisons, valuation kills, twist witnesses, and growth bounds.
