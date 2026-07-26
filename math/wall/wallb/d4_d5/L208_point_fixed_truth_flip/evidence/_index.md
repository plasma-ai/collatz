---
name: wall/wallb/d4_d5/L208_point_fixed_truth_flip/evidence
desc: |
  Machine evidence for L208, the full battery rebuilt: mirror
  control first (family trap, mu-table, sign-blind transport),
  letter and order flips on the fixed shell at q in {3, 5, 9},
  first-exit legs with closed form and exact run count (big
  members, edge s = 2), the dual ball, the FENCED covariant
  controls with the x = 1 exhibit asserted positively, the
  bookkeeping demonstrator, the absorption leg, and the Lemma S +
  coordinate-identity legs vendored as re-derivations.
tags: []
sources: []
created: 2026-07-24T03:02:31Z
updated: 2026-07-24T03:02:31Z
---

# wall/wallb/d4_d5/L208_point_fixed_truth_flip/evidence

[[wall/wallb/d4_d5/L208_point_fixed_truth_flip/_index|..]]

[[wall/wallb/d4_d5/L208_point_fixed_truth_flip/evidence/main.py|main.py]]: The
L208 battery: mirror control, letter/order/exit flips, dual ball, fenced
covariant controls, bookkeeping, absorption, Lemma S, coordinate identity -- 39
checks, exact arithmetic.

***

`main.py` is self-contained: the Lemma S legs and the
mirror-control leg are vendored re-derivations (no code shared with
any other row's evidence), and the coordinate identity is
re-derived with exact Fractions. The battery preserves the
committed order -- mirror control FIRST, then the shell batteries,
then the covariant controls. The fence is checked from both sides:
the ascent clause is verified only for x > 1 (the printed fence),
AND the x = 1 counterexample is asserted positively (x = 1 on the
+1/3 shell, T_{3,-1}(1) = 1) together with its uniqueness on the
scanned shell. Exit legs verify the closed form
x_i = 3^i 2^{s-i} u - 1 stepwise and the exact run count
nu_2(x+1) - 1, including the edge s = 2 and the big members
2^181 - 1 and 3*2^181 - 1.

Runtimes: `--quick` ~0.1 s (grids to 10^4); default = full ~0.15 s
(order grids to 2*10^5, fence grid to 10^5). 39 checks, exit 0 =
green.
