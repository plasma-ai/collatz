---
name: research/g0_cycles/higher_support_literal_descent/source_filters/barriers
desc: "Exact limits of same-cell inference, rational class minima and downward rounding; none supplies a uniform ordinary-source obstruction."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:52:42Z
---

# research/g0_cycles/higher_support_literal_descent/source_filters/barriers

The [[research/g0_cycles/higher_support_literal_descent/source_filters/_index|descent sketch]]
requires one positive ordinary source and a smaller literal return.
The following failures distinguish that open input from stronger
rational-domain or restricted-construction assertions. They are
author-recorded; their finite witnesses and searches have
[[research/g0_cycles/higher_support_literal_descent/source_filters/evidence/_index|retained exact evidence]].

## Formal same-turn intertwining has a precise scope

Suppose a cyclic factorization $u_0\cdots u_{n-1}$ has formal
affine identities $F_{t_i}h_i=h_{i+1}F_{u_i}$, where every h
has nonzero slope and the state h returns after one source turn.
Comparing slopes gives

$$
\frac{\alpha_{i+1}}{\alpha_i}
=3^{k(t_i)-k(u_i)}2^{a(u_i)-a(t_i)}.
$$

The product is one, so uniqueness of the prime factors 2 and 3
forces equal total odd length and exponent sum. This proves a
same-total restriction for that formal state system only.

If the affine state closes after j source turns, the same product
instead gives totals $(jK,jA)$. The factorization
$2^{jA}-3^{jK}=(2^A-3^K)C_j$ does not force the target word
to be repeated. New determinant factors can cancel in the target
numerator while integrality is inherited from dyadic coefficients.

An explicit counterexample to that stronger algebraic inference is

$$
u=(1,1,2,4),\qquad v=(1,1,1,1,2,5,1,4).
$$

The source has determinant 175 and phases
$(73,197,383,331)/175$. The target has determinant
$58975=175\cdot337$, phases
$(7,23,47,83,137,109,11,29)/25$, and primitive period eight,
twice the source period. Put
$h_0(x)=63x-26$, $h_1(x)=1008x-415$. Exact composition gives

$$
F_{1111}h_0=h_1F_u,\qquad F_{2514}h_1=h_0F_u.
$$

The affine maps have integer coefficients. Both incident equations,
the two-turn state return and every literal target valuation hold.
The new factor 337 cancels. This is a positive rational
counterexample to the algebraic prohibition; it does not exhibit
a nontrivial ordinary $3x+1$ source.

More generally, a literally closed target whose phases are in
$\mathbb Z[1/6]$ is automatically ordinary, since every closed
$3x+1$ word denominator is coprime to six. This holds regardless
of which other primes divide its determinant. An S-unit condition
on the new determinant is not necessary for that inheritance.
Locality at the primes of the old determinant alone is a weaker
condition and cannot be confused with the dyadic or 2,3 ring.

## Rational conductor-class minima constrain domains

For odd q, let $\mathcal C_q$ consist of nontrivial positive
primitive rational cycles whose conductor divides q, excluding
the fixed word 2. Scaling by q identifies these with nontrivial
positive cycles of the offset-q map. Since all values lie in
$q^{-1}\mathbb Z$, every nonempty class has a least element in
the fixed primitive-period/maximum rank.

A partial operation that always retains conductor, stays positive
and nontrivial, and strictly lowers this rank cannot contain a
class-minimal word in its domain. Its image would be a smaller
member of the same class. This is an exact domain obstruction.
It does not prove that a construction conditioned on q=1 fails,
or that all successful constructions must be fixed grammar identities.

The eleven retained examples are certified by integer cutoffs,
without floating-point logarithms. For a prospective period k set
$a_k=\lceil k\log_2 3\rceil$, computed by the bit length of
$3^k$. If the least positive offset-q phase is x, then

$$
2^{a_k}\le2^A=\prod_i(3+q/x_i)\le(3+q/x)^k.
$$

