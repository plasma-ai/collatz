---
name: theory/g2_divergence/L13717_opposite_sign_cone_rf_equivalence_and_optimal_rational_prefix_floor/evidence
desc: |
  Exact integer, Fraction, and 100-dps mpmath.iv verification suite for L13717:
  opposite-sign-cone lattice checks, S(U V) concatenation refutation witness,
  random-entropy peak 2/alpha and L13582(3) witness ratio, golden-ratio 3-run
  constant 1.04596725... and sharpness controls at m = 2, 3, 4, L13555(a) tube
  margins, and exact 3-row column-sum-1 positive-cone certificates.
tags: []
sources: []
created: 2026-12-08T14:34:51Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13717_opposite_sign_cone_rf_equivalence_and_optimal_rational_prefix_floor/evidence

[[theory/g2_divergence/L13717_opposite_sign_cone_rf_equivalence_and_optimal_rational_prefix_floor/_index|..]]

[[theory/g2_divergence/L13717_opposite_sign_cone_rf_equivalence_and_optimal_rational_prefix_floor/evidence/main.py|main.py]]: Exact-integer and 110-dps mpmath.iv verification driver for L13717.

***

Run from the repository root:

```sh
uv run --no-sync python \
    wiki/theory/g2_divergence/L13717_opposite_sign_cone_rf_equivalence_and_optimal_rational_prefix_floor/evidence/main.py --quick
```

Exit status 0 means every check passed. Both `--quick` and default mode finish
in under two seconds using pure Python `int`, `Fraction`, and 100-dps
`mpmath.iv`.

**What is checked.**

1. **Clause (a) opposite-sign-cone checks, concatenation witness, and entropy
   peak.** Verifies $S(w) \le H(a/q)$ on sample reduced positive rationals,
   checks Clause (a2)'s exact concatenation refutation witness
   $P_0 = 2^m, q = 2^m - (3^m \bmod 2^m)$ for $m = 3..20$, certifies
   $2/\alpha = 1.2618595071...$ and $1/\alpha = 0.6309297535...$ in 100-dps
   `mpmath.iv`, and verifies `L13582(3)`'s witness $26847/5921$ ($E_{98} = 20$,
   ratio $1.0290476794... < 2/\alpha$).
2. **Clause (c) golden-ratio 3-run floor and sharpness controls.** Certifies
   $2 - \alpha + 1/\alpha = 1.04596725...$ and $\alpha(\alpha - 1) = 0.92714362...$
   in 100-dps `mpmath.iv`, checks Clause (c)'s 2-run cap on Clause (a2)'s
   family for $m = 3..60$ whenever $h = 1$, and verifies the exact sharpness
   controls at $m = 2$ ($x_0 = 1/3$, $g = h = 1, d_2 + 1 = 2 > 1.854...$) and
   $m = 3, 4$ ($x_0 = 3/5, 1/15$, $h = 2, d_2 + 1 = 4 > \alpha(\alpha - 1) m$).
3. **Clause (d) `L13555(a)` tube-margin inequalities.** Verifies the exact
   parameter bounds $K + 5 m + \log_2(4(m + 1)) + 2 \le 6 m^2 < 10^{-4} m D$
   and $0.00334 m D + m\log_2 6 < 0.1984 m D$ across $m \in \{100, 200, 1000, 10000\}$.
4. **Clause (e) 3-row column-sum-1 positive-cone certificates.** Constructs
   $20$ random tapes in the $3^{D/2}$-branching nonperiodic `{110, 101}^\infty`
   family through stage $D = 8$ ($n = 45$ macros, $135$ bits) and checks the
   exact modular congruence $b + r(w) d \equiv 0 \pmod{8^n}$ and the exact
   integer inequality $(24 \cdot 8^n)^6 > 2^n (b + d)^6$ (equivalent to
   $8^n / (b + d) > 2^{n/6}/24$) on every prefix $3 \le n \le 45$.

**What the run cannot show.** The script verifies exact finite-scale witnesses,
constants, and algebraic inequalities; Clause (b)'s qualitative threshold
$N_0(e, \varepsilon)$ relies analytically on Schlickewei (1977).
