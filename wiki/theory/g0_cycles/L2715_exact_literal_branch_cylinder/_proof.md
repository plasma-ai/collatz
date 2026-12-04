---
name: theory/g0_cycles/L2715_exact_literal_branch_cylinder/_proof
desc: "A fixed positive height branch is one exact dyadic entrance cylinder, including every intermediate literal valuation."
tags: []
sources: []
created: 2026-10-28T04:55:18Z
updated: 2026-10-28T04:55:18Z
---

# theory/g0_cycles/L2715_exact_literal_branch_cylinder/_proof

***

Put y_i=R_i/2^q_i. The physical recurrence is

```text
2^v_i*y_(i+1)=3*y_i+f,
2^E*y_r=3^r*y_0+f*rho(v).
```

Oddness of y_r is precisely the displayed congruence for y_0 modulo
2^(E+1). The right-hand side for y_0 is odd, since f and rho(v) are odd.
Multiplication by 2^q_0 gives the stated modulus, because
E+q_0=c+q_r.

It remains to check every intermediate phase. Split v after i letters,
and let E_i be the prefix total. The numerator decomposes as

```text
rho(v)=3^(r-i)*rho(prefix)+2^E_i*rho(suffix).
```

The final congruence implies that 3^i*y_0+f*rho(prefix) is divisible
by 2^E_i, since three is invertible modulo a power of two. This gives
an integral y_i. For i<r, reduction of the remaining suffix equation
modulo two gives y_i odd: the suffix has positive total and odd
numerator. The endpoint is odd by construction. Positivity follows
forward from y_0>0 and f>0. Thus every v_i is exactly v2(3*y_i+f),
and every R_i has valuation q_i. The converse follows by unrolling any
literal branch.

For an admitted source strip, the complement f*S-R has forcing
f*(1+2^H-2^q)>0. Hence the initial inequalities 0<R_0<f*S_0
propagate when q<=H. The finite entrance interval and this cylinder
must both be retained. A range between minimum and maximum endpoint
numerators cannot replace this discrete condition.

The complete entrance search is described in the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/composition|composition analysis]].
It combines this branch test with the already proved zero-block lattice;
neither operation supplies the periodic target before the return test.
