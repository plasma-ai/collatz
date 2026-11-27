---
name: theory/g2_divergence/div/L325_divclose_equivalence_package/_proof
desc: |
  Proof of L325: pigeonhole for the divergence dichotomy, the
  two-line mod-3 congruence, the renormalization identities and a
  pointwise rational inequality for the five-way equivalence, and
  the window ledger for the self-contained DIV-CLOSE form.
tags: []
sources: []
created: 2026-07-23T22:55:42Z
updated: 2026-10-31T21:28:12Z
---

# theory/g2_divergence/div/L325_divclose_equivalence_package/_proof

***

Throughout, T(x) = (3x+1)/2 for odd x and x/2 for even x on Z_{>=1};
the odd points of a positive T-orbit are its successive odd values
x_0, x_1, x_2, ..., related by the Syracuse form
x_{j+1} = (3x_j + 1)/2^{v_j} with v_j = v_2(3x_j + 1) >= 1. Write
e_p = sum_{j<p} v_j, R_p = 3^p/2^{e_p},
P_p = prod_{j<p} (1 + 1/(3x_j)), y_p = x_p/R_p, and
V_j = #{p : x_p in B_j} with B_j = [2^j, 2^{j+1}).

## (a) Divergence basics

**Unbounded iff x_k -> infinity.** One direction is trivial. For the
other, suppose the orbit is unbounded but x_k does not tend to
infinity: then liminf x_k =: B' < infinity, so infinitely many orbit
values lie in the finite set [1, B'+1], and by pigeonhole some value
repeats. A repeated value forces eventual periodicity (T is
deterministic: the orbit segment between the two occurrences repeats
forever), and an eventually periodic orbit is bounded -- contradicting
unboundedness.

**Distinct values.** If a positive orbit repeats a value it is
eventually periodic by the same determinism argument; contrapositively
every non-eventually-periodic orbit -- in particular every divergent
orbit -- has pairwise distinct values, and hence pairwise distinct odd
points.

## (b) The mod-3 lemma

For j >= 1: x_j = (3x_{j-1} + 1)/2^{v_{j-1}}. Modulo 3,
3x_{j-1} + 1 == 1, and 2 == -1 so 2^{-1} == -1 (mod 3) as well; hence

    x_j == 1 * (2^{-1})^{v_{j-1}} == (-1)^{v_{j-1}}  (mod 3),

which is 1 or 2, never 0. So no odd point with index j >= 1 is
divisible by 3: at most one odd point of any positive orbit -- if any,
the first -- is divisible by 3, and a forward window that does not
contain the first odd point contains none. QED (b)

## The renormalization identities

**(I1) 2^{e_p} x_p = 3^p x_0 P_p.** From the Syracuse step,
2^{v_j} x_{j+1} = 3x_j + 1 = 3x_j (1 + 1/(3x_j)). Taking the product
over j < p, the intermediate x_j telescope:
2^{e_p} x_p = 3^p x_0 prod_{j<p} (1 + 1/(3x_j)) = 3^p x_0 P_p.
Equivalently x_p = x_0 R_p P_p and y_p = x_p/R_p = x_0 P_p.

**(I2) y_p = x_0 + (1/3) sum_{j<p} 1/R_j.** By (I1),
y_{p+1} - y_p = x_0 (P_{p+1} - P_p) = x_0 P_p * 1/(3x_p)
= y_p/(3x_p) = (x_p/R_p)/(3x_p) = 1/(3R_p). Summing from y_0 = x_0
gives the identity; each increment is positive, so (y_p) is strictly
increasing. QED (I1)/(I2)

These are the a = 3, b = 1 instance of the general renormalized-value
identity (L92); the derivation above is self-contained and consumes
nothing.

## (c) The five-way equivalence

All five conditions refer to a positive orbit with pairwise distinct
odd points; sums and products are over the odd-point index.

**(1) <=> (2), with constants.** Set t_j = 1/(3x_j) in (0, 1/3]. For
0 < t <= 1/3 the standard bracket t - t^2/2 <= ln(1+t) <= t holds
(concavity of ln, alternating-series remainder), and the lower end is
itself bounded below: t - t^2/2 - (5/6)t = t(1 - 3t)/6 >= 0, i.e.
t - t^2/2 >= (5/6)t on [0, 1/3]. Hence
(5/6) t_j <= ln(1 + t_j) <= t_j, and summing over j < p:

    (5/18) sum_{j<p} 1/x_j <= ln P_p <= (1/3) sum_{j<p} 1/x_j,

equivalently 3 ln P_p <= sum_{j<p} 1/x_j <= (18/5) ln P_p. Both sides
are increasing in p, so finiteness of either limit forces the other.

**(2) <=> (3).** y_p = x_0 P_p by (I1); x_0 is a fixed positive
integer.

**(3) <=> (4).** sum_{j<p} 1/R_j = 3(y_p - x_0) by (I2).

**(1) <=> (5).** Each odd point x_p lies in exactly one block B_j,
where 2^{-(j+1)} < 1/x_p <= 2^{-j}. Distinctness makes every V_j
finite (B_j holds only finitely many integers), and grouping the sum
by blocks gives the two-sided bracket

    sum_j V_j 2^{-(j+1)} <= sum_p 1/x_p <= sum_j V_j 2^{-j}

(the left inequality is strict when sum_p 1/x_p < infinity, since the
positive differences 1/x_p - 2^{-(j+1)} then sum to a positive finite
number). Finiteness of either side forces the other. QED (c)

**Gloss at filing, not part of the reviewed text.** The strictness
remark above is proved for finite prefixes and for convergent
series, where the positive termwise differences survive the sum;
when sum_p 1/x_p = infinity both members of the display are
+infinity and the strict form fails, so for full series the bracket
holds with <= on the left. Neither the equivalence (1) <=> (5) nor
the contrapositive in (e) uses the strictness. This is Finding 1 of
the refutation-charge review filed under
`evidence/verify/refutation_review/`, confirmed by its
grader; the statement's display has <= on the left, strict when
sum_j 1/x_j < inf.

## (e) DIV-CLOSE, self-contained form

**The window ledger.** Fix T-clock times s_0 < k, let N = k - s_0 and
let O_k be the number of odd steps in [s_0, k). An even step halves;
an odd step at value x sends x to (3x+1)/2 = 3x(1 + 1/(3x))/2.
Composing the N steps:

    x_k 2^N = x_{s_0} 3^{O_k} P_win,

where P_win is the product of (1 + 1/(3x)) over the window's odd-step
values. Every factor of the full orbit product exceeds 1 and P_win is
a sub-product of it, so P_win <= P_inf.

**Floor => finitely many tame times.** Call k W-tame iff
3^{O_k} <= 2^{N+W}. Suppose sum_j 1/x_j < infinity on every divergent
orbit; fix a divergent orbit and W. By (c), P_inf < infinity on this
orbit. At any W-tame k the ledger gives

    x_k = x_{s_0} 3^{O_k} P_win 2^{-N} <= x_{s_0} 2^W P_win
        <= x_{s_0} 2^W P_inf < infinity.

By (a) the divergent orbit's values are pairwise distinct, so the
values at distinct W-tame times are distinct positive integers below
the fixed bound x_{s_0} 2^W P_inf -- there are finitely many of them.

**Contrapositive.** If a divergent orbit has infinitely many W-tame
times for some W, the floor fails on it: sum_j 1/x_j = infinity, and
by (c) also sum_j V_j/2^j = infinity (non-summable dyadic occupancy).
QED (e)

## Remarks

- The implication in (e) is one-directional. The converse -- that
  face-emptiness (no divergent orbit cofinally W-tame) implies the
  bare floor -- is UNPROVED and is not claimed anywhere in this
  family: a hypothetical divergent orbit could bank an infinite
  reciprocal sum through dips of size ~ p log p at odd-step time p
  (reciprocal sum diverges like a harmonic tail) while tameness, which
  demands x_k of polynomial size O(p^{1/9}) by the sieved cap
  ([[theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_index|L326]],
  corollary (i)), never occurs.
- Nothing in (a)-(e) presupposes that divergent orbits exist; every
  statement is conditional on the orbit described.
