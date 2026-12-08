---
name: theory/g2_divergence/L13694_algebraic_two_block_transcendence_mahler_z_and_wtm/evidence
desc: |
  Verification suite for L13694 checking the Hadamard discriminant bound for
  d = 1..5, quadratic 2-adic Hensel lift and height shift on sqrt(17), Condition
  (1) subsumption, Odlyzko-Wilf factor-match equivalence and K(3), L13650 vs
  L13653 dichotomy, Higham 4/19 control, and exact 2-adic cancellation on L13598
  at both z = 1 and z = 4*(4/9)^(d + 1).
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T06:51:05Z
---

# theory/g2_divergence/L13694_algebraic_two_block_transcendence_mahler_z_and_wtm/evidence

[[theory/g2_divergence/L13694_algebraic_two_block_transcendence_mahler_z_and_wtm/_index|..]]

[[theory/g2_divergence/L13694_algebraic_two_block_transcendence_mahler_z_and_wtm/evidence/main.py|main.py]]: Executable verification suite for `L13694`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/g2_divergence/L13694_algebraic_two_block_transcendence_mahler_z_and_wtm/evidence/main.py

Exit status 0 means every check passed. Both default and `--quick` runs complete in under 2 seconds.

**What is checked.**

1. **Clause (a) Hadamard bound, `2`-adic seed, & Condition (1) subsumption:** Verifies `|disc(g)| <= d^d exp(d^2(d-1) h(x_0))` across 5 non-monic polynomials (`d = 1..5`), Hensel lift and `h(xi) <= h(x_0) + ln(54)` on `x_0 = sqrt(17) in Z_2`, automatic Condition (1) subsumption, and minimal `m(d = 2, alpha = 1.1) = 7` on `L9960`.
2. **Clause (b) Mahler `Z_{p/q}` dichotomy & close-repetition:** Verifies Odlyzko–Wilf orbit factor-match equivalence `2^m | (x_c - x_a)`, `K(3) = 1.6222705...`, Higham `4/19` negative control (`27/38 > 1/2` at `n = 3`), the `eta < (q/p)^(d-1)` dichotomy at `(p, q, d) = (3, 2, 2)`, and unconditional `Y_n > q^n/(|xi| + 1)` on composite `p = 6, q = 5`.
3. **Clause (c) `L13598` (`w_tm`) 4-way obstruction:** Verifies Archimedean Ridout exponent `1.3690702... < 2`, `2`-adic exponent `0.6309297... < 1`, and exact `2`-adic cancellation with `-2(d + 1)(m + 1)` shift at both `z = 1` and `z = 4*(4/9)^5` (`d = 4, N = 6, m = 2`).

**What the run cannot show.** The provisional statements-only imports `L13653`, `L13650`, `L13651`, `L13674`, `L13666`, and `L13667` have unreleased proofs and are assumed as premises.
