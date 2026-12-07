---
name: theory/spine_potential/L13608_global_l13533_base2_moment_ceiling/evidence
desc: |
  Direct Base-2 moment checks and strictly decidable 256-bit arb
  certification for L13608: Lemma (a) on b in {1, 2, 4, 6}, closed-form
  flat ceiling (> 922019/1000000), and N = 4000 monotonicity-enclosure
  certification of beta >= 9229/10000 (eta <= 771/10000).
tags: []
sources: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-07T10:07:22Z
---

# theory/spine_potential/L13608_global_l13533_base2_moment_ceiling/evidence

[[theory/spine_potential/L13608_global_l13533_base2_moment_ceiling/_index|..]]

[[theory/spine_potential/L13608_global_l13533_base2_moment_ceiling/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/spine_potential/L13608_global_l13533_base2_moment_ceiling/evidence/main.py
uv run --no-sync python wiki/theory/spine_potential/L13608_global_l13533_base2_moment_ceiling/evidence/main.py --quick
```

## What is checked

Using `numpy` and 256-bit `flint.arb` ball arithmetic, [main.py](main.py)
verifies:

- **Clause (a) direct Base-2 lower bounds:** computes exact Base-2
  moments `A_(k,b)(z)` for `b in {1, 2, 4, 6}` (`{1, 2, 4}` in
  `--quick`), `k in {2, 3, 4, 8}`, and `z in {0.5, 1.0, 1.5, 2.0, 3.0}`,
  checking both the flat Jensen lower bound and the `d = 0` diagonal
  lower bound.
- **Clause (c.1) closed-form flat ceiling:** certifies in 256-bit
  `flint.arb` at `p_1 = 23/40`, `p_2 = 679/1000` that `2 alpha p_1 > 1`,
  `p_1 < theta < p_2`, `lambda^* alpha p_2 < 1/2`, and
  `2 lambda^* > 922019/1000000`.
- **Clause (c.2) tilt-kink ceiling:** certifies in strictly decidable
  256-bit `flint.arb` at `p_1 = 289/500`, `p_2 = 337/500`,
  `lambda_0 = 46145/100000` across `N = 4000` equal subintervals
  using sound interval minima
  `min_lb.min(cand)` that `psi_(lambda_0)(p_1) > 0.9450666709`,
  `psi_(lambda_0)(p_2) > 0.9048737534`, and
  `m_1 psi_(lambda_0)(p_1) + m_2 psi_(lambda_0)(p_2) - 2 lambda_0 > 0`.

## What is not checked

The direct Base-2 moment check covers finite `b <= 6`; the universal
bounds for all `b >= 1`, `K`, `Z`, and `L > 1` follow from the written
proof together with the rigorous 256-bit `flint.arb` certification in
clause (c).
