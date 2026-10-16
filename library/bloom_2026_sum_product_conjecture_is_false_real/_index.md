---
name: bloom_2026_sum_product_conjecture_is_false_real
title: "Bloom–Sawin–Schildkraut–Zhelezov (2026): The sum-product conjecture is false for real numbers"
desc: |
  Arbitrarily large finite sets of reals with max(|A+A|, |AA|) at most
  |A|^(2-c): a box of units times an additive box in a totally real field of
  degree about log |A|, a high-dimensional Balog-Wooley example; open in
  bounded degree. Context for the sum-product route to short sums over <2>
  modulo 2^A - 3^K; not consumed.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-04T09:21:15Z
updated: 2026-10-15T23:40:39Z
---

# Bloom–Sawin–Schildkraut–Zhelezov (2026): The sum-product conjecture is false for real numbers

[[_index|..]]

[[bloom_2026_sum_product_conjecture_is_false_real/bloom_2026_sum_product_conjecture_is_false_real.pdf|bloom_2026_sum_product_conjecture_is_false_real.pdf]]: ...

***

Thomas F Bloom, Will Sawin, Carl Schildkraut, Dmitrii Zhelezov, The sum-product
conjecture is false for real numbers. arXiv:2605.28781 (2026). The held PDF is
arXiv:2605.28781v1 (27 May 2026).

