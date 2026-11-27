---
name: theory/g1_tower/L10542_proportional_gap_first_source_ideal
desc: "The first-source ideal pays the pure-A dual denominator."
tags: []
sources: []
id: L10542
statement: "For the safely scaled macroscopic sources of L3693 and the exact metric of L3695, fix a=3 or5, m=floor(18h/5), D=floor(h/6), delta=-D,...,D+1, h>=12. Put I_A=sum O A_delta, O=Z[t], t^20=2, n_A=min positive integer in I_A and K0=(m-2h)(m-2h+21)/2+10. Relative to the fixed-base power-gcd theorem and the actual residual-module bound of L3699, log2 n_A=(log2 a)K0+o(h^2). Every nonzero pure-A restricted integral source dual has original weighted Euclidean norm at least 2^([(31/5)log2(a)+o(1)]h^2), after minimization over the five real descent corrections. No assertion for a nonzero B component or fixed-tape exclusion follows."
status: proved
tier: 0
depends_on:
- L3693
- L3695
- L3699
created: 2026-10-28T17:00:00Z
updated: 2026-10-31T21:28:12Z
---

# theory/g1_tower/L10542_proportional_gap_first_source_ideal

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10542_proportional_gap_first_source_ideal/_proof|_proof]]: A quantitative q-moment bound and the actual residual module pay the pure-A dual denominator.

***

**Standing.** Author-recorded proof, tier0. No independent examination,
Lean verification, whole-tape proof or strict keystone ruling is claimed.

The [proof](_proof.md) gives the complete argument and its scope.

## Dependency roles

[[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693 supplies the exact safe source scales, local values and ordinary heights]].
[[theory/g1_tower/L3695_proportional_gap_integral_source_quotient/_index|L3695 defines the actual quotient, descent equations and original weighted metric]].
[[theory/g1_tower/L3699_proportional_gap_quotient_covolume/_index|L3699 bounds the actual residual module used to transfer the common moment ideal]].

## External premise

For fixed multiplicatively independent integers A,B>=2 and every epsilon>0,
gcd(A^n-1,B^n-1)<exp(epsilon n) for all sufficiently large n.
The threshold is ineffective. This is the
[[../library/bugeaud_corvaja_zannier_2003_gcd_upper_bound/_index|fixed-base Bugeaud-Corvaja-Zannier theorem]],
used here for (a^9,2^117) and (a^15,2^39), a=3 or5, and through
L3699 for (a^3,8). Its author copy as read, statement review and author
reconstruction are distinguished on the linked card; the reconstruction,
relative to the rational Subspace Theorem, is recorded in the proof of
L3680. No moving-base estimate is imported.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --gluing-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence page states the finite domains, exact arithmetic, subdomain selectors and limitations]].
The all-order conclusions follow from the proof, not from finite tables.

## Roadmap

The stated auxiliary result is closed at author standing.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/quotient_gluing|The end-to-end sketch retains the uniform arithmetic gluing estimate and Q55 as open links]].
The same original positive integer must realize every prefix of the fixed
tape before the conditional integer consumer applies. No other X_c word,
K_c or L527 obligation is discharged here.
