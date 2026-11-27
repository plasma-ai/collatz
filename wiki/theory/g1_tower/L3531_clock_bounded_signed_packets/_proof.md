---
name: theory/g1_tower/L3531_clock_bounded_signed_packets/_proof
desc: "Fixed-dimensional finiteness, signed affine packet transport, and finite cancellation families with their limitations."
tags: []
sources: []
created: 2026-10-26T17:44:38Z
updated: 2026-10-26T17:44:38Z
---

# theory/g1_tower/L3531_clock_bounded_signed_packets/_proof

***

## Finiteness with all charges retained

Write alpha=log2(3). For integral coordinates with no nonempty zero
subsum, Evertse's Theorem 2, over Q with S={infinity,2,3} and T={2}, gives

```
K <= sum_i log2(out(x_i)) + epsilon*log2(max_i |x_i|)
                                      + C(r,epsilon).             (1)
```

Here out removes factors 2 and 3. The dyadic maximum in that theorem
is one because min u_i=0 and all remaining factors are odd. The
published fixed-dimensional theorem is the external premise; no
uniformity in dimension or quantitative value of its constant is used.

For a packet in the statement, the outside-prime product is at most
M*P. Its ordinary height is at most M*P*2^K*3^a. Therefore

```
(1-epsilon)K <= (1+epsilon)log2(M*P)+epsilon*alpha*a+C.
```

Choose epsilon>0 so small that

```
rho=(1+epsilon)/(1-epsilon)<lambda,
eta=epsilon*alpha/(1-epsilon)<kappa.
```

Its quality satisfies

```
K-lambda*log2(P)-kappa*a
 <= rho*log2(M)-(lambda-rho)log2(P)-(kappa-eta)*a
                                            + C/(1-epsilon).     (2)
```

Quality above one bounds both a and P. The preceding inequality for K
then bounds K. There are finitely many signed integer coefficient lists
with product of absolute values bounded, and finitely many exponent
lists with u_i<=K and v_i<=a. This proves the statement. The bounds
depend on the same fixed M and r throughout.

The restriction lambda>1 leaves room for the height term in (1).
No endpoint assertion at lambda=1 is made. No zero subsum may be
discarded when it contains the original bank: that would remove the
ancestry required by the statement.

## Exact transport

Across 2^k M'=3^d M+A, multiply a packet at M' by 2^k and substitute
for its bank coordinate. The new terms are

```
b*2^u_0*3^(a+d)*M,
b*2^u_0*3^a*A,
c_i*2^(u_i+k)*3^v_i.
```

The exact valuation before normalization is K+k. For an actual signed
reset A=sigma*(2^g-1), keep the toll as two signed monomials with
dyadic exponents u_0+g and u_0. Their ternary exponent is a. Since
g<=k, the clock inequalities persist. Combining equal monomials,
factoring 2 and 3 out of coefficients, and removing a common power of
2 are exact operations, but their resulting bounds and nondegeneracy
must be checked. They are not asserted automatically.

Thus transport adds terms before cancellations. The theorem does not
bound the number of remaining terms on an arbitrary reset sequence.

## Cancellation at a positive-pole reset

Fix d>=2, put k=d+1, and take h=2^(d-1) times a positive odd integer.
Repeated squaring gives v2(3^h-1)=k. Let B=(3^h-1)/2^k, and choose
L as a sufficiently large positive multiple of 2*3^(d+h-1). Then

```
M_0=(2^L-1)/3^(d+h),
M_1=(2^(L-k)+B)/3^h,
2^k M_1=3^d M_0+1.                                  (3)
```

Both banks are positive odd integers. This is an actual depth-d,
gap-one, depth-d shortcut reset: 3^d M_0-1=2(2^d M_1-1).
The future packet is

```
2^k*3^h*M_1-3^h+1=2^L.                              (4)
```

Substituting (3) in (4) cancels the two terms 3^h and leaves
3^(d+h)M_0+1=2^L. Every coefficient has absolute value one. Packet
quality loses exactly kappa*d, independently of h. The ordinary signed
offset -B has size cost log2(B), growing linearly in h; that cost is
absent from (4), whose three separate terms obey the stated clocks.
Nondegeneracy holds for sufficiently large L: the bank coordinate in
(4) exceeds the combined absolute sizes of the other coordinates,
and -3^h+1 is nonzero.

For a two-scale numerator, take N=4Pt+1, J=3Pt,
P=2*3^(d+h-1), with d=2,h=2 and t>=1. The actual reset banks are

