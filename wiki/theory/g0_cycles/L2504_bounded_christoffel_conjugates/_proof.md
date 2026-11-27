---
name: theory/g0_cycles/L2504_bounded_christoffel_conjugates/_proof
desc: >-
  Argument and scope for L2504.
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T15:00:00Z
---

# theory/g0_cycles/L2504_bounded_christoffel_conjugates/_proof

***

Take K=2^s>=8192. Let E_0 be the least odd integer strictly
above K*log_2(3), and E=E_0+2. Then gcd(K,E)=1,
2<E-K*log_2(3)<4 and 3*3^K<D<15*3^K. The upper balanced
word has S_i=ceil(Ei/K) and positive labels one or two. It is
primitive because a repeated block would make gcd(K,E)>1.

Its phase-zero numerator is at least K*3^(K-1), hence y_0>K/45.
Put gamma=2^(E/K), rho=gamma/3 and h_i=KS_i-Ei. The literal
rows give the exact identity

```text
2^(h_i/K)=(y_0/y_i)*product_(j<i)(1+1/(3*y_j))/rho^i.
```

The complete product is rho^K=2^E/3^K<16; every partial product
lies between one and that value. Thus the correction factor in
this formula exceeds 1/16, while 2^(h_i/K)<2. It follows that
every y_i>y_0/32>K/1440>3. These are positive closed rational
sources, by D>0 and the positive numerator formula.

Since gcd(K,E)=1, the h_i are precisely the residues 0,...,K-1.
For beta=2^(1/K) and zeta a primitive K-th root of unity,

```text
Psi(beta*zeta^m)=sum_(r=0)^(K-1) (beta*zeta^m)^r
               =1/(beta*zeta^m-1).
```

At m=K/2 its absolute value is 1/(beta+1)<1/2. Meanwhile D
tends to infinity. The proof is an exact family construction;
finite numerical evaluations are unnecessary.
