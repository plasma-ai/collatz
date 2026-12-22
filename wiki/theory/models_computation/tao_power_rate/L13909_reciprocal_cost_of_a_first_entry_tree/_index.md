---
name: theory/models_computation/tao_power_rate/L13909_reciprocal_cost_of_a_first_entry_tree
desc: |
  The sum of the reciprocals of the nonroot sites of
  a first-entry tree is at most a constant times the
  entry density times one plus the logarithm of the
  leaf count. The logarithmic order is sharp.
tags: []
sources: []
id: L13909
statement: |
  Use the positive shortcut T(2u)=u, T(2u+1)=3u+2
  and its odd return S. On positive odds take Y with
  S(Y) contained in Y and S injective on Y. Fix y in Y.
  Let A_y be the odd starts first entering Y at y,
  including y, and a_y their lower density among all
  positive integers. For a nonempty finite union U of
  paths stopped at this first entry at y, with L leaves,
  sum_(v in U, v!=y) 1/v << (1+log L) a_y, each site
  counted once. The logarithm is needed even for the
  leaves alone at Y={1}. For largest nonleaf Z and X/Z
  sufficiently large, replace a_y by A/X times the
  count in A_y through X in any odd class modulo
  A=2^(d+1)3^e, with integers 0<=d,e<=c log_2(X/Z).
  For one such path from x to y in l odd returns and
  H shortcut steps, 0<=ln(2^H y/(3^l x)) << a_y.
  All constants and the positive c are absolute.
  [map: shortcut T and odd returns S]
status: proved
tier: 0
depends_on: [L13814]
created: 2026-12-16T07:51:27Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L13909_reciprocal_cost_of_a_first_entry_tree

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13909_reciprocal_cost_of_a_first_entry_tree/_proof|_proof]]: Select one extra predecessor per nonleaf. A path can
visit another selected predecessor only along an edge
that at least doubles its descendant leaf count.

***

**A first-entry tree with many branches costs at most
a logarithmic factor over the estimate for one path.**

Use the positive shortcut $T(2u)=u$, $T(2u+1)=3u+2$.
Let $S$ take a positive odd $x$ to the odd part of $3x+1$.
Let $Y$ be a set of positive odds with $S(Y)\subseteq Y$ and
$S$ injective on $Y$. For $y\in Y$ let $A_y$ consist of odd
starts first entering $Y$ at $y$,
including $y$ itself, and let $a_y$ be its lower density among
all positive integers. Let $U$ be a nonempty finite union of
odd-return paths from members of $A_y$, each stopped at its first
entry at the same $y$. With $L$ leaves, one has
$$
 W(U)=\sum_{v\in U\setminus\{y\}}1/v
      \le C(1+\lfloor\log_2 L\rfloor)a_y.                       \tag{1}
$$
The logarithmic order is sharp even for the leaves alone at
$Y=\{1\}$. For $Z$ the largest nonleaf and $X/Z$ sufficiently
large, one can replace $a_y$ by
$$
 D_y(X;b,A)=\frac A X\#\{x\in A_y:x\le X,\ x\equiv b\bmod A\},
 \qquad A=2^{d+1}3^e,                                         \tag{2}
$$
for every odd $b$ and integers $0\le d,e\le c\log_2(X/Z)$.
For a first-entry path from $x$ to $y$ with $l$ odd returns
in $H$ shortcut steps,
$B=2^Hy/3^l$ satisfies $0\le\ln(B/x)\le Ca_y/3$.
The constants $c,C>0$ and the threshold are absolute.

A leaf has no predecessor in the displayed tree. The root
alone has zero cost. The finite bound uses the largest
nonleaf, so a leaf may exceed the cutoff $X$. The estimate
does not require the first-entry set to have a density limit.

## Roadmap

The tree bound is proved without assuming existence of the
first-entry density.
