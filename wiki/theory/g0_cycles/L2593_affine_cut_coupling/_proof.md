---
name: theory/g0_cycles/L2593_affine_cut_coupling/_proof
desc: Reanchoring one full cyclic affine sum and taking its two-vector determinant.
tags: []
sources: []
created: 2026-10-27T16:42:13Z
updated: 2026-10-27T16:42:13Z
---

# theory/g0_cycles/L2593_affine_cut_coupling/_proof

***

Let T_a(x)=(m*x+d)/2^e_a and let T_full,a be the full word map
starting at a. In the forward expression for F_(c,a+1)(T_a(x)),
every vertex except a occurs at the same forward position as in
F_(c,a)(x). The term c_a*x is replaced by c_a*T_full,a(x).
Consequently

    F_(c,a+1)(T_a(x))-F_(c,a)(x)
      =c_a*(T_full,a(x)-x).

The full slope is rho. Equating coefficients of x proves the claimed
slope recurrence. At the actual closed source,
B_(c,a)=f_c-A_(c,a)*y_a. Hence

    A_(c,a)*B_(z,a)-A_(z,a)*B_(c,a)
      =A_(c,a)*f_z-A_(z,a)*f_c=H_a.

Multiply the c recurrence by f_z and the z recurrence by f_c, and
subtract. This proves the determinant recurrence. If every H_a is
zero, rho!=1 gives c_a*f_z=z_a*f_c at every coordinate. Unless
both f values are zero, this makes c,z proportional, contrary to the
hypothesis. Conversely, when both f values are zero, every H_a is
zero by its definition.

For the fixed-anchor consequence, two affine forms A*x+B and a*x+b
with nonzero determinant satisfy

    a*(A*x+B)-A*(a*x+b)=a*B-A*b != 0.

Clear denominators to obtain integer weights. If both forms must
vanish, this constant is a contradiction; the weighted sum needs no
additional smallness bound. A one-dimensional span with a positive
zero t cannot give a form strictly signed on all x>0, since every
combination vanishes at t. A nonzero constant generator or a generator
whose zero is nonpositive already excludes a positive root. Rank zero
gives no equation. These alternatives classify the affine span of the
given pool only.
