---
name: theory/models_computation/tao_power_rate/L13790_critical_odd_count
desc: |
  At floor(b/(1-log_2(3)/2)) steps the fraction of the first
  2^b positive integers with at most half odd departures tends
  to half the density entering cycles. At any fixed positive
  number of fair binomial standard deviations below half the
  limit detects all exceptions.
  A coupling gives the count process throughout the transition.
tags: []
sources: []
id: L13790
statement: |
  Use T(2x)=x and T(2x+1)=3x+2. Let J_n count odd departures
  in n steps. Put theta=log_2(3), gamma=1-theta/2,
  sigma=theta/(2 gamma), N=floor(b/gamma), X uniform in
  1,...,2^b. For each positive cycle C let p_C be its odd
  fraction, a_C=(1-theta p_C)/gamma and delta_C the natural
  density of its basin. For every fixed z>=0, as positive
  integers b tend to infinity the probability of
  2J_N(X)<=N-z sqrt(N)+O(1) tends to sum_C delta_C Phi(-z/a_C)
  with Phi the standard normal distribution function.
  At zero the limit is 1/2 iff all orbits eventually cycle.
  At any one z>0 it is Phi(-z) iff all positive starts reach 1.
  More generally put D_n=2J_n-n, interpolated linearly.
  Pick one representative x_A per component A under eventual
  meeting at arbitrary time offsets. On any subsequence where
  D_(sigma u sqrt(N))(x_A)/sqrt(N) tends locally uniformly in
  u>=0 to h_A for every A, the process D_(N+sigma s sqrt(N))(X)
  divided by sqrt(N) converges in law uniformly on compact
  s-intervals to Z+h_A(max(s-Z,0)), with Z standard normal and
  A independently sampled according to component densities.
  Every sequence tending to infinity has such a subsequence.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13756, L13782, L13783, L13785, L13789]
created: 2026-12-12T08:27:29Z
updated: 2026-12-12T08:42:03Z
---

# theory/models_computation/tao_power_rate/L13790_critical_odd_count

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|_proof]]: Couple a count path with a stopped fair walk. The time
shift is determined by its endpoint. Exact agreement of
states after the stop distinguishes escape at the center.

***

**The central count detects escape. Moving its threshold to
the left detects additional cycles as well.**

## Statement

Take $T(2x)=x$, $T(2x+1)=3x+2$ on the positive integers.
Let $J_n(x)$ count odd states at times $0,\ldots,n-1$ and
write $D_n=2J_n-n$, with linear interpolation between times.
Put
$$
 \theta=\log_2 3,\quad \gamma=1-\theta/2,\quad
 \sigma=\theta/(2\gamma),\quad N=\lfloor b/\gamma\rfloor .
$$
For a positive integer $b$ draw $X$ uniformly in $1,\ldots,2^b$.
For each positive cycle $C$ write $p_C$ for the fraction of
its states that are odd, $a_C=(1-\theta p_C)/\gamma$ and
$\delta_C$ for the natural density of its basin. With $\Phi$
the standard normal distribution function, for every fixed
$z\ge0$ we have
$$
 \lim_b\Pr(2J_N(X)\le N-z\sqrt N+O(1))
                   =\sum_C\delta_C\Phi(-z/a_C).                  \tag{1}
$$
Any bounded change to the threshold is allowed.
At $z=0$ the limit is $1/2$ exactly when all orbits eventually
cycle. At any one $z>0$ it is $\Phi(-z)$ exactly when all
positive starts reach 1.

Group positive integers into components $A$ by meeting at
arbitrary time offsets. Fix $x_A$ in each. Every sequence of
$b$ tending to infinity admits a subsequence with locally
uniform limits on $u\ge0$,
$$
        h_A(u)=\lim_b D_{\sigma u\sqrt N}(x_A)/\sqrt N
$$
for all $A$. Along any such subsequence
$$
 s\longmapsto D_{N+\sigma s\sqrt N}(X)/\sqrt N
     \quad\Longrightarrow\quad
 s\longmapsto Z+h_A((s-Z)_+),                                    \tag{2}
$$
in distribution for uniform convergence on compact intervals.
Use the interpolated counts and extend them by zero to negative
times, which leave any fixed test window as $b$ increases.
Here $Z$ is standard normal, $(t)_+=\max(t,0)$, and $A$ is
sampled independently with the natural component densities.

## What it says

The threshold at half counts starts with at least as many
even departures as odd ones. Its limiting frequency is half
the density entering cycles. At any $z>0$ a lower bound
of $\Phi(-z)$ along an unbounded subsequence would give full
convergence. The same tests work on $0\le x<2^b$ with $T0=0$
since only one input changes.

## What it does not give

The matching lower estimates are open. Formula (2) permits
different limits on different subsequences for an escaping
component. It does not assume a growth rate there.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/_index|L13734]]
compares endpoints using a fair walk near the critical height.
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756]]
keeps the odd count in a joint block comparison.
[[theory/models_computation/tao_power_rate/L13789_terminal_bits/_index|L13789]]
tests terminal bits at the same time. The comparison here
keeps the cumulative count at all times and identifies its
limiting process on a window of width proportional to
$\sqrt N$. In (1) each cycle enters by its own odd fraction.

**The search behind the comparison.** Searches of the ledger,
theory, research and library covered path couplings, critical
windows, odd counts, Gaussian limits and stopped walks.
The comparison is confined to this corpus.

## Standing

Proved, tier 0, recorded by Plasma AI. L13756 and the
calculation in L13789 give the comparison at a single step.
L13783 gives the component densities, L13785 bounds the
correction before a repeat and L13782 gives positive density
in the presence of even one exception.

## How to verify

Check the count retained in each local change, the joint
construction across successive changes, the sign of the shift
at the stopping time and the nonperiodic case at zero.

## Roadmap

- [x] Couple the whole count process to a stopped walk.
- [x] Identify the limiting lower tail including the center.
- [ ] Independent adversarial verification for tier 1.
- [ ] Prove a matching lower estimate at one positive $z$.
