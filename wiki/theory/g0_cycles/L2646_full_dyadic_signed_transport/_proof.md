---
name: theory/g0_cycles/L2646_full_dyadic_signed_transport/_proof
desc: "A full monomial basis and unit-denominator multiplication transport ordinary integrality and all signed mass rows without a count-gcd restriction. Proof and scope."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2646_full_dyadic_signed_transport/_proof

***

## Keep the entire algebra

Put k=K/d and a=A/d. Choose j congruent to a^(-1) modulo k; if
k=1 this condition is empty. Such j is already prime to every prime
of k. For each prime dividing d but not k, choose a lift avoiding zero
modulo that prime. The Chinese remainder theorem permits these choices
simultaneously. Reduce j modulo K to 1<=j<K, and set h=(Aj-d)/K.
Then gcd(j,K)=1. In B=Q[Y]/(Y^K-2^A), set T=Y^j/2^h.
Its Kth power is 2^d. The K powers of T are dyadic nonzero multiples
of the K distinct powers Y^(ji mod K), hence form a basis.

This uses the full algebra even when Y^K-2^A or T^K-2^d is
reducible. Projecting to the positive real root would lose components
and would not establish the coefficient identities below. For
q=j^(-1) mod K and ell=(jq-1)/K,

```text
Y=2^(h*q-A*ell)*T^q,   gcd(q,K)=1.
```

The dyadic orders in Y and T are therefore equal.

## Word coordinates and the integer source ideal

Let l_i=K-1-(ji mod K). The T coordinate of rho_e at i is

```text
f_i=2^(S_(l_i)+h*i-A*floor(ji/K)).
```

A common dyadic scaling is harmless. Conversely, a vector whose
coordinates are positive powers g_i=2^z_i has candidate prefixes
S'_(l_i)=z_i+A*floor(ji/K)-hi, up to a common additive constant.
Subtract S'_0. Every consecutive difference and the closing letter
A-S'_(K-1) must be positive. This is an exact test, not a consequence
of sparsity alone.

The full source rows give the polynomial cofactor identity

```text
b*rho_e(Y)=(Y-3)*G_e(Y)+(2^A-Y^K)*x_0,
G_e(Y)=sum_i x_i*2^S_i*Y^(K-1-i).
```

In the dyadic order, quotienting by Y-3 gives Z/D. Because E divides
D, evaluation at Y=3 also defines a homomorphism to Z/E. The source
condition b*rho_e(3)=0 modulo D is equivalent to rho_e(3)=0 modulo
E. A multiplier with odd denominator coprime to E preserves this
kernel. Evaluating rho_v=2^z*Gamma*rho_e gives E|rho_v(3), and
therefore D|b*rho_v(3).

For every phase, rotation multiplies its carry by a unit modulo D,
so all target carries satisfy the same condition. Their scaled values
b*rho_(rotation v)/D are positive odd integers. Carry identities give
all literal rows and exact two-adic valuations. For b=1 the argument
uses the entire modulus D; no prime or multiplicity, including a prime
dividing K, has been dropped. It is a consequence of one ordinary
source, not an assumption that the target is integral.

## All signed amplitudes and all rows

Write Gamma=sum_i a_i*T^i/n. Since
T^i=2^(A*floor(ji/K)-hi)*Y^(ji mod K), the stated c_s give

```text
R(Y)=sum_s c_s*Y^s/2^S_s,
R(Y)*rho_e(Y)=rho_v(Y) in B.
```

This is a product identity. No division by rho_e in a reducible
algebra is used. Comparing the coefficient of Y^(K-1) gives
sum_s c_s=1. More generally extend S_(s+K)=S_s+A and x_(s+K)=x_s.
At target phase l, coefficient comparison gives

```text
w_(l,s)=c_s*2^(S_(s+l)-S_s-S'_l),
sum_s w_(l,s)=1.
```

The inverse H=(Y-3)^(-1) exists because D is nonzero. Applying it
to the product identity and the source cofactor identity yields

```text
y_l=sum_s w_(l,s)*x_(s+l).
```

These are every mass equation and every source trace row. Every odd
denominator of c_s and w_(l,s) divides n, so all relevant valuations
are preserved simultaneously. The target has length K; its shift
orbits at that length are singletons. This statement does not identify
distinct shorter-period trace orbits or solve their amplitude systems.

## Scope and controls

At (K,A)=(9,15), d=3, choose j=5,h=8. The literal changed-forcing
source e=(1,1,1,1,2,3,1,2,3), b=2617, E=5 admits
v=(3,1,1,1,2,3,1,1,2) with c=(4,0,-4,4,0,1,-4,0,8)/9.
Its maximum decreases from 41609 to 31241. This proves that the
construction is not confined to even-even or coprime totals; it is
not an ordinary source. The separate retained b=2617 source has a
different word and no admission under the tested families.

The same proof works with an odd multiplier m in place of three and
D=2^A-m^K>0. It only transfers integrality when its full denominator
test passes. Controls for 5x+1, including its cycle through 17, retain
that test rather than declaring every rational image integral.
