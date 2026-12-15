---
name: theory/models_computation/tao_power_rate/L13890_odd_return_prime_kernel
desc: |
  For almost all odd starts between X and 2X a product of
  primes stays above X divided by any prescribed growing
  function until the first visit to one. It then equals one.
  One exceptional set covers all odd returns.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, Theorem 2.1
id: L13890
statement: |
  Assume Evertse and Ferretti (2013), Theorem 2.1. At odd return t
  from a positive odd x, let x_t be the state, G_t the cumulative
  halvings and D_t=2^G_t (x_t-1)-3^t x. Let K(d) multiply primes
  other than three with odd valuation in |d|. For integers b tending
  to infinity put X=2^b. For any positive w(b) tending to infinity,
  all but o(X) odd x in (X,2X] satisfy simultaneously for all t>=0
  that K(x D_t)=1 if x_t=1 and K(x D_t)>X/w(b) if x_t>1.
  No fixed positive multiple of X works even at t=1. Positive
  convergence is equivalent to the existence of such a w for
  which all but o(X) of those starts have some t with
  K(x D_t)<=X/w(b).
  [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L13782, L13790]
created: 2026-12-15T12:32:10Z
updated: 2026-12-15T12:32:10Z
---

# theory/models_computation/tao_power_rate/L13890_odd_return_prime_kernel

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13890_odd_return_prime_kernel/_proof|_proof]]: Count square roots before a visit to a bounded site.
After that visit bound the ratios for one product of primes,
then count the starts for each ratio.

***

**A product of primes distinguishes every odd site before arrival
at one from every site after arrival, for almost all starts.**

## Statement

Take a positive odd integer $x$. Put $x_0=x$, $G_0=0$ and
$$
 g_i=v_2(3x_i+1),\qquad x_{i+1}=(3x_i+1)/2^{g_i},\qquad
 G_{i+1}=G_i+g_i .
$$
At each odd return form the signed odd integer
$$
 D_t=2^{G_t}(x_t-1)-3^t x,\qquad
 K(d)=\prod_{\substack{p\ {\rm prime},\ p\ne3\\
                        v_p(|d|)\ {\rm odd}}}p\quad(d\ne0).
$$
For instance a prime other than three with valuation three
contributes one factor of that prime.

Use Evertse and Ferretti's Theorem 2.1 as specified below.
Put $X=2^b$ for positive integers $b$ tending to infinity.
For every positive function $w(b)\to\infty$, all but $o(X)$
odd starts $x\in(X,2X]$ satisfy, simultaneously for all $t\ge0$,
$$
 \begin{cases}
  K(xD_t)=1 &\text{if }x_t=1,\\
  K(xD_t)>X/w(b)&\text{if }x_t>1.
 \end{cases}                                                     \tag{1}
$$
No fixed positive multiple of $X$ can replace $X/w(b)$, even
at $t=1$ alone.

Every positive integer reaches one if and only if there exists
such a $w$ for which all but $o(X)$ odd starts in this interval
have at least one $t\ge0$ with $K(xD_t)\le X/w(b)$.

## What it says

The exceptional set can depend on the function $w$. It covers
even a date chosen after observing the entire trajectory.
At one the identity $xD_t=-3^t x^2$ accounts for the value one.
For a start that never reaches one the lower bound in (1)
must persist forever unless the start is exceptional.

## What it does not give

There is no upper estimate forcing the product to become small.
No restriction on a particular fixed start follows from
discarding $o(X)$ starts in each interval.

## Comparison

The claim ledger and the count estimates in this directory
give two related types of results. L7866 counts neighbors with
a given square class under a restriction to a finite set of
primes. Here the primes are unrestricted. The critical count
law in L13790 concerns odd departures at specified times.
Here the same stopped comparison is used to control a prime
product at every odd return, including the unbounded part of
the orbit after the stop.

## Standing

Proved, tier 0, with the indicated published input.

**Dependency roles.** The stopped comparison (3) in the
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|proof of L13790]]
controls both the initial counts and the visit to a bounded site.
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_2_1|Evertse and Ferretti (2013), Theorem 2.1]]
bounds the number of lines for each fixed kernel in the proof
of (1), with dimension two, at most four forms and saving $1/100$.
The library has checked the statement without verifying the full
proof. The implication from small products to convergence uses
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
with no ternary restriction.

## How to verify

Check the sum over dates when the initial cutoff grows slowly.
In the line count fix the forms before varying the start or date.
For one ratio check the treatment of repeated gaps of two and the
deletion of multiples on escaping paths. For an eventually periodic
path count distinct sites irrespective of the number of visits.

## Roadmap

The [[theory/models_computation/tao_power_rate/L13890_odd_return_prime_kernel/_proof|proof]] establishes (1), its scale
and the equivalence. The remaining question is how to force
a single sufficiently small product for almost every start.
