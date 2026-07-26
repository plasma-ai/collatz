---
name: g2_divergence/b1/L11_divergent_aperiodic_parity/evidence
desc: |
  Machine evidence for L11: the affine block composition and rho
  recursion checked against direct C-stepping on all no-11 blocks to
  a length, the trivial cycle as contracting fixed point, the
  exhaustive expanding-case valuation blowup within the proof's
  explicit iterate bound, the contracting integer lock, and the
  3n-1 cousin falsifier (rho = -5, fixed point 5).
tags: []
sources: []
created: 2026-07-23T20:22:34Z
updated: 2026-07-23T20:37:26Z
---

# g2_divergence/b1/L11_divergent_aperiodic_parity/evidence

[[g2_divergence/b1/L11_divergent_aperiodic_parity/_index|..]]

[[g2_divergence/b1/L11_divergent_aperiodic_parity/evidence/main.py|main.py]]:
Exhaustive exact-Fraction checks of the affine block machinery: phi_s from the
rho recursion against direct C-orbit stepping on every no-11 block to length L,
the expanding-case blowup within the proof's explicit bound for every such
block and every start in range, the contracting-case lock-to-fixed-point
dichotomy, the trivial cycle realizing the contracting block 100, and the 3n-1
cousin falsifier. `--quick` ~0.2 s (L = 8), full ~1.5 s (L = 12).

***

`main.py` (exact integer/Fraction arithmetic, deterministic, exit 0 =
green; `--quick` ~0.2 s, full ~1.5 s) checks, in order: the affine
composition phi_s from the rho recursion against direct C-orbit
stepping, exactly, on every no-11 block of length <= L; rho >= 1 on
every block containing a 1; the trivial cycle realizing the
contracting block 100 with fixed point exactly 1; the expanding-case
blowup exhaustively (every expanding no-11 block of length <= L, every
start x <= N, leaves Z_{>=1} within v2(d x + rho) + 1 iterations --
the proof's explicit bound); the contracting lock (iterates that stay
integral for 200 rounds sit exactly on the integer fixed point); and
the 3n-1 cousin falsifier (block 10100: rho = -5, d = 1, expanding,
positive fixed point 5, phi(5) = 5 exactly).
