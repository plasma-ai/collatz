---
name: theory/g0_cycles/nonlinear_supported_generation/L9099_bounded_phase_winding_obstruction/_proof
desc: "Proof and exact scope of L9099."
tags: []
sources: []
created: 2026-10-28T09:28:51Z
updated: 2026-10-28T09:28:51Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9099_bounded_phase_winding_obstruction/_proof

***

Write $U_b=(1,1,3,1,1,b)$. Its first five exact odd rows imply
$n\equiv55\pmod {256}$ at every U-boundary: the fifth successor is
$(243n+331)/128$ and must be odd. Hence boundaries are at least 55,
and the six internal affine states show every source state is at least 47.
For a positive ordinary cyclic source with $r$ tiles and
$\delta=\sum(3-b)$, one has $K=6r$, $A=10r-\delta$ and

$$
3^K<2^A=\prod_i(3+1/n_i)\le(142/47)^K.
$$

The exact inequalities $142^5<2^8\,47^5$ and $3^{12}>2^{19}$
give $A<48r/5$ and $A>19r/2$. Equivalently,
$2r/5<\delta<r/2$. Positivity, offset 1 and the actual ordinary
minimum are essential; a rational or offset cycle is not covered.

The interval for shifts is obtained by requiring
$H_j(n)=(35n+j)/59$ to be positive and below every internal U-state
for **every real** $n\ge55$. The active inequalities at 55 are
$35\cdot55+j>0$ and $35\cdot55+j<59\cdot47$.
Evenness gives $-1924\le j\le846$. These are sufficient uniform
affine bounds. They are not the maximal range on each integer residue
class or on a source with a larger minimum. Removing multiples of 59
leaves 1362 vertices. The omitted zero-residue branch includes the
homogeneous gate and is not classified by this graph.

For a source word $w$, let $K=|w|$, $A=\sum w$ and
$C=C(w)$. Modulo 59 its boundary shift evolves by
$j'\equiv2^\delta j$. The target carry is

$$
c'=(35C+2^Aj'-3^Kj)/59.
$$

A carry has at most one positive exponent word with prescribed K,A.
Subtract $3^{K-1}$, require a positive even result, divide by its exact
power of 2, and repeat for K-1 subtractions. The final residual must be 1,
and the remaining exponent $A-\sum_{i<K-1}a_i$ must be positive.
This decoder follows directly from the carry identity and is both
necessary and sufficient.

For one tile, put $N_0=39235-729j$, so the carry is
$(N_0+2^Aj')/59$, $A=b+7$. Start $S=0,N=N_0$.
At each of the five prefix stages form $M=N-59\cdot3^{5-i}$
and $a=v_2(M)$, using $v_2(|M|)$ when M is negative.
Every M is nonzero modulo 3. If $A-S>a$, then the exact next valuation
is a and the recursion updates $N=M/2^a$, $S=S+a$; if
$A-S\le a$, it already bounds $A\le S+a$. A zero a terminates
the large-A branch with bound S. If all five positive valuations pass,
the final equation is

$$
2^{A-S}j'=59-N.
$$

The right side is nonzero, since the surviving N is nonzero modulo 59
when $j\not\equiv0$. Thus $A\le S+v_2(59-N)$. This final
bound also includes every earlier bounded branch, because S only
increases. Exhausting the 1362 input shifts gives maximum A=28.
Consequently b<=21 exhausts all one-tile possibilities, not a sampled
cutoff. Exact decoding leaves 1200 edges.

The complete two-tile panel has b,c in 1,...,6. For every j, enumerate
all j' in J in its prescribed residue and decode the displayed carry.
There are 1151465 candidate triples and 3084 accepted joint edges.
Together with the single-tile edges this is exactly 4284.

The
[[research/g0_cycles/nonlinear_supported_generation/residue_transfers/evidence/_index|retained checker]]
regenerates the full edge set, then computes a potential by initializing
P=0 and repeatedly relaxing $P(j')\leftarrow\max(P(j'),P(j)+\delta)$.
It reaches a fixed point with maximum 9. The checker explicitly verifies
the required inequality on **every regenerated edge**. It does not trust
a saved graph count or a cached success flag. A failure to reach a fixed
point would instead produce a positive-weight cycle and fail this claim.

Summing the verified inequalities on any closed walk gives total
$\delta\le0$. This contradicts the positive ordinary clock inequality.
Therefore no ordinary source can admit a decoded cyclic cover in this
specified graph. The result does not assert that every ordinary source
has such a cover; that missing coverage theorem is the unresolved step.
