---
name: theory/models_computation/L7709_guarded_sequential_feature_obstruction/_proof
title: "Proof from the literal zero feature combination"
desc: "A positive sum of lexicographically positive differences cannot be the zero vector."
tags: []
sources: []
created: 2026-10-27T12:10:11Z
updated: 2026-10-27T12:10:11Z
---

# Proof from the literal zero feature combination

***


Read the three finite transition tables in the statement and enumerate their
reachable product in breadth-first order, processing digits 0, 1, 2 in that
order. There are 230 states. At each source state count its traversed trit
transition, and at the end count its final-state indicator. This defines
\(\Phi\in\mathbb N^{920}\), except for the stipulated override
\(\Phi(1)=0\).

The exact input `evidence/assets/feature_balance.json` gives 228 rows
\((n_i,t_i,a_i)\). The checker verifies that every \(n_i>1\) is a ternary
unit, that \(t_i=T(n_i)\), and that every \(a_i\) is a positive integer.
It reconstructs both canonical words and checks the identity

\[
\sum_{i=1}^{228}a_i\bigl(\Phi(n_i)-\Phi(t_i)\bigr)=0.
\]

The equality is tested in all 920 coordinates, not merely for nonpositivity.
The support contains both even and odd sources. Its bounds and complete
coverage are verified by the [entry point](evidence/_index.md).

Suppose a finite tuple of real linear forms strictly decreased on every
unit edge. Its difference on each displayed edge would be lexicographically
positive. In a finite positive linear combination of such vectors, choose
the earliest coordinate that is nonzero in any summand. All earlier
coordinates vanish and every contribution at that coordinate is nonnegative,
with at least one strictly positive. The combination is therefore positive.
Linearity and the displayed identity instead make it zero, a contradiction.

For a scalar weakly decreasing form all displayed differences are
nonnegative. If it is strict on every edge of one parity, the support of
that parity gives a strictly positive contribution to the same zero sum.
This is also impossible. No nonnegativity assumption on the linear weights
or on their resulting rank values was used.

Projection of the product to either component, their joint presentation,
or the residue modulo eight sums appropriate transition counts and final
indicators. Thus the same identity applies to all their linear feature
combinations. It says nothing about a different transition structure.

The ordinary integer paths underlying the witness need not concatenate.
Only their feature differences are balanced. In contrast, for the signed
and quinary controls the retained literal cycles concatenate and telescope
for every feature map. The checker rebuilds their quotient/append rules:
odd suffix one for \(3x-1\), two for the target, and three in base five for
\(5x+1\). The control failures therefore remain mandatory, while no
convergence conclusion is inferred from this obstruction.
