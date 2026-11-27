---
name: theory/g0_cycles/L2644_shared_window_admissibility/_proof
desc: "An infinite family of primitive changed-forcing sources has fully shared target determinant five but no admissible vanishing block of length three. Proof and scope."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2644_shared_window_admissibility/_proof

***

## The block identity and literal admissibility

For a source word e of length K write S_0=0, S_(j+1)=S_j+e_j,
D=2^A-3^K, and rho_e=sum_j 2^S_j*3^(K-1-j). Extend S by
S_(j+K)=S_j+A. Let Delta=2^n-3^t>1 divide D. Since Delta is
coprime to six, the units

```text
a_j=2^S_j*3^(-j-1) mod Delta
```

are K-periodic. If Delta divides rho_e, their whole-period sum is zero.
For the target retaining e_u,...,e_(u+t-2), its closing exponent must be
k=n-sum_(j=u)^(u+t-2)e_j. The target carry is divisible by Delta
exactly when B_u=sum_(j=u)^(u+t-1)a_j vanishes: multiply B_u by the
unit 2^(-S_u)*3^(u+t) to recover that carry. A literal positive word
also requires k>=1. The identity sum_u B_u=t*sum_j a_j=0 gives no
admissible zero by itself.

For e=(1,1,1,1,2,4,3), D=6005, b=1201, the actual source is
(623,1535,2903,4955,8033,6325,1261). Modulo five its a sequence is
(2,3,2,3,2,1,2) and its length-three block sums are
(2,3,2,1,0,0,2). The two zeros have required closing exponents -1,-2.
The five admissible phases have nonzero block sums.

## Unbounded primitive family

Let r=5+140s and change the first 4 in the r repetitions to 8. Then
K=7r and A=13r+4. Since r is odd, gcd(r,4)=1; since r=5 modulo
seven, 13r+4 is not divisible by seven. Hence gcd(K,A)=1.
For r>=5, A<2K. Also 2^13>3^7 implies D>0. The unique letter 8
makes e primitive, regardless of periodicity of its modular sequence.

Increasing r by 140 preserves A and K modulo 20. Since the orders of
two and three modulo 25 divide 20, D mod 25 is constant. At r=5 it
is 2^69-3^35=5 modulo 25. Thus v_5(D)=1.

The base block has 2^13*3^(-7)=1 modulo five, so its unit sequence
repeats. Adding four to an exponent does not change it modulo five.
The sequence is therefore (2,3,2,3,2,1,2) repeated r times, and its
whole-period sum vanishes. Thus 5 divides rho_e. With
b=D/gcd(D,rho_e), it follows that 5 does not divide b.

Every rotated carry is an integer multiple of gcd(D,rho_e), because
the rotation identity multiplies it modulo D by a unit. Therefore
x_i=b*rho_(rotation_i e)/D is integral. Its numerator and denominator
are odd, so it is odd; all carries and D are positive. The carry
identity gives every literal row 3x_i+b=2^e_i*x_(i+1), with positive
odd next state, hence exact two-adic valuation. The primitive word
gives a primitive cycle.

There are precisely two zero blocks per seven positions, at the same
positions as above. Their first two letters are (2,4) and (4,3), or
the corresponding pair with 8 replacing 4. Every required closing
exponent is nonpositive. This proves every assertion for all s>=0.

All six positive compositions of five into three parts have nonzero
carry modulo five: in lexicographic order their residues are
4,3,1,4,2,4. Thus no positive integer target in that cell exists at
the same forcing b, even if one abandons the source prefix.

## A conditional repair and exact scope

If a unit sequence has period d_0 dividing both K and t, put
P=sum_(j<d_0)a_j. Source closure gives (K/d_0)P=0 modulo Delta.
The additive order of P divides gcd(Delta,K/d_0). Consequently
gcd(Delta,K/d_0) dividing t/d_0 forces every length-t block to vanish.
One must still check positive closing exponents. In the displayed
family d_0=7 and t=3, so this repair does not apply.

The family refutes a fixed-cell supplier using only full sharing,
length and unit-group size on changed-forcing sources. It does not
refute a supplier using b=1, all cells or additional source structure.
The exact evidence reconstructs every literal row at r=5,145,285;
the universal argument, not those three instances, proves unboundedness.
