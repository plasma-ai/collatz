---
name: theory/g0_cycles/L8686_grouped_padding_fold/_proof
desc: "One localized chart folds arbitrary cyclic concatenations of the actual grouped returns 3, 32, 304 and 314."
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:30:00Z
---

# theory/g0_cycles/L8686_grouped_padding_fold/_proof

Padding strings below are in temporal order, so $32$ means first $P_3$
then $P_2$. Let $H=(4031X+911)/1536$. The identities
$HR=T_wH$ hold for these four rows:

| Padding return | Target word |
|---|---|
| $3$ | $(1,1,4,1,1,1,2)$ |
| $32$ | $(1,1,3,1,1,1,2,4,2,1,1,1,2)$ |
| $304$ | $(1,1,1,1,2,1,2,1,4,5,1,1,1,2,2,1,1,1,2)$ |
| $314$ | $(1,1,2,2,3,1,2,1,2,3,1,1,1,1,1,4,1,1,1,2)$ |

If $R(X)=(3^lX+C)/2^B$, the necessary and sufficient numerator check is

$$C_w=\frac{4031C+911(2^B-3^l)}{1536}.$$

Composition of the $P_a$ and the literal numerators verifies this equality.
The length/sum pairs are $(7,11),(13,21),(19,31),(20,32)$ respectively.
One chart at every grouped anchor makes arbitrary cyclic concatenations
join exactly. No separate choice of chart at adjacent blocks is made.

The coefficients are localized and $H(1)>1$. On the stated actual integer
source, the joined target is positive, nontrivial and localized. The closed
literal denominator is prime to six, so
[[theory/g0_cycles/L8678_localized_return_descent/_index|L8678 supplies ordinary integrality and strict period descent]].
The hypothesis of odd total exchange and original least period $2k$ is
essential; an arbitrary even traversal need not supply a smaller component.

The cyclic padding word $(304)(314)(3)^{41}(32)^7$ provides an exact
primitive rational control of full length 834 and sum 1322, with minimum
above 283. Its half denominator $D=2^{661}-3^{417}$ satisfies
$v_{43}(D)=v_{43}(C)=1$ and $v_{43}(J)=0$ for $C+D=258J$.
The source and this target have the same reduced denominator $q=D/43$,
whereas the uniform 43 chart gives denominator $43q$.
The [[research/g0_cycles/shared_integer_values/closed_padding_folds/evidence/_index|evidence reconstructs the full source and all joined anchors]]
from the retained padding loops. This is a same-forcing rational control,
not an ordinary integer countercycle.
