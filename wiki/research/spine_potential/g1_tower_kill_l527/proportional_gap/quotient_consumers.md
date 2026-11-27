---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/quotient_consumers
desc: "The full rank-fifty-five quotient retains an open value bound; an integral scalar output can be bounded by its real quotient representative without a cheap integer lift."
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: '2026-10-29T00:00:00Z'
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/quotient_consumers

***

## The full-source quotient and extra vanishing

Let Q=Y/K be the actual rank55 quotient by ALL three-source relations.
The integer output maps c1,c0, the bank form Lambda=c1 rho-c0 and the
odd character factor through Q. Let ell=log2 covol(Q)/55 and
Omega=K_h-Xmin, with K_h=w_h-1 on the two progressions. L3695 already
proves rank55, saturation, and a lift cost at most

    2^(s h^2+O(h+log h)),  s=(37/120)log2(a).

The L10546 volume formula, with ITS fixed-base gcd/Subspace-Theorem
premise, gives

    ell=(53/165)log2(a) h^2+o(h^2).

At a3, b=lim Omega/h^2 is larger than both s and ell/h^2.
Thus the rank and covering gaps in the rank-95 proposal are already held;
the required minimum estimate is the unproved part.

Here is a version of the multiplicity consumer with safe constants.
Write r=55, V_r for the volume of the Euclidean unit ball, and
C_r=log2(2^r/V_r). If rho=P/Q0 in lowest terms, Q0 odd and
H=max(|P|,|Q0|), the nonzero functional

    g(v)=(P c1(v)-Q0 c0(v))/2^K_h

is integer valued on Q, by the common bank precision. It is nonzero
because the scalar output map has rank2. The output bound in the
original metric gives

    ||g|| <= 800 N H 2^(-Omega).

Therefore lambda_r(Q)>=2^Omega/(800 N H). Minkowski II yields

    log2 lambda_1(Q)
      <= ell-(Omega-ell)/(r-1)
         +(C_r+log2(800NH))/(r-1).                    (M)

If Omega-ell>log2(800NH)+C_r/r, the upper bound in(M) is strictly
below 1/||g||. A shortest vector consequently has g=0. It lies in

    Q^(T)={v in Q: Lambda(v)=0 mod 2^(w_h+T)}

for EVERY finite T. Hence, on an unbounded sequence of h, a lower
bound for lambda1(Q^(T_h)) exceeding(M), with enough logarithmic slack
to absorb each fixed H, excludes rational rho and thus an integer
realizer. For example the sufficient cofinal form is

    log2 lambda1(Q^(T_h))
      > ell-(Omega-ell)/54+C log h,

for a sufficiently large fixed C, together with the held quadratic
positive volume gap. This is [MULT55]. It is OPEN, not established
by the finite tests. It is sufficient for irrationality, and no
converse from the positive-integer B target or strict-keystone ruling
is asserted.

The exact first tests reconstruct the complete integral source image
and the exact Gram matrix, not a sublattice chosen from cheap rows.
Every reduction uses checked unimodular integer changes of basis.
The extra congruence has exact index2^T. For the final Gram G, the
rational number 1/tr(G^-1) is a rigorous squared-first-minimum lower
bound: an integer coordinate of any nonzero vector has absolute value
at least1, and Cauchy--Schwarz with the corresponding dual basis
vector gives the inequality. Thus this test does not label floating
Gram--Schmidt numbers as exact lower certificates.

    h    T       ell       Omega    threshold without constants   certified lambda1
    12   0       136.9045   137      136.9027                      >=2^130
    12   512     136.9045   137      136.9027                      >=2^140
    18   0       253.1760   270      252.8645                      >=2^246
    18   1024    253.1760   270      252.8645                      >=2^265

The decimal columns are diagnostic logs of exact rational determinants.
The last column is checked by integer inequalities on the retained
rational certificate. These tests leave [MULT55] alive. They neither
prove an unbounded-order bound nor show that every structural short
direction has been classified.

## What a value theorem must add

For each fixed h and radius R, Q has only finitely many nonzero
vectors of norm at most R. There exists a finite T removing all of
them from Q^(T) if and only if none has Lambda=0 EXACTLY. This is
an elementary finite-set argument: take T above the largest finite
valuation of their nonzero forms. Consequently an existential T
does not by itself bring a quantitative zero estimate.

