---
name: theory/spine_potential/L13609_base3_dual_submultiplicative_moments/evidence
desc: |
  Self-contained exact integer, flint.nmod_poly, 256-bit flint.arb,
  and finite FFT verification for L13609: general-weight Base-3
  submultiplicativity, exhaustive pair-moment bounds, 3-adic shell and
  3-lift identities, and zero-float b = 12 separation past infinite-b
  Base-2 at p = 18/25, y = 8/25.
tags: []
sources: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-07T10:07:22Z
---

# theory/spine_potential/L13609_base3_dual_submultiplicative_moments/evidence

[[theory/spine_potential/L13609_base3_dual_submultiplicative_moments/_index|..]]

[[theory/spine_potential/L13609_base3_dual_submultiplicative_moments/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/spine_potential/L13609_base3_dual_submultiplicative_moments/evidence/main.py
uv run --no-sync python wiki/theory/spine_potential/L13609_base3_dual_submultiplicative_moments/evidence/main.py --quick
```

## What is checked

With zero external data files, using exact integer/`Fraction`
arithmetic, 64-bit `flint.nmod_poly` modulo `P = 2^61 - 1`, 256-bit
`flint.arb`, and `numpy`, [main.py](main.py) verifies:

- **Clause (a) general-weight submultiplicativity & `B_(k,1)(y)`:**
  checks `B_k[G_(t+b)[w_1 tensor w_2]] <= B_k[G_t[w_1]] B_k[G_b[w_2]]`
  on arbitrary non-exponential positive weights (`(t, b)` up to
  `(2, 2)`, `k in {1, 2, 3, 4}`), and verifies the exact closed form
  `B_(k,1)(y)`.
- **Clause (b) exhaustive gap-encoding and pair-moment bounds:**
  verifies `2^(-u) C(w) == X_a(g(w)) (mod 3^a)`,
  `||c||_k^k <= y^(-2 k u) B_(k,a)(y)`, and the block-lifted
  `C_(k,3)(y)` bound over all words of length `u in {4, 6, 8}`
  (`{4, 6}` in `--quick`) and every one-count `a = 0..u`.
- **Clause (c) phase transition & zero-float `b = 12` certification:**
  certifies `y_2^* < y_3^* < 1 - theta < y_4^*` in 256-bit `flint.arb`,
  executes the exact 12-step integer upper recursion (`3^12 = 531,441`,
  `S = 10^9`, `W = 10^8`, `M = 24`) with pre-operation 64-bit overflow
  guards, computes exact cyclic autocorrelation via `flint.nmod_poly`
  modulo `P = 2^61 - 1` (checked by total sum, reflection symmetry, and
  16 direct `O(n)` dot products), and certifies in 256-bit `flint.arb`
  that `(18/25) F_(2,12)^(3)(8/25) - log_2(8/25) <= 0.604394791105 <
  0.605450810560 <= H_2(18/25) - 1/4` with certified gain
  `> 0.001056019455`.
- **Clause (d) `3`-adic shell decomposition & `3`-lift identity:**
  checks `tilde Phi_a(3 eta) = tilde Phi_(a-1)(eta)`,
  `T_a^(2)(y) = 1 + sum_(j=1)^a U_j(y)` (`a <= 7` full, `<= 5` quick),
  and the exact `3`-lift formula for `U_a(y)` (`a <= 6` full, `<= 5`
  quick) at `y in {1/3, 0.4}`.

## What is not checked

Finite checks verify the algebraic identities and small-`u` exhaustive
pair-moment inequalities, while the `b = 12` `flint.nmod_poly` +
`flint.arb` pipeline rigorously certifies Clause (c.2); the general
statements for all `t, b, u, a` and Clause (e)'s drop-in integration
follow from the written proof.
