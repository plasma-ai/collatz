---
name: theory/models_computation/annular_gluing/L5006_fixed_linear_escrow_obstruction/_proof
title: "Fixed linear annulus prices fail on non-returns: proof"
desc: "Author-recorded argument for L5006, with its hypotheses and limits explicit."
tags: []
sources: []
created: 2026-10-26T06:28:43Z
updated: 2026-10-26T06:28:43Z
---

# Fixed linear annulus prices fail on non-returns: proof

***

Write

\[
S(n)=\frac{3n+1}{2^{v_2(3n+1)}},\qquad
j(n)=\lfloor\log_2 n\rfloor,\qquad
D_j=[2^j,2^{j+1})\cap(2\mathbb Z+1)
\]

on positive odd integers. For a finite chart, let \(\tau(n)\) be the first
exit time from \(D_{j(n)}\) and \(E(n)=S^{\tau(n)}n\) its actual exit address.
Set \(\tau(1)=0\), \(E(1)=1\). An interior cycle is retained as an obstruction,
not assigned a finite exit time. A chart with no cycle visits distinct integers,
so \(\tau(n)\le 2^{j(n)-1}\) for \(n>1\).

Starting at a port p, concatenate charts whose exits are upward, stopping at
the first chart whose exit is downward, or at 1. If this climb is finite,
write q(p) for its final port and L(p) for its total number of odd-map steps.
Thus L(p)=0 and q(p)=p when the chart at p already exits downward.
Upward exits for S are skip-free in the annular index. A downward port p in
D_J, with e=E(p), is a non-return when h=j(q(e))<J, and a return when h>=J.
These definitions concern one actual positive integer trajectory.


For a point p with a finite maximal climb, let q(p) be the last point of its
port sequence before its next downward exit (or q=1), and L(p) the total
number of S-steps in that climb. Thus

    beta_1(p)=L(p)+kappa*j(q(p)).

At a downward-exit point p in D_J, write e=E(p), q=q(e), h=j(q), and

    K=tau(p)+L(e).

The inequality is exactly kappa*(J-h)>=K. A return has h>=J and fails for
every positive kappa. A non-return has h<J, but its required kappa is not
bounded by a finite experiment.

**Concrete failure.** The actual incoming boundary edge 10669->4001 enters
D_11. Its chart has tau=5 and exit 475 in D_8. The climb from 475 has four
S-steps and ends at 1205 in D_10. Thus this is a non-return, with required
payment 9 and kappa=8 credit 8. No non-return failure for kappa=16 was found
among candidate ports below 2^18; that negative search is not a theorem.

**Every fixed kappa fails somewhere: proved.** For any L, construct a finite
homogeneous itinerary in (1,2) ending at 7/6. Work backwards L times using

    z -> 4z/3 if z<3/2, and z -> 2z/3 if z>=3/2.

All resulting mantissas lie strictly between 1 and 2, and none is a branch
cut: their numerators retain the factor 7. Read the forward letters a_i in
{1,2}. After these L letters prescribe 2, then 3. The homogeneous last two
images are 7/8 and 21/64. Therefore the first L steps are internal to one
annulus, the next step exits down exactly one annulus, and the landing point
immediately exits down again: its climb length is zero.

Here is why an actual positive integer realizes this geometry. For a prescribed
word w of length r, total exponent A, and affine carry C, compute

    C_0=0, A_0=0,
    C_(i+1)=3*C_i+2^A_i, A_(i+1)=A_i+a_i.

The exact valuation word selects the odd residue

    n = (2^A-C)*3^(-r) mod 2^(A+1).                  (2)

Choose n in that residue class nearest above 2^J*z_0. As J tends to infinity,
the normalized finite trajectory tends to the strict homogeneous itinerary.
For sufficiently large J all its annular inequalities therefore hold. Avoid
n=0 mod 3 by moving at most one additional modulus. Then n is an actual
incoming port: choose exponent 3 or 4 of the appropriate parity and take
(2^a*n-1)/3 in a higher annulus as its predecessor.

This gives tau(n)=L+1, a one-annulus drop, and no landing climb. Taking L+1
greater than kappa refutes the fixed linear-height rule. The script constructs
and verifies L=1,4,8,16,32,64,128, retaining each integer and its entire word.
The proof is the strict-interval and residue argument, not those seven tests.

**Post-mortem.** A fixed price per lost annulus fails before the difficult
return case. Increasing that price or its residue cutoff cannot fix it. A
scale-dependent allowance can repair precisely this failure; the cardinality construction does so. This does not refute adaptive full-address correctors.
