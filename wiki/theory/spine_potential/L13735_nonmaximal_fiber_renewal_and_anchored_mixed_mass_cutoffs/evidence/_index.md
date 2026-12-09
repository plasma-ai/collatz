---
name: theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/evidence
desc: |
  Zero-assert exact Fraction and 80-dps outward mpmath.iv verifier for L13735: live
  replay of all 140 exact LP duals (assets/lp_duals.json), depth-2/depth-5 binary
  spectral rows, 6-phase 3.89 elimination, mod-81/243/729 fiber Perron + 5-row
  induction, non-maximal p = 2, 3, 4 moments, inside-shell visit cutoffs, 224-row
  0.252 wall, L13537 S_1.71 intercepts, high-side sparse dual, K = 6 ranked renewal,
  and q = 7 signed/Z[1/5] transfer, plus optional --full and --replay-c modes.
tags: []
sources: []
created: 2026-12-08T15:11:51Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/evidence

[[theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/_index|..]]

[[theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/evidence/main.py|main.py]]: Zero-assert exact rational and outward interval verifier for L13735 (default fast mode, plus optional `--full` heavy Python grid replays and `--replay-c` C spectral/Perron certification via `assets/certs.c`).

***

## What `main.py` checks

1. **Clause (a) — All-interval $z = 17/16$ through $K = 3.6419$ and $3.89$ witness elimination.** Recomputes all 53 depth-$2$ $k = 32$ binary spectral rows from scratch (SHA-256 `7a7f897b...`), builds the 224-atom and 608-atom discretizations, verifies all 102 exact `Fraction` LP duals (`lp_duals.json`) across $K \in \{3.50, 3.63, 3.64\}$ giving total loss $< 0.003903321 < 1/256$ at $K = 3.6419$, and certifies the explicit $k = 4, z_b = 23/20$ depth-$2$ vector and six-phase $3.89$ loss $\le 0.003706451 < 1/256$ (SHA-256 `84649c47...`).
2. **Clause (b) — Zero-import $K = 2.9185$ and actual-interval exclusion ceiling.** Rebuilds all 13 record/nonrecord leaves (SHA-256 `b5c932bf...`), verifies all 13 exact `Fraction` LP duals (`lp_duals.json`) giving global maximum $\le 3904732/10^9 < 1/256$, checks $364^{256} > 2 \cdot 363^{256}$, and verifies $(C + 1/256)/\log_2(34/33) = 4.532794355834977968\dots$ in 80-digit outward interval arithmetic.
3. **Clause (c) — Uniform single-endpoint fibers, non-maximal moments, and inside-shell visits.** Runs live mod-$81/243/729$ reverse-gap Perron iterations in Python, certifies all 5 induction rows $(J < c, P < 0, Q' < 0)$ through mod-$3^{13}$ ($G = 1091958/10^6 \implies c = 0.615$), verifies all 9 non-maximal $p = 2, 3, 4$ ($d = 7, 8, 9$) exponents against $4 - 7\alpha/4$, and certifies all 4 inside-shell visit cutoffs ($0.11881943, 0.41253320, 0.40983493, 0.40880588$).
4. **Clause (d)(2) — 144 depth-$5$ binary rows and 224-row $0.252$ wall.** Generates all 144 depth-$5$ binary rows from scratch (SHA-256 `13596035...`), verifies all 20 lower ordinates across the 224-row menu (SHA-256 `6be0567e...`), and runs exact rational polygon clipping confirming all 15 phase-pair polygons empty at the certified 0-based price indices.
5. **Clause (e) — Anchored $z = 8/5, K = 3$ cutoffs and obstructions.** Verifies `L13537`'s `rates_171_100.txt` (SHA-256 `efc1aa22...`), all 37 $S_{1.71}$ intercepts, the $k \le 1.92$ and $G \ge 0.79$ checks, exact 2D polygon decomposition into 25 chambers, all 25 exact `Fraction` LP duals (`lp_duals.json`, bound $\le 9769082/10^9 < 1/100$), the restricted $\theta = 0.78$ bound ($< 0.009960054$), the high-side sparse dual ($m \ge 2563995972821513 / 50000000000000000 > 3 - 4.67365/\alpha$), and both low/high obstructions (SHA-256 `34fd871a...`, `3a5fbd04...`).
6. **Clause (f)(2) — Critical shell $\Delta(\nu)$ and 12 sparse interior cutoffs.** Certifies exact 80-digit outward interval floors of $\Delta(\nu_1), \Delta(\nu_2), \Delta(\nu_3)$ and all 12 sparse interior cutoffs (SHA-256 `747cf08e...`).
7. **Clause (g) — Zero-import anchored $K = 6$ and signed/$\mathbb{Z}[1/5]$ controls.** Verifies all 6 ranked-renewal bands for $y \ge B^{3.255}$, outside-$[0.22, 0.78]$ densities, sparse $y \ge B^{2.270}$, smooth $y \ge B^{2.2769}$, 8-stage ranked renewal for the $|T_d^L(n)| \le B^{0.46443}$ hypothesis, both $T_1$ basin absorption thresholds ($\tau \le 5.507175$ and $\tau \le 5.89772$), explicit $d = -1, 5$ cycles, and exhaustive $q = 7$ fiber transfer over all $0 \le y < 2187$ (SHA-256 `b66fd873...`).
8. **Optional `--full` and `--replay-c` modes.** `--full` replays the heavy Python grids (Clause (d) moving-cut $N = 2048$ and real-order $m = 8192$ wall, Clause (e) prefix-renewal $(9)$ at $\theta = 0.737$ and $K = 3.50/3.52$, and Clause (f) all 6 critical shell cutoffs at $N = 131{,}072$ + 331-int interior wall). `--replay-c` compiles `assets/certs.c` (`cc -O3 -pthread -Wall -Wextra -Werror`) and live-certifies every C spectral and Perron witness (mod-$3^{13}$ fiber Perron, $d = 7..9$ non-maximal moments, 9 high-side rows, 21 depth-$10$ critical rows, 13 depth-$7$ ternary rows, and $Q = 3^{14}$ tilted Perron vectors).

## What the run cannot show

- In default mode (without `--full` / `--replay-c`), the heavy Python grid sweeps ($N = 131{,}072$) and C Perron/spectral iterations are skipped for speed; pass `--full --replay-c` to replay every certificate from scratch.
- Asymptotic onset $L \ge L_0$ in Clauses (a), (d)(1), (e)(1)–(2), and (f)(1) is inherited from `L13533(a)` and is non-effective via Corvaja-Zannier (2005).
