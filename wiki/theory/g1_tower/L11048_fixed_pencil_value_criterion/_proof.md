---
name: theory/g1_tower/L11048_fixed_pencil_value_criterion/_proof
desc: "Complete author proof at the exact stated scope."
tags: []
sources: []
created: 2026-10-28T23:02:30Z
updated: 2026-10-28T23:02:30Z
---

# theory/g1_tower/L11048_fixed_pencil_value_criterion/_proof

[[theory/g1_tower/L11048_fixed_pencil_value_criterion/_index|Claim and standing]].

Here the second polynomial is denoted Q in the proof; this Q is
unrelated to the Gaussian constant in the source construction. The hypotheses
are precisely those of the card, with that polynomial renamed R there.
After interchanging the values if necessary, u/2^e is a two-adic unit and

    Lambda_K=Z(2^(K-e),0)+Z(-rho,1),
    rho=(v/2^e)/(u/2^e) modulo 2^(K-e).

Thus its determinant is 2^(K-e), and the lattices decrease as K increases.



Consider increasing the precision in the displayed lattice at a
fixed order. Let mu_K be the shortest nonzero Euclidean coefficient-vector length
in Lambda_K. Because these are nested full sublattices of Z^2,

    mu_K -> infinity
      iff P(xi),Q(xi) are linearly independent over Q.     (4)

If there is an exact rational relation, its fixed nonzero integer vector
belongs to every lattice. Conversely, bounded shortest vectors leave only
finitely many integer vectors; one occurs at unbounded precisions and hence
is an exact relation. This proves (4), with no unproved distribution premise.

There is an explicit positive-cone consumer. A Euclidean Gauss-reduced basis x,y of
Lambda_K has ||x||=mu_K, ||y||<=2 det(Lambda_K)/(sqrt(3)mu_K), and
covering radius at most ||y||. Indeed |projection_x(y)|<=||x||/2,
the height of y above x is det(Lambda_K)/||x||, and ||y||>=||x||.
These give the displayed bound on ||y||. Rounding the two basis
coordinates bounds the covering radius by (||x||+||y||)/2. Round the point
(2||y||,2||y||) to the lattice. The resulting vector has both coordinates
positive and norm less than 4||y||. Therefore some a,b>0 satisfy

    ||aP+bQ||_1 <= C_(P,Q) 2^(K-e)/mu_K,
    C_(P,Q)=8/sqrt(3)*sqrt(||P||_1^2+||Q||_1^2).          (5)

Its source value is nonzero under the independence in (4), and its polynomial
is strictly positive for X>=0. Full primitive division changes
V-log2(norm) by log2(the odd part of the removed content), so never reduces
it. If P,Q have the same positive leading degree N, (5) gives primitive gain
at least

    [e+log2(mu_K)-log2 C_(P,Q)]/N,

which tends to infinity under (4). This proves the conditional supplier,
not (4)'s independence premise. For the paired polynomials defined in the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/finite_prices|complete signed-pencil construction]],
the corresponding source arithmetic needed is

    P_N(xi)/Q_N(xi) not in Q

for at least one chosen fixed N, or a rational relation whose polynomial
can be proved to have no admissible positive-integer root. A rational
relation with a positive root is not discarded as merely a short vector.
An actual source M gives the permanent relation
Q_N(M)P_N(X)-P_N(M)Q_N(X), which vanishes at M. This is the concrete root
that the supplier must overcome. Formal function nonrationality, the
nonperiodicity in L11045, or increasing the congruence precision does not establish the
independence of the two specialized values.

The finite signed successes therefore repair the failed native prices, but
they do not prove cofinal gain. The mechanism is a useful explicit source
value problem, not a claimed weaker keystone or a proof that every precision
has a useful short vector. Since no independent positive-value theorem for
this branching source has been supplied, that is the exact failure point
of the fixed-pencil repair.
