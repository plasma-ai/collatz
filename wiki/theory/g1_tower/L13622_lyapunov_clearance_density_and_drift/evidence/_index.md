---
name: theory/g1_tower/L13622_lyapunov_clearance_density_and_drift/evidence
desc: |
  Exact integer, Fraction, and 133-bit flint.arb verification for L13622:
  all 81 Lyapunov checks, exact geometric sums W(6002/10000) and
  W_exit(8556/10000), 3-case balance, occupation induction coefficient,
  p_64 recursion, (p=3, r=2, a=535) witness to 1, and x <= 131072 audit.
tags: []
sources: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T11:08:10Z
---

# theory/g1_tower/L13622_lyapunov_clearance_density_and_drift/evidence

[[theory/g1_tower/L13622_lyapunov_clearance_density_and_drift/_index|..]]

[[theory/g1_tower/L13622_lyapunov_clearance_density_and_drift/evidence/main.py|main.py]]: ...

***

The verification driver [main.py](main.py) verifies every computational
step of L13622 in exact integers, `Fraction`, and 40-digit (~133-bit)
certified `flint.arb` ball arithmetic:

1. All 81 exact integer Lyapunov inequalities `1000 (L f_81)(z) <= 3001 f_81(z)`
   and `eta_81 in (0.08122334, 0.08122335) > 812/10000`.
2. Closed-form geometric sums `W(6002/10000) < 1` and
   `W_exit(8556/10000) < 1` at `u = 64`, and exact `Fraction` 3-case
   balance certifying thin-set `9764/10000 < 42/43` and uniform density
   error `9769/10000 < 43/44`.
3. Finite-segment occupation induction constant
   `10.487060... < 12` (`H_2(p_0) < 19/20`).
4. Certified `10^15 p_64 in (397364298, 397364299)`, full-to-1 replay of
   the `(p = 3, r = 2, a = 535)` least-start witness (`N = 2672`,
   `2663`-bit `m_0`, exact max clearance `12` at `+3` steps), and (in
   full mode) exact `1 <= x <= 131072` enumeration certifying `[601, 33, 1]`
   and literal signed sums `10^9 B_(2,7) > 0`, `10^9 B_(3,7) < 0`.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L13622_lyapunov_clearance_density_and_drift/evidence/main.py
```
