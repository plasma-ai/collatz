---
name: theory/models_computation/tao_power_rate/L14212_recovering_finite_classes_in_one_octave
desc: |
  The mean and a common range of dyadic differences retain
  nearly the full squared norm of every signed combination of
  normalized component indicators on one finite shortcut graph.
  The number of anchors can grow exponentially. The estimate
  leaves open whether a fixed anchor meets a smaller one.
tags: []
sources: []
id: L14212
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers. For integers
  L>=1 and h>=128(L+1) take the union of the first h edges
  from each start below 2^(L+3), with all reached vertices.
  Let C(n) be the weak component of n. Use uniform probability
  and real L^2 on the integers in [2^L,2^(L+1)). Let P_b average
  on successive aligned blocks of 2^b integers, 0<=b<=L.
  Let q be the largest continued fraction convergent denominator
  of log_2(3/2) at most L^(1/4), K=floor((log_2 q)/4), B=L-K.
  Put delta=1-H_2(127/(128 log_2 3)) for binary entropy H_2.
  As L tends to infinity take integers 1<=R<2^(L+3) with
  g=log_2(2^(delta L) L^(3/2)/R) tending to infinity, and
  integers 0<=A<=B with A=o(g). Set Q=P_L+P_A-P_B,
  e=sqrt((1+A)/g)+2^(-g/2), c=2^K(q/sqrt(L)+2^K/q).
  Let r_x count distinct classes C(1),...,C(x). Sum over the
  r_R classes through R, once each. For every such class C
  the mass p_C=Pr(n in C) is at least an absolute positive
  constant times 1/R for all large L.
  Put u_C=1_C/sqrt(p_C), f_x=u_(C(x)). Uniformly in h and
  all real coefficients, for F=sum_C a_C u_C the loss
  sum_C a_C^2-||QF||_2^2 lies between 0 and epsilon sum_C a_C^2
  with epsilon=O(e+c)=o(1). The trace loss r_R-sum_C ||Q u_C||_2^2
  is O(r_R e+c). For R=o(sqrt(L)), A=floor(sqrt(L)/R) it is
  O(R sqrt((1+A)/L)+c)=o(1). For each 1<=x<=R the Gram matrix
  of Q f_1,...,Q f_x has rank r_x and all positive eigenvalues
  at least 1-epsilon. The squared distance d(x) of Q f_x
  from the span of earlier columns is zero for a repeated
  class and in [1-epsilon,1] otherwise. For fixed x>1 take
  R=x, A=floor(sqrt(L)/x), h=128(L+1). Every positive start
  reaches one iff liminf_(L->infinity) d(x)<1 for each such x.
  Changing only T(5) to 5 gives d(3) tending to one with
  these choices.
  [map: positive shortcut T and the indicated change at 5]
status: proved
tier: 0
depends_on: [L13734, L13744, L13814]
created: 2026-12-22T23:06:00Z
updated: 2026-12-22T23:11:35Z
---

# theory/models_computation/tao_power_rate/L14212_recovering_finite_classes_in_one_octave

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14212_recovering_finite_classes_in_one_octave/_proof|_proof]]: Count arrivals at the first tilted minimum in a set of
binary classes. Use meetings of shifted pairs for the
fine scales and rotate the whole component label for the
coarse scales. Restore repeated columns by class sums.

***

**One set of dyadic averages recovers the number of represented
components, even for a growing list of starting integers.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. For integers
$L\ge1$ and $h\ge128(L+1)$ form one graph from all the edges
$$
              T^j n\longrightarrow T^{j+1}n
       \qquad(1\le n<2^{L+3},\ 0\le j<h).
$$
Keep every reached vertex, even above the starting range.
Let $C(n)$ denote the component after forgetting directions.
Call $1,\ldots,R$ the anchors, with $1\le R<2^{L+3}$.
For $1\le x\le R$ put $r_x=\#\{C(1),\ldots,C(x)\}$.
Sums over $C$ count the $r_R$ distinct represented classes once.

Take uniform probability on the integers of $[2^L,2^{L+1})$
and use its real $L^2$ norm. For each integer $0\le b\le L$
partition the octave from the left into blocks of $2^b$ integers.
Let $P_b$ average within blocks. Thus $P_0=I$ and $P_L$ takes
the mean. Let $q$ be the largest convergent denominator of
$\log_2(3/2)$ at most $L^{1/4}$. Put
$$
 K=\lfloor(\log_2 q)/4\rfloor,\qquad B=L-K,\qquad
 \delta=1-H_2\left(\frac{127}{128\log_2 3}\right)
$$
with $H_2(u)=-u\log_2 u-(1-u)\log_2(1-u)$.
As $L\to\infty$ take $R$ and an integer $0\le A\le B$ with
$$
 g=\log_2(2^{\delta L}L^{3/2}/R)\longrightarrow\infty,
                       \qquad A=o(g).
$$
Keep the mean and the differences at the same widths for all
anchors. Their sum is the orthogonal projection $Q=P_L+P_A-P_B$,
so
$$
 \|QF\|_2^2=|\mathbb E F|^2+
        \sum_{A\le b<B}\|(P_b-P_{b+1})F\|_2^2.                  \tag{1}