Local text: a Markdown reading copy sits beside the PDF. Source:
<https://arxiv.org/abs/2605.28781v1>. The arXiv record
(https://arxiv.org/abs/2605.28781, read 2026-10-02) names the Creative Commons
Attribution 4.0 license.

**Claim-review scope.** Claims checked against the complete local Markdown for
Theorems 1.1, 1.2, and 1.4, Corollary 1.3, the construction and number-field
inputs named below, and the stated variants in Section 7. This card records
statement and construction-outline checking, not proof verification. The
integer problem remains open.

## Main results

Theorem 1.1 (Section 1) gives an absolute constant $c>0$ and arbitrarily large
finite $A\subset\mathbb{R}$ with

$$
\max(|A+A|,|AA|)\leq |A|^{2-c},
$$

contradicting the real sum-product conjecture (1.1). Section 5, especially its
final parameter choice, sketches explicit constants yielding
$c\geq 0.00000087$.

The engine is Theorem 1.2 (Section 1), proved from Lemma 4.1 in Section 4. There
is an absolute $C>0$ and there are infinitely many degrees $d$, with totally
real fields $K/\mathbb{Q}$ of degree $d$, such that for every $X\geq 1$ some
$A\subset\mathcal{O}_K$ satisfies

$$
X^d\leq |A|\leq (CX)^d,\qquad
|A+A|\leq C^d|A|,\qquad
|AA|\leq 2^{-d}|A|^2.
$$

An arbitrary real embedding of $K$ preserves all sums, products, and
cardinalities. Taking $X=C^{1/\epsilon}$ gives Corollary 1.3 (Section 1): for
every $\epsilon\in(0,1)$ there are arbitrarily large $A\subset\mathbb{R}$ with

$$
|A+A|\leq |A|^{1+\epsilon}
\quad\text{and}\quad
|AA|\leq |A|^{2-c\epsilon}.
$$

Theorem 1.4 (Section 1.1, proved via Lemma 4.2 in Section 4) also disproves the
many-sums-and-products conjecture over the reals: for each fixed $k\geq 3$ there
are arbitrarily large real $A$ with

$$
\max(|kA|,|A^{(k)}|)
\leq |A|^{C\log k/\log\log k},
$$

far below the conjectured $|A|^{k-\epsilon}$ scale. Its second assertion gives,
for each fixed $\epsilon\in(0,1)$, arbitrarily large $A$, each satisfying
$\max(|kA|,|A^{(k)}|)\leq |A|^{C^{1/\epsilon}+\epsilon\log k}$ simultaneously
for every $k\geq 3$.

## The $GP$ construction and its inputs

Sections 2 and 4 replace the one-dimensional Balog--Wooley product $GP$ by two
high-dimensional boxes in $\mathcal{O}_K$. In the notation of Sections 3.1 and
3.2, Lemma 4.1 takes

$$
G=B^{\times}(Y)
=\{u\in\mathcal{O}_K^{\times}:
\left|\log|\sigma_i(u)|\right|\leq Y\ \forall i\},
\qquad
P=X+B^+(\epsilon X),
\qquad A=GP.
$$

Here $P$ is an additive Minkowski-lattice box centered at the rational integer
$X$, so every real conjugate of $p\in P$ lies in
$[X-\epsilon X,X+\epsilon X]$. The set $G$ is a box in the rank-$(d-1)$
logarithmic unit lattice. Lemma 3.4 supplies absolute separation of distinct
units; choosing $\epsilon$ small makes the representation $up$ unique, so
$|A|=|G||P|$.

The quantitative inputs are exact and field-uniform:

- Lemma 3.3 counts the additive box using covolume
  $\Delta_K^{1/2}$, giving
  $X^d\Delta_K^{-1/2}\leq |B^+(X)|\leq(2X+1)^d$.
- Lemma 3.5 counts the unit-lattice box using covolume
  $\sqrt dR_K$, giving
  $Y^{d-1}d^{-1/2}R_K^{-1}\leq|B^{\times}(Y)|
  \leq10(5Y+1)^{d-1}$.
- Lemma 3.1 gives $R_K\leq\Delta_K$. Martinet's bounded-root-discriminant
  theorem, Theorem 3.2, supplies infinitely many $d$ and totally real $K$ with
  $\Delta_K\leq C^d$. Thus both the additive and multiplicative lattice
  covolumes cost only exponentially in $d$.

The product estimate uses $AA\subset GGPP$: $GG\subset B^{\times}(2Y)$ has
small relative size, while $|PP|\leq|P|^2$. The sum estimate uses
$G\subset B^+(e^Y)$, hence $A+A\subset B^+(4Xe^Y)$. Lemma 4.1 packages these
as

$$
|AA|\leq c^{-d}Y^{1-d}\Delta_K^2|A|^2,
\qquad
|A+A|\leq(e^Y/c)^d\Delta_K^{1/2}|A|.
$$

After choosing a sufficiently large absolute $Y$ and then fixing $X$, the set
size is exponential in $d$. Consequently the arbitrarily large examples require
$d\to\infty$, with $d\asymp\log|A|$, exactly as stated in the abstract and
Section 1.

## Why this does not reach the integers

The integer case of (1.1) concerns finite sets of integers. Its rational
formulation is equivalent: clearing a common denominator scales a rational
sumset by one nonzero constant and its product set by another, preserving both
cardinalities.

The paper instead embeds each growing-degree field $K$ into $\mathbb{R}$. That
field embedding preserves the exact additive and multiplicative incidences
responsible for the two small image sets. A degree-$d>1$ number field has no
field embedding into $\mathbb{Q}$, and merely mapping or approximating its
elements by rationals need not preserve those incidences. Moreover, the degrees
grow like $\log|A|$, so the construction cannot be placed in one fixed
bounded-degree number field and then simply embedded into the integer/rational
setting. The authors therefore note that (1.1) may still be true in number
fields of bounded degree, in particular in the original setting of
$\mathbb{Z}$.

## Other variants and applications

Section 7.1 gives $p$-adic analogues using Lemma 7.1, which supplies
bounded-root-discriminant totally real fields in which the chosen prime splits
completely. Section 7.2 reduces such sets modulo a split prime: Theorem 7.2 gives
constants $c>0$ and $f<1$ such that, for every $\delta\in(0,1)$ and all
sufficiently large primes $p$, some $A\subset\mathbb{F}_p$ has
$p^{f\delta}<|A|<p^\delta$ and
$\max(|A+A|,|AA|)\leq|A|^{2-c}$; Theorem 1.7 is the simplified introductory
form.

Section 7.3 uses curves and line bundles in place of number fields. Theorem 7.7
gives arbitrarily large $A\subset\mathbb{F}_p((t))$ with exponent
$2-c/\log p$, yielding Theorem 1.8 for $\mathbb{F}_q((t))$ when $q$ is a power
of $p$. Theorem 7.8 sharpens the parameters for square $q$; the displayed
example $q=1024$ gives exponent $1.906$ for both sumsets and product sets.

Theorems 1.5 and 1.6, proved as Theorems 6.2 and 6.3, use the same unit-lattice
construction to give new lower bounds for solutions of linear equations in
multiplicative groups and for the many-variable unit equation.

## Bears on

**Bears on.** Context only, not a consumed result.
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/ladder_slicing_two_base_repulsion/_index|The two-base repulsion sketch-map on the bounded-depth horn]]
names short exponential sums over $\langle2\rangle$ modulo $2^A-3^K$, a
subgroup that contains $3^K$, as the one place the sum-product circle could
beat its generic threshold, and the small-subgroup energy lane of
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/_index|L526's order-carrier omission route]]
asks for a count of vanishing words modulo $D=|2^E-3^r|$ through the additive
energy of $\langle2\rangle$ modulo $D$. This paper marks a limit of the
sum-product input such routes would draw on. Its sets are a box of units
times an additive box, the high-dimensional form of the $GP$ example of
[[balog_wooley_2015_low_energy_decomposition_theorem/_index|Balog–Wooley]],
and they defeat (1.1) over $\mathbb{R}$ only in fields whose degree grows like
$\log|A|$; the authors leave (1.1) open in bounded degree, the setting of
[[bourgain_chang_2009_sum_product_theorems_algebraic_number_fields/_index|Bourgain–Chang (2009)]],
whose few-products-many-sums theorems hold with constants depending on the
degree. Theorem 1.5 gives groups $\Gamma\le\mathbb{R}^\times$ of rank at most
$d$ with at least $(Ck)^{kd}$ positive solutions of $x_1+\cdots+x_k=1$, which
the authors read as showing that the dependence on $d$ in the upper bound of
[[evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/_index|Evertse–Schlickewei–Schmidt]],
the input of Bourgain–Chang's Proposition 10, is best possible. The integers,
and the rank-two group generated by $2$ and $3$, lie outside the
construction's reach; the paper bounds no exponential sum and says nothing
about a multiplicative subgroup modulo a composite $D$. No lead or claim
consumes it, and no verdict changes.
