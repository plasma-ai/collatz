---
name: theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/evidence
desc: |
  Exact integer, Fraction, and 150-dps mpmath.iv verification suite for L13712:
  exponent conversions (R = 78.9 subcubic, R = 8.87 subquadratic, unrestricted
  binary < H^(1.90), raw CRT < 1/2 and 3^(k/36) < 12/25), paired two-path
  transfer sanity checks, Kac return-tile identity, and all four zero-import
  Clause (f) obstructions.
tags: []
sources: []
created: 2026-12-08T14:54:12Z
updated: 2026-12-08T15:11:51Z
---

# theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/evidence

[[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_index|..]]

[[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python \
    wiki/theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/evidence/main.py --quick
```

Exit status 0 means every check passed. Both `--quick` and default mode finish
in under two seconds using pure Python `int`, `Fraction`, and 150-dps
`mpmath.iv`.

**What is checked.**

1. **Clauses (a), (c), (d) exact rational and 150-dps exponent conversions.**
   Verifies $\mu \cdot 0.781801 - 1 = 2.9999324434851 < 3$,
   $\mu \cdot 0.586321 - 1 = 1.9997971225371 < 2$,
   $(31/6) \cdot 0.774047 - 1 < 3$, $(31/6) \cdot 0.580044 - 1 < 2$,
   $s A = 189524771751495/10^{14} < 19/10$,
   $s A / (1 + s A - s) = 37904954350299/67113444350299 = 0.564789286516...$,
   $s \cdot 25/6 = 920849/480000$, and
   $s + (s + \log_2(29/25))/36 = 0.479161980704... < 0.479162 < 12/25$.
2. **Clause (b) Kac return-tile identity and spread-256 wall crossing.**
   Verifies the five return-tile intervals of $z \mapsto \operatorname{fold}_2(3 z)$
   on $[6/5, 303/250)$ of lengths `(53, 147, 147, 147, 94)`, confirms Kac's
   identity $\sum_j n_j \log_2(b_j/a_j) = 1$ to $10^{-100}$, and checks the
   return-tile exponent at $h = 21/8$ is `< 0.446498 < 0.446889479201...`.
3. **Paired two-path recurrence identity (Clauses (a) and (b)).** Tests both
   the dyadic paired recurrence (2) and ternary paired recurrence (4) on
   exact rational periodic orbits (`1/1`, `23/5`, `319/13`, `5/-1`).
4. **Clause (f) all four zero-import structural obstructions.** Certifies the
   multi-list Young floors for $m = 2, 3, 4, 5$ (both binary and raw CRT),
   exact $\mathbb{Z}/3 \to \mathbb{Z}/9$ counterexample $f = (4, 1, 1)$,
   $g = (0, 3, 3)$ violating scalar $h = 3/2$ continuation, the
   depth-independent binary two-tilt excess at $s_0 = 901191/2000000$, and the
   cap-3 homogeneous floor $d_3/(2 - d_3) = 0.783005081433... > 4/\mu$.

**What the run cannot show.** To keep the default verification suite under two
seconds, this script does not re-execute the heavy depth-15/17 paired transfer
matrix certifications, the $Q = 3^9$ return-tile operator bounds, or the
depth-6/8 spectral Perron iterations (independently live-replayed in full in
`~24` minutes under `python3 -O` during verification).
