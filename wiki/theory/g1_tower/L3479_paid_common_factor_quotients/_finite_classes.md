---
name: theory/g1_tower/L3479_paid_common_factor_quotients/_finite_classes
desc: An exact evaluation-congruence obstruction and a paid factor repair distinguish short-class access from homogeneous volume estimates.
tags: []
sources: []
created: 2026-10-28T06:21:23Z
updated: 2026-10-28T06:21:23Z
---

# theory/g1_tower/L3479_paid_common_factor_quotients/_finite_classes

***

## The homogeneous congruence dichotomy

Use the source and lattice of the
[[theory/g1_tower/L3479_paid_common_factor_quotients/_proof|quotient proof]].
For 0<eta<414-A0, set R=2^(E-eta n^2), and let J be the least nonnegative
integer with

    3^J > (100/297)h_(3n)R.

Impose 3^J dividing Q(1). Every resulting pair of full norm at most R
with Q(1)!=0 satisfies 3|Q(1)|>B(Q), where
B(Q)=(100/99)sum_j|Q_j|h_(5n-j). If Q(1)=0, the integer P(1) has absolute
value at most R<2^E and is divisible by 2^E; therefore P(1)=0 too.

The index of this homogeneous congruence lattice in L is at most 3^J.
Here J=O(n^2), so its effect on the rank-(n+1) mean logarithmic cost is
only O(n). L3474 and the elementary convex-body bound therefore give a
nonzero short vector at every sufficiently large n. The conclusion is
a dichotomy: a certified pair, or a pair with a common root at one.

The coarea estimate at s=0 in the quotient proof supplies common-root
vectors with quadratic surplus at all sufficiently large n. More explicitly,
log2 Delta_1 <= A0 n^3+O(n^2 log n), rank L_1=n-1, and multiplication by
1-X costs at most a factor two. Thus for any eta<414-A0 the original
common-root lattice contains nonzero pairs below R eventually. They satisfy
every evaluation congruence. Consequently it is false that every short
homogeneously filtered vector must give the certified alternative.
Existence of a short vector in a nonzero evaluated class is still open.

## Exact finite obstruction, with a repair on the same sources

At n=10 consider separately the fixed zero tape and the fixed tape
delta_k=1 if and only if k>=30. Both have E=41300. For the finite cap
R=2^(E-2), the preceding congruence has J=23141. The
[[theory/g1_tower/L3479_paid_common_factor_quotients/evidence/_index|exact evidence]]
reconstructs the complete filtered lattices and proves:

| Tape | Euclidean norm of every vector outside the common-root kernel | Short common-root witnesses | Gain after paid removal |
|---|---:|---:|---:|
| zero | at least 2^43100 | nine independent rows below R | at least 2300 |
| delta_k=1 iff k>=30 | at least 2^42700 | nine independent rows below R | at least 2300 |

The lower bounds concern every vector in the filtered lattice outside
the simultaneous evaluation kernel, not only the rows returned by a
reduction algorithm. A checked saturated basis has nine common-root rows
and two rows with independent evaluated pairs. Any vector outside that
kernel has a nonzero integer coefficient in one of the last two directions.
For its corresponding dual vector d_i, Cauchy--Schwarz gives
||v||_2>=1/||d_i||_2. If G is the Gram matrix, the squared dual norm is
the principal cofactor divided by det G. Exact integer inequalities certify
the displayed powers of two. Checked unimodular normal-form and reduction
transforms preserve the full lattice throughout.

Dividing the short root pairs by their common factor and by the known
content C_1 produces integral pairs with the displayed gain and
3|Q(1)|>B(Q). Thus this finite class obstruction does not forbid all
certified suppliers on those sources.

For comparison, the known-content-removed quotient at maximal common
multiplicity is already too expensive at several small orders:

| n | s | Tape | Certified precision | Lower bound on every nonzero vector |
|---:|---:|---|---:|---:|
| 4 | 2 | zero | 6419 | 2^8280 |
| 6 | 2 | zero | 14535 | 2^14580 |
| 10 | 5 | zero | 40214 | 2^64160 |
| 10 | 5 | delta_k=1 iff k>=30 | 40229 | 2^70770 |

The same exact dual method proves these bounds. They disprove an
all-orders, all-multiplicities cost claim at the displayed precision and
known content. Extra content, stronger precision, a smaller multiplicity
or a different supplier are outside that statement. At n=10, s=2, the
two sources instead have certified gains at least 2100 and 1600,
respectively, with the real certificate satisfied.

These are finite author checks. Neither successful factor removal here
nor the finite obstruction gives a cofinal theorem about nonzero evaluated
classes. The all-order surplus of L3479 is proved separately and does not
rely on extending this table.
