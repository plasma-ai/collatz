---
name: theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/evidence
desc: |
  Zero-assert exact integer, Fraction, and 2500-bit flint.arb verification
  suite for L13761 covering the mod-2^15 descent through 1,450,000,000 (1,296
  residues, 57,348,629 seeds), all 403 reduced cells (DEN > 3,611, conductor
  > 3,610, tail > 9,408), all 40 rise rows, unconditional m >= 60, universal
  m > 2.77 ln K across [60, 1850] and tail, and bounded-even-gap < 0.261395.
tags: []
sources: []
created: 2026-12-10T07:20:00Z
updated: 2026-12-10T07:20:00Z
---

# theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/evidence

[[theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/_index|..]]

[[theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/evidence/main.py|main.py]]: Zero-assert exact integer, Fraction, and 2500-bit flint.arb verification driver for L13761.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/evidence/main.py
```

Exit status 0 means every check passed. Default (full) mode finishes in about
forty seconds, and `--quick` finishes in under five seconds, using exact Python
integers, `Fraction`, and certified 2500-bit `flint.arb` ball arithmetic with
explicit `.lower()`/`.upper()` endpoint comparisons throughout.

**What is checked.**

1. **Scalar guards and `L13760` parameter cross-check.** Verifies `L328`
   conversion constants, $3 \ln 2 > 2$, $720 / \ln 2 < 2^{11}$,
   $\theta + 1/(3 W \ln 2) < 2$, geometric sum constant $< 5$,
   $1 / \ln(57/40) > 2.82348$, $(277/100)\ln\theta > 1$, and exact agreement
   with `L13760/evidence/transport1425.json`'s grid and weight ordinates.
2. **Self-contained mod-$2^{15}$ descent through $W = 1{,}450{,}000{,}000$ (Clause `(a)`).**
   Builds the exact $15$-step affine table, confirms $1{,}296$ surviving odd
   residues and $57{,}348{,}629$ seeds in $[3, W]$, and in full mode iterates
   every single seed to a strictly smaller positive integer (in `--quick`,
   verifies the table, survivor/seed counts, and boundary seeds near $3$,
   $2^{15}$, and $W$).
3. **Reduced-cell floor, `DEN > 3,611`, and conductor $F_1 > (2 N)^{3610}$ (Clause `(b)`).**
   Scans all $1 \le k < 2{,}000{,}000$, verifies all $403$ admissible coprime
   cells via strict `.lower()`/`.upper()` packing bisection, confirms tightest
   cell $(125743, 79335)$ with $g \le 120{,}686$ (`DEN > 3,611`,
   `conductor > 3,610`), and verifies the `L328` tail inequalities at
   $k \ge 2{,}000{,}000$ ($g < k^{15}$, `DEN > 9,408`, `conductor > 9,300`).
4. **Forty natural rise rows (Clause `(c)`).** In full mode, regenerates and
   certifies all $40$ rows (23 width-2 bitmask checks through $37{,}351$ bits,
   direct three-run check $(3, 134, 144)$, 11 meet-in-the-middle width-3 checks
   through $2{,}247$ bits, 3 width-4 checks, and 2 width-5 checks); in
   `--quick`, certifies the first five small two-run rows plus width-4 `(4, 80, 100)`.
5. **Unconditional $m \ge 60$ and universal $m > 2.77 \ln K$ (Clause `(d)`).**
   Certifies `spectrum_sweep(59, low=30)` with explicit `.upper()`/`.lower()`
   ball endpoints, certifies $m > 2.77 \ln K$ across every integer
   $60 \le m \le 1850$ (tightest ratio $2.774174...$ at $m = 395$), and
   certifies the infinite tail $m \ge 1851$ ($1850 s > 12.65 > 1$).
6. **Bounded even gaps `< 0.261395` (Clause `(e)`).** Evaluates all $14$ dyadic
   Farey intervals $[79335, 2^{17}] \dots [2^{29}, 2^{30}]$ and the `L328` tail
   $> 2^{30}$ with explicit `.upper()` comparisons and certifies
   $\max_i d_i / K < 0.261395$.

**What the run cannot show.** In `--quick` mode, the full $57{,}348{,}629$-seed
descent loop and the heavier rise rows are omitted; run default (full) mode to
verify every seed and all $40$ rise rows. Universal quantifiers over all
nontrivial cycles and the imported claims (`L3`, `L328`, `L13760`) rest on
[the proof page](../_proof.md) and the cited cards.
