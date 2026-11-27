---
name: theory/g0_cycles/L1146_rotation_collision_geometry/_proof
desc: "Rotation collisions are controlled by the reduced denominator, with a sufficient class-energy certificate and an exact signed order-class sum."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# theory/g0_cycles/L1146_rotation_collision_geometry/_proof

***

Iterating the exact rotation recurrence modulo \(D\) gives

\[
2^i\rho(\operatorname{rot}_i w)
     =3^{\alpha_i}\rho(w)\pmod D,
\qquad \alpha_i=\sum_{j<i}w_j.
\]

For a nonwrapping arc, subtracting the expressions at its two
endpoints leaves a unit times \(\rho(w)(3^t-2^s)\).
For a wrapping arc use \(2^N=3^K\pmod D\); the same condition
results. Cancel \(\gcd(D,\rho)\) to obtain
\(q\mid2^s-3^t\). At distance one the latter integer is
\(1\) or \(-1\), proving the adjacency assertion.

An integral primitive necklace contributes \(N\) distinct
indexed words to residue zero, hence at least \(N(N-1)\)
ordered off-diagonal collisions. This proves the sufficient
certificate for any rotation-invariant primitive family; it
does not bound the collisions of nonintegral necklaces.

For \(S_F(t)=\sum_{w\in F}\exp(2\pi i t\rho(w)/D)\), summing
over characters of order \(e\) gives
\(\sum_{w\in F}c_e(\rho(w))\). The Ramanujan sum depends only
on the gcd of its integer argument with \(e\). Rotation leaves
\(\gcd(D,\rho)\) fixed. Since this gcd is \(D/q\), every
necklace contributes \(N c_e(D/q)\), as stated. Generic
necklaces with \(q=D\) contribute \(N\mu(e)\); summing order
classes recovers the zero-fiber count, not an exclusion bound.

For two colliding words with a nonzero common residue \(R\),
their next rotations collide exactly when their first bits agree:
if the bits differ, the next difference is \(\pm R\), a nonzero
residue. Applying the inverse rotation gives the corresponding
last-bit assertion. Thus joint-rotation collisions propagate
along maximal agreement blocks and stop at their boundaries.

The normalized points \(X_i=q x_i\) lie in a coset of
\(H_q=\langle2,3\rangle\) modulo \(q\). If several necklaces
share a denominator, they need not share that coset. If
\(c_\gamma\) necklaces lie in coset \(\gamma\), their within-
and cross-necklace collision total is bounded below by

\[
\sum_\gamma\left(\frac{(c_\gamma N)^2}{|H_q|}-c_\gamma N\right).
\]

Replacing the coset counts by one total without proving a common
coset is invalid. No upper class-collision bound is proved here.
