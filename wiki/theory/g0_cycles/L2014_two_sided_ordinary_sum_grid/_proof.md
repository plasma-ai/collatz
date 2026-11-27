---
name: theory/g0_cycles/L2014_two_sided_ordinary_sum_grid/_proof
desc: "Backward sum integrality and forward odd inverse phases give coprime factors of the central difference."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2014_two_sided_ordinary_sum_grid/_proof

***

For a normalized word of length $q$, total $A$, and positive affine
numerator $R$, the sum equation is

$$2^A Z'=3^q Z+\delta R.$$

At the incoming word, subtracting the two copies shows
$3^{q_-}\mid\Delta Z$, since both incoming $Z$ values are integers
and $3$ is coprime to $2$.

Equal central $W$ and equal outgoing flags and letters give equal
outgoing $W$. The inverse formulas therefore give

$$
\Delta\sigma=\frac{k\Delta Z}{2B},\qquad
\Delta\sigma_{\rm out}
 =\frac{k3^{q_+}\Delta Z}{2B\,2^{A_+}}.
$$

Both outgoing $\sigma$ values are odd integers, so their difference
is even. Since $k3^{q_+}$ is odd,
$2^{A_++H+2}\mid\Delta Z$. Combining with the incoming power of
three and substituting in the first inverse formula proves both claims.

For comparison, oddness of the sum numerators alone gives only

$$
Z\equiv\delta R_-2^{-A_-}\pmod {3^{q_-}},\qquad
Z\equiv(2^{A_+}-\delta R_+)3^{-q_+}\pmod {2^{A_++1}}.
$$

All inverses here are of units in the displayed moduli. The two actual
odd inverse phases supply the extra factor $2^{H+1}$.

For a primitive full source, tag an adjacent pair by its incoming and
outgoing words and its central $W$. If every occurrence of that tag has

$$0<\sigma<k2^{A_++1}3^{q_-},$$

then two occurrences must have equal $\sigma$, hence equal $(l,\sigma)$.
Equal orientation repeats an original phase; opposite orientation repeats
an opposite-half phase. Distinct positions in the half word would give a
shorter original period. Thus there is at most one occurrence per tag.
This consequence requires the strict size bound. Finiteness of a difference
graph does not itself make the set of tagged words finite.

The divisibility argument can also hold for other odd forcing constants;
it asserts no cycle exclusion for those maps. Its specific ordinary input
is that differences of the actual outgoing phases are even integers,
not merely differences of rational or 2-adic phases.