If rho is irrational, the exact-zero space is the scalar-null
space. If rho=P/Q0, it includes every actual output proportional to
(Q0,P). This is where the Diophantine content survives the rank
reduction. The scalar-null lower bound and the nonzero-output lower
bound must both hold in the SAME original metric. The held scalar-null
rate of L10557 addresses the first part; it does not settle the second.

An order-of-zero theorem for formal functions at a variable origin
does not automatically bound valuation at the fixed dyadic point.
For example a^10 x-2^13 has order zero at x=0 and vanishes at x0.
That example belongs to an evaluation kernel, so it is NOT a
counterexample to [MULT55]; it identifies a translation that must be
justified before applying such a formal theorem. More generally high
point cancellation needs a coefficient-height estimate. The required
height estimate on the actual projected theta combination is not
proved here. The failed published 20-point/divisor encodings remain
scoped failures, not a ban on a source-sensitive value estimate.

## The rank-two correction

Let S={v in Y:c1(v)=c0(v)=0}. Set H=Y/S with the least REAL weighted
Euclidean input norm. An element p of H is an actual integral output
pair because it has some integer input representative. Its least real
representative gives the output bound

    |c1(p)|+|c0(p)| <= 800 N 2^Xmin ||p||_H.

The integer representative gives dyadic precision and, for an odd
class, the EXACT nonzero valuation w_h. These are two compatible
uses of the same unchanged output, not an evaluation of a real input
at a dyadic bank. A cheap INTEGER lift of p is unnecessary for this
scalar consumer. The odd character factors through S since Lambda
vanishes on S.

Thus an odd p with

    w_h-log2(|c1(p)|+|c0(p)|) -> infinity

already supplies the fixed-bank contradiction. The proposed proof via
a cheap cover of S has not been supplied by the finite data: a long
LLL row alone is an upper bound on a last minimum, not a certified
lower bound on the covering radius. A cheap quotient vector alone
does not generically yield a cheap integer INPUT. For example take
the lattice generated in R^3 by(1,0,L/2),(0,1,0),(0,0,L), project to
the first two coordinates, and prescribe an odd first coordinate.
The quotient odd minimum is1, whereas every odd integer lift has
norm at least L/2. This is a countermodel to the generic lift inference,
not an assertion that the actual safe-source lattice has these entries.
It does not refute the output consumer, which is also implicit in
L10557. A proof still needs the actual
scalar class shape. A polynomial-coefficient supplier has its own
additional price requirement and is not discharged by this observation.

The exact h12 test reconstructs the scalar HNF from the full integer kernel of the
original descent equations, checks every descent equation and all
unimodular transformations, and confirms the image

    { (c1,c0): 2*3^390 divides c1,
                c0=rho c1 mod2^2563 }.

A reduced odd output has primitive(value,height)=(2561,1590), margin971,
with full scalar content4. Its explicit integer INPUT lift costs3958
weighted bits. That large input cost does not undo the direct1590-bit
output measurement; it does show why this is no cheap coefficient lift.
This is finite evidence and can also be viewed as a digit exclusion of
bounded integer banks. It provides no cofinal scalar shape assertion.

The saturation calculation alone neither proves a useful cofinal
shape nor makes any future argument from the explicit residues
logically circular. The source-sensitive arithmetic of those residues
is precisely what remains. Similarly, the product-formula balance
of a particular two-place construction does not establish an
impossibility theorem for every construction using the real estimate.

Controls and integrality are unchanged: eta negation is an isometry;
the a5 useful-price coefficient is negative; bounded-depth cyclic
controls are outside the schedule; and the SAME ordinary integer M,
not a real theta sum or a varying finite realizer, is the contradiction
premise.

[[theory/g1_tower/L10571_proportional_gap_endpoint_null_block/_index|L10571 identifies the exact source-null block that must be removed before this minimum bound can hold]].
[[theory/g1_tower/L10572_proportional_gap_paid_taylor_deflation/_index|L10572 supplies a different paid first-Taylor-coefficient consumer]],
whose unresolved selection is stated in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/taylor_quotient|the combined research sketch]].
