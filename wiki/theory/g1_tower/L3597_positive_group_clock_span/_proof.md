---
name: theory/g1_tower/L3597_positive_group_clock_span/_proof
desc: Exact prefix valuations identify the common dyadic factor; positivity and interval coverage pay every remaining group span.
tags: []
sources: []
created: 2026-10-27T10:20:00Z
updated: 2026-10-27T11:22:17Z
---

# theory/g1_tower/L3597_positive_group_clock_span/_proof

***

We prove the statement on the [claim card](_index.md). All logarithms are
base two. For a positive integer z, write

$$
\operatorname{out}(z)=\frac{z}{2^{v_2(z)}3^{v_3(z)}}.
$$

Let the source be t_0 and the tolls t_1,...,t_m. There is at least one
group besides the source group. Let j be the first toll index omitted from
the source group, and set lambda=b_j.

## The exact common prime powers

The source group contains the complete initial sum t_0+...+t_(j-1), of
dyadic order b_j by hypothesis, and possibly tolls of index greater than j.
All such extra tolls have strictly larger dyadic order. Hence this group's
order is b_j. Every other group has least index at least j, and the group
containing j has order b_j. The least dyadic order within any toll-only
group is unique. Consequently

$$
v_2(g)=\lambda=b_j.
$$

Each group's least ternary order is also unique, since the p_i strictly
decrease across all original terms. The group containing t_m has order
p_m and every group has order at least p_m. Thus

$$
v_3(g)=v_3(Z)=p_m.
$$

No cancellation estimate has been omitted in either equality.

## A span bound that includes the source group

Temporarily replace the prefix through j-1 by

$$
s_0=2^{-\lambda}\sum_{i<j}t_i,
\qquad s_i=2^{-\lambda}t_i\quad(j\le i\le m).
$$

These are positive integers. The first is odd and its ternary order is
p_(j-1), since that was the unique least phase of the prefix. It therefore
has larger phase than every remaining toll. Its clock is zero. The
remaining toll clocks are b_i-lambda, beginning at zero for i=j.
The two zero-clock terms are in different groups, since j was omitted
from the source group.

The original groups, divided by 2^lambda, are exactly groups of these
new terms: the source group uses s_0 and all its extra later tolls. Each
group has a unique least dyadic order, and a unique least ternary order
at its greatest-clock term. If u and v are its least and greatest clocks,
then removal of its two prime powers leaves the last term with contribution
at least 2^(v-u). Positivity gives

$$
\operatorname{out}(G)\ge 2^{v-u}.
\tag{1}
$$

This also applies to the source group. The temporary replacement neither
changes its outside coefficient nor declares any part of it free.

## Covering the clock gaps

For each group take its closed interval from first to last remaining clock.
These R intervals contain all vertices of the remaining ordered mesh,
from zero through b_m-lambda. Every mesh gap not covered by their union
separates two components of that union. The source group's interval and
that of toll j both contain zero, so these two intervals overlap. The union
of all R intervals consequently has at most R-1 components, hence at most
R-2 uncovered mesh gaps. Their total length is at most the sum of the
largest R-2 original internal gaps, D_(R-2). Overlapping intervals only
increase the sum of widths. Therefore

$$
\sum_G(v_G-u_G)\ge b_m-\lambda-D_{R-2}.
\tag{2}
$$

The assertion includes singleton groups and the duplicated zero vertex;
neither introduces an additional positive gap.

## Primitive cost identity and the bound

The negative coordinate -Z/g and the positive coordinates G/g form a
primitive integral zero relation. Positivity makes H=Z/g its largest
absolute coordinate. Since g divides every coordinate and out is
multiplicative on positive integers,

$$
W=\frac{\operatorname{out}(Z)\prod_G\operatorname{out}(G)}{(g^*)^{R+1}},
\qquad
\frac{H}{W}=\frac{2^{N-\lambda}(g^*)^R}
 {\prod_G\operatorname{out}(G)}.
\tag{3}
$$

Here we used v_3(Z)=v_3(g)=p_m. Combining (1), (2) and (3) gives

$$
\Phi\le N-b_m+D_{R-2}+R\log_2 g^*.
\tag{4}
$$

If the source is singleton, j=1 and lambda=0. There are r=R-1 toll
intervals covering all but at most r-1 gaps. The source contributes C_0
to the coefficient product and g* divides C_0. Hence

$$
\frac{(g^*)^{r+1}}{C_0}\le C_0^r,
\qquad
\Phi\le N-b_m+D_{r-1}+r\log_2 C_0.
\tag{5}
$$

This proves the sharper singleton-source statement.

## Exact source phase price

Let G_0 be the source group and put p_s=v_3(G_0). Its dyadic order is
lambda by the first-omitted-toll argument above. Its ternary order is the
least phase of its selected terms. Since v_2(g)=lambda and v_3(g)=p_m,

$$
\frac{H}{\operatorname{out}(G_0/g)}
=\frac{Z}{G_0}3^{p_s-p_m}.
$$

Dividing by the other factors of W gives the exact identity

$$
\frac{H}{W}=\frac{Z}{G_0}\,
\frac{3^{p_s-p_m}}{\operatorname{out}(Z/g)
 \prod_{G\ne G_0}\operatorname{out}(G/g)}
