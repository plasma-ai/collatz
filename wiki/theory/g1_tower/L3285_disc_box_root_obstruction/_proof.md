---
name: theory/g1_tower/L3285_disc_box_root_obstruction/_proof
desc: |
  Hasse translation and integer evaluation prove the local basis and
  multiplicity threshold, with an explicit rational-center counterexample.
tags: []
sources: []
created: 2026-10-26T15:55:00Z
updated: 2026-10-26T15:55:00Z
---

# theory/g1_tower/L3285_disc_box_root_obstruction/_proof

***

Write H_k Q(X)=sum_(j>=k) binomial(j,k)q_j X^(j-k). Put v2(0)=infinity.

## Disc dependence and integral basis

If rho'=rho+delta with v2(delta)>=U, Hasse translation gives

    H_k Q(rho')=sum_(l>=k) binomial(l,k) H_l Q(rho) delta^(l-k).

The lth term has valuation at least V-lU+(l-k)U=V-kU.
It is also integral because rho',rho and the coefficients are
2-adic integers. Interchanging rho and rho' proves equality of the
two boxes. No ordinary convergence question occurs: the sum is finite.

For an integer N in this disc, Taylor's formula is an integral
unimodular coordinate change:

    Q(X)=sum_(k=0)^n H_k Q(N)(X-N)^k.

Thus the divisibility conditions are exactly independent divisibilities
of these n+1 integer coordinates. The displayed basis and index follow.
This proves a basis for the box, not for an arbitrary lattice it contains.

## Root threshold

Put R=max(1,abs(N)). If Q(N) is nonzero, integrality gives

    2^V <= abs(Q(N)) <= ||Q||_1 R^n.

If Q'(N) is nonzero, the corresponding inequalities are

    2^(V-U) <= abs(Q'(N)) <= n ||Q||_1 R^(n-1).

The lower bound is still valid when V-U is negative. Consequently the
strict norm bound in the statement forces Q(N)=Q'(N)=0. Monic division
in Z[X], or the integral Taylor expansion, gives (X-N)^2 dividing Q.

For a rational center r/s in lowest terms with s positive and odd,
s^n Q(r/s) and s^(n-1)Q'(r/s) are integers. Their dyadic divisibilities
are at least V and V-U, respectively. Put R=max(abs(r),s). Their
ordinary absolute values are at most ||Q||_1 R^n and
n ||Q||_1 R^(n-1). A nonzero squarefree Q cannot have both values
zero. The same comparison proves the rational-center lower bound.

For a varying-degree family the implication is quantitative: a short
polynomial with a nonzero value or first derivative at an integer N
implies

    log2 max(1,abs(N)) >= (omega-log2 n)/n

when log2||Q||_1<=V-U-omega. One needs the right side to tend to
infinity to force unbounded integer centers. The condition omega tending
to infinity alone suffices only when the degrees are bounded.

## Large residues without squarefree escape

Fix rho=-1/3, n=4 and V=3U. The index is 2^(6U). Define

    p_U=2^U(3X+1)^2,       q_U=X p_U.

Both polynomials have norm 16*2^U and are independent. Their zeroth
and first Hasse values at rho are zero. For p_U the second is
9*2^U. For q_U the second is -3*2^U and the third is 9*2^U.
These values satisfy every box condition, so p_U,q_U belong to it.
Their first-jet-adjusted norm margin is U-4, which tends to infinity.
Their common repeated factor is retained.

The least residue N_U of -1/3 is (2^U-1)/3 for even U and
(2^(U+1)-1)/3 for odd U. It tends to infinity. Nevertheless the
rational-center bound says that every nonzero squarefree polynomial
in this box has norm at least 2^(2U)/(4*3^4)=2^(2U)/324.
Thus large least residues, full rank and two independent short vectors
do not imply squarefree escape at this scale. This example does not
assert anything about the actual three-phase or H1 lattices.

The distinction between a seed and one of its discs is also exact:
for fixed U, the nonintegral center 1+2^U/3 gives the same box as the
integer 1. This is a single-disc comparison, not one fixed nonintegral
center lying in all shrinking discs around 1.

## Scope of the closing implication

At a fixed integer bank, sufficiently short polynomials in every late
window share the bank's repeated root. This is true even when the
window lattices differ. It is the obstruction that an H1-specific
escape argument would contradict; it does not prove that such an
argument cannot exist.

The box does not make all its sublattices identical. For example the
box itself and 2^V Z[X]_(degree<=n) generally have different indices.
Nor are all integer centers interchangeable: (X-1)^2 belongs to
B_2(1;10,5), but not to B_2(3;10,5), since its value at 3 is 4.
Volume and local jet bounds alone leave additional arithmetic unsettled.
