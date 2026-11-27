---
name: theory/g1_tower/L3370_mixed_window_optimizer/_proof
desc: "Complete three-cut optimization of rational full-source mixed block windows, including roots and all endpoint content."
tags: []
sources: []
created: 2026-10-27T20:31:04Z
updated: 2026-10-27T20:31:04Z
---

# theory/g1_tower/L3370_mixed_window_optimizer/_proof

***

## Full-prefix adjacent forms

Use [[theory/g1_tower/L3369_full_block_content/_index|L3369 for the full-source block images, neighboring determinant and exact rank test]].
Let the adjacent block parameters A,B,A',B',O,t be as there, with
types (d,g) and (e,h), and coefficient rows w,w'. Their image has
rank two exactly when the types differ.

At common degree N=O+d+e, lift the first filter by q^e/2^e. The polynomial

    lambda*q^e*(1-2^g*q^d)/2^e + mu*(1-2^h*q^e)

has image lambda*w+mu*w'. Its three weighted coefficients, at degrees
0,e,d+e, are

    z0=a^(O+d+e)*mu,
    z1=a^(O+d)*(lambda-B'*mu),
    z2=-B*a^O*lambda.                                        (4)

The exact coefficient cost is |z0|+|z1|+|z2|. Pricing the summands
separately loses the middle cancellation. Their source values are,
in the same order, S_(O+d+e), S_(O+d), S_O, with the complete prefix.

The choice lambda=B'*mu coalesces the two blocks: its polynomial is
mu*(1-2^(g+h)*q^(d+e)). Its image value is

    B'*F(Y)+F'(Y)=2^(t+d+g+e+h)*(R_after_two-R_before).

This is a legitimate cancellation, not a source reset. Unequal block
types give an invertible image matrix, so every integral image w has a
unique rational lift in this three-coefficient subspace.

## The complete three-coefficient lattice minimum

Let T map an image w to its three rational weighted coefficients in (4),
and let N(w)=sum_i |(Tw)_i|. For an independent full-prefix congruence
Gamma_E={(u,v):rho*u+v=0 mod 2^E}, minimize N over nonzero bank values
Yu+v. Use the Euclidean form ||Tw||_2^2 to Gauss-reduce a basis b1,b2,
so U=||Tb1||^2<=V=||Tb2||^2 and |<Tb1,Tb2>|<=U/2.

At least one basis vector is nonroot, with one-norm at most sqrt(3V).
The perpendicular component of j*b2 has length at least
|j|*sqrt(3V/4). Hence |j|>=3 cannot attain the minimum. Sign symmetry
reduces the search to j=0,1,2. At j=0 use b1 if nonroot; all its other
multiples are either more costly or roots too.

For j=1,2 the cost of i*b1+j*b2 is convex and piecewise linear in i.
Its kinks are i=-j*(Tb2)_k/(Tb1)_k where the denominator is nonzero.
For each kink check the integers floor(kink)-1 through floor(kink)+2.
The floor and ceiling adjacent to a minimizing real segment cover an integer minimum;
the two extra neighbors cover removal of a unique exact root. Flat
segments cause no exception. This is a complete search, unlike a fixed
window about a Euclidean center.

Its minimizing integral image has no odd common factor: dividing such
a factor preserves Gamma_E and the nonroot condition while strictly
reducing the norm. Its complete gcd is therefore 2^k. Apply [[theory/g1_tower/L3360_direct_source_congruence/_index|L3360 for independently certified congruences and full rational clearing]].
Clear the actual polynomial by b. The full cleared image has gcd b*2^k, so the primitive
cost is N(w)/2^k and effective precision is E-k. The even part of b
does not create unpaid precision. Effective precision must still be
shown unbounded along a proposed cofinal sequence.

## Every finite mixed window reduces to three cuts

Take all consecutive block cuts from t_0 through t_r. Write O_j for
the odd count, S_j for the full source partial sum at that cut, and

    h_j=2^(t_j-t_0)/a^(O_j-O_0)>0.

At the common final degree use weighted coefficients z_j at those cuts.
The rational span of the adjacent block filters is exactly

    sum_j h_j*z_j=0.                                         (5)

Indeed each filter has just the adjacent entries
-2^(t_(j+1)-t_j)*a^O_j and a^O_(j+1), which annihilate h. They are
r independent vectors in an r-dimensional hyperplane. The affine image
and paid coefficient norm are

    u=sum_j z_j, v=sum_j S_j*z_j, D=sum_j |z_j|.               (6)

Every intervening block occurs in h and S, including the shallow ones.
The source before t_0 remains in every S_j. The common-degree embedding
q^k/2^k preserves both the image and the weighted cost.

For a fixed image w, minimize (6) under its two image equations and (5).
There is a minimizer supported on at most three cuts. To see this
without an external optimization theorem, on any support of size at
least four choose a nonzero dependence among the three constraint rows.
Move along it while preserving coefficient signs until an endpoint
coefficient becomes zero, choosing a direction that does not increase
the affine one-norm on that sign interval. If only one endpoint is
finite, nonnegativity of the norm along the infinite direction forces
the finite direction to be nonincreasing. Repeat. Dependent supports
of size at most three can be reduced in the same way.

When the full image has rank two, the three constraint rows are
independent. Any smaller independent support extends to a nonsingular
three-column set, with zero added coefficients. Thus

    N_window(w)=min_J N_J(w), |J|=3, det([1;S;h]_J)!=0.       (7)

All data are rational, so these minimizing lifts are rational. Minimizing
also over the root-excluded Gamma_E commutes with this finite minimum.
Apply the complete three-coordinate search to each nonsingular triple;
their least result is the global minimum for the entire mixed window,
including its kernel freedom and complete endpoint content.

An identical-block window has rank one and is handled by the repetition
form; it is not assigned a rank-two metric. Any change of block type
inside the window supplies rank two by L3369's determinant test.

This sparsification applies to this mixed-block family, not automatically
to every polynomial in a separate contact kernel. It does not identify
the original nonlinear moment family with these affine forms.


For completeness, the coefficient minimum exists: each nonempty affine
fibre has a closed bounded intersection with any fixed one-norm sublevel,
and a minimizing sequence lies in such a sublevel. On a sign-preserving
interval along a constraint dependence, cost is affine. If both endpoints
are finite, one is no more costly; if one is infinite, nonnegativity of
cost forbids strict decrease towards infinity, so the finite endpoint
is no more costly. This justifies each support-removal step. Rational
constraint data and an independent retained support give rational
coefficients. The induced image norm is positive and coercive, so every
nonempty root-excluded lattice set also has a minimum.

The j=0,1,2 procedure also explicitly tests b1 and b2. When j=0 and
b1 is a root, all its multiples are roots. At each positive j the root
condition removes at most one integer i: if its slope were zero, its
constant term would be nonzero by independence of the basis images.
This covers degeneracies, zero coordinates and flat minimizing intervals.

## Controls, integrality and residual gap

The finite norm reduction uses rational linear algebra and transports to
the signed-three and five controls. Its application uses the full source
and the appropriate bank; five requires Y=1 modulo three. A congruence
bank rho is independently certified by the entire word prefix, not by
the selected three cuts. One compatible positive integer bank makes every
nonroot primitive value an integer multiple of its effective scale.

The theorem computes the complete finite minimum of this mixed-block
family, not every polynomial in a separate contact kernel. It supplies
no H1 estimate on that minimum or its effective precision. In particular,
the source cost and exact root cannot be dropped after Gauss reduction.
The shared evidence checks the complete search against bounded independent
enumeration, dense rational lifts, actual windows and both control maps.
