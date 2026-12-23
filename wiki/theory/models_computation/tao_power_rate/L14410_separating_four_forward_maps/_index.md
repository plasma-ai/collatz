---
name: theory/models_computation/tao_power_rate/L14410_separating_four_forward_maps
desc: |
  One integer polynomial in the forward operator and its adjoint
  prescribes a finite diagonal for both signs and both clocks.
  This determines the reducing subspaces. Approximate intertwiners
  between clocks obey a sharp logarithmic bound on finite boxes.
  Connectivity remains open for the plus sign.
tags: []
sources:
  - "T. Mori, Application of Operator Theory for the Collatz Conjecture, arXiv:2411.08084v2, Corollary 4.1.3 and Theorem 4.2.7 (comparison)"
id: L14410
statement: |
  For rho in {1,2} and c in {1,-1} let F halve even inputs and
  send odd x to (3x+c)/rho. Each rule acts on its own copy of the
  positive integers. On complex l2 with counting measure put P e_x=e_(Fx)
  and use P also for the direct sum of the four operators.
  For every real X>=1 and every zero-one prescription on the four
  copies of 1<=x<=X, one noncommutative integer polynomial in P,P*
  with constant term allowed and word degree O(log(2X)) is diagonal
  on the full space, agrees with the prescription and takes values
  in {0,...,126} everywhere. The same polynomial works with arbitrary
  Hilbert spaces at the sites and a unitary from each site to its
  successor, giving those values times the identity on each site.
  For the unweighted matrices, arrays over any additive abelian group
  commuting entrywise with P and its transpose are exactly the
  diagonal arrays constant on each weak component. This holds on
  each copy and on the direct sum. The reducing subspaces of the
  unweighted P are exactly the closed spans of unions of components,
  and the closed span of words in P,P* applied to e_x is its
  component space. On each single copy irreducibility, every positive
  start reaching 1 and every commuting array as above being a
  constant diagonal are equivalent for any fixed nontrivial group.
  Let P_1,P_2 denote the ordinary and shortcut operators (rho=1,2),
  with either sign chosen separately, and B any bounded operator
  from the second space to the first. Put eta equal to the maximum
  of the norms of P_1 B-B P_2 and P_1* B-B P_2*. If Pi_X projects
  onto labels through X in the corresponding space, then
  max(norm(Pi_X B),norm(B Pi_X)) <= C log(2X) eta with absolute C.
  For the two unweighted plus copies at X=3 times 2^h, h>=1 integral,
  some B gives both restricted norms one and eta=1/h. Separating
  those two copies at that label by diagonal entries requires
  word degree greater than 2h.
  [map: ordinary and shortcut 3x+1 and 3x-1]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T02:58:05Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14410_separating_four_forward_maps

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14410_separating_four_forward_maps/_proof|_proof]]: Count first returns to branching sites to read the clock and
successive ternary digits. Pull the resulting diagonal back at
first exit from multiples of three. The doubling chain from
three gives sharpness of the degree and the norm bound.

***

**One polynomial in the forward operator and its adjoint can
select any subset of a finite box across both signs and clocks.**

## Statement

Use four disjoint copies of the positive integers. On the copy
indexed by $\rho\in\{1,2\}$ and $c\in\{1,-1\}$ set
$$
 F(2x)=x,\qquad F(x)=(3x+c)/\rho\quad(x\text{ odd}).
$$
The ordinary clock has $\rho=1$ and the shortcut clock has
$\rho=2$. Use counting measure on each copy and put
$Pe_x=e_{Fx}$ on the complex $\ell^2$ space. Write $P$ also
for the direct sum. A component is a connected component after
forgetting the directions of the edges $x\to Fx$.

**Finite interpolation.** For any real $X\ge1$ prescribe a zero
or one independently at each site $x\le X$ in each copy. There
is an integer linear combination of words in $P,P^*$, including
the empty word, of maximum length $O(\log(2X))$ with absolute
implied constant, whose value is diagonal with this prescription.
All diagonal entries on the full space lie in $\{0,\ldots,126\}$.
Evaluate the words on the infinite graph before restricting to
the box. The same polynomial works if each site carries a Hilbert
space and each edge carries a unitary onto the successor space.
The corresponding diagonal blocks are the same integers times
the identity.

**Exact commutation.** For the unweighted operator on any one
copy or on the sum, let $B$ be an array with entries in an
additive abelian group. The finite equations
$$
 B(x,Fy)=\sum_{Fv=x}B(v,y),\qquad
 B(Fx,y)=\sum_{Fw=y}B(x,w)                                      \tag{1}
