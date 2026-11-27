---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/closing_values
desc: "Closing zeros defeat content-dependent unit moves; two stronger raw moves escape the entire corresponding evaluated value classes."
tags: []
sources: []
created: 2026-10-27T01:40:00Z
updated: 2026-10-27T02:21:20Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/closing_values

***

The [[theory/g0_cycles/L2297_lifted_formal_annular_module/_index|formal quotient]]
removes identities valid for a free initial state. It does not identify
all vectors of the same value after closure. That distinction matters
for moves whose success requires a nonunit coefficient content.
The results below are author-recorded exact statements about the two
held cycles; they do not provide a uniform strict selector.

## A closing zero that survives the quotient

Let $C$ be the primitive W1 unit representative or the W2 $C_2$
representative displayed on the
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/_index|selection page]].
Let $T$ be the primitive representative, on the same four-state basis,
of the held strict four-point certificate. Write $V(c)=\sum c_iU_i$
for its integer annular numerator. Then

$$
Z=\operatorname{prim}\big(V(T)C-V(C)T\big)
$$

has evaluated value zero and nonzero formal image. The evidence checks
both clauses and reconstructs the integer coefficients from the held
words. Thus $Z$ is a closing zero, not a free-input identity.

For W1 the move $-9C+8R_{(1,5,9)}$ has raw norm about 6.463985.
Its projected representative is strict only because its actual
coefficient content includes eleven. For
$C+tZ$, with $t=1,6,6^{10},6^{100}$, project and primitively normalize
the input, and adjust the current multiplier by its resulting signed
unit value ratio. The same move then has norm about 6.463985 on all
four inputs; the factor eleven is lost. Each input still has norm one.

On W2 the original unit move has raw norm about 1.591341 and exposes
seventeen on the unpadded input. The corresponding closing-zero tests
lose that factor at $t=1,6^{10},6^{100}$. At $t=6$ a factor seven
appears and the move does certify. These examples refute only the
transport of these content-dependent successes across the value class.
They do not refute other global unit moves.

## Raw strictness repairs both value classes

Use the canonical increasing-annular-value orientation. On W1 put

$$
C=3e_1+e_2-4e_3,\qquad R_{(0,3,4)}=e_3-e_4.
$$

Then $256C-R_{(0,3,4)}$ has nonzero raw norm between $0.68$ and
$0.69$, before projection or primitive division. On W2 put

$$
\begin{aligned}
C&=-1802849e_0+1802849e_1-1423972e_2+1423972e_4,\\
R_{(1,2,5)}&=-e_1+3e_2-2e_5.
\end{aligned}
$$

Then $C-9\cdot2^{23}R_{(1,2,5)}$ has nonzero raw norm between
$0.049$ and $0.050$. These are integer vectors in the actual annular
kernel. The exact rational comparisons are replayed from the word,
not justified by rounding the displayed bounds.

Suppose now that $C'$ has evaluated value $u$ times that of $C$,
where $u$ is a signed unit of $R=\mathbb Z[1/6]$. In the successful
move $pC+qR$, replace $p$ by $p/u$ and clear only unit denominators.
The resulting actual integer vector has the same nonzero raw norm.
This identity covers every addition of an evaluated zero, whether or
not that zero survives the formal quotient. Subsequent valid formal
projection and primitive division cannot increase the norm.

For an arbitrary evaluated-zero padding of either starting vector,
primitive normalization either divides by a nonunit factor at least
five and already makes the starting norm strict, or changes its value
only by a signed unit. The starting norms are one and about 1.020700,
both below five. The preceding argument therefore escapes every such
padded input. The four finite padding sizes test the implementation;
the entire-class assertion follows from the value identity.

No closing relation has been silently removed in this proof. The
values themselves are strict before any favorable nonunit content is
used. This is the reason the repair survives the closing-zero tests.

## What remains open

The [[theory/g0_cycles/L2298_two_register_unit_descent/_index|unit lemma]]
gives one way to produce raw strictness from two distinct small norms.
[[theory/g0_cycles/L2300_distinct_small_norm_supplier/_index|Selecting
those values uniformly by size]] is false. Selecting two members whose
actual unit combination certifies remains open. The two value-class repairs
here supply required hard instances for that assertion, not its proof.
