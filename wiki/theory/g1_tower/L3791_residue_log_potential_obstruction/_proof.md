---
name: theory/g1_tower/L3791_residue_log_potential_obstruction/_proof
desc: A logarithmic bank potential with finitely many residue-dependent slopes cannot bound every generalized reset edge.
tags: []
sources: []
created: 2026-10-27T17:48:59Z
updated: 2026-10-27T17:48:59Z
---

# theory/g1_tower/L3791_residue_log_potential_obstruction/_proof

***

Fix a positive r prime to 6. Construct two families of ordinary integer banks
congruent to r modulo Q, with fixed positive toll coefficients in each family.

For the upward family set K=h. Powers 3^D are eventually periodic modulo
2^(h+1)*3Q: remove the power of three from the modulus, use periodicity
on its coprime part, and take D beyond the remaining valuation. Fix one
sufficiently large D_0 and let D increase in that period. Choose a fixed
positive C congruent to 2^h r-3^D_0 modulo this modulus. Then C is
prime to 6 and n=(3^D+C)/2^h is congruent to r modulo 6Q. The edge
starts at one, so the potential inequality forces

```text
Phi(n)<=epsilon log_2 n+O(1).                       (1)
```

For the downward family set D=h. Similarly fix K_0 in the eventual
period of powers of two modulo 3^(h+1)*2Q, and choose fixed positive C
congruent to 2^K_0-3^h r modulo this modulus. Vary K in that period.
Then m=(2^K-C)/3^h is eventually positive and congruent to r modulo 6Q,
and C is prime to 6. The edge ends at one. Since
log_2 m=K-h log_2(3)+o(1), its weight is log_2 m+O(1). Thus

```text
Phi(m)>=log_2 m-O(1).                              (2)
```

All constants in (1)-(2) may depend on h,Q,r,A,Phi(1) and the fixed
coefficients, but not on the growing exponents. The assumed asymptotic
slope in this same class must therefore be at most epsilon and at least
one, a contradiction. This uses no statistical independence and no limit
of changing integer sources. The potential condition ranges over all
integer banks; both sequences are exact tests of that condition.

Finite modular-period controls are supplied in the linked evidence. The
proof is author-recorded; it does not prohibit a potential whose normalized
value oscillates between these scales inside every residue class.
