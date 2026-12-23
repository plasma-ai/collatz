---
name: theory/models_computation/tao_power_rate/L14371_five_and_six_equal_date_tests
desc: |
  With the odd branch fixed and even inputs decreasing, the
  partition by sixth images determines the components up to
  relabeling, preserving periods and escape. All five earlier
  partitions together allow a positive part of the basin of one
  to escape under a change at logarithmically many even inputs.
tags: []
sources: []
id: L14371
statement: |
  Use T(2x)=x and T(2x+1)=3x+2 on positive integers. Let F
  agree at odd inputs and satisfy F(x)<x at even inputs.
  Test j means F^j a=F^j b iff T^j a=T^j b for all a,b.
  Test 6 alone implies T^6 F(y)=T^7 y on U={y:192 does not
  divide y}. Both maps preserve U and every path enters it.
  For a,b in U and i,j>=6, F^i a=F^j b iff T^i a=T^j b.
  Components under meeting at arbitrary dates thus correspond
  by their intersections with U, preserving least eventual
  periods and escape. If only O(log(2X)) inputs through X
  change, corresponding components differ at O(log(2X)^2)
  such inputs. With test 5 and the first six departure parities
  also agreeing everywhere, F=T on U.
  Conversely for every cutoff V and integer D>=1 there is
  such a rule F=sigma T with sigma an involution, passing
  tests 1 to 5 and failing 6. Only O(log(2X)) inputs through X
  change, all above V. F(x)=T(x) mod 6^D, F(x)/T(x) tends
  to one and both parent counts by parity agree at every site.
  The cycles are identical. Only the ordinary basin changes,
  splitting into the retained basin and one escaping component,
  both of positive natural density. For every nonnegative
  vector f, exponent s>0 and integers m>=1, 1<=j<=5,
  sum_y ((F^j)_*f)(y)^(1+s)/L_m(y)^s agrees for the two
  rules, where L_m(y) counts 0<=i<m with T^i y=y.
  For h(x)=1/x the signed row F_*h-T_*h is absolutely
  summable and sums to zero on each F-component. Its absolute
  sum can be arbitrarily small relative to the new component
  density. [map: shortcut T and modified positive maps]
status: proved
tier: 0
depends_on: [L13814, L13817, L13902, L14132]
created: 2026-12-23T00:39:01Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14371_five_and_six_equal_date_tests

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14371_five_and_six_equal_date_tests/_proof|_proof]]: Cover unit targets by five-step preimages with an odd parent.
At four steps exchange whole triples over the missing residue.
Choose the successive heights by strict arrivals on opposite
sides of a prescribed value to cancel the reciprocal error.

***

**If all odd steps are fixed and even inputs decrease, agreement
on which pairs coincide after six steps determines the components
up to relabeling. Agreement through five steps still allows a
positive fraction of the starts reaching one to escape.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on the positive integers. Let
$F$ map the positive integers to themselves with $F(x)=T(x)$
on odd inputs and $F(x)<x$ on even ones. Test $j$ is the
condition
$$
       F^j a=F^j b\quad\Longleftrightarrow\quad T^j a=T^j b
                         \qquad(a,b\ge1).
$$
Components are classes of starts whose forward orbits meet,
allowing unequal dates. Escape means tending to infinity.

**Six steps.** Assume test 6 alone. Put $U=\{y:192\nmid y\}$.
Both maps preserve $U$ and every path enters $U$. Then
$$
 \begin{aligned}
 T^6(Fy)&=T^7y &&(y\in U),\\
 F^ia=F^jb&\quad\Longleftrightarrow\quad T^ia=T^jb
                             &&(a,b\in U,\ i,j\ge6).
 \end{aligned}                                                 \tag{1}
$$
The two component partitions restrict to the same partition
of $U$. Matching components by that restriction gives a
bijection preserving escape and least eventual period. With
$O(\ln(2X))$ changes of rule through each $X$, the symmetric
difference in each matched pair has size $O(\ln^2(2X))$
through $X$, so the densities agree. If in addition to test 6
one has test 5 and the first six departure parities agree at
every start, then $Fy=Ty$ for $y\in U$. A departure parity is
the parity of the input to the step.

