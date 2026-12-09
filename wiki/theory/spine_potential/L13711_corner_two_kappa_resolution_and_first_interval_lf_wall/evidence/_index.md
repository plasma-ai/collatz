---
name: theory/spine_potential/L13711_corner_two_kappa_resolution_and_first_interval_lf_wall/evidence
desc: |
  Exact integer, Fraction, and 100-dps mpmath.iv verification suite for L13711:
  live from-scratch 177,147-class 11-arc ternary DP reproducing (3809872, 967328,
  29) and mean score 13961/177147 > 0, supermartingale MGF < 1, 2-arc bit-length
  padding, 100-dps constants (mu, g, c, right slope, L^*, s_c, 0.9576053541...),
  and small-scale gapless joining and reflection checks.
tags: []
sources: []
created: 2026-12-08T14:34:51Z
updated: 2026-12-08T22:00:00Z
---

# theory/spine_potential/L13711_corner_two_kappa_resolution_and_first_interval_lf_wall/evidence

[[theory/spine_potential/L13711_corner_two_kappa_resolution_and_first_interval_lf_wall/_index|..]]

[[theory/spine_potential/L13711_corner_two_kappa_resolution_and_first_interval_lf_wall/evidence/main.py|main.py]]: Verification driver for L13711.

***

Run from the repository root:

```sh
uv run --no-sync python \
    wiki/theory/spine_potential/L13711_corner_two_kappa_resolution_and_first_interval_lf_wall/evidence/main.py --quick
```

Exit status 0 means every check passed. Both `--quick` and default mode finish
in under three seconds and recompute the entire `177,147`-class 11-arc ternary
DP certificate from scratch.

**What is checked.**

1. **Live from-scratch 11-arc ternary inverse DP (`3^{11} = 177,147` classes).**
   Computes the exact optimal 11-arc reverse-path valuation and gap tables mod
   $3^{12}$, verifying `(177147, 3809872, 967328, 29)`, exact mean block score
   `13961/177147 > 0`, and exact Hoeffding supermartingale MGF `< 1` at
   $\theta = 4 \mu_{\mathrm{sc}} / 22^2$.
2. **100-dps interval-arithmetic constants.** Certifies downward-truncated
   displays for $\beta = 1.584962500721...$, $\kappa = 2.409420839653...$,
   $\mu = 1.95516717754...$, $g = 0.49641771574...$, $c = 0.37020467682...$,
   $1 - \kappa c = 0.10802113673...$, right-side slope $3.4271503524...$,
   $L_{\mathrm{end}} = 2.4646698935...$, $1/\log_2(22/7) = 0.6052987746... > 3/5$,
   $L^* = 6.5283529706...$, $(1 + \sqrt{3})/(2\sqrt{2}) = 0.9659258262... < 1$,
   $s_c = 0.0101781585...$, supermartingale step $0.9576053541... < 0.958$, and
   last-visit probability $0.00020098... > 1/8192$.
3. **2-arc bit-length padding and gapless joining.** Tests Clause (a)'s exact
   2-arc bit-length padding across $150$ random odd ternary units for
   $d \in \{1, -1, 5\}$, and verifies Clause (b1)'s exact affine lift identity
   $T_d^b(c + 3^u(i + j 2^b)) = T_d^b(c + 3^u i) + j 3^{a + u}$ for
   $d \in \{1, -1, 5\}, u \in \{0, 1, 2\}, b \in \{3, 5\}$.

**What the run cannot show.** The script certifies the finite 11-arc ternary DP
and all analytic constants; the asymptotic $H \to \infty$ limits in Clauses
(a)–(d) are established analytically in `_proof.md`.
