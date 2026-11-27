---
name: theory/g1_tower/L10551_proportional_gap_quotient_output_bounds
desc: "Output bounds use the original quotient without an integral lifting penalty."
tags: []
sources: []
id: L10551
statement: "For the safely scaled macroscopic sources and original weighted rank55 quotient Q_h of L3693 and L3695, a=3 or5, eta=+/-1, m=floor(18h/5), D=floor(h/6), every class u has an integral affine output P_u(M)=l_A(u)M-l_C(u) with the common dyadic precision, and ||P_u||_1<=800k 2^Xmin ||u||_Q, k=2D+2. Writing alpha=log2(a), x=187alpha/25 and epsilon=(alpha-13/10)8597/900, the remainder functional l_E=rho_inf l_A-l_C has dual norm at most 2^( (x-epsilon)h^2+O_a(h+log h)). If g_h is the positive generator of l_A(Q_h), K0=(m-2h)(m-2h+21)/2+10 and n_A is the least positive integer in the first-source ideal, then a^K0 divides g_h and g_h divides n_A. Under the fixed-base gcd premises of L10542, log2 g_h=(32/25)alpha h^2+o(h^2)."
status: proved
tier: 0
depends_on:
- L3693
- L3695
- L10543
- L10542
created: 2026-10-28T22:35:00Z
updated: 2026-10-28T22:41:11Z
---

# theory/g1_tower/L10551_proportional_gap_quotient_output_bounds

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10551_proportional_gap_quotient_output_bounds/_proof|_proof]]: Output bounds use the original quotient without an integral lifting penalty.

***

**Standing.** Author-recorded proof, tier0. No independent verification,
whole-tape proof or strictly weaker keystone ruling is claimed.

The [proof](_proof.md) states the exact scope and qualifications.

## Dependency roles

[[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693 supplies the safely scaled sources and their complete coefficient bounds]].
[[theory/g1_tower/L3695_proportional_gap_integral_source_quotient/_index|L3695 supplies the integer source quotient, precision and original norm]].
[[theory/g1_tower/L10543_proportional_gap_first_source_null_cost/_index|L10543 supplies the uniform twenty-embedding remainder bound]].
[[theory/g1_tower/L10542_proportional_gap_first_source_ideal/_index|L10542 supplies the first-source ideal sandwich and its conditional asymptotic]].

## How to verify

Read the proof and its named premises. The exact finite checks run from the
repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --joint-completion-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence page states the checked domains, arithmetic, runtime and limits]].
Finite cases do not establish an asymptotic estimate.

## Roadmap

The stated auxiliary result is closed at author standing.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/directional_escape|The research argument states its role and the remaining cofinal gap]].
The fixed tape and L527 remain open.
