---
name: theory/g0_cycles/L13762_certified_cycle_circuit_floor_138_under_barina_f71/evidence
desc: |
  Zero-assert exact integer, Fraction, and 2500-bit flint.arb verification
  suite for L13762 regenerating all 40 rise rows, checking the five named
  Farey brackets (p35..p49), root cascade K_0 -> 91 -> 81, marked convolutions
  at B = 80 and 85, explicit .upper()/.lower() exclusion of all 45 cell/pair
  combinations for 1 <= m <= 137, and the exact m = 138 open pair at (73, p41).
tags: []
sources: []
created: 2026-12-10T07:22:00Z
updated: 2026-12-10T07:22:00Z
---

# theory/g0_cycles/L13762_certified_cycle_circuit_floor_138_under_barina_f71/evidence

[[theory/g0_cycles/L13762_certified_cycle_circuit_floor_138_under_barina_f71/_index|..]]

[[theory/g0_cycles/L13762_certified_cycle_circuit_floor_138_under_barina_f71/evidence/main.py|main.py]]: Zero-assert exact integer, Fraction, and 2500-bit flint.arb verification driver for L13762.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g0_cycles/L13762_certified_cycle_circuit_floor_138_under_barina_f71/evidence/main.py
```

Exit status 0 means every check passed. Default (full) mode finishes in about
twenty seconds (including full regeneration of all $40$ rise rows), and
`--quick` finishes in under two seconds, using exact Python integers,
`Fraction`, and certified 2500-bit `flint.arb` ball arithmetic with explicit
`.lower()`/`.upper()` endpoint comparisons.

**What is checked.**

1. **Scalar guards, `L13760` consistency, and five named Farey brackets.**
   Verifies `L328` conversion constants, geometric sum constant $< 5$, exact
   agreement with `L13760/evidence/transport1425.json`'s grid and weights, and
   exact reconstruction of the five named unimodular Farey thresholds `p35`,
   `p39`, `p41`, `p43`, and `p49`.
2. **Forty natural rise rows.** In full mode, regenerates and certifies all
   $40$ rows of `L13761(c)` (widths $2$–$5$ through $37{,}351$ bits) from exact
   $2$-adic congruences; in `--quick`, checks six representative rows.
3. **Root cascade, marked-population convolutions, and $M = 137$ exclusion (Clause `(a)`).**
   Verifies the exact cascade
   $K_0 = 118{,}205{,}154{,}562{,}059{,}262{,}182{,}597{,}424 \to R = 91$
   ($K_1 = 1{,}135{,}071{,}822{,}937{,}691{,}499{,}741$) $\to R = 81$
   ($K_2 = 1{,}134{,}879{,}162{,}296{,}603{,}674{,}218$), explicitly verifies
   all superadditivity inequalities $D_B(a) + C_B(n - a) \le C_B(n)$ at
   $B \in \{80, 85\}$, excludes all $45$ admissible cell/pair combinations
   (confirming $16$ non-primitive pairs and minimum relative clock margin
   $> 0.53\%$) via explicit `.upper()`/`.lower()` ball arithmetic, and
   spot-checks small caps $m \in \{1, 2, 10, 59, 100\}$.
4. **Exact $M = 138$ frontier (Clause `(b)`).** Confirms that at $M = 138$ the
   first open relaxation is cell $b = 73$ ($H_{\min} \in (73, 74]$) with
   coprime pair $(N, K) = (325919355854421968365, 205632218873398596256)$.

**What the run cannot show.** In `--quick` mode, the heavier rise rows are
omitted (run default mode to regenerate all $40$ rise rows). No nontrivial
positive integer cycle is known to exist, so the program certifies the finite
steps of the contradiction rather than testing cycle instances; Barina's $F_{71}$
verification and the cited corpus claims (`L3`, `L328`, `L13760`, `L13761`)
rest on [the proof page](../_proof.md) and the cited sources.
