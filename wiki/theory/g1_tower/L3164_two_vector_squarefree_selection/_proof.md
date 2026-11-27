---
name: theory/g1_tower/L3164_two_vector_squarefree_selection/_proof
desc: |
  Two independent short lattice vectors and a bounded squarefree-pencil criterion, with the common-factor condition explicit.
tags: []
sources: []
created: 2026-10-26T08:39:05Z
updated: 2026-10-26T08:39:05Z
---

# theory/g1_tower/L3164_two_vector_squarefree_selection/_proof

***

Let Lambda be a full-rank subgroup of Z^N, of index d. Fix an
integer B>=1. If (B+1)^(N-1)>d, partition the (B+1)^N points of
{0,...,B}^N by their cosets modulo Lambda. One coset has more than
B+1 points. If all its differences lay on one line, projection to a
coordinate nonconstant on that line would be injective and bound the
number of points by B+1. Thus two independent differences lie in
Lambda and both have sup norm at most B. For coefficient vectors in
Z^(n+1) their polynomial 1-norms are at most (n+1)B.

Now let p,q be independent polynomials in Z[X], of degree at most n>=1,
and let g be their monic common gcd over Q. Assume g is squarefree.
Write p=g p0 and q=g q0. Then p0 and q0 are coprime and their ratio
is nonconstant. Put r=n-degree(g)>=1. Their Wronskian
W=p0' q0-p0 q0' is nonzero and has degree at most 2r-2: when both
have degree r the leading terms cancel, and otherwise the same bound
is immediate. A repeated root of p0+tq0 is a root of W. At such a
root q0 is nonzero, so the root specifies at most one value of t.
At each root of g, at most one t makes p0+tq0 vanish, again by
coprimality. Hence at most 2r-2+degree(g)<=2n-2 parameters are bad.
At least one of the 2n-1 integers 0,...,2n-2 gives a squarefree
p+tq. Its norm is at most (2n-1)max(||p||_1,||q||_1).
A common repeated factor, in contrast, divides every pencil member
with its full multiplicity.

The lattice count supplies independence and height only. It does not
supply a squarefree common gcd. For example p=(X-1)^2 and
q=X(X-1)^2 are independent but every pencil member has a repeated
root. The application to the aligned three-phase lattice, including
its stronger full-rank countermodel, is kept in the research argument.
