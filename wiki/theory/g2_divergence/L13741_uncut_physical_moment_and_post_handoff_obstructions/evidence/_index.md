---
name: theory/g2_divergence/L13741_uncut_physical_moment_and_post_handoff_obstructions/evidence
desc: |
  Zero-assert 256-bit flint.arb and exact integer verification for L13741
  checking all numerical thresholds (0.000889456..., 4.937441899...,
  0.149576377..., 0.211804658..., 4.847136556..., 0.021924506...,
  1.892789260...), live replay of the 3x + 5 cycle 19 and 3x - 1 start 2^L,
  and exact integer verification of v = 2^(h+1) - 1 for k = 4..40.
tags: []
sources: []
created: 2026-12-09T02:30:00Z
updated: 2026-12-09T02:30:00Z
---

# theory/g2_divergence/L13741_uncut_physical_moment_and_post_handoff_obstructions/evidence

[[theory/g2_divergence/L13741_uncut_physical_moment_and_post_handoff_obstructions/_index|..]]

[[theory/g2_divergence/L13741_uncut_physical_moment_and_post_handoff_obstructions/evidence/main.py|main.py]]: Verification driver for L13741.

***

The verification driver [main.py](main.py) runs 256-bit `flint.arb` ball
arithmetic and exact integer orbit replays to verify:

1. **Clause (a) — 256-bit `flint.arb` certification of all moment thresholds
   and obstruction floors:** verifies $20\eta - 1 = 0.000889456233387...$,
   $3x - 1$ floor $\log_2(1 - p) + 19\log_2(2 p) = 4.937441899093899...$,
   $K_* = 4.818841679306418...$, cycle-basin floors
   $K_* f(1/2) + (20 - K_*) f(3/5) = 0.149576377344424...$ and
   $K_* f(1/2) + (20 - K_*) f(1/\log_2(22/7)) = 0.211804658845508...$,
   shifted-interval floor $20\log_2(2 p) - (K_*/2)\log_2(p/(1 - p)) = 4.847136556165791...$,
   and the $k = 2$ gap $\Delta(\nu_1) = 0.021924506615178... < 0.022280$.
2. **Clause (a) — Exact orbit replays:** replays the $3x + 5$ cycle
   $19 \to 31 \to 49 \to 76 \to 38 \to 19$ (period $5$, $3$ odd steps,
   $3 \nmid 19$), replays $n = 2^L$ on $3x - 1$ for $L = 1, \dots, 40$
   confirming exact $s_{20 L}^{(-1)}(2^L) = 19 L$, verifies $1..6$ reach $1$
   on $3x + 1$, and verifies $22^3 < 2^5 \cdot 7^3$.
3. **Clause (b) — Exact integer verification of $v = 2^{h+1} - 1$ for
   $k = 4, \dots, 40$:** checks exact $h = \lceil 3 k / \log_2 3 \rceil$
   ($3^{h - 1} < 2^{3 k} \le 3^h$), $\lfloor \log_2 v \rfloor = h$, exact
   uncapped $h$-step shortcut replay confirming $T_1^h(v) = 2 \cdot 3^h - 1 > R^3$,
   the scheduled block's exit by step $h - 1$
   ($T_1^{h-1}(v) = 4 \cdot 3^{h-1} - 1 > 3^h \ge H$),
   $R^{3/\sigma} < v < 4 R^{3/\sigma}$ ($3/\sigma = 1.892789260714372...$),
   and exact positive quarter-power charge ratio $1 - v^{1/4}/R^{3/4} \to 1$.

## What the run cannot show

The fixed-cylinder inverse-word lower bound in Clause (a2) rests on the
Vandehey-free `entropy_route` sections `s02`, `s04`, `s08`, and `s14`
Sections 14.1–14.3 (the selected density telescoped from `s14` (79)–(82)),
while the shifted-interval and $k = 2$
walls invoke `L13538(c)` and `L13735(f)(2)` as documented on
[the proof page](../_proof.md).

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13741_uncut_physical_moment_and_post_handoff_obstructions/evidence/main.py
```
