---
name: theory/g2_divergence/L14393_dense_visits_with_capped_corrections
desc: |
  A positive fraction of visits through V on a list of distinct
  states forces length o(V^0.89926) if the separately capped
  correction cost is sublinear. A larger exponent also bounds
  rare visits without a term proportional to list length.
tags: []
sources: []
id: L14393
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers and binary logs.
  Given real V>=2 and any list x_0,...,x_(M-1) of M>=1 pairwise
  distinct positive integers, set m=ceil(log V), A(V)=#{i<M
  with x_i<=V}, c_i=x_(i+1)-T(x_i) and
  E_m=sum_(0<=i<M-1) min(m,log(1+|c_i|)).
  Put p=1/log 3, h=-p log p-(1-p)log(1-p),
  C=log(6.37675795)-4p log(38/25), sigma=3(h+C)/7<0.899259584.
  For every xi,epsilon>0 there are D,V_0 depending only on them
  such that for all V>=V_0 uniformly in the list,
  A(V)<=xi M+V^(sigma+epsilon)+D E_m.
  In particular, for fixed 0<r<1/sigma, including r=10/9, if
  E_m=o(M) at V=M^r then A(M^r)=o(M) as M tends to infinity.
  Every segment of distinct shortcut states contained in [1,V]
  has length o(V^0.89926) uniformly as V tends to infinity.
  Also for some absolute 0<rho<0.906311 and all V>=2,
  A(V) << V^rho+E_m uniformly in the list.
  Use the finite-place rational Subspace Theorem and the
  order-six four-point bound of L14098 for the first estimate
  and its consequences. The last estimate uses the full
  common-schedule image bound of L14098 with its three integer
  vector inputs. The thresholds are ineffective. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13886, L14098]
created: 2026-12-23T02:40:55Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14393_dense_visits_with_capped_corrections

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14393_dense_visits_with_capped_corrections/_proof|_proof]]: Pack eighteen visits in one height range. Seven residues
control differences by the Subspace Theorem. Matching six
of the visits reduces the count to a four-point moment.

***

**On a list of distinct states, keeping a positive fraction
below a cutoff costs linearly many bits of corrections once
the length exceeds a suitable power of the cutoff.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on the positive integers and
binary logarithms. For real $V\ge2$ and a list of $M\ge1$
pairwise distinct positive integers $x_0,\ldots,x_{M-1}$ put
$$
 \begin{aligned}
 m&=\lceil\log V\rceil,\qquad A(V)=\#\{0\le i<M\mid x_i\le V\},\\
 c_i&=x_{i+1}-T(x_i),\qquad
 E_m=\sum_{0\le i<M-1}\min\{m,\log(1+|c_i|)\}.
 \end{aligned}
$$
Write $H_2(u)=-u\log u-(1-u)\log(1-u)$, with $0\log0=0$.
Set
$$
 \begin{aligned}
 p&=1/\log 3,\quad h=H_2(p),\quad
 C=\log(6.37675795)-4p\log(38/25),\\
 \sigma&=3(h+C)/7<0.899259584.
 \end{aligned}
$$

For every $\xi,\epsilon>0$ there are $D,V_0$ depending only on
$\xi,\epsilon$ such that for every $V\ge V_0$ and every such list
$$
            A(V)\le \xi M+V^{\sigma+\epsilon}+D E_m.          \tag{1}
$$
The proof uses the finite-place rational Subspace Theorem and
the order-six four-point estimate of L14098. With the full
image estimate of L14098 there is also an absolute
$0<\rho<0.906311$ such that for all $V\ge2$ and all such lists
$$
                       A(V)\ll V^\rho+E_m.                    \tag{2}
$$
The implicit constant is absolute. The thresholds are ineffective.

## What it says

The cap applies to each correction separately. The corrections
can depend on the whole list, and excursions above $V$ have no
height limit. For fixed $0<r<1/\sigma$, sublinear cost
$E_m=o(M)$ at $V=M^r$ gives $A(M^r)=o(M)$ as $M\to\infty$.
This includes $r=10/9$. Conversely a fixed positive fraction of
visits at that scale forces $E_m\gg M$.

In particular every segment of distinct shortcut states contained
in $[1,V]$ has length
$M\ll_\epsilon V^{\sigma+\epsilon}$ for every $\epsilon>0$,
hence $M=o(V^{0.89926})$ uniformly as $V\to\infty$.

## What it does not give

The smaller exponent in (1) comes with $\xi M$. It gives no
corresponding bound for the total number of sparse visits on
arbitrarily long lists. Neither estimate excludes an escape
or an additional cycle.

## What was on file and what is new

[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
gives an explicit entropy bound and an asymptotic image bound for
uncorrected segments. L14098 gives a smaller image exponent
uniformly over common correction schedules of small total cost.
Its proof, §4 (5), contains $\sigma$ with an additional positive
term for early growth. Here a block with many visits supplies
eighteen separated starts in one narrow range of heights. This
bounds the growth between starts directly and yields (1).
For (2) a union over schedules allows the corrections to vary
with the visit.

## Standing

Proved at tier 0 on the stated inputs. The argument comes from
working notes on occupation with additive errors. Two separate
Astra readers checked the packing, separation and counts in those notes
independently of this writeup. No independence from the authors
of the notes is assumed. The proof here derives the estimates
and the rational exponent comparison. It takes the integer
certificates of L14098 as inputs without a new replay.

**Dependency roles.**
[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|L13886]]
supplies the translation of corrected windows into ordinary
parity classes. We give the dimension reduction for the selected
starts below. It applies the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at infinity, two and three in dimensions two through seven.
The library records its statement as checked.
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]
supplies only its four-point row for (1) and its consequences.
For (2) its image bound also uses the two pair rows.

## How to verify

In the [[theory/g2_divergence/L14393_dense_visits_with_capped_corrections/_proof|proof]],
check the counts frozen after errors and the bound at three
after each deletion. Check which six coordinates are zero in
each use of Hölder. The exponent comparison uses rational
bounds on six logarithms. The
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/evidence/_index|integer vector checks of L14098]]
cover the imported norm estimates.

## Roadmap

Removing $\xi M$ in (1) would require control when a block
contains too few visits for the packing.
