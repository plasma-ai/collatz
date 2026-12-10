---
name: theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/evidence
desc: |
  Zero-assert exact integer, Fraction, and 256-bit flint.arb verification for
  L13744 covering boxing/contraction constants, aligned fertile parents up to
  500, exact one-edge run-graph weak-component ranks for 3x+1/3x-1/3x+5
  through k = 16, exact fair-kernel vs complete-period balanced fusion across
  all four maps (including 3x+5 mod-5 veto), and branch-13 deficient-block
  censuses at k = 16 and k = 18.
tags: []
sources: []
created: 2026-12-10T00:54:00Z
updated: 2026-12-10T00:54:00Z
---

# theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/evidence

[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|..]]

[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/evidence/main.py|main.py]]: Verification driver for L13744.

***

The verification driver [main.py](main.py) runs exact integer, `Fraction`, and
256-bit `flint.arb` ball arithmetic (with zero bare `assert`s and zero
uncertified floats) to verify:

1. **256-bit `flint.arb` certification of analytic constants:** verifies
   $d_* = 3/\ln(4/3) = 10.428178490346...$, $1/(2 d_* \ln 2) > 1/100$,
   $1/100 + (10.46 - d_*)\ln 4 = 0.054113979394... < 1$, the ternary pair contraction
   $\kappa = (\sqrt{2} + \sqrt{6})/4 = 0.965925826289... < 1$, the quinary
   contraction failure $(\sqrt{1/2} + \sqrt{5/2})/2 = 1.144122805635... > 1$,
   $K_* = (1 - \frac{1}{2}\log_2 3)^{-1} = 4.818841679306... < 5$, and
   $\sqrt{3}/2 < 1$.
2. **Clause (a) — Aligned parents and exact one-edge run-graph components:**
   verifies that every positive odd $y < 500$ coprime to $3$ has exactly two
   aligned fertile odd parents $w = (2^e y - 1)/3$ ($2 \le e \le 7$) with
   $F(w) = y$, checks the signed $3 x - 1$ nonperiodic parents $11 \to 1$ and
   $107 \to 5$, and computes exact $G(2^k, 1)$ top-two weak-component source
   counts for $3 x + 1$, $3 x - 1$, and $3 x + 5$ at $k = 10, 14$ (and
   $k = 16$ in full mode), reproducing the exact $3 x - 1$ ranks
   $(152, 137)$, $(2193, 2184)$, and $(9127, 8645)$.
3. **Clause (b1) — Exact fair-kernel vs. complete-period balanced fusion:**
   propagates the `L1000` primitive-pair kernel from $(0, -h)$ with exact
   integer multiplicities and matches it against brute-force physical balanced
   meetings on a complete period $[0, 2^k)$ across all four maps
   $(3, 1), (3, -1), (3, 5), (5, 1)$ and gaps $h \in \{1, 5, 15\}$ at
   $k = 10, 12, 14$ (and $k = 16$ in full mode), checking exact sign symmetry
   between $3 x + 1$ and $3 x - 1$, exact boundary-omission counts, and the
   $3 x + 5$ mod-$5$ veto (zero balanced meetings whenever $5 \nmid h$).
4. **Clause (b2)–(b3) — Box automaticity, branch-$13$ suffix, and exact
   deficient-block censuses:** verifies $(27/4)^k < 8^k$, at most $3$ two-step
   predecessors for every $1 \le y \le 200$, exact replay
   $13 \to 20 \to 10 \to 5 \to 8 \to 4 \to 2 \to 1$ with reverse odd gaps
   $(4, 3)$ summing to $7 \ne 1 + 2 \cdot 3^{327501}$, and exact branch-$13$
   censuses on $[1, 2^k)$ at $k = 16$ (totals
   `(51385, 28805, 22580, 3734, 1290)` across $4{,}096$ blocks) and in full
   mode at $k = 18$ (totals `(210790, 114381, 96409, 14380, 4518)` across
   $16{,}384$ blocks).

## What the run cannot show

Finite checks verify exact constants, finite-scale weak-component ranks,
complete-period fair-kernel identities, and branch-$13$ block censuses; the
asymptotic linear component mass (Clause (a)) rests on Lau (2026) Theorem 1.3
and Inselmann (2024) Theorem 1.9/3.7 (or `L13709(c1)`), and the asymptotic
pair-fusion equivalence and omitted-branch lower limit (Clause (b)) rest on
`L1000`, `L13709(c1)`, and `L13734(c1)` as proved on [the proof page](../_proof.md).

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/evidence/main.py
```

Expected runtime: under six seconds in full mode; under two seconds with
`--quick`.
