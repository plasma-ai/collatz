---
name: state
desc: Terminal isolation state and four-lot verdict map for the pool10 steward.
created: 2026-08-01T00:12:53Z
updated: 2026-08-01T02:28:00Z
---

# state

The bounded-service verification docket commissioned by `main.collatz.g0` is
fully delivered.  The canonical arguments, checklist adjudications,
independence facts, executed outputs, and consequence routing are in
`report/report.md`; runnable disjoint legs and controls are under
`report/harness/`.  This verifier moved no tier.

## Verdict map

| Lot | Subject | Verdict | Keeper |
|---|---|---|---|
| 1 | universal ladder (ANCHOR) | **refutation-failed** | `report/harness/lot1_universal_ladder/verify_lot1.py` |
| 2 | `padic_depth_wall`, Theorems 1–7 | **refuted-as-stated** | `report/harness/lot2_padic_depth_wall/verify_lot2.py` |
| 3 | `theta_phase_certificate` | **refuted-as-stated** | `report/harness/lot3_theta_phase_certificate/verify_lot3.py` |
| 4 | L620 survival-density law | **refuted-as-stated** | `report/harness/lot4_l620_survival_density/verify_lot4.py` |

Lot 1's surviving consequence is that the below-cap shape ruler is universal;
decision content therefore migrates to displacement, without weakening the
displacement-tautology fence.  Lot 2 falls at Theorem 5(iii): depth 46, not 47,
already pins the corner window.  Lot 3 falls at the dual Fourier translate
sign, with exact witness `t=2,147,977`.

## Lot 4 durable findings

- Part (A), part (B)'s algebraic identity and conditional implication, and
  part (C)'s abstract fresh-unit Haar law survive.
- The universal threshold corollary fails on the full Haar inventory.  At
  `r=2`, take
  `E=K-3`, `g=K-4`, `j=K-1`, and `delta=A-K-1`.  This nonempty depth-one
  cylinder has mass `2^{-(A-4)}`, `1<alpha_1<2`, and the exact identity gives
  `P_1-Nq^2<0`.  On a finite-band reading the cylinder is absent, so the full
  unconditioned Haar law is not the exact band distribution.
- The fractions printed as exact `sigma_1` and `sigma_2` values are capped
  lower sums.  Surviving omitted cylinders `(g,delta)=(91,1)` and
  `(g,delta,h,e)=(91,1,1,1)` have masses `2^-93` and `2^-95`.
- The outer depth-three decimal interval is valid, but its width is `3e-15`.
  The engine's exact one-sided allowance is `5/2^51`, namely
  `2.220446049250313...e-15`, not the filed safe width `2.2e-15`.
- The band-population `O(1)` law, census exponent, growth factor, and displayed
  survival decimals at their shown precision survive.

## Isolation state

The frozen pin is `d4dcc55ec53b488eb8d590eaab41c065ebfebbc7`.  The invariant
merge-base with `main.collatz.g0` is
`00703a1c78a4a18e7a8556277012b3b1a1ce92ce`.  Every lot was read from a
`git archive` extraction; the sole live corpus read was
`git show main.collatz.g0:math/lemmas.md`.  Subscription tables stayed empty,
the inbox had no arrivals, no merge entered the branch, and no isolation fence
was breached.
