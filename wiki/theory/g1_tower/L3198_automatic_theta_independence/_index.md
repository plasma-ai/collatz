---
name: theory/g1_tower/L3198_automatic_theta_independence
desc: Finite-alphabet quadratic theta series admit no mixed rational linear shift identity involving a nonperiodic signed component.
tags: []
sources: []
id: L3198
statement: |
  Let 0<r<1 and x!=0 be rational, h>=1 an integer, R=r^h, and
  epsilon_n a sequence in a finite subset of Q which is not eventually
  periodic. For s>=0 define T(z)=sum_{n>=0} R^{n(n+1)/2}x^n z^n and
  F_s(z)=sum_{n>=0} epsilon_{s+n}R^{n(n+1)/2}x^n z^n.
  No finite identity sum_i a_i(z)F_s(r^i z)+sum_i b_i(z)T(r^i z)=C(z)
  with integer shifts and coefficients in Q(z) has any nonzero a_i.
  The h functions T(r^i z), 0<=i<h, are independent over Q(z) modulo
  Q(z). Thus any finite set of distinct shifts of F_s, any subset of
  those h ordinary shifts, and 1 are jointly independent over Q(z).
status: proved
tier: 0
depends_on: []
created: 2026-10-26T22:50:00Z
updated: 2026-10-26T22:55:56Z
---

# theory/g1_tower/L3198_automatic_theta_independence

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3198_automatic_theta_independence/_proof|_proof]]: A finite alphabet converts any rational linear shift identity into eventual periodicity.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md) is
elementary and uses no external theorem. This is functional independence,
not irrationality of an evaluated series.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/automatic_interpolation/automatic|automatic-ramp application]]
uses this result to rule out a finite linear shift closure and to identify
the exact rank of its dyadic components. The same application gives the
counterexample $(1-z)H(z)$ to inferring irrationality at $z=1$ from this
functional statement.

## How to verify

Read the complete coefficient and finite-state argument. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/automatic_interpolation/evidence/_index|finite evidence]]
checks the particular automatic decomposition, its moving-anchor identity,
and finite rank templates. Those calculations do not prove the infinite
statement or its value-irrationality extension.

## Roadmap

The stated functional theorem is proved at author standing.
The original-seed primitive-height estimate for growing interpolation
systems remains open.
