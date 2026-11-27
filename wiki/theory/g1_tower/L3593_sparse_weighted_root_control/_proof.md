---
name: theory/g1_tower/L3593_sparse_weighted_root_control/_proof
desc: A variable-block rational carry gives sparse positive coefficients but forces an exponentially large escaping direction.
tags: []
sources: []
created: 2026-10-27T03:17:04Z
updated: 2026-10-27T03:17:04Z
---

# theory/g1_tower/L3593_sparse_weighted_root_control/_proof

***

## The sparse rational-value series


Small normalized entries, positive coefficients and increasing support
gaps do not supply the required short spanning family. The following
single formal series gives an exact counterexample to that generic repair.

Put B_j=j(j+1)/2, u_0=-7, and recursively define

    a_j = u_j mod 8^(j+1),  0<=a_j<8^(j+1),
    u_(j+1)=9^(j+1)(u_j-a_j)/8^(j+1),
    Phi(X)=sum_(j>=0) 2^B_j a_j X^(2B_j).

Every u_j is a negative integer. The exact finite carry identity is

    -7=sum_(j<J) a_j(8/9)^B_j+(8/9)^B_J u_J.

The remainder tends to zero dyadically, so Phi_2(2/3)=-7. The real
series is positive and convergent, since a_j<8^(j+1) and B_j is
quadratic. The coefficients begin c_0=1 and c_2=110. For sigma=1/2,
v2(c_n)>=w_n on the support and the normalized coefficients through L
have logarithm at most 3(sqrt(L)+1). Thus K=0 and the normalized
constraint entries have logarithm O(sqrt(D)) for L=O(D).

There are infinitely many nonzero a_j: if all later digits were zero,
the fixed negative integer u_J would have to be divisible by arbitrary
powers of eight. The supported exponents have increasing gaps. Hence
Phi is formally nonrational, since a rational series with infinitely
many nonzero coefficients satisfies an eventual finite-order recurrence,
which cannot have arbitrarily long late strings of zeros.

For L_D=floor(19D/10)+1, [[theory/g1_tower/L3446_cofinal_pade_evaluation_rank/_index|L3446 converts formal nonrationality to cofinally many full-space evaluation-rank-two indices]]. Its hypotheses hold: L_D is nondecreasing, L_D>D, L_D-D tends to infinity and L_(D+1)<=2D+1 eventually. [[theory/g1_tower/L3447_weighted_parameter_norm/_index|L3447's normalized integer sublattice spans that full rational space]], so the same rank statement applies to it. No eventual-rank or uniformly spaced-index claim is used.

Put S_D=sum_(i=0..D)2^(i+floor(i/2))3^(D-i). Every normalized rank-two family obeys, by [[theory/g1_tower/L3592_direct_weighted_height/_index|L3592's direct weighted height inequality]] and the precision floor,

    H >= 2^(L+floor(L/2))/(8 S_D)
      >= 2^(L+floor(L/2))/(120*3^D).                  (6)

Thus the last useful size is necessarily exponential with rate at least
57/20-log2 3 on those cofinal indices, despite the subexponential
matrix entries and the increasing zero gaps. Every vector shorter than
the right side of (6) has A+7B=0, including possible zero images.

One short vector still exists with subexponential normalized size. There
are n=D+1 unknown b_j and m=floor(9D/10) equations with entries bounded
by C=2^O(sqrt(D)). Set Z=2nC+1 and B=Z^9. Because 9(n-m)>m, the
integer box {0,...,B}^n has more elements than its set of constraint
values, which has at most (nCB+1)^m elements. A nonzero difference lies
in the kernel. Reconstructing its normalized P costs at most nCB, so
log H=O(sqrt(D)+log D). The count is compatible with all such short
vectors lying on the actual rational-value root. It does not produce
the missing short second evaluation.

This control is not a reset tape. Its c_0=1 would force g_0=1, whereas
the next coefficient 110 would then require 2^g_1-1=55, impossible for
an integer gap g_1. It therefore refutes only a supplier based on the
listed coefficient-size and support conditions. The actual reset rule,
the same positive integer, and compatible H1 selection remain available
to a stronger arithmetic construction.


## Controls and verification scope

The construction is one fixed formal series of rational dyadic value, not a family of unrelated finite residues. It violates the exact Collatz reset coefficient rule, so it is not a counterexample to L527. It establishes an exponential lower bound for every short spanning attempt using only the listed support and entry hypotheses; it does not establish the exact last minimum. The construction and its lower bound are author-recorded. The finite replay supplements this infinite proof without changing its standing.
