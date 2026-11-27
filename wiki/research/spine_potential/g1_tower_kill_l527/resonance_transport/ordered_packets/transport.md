---
name: research/spine_potential/g1_tower_kill_l527/resonance_transport/ordered_packets/transport
desc: "Exact ordered-packet transport with its bank charge, endpoint height, nondegeneracy and signed cyclic controls retained."
tags: []
sources: []
created: 2026-10-26T22:15:00Z
updated: 2026-10-26T22:15:00Z
---

# research/spine_potential/g1_tower_kill_l527/resonance_transport/ordered_packets/transport

Call a packet ordered if its marked coordinate is M*3^e at clock
zero, every correction is c_i*2^u_i*3^v_i with odd nonzero c_i,
and reading increasing dyadic clocks gives nonincreasing ternary
exponents, all at most e. Coefficients need not be prime to three;
their full absolute product is charged. Ties are read in a specified
order. Require a nonzero total and no nonempty zero subsum. Define

```
Q_M(P)=v2(sum P)-log2 M-sum log2|c_i|-epsilon*log2 H(P),
H(P)=max absolute coordinate.
```

Across 2^k M'=3^d M+A, with M,M',A positive odd and k>=1, replace
the local bank M'*3^e by M*3^(e+d), A*3^e and multiply each old
correction by 2^k. The new total is 2^k times the old one. Therefore
the exact score increment is

```
k+log2(M'/M)-log2 A-epsilon*log2(H_new/H_old).          (1)
```

The bank ratio in (1) is essential. At the actual shortcut reset
13,20,10,5, one has M=7,M'=3,d=1,k=3,A=3. The local packet
[3,1] pulls to [21,3,8]. Omitting the bank term overstates its score
increment by exactly log2(7/3). This refutes that packet-level
accounting formula; it is not a counterexample to an inequality
between unknown suprema.

## Order and nondegeneracy survive

The new bank exponent is e+d, the new toll exponent is e, and every
old correction exponent is at most e. Thus the specified order is
preserved. The two new terms are odd and all other terms are divisible
by 2^k. Any zero subsum must contain both new terms or neither.
Replacing both by 2^k M'*3^e and dividing by 2^k would give a zero
subsum of the old packet. Nondegeneracy therefore survives.

The positive new terms sum to the scaled old bank. Hence

```
2^(k-1) H_old <= H_new <= 2^k H_old.                  (2)
```

Let Phi_rho(M) be the supremum of Q_M(P)-rho*w over these packets
and put Psi_rho(M)=Phi_rho(M)+log2 M. Equations (1)-(2) give

```
Psi_rho(M)>=Psi_rho(M')+(1-epsilon)k-log2 A-rho.        (3)
```

An empty terminal packet with exponent zero has value
-epsilon*log2 M' in Psi_rho. Its height cannot be replaced by zero.
Summing (3) therefore recovers the same paid composed identity; it
does not produce an additional saving toward the
[actual-chain loss estimate](_index.md).

## Signed controls

For the shortcut map with odd rule (qx+sigma)/2, put
z=(q-2)x+sigma. The odd rule becomes z -> qz/2 and the even rule
becomes z -> (z+sigma)/2. Whenever the positive-bank chart is valid,
the actual reset is

```
2^(g+d') M'=q^d M+sigma*(2^g-1).                     (4)
```

The negative toll is retained for 3x-1. The cycle through five gives
8=9-1. Its r-lap packet has width r, valuation 3r and height 9^r,
so Q=(3-2*epsilon*log2 3)r. All-negative corrections have total
absolute value smaller than the bank, so it is nondegenerate. A
linear width bound permits this behavior; its depth stays two.
The cycle through seventeen gives 16*5=81-1 and 128=27*5-7,
composing to 2048=2187-27-112. The fixed point x=1 has z=0 and
is outside the positive-bank chart.

For 5x+1 the cycle through one gives 32=25+7, depth two and gap
three. The chart also requires 2^d M=1 modulo three. Moreover
(log2 5-1)/log2 5>2/5, so the mass margin used for multiplier three
does not transfer. Positivity-based bounds (2)-(3) were not asserted
for negative tolls.

The seed-seven fixture Delta(s)=9(s-7)/4096 keeps its admissible root
s=7. No root or bank-containing zero subsum is removed by a genericity
assumption. These exact controls are reconstructed by the
[finite checker](evidence/_index.md).
