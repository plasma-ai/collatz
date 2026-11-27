---
name: theory/g1_tower/L10775_square_inverse_complements
desc: |
  A square inverse numerator bounds the total native exponent below
  2^24 and excludes one-run equal-clock complements at depth at least 256.
tags: []
sources: []
id: L10775
statement: |
  Let d,h,u,E be positive integers, Q=3^d>A=2^h, H=2^E, Y=Q^u and k=du. Suppose U=(h repeated u-1 times,h+E) and a length-u word V with the same total hu+E and every letter at least h form one positive odd integer cycle 2^K_i m_(i+1)=Q m_i+s, where s is 1 or -1 and all transformed banks (Q-A)m_i+s are positive. At the beginning of U put z=((Q-A)m+s)/A^u. If s=1 and Yz is a square, then k<2^24. For either sign, no such square-numerator complement exists at d>=256. No assertion is made for nonsquare Yz, arbitrary seed words, or all unit-toll cycles.
status: proved
tier: 0
depends_on: [L10773, L328]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T01:32:53Z
---

# theory/g1_tower/L10775_square_inverse_complements

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10775_square_inverse_complements/_proof|_proof]]: Polynomial cofactor height, a fully specified three-adic logarithm
bound, its dependent case, and an exact monotone tail.

***

## Statement and scope

Use a one-run seed $U=(h^{u-1},h+E)$ and an unrestricted partner $V$ of
length $u$, total clock $hu+E$ and floor $h$. Assume their concatenation
is one positive odd integer cycle for multiplier $Q=3^d>A=2^h$ and toll
$s\in\{-1,1\}$, with positive transformed banks $(Q-A)m_i+s$.
Set $H=2^E$, $Y=Q^u$, $k=du$, and

$$z=((Q-A)m+s)/A^u$$

at the beginning of $U$. If $s=1$ and $Yz$ is a square, then $k<2^{24}$.
For either sign, $Yz$ cannot be a square when $d\ge256$.

This excludes a norm construction even when its Pell base, discriminant
and power vary. The partner may have growing drop count and new cofactor
primes. Nonsquare numerators and other seed families remain outside the
statement; the supplier L10771 remains open.

**Dependency roles.**
[[theory/g1_tower/L10773_equal_clock_small_inverse/_index|L10773 supplies
the integer cofactor, numerator bound and large-depth half-period bound]];
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the
clock separation before its large-depth simplification]]. The additional
published input is
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud--Laurent
Theorem 3]], specialized at the prime three in the proof.

**Standing.** Proved, tier 0, by the author specialization in
[_proof.md](_proof.md). The published logarithm estimates are imported;
their proofs and this specialization have no new independent verification
or Lean warrant here.

**How to verify.** Read the parameter, independence and tail arguments, then
run from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py
~~~

The checks exercise exact identities, complete finite root classes and
retained controls, not the published theorem or all possible cycles.

## Roadmap

The square exclusion has no remaining gap. The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/norm_repairs|norm
construction analysis]] separates fixed square classes from the open
selection of changing classes and complete partner decoding.
