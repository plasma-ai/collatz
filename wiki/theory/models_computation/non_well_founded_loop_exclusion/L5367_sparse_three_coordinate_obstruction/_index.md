---
name: theory/models_computation/non_well_founded_loop_exclusion/L5367_sparse_three_coordinate_obstruction
desc: "A sparse three-coordinate carry pattern forces a common positive eigenvector and loses dynamic strictness."
tags: []
sources: []
id: L5367
statement: |
  Let F=((s,x,0),(y,0,0),(z,0,0)) and
  T=((t,0,w),(h,0,0),(k,0,0)), where s,t>=0 and x,y,z,w,h,k>0.
  Let A=((a0,0,0),(0,a1,0),(0,a2,0)), B=diag(b0,b1,b2),
  and C=((c0,0,0),(0,0,c1),(0,0,c2)), with all displayed
  a_i,b_i,c_i positive. Suppose the six exact carries AF=FA, BF=TA,
  CF=FB, AT=TB, BT=FC, CT=TC hold. For every positive column a and
  nonzero nonnegative row r satisfying Ba>=F^2a, rF-r>=0 and
  rT-rC>=0, both dynamic rows rF-r and rT-rC are zero.
  Consequently these supports admit no positive-state nonnegative
  mixed-base certificate strict on either dynamic parity, even when
  the six carry comparisons are initially only weak.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T02:20:00Z
updated: 2026-10-27T02:25:21Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5367_sparse_three_coordinate_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

***

The matrices may have zero columns and both binary ranks are two. For
s,t>0, their Boolean supports are 75 and 77 with the bit convention
that bit 3i+j denotes entry (i,j). The prescribed ternary supports are
145,273,289. The theorem assumes these ternary supports explicitly;
it does not use the finite computation of their uniqueness.

## Proof

The (0,1) and (2,0) entries of AF=FA give

    a1=a0,  a2=z*a0/y.

The (0,2) entry of CT=TC gives c2=c0. The (0,1) and (2,0)
entries of CF=FB give c0=b1=b0. The (1,0) and (0,2) entries of
AT=TB give a0=b0=b2. Denote this common positive scalar by mu.
The (0,0), (1,0), (2,0) and (0,1) entries of BF=TA now give

    t=s,  h=y,  k=z,  w=x*y/z.

The (1,0) entry of CF=FB also gives c1=mu*y/z. Thus every exact
carry solution in the specified supports has the form

    F=[[s,x,0],[y,0,0],[z,0,0]],
    T=[[s,0,x*y/z],[y,0,0],[z,0,0]],
    A=mu*[[1,0,0],[0,1,0],[0,z/y,0]],
    B=mu*I,
    C=mu*[[1,0,0],[0,0,y/z],[0,0,1]].

Conversely, direct multiplication verifies all six exact carries for
s>=0 and x,y,z,mu>0. No division by s or t has been used.

Let lambda be the positive root of lambda^2-s*lambda-x*y=0 and put
v=(lambda,y,z)^t>0. Direct multiplication gives

    Fv=Tv=lambda*v,  Av=Bv=Cv=mu*v.

Since r is nonnegative and nonzero, rv>0. Evaluation of the two
nonnegative dynamic rows on v gives lambda>=1 and lambda>=mu.
The boundary comparison F^2a<=mu*a with a>0 gives
rho(F^2)<=mu: conjugating by diag(a) bounds every row sum by mu.
The eigenvalue lambda^2 of F^2 therefore gives mu>=lambda^2.
Consequently lambda>=mu>=lambda^2 and lambda>=1 force lambda=mu=1.
Both dynamic rows vanish on the strictly positive column v. A
nonnegative row with this property is the zero row, as required.

For the last clause, suppose initially that all six carries are weak
in the indicated direction. Set S=F+T and V=A+B+C. Their sum is
VS-SV>=0. The support of S is irreducible: coordinate 0 connects to
both other coordinates and each connects back to 0. Let ell and q
be positive left and right Perron vectors of S. Then

    ell^t(VS-SV)q=0.

The nonnegative commutator is therefore zero entrywise. It is the sum
of six nonnegative carry defects, so each defect is zero. The exact
argument applies without any further boundary hypothesis.

## Standing and scope

Author-recorded, tier 0. No independent examination or Lean verification
is claimed. This is a proof about the specified real coefficient
conditions. The leading-unit boundary Ba>=F^2a and the particular
dynamic rows are essential; the argument is not a sign-blind
certificate for the 3x-1 or 5x+1 systems.

The link from a coefficient certificate to an integer-cycle exclusion
uses the finite canonical numeral of one positive integer, as set out
in the [[research/models_computation/non_well_founded_loop_exclusion/_index|whole-cycle sketch]].
This claim supplies an obstruction to one candidate supplier, not such
a supplier and not an exclusion of all integer cycles.

The [[research/models_computation/non_well_founded_loop_exclusion/sparse_supports/_index|sparse-support first tests]]
reconstruct the Boolean uniqueness check and the five-parameter
positive carry parametrization. Neither finite computation is needed
for the displayed proof with its explicit support hypotheses.

## Roadmap

The stated support family is closed. Other sparse supports and
couplings between reducible components remain outside its scope.