\le\frac{Z}{t_0}3^{p_s-p_m}.
$$

Every denominator factor is a positive integer, and G_0>=t_0. For two
groups, if I is the other group's outside coefficient, the denominator is
exactly (out(B)/g*)(I/g*). Thus retaining a large gain needs both the
remaining source phase and the actual divisibility of these coefficients.

## Source group with the final toll

Suppose the source group also contains t_m. Its dyadic order is lambda
and its ternary order p_m. Its sum is at least t_0, so

$$
\operatorname{out}(G_0)\ge\frac{t_0}{2^\lambda3^{p_m}}.
$$

Put B=Z/2^N, which is odd, and let I be the gcd of the other groups'
outside coefficients. Since out(B)=Z/(2^N3^p_m), (3) gives

$$
\frac{H}{W}\le\frac{Z}{t_0}
\frac{(g^*)^R}{\operatorname{out}(B)
 \prod_{G\ne G_0}\operatorname{out}(G)}.
\tag{6}
$$

Each of the R-1 remaining outside coefficients is divisible by I, and
g* divides I. Thus

$$
\frac{(g^*)^R}{\prod_{G\ne G_0}\operatorname{out}(G)}
\le \frac{(g^*)^R}{I^{R-1}}
=\frac{(g^*)^2}{I}\left(\frac{g^*}{I}\right)^{R-2}
\le\frac{(g^*)^2}{I}.
\tag{7}
$$

Moreover, g* divides both out(B) and I, so (g*)^2<=out(B)I.
Equations (6)-(7) therefore give H/W<=Z/t_0, as does the exact phase
identity with p_s=p_m. Large common outside content cannot evade this
ceiling, for any number of groups.

When the row comes from a complete positive integer reset prefix, Z/t_0
is the product of 1+1/y_t over its even steps, with y_t=x_t+1. On a
divergent orbit these are distinct positive integers. If there are h such
steps, sorting them bounds their product by
product_(a=1..h)(1+1/a)=h+1. The complete reset clock counts all these
even steps, so h<=N and Phi<=log2(N+1) in this source-last class.
The same argument applies after an actual initial-prefix absorption.
No convergence of the infinite real carry product is needed.

For an earlier-ending source group the phase price remains. If Z/t_0
has subexponential growth and Phi>=delta N-O(1), its exact identity forces
alpha(p_s-p_m)>=delta N-o(N), even before paying the remaining outside
factors. It does not construct a grouping with that gain.

## Asymptotic scope

Let h_N be the largest terminal or internal clock gap, using zero for the
maximum of an empty internal set. Then N-b_m+D_(R-2)<=(R-1)h_N.
If R is fixed and Phi>=delta N-O(1), (4) gives

$$
\log_2 g^*\ge\frac{\delta}{R}N-\left(1-\frac1R\right)h_N-O(1).
$$

With h_N=o(N) this is a positive linear requirement. When the source is
singleton, (5) instead gives Phi<=r h_N+r log2(C_0)=o(N) if C_0 is
bounded, contradicting that proposed lower bound.

For R=2, (4) is Phi<=N-b_m+2 log2(g*), with no internal-gap term.
Thus in this two-group case a sublinear terminal gap alone makes a
positive linear Phi require an exponentially large common outside gcd.

No implication from H1 to h_N=o(N) is asserted. Neither an exponentially
large common gcd nor a small nonzero-valued coefficient lift is supplied.

## Exact controls

For seed 31 under the shortcut map, take the exit after its first maximal
odd run, with bank M=243. Compose the next eight complete resets and merge
neighboring tolls whenever their exact ternary phases are inverted. This
gives N=31, source 7625597484987, and seven tolls

```text
31381059609, 41841412812, 37192366944, 22039921152,
43535646720, 13759414272, 12230590464.
```

The group consisting of toll five alone and its complement have sums
43535646720 and 7784042250240, gcd 59719680, and outside gcd five.
The source outside part is one. This prevents replacing g* by C_0 when
the source joins tolls.

The source-last ceiling also cannot discard its last-toll hypothesis.
Seed three, after its first odd-run exit, has exit bank nine. Three
complete resets give N=8 and the already ordered row

```text
t_0=243,       (t_1,t_2,t_3)=(189,144,192),       Z=768.
```

Grouping the source with the first two tolls gives sums 576 and 192,
whose full primitive relation is (-4,3,1). Thus H/W=4, while
Z/t_0=256/81<4. The remaining source phase is one. This is a finite
actual orbit control that enters the bounded cycle, not an infinite H1
counterexample or a cofinal useful-gain supplier.

The opposite-prime-order triple (99,6,44), with dyadic clocks (0,1,2)
and ternary phases (2,1,0), has nonconsecutive two-group outside product
143, below the consecutive products 275 and 385. It refutes a generic
consecutive-optimum claim, not one restricted to actual reset rows.

Finally 9-8=1 violates the signed version of (1). Positive terms were used
essentially. The positive span argument itself works with any odd prime
in place of three, so it does not exclude multiplier-five behavior. A
whole Collatz proof still needs its multiplier-specific closing inequality
and the one-integer orbit hypotheses. No finite control here is an
infinite H1 orbit or an actual-root exclusion theorem.
