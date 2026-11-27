---
name: theory/g2_divergence/L4905_coarsening_primitive_quality_bound/_proof
title: "Uniform primitive-quality bound for odd coarsenings: proof"
desc: Complete odd content cannot remove the ternary source floor of an arbitrary signed coarsening bank.
tags: []
sources: []
created: 2026-10-27T09:50:00Z
updated: 2026-10-27T09:50:00Z
---

# Uniform primitive-quality bound for odd coarsenings: proof

***

Use the complete dictionary and original-source conventions in
[[research/spine_potential/g2_prime_top_density_kill_l528/coarsening_phase_banks/dictionary|the coarsening-bank definition]]. Put k=O'_1(T)-1>=0.
Since a>=1, ell_a(j)<=ell_1(j). Also
O'_1(T)-O'_1(T-1) is 0 or 1. This follows directly from
z_T=3z_(T-1)/2 at an odd step and z_T=(z_(T-1)+1)/2 at an even step.
In the latter case its ternary normalization level is unchanged or drops by
one; the integer boundary at 2*3^ell cannot be crossed upwards by the +1.
The source coefficients before alignment are

```text
current: 4(D/a)*3^(O'_a(T)-1),
previous: 2(D/a)*3^O'_a(T-1).
```

They are all divisible by 2*3^k. The alignment only multiplies by
nonnegative powers of 3, and the constant column has source coefficient zero.
The same formulas hold when a level is negative, because the multiplied
numerator in the dictionary supplies the missing power of 3. Thus the signed
sum A is divisible by 2*3^k for arbitrary integral gamma.

Let J_s!=0, v=v2(J_s), w=v3(J_s), and c be the odd part of gcd(A,B).
Since D is prime to 3 and

```text
gcd(A,B)=gcd(A,D*2^M*J_s),
```

the odd content removes at most w powers of 3. If A!=0, the integer A/c
is nonzero and |A|/c>=2*3^(k-w). When k-w<0 the latter weaker inequality
still follows from |A|/c>=2. Consequently

```text
Q = 2^(M+v)*c/(|A|+|B|)
  <= 2^(M+v-1)*3^(w-k)
   = 6*K_n(T)/(z_T/3^ell_1(T))*2^v*3^w
  <= 3*K_n(T)*2^v2(J_s)*3^v3(J_s).
```

Here z_T/3^ell_1(T)>=2. If A=0, Q=1 as stated in the dictionary.
This proves the claimed bound without restricting the size of the palette,
the signs or sizes of the coefficients, or their choice from the history.

In particular raw unit firings have bounded quality on any one ordinary
source for which K_n(T) is bounded. This is conditional on that boundedness;
no real convergence is inferred from a formal H2 tape. Genuine ternary
refinement lowers the source exponent and is outside the construction.
A growing smooth part of J_s is a necessary possible escape from this bound,
not a sufficient primitive saving.

## Controls and integrality

The proof blocks a proposed supplier; it does not exclude an orbit of either
control map. Its powers of 3 and the two displayed source coefficients are
specific to the ternary quotient dictionary. Ordinary integrality enters the
integer coefficients, primitive content and the nonzero integer A/c. A family
of matrices at varying sources supplies no fixed positive integer. ∎
