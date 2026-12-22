---
name: theory/models_computation/tao_power_rate/L14080_deciding_orbits_from_a_gap_sum
desc: |
  One real number decides escape when given to arbitrary
  precision. The total log meeting product does the same
  for membership in any specified cycle basin.
tags: []
sources: []
id: L14080
statement: |
  On positive shortcut T use the odd return S, with
  H_n the duration of n returns. For x prime to six
  take g_x to be the infimum of the logs of the ratios
  above one in L13827 at x. Use natural logs.
  Sum g_x over all units to get P. Sum min(L,g_x)
  over escaping units to get A_L. For each fixed
  computable real L>0, both sums are upper semicomputable
  and have a common computable bound on the tails tending
  to zero. A Cauchy oracle for P uniformly decides whether
  any given input reaches any specified cycle. A Cauchy
  oracle for A_L uniformly decides escape. In either case
  increasing rational lower approximations to the same
  real suffice. A_1 and the pair consisting of P and
  the periodic point predicate compute each other.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13826, L13827]
created: 2026-12-17T21:28:01Z
updated: 2026-12-17T21:30:07Z
---

# theory/models_computation/tao_power_rate/L14080_deciding_orbits_from_a_gap_sum

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14080_deciding_orbits_from_a_gap_sum/_proof|_proof]]: Bound late terms by covering the compact null sets
at the small tilted minima. Subtract other terms
to enumerate the units with a positive contribution.

***

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
Write $S$ for the next odd site from an odd site and
$H_n$ for the number of shortcut steps in $n$ such
returns. A unit is a positive integer prime to six.
For a unit $x$ let $g_x$ be the infimum of the natural
logarithms of all entries strictly greater than one in
$$
    1+\frac1{3x},\qquad
    3^{m-n}2^{H_n(x)-H_m(w)}\,\frac wx,\qquad
    S^m w=S^n x ,
$$
where $w$ ranges over units and $m,n$ over nonnegative
integers. For any fixed computable real $L>0$ put
$$
       P=\sum_{x\ {\rm unit}}g_x,\qquad
       A_L=\sum_{\substack{x\ {\rm unit}\\x\ {\rm escapes}}}
                                        \min(L,g_x).
$$
Escape means that the trajectory leaves every finite set.

There is an algorithm which, given $k\ge1$, returns $X$
with $\sum_{x>X}g_x<2^{-k}$, and the same $X$ works for
every $A_L$. Each real $P,A_L$ is upper semicomputable,
meaning it is the limit of a computable decreasing sequence
of rational upper bounds.

1. Given $P$ to arbitrary precision, one can decide for
   each input and each specified cycle whether the input
   enters that cycle. This includes reaching one.
2. Given $A_L$ to arbitrary precision for just one $L$,
   one can decide for each input whether it escapes.
3. A Cauchy oracle for $A_1$ computes both $P$ and the
   predicate that a given integer itself lies on a cycle.
   Conversely this predicate and a Cauchy oracle for $P$
   compute $A_1$.

The precision convention is a rational approximation to
within $2^{-k}$ on request for each $k$. Even a sequence
of rational lower bounds converging to the specified real
suffices. The reductions are uniform given the information
stated, including a procedure to approximate $L$ in part 2.

## Standing and verification

Proved, tier 0. The
[[theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_index|meeting product]]
has logarithm $P$ and equals $4/3$ exactly under Collatz.
Its escape contribution has logarithm $A_1$. The decision
procedures require information about a real number. The
upper bounds alone supply no stopping rule for them.

Check the total length at one tilted minimum before
summing over minima. For the finitely many small minima
use an outer cover independent of the unknown translations.
For the cycle test remove the entire specified basin and
subtract its known total before testing individual summands.

## Roadmap

- [x] Obtain the effective tail and the decision procedures.
- [ ] Prove $P\le\ln(4/3)$.
