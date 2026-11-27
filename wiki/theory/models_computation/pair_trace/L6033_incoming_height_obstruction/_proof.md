---
name: theory/models_computation/pair_trace/L6033_incoming_height_obstruction/_proof
desc: "Bounded final donors can require high intermediate states; the exact unit-gain peak at the 1567 time-seven endpoint is 125252."
tags: []
sources: []
created: 2026-10-27T09:30:02Z
updated: 2026-10-27T09:30:02Z
---

# theory/models_computation/pair_trace/L6033_incoming_height_obstruction/_proof

***

Words are chronological. The formal letters are $F_0(x)=x/2$ and
$F_1(x)=(3x+1)/2$, and the word clock is
$A_w=3^{\#1w}/2^{|w|}$. A unit is an integer prime to 3.

For the explicit family, $n+1=5\,2^k$ and $m+1=15\,2^{k-2}$.
The all-ones identity gives the original intermediate $5\,3^k-1$ after
$k$ steps and the donor intermediate $5\,3^{k-1}-1$ after $k-2$ steps.
For even $k$, the former is divisible by four. The latter is even, and
after halving is odd. The two terminal maps $00$ and $01$ therefore
meet exactly. Both sources are $1$ or $2$ modulo 3 and $m<n$; the clock
ratio is $4/3$. All original prefix clocks are at least one for $k\geq4$.
The donor's all-ones segment increases and its final $01$ stays below
its peak $5\,3^{k-1}-1$. The ratio to $5\,2^k-1$ is unbounded.
This loses a legitimate witness under any fixed linear intermediate
cap but does not show that every head of this source needs that peak.

The sharp finite instance uses the following finite-graph reduction.
For a cap $H$, retain all positive integers prime to 3 at most $H$ and
all actual edges between them. Starting at the endpoint, reverse an
even edge to $2z$ or reverse an odd edge to $(2z-1)/3$ when it is an
integer unit. Every unit incoming head lies in this unit graph because
the unit set is forward invariant. A deterministic forward map gives
each ancestor one first-hit path to the endpoint. Any longer path
adds returns at the endpoint. A positive plus-map cycle has affine
form $x=Ax+B$ with $B>0$, hence $A<1$; deleting a return increases the
clock. A first-visit traversal therefore preserves the largest possible
clock from every source within the graph, without a word-length bound.

The executable `height_search.py`, retained as a helper under the
linked research evidence, constructs this graph using exact integer
edges and rational clocks. At $H=125251$ it exhausts 373 reachable
vertices and finds no strict gain (nor a smaller clock-one tie).
Every omitted edge is recorded as a boundary cut. At $H=125252$ it
finds source 1055 with a 73-letter, 48-odd head. This is a gain of
$3^{42}/2^{66}>1$ relative to the original clock. One more legal unit
inverse odd gives source 703, length 74, count 49 and gain
$3^{43}/2^{67}$. Both full paths are replayed literally, and the
higher-cap path has peak exactly 125252. Thus the lower cap excludes
every unit improving head and the upper cap supplies one, proving the
claimed optimum by a finite computation.

In particular $8\cdot1567=12536$ is insufficient for any such elementary
inverse path at this endpoint. A macro that omits its internal vertices
from its stored state space is a different cap convention.

For a partial reversed path with relative clock $\gamma$, the valid
physical inequality is $\gamma z\leq x_t/A_t$, so the current state
can be as large as $(x_t/A_t)/\gamma$. Bounded final source height does
not bound all intermediate states by the final donor pool.

The computation never uses positive-cycle attenuation on the minus map:
its control explicitly detects the gaining $5,7,10$ cycle of clock
$9/8$. The finite five-map search is retained only as a capped check;
no infinite control-map assertion is inferred.
