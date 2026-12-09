---
name: theory/g1_tower/L13737_positive_headroom_clearance_cycle_and_p1b_ceiling/evidence
desc: |
  Zero-assert 256-bit flint.arb, exact integer, and exhaustive C verification
  for L13737 covering the J = 2^70 positive-headroom (V2) clearance cycle,
  all 54 unit twists mod 81 of f_81, exact P1-B negative-mass ceiling ratios,
  exhaustive min C_1(64) = 34,098,946,047 through 2^35, Z_1^(5)(64) < 2^(-154),
  and the V^15 (U - (x + 1) V) obstruction to L13718(b).
tags: []
sources: []
created: 2026-12-09T02:30:00Z
updated: 2026-12-09T02:30:00Z
---

# theory/g1_tower/L13737_positive_headroom_clearance_cycle_and_p1b_ceiling/evidence

[[theory/g1_tower/L13737_positive_headroom_clearance_cycle_and_p1b_ceiling/_index|..]]

[[theory/g1_tower/L13737_positive_headroom_clearance_cycle_and_p1b_ceiling/evidence/main.py|main.py]]: Verification driver for L13737.

***

The verification driver [main.py](main.py) runs 256-bit `flint.arb` ball
arithmetic, exact integer arithmetic, and (in full mode) the exhaustive C scan
in `assets/min_c1_64.c` to verify:

1. **Clause (a1) — Positive-headroom `(V2)` clearance cycle ($J = 2^{70}$):**
   certifies $b = 64\log_2(3/2)$, exact $S = \lceil b J \rceil + 1$,
   $2^{b J - S} \in (1/4, 1/2)$, $S/J \in (37, 38)$, $g_i \in \{37, 38\}$ and
   clearances $192 - 2 g_i \in \{116, 118\}$ on sampled endpoints, the bank
   enclosure $4 < 10 < \frac{32}{3}(1 - 2^{-37}) < m_i < 256$, and
   $3^{64} \equiv 1 \pmod{256}$.
2. **Clause (a2) — All $54$ unit twists mod $81$ of $f_{81}$:** checks all
   $54 \times 81 = 4{,}374$ exact integer Lyapunov inequalities for
   $f_{81}^{(q)}(z) = f_{81}(q^{-1} z \bmod 81)$ across every
   $q \in (\mathbb{Z}/81\mathbb{Z})^\times$, certifying the transfer for every
   odd $q$ coprime to $3$.
3. **Clause (b1) — `P1-B` negative-mass ceiling:** recomputes $p_{64}$ in
   256-bit `flint.arb` ($10^{15} p_{64} \in [397364298, 397364299]$) and
   certifies $2\rho/(1 - \rho) < 0.00016\%$ at $R = 2$ and $< 0.00032\%$ at
   $R = 4$.
4. **Clause (b2) — Exact $\min C_1(64) = 34{,}098{,}946{,}047$ and
   $Z_1^{(5)}(64) < 2^{-154}$:** replays $x_* = 34{,}098{,}946{,}047$ in exact
   integer arithmetic all the way to $1$ ($d_0 = 13, g_0 = 1, d_1 = 22, Q_0 = 64, Q_1 = 7$),
   certifies $(x_* + 1)^5 > 2^{174}$ and $2^{-174} + 2^{-155} < 2^{-154}$, and
   in full mode compiles and executes `assets/min_c1_64.c` in a temporary
   directory to verify exhaustively over all $1 \le m \le 2^{22}$ ($x \le 2^{35}$)
   that $|C_1(64) \cap [1, 2^{35}]| = 1$ and $|C_2(64) \cap [1, 2^{35}]| = 0$.
5. **Clause (b3) — `L13718(b)` algebraic obstruction:** checks degree, max
   coefficient magnitude, and exact vanishing of $F_x(U, V) = V^{15}(U - (x + 1) V)$
   at $[x + 1 : 1]$, together with the grid thresholds $0.04785 \cdot 2^{20} > 50174$
   and $1/23 > 10^{-8} > 1/(100 \cdot 2^{20})$.

## What the run cannot show

In `--quick` mode, the full $x \le 2^{35}$ C scan is replaced by a pure-Python
exhaustive scan through $x \le 2^{26}$ plus exact replay of $34{,}098{,}946{,}047$;
run default (full) mode to execute the complete $x \le 2^{35}$ exhaustive
certificate.

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13737_positive_headroom_clearance_cycle_and_p1b_ceiling/evidence/main.py
```
