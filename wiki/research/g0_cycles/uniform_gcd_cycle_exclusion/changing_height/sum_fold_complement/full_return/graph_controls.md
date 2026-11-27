---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/graph_controls
desc: "Exact finite difference graphs with arbitrary normal delays and mixed-gain closed walks whose positive rational sums are unbounded."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/graph_controls

***

At height $H$ and reduced denominator $d$, a vertex $V$ has the normal
successor $(3V-d)/2^\alpha$, where $\alpha=\nu_2(3V-d)$. If
$\alpha>H$, the negative of that successor is also allowed, as a
reversal. Start from every odd seed $0<3V<d$. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/evidence/_index|exact graph evidence]]
rebuilds the graphs below from those seeds and checks closure.

These controls have $H=1$ with $d=5$ or $31$, so they fail
$d\mid2^H-1$. They refute graph-only implications; they do not
refute a result whose premise includes the forcing-one height arithmetic.
All arguments and checks are author-recorded.

## Normal delays and a valid ceiling

For $d=5$ the whole graph is

$$1\longrightarrow-1\quad(\alpha=1),\qquad
-1\longrightarrow-1\text{ or }1\quad(\alpha=3).$$

The second choice is a reversal. Consequently the words from one
reversal output to the next include

$$ (1,\underbrace{3,\ldots,3}_{j+1}),\qquad j\ge0.$$

There are infinitely many run words on a two-vertex graph with only one
eligible vertex. A single eligible vertex is not the same hypothesis as
a single run type. A macro representation must retain the unbounded delay.

This graph does admit the exact envelope
$P_1=5/7$, $P_{-1}=11/7$ for the sum maps $(3z+1)/2^\alpha$.
Substitution checks every inequality in
[[theory/g0_cycles/L2016_finite_graph_affine_ceiling/_index|the affine ceiling criterion]].
Thus normal delays alone do not prevent a ceiling; cycle gains decide that
question.

## A fixed finite graph with unbounded positive sum lifts

For $H=1,d=31$, the reachable graph has 45 vertices. The normal loop $A$
is

$$95,127,175,247,355,517,95,$$

with letters $(1,1,1,1,1,4)$ and gain $g=729/512>1$.
Its vertices are reachable along
$7,-5,-23,-25,-53,-95,79,103,139,193,137,95$.
Only the step from $-95$ to $79$ is reversed, with exponent two.

At the same base, an odd loop $Q$ is the following. A star marks a
reversal on the outgoing edge; the parenthesized number is its exponent.

$$
\begin{aligned}
95&\ (1),\ 127\ (1),\ 175\ (1),\ 247\ (1),\ 355\ (1),\\
517&\ (4)^*,\ -95\ (2),\ -79\ (2),\ -67\ (3)^*,\\
29&\ (3),\ 7\ (1),\ -5\ (1),\ -23\ (2),\ -25\ (1),\\
-53&\ (1),\ -95\ (2)^*,\ 79\ (1),\ 103\ (1),\\
139&\ (1),\ 193\ (2),\ 137\ (2),\ 95.
\end{aligned}
$$

It has length 21, total 34 and three reversals, with gain
$\nu=3^{21}/2^{34}<1$. Let $w_0=95/31$ and let $z_Q>0$ be its
sum fixed point. The affine sum map of $A$ has fixed point $-w_0$:
its difference map has fixed point $w_0$ and the opposite forcing sign.

For $A^mQ^n$, with $n$ odd and $\mu=g^m\nu^n<1$, the positive
sum fixed point is

$$
z_0=\frac{(\mu-\nu^n)w_0+(1-\nu^n)z_Q}{1-\mu}.
$$

There exist positive $m,n$, $n$ odd, with $\mu<1$ approaching one.
Indeed $-\log\nu/\log g$ is irrational: a rational relation would
force both coefficients of $\log2,\log3$ to vanish, whereas their
coefficient determinant is 15. The odd subsequence of multiples of an
irrational number is dense modulo one. Taking
$m=\lfloor n(-\log\nu/\log g)\rfloor$ along such a subsequence
gives the assertion, with $n\to\infty$.

Therefore $z_0\to\infty$. For large enough $z_0>z_Q$, the $A$ block
starts increase and the $Q$ block starts decrease to $z_0$, so each is
at least $z_0$. The finitely many interior affine maps have positive
slopes. All sum phases, and hence all inverse source phases, tend to
infinity while the difference vertices stay in this one finite graph.

The exact retained sample $m=139,n=99$ has $t=2913$, $a=4617$ and
$r=297$. Its full length-5826 exponent word is primitive; all inverse
phases are checked. Its base sum lies between 9458 and 9459, every source
phase exceeds 1311, the difference denominator is 31, and the actual
sum denominator has 4602 bits. The sample is a positive rational source,
not an ordinary integer one. Multiplying its forcing by 31 makes the
difference ordinary but does not supply the sum conductor.

The family shows that finite graph structure and arbitrarily large
positive source phases do not supply a uniform sum ceiling. A ceiling
specific to the residual would have to use the missing height arithmetic
and full ordinary sum integrality, or some other structure not present in
this graph-only assertion.
