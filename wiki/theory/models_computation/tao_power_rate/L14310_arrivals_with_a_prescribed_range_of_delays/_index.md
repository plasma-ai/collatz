---
name: theory/models_computation/tao_power_rate/L14310_arrivals_with_a_prescribed_range_of_delays
desc: |
  For n and 5n the limiting chance of a common visit with
  the delay in a fixed number of consecutive integers depends
  on the cycle periods and their basin densities. The starting
  delay can move within a strict margin at the deadline.
  Escaping components make no contribution to this limit.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
id: L14310
statement: |
  Assume the finite-place rational Subspace Theorem at infinity,
  2 and 3. Let T(2u)=u, T(2u+1)=3u+2 on the positive integers.
  Write p_C for the natural density of a component C under
  intersection of forward orbits and ell_C for its least
  shortcut period if cyclic. For real X>=2 put N=log_2 X,
  H=floor(5N), gamma=1-(log_2 3)/2. Draw n uniformly among
  positive integers through X. For a fixed integer r>=1 and an
  integer a let A_(r,X)(a) be the probability that for some
  integers 0<=i,j<=H, T^i n=T^j(5n) and a<=j-i<a+r.
  For every integer sequence a_X with
  limsup_(X->infinity) |a_X|/N < 5-1/gamma,
  A_(r,X)(a_X) tends to
  A_r=sum_(cyclic C) p_C^2 min(1,r/ell_C).
  With the constraint i,j<=H removed this holds for arbitrary
  integer a_X. For L=L(X) positive integral with L tending
  to infinity and L=o(N), the mean of A_(r,X)(a) over
  0<=a<L tends to A_r. In particular A_1<=1/2 with equality
  iff every positive start reaches 1.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L14130, L14131, L14133, L14135, L14138]
created: 2026-12-23T00:49:01Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14310_arrivals_with_a_prescribed_range_of_delays

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14310_arrivals_with_a_prescribed_range_of_delays/_proof|_proof]]: A cycle permits one residue of delays. An escape permits
one integer. For a single choice of window, extend the
comparison for marks to time characters by retaining the
phase at restarts and cancelling it in paired tests.

***

**For a fixed number of consecutive allowed delays, the limiting
probability of a common visit reads the squared basin masses of
the cycles, weighted by their least periods.**

## Statement

Assume the finite-place rational Subspace Theorem at
$\infty,2,3$. Let $T(2u)=u$, $T(2u+1)=3u+2$ on positive
integers. Two starts are in the same component if their forward
orbits intersect, allowing different times. Write $p_C$ for
the natural density of component $C$ and $\ell_C$ for its
least shortcut period when it contains a cycle.

For real $X\ge2$ sample $n$ uniformly among the integers in
$[1,X]$. Put
$$
 N=\log_2 X,\qquad H=\lfloor 5N\rfloor,\qquad
 \theta=\log_2 3,\qquad \gamma=1-\theta/2 .
$$
Fix an integer $r\ge1$. For integer $a$ let
$$
 A_{r,X}(a)=\Pr\{\exists\, i,j\in\{0,\ldots,H\}:
              T^i n=T^j(5n),\ a\le j-i<a+r\}.
$$
Either sign of the delay is allowed. Any shared site counts,
including one, and neither visit has to be the first there.

For any integers $a_X$ satisfying
$\limsup_{X\to\infty}|a_X|/N<5-1/\gamma$,
$$
          A_{r,X}(a_X)\longrightarrow
          A_r=\sum_{C\ {\rm cyclic}}p_C^2\min(1,r/\ell_C).         \tag{1}
$$
This includes every $a_X=o(N)$ since $3^5<2^8$. Without a
deadline, keeping $i,j\ge0$, (1) holds for arbitrary $a_X$.
For integers $L=L(X)\to\infty$ with $L=o(N)$,
$$
               \frac1L\sum_{a=0}^{L-1} A_{r,X}(a)\to A_r .
$$
The averaged limit has a proof using ordinary component labels.
For (1) at an individual shift the proof also controls the
difference of arrival times modulo each fixed period.

## What it says

For $|d|\le H$, testing delay $d$ requires a single comparison
$$
            T^{H-\max(0,d)}n=T^{H+\min(0,d)}(5n).
$$
In particular $a=0,r=1$ tests equality at $H$. We have
$A_1\le1/2$, with equality exactly when every positive integer
reaches one. With $A_0=0$, successive widths recover the masses
$$
       \ell(2A_\ell-A_{\ell-1}-A_{\ell+1})
             =\sum_{C:\ell_C=\ell}p_C^2\qquad(\ell\ge1).
$$

## What it does not give

There is no lower bound attaining $1/2$. The width is fixed
before the sampling limit. No rate uniform over growing periods
or estimate at the boundary of the deadline margin is claimed.
The result does not locate the first meeting or the least
shared value.

## What was on file and what is new

L14138 gives independent limiting component labels at $n,5n$.
It applies to functions invariant outside a finite set. A phase
which changes at each step requires an extension of its proof.
The [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/meeting_dates|first simultaneous meeting estimate with L14135]]
bounds guesses of the date given the site and odd-count
differences. Here the test allows every meeting with one of
the specified delays, and (1) gives its limiting probability.

## Standing

Author-recorded at tier 0. The statement and argument come from
working notes on differences of arrival times. Two Astra readers
independent of the writers and the author of the card checked
the averaging argument and the phase extension separately.
The [proof](_proof.md) derives the phase estimates and both
limits, taking the underlying sampling, walk and one-start
estimates at their recorded standing. No independent
verification record is filed.

**Dependency roles.** All these inputs are tier 0.
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives the component distribution.
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
leaves time to enter any fixed cycle before the required dates.
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
gives positive mass to every component for the equality test.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
supplies equal-time comparisons for translations and powers of
three. [[theory/models_computation/tao_power_rate/L14138_marks_at_polynomial_arguments/_index|L14138]]
gives independent component labels. Its
[[theory/models_computation/tao_power_rate/L14138_marks_at_polynomial_arguments/_proof|sampling proof]]
supplies the comparisons, count limits and row estimates adapted
to time characters here. The sparse transfer uses the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem (1.1)]]
over $\mathbb Q$ at $\infty,2,3$ with fixed forms on each support.
The library checked the statement against the print and imports
the theorem without verifying its proof.

## How to verify

Check the sign of the delay and the time remaining on both
orbits. In the phase calculation compare the two copies after
equal elapsed times. At the random stopping time keep the phase
inside the expectation until applying the projection difference
and Jensen's inequality.

## Roadmap

It remains open whether the probability of equality at the
common deadline has upper limit at least $1/2$.
