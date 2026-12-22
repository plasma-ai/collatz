---
name: theory/models_computation/tao_power_rate/L13909_reciprocal_cost_of_a_first_entry_tree/_proof
desc: |
  Select one extra predecessor per nonleaf. A path can
  visit another selected predecessor only along an edge
  that at least doubles its descendant leaf count.
tags: []
sources: []
created: 2026-12-16T07:51:27Z
updated: 2026-12-16T07:51:27Z
---

# theory/models_computation/tao_power_rate/L13909_reciprocal_cost_of_a_first_entry_tree/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L13909_reciprocal_cost_of_a_first_entry_tree/_index|the statement]].
For odd $p$ write
$\mathcal A_p$ for the odd starts $x$ reaching $p$ at some time $r$
with $T^i x>2^{(r-i)/128}p$ for all $0\le i<r$.
Use $\eta,b_p$ of L13814 (1) and put
$$
 b_*=\inf_{p\ {\rm odd},\ 3\nmid p} b_p>0,\qquad
 c=\eta/2,\qquad C=2^{11}/b_*.
$$
The only counting input is
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]] (1).

## Selecting predecessors

Paths agree after meeting and cannot repeat before first entry.
Thus distinct sites, with the outgoing edge at $y$ omitted,
form a tree directed toward $y$. A child of $v$ is a displayed
site mapping to $v$ along a tree edge. A leaf has no child.
The tree consisting of $y$ alone has zero cost and needs no $Z$.
This is the only possibility when $3\mid y$.

At every nonleaf $v$ choose a preferred child with the most
leaves below it, counting a leaf as one. The site $v$ is prime
to three since it is an odd successor. Choose
$$
 p_v=(2^g v-1)/3,\qquad 1\le g\le10,\quad 3\nmid p_v,
$$
outside $Y$ and different from the preferred child. Indeed
five exponents give integers. At most two of those give
multiples of three since $4$ has order three modulo nine.
Injectivity excludes at most one predecessor in $Y$, leaving
a choice after the preferred child is excluded. We have
$Sp_v=v$ and $p_v<2^{10}v/3$. Thus the $p_v$ are distinct.
A chosen predecessor may be a displayed child.

Every odd start visiting $p_v$ belongs to $A_y$. It could
not have entered $Y$ earlier by forward invariance, and the
next return takes it to $v$ on the tree. Each nonpreferred
edge toward the root at least doubles the number of leaves
below the current site, since the preferred sibling accounts
for at least as many leaves as the departing child. Other
edges never decrease this count.

In particular $\mathcal A_{p_v}\subseteq A_y$, since a shortcut
visit from an odd start to an odd site is an odd return or the
initial site. The first selected predecessor a start
visits may lie outside the tree. Every later one is a nonpreferred child on the
remaining path to $y$. No selected predecessor can occur
after entry. Consequently, pointwise,
$$
 \sum_{v\ {\rm nonleaf}}{\bf1}_{\mathcal A_{p_v}}
          \le (1+\lfloor\log_2 L\rfloor){\bf1}_{A_y}.          \tag{3}
$$

## Counting in one class

By L13814 (1) at $d=e=0$ the density of $\mathcal A_{p_v}$
among all positive integers is $b_{p_v}/p_v\ge b_*/p_v$.
Sum (3) through $X$, divide by $X$ and take a lower limit.
The sum on the left is finite and has a limit.
For (2) restrict (3) to the given class and multiply the counts
by $A/X$. Since $X/p_v>3X/(2^{10}Z)$, for $X/Z$ sufficiently
large we have $\log_2(X/p_v)\ge\tfrac12\log_2(X/Z)$.
L13814 (1) gives $2(b_{p_v}+o(1))/p_v\ge b_*/p_v$
uniformly, before summing over $v$.

Each nonroot site occurs once as a child. Children of $v$ use
distinct gaps $g\ge1$ and have size at least $2^{g-1}v/3$.
Thus
$$
 W(U)\le\sum_{v\ {\rm nonleaf}}\frac6v
       \le 2^{11}\sum_{v\ {\rm nonleaf}}\frac1{p_v}.
$$
Combining with (3) proves both bounds.

## Sharpness

Take $Y=\{1\}$ and the paths to one from all odd $x\le X$
that reach one. The fixed set of strict arrivals at one
congruent to $3\bmod6$ has counting function
$(b_1/3+o(1))X$ by L13814 (1). Each such start through $X$
is a leaf, since an odd successor cannot be divisible by three.
Partial summation gives a contribution from these leaves of
$(b_1/3+o(1))\ln X$. Every leaf is a selected start, so
$L\le X$ and $L\gg X$. This proves the claimed order without
assuming convergence of all starts.

## Localization for one path

Write $z_j=S^j x$ with $z_l=y$. Multiplying
$2^{v_2(3z_j+1)}z_{j+1}=3z_j+1$ over $0\le j<l$
and applying (1) with $L=1$ gives
$$
 0\le\ln(B/x)=\sum_{j<l}\ln(1+1/(3z_j))
                       \le W(U)/3\le Ca_y/3.
$$
At fixed $y,l,H$ the starts lie in $[B\exp(-Ca_y/3),B]$.
Each class modulo $A$ therefore contains at most
$1+CBa_y/(3A)$ such starts. For (2) the same conclusions
hold with $D_y(X;b,A)$ for paths meeting its height and digit
conditions at the same $X,b,d,e$. The clocks do not determine
the start. Both $227\to341\to1$ and $213\to5\to1$ first enter
$Y=\{1\}$ with $(l,H)=(2,11)$.

## Comparison

L13709 (c2) uses off-orbit predecessors to count arrivals
along one path. L13791, proof §4, uses disjoint arrivals
off a cycle. L13812, proof §1, marks overlaps between
predecessors of several targets. Here one can group $p_v$
by the number of nonpreferred edges from $v$ to the root.
If $p_v$ reaches a different $p_w$, that number drops,
since the edge from $p_w$ to $w$ is nonpreferred.
Thus L13812 (2) also applies separately to each group
for ternary classes under its own size hypothesis, with clocks
running to the selected predecessors. L13905 chooses a preferred parent
by incoming mass to bound competing arrivals with specified
clocks. Choosing by descendant leaf count here gives the
sharp logarithmic bound for the distinct nonroot sites of
a finite tree against the first-entry mass at its own root.
