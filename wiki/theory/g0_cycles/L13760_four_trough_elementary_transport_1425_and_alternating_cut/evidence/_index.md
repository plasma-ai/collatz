---
name: theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/evidence
desc: |
  Zero-assert exact Fraction and 2500-bit flint.arb verification suite for
  L13760 reconstructing all 64 decision trees in transport1425.json (3,920
  nodes, 3,187 leaves), spectral rate D_*^(1/16) and all eight rational
  fourth-power Lyapunov weights, the scoped 62->138->62 cut, and empirical
  non-cyclic and true-trough 4-tuple checks.
tags: []
sources: []
created: 2026-12-10T07:18:42Z
updated: 2026-12-10T07:18:42Z
---

# theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/evidence

[[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/_index|..]]

[[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/evidence/main.py|main.py]]: Zero-assert exact Fraction and 2500-bit flint.arb verification driver for L13760.

[[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/evidence/transport1425.json|transport1425.json]]: Finite rational disjunctive decision-tree certificate (64 trees, 3,920 nodes, 3,187 leaves) for the 8-bin four-circuit transport of L13760.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/evidence/main.py
```

Exit status 0 means every check passed. Default (full) mode finishes in under
two seconds and `--quick` finishes in under one second, using exact Python
integers, `Fraction`, and certified 2500-bit `flint.arb` ball arithmetic; all
inputs come from the script and [transport1425.json](transport1425.json) beside
it.

**What is checked.**

1. **Scalar guards and four-trough stress point (Clauses `(a)` and `(b3)`).**
   Certifies $9906/6250 < \log_2 3 < 317/200$, exact rational all-distance
   prefactor $45112655295431 / 23149125000000 = 1.948784470... < 1.94878448$,
   exact $\max_{t \in [0, 1]} t / w(t) = 10^6 / 1416187$, geometric sum guard
   $< 5$, elementary slope $1 / \ln(57/40) > 2.82348$, and the saturated
   three-run stress point $< 0.351 H_1$ with explicit `.upper()`/`.lower()` ball
   endpoints.
2. **Exact four-circuit certificate and spectral Lyapunov weights (Clauses `(b1)` and `(b2)`).**
   Reconstructs all base inequalities and all Type 1 and Type 2 disjunctions
   from scratch in exact `Fraction` arithmetic, checks complete coverage and
   nonnegative integer duals across all $64$ trees ($3{,}920$ nodes, $3{,}187$
   leaves, maximum leaf bound $< 4.122946 < (57/40)^4$), computes the exact
   critical cycle $1 \to 5 \to 6 \to 7 \to 1$ with product $D_*$, verifies
   $D_*^{1/16} \in (1424623323407/10^{12}, 1424623323408/10^{12})$, verifies all
   eight exact rational fourth-power Lyapunov weights $Y_0, \dots, Y_7 \ge 1$
   satisfying $Q_{a b}^4 Y_b \le D_* Y_a$, and certifies the restart floor
   $20000 \max_a Z_a < 20018.77002$.
3. **Scoped `62 -> 138 -> 62` alternating pair cut (Clause `(c)`).**
   Verifies all four exact `Fraction` inequalities (endpoint separation,
   $M_0 > M_1$, $L_0 < L_1$, and $H_2 / H_0 < (69979/50000)^2$).
4. **Empirical non-cyclic orbit and true-trough 4-tuple checks (Clauses `(a)` and `(b)`).**
   Walks genuine non-cyclic four-circuit trajectories starting down to $x_0 = 1$
   (full mode: $20{,}312$ starts up to $25{,}000$ bits; `--quick`: $1{,}114$
   starts up to $5{,}000$ bits) through the actual decision trees of
   `transport1425.json` to valid leaves satisfying $P_4 / \max(P_0, 20000) \le Q_{b_0, b_4}$,
   and verifies $0 < c < 2^S$, $\operatorname{sgn}(D) = \operatorname{sgn}(R_0 R_1 - R_2)$,
   and $H_3 \ge H_1 + 4 \implies D > 0$ on genuine true-trough $4$-tuples
   (full mode: $4{,}308$ tuples from odd $x_0 \equiv 3 \pmod 4 < 20{,}000$;
   `--quick`: $x_0 < 4{,}000$).

**What the run cannot show.** Universal quantification over all positive integer
orbits and all true-trough triples rests on the algebraic reductions proved on
[the proof page](../_proof.md).
