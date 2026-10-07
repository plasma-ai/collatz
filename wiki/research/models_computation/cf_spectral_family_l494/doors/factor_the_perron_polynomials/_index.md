---
name: research/models_computation/cf_spectral_family_l494/doors/factor_the_perron_polynomials
desc: |
  Dormant door: certify the factorization of the characteristic
  polynomials chi of Q(p/q, E) and extract the minimal polynomial
  of each r_E (the unique irreducible factor with a root in the
  isolating interval). L494 deliberately stops at an annihilated,
  isolated algebraic number; a certified factorization would pin
  the exact algebraic degree of r_E and the layout of its
  conjugates, sharpening any future comparison arguments.
tags: []
sources: []
status: dormant
created: 2026-07-23T17:20:00Z
updated: 2026-10-07T20:51:07Z
---

# research/models_computation/cf_spectral_family_l494/doors/factor_the_perron_polynomials

[[research/models_computation/cf_spectral_family_l494/doors/_index|..]]

***

**Dormant.** The statement certifies r_E only as an
explicitly annihilated, Sturm-isolated algebraic integer of degree
at most E + 1: the monic integer chi annihilates it and the dyadic
interval isolates it, which is exactly what dependent claims
consume. The minimal polynomial -- the unique irreducible factor of
chi with a root in the isolating interval -- is not computed, so
the exact algebraic degree of r_E is open data. One structural fact
is machine-checked by the fresh-context checker retained under
[[theory/models_computation/L494_cf_spectral_family/evidence/verify/_index|L494's
evidence/verify]] (a leg without a report or grade, so no tier):
chi is squarefree (gcd(chi, chi') = 1, exact arithmetic) at every
statement cell, so all roots are simple and the minimal polynomial
of r_E is a genuine irreducible factor with multiplicity one --
factoring, not root-multiplicity bookkeeping, is the whole of the
remaining work.

**What passing through would yield.** Certified irreducible factors (with an
exact-arithmetic irreducibility certificate, not a CAS verdict) would give the
true degree of each r_E, the positions of its algebraic conjugates, and hence
sharper tools for any future interlacing or continuity-in-slope argument at the
[[research/models_computation/cf_spectral_family_l494/doors/pin_the_aperiodic_rate/_index|pin_the_aperiodic_rate]]
door: conjugate layouts are the standard obstruction data for spectral-gap and
domination claims across a family.

**Route.** Exact integer factorization of chi (Hensel lifting or
LLL-based, re-verified by exact multiplication), then per-factor
Sturm counts on the isolating interval to identify the minimal
polynomial, plus an irreducibility certificate for that factor.
All steps are certificate-checkable in integer arithmetic; the
work is engineering, not new mathematics, which is why the door is
dormant rather than open: nothing downstream consumes the
degree.
