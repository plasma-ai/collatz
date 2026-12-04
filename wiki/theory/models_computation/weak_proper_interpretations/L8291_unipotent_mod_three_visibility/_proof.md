---
name: theory/models_computation/weak_proper_interpretations/L8291_unipotent_mod_three_visibility/_proof
desc: "Actual residue-span closure, a finite unipotent square root, and spectral transfer with visible singular suffixes."
tags: []
sources: []
created: 2026-10-27T21:49:00Z
updated: 2026-10-27T21:50:00Z
---

# theory/models_computation/weak_proper_interpretations/L8291_unipotent_mod_three_visibility/_proof

Use homogeneous states X(n)=(z(n),1), digit matrices B0,B1 and the
spans in the statement. The whole reached span V is invariant under
both matrices. B1 is invertible and unipotent, including its affine
translation column.

## 1. Actual residue spans

Appending a one gives the inclusions B1 V0 into V1 and B1 V1 into V0.
Invertibility and finite dimension make both inclusions equalities.
Thus B1^2 V0=V0. A unipotent matrix B is a polynomial in B^2:
if (B-I)^m=0, the finite binomial series

    B=sum_(k=0)^(m-1) binom(1/2,k) (B^2-I)^k

follows by substituting the nilpotent B-I into the formal square-root
identity. Hence B1 V0 is contained in V0, and equality of dimensions
gives B1 V0=V0. Therefore V0=V1=:U.

Appending zero to residue zero shows B0 U is contained in U. Also
B1 U=U and X(1) is in V1=U. Every actual numeral is obtained from
X(1) by digit maps, so V is contained in U. The reverse containment
is immediate, proving V0=V1=V.

Appending one preserves residue two, so B1 V2 is contained in V2;
invertibility makes it equality. Appending zero to residue one gives
B0 V=B0 V1 contained in V2. In particular B0 V2 is contained in V2.
Both maps preserve V2, and every zero first maps the whole V into V2.
Consequently every word containing zero maps V into V2.

Equality V2=V is false in general. Take actual states

    s=(0,0,1), G1(x,y,z)=(x+1,y,z), G0(x,y,z)=(x,y+1,0).

They record the one count, zero count, and the indicator that no zero
has occurred after the leading one. Residue two never has an all-ones
numeral. Thus V2 has zero in that indicator coordinate, whereas V
contains X(1). In fact their dimensions are three and four. The
proved inclusion, not full residue blindness, is what is used below.

## 2. Spectral transfer on the reached span

Each homogeneous word matrix on V preserves the nonzero last-coordinate
functional, so it has spectral radius at least one. Fix odd t>=3,
D=2^t-1, 0<a<D, a'=3a mod D and j=floor(3a/D). Let M,M' be the
two word matrices restricted to V. We prove rho(M')<=rho(M).

If rho(M')=1 this is immediate. Otherwise choose a complex eigenvector
e with eigenvalue mu of modulus rho(M')>1. Its last coordinate is
zero. Since the output word contains a zero and mu!=0, Section 1
gives e in the complexification of V2.

If the output word begins with s ones, then B0 B1^s e!=0; otherwise
the entire word would annihilate e. As B1 is unipotent, B0 B1^k e
is a nonzero vector polynomial in k and can vanish at only finitely
many real k. Initialize the final carry by a fixed b-bit suffix:

| j | parity of b | input u | output w |
| --- | --- | --- | --- |
| 0 | even | (2^b-4)/3 | 2^b-2 |
| 1 | odd | (2^(b+1)-4)/3 | 2^b-2 |
| 2 | either | 2^b-1 | 2^b-1 |

These have 3u+2=j 2^b+w. For j=0,1 the output linear action on
homogeneous states is H=B0 B1^(b-1), so choose an allowed b with
He!=0. For j=2 use H=B1^b, automatically nonzero on e.

Actual output prefixes q=j mod3 span Vj. For j=0,1 this is V; for
j=2 it is V2. In every case the span contains e. Moreover e has
last coordinate zero, so it lies in the span of differences of the
actual prefix states: any expression in homogeneous states for e
has coefficient sum zero. Choose a finite affine basis from these
states. If every H M'^k X(q) had exponential limsup rate below
rho(M'), their differences would too, contradicting
H M'^k e=mu^k He. Thus at least one actual q=3p+j with p>=1 has
rate rho(M') after the output suffix.

The restriction p>=1 loses no required direction. For j=0 only
positive multiples of three occur, already giving p>=1. For j=1,
the only excluded prefix is q=1, and it lies in the span of later
prefix states of the same residue: B1^(2k)X(1) is a polynomial in k,
and its value at zero is a linear combination of finitely many values
at positive integers. Those prefixes are 2^(2k+1)-1, all residue one.
For j=2 the same argument uses B1^k X(2); its later prefixes stay
in residue two and express X(2). These are affine combinations
because the last coordinate remains one.

Now put m_k equal to the numeral p (block a)^k (suffix u). Since
3a+j=j 2^t+a', its native odd successor comparison is

    2m_k+1 -> 3m_k+2 = (3p+j) (block a')^k (suffix w).

The source state has at most rho(M)^k growth times a polynomial in k.
The output has limsup rate rho(M'), and the integer lengths are O(k).
If rho(M')>rho(M), positive definiteness of Q contradicts weakness
along a subsequence of k. Hence rho(M')<=rho(M).

Multiplication by three permutes the nonzero residues modulo D because
t is odd. Going around its finite cycles makes all these inequalities
equalities. This proves the claimed transfer on V.

## Scope and controls

The residue-span result is purely algebraic. Its digit transitions
come from finite positive integers, and X(1) is used explicitly.
The spectral consequence additionally uses actual native 3x+1 edges,
the initialized positive carry, and a positive definite readout.
It says nothing about unseen eigenvalues outside V.

Without unipotence, the span conclusion need not hold. With permutation
states z(n)=e_(n mod9), the digit maps send e_r to e_(2r mod9) and
e_(2r+1 mod9). The three residue spans have disjoint basis supports,
so V0!=V1. The odd permutation is not unipotent. This is a counterexample
to dropping an algebraic hypothesis, not a weak Collatz interpretation.

Bounded 3x-1 and 5x+1 cycles still admit constant weak values. Neither
the modular cycles here nor any finite expanding segment asserts a
divergent native orbit.
