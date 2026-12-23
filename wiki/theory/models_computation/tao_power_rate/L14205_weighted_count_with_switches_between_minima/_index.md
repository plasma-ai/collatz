---
name: theory/models_computation/tao_power_rate/L14205_weighted_count_with_switches_between_minima
desc: |
  Count possible starts of projected lists by the total decrease
  of the shortcut label at changes of minimizer. The upper bound
  has exponent below 4/5 for total decrease sublinear in the gain.
  On a long interval of distinct minima, a small maximum requires
  linear total decrease.
tags: []
sources: []
id: L14205
statement: |
  Put K={2^j v: j>=0 integral, v positive odd, j+(v-1)/2 even},
  R(x)=3x-1, L_d=(4^floor(d/2)-1)/3. Use lists in K with integer
  labels. A direct step from x to y adds d in {1,2,4} to the label
  and satisfies 2^d y=3x+L_d. A switch subtracts an integer s>=1
  and sends x to 3*2^s x-b for an integer 1<=b<2^s. Each contiguous
  direct subword of length 1 to 11 from x of cost sum h must minimize
  2^(-h) R(x) among paths in K of its length to its endpoint
  using the direct equation with costs in {1,...,6}, each path
  scored with its own start and total cost.
  (1) For integer H>=1 choose any subset of K in [1,2^H] and
  one such list per chosen z starting there and stopping at the
  first net label gain >=H. If A(z) sums the switch sizes, then
  sum_z 2^(-20 A(z)) <= (5/2) a^(-H-3), where a=11487/20000
  and gamma=-log_2 a<4/5.
  (2) On positive odds put g(x)=v_2(3x+1), Sx=(3x+1)/2^g(x).
  In a component missing one choose a doubly infinite S-path r_i
  of units coprime to six, periodic if there is a cycle. Set t_0=0
  and t_(i+1)=t_i+g(r_i). At each integer i minimize 2^h R(z)/3^i
  over z in K with S^k(2z-1)=r_(i+k) for some k>=0, where
  h=t_(i+k)-sum_(j=0)^(k-1) g(S^j(2z-1)). Keep all periodic lifts.
  The unique choices (z_i,h_i) obey the list rules and reach every
  positive net gain threshold from each level. Along any sequence
  of intervals of N consecutive choices with distinct coordinates,
  N tending to infinity, write M_N=max z_i and A_N=sum max(0,h_i-h_(i+1))
  over internal transitions only. For fixed real 1<=c<1/gamma,
  M_N<=N^c throughout implies
  liminf A_N/N >= log_2(3)(1-gamma c)/(20(2c-1)).
  Without a size assumption, A_N=o(N) implies M_N/N^(5/4) tends
  to infinity. [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L13828, L13829, L13850]
created: 2026-12-22T23:06:41Z
updated: 2026-12-22T23:09:24Z
---

# theory/models_computation/tao_power_rate/L14205_weighted_count_with_switches_between_minima

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14205_weighted_count_with_switches_between_minima/_proof|_proof]]: Compare each short direct word with two inverse choices per
step. The resulting weights leave room for all the switches.
Stop at a prescribed net gain and count how often the resulting
intervals can charge one switch.

[[theory/models_computation/tao_power_rate/L14205_weighted_count_with_switches_between_minima/evidence/_index|evidence/]]: Check the inverse comparisons through length eleven and the
weights of all direct edges and switches. The direct automaton
has 1,030 states and 2,422 edges.

***

**With total switch size $o(H)$, at most $2^{\gamma H+o(H)}$
starting coordinates through $2^H$ admit a list gaining $H$
or more, for an explicit $\gamma<4/5$.**

## Statement

Use positive integers and write
$$
 K=\{2^j v:j\ge0,\ v\text{ odd},\ j+(v-1)/2\text{ even}\},
 \qquad R(x)=3x-1,\qquad L_d=(4^{\lfloor d/2\rfloor}-1)/3.
$$
Here $j$ is integral. A list consists of coordinates in $K$ with
integer labels. It has two kinds of transitions.

- A direct step adds $d\in\{1,2,4\}$ to the label and takes $x$
  to $y$ by $2^d y=3x+L_d$.
- A switch $(-s,b)$ subtracts $s$ from the label and takes $x$
  to $3\cdot2^s x-b$, with $s,b$ integers, $s\ge1$, $1\le b<2^s$.

