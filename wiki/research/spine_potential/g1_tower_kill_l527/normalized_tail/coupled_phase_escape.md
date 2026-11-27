---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/coupled_phase_escape
desc: |
  One-sided decimation excludes the three-phase seed at author standing;
  coupled moments and positive cones isolate the remaining H1 transfer.
tags: []
sources: []
created: 2026-10-26T18:50:12Z
updated: 2026-10-26T20:39:52Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/coupled_phase_escape

***

The target is the same-bank arithmetic exclusion needed for L527.
The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/cross_window_escape|odd-run replacement]]
has closed rank, short quartic supply, and jet bounds. Its repeated
factor question detects a rational seed. The calibration below attacks
the seed arithmetic directly. One-sided decimation closes exclusion
for the three-phase tape at author standing. It does not identify
this family with the original L3002 lattice.

## Argument and standing

1. **Held:** three-phase coefficients split into three entire functions
   g_r(w)=sum_u q^(-ru-3u(u+1)/2)*w^u, with q=3/2, z=4/3 and
   rho=-(1/3)sum_r(z/q)^r*g_r(z^3) in Z_2. The q-difference
   identity transports every chosen evaluation to that same seed.
2. **Held, author-recorded:**
   [[theory/g1_tower/L3287_coupled_phase_pade_moments/_index|L3287 parametrizes all coupled cancellations by one low-degree polynomial]].
   With numerator degree D-1, phase degree D and cancellation order
   4D-delta, the parameter h has degree at most delta+2. Its coefficients
   use explicit products of q^j-1. Two point equations impose alignment.
3. **Held, author-recorded:** for delta=0 and nonnegative shift k,
   those equations eventually have rank two. Their monic quadratic
   tends to (Y-q^(-1))(Y-q^(-2)). The resulting primitive linear form
   eventually has positive coefficients, so it cannot vanish at a
   positive integer bank. This is a sign conclusion, not a height bound.
4. **Open for the coupled linear family:** construct cofinally such a form, or an explicitly controlled
   combination of shifts, whose actual precision V and coefficient
   height H satisfy V-H tending to infinity. All rational denominators
   and the full primitive content must enter this estimate.
5. **Held closing implication:** at one fixed positive integer M,
   a positive coefficient form Q=c+bX has 0<Q(M)<=max(1,M)||Q||_1.
   If 2^V divides Q(M), an unbounded V-H contradicts this inequality.
