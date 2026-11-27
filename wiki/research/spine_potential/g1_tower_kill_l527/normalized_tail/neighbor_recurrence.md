---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/neighbor_recurrence
desc: |
  The exact order-three moment recurrence does not confine reduced-neighbor defects to short periods; the selected 3/2 gcd rate remains open.
tags: []
sources: []
created: 2026-10-26T16:50:00Z
updated: 2026-10-26T16:50:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/neighbor_recurrence

***

This calculation concerns only
[[theory/g1_tower/L3163_three_phase_cofactor_content/_index|the normalized affine family and its reduced-neighbor divisor]].
Its moments are not the original nonlinear moments of L1467 or L3330.

Put t=1/q, y=2t^2, and remove the geometric row and column units
from the increments in L3163. The resulting moments are

    mu_l=t^(3 binom(l,2))(1+y t^l+y^2 t^(2l)).

If a_r are the coefficients of

    (Z-1)(Z-t)(Z-t^2)
      =-t^3+(t+t^2+t^3)Z-(1+t+t^2)Z^2+Z^3,

then, at every l>=0,

    sum_(r=0..3) a_r t^(-3rl-3 binom(r,2)) mu_(l+r)=0.  (1)

Indeed each summand after removal of t^(3 binom(l,2)) is a linear
combination of 1,t^r,t^(2r); the displayed cubic vanishes at all
three nodes. Thus a finite variable-coefficient moment recurrence is
available exactly, without fitting a determinant table.

It does not force two vanishing neighboring determinants to remain
zero or put their defects on short-period Vandermonde factors. To see
this, set

    D_m(t)=det(t^(3ij)(1+2t^(i+j+2)+4t^(2i+2j+4)))_(i,j<m),
    V_m(t)=product_(0<=i<j<m)(t^j-t^i).

The quotient D_m/V_m is a polynomial. This is the ordinary
Vandermonde divisibility of the evaluation matrix of the polynomials
X^(3i)(1+2t^(i+2)X+4t^(2i+4)X^2) at X=t^j.
Remove its maximal monomial factor t^nu_m and call the result f_m.
At p=191 and t=172, or q=10, exact evaluation gives

    (f_1,f_2,f_3,f_4,f_5)=(4,0,0,163,189) modulo 191.

The order of t is 95. All factors t^k-1 with 1<=k<=94 are units,
so these two finite-neighbor zeros occur beyond the short-period
Vandermonde support. They are not a persistent finite-rank defect.
The rational specialization q=211/2 selects exactly this residue.
Thus even with an odd prime multiplier, a proposed universal
short-period support bound would be false.

This is not the residue selected by q=3/2 modulo 191. The example
therefore does not refute any size bound for L3163's actual C_m at
q=3/2. Its known C_7=2059 remains a different, selected-root defect.
The generic recurrence (1) and Vandermonde removal alone do not isolate
that selected arithmetic, and a general polynomial resultant introduces
additional prime factors even at the first few orders.

The [exact check](evidence/neighbor_recurrence.py) rederives (1), forms
the polynomial quotients, and verifies this residue, its order, and
its rational specialization. It also checks the initial neighboring
gcds at q=3/2 and q=5/2. Both offset signs change the determinants
only by signs, so the arithmetic gcd is unchanged.

The missing input is still a subcubic bound for log2 C_m at the
specific specialization q=3/2, or a sufficiently small strict cubic
bound. It would refute this normalized affine family as a supplier,
not L527 or L1467. An argument using (1) must control the off-support
finite defects and their multiplicities, rather than replacing the
complete specialized gcd by its formal divisors.
