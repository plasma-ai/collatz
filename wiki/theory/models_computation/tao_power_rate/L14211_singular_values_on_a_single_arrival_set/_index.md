---
name: theory/models_computation/tao_power_rate/L14211_singular_values_on_a_single_arrival_set
desc: |
  Compress a matrix polynomial in the forward operator, its
  parity pieces and their adjoints to visitors to one target
  in a finite interval. Many singular values approach the
  larger full norm for the two signs. The loss in terms of
  the degree and the singular index has sharp order.
tags: []
sources:
  - "T. Mori, Application of Operator Theory for the Collatz Conjecture, arXiv:2411.08084v2, Sections 4.1 and 4.2 (comparison)"
id: L14211
statement: |
  Fix rho=1 or rho=2. On positive integers use F_c(2x)=x
  and F_c(x)=(3x+c)/rho for odd x, c=+1 or -1. On l2 of the
  positive integers with counting measure put P_c e_x=e_(F_c(x)).
  Evaluate the same polynomial at each sign, giving B_c.
  Allow arbitrary finite rectangular complex matrix
  coefficients. Use the identity, P_c, its
  restrictions to inputs of either parity (zero elsewhere)
  and adjoints, with word length at most k. For positive z
  prime to six and real X>z put m=log_2(X/z). Let D_c project
  onto x in [z 2^(m/4),z 2^(3m/4)] with F_c^j(x)=z for some
  integer j>=0. Compress B_c after evaluation by D_c amplified
  on output and input, writing the result as B'_c. Number
  singular values from one in decreasing order with zeros
  appended. There are absolute q_0,epsilon,C,delta>0 such
  that for all real q_0<=q<=3m/4 and integers 1<=k<=epsilon q,
  R=floor(2^(3m/4-q)) satisfies, for both c,
  s_R(B'_c)>=(1-C k^2/q^2) max_(b=+1,-1) norm(B_b).
  At z=1 for each such k>=29 there is a scalar polynomial
  in P and its adjoint of degree at most k with norm(B_c)=2
  and s_R(B'_c)<=2(1-delta k^2/q^2) for both signs.
  On any component of the undirected graph of F_c, the
  norm and essential norm of the restriction of each fixed
  polynomial equal the larger full norm for the two signs.
  The lower bound and component assertion use L13814 (1).
  [map: ordinary and shortcut 3x+1 and 3x-1, each clock separately]
status: proved
tier: 0
depends_on: [L13814]
created: 2026-12-22T23:06:59Z
updated: 2026-12-22T23:13:49Z
---

# theory/models_computation/tao_power_rate/L14211_singular_values_on_a_single_arrival_set

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14211_singular_values_on_a_single_arrival_set/_proof|_proof]]: Transfer strict arrivals to either sign. Localize the
polynomial on consecutive time layers and copy one inverse
tree into disjoint sets of visitors. A polynomial selecting
doubling chains gives the matching loss.

***

**A polynomial compressed to visitors to one target in a
finite interval can retain many singular values close to
the full operator norm for either sign.**

## Statement

Fix the ordinary clock $\rho=1$ or the shortcut clock $\rho=2$.
Use the same clock on both sides of every comparison. For
$c\in\{1,-1\}$ put
$$
 F_c(2x)=x,\qquad F_c(x)=(3x+c)/\rho\quad(x\ \mathrm{odd}).
$$
On $\mathcal H=\ell^2(\mathbb N_{>0})$ with counting measure
let $P_c e_x=e_{F_c(x)}$. Write $P_{c,d}$ for the operator
acting as $P_c$ on inputs of parity $d$ and zero on the other
inputs, $d=0,1$.

Form words $W_c$ in $P_c,P_{c,0},P_{c,1}$ and their adjoints,
including the empty word $I$. Take arbitrary $u,v\ge1$ and
complex $v$ by $u$ matrices $A_W$, the same for both signs.
Write
$$
 B_c=\sum_{|W|\le k}W_c\otimes A_W,\qquad
 M=\max_{b=\pm1}\|B_b\|.
$$
For a positive integer $z$ prime to six and real $X>z$ put
$m=\log_2(X/z)$. Let $D_c$ be the coordinate projection onto
$$
 \{x\in[z2^{m/4},z2^{3m/4}]\mid
               F_c^j(x)=z\ \text{for some integer }j\ge0\}.
$$
Evaluate the polynomial on the full space, then compress by
$$
 B'_c=(D_c\otimes I_v)B_c(D_c\otimes I_u).
