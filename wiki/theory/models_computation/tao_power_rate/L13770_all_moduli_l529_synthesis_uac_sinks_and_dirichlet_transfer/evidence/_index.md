---
name: theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/evidence
desc: |
  Zero-assert 256-bit flint.arb, exact int/Fraction, and fmpq_mat verification
  for L13770 certifying all tightened exponents, 131,072 stopped prefixes,
  depth-14 width 149 (4,782,969 residues), AL Table 2.2 sum 9788, strict and
  clocked (>= k-shortcut run cover) sink checks, AP Cheeger bridges, odd-level
  Dirichlet rank and P_N(ker Q_N) across 24 (N, d) pairs, mixed phase splitting,
  trace 13/15, Gauss 1/sqrt(5), and 840 CRT escapes.
tags: []
sources: []
created: 2026-12-10T07:17:00Z
updated: 2026-12-10T07:17:00Z
---

# theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/evidence

[[theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/_index|..]]

[[theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/evidence/main.py|main.py]]: Zero-assert 256-bit `flint.arb`, exact `int`/`Fraction`, and `fmpq_mat` verification driver for L13770 Clauses (a)–(e).

***

The verification driver [main.py](main.py) uses 80-digit (> 260-bit) `flint.arb`
ball arithmetic, exact Python `int`/`Fraction` arithmetic, and exact rational
matrix ranks via `flint.fmpq_mat` (zero bare `assert`s) to check:

1. **Tight 256-bit `flint.arb` exponents (Clauses (b), (c), (e)):** full
   digit-locked enclosures for $\alpha = H_2(\log_3 2)$, $\delta = 1 - \alpha$,
   $\gamma_{14} = \log_2(149)/14 = 0.5156548943...$,
   $\gamma_{30} = \log_2(9788)/30 = 0.4418932795...$, entrance powers and log
   savings (`0.0884647848... / 1.3673028227...`, `0.1017292789... / 1.3474060816...`,
   `0.0476593840... / 1.4285109239...`), deep-arrival cutoff
   `3.0315417658...`, clocked $o(X^{1.04})$ endpoints
   `0.0873107904...` and `0.10188486336...`, and `L13741` moment floors
   `0.2118046588...`, `0.1495763773...`, `4.9374418990...`.
2. **Physical entrance alignment & ballot stopping (Clause (b)):** live
   first-entrance and run-boundary alignment via `L13769`'s transport across
   all three carries, exact source-AP partitions at $R = 4096$, exact depth-14
   inverse-tree width $B_{14} = 149$ at $v = 996452$ over all $3^{14} = 4{,}782{,}969$
   residues (depth-10 + direct exact check in `--quick`), AL Table 2.2 sum
   $9788$, and exhaustive $131{,}072$-prefix ballot injection check over
   $D \in \{1, 3, 16, 37\}$.
3. **Strict/clocked AP sink loads & Cheeger bridges (Clause (c)):** strict
   sink AP partitions, sterile exit load $= 1$, moment sandwich
   $M^2 \le P \le (X/2) M$, all-carry early localization, exact
   $\ge k$-shortcut completed-run cover $\implies$ full-horizon liveness across
   $k \in \{7, 9, 11\}$ and $d \in \{1, -1, 5\}$, and all three Cheeger bridges
   ($13 \to 5$ vs $85 \to 1$; $11 \to 1$ vs $43 \to 1$; $65 \to 25 \to 5$ vs
   $425 \to 5$) hitting all $7$ residue classes mod $7$ on both sides.
4. **Odd-level Dirichlet transfer, coherent lifting, and mixed-conductor phases
   (Clause (d)):** exact bounded odd-pair bijection with the unique $(1, 1) \mapsto -1$
   hole on $3x + 5$, full row rank of $Q - P_N(1)$ on 10 odd levels
   (and quinary levels), exact rational linear-algebra verification of
   $P_N(\ker Q_N) = \ker Q_{N/3}$ ($3 \mid N$) and $\mathbb{R}^N$ ($3 \nmid N$)
   across all 24 pairs $(N, d) \in \{1, 3, 5, 7, 9, 15, 21, 25\} \times \{1, -1, 5\}$,
   finite auxiliary chain mixing, CRT head/tail quadratic and unit phase
   linearization (ternary and quinary), trace $13/15$ non-reset obstruction,
   mod-$5$ Gauss floor $1/\sqrt{5}$, and odd-dyadic gap-cylinder mass balance.
5. **AP-restricted `L13741` moments and CRT own-length escapes (Clause (e)):**
   explicit AP tilted-moment transport on fertile shell $[32, 64)$ into
   $2 \bmod 5$ with bounded multiplicity, and exact replay of $840$ CRT
   own-length escaping singletons across $B \in \{1, 2, 5, 12, 21, 32, 65, 72\}$,
   all $A \bmod B$, and $k \in \{4, 9, 16, 32\}$.

## What the run cannot show

The driver certifies all finite constants, rank/lifting identities, depth-14
inverse widths, stopped-prefix injections, finite-scale sink/Cheeger replays,
and CRT escapes; the asymptotic all-moduli density, UAC, sink-load, component
balance, phase-decay, and moment-transfer theorems are proved on
[the proof page](../_proof.md).

## Commands and runtime

Run from the repository root (default full mode takes under ten seconds;
`--quick` takes under three seconds):

```sh
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/evidence/main.py
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/evidence/main.py --quick
```
