---
name: theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/evidence
desc: |
  Exact integer, 60-digit mpmath.iv, and archived zero-float C verification
  suite for L13707 checking Clause (a) F(z) > B counterexamples and s08/rotation
  controls, the complete 4-D Pade cell certificate (1,874 vertices, 873 cells),
  exact depth-12 binary H_3(f), archived Base-3 cubic gap operator
  (48372880 at depth 8), 32-term rational log saving > 0.056032, live
  carry-automaton replays and obstructions for 3x+d and 5x+1, and 4-map
  control counts.
tags: []
sources: []
created: 2026-12-08T15:00:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/evidence

[[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_index|..]]

[[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/evidence/main.py|main.py]]: Primary verification driver for L13707 (runs all pure-Python and archived C certificates live).

***

The verification driver [main.py](main.py) runs exact integer/rational checks,
60-digit `mpmath.iv` interval arithmetic, and the archived C certifier
[util/base3_cubic_cert.c](util/base3_cubic_cert.c) to verify:

1. **Clause (a) regression & auxiliary bounds:** verifies that
   `z = 704623, 837799` (`3x+1`, $F(z) = 1$), `z = 25` (`3x-1`, $F(25) = 17$),
   and `z = 251` (`3x+5`, $F(251) = 187$) are genuine $1/16$-tilted heads with
   $F(z) < z$ (confirming $F(z) > B$ is mandatory in $S_c(B)$); verifies the
   renewal contraction $\rho = (4/3)^\alpha (3/5) < 19/20$ ($U < 45$), the
   7-step irrational rotation gap $2\alpha - 3 < 1/4$, and `s08` prefix ratios.
2. **Clause (b) full live certificates:**
   - $1/\ln 2 \in (1.44268, 1.44271)$;
   - exact Padé order $(u + n + 1)$, nonvanishing determinant at $x = -8$, and
     Lucas odd-prime divisibility;
   - **complete 4-D Padé cell certificate** (`1,874` distinct vertices, `873`
     accepted cells `(0, 42, 92, 55, 134, 148, 181, 173, 48)` across depths
     `0..8`, minimum margin `// D_* == 5`, and all 6 exact rational
     $\lfloor 10^5 \log_2 x \rfloor + 1$ inequalities);
   - **exact depth-12 binary cubic pair-correlation energy** $H_3(f)$
     ($n = 4096$, $H_3(f) \bmod 2^{64} = \texttt{7901d800145eaa01}$, quotient bit
     length `19`) and the small-depth $H_3(f) = \sum P_f(v, w)^2$ identity;
   - **live zero-float C depth-8 Base-3 cubic gap operator**
     ([util/base3_cubic_cert.c](util/base3_cubic_cert.c) compiled with
     `cc -O3` and run live, certifying $\Lambda = 48372880 / 10^8$ in full mode
     or depth-6 `48842236 / 10^8` under `--quick`);
   - **exact 32-term rational `atanh` scalar derivation** of
     $v, C_0, E_0$ ($10^{12}$-scaled floors `-528704823041, -330528299253, 949964598940`),
     $v + \alpha/3 < 0$, $C_0 > -1.994/6$, exceptional-tail savings $> 0.030 t$,
     and saving $\ge 56032561249/10^{12} > 0.056032$ ($> 15{,}980\times$ Nashida).
3. **Clause (c) full live escape & carry-automaton checks:** exact binomial
   entropy and irrationality-measure inequalities for `3x+d` ($C < 9/2$) and
   `5x+1` ($C < 5^{31}/2^{69}$, $C = 63/8$), **live exact carry-automaton
   replays** for $(3, 316, 501, 182, 4)$ and $(5, 4307, 10000, 2802, 14)$
   (0 non-two nonzero transfers; bit lengths `83, 3294`; residues
   `390938541, 268281850` mod $10^9 + 7$), both explicit carry obstructions
   ($53/84$ and $H = 2817$), and the 4-map control `(367, 367, 367, 1916)` on
   $[8192, 16384)$.

## What the run cannot show

The asymptotic steps (the Selberg elementary PNT limit in Step 1, the `s02`/`s04`/`s08`/`s14.1-14.3`
density limits in Clause (a), and the external irrationality-measure theorems
in Clause (c)) are analytic proofs checked on `_proof.md`; all finite
computational certificates in the proof are replayed live by [main.py](main.py).

Run from the repository root (takes $\approx 6\text{s}$ full, $< 1.5\text{s}$ with `--quick`):

```sh
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/evidence/main.py
```