$$

Uniformly in $h$, for all sufficiently large $L$ each represented
class has $p_C=\Pr(n\in C)\gg1/R$. Write
$$
 u_C=\frac{1_C}{\sqrt{p_C}},\qquad f_x=u_{C(x)},\qquad
 e=\sqrt{\frac{1+A}{g}}+2^{-g/2},\qquad
 c=2^K\left(\frac q{\sqrt L}+\frac{2^K}q\right).
$$
There is $\varepsilon\ll e+c=o(1)$ such that for all real $a_C$,
$$
 (1-\varepsilon)\sum_C a_C^2
 \le\left\|Q\sum_C a_C u_C\right\|_2^2
 \le\sum_C a_C^2.                                                \tag{2}
$$
The trace loss on distinct classes satisfies
$$
 D=r_R-\sum_C\|Q u_C\|_2^2\ll r_R e+c.                            \tag{3}
$$
For $R=o(\sqrt L)$ and $A=\lfloor\sqrt L/R\rfloor$ we also have
$$
                 D\ll R\sqrt{(1+A)/L}+c=o(1).                  \tag{4}
$$
All implied constants are absolute.

For $1\le x\le R$ form the Gram matrix $G_x$ of $Qf_1,\ldots,Qf_x$,
including duplicates. Its rank is $r_x$ and each positive
eigenvalue is at least $1-\varepsilon$. Put
$$
 d(x)=\inf_{b_1,\ldots,b_{x-1}\in\mathbb R}
          \left\|Q\left(f_x-\sum_{y<x}b_y f_y\right)\right\|_2^2.
$$
If some $y<x$ belongs to $C(x)$ then $d(x)=0$. Otherwise
$1-\varepsilon\le d(x)\le1$.

For each fixed $x>1$ write $d_L(x)$ for this residual with
$R=x$, $A=\lfloor\sqrt L/x\rfloor$ and $h=128(L+1)$. Then
$$
 \text{every positive start reaches one}
 \quad\Longleftrightarrow\quad
 \liminf_{L\to\infty}d_L(x)<1\quad\text{for every fixed }x>1.     \tag{5}
$$
Changing only $T(5)$ to $5$ in the construction gives
$d_L(3)\to1$.

## What it says

The same coefficients must fit the mean and every retained
difference in (1). There is no sign or size restriction.
One can use the unnormalized indicators throughout the fit
and divide the squared residual by $p_{C(x)}$, since each
earlier normalization can be absorbed into its coefficient.
The order at zero of $\det(zI+G_x)$ is $x-r_x$. It increases
by one precisely when $x$ has an earlier representative.
Such a connection gives a genuine forward meeting, possibly
at different dates.

## What it does not give

The graph can split a component of the full map. Computing
the columns already uses finite connectivity. The estimate
leaves open whether every $x>1$ has a smaller representative
in some such graph. In (5) a saving that tends to zero would
leave the required strict inequality open.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14136_joint_mark_law_after_binary_erasure/_index|L14136]]
gives a block variance profile for fixed marks under the
finite-place Subspace Theorem.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives tightness of the first tilted minimum. Together these
allow a qualitative comparison for fixed anchors, by restricting
to finitely many likely minima and waiting for their connections
to the anchors to appear.
[[theory/g2_divergence/L14055_rare_heads_and_neighbor_energies/_proof|L14055, Conditioning on a short binary prefix]]
uses a rare mark on one of two neighbors.
[[theory/models_computation/tao_power_rate/L14159_rate_of_first_entrance_into_a_finite_set/_index|L14159]]
bounds absolute errors for the first entry law. Here we control
all signed combinations relative to their squared norm on a
single finite graph, uniformly as the anchor range grows.

## Standing

Proved, tier 0, recorded by Plasma AI. The finite graph
comparison and the extension to growing anchors come from
working arguments on dyadic averages. A separate Astra reader
checked both arguments, including the rank factor in (3).
The [[theory/models_computation/tao_power_rate/L14212_recovering_finite_classes_in_one_octave/_proof|proof]]
derives the conditional class estimate, the bounds at both
ends of (1) and the recovery statements. It takes the following
tier 0 inputs at their stated scope. No formal verification
is claimed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/_index|L13734, proof of (d2)]]
supplies the walk estimate for the head count at tilt $1/128$.
Section 2 of the proof applies it also to heads divisible by three.
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744 (b1)]]
bounds failure of equal-time, equal-count meetings for shifted
starts over full binary periods.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1), (2)]]
gives strict arrival counts in binary classes and a reciprocal
bound for targets close to the cutoff.

## How to verify

Check that each sampled path up to the tilted minimum lies in
the graph.
In conditioning on low digits, sum the zero residue over initial
halvings and charge discarded heads once per set of residues.
At the coarse end average the class disagreements over blocks
before estimating the trace. Finally check the class sums of
coefficients when duplicates return.

## Roadmap

The recovery bounds hold on the stated inputs. The strict upper
bound on the right of (5) remains open for the positive shortcut
map. The example at five shows why the early meetings alone
cannot give it.