Choose the least integer cutoff B with
$(3B+q)^k<2^{a_k}B^k$. Every period-k cycle has minimum below B.
Binary search for B uses integer powers and a checked upper bound.
Enumerating odd minima below the maximum cutoff for $k\le K$
and following at most K literal odd steps therefore finds every
cycle capable of beating a supplied period-K word. It permits
all conductors dividing q. The retained inputs and exact maxima are:

| q | Word | Maximum |
| --- | --- | --- |
| 59 | 121213 | 559/59 |
| 233 | 12121222 | 4201/233 |
| 2617 | 121221222 | 21209/2617 |
| 499 | 1121221213 | 23507/499 |
| 7727 | 11221212213 | 108559/7727 |
| 1753 | 113121221213 | 16661/1753 |
| 79 | 11211212411213 | 1823/79 |
| 45641 | 11212212212213 | 573673/45641 |
| 186793 | 121212212212122 | 8799305/186793 |
| 14753 | 1112122211311322 | 366685/14753 |
| 14303 | 11212122131122113 | 3618751/14303 |

Every listed phase is at least three. Thus a positive rational
floor by itself does not distinguish an ordinary source from
these minimum examples. The table is a finite list of exact
minimal instances, not an exhaustive classification of conductors.
The machine-readable word arrays in `evidence/assets/class_minima.json`
specify the inputs without single-digit notation ambiguity.

A count modeled by density $1/G$ can suggest that unconditioned
searches are sparse. It does not prove nonvanishing or vanishing
on the event $G=D$, and does not show that identity grammars and
blind congruence sampling exhaust source-conditioned operations.
No such classification is used in the current sketch.

## Residue-cut dictionaries: an exhausted finite scope

Cut an actual source at all occurrences of one residue modulo p.
For each repeated residue, enumerate target words of the same
totals on two independent source units, solve their common affine
map, and retain only positive slopes with a genuine simple pole
at p, other denominator primes among 2 and 3, and cancellation
at that cut residue. Decode every remaining unit and check the
full cyclic source incidence, target closure, conductor and rank.

The complete declared libraries use $V_1V_2$ at p=7,
$V_1V_2V_3$ at p=13, 121213 at p=5, and 12121222 at p=7.
The seed-pair counts are respectively (150,200),
(194480,194480,293930), (70), and (210,168,168).
Exactly one closed common dictionary survives, on $V_1V_2V_3$;
it retains the full conductor but does not lower rank. The
evidence reconstructs each residue class and target-word library.
Higher pole orders, other cuts and more general states are not
excluded. This failed simple-pole implementation does not close
the broader ordinary-source problem.

## Downward strips fail; upward carries repair the sign

Suppose one tries a same-index strip $x_i=2^{r_i}y_i+c_i$,
with $r_i\ge0$, $c_i\ge0$, and target exponent
$b_i=a_i+r_{i+1}-r_i$. Both literal equations imply

$$
2^{a_i}c_{i+1}=3c_i+1-2^{r_i}.
$$

The cyclic positive Green coefficients give
$c_i=D^{-1}\sum_jW_{ij}(1-2^{r_j})\le0$. If any r is
nonzero, every $c_i<0$, a contradiction. If all r vanish,
all c vanish and the target is unchanged. Thus nonnegative
downward remainders cannot supply a changed literal return in
this class. Setting $d_i=-c_i\ge0$ is the upward-carry repair
proved in L2538, not a restatement of the failed sign choice.

There is a separate exact residue criterion for a rational
$z\in\mathbb Z_2$. Let $c_r(z)$ be its least nonnegative
residue modulo $2^r$. Then $c_r(z)\le z$ in the real order
for every r holds exactly when z is a nonnegative ordinary
integer. Indeed the residues are nondecreasing integers; a
finite real upper bound makes them eventually constant, and
their 2-adic limit is then that integer. This uses all depths,
not a fixed finite test.

A positive-slope affine target $\alpha x+\beta>0$ gives only
the threshold $-\beta/\alpha<x$. It cannot simultaneously
place that positivity threshold strictly above the actual source
x to detect a residue lying beyond x. This explains the precise
failure of that positivity-gate implementation; it does not
exclude other arithmetic tests using actual finite source carries.