$$
hold exactly for diagonal arrays whose diagonal is constant on
each component. In particular a simultaneous intertwiner of
the forward maps and their transposes between distinct copies
is zero.

For bounded complex operators the commutant of $P,P^*$ consists
of the bounded diagonals of this form. Every reducing subspace
is the closed span of a union of components and conversely.
For each $x$, words in $P,P^*$ applied to $e_x$ span a dense
subspace of its component space. On a single copy the following
are equivalent.

- Every positive integer reaches one.
- The only reducing subspaces are zero and the whole space.
- Every solution of (1) is a constant diagonal, for any fixed
  nontrivial additive abelian group.

**Two clocks.** Choose the signs separately. Let $P_1,P_2$ be
the ordinary and shortcut operators respectively. For a bounded
operator $B$ from the shortcut to the ordinary space put
$$
 \eta=\max\bigl(\|P_1B-BP_2\|,\ \|P_1^*B-BP_2^*\|\bigr).
$$
Let $\Pi_X$ project onto the sites through $X$ on the relevant
side. With an absolute constant $C$,
$$
 \max\bigl(\|\Pi_X B\|,\ \|B\Pi_X\|\bigr)
           \le C\log(2X)\,\eta .                               \tag{2}
$$
For the two plus copies at $X=3\cdot2^h$, $h\ge1$ integral,
one can have both norms on the left equal to one with
$\eta=1/h$. Every polynomial of word degree at most $2h$ has
equal diagonal entries at these two sites labeled $X$. Thus
both logarithmic orders are sharp.

## What it says

The polynomial uses the full forward map. Counting the first
returns to the set of sites with two predecessors distinguishes
the clocks. Repeating this count with residue restrictions reads
one more ternary digit. On multiples of three there is only one
predecessor at every depth. The time to leave those multiples
accounts for the logarithmic factor in (2).

## What it does not give

The construction does not decide whether two sites meet. For
the minus shortcut, $1$ is fixed and $5,7,10$ form another cycle.
The same interpolation holds there. Nor does (2) compare two
operators on the same clock. Commutation with $P$ alone would
allow $P$ itself, which is not diagonal.

## Comparison

For the ordinary plus map,
[[../library/mori_2025_collatz_operators/corollary_4_1_3|Corollary 4.1.3 in the arXiv v2 text]]
gives sufficiency of irreducibility for the single operator.
The equivalence in
[[../library/mori_2025_collatz_operators/theorem_4_2_7|Theorem 4.2.7]]
uses separate odd and even operators. The component description
above gives the converse for the single operator as well.

The positive shortcut commutant also follows by recovering
residue projections on that copy alone.
[[theory/models_computation/tao_power_rate/L14116_threshold_for_unlabeled_inverse_records/_proof|L14116, Section 5]]
recovers feasible labeled inverse words from unordered shortcut
trees.
[[theory/g0_cycles/L1131_finite_depth_cycle_quotient_obstruction/_proof|L1131]]
constructs four-step inverse branches away from multiples of
three, and
[[theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/_proof|L1130, Section 4]]
uses the doubling chain from three for approximate invariance.
[[theory/models_computation/tao_power_rate/L14211_singular_values_on_a_single_arrival_set/_index|L14211]]
compares singular values at one fixed clock. Its proof detects
multiples of three by a polynomial. Here a single polynomial
prescribes all four finite diagonals at once, and (2) controls
both one-sided restrictions of any approximate intertwiner
between clocks.

## Standing

Proved, tier 0, recorded by Plasma AI. The matrix argument and
the simultaneous interpolation and norm estimates come from
working notes. Separate Astra readers examined the matrix
equations, the polynomial construction and the two-clock
estimate independently of this writeup. Independence from
the original writers is unspecified. The card's author derived
the [proof](_proof.md) of all three assertions. No independent
verification record is filed.

**Dependency roles.** The proof uses finite inverse paths,
integer matrix identities and elementary Hilbert space arguments.
The cited results serve only for comparison.

## How to verify

Check the two rows of the inverse return table by reduction
modulo nine and parity. At depth two subtract the even
predecessor's contribution even when both branches return.
Check the separation of signed descendants and disjointness
of the first entrance dates. For (2) check contractivity at
each recursion and the bottom coefficient of the example.
No computational input is required.

## Roadmap

For the [[research/wall/foundations/no_affine_linearization_l66/leads/mori_reducing_subspaces/_index|reducing subspace question]]
on the plus rule, it remains to rule out a component disjoint
from the orbit of one.