$$
Write $s_1\ge s_2\ge\cdots$ for singular values with
multiplicity, extended by zeros.

There are absolute $q_0,\epsilon,C,\delta>0$ such that for
every real $q$ and integer $k$ with
$$
 q_0\le q\le 3m/4,\qquad 1\le k\le\epsilon q,\qquad
 R=\lfloor 2^{3m/4-q}\rfloor ,
$$
both signs satisfy
$$
      s_R(B'_c)\ge (1-Ck^2/q^2)M .                            \tag{1}
$$
At $z=1$, for each $k\ge29$ in this range there is a common
scalar polynomial of degree at most $k$ using only $P_c,P_c^*$
and constants for which both signs satisfy
$$
      \|B_c\|=2,\qquad s_R(B'_c)\le 2(1-\delta k^2/q^2).       \tag{2}
$$

For any fixed polynomial and any connected component $E$ of
the graph with undirected edges $\{x,F_c(x)\}$, let $B_{c,E}$
denote the restriction to $\ell^2(E)$ with the same input and
output multiplicities. Then
$$
 \|B_{c,E}\|_{\rm ess}=\|B_{c,E}\|=\|B_c\|=M .                  \tag{3}
$$
The essential norm is the distance to the compact operators.

## What it says

Taking $q=3m/4$ gives the operator norm at index one. Taking
$q=m/4$ gives the same order of error at index
$\lfloor 2^{m/2}\rfloor$. If $q=o(m)$ and $k=o(q)$, then
$2^{3m/4-o(m)}$ singular values each reach at least
$(1-o(1))M$. The estimates are uniform in the coefficient
matrices and their dimensions. The vectors exhibiting the
bound may depend on the polynomial.

## What it does not give

Equation (3) concerns whole components. For a nonperiodic
target $z$, the closed span of the visitors' basis vectors
contains $e_z$ and omits $P_c e_z$, so it cannot reduce
$P_c$. The minus
shortcut has both the fixed point $1$ and the cycle $5,7,10$.
The ordinary minus map inserts a halving after each odd
step and still has separate cycles. Norm equality thus
leaves connectivity and convergence open.

## Comparison

For the ordinary plus map,
[[../library/mori_2025_collatz_operators/theorem_4_2_7|Mori, Theorem 4.2.7]]
identifies irreducibility for the two parity pieces with
the Collatz conjecture.
The [[research/spine_potential/no_nontrivial_t_cycles_l526/leads/tight_groupoid_localization/_index|groupoid comparison]]
uses reflection to relate the signs on residue classes.
The quantitative point of (1) is to realize the large norm
many times inside a single finite set of positive visitors,
with the matching loss (2).

[[theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/_proof|L1130, Section 4]]
uses doubling chains for approximate invariance.
[[theory/models_computation/tao_power_rate/L14047_uniform_growth_of_inverse_levels/_proof|L14047]]
transfers inverse words between signed targets. L14134 counts
positive arrivals in growing classes under its stated
Subspace Theorem input. L14116 studies inverse
records at a sampled start and L14177 gives a spectral radius
on a Bergman quotient. The matrix of late visits in
`paper/parts/p01_one_random_start/component_spectrum.tex` uses
directed hit indicators between two starts.

## Standing

Proved, tier 0, recorded by Plasma AI. The result combines a
working argument on polynomial norms with a refinement allowing
the singular index to vary. An Astra reader independent of the
original writers and this card's author checked the signed
transfer, the full output supports and the matching example.
The card's author derived the
[[theory/models_computation/tao_power_rate/L14211_singular_values_on_a_single_arrival_set/_proof|proof]]
of (1) to (3) from the input below. No formal verification
is claimed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
supplies a uniform count of strict positive shortcut arrivals
at an auxiliary odd target in each prescribed ternary class,
with binary parameter zero. This estimate is taken at tier 0
without rederivation. It enters (1) and hence (3). The example
for (2) is elementary. Mori's theorem is for comparison only.

## How to verify

Check that the signed transfer preserves the interval at both
signs and keeps one bit after every inverse step. Check the
second moment of the sine window and the two margins around
its support. In (2) count all sites on long chains before
bounding the singular values from the shorter ones. No finite
search is needed.

## Roadmap

The estimates and component equality hold on the stated input.
For the [[research/wall/foundations/no_affine_linearization_l66/leads/mori_reducing_subspaces/_index|reducing subspace question]],
it remains to force all positive starts into one component for
the plus map.