Test every consecutive direct subword of length $1\le k\le11$.
If it starts at $x$ and has total cost $h$ (the sum of its steps' costs),
require that $2^{-h}R(x)$ be minimal among all paths in $K$ of
length $k$ to its endpoint using the direct equation with costs
$d\in\{1,\ldots,6\}$. Use each competitor's own start and total
cost. A list passing all these tests is admissible.

**Finite count.** Fix an integer $H\ge1$. Choose any distinct
starts $z\in K\cap[1,2^H]$ and one admissible list from each
ending at the first net gain of at least $H$ from its initial
label. Let $A(z)$ be the sum of $s$ over its switches. Put
$a=11487/20000$, $\gamma=-\log_2 a<4/5$ and $\theta=\log_2 3$.
Then
$$
                \sum_z 2^{-20A(z)}\le\frac52 a^{-H-3}.         \tag{1}
$$

**Application to minima.** Use $T(2x)=x$, $T(2x+1)=3x+2$.
On positive odds put $g(x)=v_2(3x+1)$,
$Sx=(3x+1)/2^{g(x)}$ and $H_k(x)=\sum_{j=0}^{k-1}g(S^j x)$.
A component consists of sites whose paths meet, possibly at
different times. In any component missing one, choose a path
of units $r_i$ coprime to six with $Sr_i=r_{i+1}$, $i\in\mathbb Z$.
Use the periodic path if there is a cycle. Put $t_0=0$ and
$t_{i+1}=t_i+g(r_i)$.

An odd site $w$ has level $i$ if $S^k w=r_{i+k}$ for some
$k\ge0$. Its shortcut label there is $h=t_{i+k}-H_k(w)$.
Continuing the meeting leaves the label unchanged. On a cycle
keep all lifts by the odd period and its shortcut duration.
Give $z\in K$ the labels of $2z-1$. At level $i$ minimize the
projected phase $2^hR(z)/3^i$ over these coordinates. Write $z_i$
for the unique choice and $h_i$ for its label. The choices form
an admissible list reaching every positive net gain threshold
from each level.

Consider any sequence of intervals $I$ of $N$ consecutive levels
with pairwise distinct $z_i$ in each interval, as $N\to\infty$.
Write
$$
 M_N=\max_{i\in I}z_i,\qquad
 A_N=\sum_{i,i+1\in I}\max(0,h_i-h_{i+1}).
$$
For fixed real $1\le c<1/\gamma$, if $M_N\le N^c$ throughout,
then
$$
            \liminf\frac{A_N}{N}
              \ge\frac{\theta(1-\gamma c)}{20(2c-1)}.          \tag{2}
$$
Without a size assumption, $A_N=o(N)$ implies
$M_N/N^{5/4}\to\infty$.

## What it says

If $A(z)\le B$ for each list, (1) bounds the number of starts
by $(5/2)a^{-H-3}2^{20B}$. The lists can have different lengths,
endpoints and numbers of switches. For $B=o(H)$ this gives at
most $2^{\gamma H+o(H)}$ starts. On an interval of minima, (2)
counts each switch by its full downward movement.

## What it does not give

The bound loses its saving for large switch costs. It does not
improve an unrestricted count of permanent winners. A switch
can move the choice off the actual forward path. The bound on
$M_N$ concerns the selected coordinates, and neither an escape
nor a second cycle is excluded.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13830_product_on_one_ternary_period/_proof|The common-depth argument of L13830]]
already counts permanent unit winners without a switch restriction.
Every finite set of them lies among the winners in one ternary
period at a sufficiently large common depth. For depth at least
$l$ the proof gives $O(2^{39l/40})$ in intervals of length $2^l$.
Equation `endpoint_count` in
`paper/parts/p04_backward_tree/profile_endpoints.tex`
also gives $3(63/32)^l$ on half-open intervals of that length.
Here (1) needs only local comparisons and gives the smaller
exponent for small total switch cost. On projected minima the
corresponding unit is either $3z-1$ or $(3z-1)/2$ by (7) of
the proof, so the size scales differ by bounded factors.
The interval consequence uses the local count on many different
portions of one list.

**The search behind "new".** On 2026-12-22 the ledger, theory,
research and library were searched for permanent maximizers,
adjacent inverse maxima, adjacent minima, negative label movement,
switch cost, $11487/20000$ and $119822100708035$. The comparison
concerns this corpus. No literature search or priority claim is made.

## Standing

Proved at tier 0, recorded by Plasma AI. The argument combines
Plasma AI's work on the odd quotient and forbidden direct words
with its extension to weighted lists allowing arbitrary switches.
A separate reader (Astra), independent of the original argument
and the card author, checked the working proof, including the
interval estimate, and recomputed the exclusions and weights.
The card author derived the comparisons, count and application
from the inputs below and reran the certificate. No formal proof
or independent verification record is filed.

**Dependency roles.** The finite count uses only the local rules
and the integer certificate. For the application,
[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_index|L13828]]
supplies the levels, strict phase increase and unique attainment
on units.
[[theory/models_computation/tao_power_rate/L13829_shortcut_records_of_optimal_sources/_index|L13829]]
gives unbounded forward records of their shortcut labels.
[[theory/models_computation/tao_power_rate/L13850_a_square_root_of_the_odd_lift/_index|L13850 (1),(2)]]
gives the partition into lifts and their duration difference at
equal odd depth. These arguments were read and used at tier 0.
The ternary precision estimate of L13850 is unnecessary.

## How to verify

Check the [[theory/models_computation/tao_power_rate/L14205_weighted_count_with_switches_between_minima/_proof|proof]]
at the inverse recurrence (4), the ratio in (6), the level
shift in (7) and the count of starts charging one switch.
From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14205_weighted_count_with_switches_between_minima/evidence/main.py
~~~

The [[theory/models_computation/tao_power_rate/L14205_weighted_count_with_switches_between_minima/evidence/_index|certificate]]
rebuilds the forbidden words and checks the rational bounds.
The projection and the passage to arbitrary list lengths use
the paper proof.

## Roadmap

The weighted count and interval estimate are proved. To infer
a peak on the original forward path one still needs to control
switches and relate the selected sites to that path.
