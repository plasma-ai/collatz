---
name: theory/g2_divergence/L4386_repetition_product_excess/_proof
title: "Argument: Repetition products require excess prime valuation"
desc: "Full projective content and simultaneous divisibility remove the apparent raw ternary gain; a fixed-seed conditional Subspace argument also handles bounded period length."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:30:00Z
---

# Argument: Repetition products require excess prime valuation

***

## Transport, signs and the full local product

The rational y'=E_U/D is fixed by the U affine map, and
x'=(2^w y'-E_W)/3^a. Odd denominators and the parity-cylinder
induction give exactly the itinerary W U^infinity. The same induction
makes the inverse parity map an isometry, so maximal agreement is
nu=v_2(V). Direct transport gives V=2^w(Dx_w-E_U).

For expanding U, y'<0 and x'<0. The periodic inverse series
-sum 2^(odd-position)/3^(odd-index+1) converges in both the real
and 2-adic completions. Its first nonzero term shows |x'|>=1/3.
For contracting U the inverse preperiod need not be positive: x_0=7,
W=11,U=10 gives Q=9,N=-1,x'=-1/9,V=64,nu=6.

On X=(3^a2^u,3^(a+b),N), take coordinate forms at infinity and 3;
at 2 take X_1,X_2,x_0 X_1-x_0 X_2-X_3. Their product of absolute
values is exactly Pi=2^(-nu)|N|3^(-tau). The full tuple gcd is
g=3^min(a,tau); dividing by g preserves Pi by the product formula.
The normalized product on the primitive tuple is Pi/H^3 in the sup
convention. Replacing the tuple by the reduced fraction x' is invalid:
if d_*=gcd(N,Q)/3^v_3(gcd(N,Q)), the product using only its reduced
numerator is smaller by the factor d_*.

For W empty, U=(110)^j and x_0=8^(2j)-5, one has x'=-5,
Q=8^j-9^j, N=5(9^j-8^j), nu=6j and d_*=9^j-8^j, whereas
the full tuple gcd is one. Thus the missing factor can grow.

The same integer V is divisible by 2^nu and by 3^min(a+r,tau).
Combine |V|>=2^nu 3^v_3(V) with the product formula for Pi to obtain
Pi>=|N|/(|V|3^e), proving the asserted CRT bound. For expanding U,
|N|/|V|=|x'|/(x_0+|x'|)>=1/(3x_0+1). Consequently a small-product
family needs e log_2 3>=epsilon log_2 H-log_2(3x_0+1), not merely
a large raw tau.

## Bounded periods cannot hide in an exceptional plane

A nonperiodic deterministic positive integer orbit tends to infinity:
otherwise a state in a finite set repeats. Its prefix odd count a(w)
also tends to infinity. Placing all a odd steps last maximizes the
prefix constant, so

```text
E_W <= 2^(w-a)(3^a-2^a),
x_w/3^a <= x_0/2^w+2^(-a)-3^(-a) -> 0.
```

For fixed U, Z=Dx_w-E_U therefore satisfies |Z|/3^a ->0. If tau>=a,
then 3^a divides N and hence Z, because V=2^w Z and 3^a divides Q.
For late w this forces Z=0, contrary to nonperiodicity. Hence tau<a
eventually for each fixed U.

Let c_w=E_W/3^a and c_*=2^(first odd position)/3>0. After that
first odd step, c_w>=c_*, and
x'=-c_w+(y'/x_w)(x_0+c_w). Since x_w tends to infinity and y'
is fixed, eventually x'<=-c_*/2. The CRT inequality, with e=0,
then bounds Pi below by c_*/(2x_0+c_*). Finitely many bounded-length
U cannot occur in a family with Pi tending to zero. This argument
uses no finite-deposit premise.

## Discharge the remaining planes

Apply the published
[[../library/adamczewski_bugeaud_2007_digit_complexity/_index|Theorem E of Adamczewski--Bugeaud (2007)]]
to the fixed forms above. Its normalized inequality follows from
Pi<=H^(-epsilon), after absorbing the archimedean norm convention.
An infinite subsequence lies in a fixed rational plane
c_1 X_1+c_2 X_2+c_3 X_3=0, not all c_i zero.

If c_3=0, unique factorization fixes u and b, contradicting the
bounded-period argument. Otherwise

```text
V=(3^a/c_3)(A 2^u-B 3^b),
A=c_3 x_0+c_1, B=c_3 x_0-c_2.
```

One has u tending to infinity along a subsequence. If B!=0,
v_2(V) is eventually constant. If B=0,A!=0, then v_2(V)-u is
constant. If A=B=0 then V=0. Each case contradicts the hypotheses.

The sign reverses on expanding 3x-1 periodic words, as required by its
positive cycles. The same arithmetic formulas with 5 in place of 3
hold for the quinary map. They give conditional arithmetic consumers,
not a claimed map-specific supply theorem. In particular no real-tail
comparison uniform over all near-critical periods is inferred from a
finite observed common word.
