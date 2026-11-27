---
name: research/basin_section_rigidity/guarded_repair
desc: Exact pair and guarded-index descent repairs, a useful inverse block, all four control basins, and the remaining unbounded valuation-crossing problem.
tags: []
sources: []
created: 2026-10-26T06:45:18Z
updated: 2026-10-26T06:45:18Z
---

# research/basin_section_rigidity/guarded_repair

***

## Pair descent

For $x\geq1$, a pair certificate is a finite common future of $x,x+1$,
or iterates whose unordered endpoints are $\{w,w+1\}$ with $w<x$.
If every pair has such a certificate, strong induction on $x$ makes every
adjacent pair co-orbital. Transitivity then connects every positive integer
to the cycle containing 1. Conversely convergence supplies meetings.
Universal pair descent is therefore equivalent to the whole target.

A local lower-pair event alone does not establish basin agreement. Under
$3x-1$, $6\to3\to4\to2\to1$, while $7\to10\to5\to7$.
The pair descends at time two to $(4,5)$, with different basins. Complete
orbit sets certify that $(4,5),(16,17)$ have no pair certificate in this
map, as do $(12,13),(16,17)$ in $5x+1$.

The plus pair at 27 does have an early certificate: the right orbit
$28\to14\to7\to11\to17\to26$ meets the unchanged left endpoint as a
lower adjacent pair. Its minimum certificate depth is 5, while ordinary
numerical descent of 27 first occurs at time 59. At 3 these depths are 1
and 4. The [[research/basin_section_rigidity/evidence/_index|exact fixtures]]
verify the minima without inferring a global ranking from finite examples.

For every horizon $H$, choose $x=2^k-1$ with $k>H$ and $k\geq3$.
For $0\leq t\leq H$,

$$T^t(x)=3^t2^{k-t}-1,\qquad T^t(x+1)=2^{k-t}.$$

Every later left endpoint exceeds all right endpoints; the initial left
endpoint exceeds every later right endpoint by more than one. The only
adjacency is the initial pair and it is not smaller. Thus no fixed
asynchronous horizon supplies all pair certificates. A coordinatewise
increasing one-step ranking also fails on the reachable pair $(1,7)$:
either individual shortcut update increases its moved coordinate.

## Faithful return-map formulation

For $g(n)=b(3n+2)$, the native return map and its complete inverse branches
are those of
[[theory/models_computation/L5053_guarded_descent_valuation_barrier/_index|L5053]].
Every positive shortcut orbit enters $2\pmod3$ in finite time: a point
$1\pmod3$ enters in one step, and a multiple of 3 can be halved until odd
and then enters. Restriction to $3n+2$ therefore bijects exact invariants
of the shortcut with invariants of $S$. In the inverse direction use first
entry into that residue class. The condition $b(1)=0$ becomes $g(0)=0$.

Every guarded undirected path reduces to forward steps followed by inverse
steps, hence to $S^i(n)=S^j(m)$. Universal existence of a path from each
$n>0$ to some $m<n$ is equivalent to all $S$ orbits reaching 0, by strong
induction. It remains equivalent to the target, not a weaker keystone.

The finite residue-ring commutator has a missing literal guard on integers:
$n\mapsto4n+2$ never lands at an input divisible by 4 for the branch
$n\mapsto3n/4$. The odd branch can change guards but supplies no independent
equation beyond the faithful return map.

## Inverse block and its exact tests

Write $P(y)=4y+2$, $U(y)=4y/3$ when $3\mid y$, and
$V(y)=(2y-1)/3$ when $y\equiv2\pmod3$. If $n\equiv6\pmod9$, the
two inverse steps $U,V$ end at $(8n-3)/9<n$. In particular they handle
$n=2^{6t+4}-1$ for every $t\geq0$, despite its increasing forward odd run
of length $6t+4$. Forward-only bounded-horizon obstructions do not rule
out this inverse repair.

At $n=6$ this certificate gives $b(20)=b(17)$, because
$17\to26\to13\to20$ under $3x+1$. This fails on all four controls:
under $3x-1$, 20 enters the 5 cycle and 17 lies in the 17 cycle; under
$5x+1$, 20 enters the 13 cycle and 17 lies in the 17 cycle. The precise
distinguishing hypothesis is the literal plus-map return equation.

For a longer block, let $k=v_3(n)$, $u=n/3^k$ and
$r=v_3(4^ku+1)$. Apply $U$ $k$ times and then $V$ $r$ times. Its endpoint is

$$w=\frac{2^r(4^ku+1)}{3^r}-1
=\alpha n+(2/3)^r-1,\qquad
\alpha=(4/3)^k(2/3)^r.$$

It descends exactly when $\alpha<1$, or
$r\log(3/2)>k\log(4/3)$. Sufficiency follows from the formula. If
$\alpha\geq1$, then $w>n-1$, or $w\geq n$ when $r=0$; integrality of
$w$ proves necessity. At 27 the block ends at 64 with $(k,r)=(3,0)$.
At 135 it ends at 213 with $(k,r)=(3,1)$, and at 1215 it ends at 2275.
Thus a valuation crossing alone does not supply descent.

A natural greedy switch also fails. For even $n$ take its forward step;
for odd $n$ compare the endpoint after its whole odd run and one even step
with the nonempty inverse block endpoint, choosing the smaller. At 3 the
candidates are 6 and 4, so the rule chooses 4; at 4 it returns to 3.
This creates an algorithmic cycle inside a known convergent component.
At 1215 both candidates exceed the start, namely 3462 and 2275.

## Exact barrier and next construction

L5053 proves that after $i\leq v_2(n+1)$ initial forward steps, a smaller
endpoint requires more than $v_3(n)+i$ inverse divisions by 3. Its CRT
family excludes smaller endpoints with **both** common-future depths at
most $H$, for every proposed fixed $H$. The barrier covers every inverse
word, not just the displayed block.

A possible continuation is a stateful sequence of forward excursions and
inverse blocks that controls these valuation-boundary crossings. The
explicit block is its tested first operation. The examples 135 and 1215
show that crossing the boundary or choosing the smaller immediate
macrostep does not guarantee decrease; the cycle $(3,4)$ requires a rule
remembering direction or forbidding cancellation. A well-founded rank or
another integer-specific bound for such a construction is open.

## Native controls are retained

For $3x-1$, under $\psi_-(n)=3n+1$, the first-return map is

$$S_-(n)=\begin{cases}
3n/2,&n\text{ even},\\
(n-1)/4,&n\equiv1\pmod4,\\
(3n-1)/4,&n\equiv3\pmod4.
\end{cases}$$

The return cycles $(2,3)$ and $(8,12,18,27,20,30,45,11)$ correspond to
the original 5 and 17 cycles. Their basin indicators vanish at 0.

For $5x+1$, under $\psi_5(n)=5n+3$, the return time is at most four and

$$S_5(n)=\begin{cases}
5n/2+1,&n\text{ even},\\
(5n+1)/4,&n\equiv3\pmod4,\\
(5n-1)/8,&n\equiv5\pmod8,\\
5(n-1)/16,&n\equiv1\pmod{16},\\
(n-9)/16,&n\equiv9\pmod{16}.
\end{cases}$$

The target cycles are $(2,6,16,41)$ and $(8,21,13)$, corresponding to 13
and 17. Their indicators vanish on the base cycle $(0,1)$. These formulas
follow by stopping at the first return to $3\pmod5$; even steps pass
through residues $3,4,2,1,3$, and an odd step returns immediately.
The [[theory/models_computation/L5053_guarded_descent_valuation_barrier/evidence/_index|guarded
evidence]] checks all these native cycles and interfaces exactly.