6. **Held calibrated replacement, author-recorded:**
   [[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_index|L3335's mixed grid samples every third column]].
   [[theory/g1_tower/L3289_one_sided_three_phase_supplier/_index|L3289's row version is the same primitive polynomial]]
   at d=1, with an alternate nonvanishing proof.
   For n divisible by three, D_n=det(v_(3i+j)) has a unique least
   dyadic moment term. Degree-three row filters supply a q-power
   content divisor with cubic rate 25/144. After full primitive
   normalization, its value-height surplus has lower rate
   7/6-(103/144)log2(3)>1/45. This proves that the calibrated seed
   is irrational; no sign or squarefree selection is needed for
   this determinant because its value is nonzero at the seed.
7. **Open transfer:** carry an arithmetic supplier from the calibrated
   three-phase seed to appropriate actual nonperiodic H1 data, retaining
   every shallow burst. The periodic displacement formula below does
   not by itself provide that transfer.

The first calibration is stronger than positive integer exclusion when
it uses squarefreeness. Positive linear forms give a more precise
condition: [[theory/g1_tower/L3288_positive_linear_cone/_index|L3288 proves that growing positive-cone savings exist exactly outside the nonnegative rationals]].
This equivalence is not a proof that an H1 seed satisfies that condition,
and no strictly weaker keystone is asserted.

## Explicit equations and finite witnesses

At w_k=z^3*q^(-3k), write g_r(z^3)=a_(r,k)+b_(r,k)*g_r(w_k).
For R=P_const+sum_r P_r*g_r require

    P_r(w_k)=theta*(z/q)^r*b_(r,k),
    R(w_k)=P_const(w_k)-theta*sum_r(z/q)^r*a_(r,k)-3*theta*rho.

With e=3d-r, x_e=q^e and W_e=product_(f!=e)(x_e-q^f), the
coefficient of w^d in P_r is

    h(x_e)/(W_e*q^(rd-3d(d-1)/2)*x_e^D).

The derivative products expose the odd factors as well as powers of
two. Clearing each rational nullspace basis separately can give
different integer image lattices; equality of rational solution spaces
does not authorize identifying those lattices.

The unique forms at D=2,4,7,14, k=0 have (H,V) equal to
(152,135),(527,426),(1508,1155),(5803,4221). Negative shifts and
larger kernels were tested with complete primitive division. They
improve some finite margins but do not yet yield a cofinal estimate.
The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/escape_diagnostics/_index|separate scalar, reset and operator diagnostics]]
record the scoped failures that motivate retaining the coupled equations.

Combining several shifts before reduction changes the finite outcome.
For delta=3, take shifts -floor(D/3),0,floor(D/3),floor(2D/3),D,
align their primitive linear forms to the largest exact value precision,
and reduce the resulting integer lattice. The following positive
coefficient witnesses are reconstructed in L3287's evidence:

| D | aligned precision | odd-index bit length | primitive H | actual V | V-H |
| --- | --- | --- | --- | --- | --- |
| 4 | 504 | 16 | 256 | 504 | 248 |
| 7 | 1593 | 117 | 853 | 1596 | 743 |
| 14 | 6444 | 788 | 3603 | 6443 | 2840 |

The exact test covers all sixty intervals of at least two of these
five shifts, using delta=3,D. Every interval returns a positive
coefficient witness with positive margin. H is the bit length of the
1-norm; valuations are recomputed after primitive division, so they
need not equal the aligned precision. The compatible finite residues
do not establish one infinite positive integer bank.

These reduced witnesses have large absolute real errors. If
beta=sum_j 2^(2j+phi(j))/3^(j+phi(j)+1), rational tail enclosures
give lower/upper binary logarithm bounds (253,254),(851,852),
(3598,3599) for |c-b*beta| in the three rows. Thus small absolute
real error does not explain these signs. The real approximation in
L3287 proves the sign of its particular unique forms; it is not a
preserved property of arbitrary lattice combinations.

L3288 also shows why index saturation is insufficient. Given primitive
forms of growing finite precision, their aligned union has only a
bounded odd index inside the full congruence lattice, once a fixed
independent pair is included. This holds for rational centers too.
At rho=1, the forms X+(2^v-1) at consecutive v generate the full
aligned lattice while every positive coefficient form has norm at
least 2^V. This counterexample does not rule out additional H1 arithmetic.

## Periodic displacement and its transfer limit

The exact calibration recurrence is v_j=q^ceil(j/3)*v_(j-1)-z^j.
It obeys

    v_(j+3)=q^(j+3)*v_j-R_j,
    R_j=z^(j+1)*(q^(ceil((j+2)/3)+ceil((j+3)/3))
                         +z*q^ceil((j+3)/3)+z^2).

The three summands are annihilated by E^3-z^3*q^2,
E^3-z^3*q, and E-z, respectively, where E shifts the index.
Their product has degree seven, so R has Hankel rank at most seven.
This gives an exact rank-seven displacement with diagonal conjugation.
The evidence obtains rank seven at orders 7,8,12, shifts 0,1,2,
both signs and multipliers. For the binary-parity perturbed depth
tape, the corresponding normalized homogeneous residual has full
ranks 8,12,16 modulo 101. A uniform rank-seven nonperiodic transfer
is false for that residual; an adaptive or different transfer remains open.

## Remaining arithmetic estimates

The explicit moment products replace opaque rational elimination by
small point-alignment cofactor equations. They permit analysis of
coefficient size, divisibility and common content across shifts.
That estimate must account for the single-form negative margins,
the mixed positive witnesses, and the rational saturation control.
It must produce a cofinal height saving with a justified positive sign,
rather than assume growth of shortest congruence vectors. A further
finite table cannot close this link in the coupled linear family.
The common L3335/L3289 polynomial bypasses it for the calibrated
tape using a different family from the coupled linear forms.
L3002 and L1467 remain open with their prescribed suppliers.

For the whole target, the next link is a nonperiodic replacement for
the mixed grid's two exact identities. The row moment expansion uses
phi(3i+j+k)-phi(3i+j)=ik+phi(j+k)-phi(j), while its content
filters use a three-step recurrence with three geometric forcing
terms. H1 alone does not state either identity. An adaptive sample
selection or a new arithmetic estimate must replace both, retaining
the original bank and every shallow burst. L527 remains open.

The [exact transfer diagnostic](../../../../theory/g1_tower/L3289_one_sided_three_phase_supplier/evidence/_index.md)
tests d_j=1+ceil(j/3)+t_j, with binary digit-sum parity t_j and
unit gaps. Put psi(j)=phi(j)+sum_(k=1..j)t_k and use the
corresponding seed in every evaluation. This is a formal H1 tape:
depths tend to infinity, the run-start score 3d_j-2c_j eventually
decreases, and a pd time of remaining depth r in run j must satisfy
5r>=3d_(j+1)-2. No positive integer realizer is asserted.

The moment identity fails already because psi(5)-psi(3)=5,
whereas 2+psi(2)-psi(0)=6. Complete primitive computation gives:

| n | H | V | full 3-content of the integral normalization | periodic content lower bound |
| --- | --- | --- | --- | --- |
| 6 | 403 | 372 | 20 | 12 |
| 9 | 1257 | 1057 | 49 | 85 |
| 12 | 2849 | 2274 | 91 | 246 |

Thus the displayed finite content bound itself does not transfer.
The values in its fourth column are valuations of the full gcd,
not the gcds themselves. They use the same multiplier clearing
as the formal w family, so the comparison keeps normalization fixed.

A binary-aligned sampling repair uses indices 6i+j, 6i+2j+1,
or 12i+2j+1. The last two retain indices where
sum_(k=1..2m+1)t_k=m+1, making the homogeneous phase regular.
They still retain the full nonperiodic tail. At n=6,9 their primitive
margins V-H are respectively (-153,-758), (-280,-1132), and
(-875,-3576). These finite failures do not rule out a different
adaptive selection or combinations of polynomials. They show that
regularizing the sampled homogeneous phase alone does not establish
the required tail and primitive-size estimates.
