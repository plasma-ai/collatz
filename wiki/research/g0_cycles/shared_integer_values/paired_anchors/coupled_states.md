---
name: research/g0_cycles/shared_integer_values/paired_anchors/coupled_states
desc: >-
  Two stable observations repair a primitive neutral-zero fixture; a stable-box relaxation fails exactly.
tags: []
sources: []
created: 2026-10-27T17:23:50Z
updated: 2026-10-27T17:23:50Z
---

# research/g0_cycles/shared_integer_values/paired_anchors/coupled_states

***

Use the definitions of the
[[research/g0_cycles/shared_integer_values/paired_anchors/_index|paired certificate sketch]].
Let h_1=2h_0-Mv with integral firing odometer v. Directly collecting
coefficients, including the closing edge, gives

```text
P_(Mv)=(X-3)P_v-v_0 F_0,
X(P_(h_1)-2P_(h_0))+(X-3)(X P_v+v_0 Q)=v_0 F_+.
```

At X=3 this is P_(h_1)(3)=2P_(h_0)(3)-D*v_0. It retains every
true closure prime power. At an unrelated common root lambda of the
upper anchor and the two state polynomials, it only gives
(lambda-3)(lambda P_v(lambda)+v_0 Q)=0. No bound on the complete
resultant gcd follows without controlling the second factor and
possible different roots. This is the exact missing input for a
coupled-odometer proof of the open two-state supplier.

## An actual cyclic zero relation

The primitive word

```text
(3,1,1,3,1,1,2,2,1,2,2,1,3,1,1,2,2,1,
 2,2,1,3,1,1,3,1,1,2,2,1,2,2,1,2,2,1)
```

has K=36, E=60, D=1002826869309847855, g=833521, and minimum
3191778530404483097/D>3. Its normalized forcing is already stable.
The polynomials P_f and F_0 share the exact factor

```text
H=X^12-1024X^6+1048576, H(3)=833521.
```

The first four neutral cores are 0, 0, 0 and
3041642001535276658155. Thus one, two or three neutral observations
with only the original upper anchor do not give a strict certificate
on this source. The upper anchors of h_0=f and h_1 are respectively

```text
3253033984420626941128448622599,
98779255416727692661253953967848283831483267.
```

Their gcd is 833521<D, so C_2 repairs this failure. The original lower
anchor is 1840314365751961164758355887159, whose gcd with the first
upper anchor is again 833521. Thus C_pm repairs it without waiting
for a changed state. The evidence checks H's two exact divisibilities,
the odometer identity and the four nonzero anchor resultants against
integer Sylvester determinants. No generic local relation is substituted
for this actual connected source.

## A false relaxation

For K=8, E=13, epsilon=(2,2,1,2,2,1,2,1), take

```text
h_0=(1,3,1,2,0,0,3,1),
h_1=(1,1,1,3,3,1,1,1),
v=(17,13,11,17,13,9,13,11).
```

These are stable, h_1=2h_0-Mv, and the quotient of h_0 has minimum
78/7 and maximum 143/7. Here D=1631, g=233, and

```text
B(h_0)=119063, A_+(h_0)=1278111947,
B(h_1)=1631,   A_+(h_1)=85629131.
```

Their gcd is D, despite the nonintegral denominator seven. This refutes
[[theory/g0_cycles/L2510_stable_two_state_bound/_index|the stable-box relaxation]],
even after excluding integer sources from its hypotheses. The next
state h_2=(3,1,1,2,2,1,2,1) has neutral core 233, and its successor
is h_0. A third observation repairs this example.

This is not a counterexample to the literal unit supplier: complete
enumeration of the 99 primitive minimum-three unit necklaces at (8,13)
finds none of reduced denominator seven. Dropping the literal entry is
what failed. The original f=2^q, its positive recovered labels and
its own anchor remain essential data in the repair.

## Other precise restrictions

The three-swap bound remains false: the word
(2,2,2,1,1,2,2,1,2,2,1,2,1,2,1,1,2) has minimum
475044587/5077565 and neutral core 8885731>D=5077565.
It cannot support an extrapolation from one or two sparse defects.

An unrestricted positive vanishing sum at composite order need not
contain a positive regular prime polygon. At order thirty the support
{5,6,12,18,24,25} vanishes, since its polynomial is divisible by
Phi_30=X^8+X^7-X^5-X^4-X^3+X+1, but it contains no full two-,
three- or five-gon. The exact division and absence of every such
translate are retained in the evidence. This blocks that proposed
polygon decomposition, not all arithmetic control of vanishing sums.

In normalized balanced coordinates the bounded factor is
2^(Ei/K-T_i), between one half and one; replacing Ei/K by
 i*log_2(3) introduces a changing exponential factor. Any estimate
using a bounded balance factor must keep the former expression.
