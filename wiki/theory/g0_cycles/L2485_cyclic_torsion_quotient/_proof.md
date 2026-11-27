---
name: theory/g0_cycles/L2485_cyclic_torsion_quotient/_proof
desc: >-
  Argument for L2485, with its hypotheses and limitations explicit.
tags: []
sources: []
created: 2026-10-27T12:01:00Z
updated: 2026-10-27T12:01:00Z
---

# theory/g0_cycles/L2485_cyclic_torsion_quotient/_proof

***

The monic relations give the basis z^a t^b with 0<=a<g, 0<=b<k.
Thus T is free of rank kg=K. All formulas modulo D are meaningful since
D is coprime to six. Direct use of ue+vk=1 gives

```text
eta^g=1,  tau^k=2 eta^(-u),  tau^e=3 eta^v,
2^S_j 3^(-j) = tau^(kS_j-ej) eta^(uS_j+vj).
```

The exponent (j+u r_j)/k is integral: r_j=-ej modulo k. Substituting
tau^k=2 eta^(-u) in the last identity leaves the eta exponent
uS_j+vj-u h_j=(j+u r_j)/k. Hence multiplication by 2^(-h_min)
and summation proves the displayed evaluation of P. Since h_0=0,
h_min<=0 and P has integer coefficients.

To compute the determinant, choose each complex g-th root z of unity
and the k distinct roots t of t^k=2z^(-u). Coprimality of k,e gives,
up to sign, the product over these k roots

```text
2^e z^(-ue) - 3^k z^(vk)
  = z^(-ue) (2^e-3^k z).
```

The product of the z units is a sign. The product of 2^e-3^k z over
all g roots is 2^E-3^K. Thus multiplication by A has determinant of
absolute value |D| and its additive cokernel has |D| elements.
Evaluation (t,z)->(tau,eta) is a well-defined surjection T/(A)->Z/(D),
since constants alone surject. Equality of the finite cardinalities makes
it an isomorphism. The multiplier 2^(-h_min)3^(1-K) is a unit modulo D,
which proves the final equivalence.

This is an exact algebraic encoding of closure, valid also on rational
sources. It does not show that P avoids (A).
