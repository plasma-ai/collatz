---
name: theory/g0_cycles/L2687_periodic_minimum_carry/_proof
desc: "The periodic minimum of the paired source gives exact full-U and joint-integrality entry tests and a periodic target-carry equation."
tags: []
sources: []
created: 2026-10-27T15:35:48Z
updated: 2026-10-27T15:35:48Z
---

# theory/g0_cycles/L2687_periodic_minimum_carry/_proof

***

## Source identities and the minimum

All indices of the physical word are modulo 2t. The two normalized source
recurrences are

```text
2^alpha_i P_(i+1)=3P_i+2^ell_i,
2^alpha_i Q_(i+1)=3Q_i+2^r_i.
```

The identities h_(i+t)=-h_i and alpha_(i+t)=alpha_i give P_t=Q_0,
Q_t=P_0 and U_t=-U_0. Consequently B and C are periodic modulo t.
The source is the unique rational fixed point of its positive affine word;
its reduced denominators are odd. Its prescribed valuations are exact.
Indeed each cyclic numerator is odd and its denominator 2^(2a)-3^(2t)
is odd, so every x_i is odd in the localization at odd denominators.

No U_i vanishes. Equality P_i=Q_i first forces ell_i=r_i by 2-adic
valuation, hence h_i=0 and x_i=x_(i+t). Determinism of the odd rational
map would then give a physical period dividing t, contradicting the
word's primitivity.

If the order of P,Q persists through an edge, its minimum follows one
source coordinate, so L_i is 2^ell_i or 2^r_i, each in {1,2^H_i}.
If the order reverses, the larger incoming coordinate must have the
smaller forcing, 1, while the smaller coordinate has forcing 2^H_i.
Writing u=abs(U_i)>0, reversal requires 3u+1<2^H_i and gives

```text
L_i=1+3u,  J_i=2^H_i-3u.
```

Both forcings therefore lie in [1,2^H_i], including every edge and the
half seam. Adding the recurrences gives J_i=1+2^H_i-L_i. Multiplication
by c_i and telescoping gives N_B=D*B_0 and N_C=D*C_0.

## Exact conductor entry tests

Set M=2^a+3^t and F=N(0)+N(H). The source identities give
D*S_0=F and M*U_0=g with F,g integers. Both D,M are odd, coprime to
six, and gcd(D,M)=1. Also

```text
2N_B=F-D*abs(U_0).
```

If N_B is integral, D*abs(U_0) is integral. The denominator of U_0
divides M, so it is one. The recurrence

```text
2^alpha_i U_(i+1)=3U_i+2^ell_i-2^r_i
```

propagates integrality around the entire closed word: at each step the
candidate has at worst a power-of-two denominator, whereas its original
closed-word denominator is odd. Conversely, if every U_i is integral,
the explicit formulas for L_i show that N_B is integral.

If N_B belongs to D*Z, the first test gives integral U_0, and B_0=N_B/D
is integral. Thus C_0=B_0+abs(U_0), P_0 and Q_0 are integral. Removing
the powers of two in P_0 and Q_0 leaves ordinary x_0 and x_t, because
their reduced denominators are odd. The physical recurrence propagates
this around all phases by the same odd-denominator argument. Conversely
ordinary x gives ordinary B and N_B=D*B_0 in D*Z. This is an equivalence
for one closed rational source, not an inference from unrelated local lifts.

## Periodic carries and the fixed-numerator obstruction

Substitute R_i=B_i+k_i into the target recurrence and subtract the B
recurrence. This proves the displayed carry equation, including the
periodic seam, and telescoping proves D*k_0=N(q)-N_B. The strip bound
0<R_i<S_i is exactly -B_i<k_i<C_i. No target term is suppressed.

Here a legal q means 0<=q_i<=H_i, q_t=q_0 and
v_i=alpha_i+q_(i+1)-q_i>=1. For such q,
N(q)=2^q_0*rho(v), where rho(v) is an odd positive cyclic numerator.
The unique rational periodic target R consequently has exact valuations
v_2(R_i)=q_i at all phases. It follows the deterministic normalized map

```text
R_(i+1)=(3R_i+2^v_2(R_i))/2^alpha_i.
```

If N(q)=N_B, then R_0=B_0, which is either P_0 or Q_0. Determinism
forces R to follow that source coordinate for the whole half. Its last
value is the other endpoint, different from its first because U_0!=0.
This contradicts periodicity. The same argument applies to N_C.
It holds for rational closed sources as well as ordinary ones.

Thus a successful carry construction must move the endpoint. The claim
supplies the exact input conditions and equation, not a legal q making
D divide N(q). The unmodified minimum cannot itself be legalized at
its fixed numerator.
