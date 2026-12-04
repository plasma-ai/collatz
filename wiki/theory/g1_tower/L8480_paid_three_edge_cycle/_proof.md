---
name: theory/g1_tower/L8480_paid_three_edge_cycle/_proof
desc: A three-edge generalized cycle has exponent floor nine and mean loss greater than 29/2.
tags: []
sources: []
created: 2026-10-27T23:44:25Z
updated: 2026-10-27T23:44:25Z
---

# theory/g1_tower/L8480_paid_three_edge_cycle/_proof

***

Let
$$
M=1620098649937670934490690955731062372242842449810054248883357897258800052916100103832951678089180261990411814115.
$$
Direct integer arithmetic gives
$$
3^{33}M=1703\,2^{411}-2234576599,\qquad
2^{25}=3^9\,1703+34283.
$$
Define $C=2^{49}M-3^{264}$. It is positive and exceeds $2^{49}$.
The three equations in the statement therefore close at bank $1$.
The displayed $M$ is odd and prime to $3$. Each other bank and toll
is positive and prime to $6$, as direct reduction modulo $6$ checks.
The minimum of the six exponents is $9$.

Write $P=C\cdot2234576599\cdot34283$.
The strict margin is the following finite integer comparison:
$$
2^{198\cdot485-2900\cdot3}>P^{200}.
$$
Taking base-two logarithms gives $\mu>29/2$. The evidence evaluates
this comparison with integers and encloses $\log_2 P$ using directed
rounding, proving the narrower decimal interval as rational bounds.

The evidence also reconstructs the composite row
$(2^{485}-3^{306})m_0=S$ and checks the supplied banks edge by edge.
No statistical assumption enters this finite assertion.

## Scope and controls

A forward search that insists on the least positive toll modulo $2^K$
misses the first edge. Paying this large toll is useful in the full
cycle; its individual weight need not be positive. This is a finite
lower bound for a possible uniform constant, not an unbounded family.

A generalized cycle does not specify an actual orbit cycle. The
signed construction and natural $5x+1$ controls are explained in the
linked research argument. This finite witness alone neither separates
those maps nor uses the separately examined actual-orbit consumer.
