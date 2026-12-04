---
name: theory/models_computation/L9661_balanced_residual_interface/_proof
desc: "Exact source-relation indices and a costed balanced unit preserve the ordinary-source gap."
tags: []
sources: []
created: 2026-10-28T20:20:00Z
updated: 2026-10-28T20:20:00Z
---

# theory/models_computation/L9661_balanced_residual_interface/_proof

***

## Exact relation index

Use the original rotations x=rho/D. The cyclic matrix T satisfies
T^T x=1 and det T=D. For every integer vector v, the vector
C=D T^(-1)v is integral, obeys TC=0 modulo D, and satisfies

    v.x=(sum C_a)/D.

Modulo D the kernel of T is cyclic. Its elements have the form s b,
where b_0=1 and b_(a+1)=2^e_(a-1)b_a/3 modulo D. The recurrence
closes because 2^A=3^K modulo D. If tau=sum b_a, solving T C=D E_0
and summing its coordinates gives

    2^(A-e_(K-1)) tau=rho_0 (mod D).

Indeed one solution is C_0=2^(A-e_(K-1)) and
C_a=3^(K-a)2^(e_0+...+e_(a-2)) for 1<=a<K. Hence
 gcd(D,tau)=gcd(D,rho_0)=g.

The map v -> C mod D identifies Z^K/U with Z/D. A vector lies in R
precisely when sum C=0. Its possible residues are exactly the s with
s tau=0 modulo D: any lift with trace divisible by D can have one
coordinate corrected by a multiple of D to set the trace to zero.
The kernel of this map on R is U_0. This proves R intersect U=U_0
and R/U_0 cyclic of order g.

The edge equations imply gcd(rho_0,...,rho_(K-1))=g. Thus rho/g is
a primitive integer normal to R. The standard kernel-lattice formula
covol(R)=||rho/g||_2 follows, for example, by adjoining an integer
vector with dot product one against that primitive normal and taking
the determinant of the resulting unimodular basis. Multiplying by the
index g yields covol(U_0)=||rho||_2. Finally the exact sequence

    0 -> R/U_0 -> Z^K/U_0 -> gZ -> 0

splits because gZ is free. This proves the stated direct sum.

These indices describe evaluation, not all features of its lifts.
For e=(1,2,2), u_0=(4,0,-3), u_1=(-3,2,0), and
u_1-u_0=(-7,2,3) has image zero and mass twelve. It has the same
class modulo U_0 as the zero vector, whose mass is zero. Therefore
coefficient cost is not an invariant of this quotient. No exclusion
of all linear selection methods follows from the index formula.

## A balanced unit with explicit costs

Suppose e_h=1. The vector u=-3E_h+2E_(h+1) has image one,
coefficient sum -1, mass five and height three. Choose an edge e_j=e>=2
and any maximal block starting at s with length k. Define

    u_e=-3E_j+2^e E_(j+1),
    r=2^k E_(q_s)-E_s,
    P=r+(2^k-1)u,        Q=u_e+(2^e-3)u.

Both P and Q have coefficient sum zero, with images 2^k and 2^e-2.
The integers 2^(k-1) and 2^(e-1)-1 are coprime, so choose integers
alpha,beta with

    alpha*2^(k-1)+beta*(2^(e-1)-1)=1.

This is an explicit extended Euclidean calculation; one may take
beta to be the centered inverse modulo 2^(k-1), with alpha then fixed.
For k=1 use alpha=1,beta=0. The vector Z=alpha P+beta Q has image two,
coefficient sum zero and support at most six, with

    mass(Z)<=|alpha|(6*2^k-4)+|beta|(6*2^e-12),
    height(Z)<=|alpha|(4*2^k-3)+|beta|(4*2^e-9).

The height inequalities sum the bounds on each contributing coefficient
and remain valid if some coordinates coincide. Set R_0=Z-2u. Its
image is zero and its coefficient sum is two. For any vector v with
sum v=2t, the vector v-t R_0 is balanced, with the same image and

    mass<=mass(v)+|t|(mass(Z)+10),
    height<=height(v)+|t|(height(Z)+6).

Its support is contained in the union of the supports of v,Z,u.

## The full balanced image lattice

Write the full list as a_j=n_j/D. Its numerator gcd is g: this is true
for the rotations by the edge equations, and adjoining the quotients
preserves it because g is odd and divides D. Put
h=gcd_j(n_j-n_0). After dividing by g, all coordinates have the same
odd residue z modulo h/g, and z is a unit modulo h/g because the
normalized coordinate gcd is one.

An exponent-one edge gives D/g=-z modulo h/g. A block relation
2^k n_q-n_s=D therefore implies 2^k z=0 modulo h/g. An exponent-e
edge gives (2^e-2)z=0. Since e>=2 and z is a unit, h/g divides both
2^k and 2^e-2, whose gcd is two. Conversely every normalized n_j is
odd, so h/g is even. Hence h=2g. Balanced integer vectors are generated
by differences of basis vectors; their images consequently form
exactly (2g/D)Z.

## Scope

This calculation does not prove g<D. On an ordinary source g=D and
the balanced image lattice is 2Z. It permits a strict literal gap only
after excluding precisely that case. Native offset c=+-1 changes the
rotation evaluation formula to v.x=c sum C/D; the missing factor must
not be suppressed for 3x-1. The balanced construction is stated for
3x+1. Finite native tests use their actual native relations and units.
