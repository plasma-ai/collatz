---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/positive_cones/evidence
title: Exact controls for the positive-generator cones
desc: |
  A coprime binary row in both replacement cones, exact periodic
  and three-run failure controls, and a nonbinary strict dual.
  Complete finite checks with a retained runtime closure.
tags: []
sources: []
created: 2026-10-21T06:59:42Z
updated: 2026-10-21T06:59:42Z
---

# Exact controls for the positive-generator cones

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/positive_cones/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/positive_cones/evidence/main.py|main.py]]: ...

***

The deterministic [entry point](main.py) checks the exact controls
for [positive generators](../_index.md) and their
[failed suppliers](../failed_suppliers.md). The general cone
estimates, separation theorem and unbounded failures are proved
in those pages. Finite success is an author check by Plasma AI;
it proves no uniform affordable-span selection and changes no tier.

## Complete coverage and inputs

The [retained row](assets/positive_row.json) contains all 63
transition bits, both complete integer coefficient lists, M=64
and L=40. Its fixed finite order is not asserted to be a prescribed
shifted logarithmic window length. The program reconstructs every
coefficient of H_M and checks the entire contact identity, both
degree caps, primitive integer content and polynomial coprimality.
Its joint height has 946 bits and is below
(3^10)^16 2^(11*64). It belongs to both C_7 and B_4, and
its complete positive coordinates reconstruct the original
denominator in each basis. The old radius-1/7 weak cone fails.
Both integral coordinate price bounds and every entry's exact
binary Newton valuation are checked, together with the positive
relation in that finite-difference matrix.
Strict relative escape is checked at 251/2000 and 8192/59049.
Changing the numerator's constant coefficient breaks contact.
Every positive backward equation and every telescoping residual
of the retained binary word is also checked.

All other controls are reconstructed by formulas in the entry point:

- Periodic words repeat 1 followed by p-1 zeros, with
  p=M-L-1. The program checks the exact coprime A/B identity,
  the determinant degree gap, Eisenstein coefficients of the
  reciprocal binomial, and L<2p. These are the hypotheses used
  in the unbounded proof excluding rational global positivity and
  positive binomial-square combinations. The cheap primitive pair
  has full contact, belongs to both new cones, and passes relative
  escape again.
- Three-run words are 0^h 1^h 0^(M-1-2h), with
  h=ceil((M-1)/3). The program checks binary ratios, the full
  primitive pair, its two positive roots and determinant degree
  gap, and the functional a_j=2^(L+1-j)-1. That functional
  annihilates every allowed monomial multiple of the primitive
  denominator and is strictly positive on every C_2 generator.
  The same primitive pair belongs to C_7 and B_4 and passes
  the height and relative estimates.
- The first two families are checked at M=64 and at the actual
  n=11 scale, where d=17, D=3^17, x=2^24, M=1928 and
  L=1205. The corresponding periods are 23 and 722, and
  three-run parameters are 21 and 643. Sparse coefficient support
  makes the large-degree basis tests inexpensive.
- The continuous-ratio comparison uses M=64, q=251/2000,
  T=2^(4M+10), rho=q-1/T and omega=128/T. It explicitly
  fails the first binary ratio while retaining all finite ratios
  in [1,2]. The two-row difference c_(i+2)-c_(i+1) passes
  every strict dual inequality for both new cones. Its exponentially
  small backward residual is checked as well. This is a failure
  control for a continuous relaxation only.
- An integral-square denominator at the actual n=11 scale uses
  the constant word, h=ceil((M+1)/24)=81 and
  Q=(1-z)^2(1-x+Dz)^(2h). It has full contact and height
  below D^(M/4), but fails the relative inequality despite being
  nonnegative everywhere. Its exact norm and evaluation are
  checked. Removing the displayed common factor gives the
  successful primitive pair (1,1-z), whose contact and relative
  inequality are checked again. This tests positivity alone,
  not the best choice of a direction or the full supplier.

The [runtime closure](assets/runtime_closure.json) names the entry
point, sole data asset, actual repository imports, standard-library
and external modules, and pinned environment files. All mathematical
inputs are in that asset or formulas in the entry point. No optimizer,
discovery procedure, private file or cached success is a runtime
dependency. No source audit or recurrence census is performed.

## Execution

From the repository root, use the prepared environment:

```sh
uv run --no-sync python -B -O wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/positive_cones/evidence/main.py
```

Default and `--quick` have identical coverage: 61 exact predicates,
using integers and rationals with one python-flint thread. The
program writes no files and finishes in less than a second in the
checked environment. A false obligation exits nonzero, including
under Python's optimized mode. The supplier remains open.
