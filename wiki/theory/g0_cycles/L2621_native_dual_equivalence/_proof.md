---
name: theory/g0_cycles/L2621_native_dual_equivalence/_proof
desc: Native cycles are exactly the obstruction to a sharp capacity certificate below one third of the graph modulus.
tags: []
sources: []
created: 2026-10-28T04:46:39Z
updated: 2026-10-28T04:46:39Z
---

# theory/g0_cycles/L2621_native_dual_equivalence/_proof

***

Use the graph and dual of
[[theory/g0_cycles/L2614_literal_unit_profile_dual/_index|L2614]]
and the rational sharp weight of
[[theory/g0_cycles/L2617_summable_unit_weight/_index|L2617]].
Let $d$ be dyadic, $M=12d=3\cdot2^t$, and $L<4d$ a graph vertex.
Write $S=S_L$ for the strongly connected component of $L$ in the graph
induced by vertices at most $L$. An edge $h\to v$ has its least permitted
label $\ell$, satisfies $2^\ell v\equiv3h+1\pmod M$, and rises exactly
when $\ell=1$. Its weight is $w(h,v)=\ell-u(h)$.

Call a cycle **native** when every edge is the literal row
$2^\ell v=3h+1$. Put

$$
U(\beta,p)=\sum_{h\in S}
 \max\left(0,\max_{h\to v\text{ in }S}
 (1-\beta w(h,v)+p_h-p_v)\right),
$$

where a vertex with no outgoing edge has charge zero. The proposition is
that $S$ has no native cycle if and only if some rational $\beta\ge0,p$
has $U(\beta,p)<2$. When no native cycle exists, one can achieve $U=0$
with $\beta=48\max(1,|S|)/7$.

## Nonnegative carries

Since $h<4d$, one has $3h+1<M$. Thus

$$
Mk=2^\ell v-3h-1>-M.
$$

The numerator is a multiple of $M$, so $k\ge0$. L2617 therefore gives
sharp cost greater than $7/24$ on every simple nonnative cycle. A native
cycle has negative sharp cost: its exact logarithms telescope, and
$u(h)>\log_2(3+1/h)$ at every vertex. This uses the same integer at both
incidences and the literal positive unit.

## Dual in both directions

If $C$ is native, summing the selected edge inequalities in the definition
of $U$ cancels $p$ and gives

$$
U(\beta,p)\ge |C|-\beta\sum_C w\ge |C|\ge2.
$$

Distinct vertices ensure that their nonnegative charges are counted once.

Conversely suppose there is no native cycle. Put $n=\max(1,|S|)$,
$\varepsilon=7/(48n)$ and $w'=w-\varepsilon$. Each simple cycle has
positive $w'$-cost, since its length is at most $n$ and its $w$-cost
exceeds $7/24$. All closed walks have nonnegative cost by decomposition
into simple cycles. Add a new source with a zero edge to each vertex,
and let $\pi_h$ be shortest-path distances for $w'$. Removing closed
subwalks reduces the search to finitely many simple paths, so the
distances exist and are rational. This includes the acyclic case.

For every edge, $w'(h,v)+\pi_h-\pi_v\ge0$. Take
$\beta=1/\varepsilon$ and $p_h=-\beta\pi_h$. Then

$$
1-\beta w(h,v)+p_h-p_v
 =-\beta(w'(h,v)+\pi_h-\pi_v)\le0.
$$

All charges vanish. The construction is conditional on native absence;
shortest paths do not prove that absence uniformly in $d$.

## Relation to positive integer cycles

Every nontrivial positive ordinary odd cycle has distinct odd values at
least $7$ and none divisible by $3$. The values $3$ and $5$ reach $1$;
the value $1$ belongs only to the trivial odd cycle. Choose dyadic $d$
with $4d$ above the maximum. For a literal edge of exponent $e$,
$2^e v=3h+1<M$ and $v\ge7$, so $e\le t-2$. Every smaller label
$\ell<e$ makes $2^\ell v-3h-1$ have dyadic valuation exactly $\ell<t$,
and therefore fails the graph congruence. The edge's least label is $e$.
Exponent one rises; all larger exponents fall for $h>1$. The entire
ordinary cycle embeds in $S_L$ with its actual labels.

Consequently the assertion that every such restricted graph has a
$U<2$ certificate is equivalent to the absence of nontrivial positive
integer cycles. The eligible-size and sorted-label filters do not discard
an embedded cycle: $E<2K$, its sharp cost is negative, and
$2\le K\le2d-3\le4d-5$. This equivalence concerns the restricted
$L<4d$ supplier; it does not establish the full supplier of L2618 at
larger maxima, where negative carries may occur.

The finite result of L2614 through $d=2048$ directly covers native maxima
$L<8192$ by this embedding. Its graph modulus $24576$ is not an
unconditional maximum bound: beyond $4d$, eligibility additionally
requires $K\ge\lceil(L-4d+1)/2\rceil$.

## Controls and scope

Negative forcing changes the logarithm and the direction of coefficient
contraction; multiplier five changes both the graph residues and the
rise rule. Offset-five and offset-59 cycles satisfy different literal
rows. Dividing them by the offset loses the integer lattice. The trivial
cycle is outside $K\ge2$ and $h\ge7$. Thus no control is excluded by
the stated theorem. The universal equivalence is a diagnosis of the
remaining gap, not a solution or a strictly weaker keystone.
