---
name: theory/spine_potential/L8934_two_renewal_source_bound/_proof
desc: "Proof of L8934: Summable source-band bounds for two complete renewal segments."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/L8934_two_renewal_source_bound/_proof

***

Use [[theory/spine_potential/L8933_exact_size_renewal_kernel/_index|L8933's exact renewal partition and renewal-coefficient bound]].
Put d=log_2 3, b0=(3/2)^(1/4), D0=b0^d,
q0=3^(1/4)b0^d, and Cp=4/(3-2^(3/2)). The divisor expansion of a^(3/2)
has ratio 2^(3/2)<3. Bounding the band by the interval below its upper
endpoint gives

```text
sum_(m in B_k) a(m)^(3/2) <= Cp*2^k.                    (1)
```

Indeed 2^(ph)=1+(2^p-1)sum_(j=1)^h 2^(p(j-1)), with p=3/2,
and each divisibility condition has at most 2^(k+1)/3^j solutions.
The resulting constant is 4/(3-2^p).

If o=o_k(m), L8933's bound lambda_k(m)>=(6/7)Rm/m gives
Rm<=(7/6)3^o m/2^k<(7/3)3^o<3^(o+1), hence tau(Rm)<=d(o+1),
including Rm=1.
Since every step multiplier is at most 3/2,

```text
Lambda(m)Lambda(Rm) <= D0*2^(-k/4)*q0^o.                (2)
```

The first k parity bits are a bijection from any complete residue system
modulo 2^k to binary words. To prove this by induction, lifting a source
by 2^k preserves its first k parities and changes its time-k endpoint by
the odd number 3^o; hence it flips the next parity. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Thus the band B_k
contains exactly the binomial multiplicities, and
sum_(B_k) q0^(3o)=(1+q0^3)^k. Hölder with exponents 3/2 and 3, together
with (m+1)^(-5/4)<=2^(-5k/4), now gives

```text
sum_(B_k) v(m)L_2(m) <= D0*Cp^(2/3)*r0^k,
r0 = 2^(2/3)(1+q0^3)^(1/3)/2^(3/2) < 24/25.           (3)
```

The strict inequality has an integer certificate. From 3^5<2^8,
d<8/5; and 3^39<2^64 implies
q0<3^(1/4)(3/2)^(2/5)<2^(2/3). Therefore
r0^6<25/32<(24/25)^6, the last comparison being 25^7<32*24^6.
Also D0<6/5, since (3/2)^2<(6/5)^5.

Define G(x)=sum_(0<=t<tau(x))lambda_t(x)^s. The geometric bound
G(x)<=b0^tau(x)/(b0-1) turns exactly the same calculation into

```text
sum_(B_k) v(m)Lambda(m)G(Rm)
 <= D0*Cp^(2/3)/(b0-1)*(24/25)^k.                       (4)
```

The elementary count sum_(B_k)a(m)<=4*2^k likewise gives

```text
sum_(B_k) v(m)G(m) <= 4/(b0-1)*((3/4)^(1/4))^k.        (5)
```

The exact complete cost before T_2(m) is G(m)+Lambda(m)G(Rm).
Equations (4)--(5) sum geometrically over k. Source 1 contributes a
separate finite term, proving the stated all-source conclusions.

The complete parity average is used only in the first source band. No
independence is asserted for the next block. Applying the same worst-case
majorant to three renewals gives a geometric base greater than one and
does not prove an all-depth bound. Native multiplier five loses the
corresponding quarter-moment and large-source contraction; this proof
does not import those losses into a false universal conclusion.
