---
name: theory/g0_cycles/nonlinear_supported_generation/L9100_ternary_chart_predecessor_obstruction/_proof
desc: "Proof and exact scope of L9100."
tags: []
sources: []
created: 2026-10-28T09:28:51Z
updated: 2026-10-28T09:28:51Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9100_ternary_chart_predecessor_obstruction/_proof

***

For a source word with $K$ rows, exponent sum A and carry C, compare
$H_o(F_w(n))$ with $F_t(H_i(n))$, where
$H_i(n)=(2^{s_i}n+j_i)/3^{h_i}$. Equating coefficients and constants
gives, exactly,

$$
K'=K+h_i-h_o,\qquad A'=A+s_i-s_o,\qquad
C(t)=\frac{2^{s_i}C+2^{A'}j_o-3^Kj_i}{3^{h_o}}.
$$

The coefficient comparison alone is not acceptance: the last expression
must decode with positive target exponents. Its normalized decoder is the
one specified in the
[[theory/g0_cycles/nonlinear_supported_generation/L9099_bounded_phase_winding_obstruction/_proof|complete carry reduction]].
Each edge also uses the source's outgoing residue. Since $3^6\mid729$,
an actual U_b boundary satisfies

$$
n'\equiv1121\,2^{-b-7}\pmod {3^h},\qquad h\le3.
$$

Thus $j_o\equiv-2^{s_o}1121\,2^{-b-7}\pmod {3^{h_o}}$.
Odd j gives odd integral chart values on the prescribed residue; incoming
residue restrictions omitted by an overinclusive edge graph could only
remove edges. Actual cyclic covers lie in the graph being classified.
The full source conductor is coprime to 3. This removes the normalization issue from a shared power of three,
but does not pay any new numerator prime.

At every real $n\ge55$ the uniform boundary positivity and U-state
comparison interval is

$$
-55\cdot2^s<j<47\cdot3^h-55\cdot2^s.
$$

Its allowed odd, nonmultiples-of-3 shifts are respectively
47, 140 and 422 in number. This is not an exhaustive interval conditioned
on each actual source residue or a larger source minimum.

One-tile completeness uses the same exact dyadic tail argument as the
linked carry reduction, now with $N_0=2^{s_i}1121-729j_i$,
$q=3^{h_o}$ and target length $K'=6+h_i-h_o$. Each normalized
subtraction is nonzero modulo 3. The last equation is
$2^{A'-S}j_o=q-N$, whose right side is nonzero modulo 3.
The bound $A'\le S+v_2(q-N)$, including the earlier bounded
branches, terminates every one-tile enumeration. Fixed-chart maximum
b values are 12,10,11. No unproved finite b cutoff is used.

The evidence regenerates every edge from these domains. For the fixed
charts, all two- and three-tile words have individual b in 1,...,6.
For mixed charts the joint words have length two and the same alphabet.
The resulting counts are:

| Charts | Vertices | Single and joint edges | Exceptional cyclic component |
| --- | --- | --- | --- |
| 2/3 | 47 | 481 | j=-1 |
| 4/9 | 140 | 1380 | j=-5 |
| 16/27 | 422 | 5895 | j=-19 |
| All three | 609 | 5060 | The three listed predecessor charts |

The mixed count includes 1621 single-tile edges. For each strongly
connected component, assign an edge its number of source tiles l and
winding $\delta=\sum(3-b)$. Two relaxation checks try the weights
$5\delta-2l$ and $l-2\delta$. Outside the exceptional components,
at least one terminates with an explicitly checked potential. Summing it
on a closed walk gives either $\delta/r\le2/5$ or
$\delta/r\ge1/2$. The ordinary U-source clock inequality follows
from the exact product bounds $3^K<2^A\le(142/47)^K$, hence
excludes both possibilities. Every closed walk lies within a strongly
connected component, so the component certificates suffice. A component
not excluded by these tests is not thereby asserted to realize a source.

The exceptional maps have a different exact explanation:

$$
F_{(1)}\left(\frac{2n-1}{3}\right)=n,\quad
F_{(1,1)}\left(\frac{4n-5}{9}\right)=n,\quad
F_{(1,1,2)}\left(\frac{16n-19}{27}\right)=n.
$$

They are genuine predecessor formulas. On a hypothetical ordinary target
cycle all these intermediate predecessor steps are ordinary: integral odd
endpoints and the carry equation force the exact internal exponents.
Thus a target cycle containing such a point reaches a source cycle state.
Two cycles of the same deterministic map sharing a state are the same
primitive cycle. Such a component cannot supply a proper target.
The checker additionally verifies each retained fixed-chart loop is
literally the source exponent word rotated backwards h rows; there are
43 loops in the 16/27 exceptional component.

The mixed-chart affine identities are checked independently at n=0 and
n=1 for every one of the 5060 decoded edges, which verifies both
coefficients of each affine identity. Summing the changes in K,A on a
closed chart sequence cancels the h and s differences. The whole-cycle
conductor therefore remains unchanged. Local count changes do not
establish a changed-global-conductor construction.

For a control with large rational minimum, use U-block list (3,2)
repeated fifty times, followed by (4,2). Its clock is (612,970), its
primitive offset is greater than one and its rational minimum exceeds
40009. The 16/27 predecessor at each pair boundary is exactly the source
state three rows earlier. The target has the same full state set and
minimum; clearing the common offset does not change that fact. The
checker computes its exact carry and all rotated numerators, without
using a decimal approximation.

All classifications are finite grammars with complete single-tile tails.
They say nothing about all longer joint blocks, other charts, larger
source-conditioned shift intervals or operations valid only on selected
source values. No universal ordinary cycle selector follows.
