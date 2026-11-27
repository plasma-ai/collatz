---
name: research/models_computation/outside_lookout/frieze_mutation
desc: |
  Exact unit-determinant Collatz blocks fail the extra divisibility and
  positive gluing needed for the tested frieze construction; a unit after
  mutation also need not label an original orbit entry.
tags: []
sources: []
created: 2026-10-26T04:57:36Z
updated: 2026-10-26T04:57:36Z
---

# research/models_computation/outside_lookout/frieze_mutation

***

The proposed route takes a positive integer cycle to a positive integral
frieze, applies decreasing integral mutations until a unit appears, and
transfers that unit to the original cycle. Each transfer needs its own
proof. The direct construction and its positive cyclic gluing repair fail
the tests below. The unit-transfer step is a further independent gap.

## The source operation

Gunawan and Schiffler,
[Frieze Vectors and Unitary Friezes, arXiv v3](https://arxiv.org/pdf/1806.00940v3),
published in *Journal of Combinatorics* 11 (2020), 681–703, gives an actual
decreasing mutation in Lemma 4.1, pp. 12–14. Its hypotheses include a
positive integral frieze of affine type A, a cluster whose peripheral
variables have value 1, and mutation at a maximal value greater than 1.
Theorem 4.2 then obtains a cluster with every value 1. Proposition 3.4,
pp. 7–8, tests a nonzero acyclic seed by **all** its exchange divisibilities.
Positive integrality concerns every cluster variable, not just the
initially assigned labels.

These statements were inspected in the primary text; pp. 7, 13 and 14 were
also checked as page images. The maximal-value inequalities were checked,
but the surface and cluster-algebra dependencies were not audited. The
tests below use explicit exchange formulas, not the unverified application
of a global source theorem to Collatz.

## Literal unit blocks and the first divisibility test

An exact odd step \(mx+c=qy\), with \(q=2^a\), supplies

\[
B(x,y,q)=\begin{pmatrix}q&x\\m&y\end{pmatrix},
\qquad\det B=c.
\]

For \(c=1\), a positive integer orbit gives a positive integral unimodular
matrix. This retains the literal unit offset. For \(c=-1\), this orientation
has the opposite determinant, but a column swap restores determinant one
with positive entries. Thus determinant sign alone does not defeat that
control. Determinant one is also present in every positive 5x+1 control
step and in the positive rational 3x+1 cycles.

The most direct acyclic seed for the quiver \(1\to2\leftarrow3\) is
\((m,y,x)\). Its three exchanged values are

\[
\frac{y+1}{m},\qquad\frac{mx+1}{y},\qquad\frac{y+1}{x}.
\tag{1}
\]

Only the middle expression is supplied by the Collatz step. On the genuine
step \(7\mapsto11\), with \(m=3,q=2\), (1) is

\[
4,\quad2,\quad\frac{12}{7}.
\]

It is therefore not an integral frieze seed. Taking the other diagonal,
the seed \((m,q,x)=(3,2,7)\), gives \((1,11,3/7)\) instead. A different
choice of the diagonal does not fix the missing peripheral divisibility.

The first steps of the 5x+1 controls give peripheral values \(34/5,34/13\)
at 13 and \(44/5,44/17\) at 17. Their central mutations are both 2.
For the rational step \(19/5\mapsto31/5\), the same central value is 2,
but the seed is not integral and the peripheral values are \(12/5,36/19\).
The 3x-1 controls satisfy \((mx-1)/y=q\), so the middle expression of
(1) differs from their branch divisor by \(2/y\). After swapping the
diamond, the seed \((q,x,y)\) has central mutation \(m\); the complete
mutation triples at starts 5 and 17 are respectively \((3,3,6/7)\) and
\((9,3,18/25)\). The additional divisibility still fails. All four specified
integer controls and both rational cycles are reconstructed in the
[[research/models_computation/outside_lookout/evidence/_index|exact tests]].

## Why full cyclic matrix gluing does not repair this lift

For a cyclic list of blocks \(B_i\), define the exact frame changes

\[
H_i=B_i^{-1}B_{i+1},\qquad \prod_{i=0}^{r-1}H_i=I.
\]

The product telescopes for every cyclic list of invertible matrices; it
does not express additional Collatz rigidity. At \(c=1\),

\[
(H_i)_{21}=m(q_i-q_{i+1}).
\tag{2}
\]

Every nonconstant cyclic exponent profile has a rise, so at least one
frame change has a negative entry. This occurs on an actual positive
integer prefix, before any hypothetical cycle is assumed. The steps
\(11\mapsto17\mapsto13\) give

\[
\begin{pmatrix}2&11\\3&17\end{pmatrix}^{-1}
\begin{pmatrix}4&17\\3&13\end{pmatrix}
=\begin{pmatrix}35&146\\-6&-25\end{pmatrix}.
\]

Allowing a separate nonnegative integral unimodular right factor \(G_i\)
at each block does not give a cyclic positive frame repair. Suppose both
the \(G_i\) and the resulting transitions

\[
K_i=(B_iG_i)^{-1}(B_{i+1}G_{i+1})
\]

belong to \(\mathrm{SL}_2(\mathbb Z_{\ge0})\), with \(G_r=G_0\).
Their product is the identity. Each \(K_i\) then has nonnegative inverse;
the inverse formula forces its off-diagonal entries to vanish and its
positive integer diagonal entries to be 1. Thus every \(K_i=I\), and
all \(B_iG_i\) must be one common matrix.

That common matrix cannot exist when the dyadic branch divisors differ
and all original \(x_i\ge1\). A nonzero nonnegative column combination
of \(B_i\) has slope in

\[
I_i=\left[\frac m{q_i},
          \frac{x_{i+1}}{x_i}\right]
   =\left[\frac m{q_i},
          \frac{m+1/x_i}{q_i}\right].
\]

If \(q_j>q_i\), then \(q_j\ge2q_i\), and

\[
\sup I_j\le\frac{m+1}{2q_i}<\frac m{q_i}=\inf I_i
\qquad(m\ge3).
\]

So the two cones have no nonzero common vector. This excludes precisely
the displayed positive right-factor repair. Signed factors can trivially
flatten all the blocks but lose its positivity hypothesis. General
surface triangulations, other embeddings and unrestricted cluster
mutations are outside this obstruction.

For constant \(q_i=q\), the cyclic affine equations give
\(x_i=1/(q-m)\) for all \(i\). With \(m=3\), positivity and integrality
leave only \(q=4,x_i=1\). Thus positive cyclic frame availability on the
desired integer domain would itself already exclude every other cycle;
no construction supplying it has been obtained.

## A unit in a new cluster is not a unit on the old one

Even repairing global integrality would leave a separate issue. The seed
\((3,5,3)\) for \(1\to2\leftarrow3\) is a positive integral frieze
seed and has no entry 1. Its mutations, with the quiver updated at each
step, include

\[
(3,5,3)\longmapsto(3,2,3)\longmapsto(1,2,3)
\longmapsto(1,2,1)\longmapsto(1,1,1).
\]

The mutation directions are middle, left, right, middle. The executable
test closes the entire numerical mutation graph at 42 states and checks
that every value in every reachable state is a positive integer. This is
finite evidence for this specific example, not a general cluster theorem.
It verifies that obtaining a unit after mutation does not force a unit
among the specified initial values. In a Collatz embedding, a unit may
label an auxiliary variable or a changed cluster rather than any original
orbit entry. Freezing the coefficient 3 or the dyadic labels also changes
which mutations are allowed, so the source's decreasing operation cannot
be assumed to remain available.

## Complete proposed implication and reopening conditions

The intended chain has three missing links: construct one global positive
integral frieze from a hypothetical nontrivial integer cycle; keep the
source's decreasing mutations available while retaining the original
arithmetic labels; and transfer a resulting unit to an original orbit
value. If all three links held, the cycle would contain 1 and hence be the
trivial cycle, since the odd 3x+1 map fixes 1. The local guarantee used for
the first link fails for the two direct seeds; the specified positive frame
repair is also obstructed. The third does
not follow from unitarity, as the explicit A3 example shows. The general
versions of the three links remain unproved, not refuted.

Integrality is used in the original orbit labels, in every exchanged
variable, and in termination of the integer decreasing process. An exact
determinant or a formal 2-adic cycle supplies none of the missing exchange
divisibilities. The rational cycle through 19/5 preserves the entire local
unit data, and the 7-to-11 test shows that even initial positive integrality
does not supply global frieze integrality.

The post-mortem rejects the displayed embedding, rather than restricting
the whole field. Reopening needs an explicit global quiver or surface
construction with all its required divisibilities, a valid mutation rule
preserving the literal coefficient and original integer information, and
a proof of the unit-transfer implication. It must explain the 12/7 failure,
avoid the positive frame obstruction, and fail at a stated hypothesis on
the two positive 5x+1 cycles. No such construction is in hand; the current
source theorem alone is not grounds for a sustained cycle-exclusion route.
