---
name: theory/models_computation/weak_proper_interpretations/L8294_three_dimensional_unipotent_projection_obstruction/_proof
desc: "A constant trace forces a coordinate reset; exact odd-tail coefficients and initial-run-aware numeral families exclude both residual drift cases."
tags: []
sources: []
created: 2026-10-27T22:30:00Z
updated: 2026-10-27T22:30:00Z
---

# theory/models_computation/weak_proper_interpretations/L8294_three_dimensional_unipotent_projection_obstruction/_proof

Assume a weak W exists. If N^2=0, apply
[[theory/models_computation/weak_proper_interpretations/L8293_three_dimensional_shear_projection_obstruction/_index|L8293]].
Otherwise a real linear change puts N=E12+E23. If N^2 c1!=0,
the maximal-degree obstruction
[[theory/models_computation/weak_proper_interpretations/L8290_cyclic_odd_idempotent_obstruction/_index|L8290]]
applies. It remains to consider

    G1(x,y,z)=(x+y+u,y+z+v,z).                                (1)

Restricting to a reached affine hull of dimension at most two and
completing the quadratic form would contradict
[[theory/models_computation/weak_proper_interpretations/L8289_two_dimensional_unipotent_obstruction/_index|L8289]],
with the smaller dimensions handled as there. We may assume the
actual reached affine hull is R^3. Rank(A)<=1 is excluded by
[[theory/models_computation/weak_proper_interpretations/L8288_unipotent_rank_one_obstruction/_index|L8288]].

## 1. The projection must reset the last coordinate

For a fixed prefix state the quadratic leading vector of G1^k is
(z+v)e1/2. The actual all-ones-tail comparison therefore gives

    (z(3m+2)+v)^2 <= (z(m)+v)^2.                              (2)

Indeed the coefficient of k^4 in the squared-norm difference is
Q11/4 times the difference in (2), and Q11>0.

If the third row of A is the identity row, including A=I, every
actual state has z=s_z+kappa Z, where kappa=(c0)_z and Z counts
zeros after the leading digit. For m=(4^j-1)/3 the zero counts
of m and 3m+2 are j-1 and 2j-1. Equation (2) forces
4*kappa^2<=kappa^2, hence kappa=0. Then all reached states have
constant z, contrary to the full reached affine hull. This case
is excluded, and A has rank two.

On the full reached homogeneous space,
[[theory/models_computation/weak_proper_interpretations/L8291_unipotent_mod_three_visibility/_index|L8291]]
gives equality of the clipped spectral radii of A J^k and
A J^(k-1) for every even positive k. Apply the algebraic-function
fact proved in Section 2 of
[[theory/models_computation/weak_proper_interpretations/L8290_cyclic_odd_idempotent_obstruction/_proof|the maximal-degree proof]]:
the clipped spectral radius of a real polynomial matrix is eventually
constant or strictly monotone. The adjacent equalities rule out the
second alternative. Hence the radii are bounded on a real ray.
All eigenvalues, and thus the trace, are bounded there. The trace
is a polynomial, so it is constant, equal to tr(A)=2.

The algebraic-function fact does not require maximal odd degree.
That hypothesis supplied spectral visibility in L8290; here the
stronger reached-space statement L8291 supplies it. No unseen ambient
eigenvalue is used.

Since J^t=I+tN+binom(t,2)N^2, constancy of the trace gives

    A31=0,  A21+A32=0.                                       (3)

Write A=I-w ell with ell(w)=1. Equations (3) say

    w3*ell1=0,  w2*ell1+w3*ell2=0.

If w3=0 the third row of A is the identity row, already excluded.
Thus w3!=0, so ell1=ell2=0. The full affine zero map is therefore

    G0(x,y,z)=(x+alpha z+p,y+beta z+q,c).                      (4)

Every actual numeral containing a zero has z=c, and appending either
digit preserves that affine plane.

## 2. Keep the initial one run in the coordinate formula

Put sigma=s_z, gamma=c+v and delta=beta c+q. For a numeral
containing a zero let O,Z count ones and zeros after the leading
digit, and I be its initial one-run length minus one. Before the
first zero, each one increments y by sigma+v. At that zero the
increment is beta sigma+q. Later ones increment y by gamma, and
later zeros by delta. Consequently the exact formula is

    y=s_y+beta(sigma-c)+gamma O+delta Z+(sigma-c)I.             (5)

This depends on the actual leading state. In particular, the initial
all-ones states cannot be replaced by states on the plane z=c.

If gamma!=0, compare the cubic coefficients of the native all-ones
tails for m and 3m+2, both containing a zero. The common quadratic
leading vector is gamma e1/2; the difference in their next x
coefficient is y(3m+2)-y(m)-gamma. Thus weakness gives

    gamma [y(3m+2)-y(m)-gamma] <= 0.

Set U=y/gamma, e=delta/gamma and h=(sigma-c)/gamma. Then

    U(3m+2)-U(m)<=1,
    U=K+O+e Z+h I                                           (6)

on these actual numerals, for a constant K.

The family m=(4^j-1)/3, j>=2, has input and output counts

    (O,Z,I)=(j-1,j-1,0),  (1,2j-1,0).

Equation (6) requires 2+(e-1)j<=1 for all j, so e<=1.
A second family with bounded initial runs on both sides is

    m=(20*4^j-5)/3,  3m+2=20*4^j-3.

Their numerals are 11(01)^(j-1)001 and 100 1^(2j)01, giving

    (O,Z,I)=(j+1,j+1,1),  (2j+1,3,0).

Equation (6) requires (1-e)j+2e-h<=1 for all j, hence e>=1.
Therefore e=1, but the first family then demands 2<=1.
This excludes gamma!=0.

## 3. Zero drift also contradicts full reached dimension

Suppose gamma=0. On the plane z=c the odd map (1) has linear
leading vector (y+u,0,0). Its squared-tail comparison for prefixes
containing a zero is

    (y(3m+2)+u)^2 <= (y(m)+u)^2.                              (7)

Equation (5) now reads y=K0+delta Z+(sigma-c)I. In the first
family of Section 2 both I values are zero, while the zero counts
grow as j and 2j. Equation (7) forces 4*delta^2<=delta^2, so
delta=0.

Finally use m=4(4^j-1)/3, whose input and output counts are

    (O,Z,I)=(j-1,j+1,0),  (2j,1,2j).

The input y is now K0 and the output y is K0+2j(sigma-c).
For (7) to hold for all j, sigma=c. But the initial z equals c,
the odd map keeps z unchanged, and the zero map resets it to c.
All reached states therefore lie on z=c, contrary to the full
reached affine hull. This excludes gamma=0 and completes the proof.

## Scope and controls

This argument uses both three-dimensional projection geometry and
a full positive quadratic readout. It does not provide a rigidity
theorem for arbitrary higher-dimensional idempotents or nonidempotent
zero maps. Each count family consists of positive integers with its
actual leading run, and each tail comparison is a native shortcut
edge. The bounded 3x-1 and 5x+1 controls retain constant weak values;
no periodic matrix word or finite growing segment is asserted to be
a divergent native orbit.
