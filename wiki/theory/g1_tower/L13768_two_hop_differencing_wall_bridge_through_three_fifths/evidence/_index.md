---
name: theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths/evidence
desc: |
  Zero-assert exact int, Fraction, and 256-bit flint.arb verification suite
  for L13768 certifying all four clearance-normalization conversions, all
  three two-hop wall exclusions (0.56 divisibility, 0.58 prime-free Pade,
  0.60 two-bound Chebyshev Pade at N_0 = 6.25 * 10^7 and N_0 = 7.5 * 10^10
  with zero Rosser-Schoenfeld cells), continuous-model carry compression,
  and empirical difference-master identities.
tags: []
sources: []
created: 2026-12-10T07:15:48Z
updated: 2026-12-10T07:15:48Z
---

# theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths/evidence

[[theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths/_index|..]]

[[theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths/evidence/main.py|main.py]]: Self-contained zero-assert exact Fraction and 256-bit flint.arb verification driver for L13768.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths/evidence/main.py
```

Exit status 0 means every check passed. Both default (full) and `--quick`
modes finish in under one second using exact Python `int`/`Fraction`
arithmetic and 256-bit `flint.arb` ball arithmetic (zero bare `assert`s,
zero external data files).

**What is checked.**

1. **Single-hop bootstrap and four-normalization equivalence.** Certifies
   $s = 1.5847 < \theta/(1 + 10^{-4})$, $t = 1.5852 > U + 10^{-4} + 10^{-11}$,
   $b = 0.5401 t < 1$, $l_- = s - t b > 0.2275$, $d_1 > 0.63 d_0$, and all
   four clearance-normalization conversions into
   $0.4599 \le g_i / L_i \le c_* + 0.0001$.
2. **Clause `(a)` — `c_* = 0.56` divisibility contradiction (zero-import).**
   Verifies $w - l_+ > 0.00527$ in exact `Fraction` arithmetic and encloses
   the continuous zero-bank divisibility cutoff in $(0.561421, 0.561422)$.
3. **Clause `(b)` — `c_* = 0.58` prime-free Padé contradiction (zero-import).**
   Recomputes the Place-3 `(13/25, 21/50)` prime-free row ($\sigma = 0$,
   $N_0 = 2000$) from scratch in 256-bit `flint.arb` and certifies strict
   positive slacks $> 0.00225$ (Branch 1) and $> 0.06704$ (Branch 2).
4. **Clause `(c)` — `c_* = 0.60` two-bound Chebyshev Padé contradiction
   (BKLNW Cor 2.1 + Schoenfeld 1976 Thm 6\* only).** Recomputes Place-3
   `(3/5, 9/25)` using strictly cells with $u N_0 \ge 1{,}155{,}901$ (zero
   Rosser–Schoenfeld 1975 cells!) at both $N_0 = 6.25 \times 10^7$ ($34$
   cells, slacks $> 0.01715$ and $> 0.12812$) and the realized scale
   $N_0 = 7.5 \times 10^{10}$ ($48$ cells, slacks $> 0.01750$ and
   $> 0.12847$).
5. **Continuous-model carry compression and empirical difference-master
   controls.** Certifies $1 - r^2 / [\theta(1 - r)] \in (0.3071, 0.3072) < 0.32$
   versus direct composition $(1 + 0.60 r)/(1 + r) > 0.844 > 0.60$ at
   $g/L = 0.60$, and checks the exact oddness, nonvanishing, and
   $|J| \le \max(X \rho_0, Y \rho_1)$ identity on genuine consecutive
   ordinary Collatz hops with $l > 0, k' > 0$.

**What the run cannot show.** Universal quantification over all triples with
$d_0 \ge 10^{12}$ rests on [the proof page](../_proof.md), and Clause `(c)`
depends on BKLNW (2021) Corollary 2.1 and Schoenfeld (1976) Theorem 6\* at
their library read status (*claims checked; proofs not verified*); Clauses
`(a)` and `(b)` are completely self-contained.