**Five steps.** For every integer cutoff $V\ge1$ and integer
$D\ge1$ there is an involution $\sigma$ such that $F=\sigma\circ T$
satisfies the branch conditions above, passes tests 1 through 5
and fails test 6. The rule has all the following properties.

* Only $O(\ln(2X))$ inputs through $X$ change, all above $V$.
  For all $x$, $Fx\equiv Tx\bmod 6^D$, and $Fx/Tx\to1$
  as $x\to\infty$. The first $D$ departure bits agree everywhere.
  Every site keeps its numbers of odd and even parents.
* The cycles, including their edges, agree. The basin of one
  splits into two components, the basin of one and a single
  escaping component $C_*$. Both have positive natural density.
  All other original components are unchanged.

Write $G_*f(y)=\sum_{Gx=y}f(x)$ and
$L_m(y)=\sum_{0\le i<m}[T^iy=y]$, the same for $F$.
For any nonnegative $f$, $s>0$, $m\ge1$ and $1\le j\le5$,
with $j,m$ integral, one has equality of nonnegative sums
$$
 \sum_y\frac{((F^j)_*f)(y)^{1+s}}{L_m(y)^s}
   =\sum_y\frac{((T^j)_*f)(y)^{1+s}}{L_m(y)^s}.                \tag{2}
$$
In particular the functions $R_j(s)$ of L13902 agree at
those five dates, including their extensions to zero.

With $h(x)=1/x$ the difference $F_*h-T_*h$ is absolutely
summable and has sum zero in every $F$-component. For any
$\epsilon>0$ the construction can ensure
$\|F_*h-T_*h\|_1<\epsilon\,d(C_*)$, where $d$ denotes
natural density.

## What it says

A fifth inverse step reaches an output of the odd branch
from every target prime to three. At four inverse steps the
missing targets are precisely $7\bmod9$. Each has three
fourth preimages. Permuting entire triples at these targets
changes only the placement of singleton outputs.

## What it does not give

The proof of (1) leaves the component labels outside $U$
undetermined. The example supplies no escape
for $T$. Equation (2) compares the same input vector under
both rules. It gives no such comparison at arbitrary later
dates. The signed cancellation is for $h$ alone.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14086_exact_windows_for_preserving_mergers/_index|L14086]]
preserves pair tests over a growing range while creating
escape. Its chain changes odd steps.
[[theory/models_computation/tao_power_rate/L14088_full_entropy_for_changed_cycles/_index|L14088]]
allows both branches to change and counts new cycles.
Here the odd branch is prescribed and the old cycles survive.

**The search behind this comparison.** The search on 2026-12-23
covered the ledger, theory and research pages and library
cards for “equal-date meet”, “sixth images”, “odd branch
fixed”, $F^j x=F^j y$, the comparisons of $F^5,T^5$ and
$F^6,T^6$, L14086, L14088 and L13902. The comparison is
confined to the corpus. There was no literature search.

## Standing

Proved at tier 0, recorded by Plasma AI. The argument comes
from working notes on permutations of outputs. Two Astra
readers independent of the original writer and of the card
author checked the inverse fibers, selection of the chain,
split and six-step implication. The [proof](_proof.md)
derives these conclusions and the scalar identities from
the stated inputs. The cited estimates are used at tier 0
without rederiving their proofs. No independent verification
record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
provides strict arrivals on either side of each prescribed height.
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817]]
gives the limiting first-site law used for the new densities.
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
bounds the densities of two ordinary predecessor sets
that enter different components under $F$.
[[theory/models_computation/tao_power_rate/L13902_powers_of_endpoint_weights/_index|L13902]]
provides the ordinary component densities and gives the
extension of the functions $R_j$ to zero. The proof of
(1) is elementary.

## How to verify

Check the missing fourth preimages modulo nine. In the
[proof](_proof.md), trace both directions of every exchange
before the two final odd returns to one. Check the choice
on each side of the prescribed height and the sign of each
term in the component sum.

## Roadmap

The threshold concerns rules with a fixed odd branch.
The argument gives no descent estimate for the original map.
Independent verification remains open.