```
M_0=(2^N-2^J-1)/3^(d+h),
M_1=(2^(N-k)-2^(J-k)+B)/3^h.
```

The four-term future packet

```
2^k*3^h*M_1+2^J-3^h+1=2^N
```

reduces by the same cancellation to the three-term original packet
3^(d+h)M_0+2^J+1=2^N. This keeps precision N; selecting just a single
ordinary offset can retain only one of the separated gaps.

## Fixed-depth chains

Put A=3^d, B=2^(d+1), D=A-B>0, d>=2, and
C_j=(A^j-B^j)/D. For an integer chain with

```
M_j=(B^s*2^L-C_(s+1))/A^(s+1),   s=r-j,
```

the exact three-term packet is

```
D*A^(s+1)*M_j+A^(s+1)-B^(s+1)=D*B^s*2^L.             (5)
```

Its exponent clock is a=d(s+1), exact precision L+(d+1)s, and P=D.
All nonempty subsums are nonzero. The only negative term cannot
cancel A^(s+1), since A>B, or the bank term, since the latter is
divisible by 3 and B^(s+1) is not. Including both positive terms
also cannot cancel it. Integer members exist for arbitrarily large L
by solving B^r*2^L=C_(r+1) modulo A^(r+1); the right side is a unit
and 2 generates the units modulo every power of 3.

For the corresponding two-scale chain, replace 2^L in M_j by
2^N-2^J. Its packet has four terms:

```
D*A^(s+1)*M_j+A^(s+1)-B^(s+1)+D*B^s*2^J
                                           =D*B^s*2^N.           (6)
```

Here P=D^2. Taking J>d+1 and N sufficiently large makes the extra
positive term exceed B^(s+1). The other possible cancellations are
excluded as for (5). Thus the vector is nondegenerate. The coefficient
price lambda*log2(P) is retained. The evidence includes D=1 at d=2
and D=11 at d=3, with P=D and P=D^2 checked separately.

The fixed-width reductions in (4)-(6) use exact algebra. They do not
give fixed width when the reset parameters vary. Literal transport of
r positive gap-one tolls still has r+1 coordinates before a new
compression is supplied. Compressing different blocks can introduce
coefficient products in many coordinates; their repeated outside-prime
factors must all be charged in (1).

A varying-depth first test makes the remaining tradeoff explicit. One
positive integer realizing depths 3,3,2,2 with every gap equal to one
can end at the bank (2^L-1)/9, with L=66828. Its original bank M has
both representations

```
3^10*M+19*3^6-2^13=2^(L+10),
3^10*M+3^7+2^4*3^6-2^13=2^(L+10).
```

The first has three coordinates and P=19; the second has four and P=1.
At kappa=1/2,lambda=3/2, their gains over the terminal packet's quality
are 6-(3/2)log2(19)<0 and 6, respectively. The negative sign follows
exactly from 19^3>2^12. This refutes a saving from always merging into
one correction monomial. It leaves the adaptive choice between width
and coefficient cost open. All these packets are strong in this finite
example because its initial bank is large; varying that bank does not
contradict fixed-bank finiteness.

## Cyclic controls and the remaining supplier

For qx+sigma use y=(q-2)x+sigma. An actual reset satisfies
2^(g+d') M'=q^d M+sigma*(2^g-1). A constant reset with d'=d has
A=q^d, B=2^(g+d), toll t=sigma*(2^g-1), D=A-B. At a fixed bank M,
its compressed vector is

```
D*A^r*M+t*A^r-t*B^r=D*B^r*M.
```

The positive 3x-1 cycle through 5 has M=1,d=2,g=1,D=1,t=-1.
The positive 5x+1 cycle through 1 has M=1,d=2,g=3,D=-7,t=7.
In both cases the first two coordinates sum to zero, so the
nondegenerate packet theorem does not apply. The usual 3x+1 cycle
through 1 likewise has D=-1,t=1. Deleting a negative sign would
invalidate this control. The seed-seven fixture remains
Delta(s)=9(s-7)/4096 with its admissible root s=7.

Every bank in a fixed finite chain above belongs to the same ordinary
positive integer trajectory. Different members of a rational-limit
family have different initial integers. Using finiteness against H1
requires cofinal packets at one original M, with fixed width and
parameters, quality above one, and original ternary exponents tending
to infinity. No such H1 supplier is proved. Its full H1-only statement
would imply L527 and follow vacuously from L527; it is not a strictly
weaker keystone.
