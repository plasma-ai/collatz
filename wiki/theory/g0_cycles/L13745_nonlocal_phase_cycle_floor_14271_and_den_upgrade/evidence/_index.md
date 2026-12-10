---
name: theory/g0_cycles/L13745_nonlocal_phase_cycle_floor_14271_and_den_upgrade/evidence
desc: |
  Zero-assert exact Fraction, 256-bit/18000-bit flint.arb, and exhaustive C11
  verification suite for L13745 covering the full [1, 23*2^20] descent, exact
  cell scan and unimodular certificate, DEN thresholds, CF-8228, and
  rational/signed cycle controls including the mechanical (21565, 13606) and
  (22619, 14271) cycles.
tags: []
sources: []
created: 2026-12-10T00:53:44Z
updated: 2026-12-10T00:53:44Z
---

# theory/g0_cycles/L13745_nonlocal_phase_cycle_floor_14271_and_den_upgrade/evidence

[[theory/g0_cycles/L13745_nonlocal_phase_cycle_floor_14271_and_den_upgrade/_index|..]]

[[theory/g0_cycles/L13745_nonlocal_phase_cycle_floor_14271_and_den_upgrade/evidence/main.py|main.py]]: Exact Fraction, flint.arb, and C11 verification driver for L13745.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g0_cycles/L13745_nonlocal_phase_cycle_floor_14271_and_den_upgrade/evidence/main.py
```

Exit status 0 means every check passed. Default (full) mode runs in under five
seconds; `--quick` mode runs in under two seconds. Every numerical check uses
exact Python `int`/`Fraction` arithmetic or certified `flint.arb` ball
arithmetic (zero bare `assert`s, zero uncertified float comparisons).

**What is checked.**

1. **Clause `(a)` — Exhaustive finite descent (`assets/band_verify.c`).**
   Verifies `assets/band_verify.c` is present and compiles cleanly with
   `cc -std=c11 -O2 -Wall -Wextra -Werror`. In default (full) mode, executes
   the compiled C11 verifier over all $8{,}388{,}607$ odd seeds in $[3, 2^{24})$,
   all $524{,}288$ odd seeds in $(2^{24}, 17 \cdot 2^{20})$, and all
   $3{,}145{,}728$ odd seeds in $(17 \cdot 2^{20}, 23 \cdot 2^{20})$, checking
   exact counts, extrema (`longest=292` at `20638335`, `peak=153148462601876`
   at `19638399`, `max_blocks=26`; lower-gap `gap_longest=216` at `17392879`,
   `gap_peak=30171305459816` at `16786431`), and zero overflow. In `--quick`
   mode, compile-checks `assets/band_verify.c` and replays the extremal seeds,
   boundary seeds, and a strided sample of band/gap seeds in exact Python
   integer arithmetic (including cross-checking the 12-step affine block
   formula).
2. **Clause `(b)` — Unimodular basis certificate and full all-denominator scan.**
   Certifies $\det((485, 306), (1054, 665)) = 1$, rational `2 atanh(t)`
   enclosures for $\ln 2$, $\ln(3/2)$, and $\theta = \log_2 3$, $0 < u < 2$,
   and scans every $1 \le k \le 14{,}271$ with certified outward millionth
   enclosures confirming the exact four cells $(19457, 12276)$,
   $(20511, 12941)$, $(21565, 13606)$, and $(22619, 14271)$, the exclusion of
   the first three (gap $> 0.005817$ at $k = 13{,}606$), and survival of
   $(22619, 14271)$. Also cross-checks the same four cells and $x_{\mathrm{ub}}$
   in 256-bit `flint.arb`.
3. **Clause `(c)` — Certified 18,000-bit CF-$8228$ and all six `DEN` cutoffs.**
   Certifies $4{,}748$ continued-fraction terms of $\log_2 3$ crossing $2^{8192}$
   with $\max_{1 \le r \le 4747} a_r = 8228$, verifies the outward millionth
   enclosures for $B_1(22619)$ and $B_2(22619)$, monotonicity for $d \le 4$,
   the `L13505(b)` tail bound $> 2^{8100}$, and all six strict thresholds
   `109.00`, `0.52535`, `0.000012201` (Branch 1) and `535.20`, `12.6641`,
   `0.0070904` (Branch 2).
4. **Hostile and physical controls.** Verifies exact signed phase transport and
   band-hit counts on the seven rational/signed cycles `-5`, `-17`, `-19/11`,
   `23/5`, `187/5`, `3811/29`, and `7/25`; checks the `L13737` cycle ratio
   $4/3 < 3^{64}/2^{101} < 11/8$; and (in full mode) constructs and replays the
   exact balanced-exponent rational cycles at $(21565, 13606)$ (min floor
   `21,934,179`, `1,863` band hits) and $(22619, 14271)$ (min floor
   `32,525,517`, `0` band hits).

**What the run cannot show.** No nontrivial positive integer cycle is known to
exist, so the checks verify the finite descent certificate, exact inequalities,
and rational controls rather than an actual integer cycle; the analytic inputs
`L328`, `L13505(b)`, and `L13628(1a)` rest on [the proof page](../_proof.md)
and the cited claims.
