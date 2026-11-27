---
name: theory/models_computation/burst_compression/L9963_point_and_degree_polynomial_recovery/_proof
title: "Integral point recovery and predictable degree"
desc: "Complete author argument with the arithmetic scope and missing quantitative inputs stated."
tags: []
sources: []
created: 2026-10-28T22:00:00Z
updated: 2026-10-28T22:00:00Z
---

# Integral point recovery and predictable degree

***

Let q be any rational number and let the initial rows B_i be as in L9963.
Set D=max_i deg(B_i). Polynomial divisions below are exact in Z[Y]: the
primitive common polynomial factor and the integer content are both removed.
Gauss's lemma justifies this integral division. A polynomial kernel over the
domain Q[Y] is closed under exact division of a row by a common polynomial.


A primitive row here means that the gcd of all its polynomial coordinates is
one, up to an integer unit. Divide the actual component gcd exactly whenever
needed. This leaves an integral polynomial kernel row. Its price is always
recomputed afterwards; this is not deletion of an evaluated image index.

At a stage of elimination, the earlier pivot columns vanish identically on all
remaining rows. Each remaining nonzero primitive row has a nonzero value at q:
otherwise the primitive polynomial the primitive linear polynomial vanishing at q divides every component, contradicting
primitivity. Choose a remaining row R and an unused column c with p=R_c and
p(q) nonzero. For another row S, set f=S_c, g=gcd(p,f), and replace it by

    (p/g) S - (f/g) R,

then divide its component gcd. This kills column c. Both g(q) and (p/g)(q)
are nonzero. Thus the polynomial row operation preserves the span of the
values at q. Exact component-gcd division either rescales a nonzero evaluated
row or replaces an evaluated zero row by a new direction; it cannot shrink
the evaluated span. All operations preserve the function-field rank.

After r pivots, the evaluated rows are triangular with nonzero pivots and
therefore have rank r. This proves point recovery by integral polynomial
operations. The degree of an intermediate row can be large. No height bound
is implied by the existence of the gcd or by the point-rank argument.

## Retain the original rows before degree reduction

Adjoin the repaired rows to the original B_i; do not discard the original
polynomial module. Reduce this enlarged family by polynomial leading-term
cancellation over Q, implemented fraction-free over Z with exact row-content
and component-gcd divisions. Use the leading position which is the largest
column at the row's maximal degree. If two rows have the same leading
position, a shifted multiple of the smaller-degree row cancels the other's
leading term. The pair (degree, leading position) strictly decreases. Common
polynomial division only decreases degree. The procedure terminates with
exactly r nonzero rows having distinct leading positions.

All constant multipliers used in a cancellation are nonzero rationals, hence
units over Q[Y]. Such steps preserve the Q[Y] module, and a component-gcd
division enlarges it. Thus the final module contains all original B_i. The
final evaluated span still has rank r by the point elimination above and the same span-preservation
argument.

**Proved degree bound.** Distinct leading positions give the predictable-degree
identity

    deg(sum f_i U_i)=max_i(deg f_i+deg U_i)

for the final reduced rows U_i. If some deg U_i exceeded D, every original
B_j, being a polynomial combination of the U_i and having degree <=D, could
use only rows of degree <=D. Their function-field span would then have rank
less than r, a contradiction. Consequently every output row has degree <=D.

**Point-and-degree lemma (author derivation).** Every full function-field
integral polynomial family of degree <=D can be replaced by an integral family
in the same ambient polynomial kernel, of degree <=D, whose values at q are
independent. Polynomial row operations and exact divisions are permitted.
There is no coefficient-height assertion in this lemma.

This closes the pure degree component of point recovery. It does not establish
the joint paid recovery requested by L9944/GHOST. Clearing rational leading
coefficients can generate very large integers, as L9964 demonstrates.
The rational degree argument is not being confused with a cheap integral
representative.



**Standing.** Author-recorded. No independent examination or uniform conclusion beyond the stated claim is asserted.
