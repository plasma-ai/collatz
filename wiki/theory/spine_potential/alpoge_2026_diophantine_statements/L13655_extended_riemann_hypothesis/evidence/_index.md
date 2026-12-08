---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13655_extended_riemann_hypothesis/evidence
desc: |
  Structural and small-instance checks for L13655
  (ExtendedRiemannHypothesis.lean): class-number-formula residues Z(1) > 0 for
  Q and Q(i), critical-line symmetry, and certified flint.acb enclosure of the
  first nontrivial zero of zeta_Q on Re(s) = 1/2.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13655_extended_riemann_hypothesis/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13655_extended_riemann_hypothesis/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13655_extended_riemann_hypothesis/evidence/main.py|main.py]]: Runnable checks for L13655.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13655_extended_riemann_hypothesis/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and
writes no files.

**What is checked.**

1. **Class-number-formula residue positivity $Z(1) > 0$.** Verifies using
   `flint.arb` that $Z_{\mathbb{Q}}(1) = 1 > 0$,
   $Z_{\mathbb{Q}(i)}(1) = \pi/4 > 0$, and $Z_{\mathbb{Q}(\sqrt{5})}(1) = \frac{2}{\sqrt{5}}\log\frac{1+\sqrt{5}}{2} > 0$.
2. **Consistency of $Z(s) = (s - 1)\zeta_{\mathbb{Q}}(s)$ on $\operatorname{Re}(s) > 1$.**
   Checks $(s - 1)\zeta(s) > 0$ at $s = 2$ ($\zeta(2) = \pi^2/6$) and $s = 3$.
3. **First nontrivial zero of $\zeta_{\mathbb{Q}}$ on $\operatorname{Re}(s) = \tfrac{1}{2}$.**
   Uses `flint.acb.zeta` to certify a sign change of the Hardy $Z$-function
   (or real-part/imag-part enclosure of $\zeta(\frac{1}{2} + it)$) across
   $t \in [14.1347, 14.1348]$, confirming a nontrivial zero on the critical line.
4. **Trivial-zero exclusion.** Checks that the trivial zeros $s = -2, -4, -6$
   of $\zeta_{\mathbb{Q}}$ lie outside $\operatorname{Re}(s) > 0$.

**What the run cannot show.** `L13655` is a provisional statements-only import
(`theorem statement : Statement := sorry`, proofs unreleased). These finite
checks verify small-field boundary conventions and a single zero only; they do
not prove the Extended Riemann Hypothesis.
