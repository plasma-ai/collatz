---
name: theory/g1_tower/L12377_strict_contact_image/_proof
desc: A full literal contact image can be smaller than its residue lattice.
tags: []
sources: []
created: 2026-10-29T15:06:18Z
updated: 2026-10-29T15:06:18Z
---

# theory/g1_tower/L12377_strict_contact_image/_proof

***

Use the ordinary shortcut map x/2 on even x and (3x+1)/2 on odd x.
At the jth odd step let E_j count the preceding even steps and r_j the
complete even block immediately before it. The literal coefficient is
c_j=2^E_j(2^r_j-1). Starting at 62 gives exactly the displayed F through
order 15. This is one original positive integer, with no replacement by a
later bank.

The following coefficient arrays, in increasing order, form a full
integral contact basis:

    Q0=[0,1,-1,-2,0,4,0,-8,8]
    R0=[0,1,-1,-2,0,4,2,-6]
    Q1=[1,-19,-23,14,48,-4,-56,72,56]
    R1=[1,-19,-23,14,48,-2,-90,-50].

For completeness, the seven rows with indices 8 through 14 give, with
q0=t and q1=s-19t,

    q2=-s-23t, q3=-2s+14t, q4=48t, q5=4s-4t,
    q6=-56t, q7=-8s+72t, q8=8s+56t.

Conversely these formulas satisfy every row. Since t=q0 and s=q1+19q0
are integers, they parametrize the entire integer kernel. The lower
coefficients fix R uniquely. Thus the example is not a selected sublattice.

The cleared images are

    v0=(2,-126), v1=(-47917,-126957).

Their determinant has absolute value 3*2^21. Their affine values at C=63
are 0 and -3*2^20. Hence E=20 is the largest common binary precision.
Both image vectors obey b+63a=2^20 a modulo 2^21. The lattice defined by
that congruence has basis (1,2^20-63),(0,2^21), determinant 2^21, and
contains L with index three. Its quotient in Z^2 is a binary group, so
it is already saturated with respect to multiplication by odd integers.
It is therefore exactly the odd saturation of L.

This lattice has index two in Lambda_20(63). The primitive root direction
(1,-63) belongs to Lambda_20(63) and fails the stronger congruence. This
refutes the universal identification of a contact image with the full
residue lattice at its common precision. It does not refute an exact
image description for a different, explicitly specified jet module.

The retained checker reconstructs all source coefficients, the full
integer contact kernel, both cleared evaluations, the common value gcd,
and the displayed index. General pricing by the actual odd-saturated
image remains available. Allowing arbitrary coefficient size and arbitrary
extra actual precision is a different question and supplies no cheap lift.
