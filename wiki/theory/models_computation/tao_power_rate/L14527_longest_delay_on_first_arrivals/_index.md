---
name: theory/models_computation/tao_power_rate/L14527_longest_delay_on_first_arrivals
desc: |
  At each site through a first arrival, time the path from its
  least positive ancestor. The maximum delay has a sharp
  logarithmic equivalent in probability on both clocks, even
  at a prescribed central duration. This leaves the mass of
  escaping components open.
tags: []
sources: []
id: L14527
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers and binary
  logs. Write J_t(x) for the odd departures in t steps from x.
  For each y take the least positive b(y) ever reaching y,
  its first arrival time t(y) and q(y)=J_(t(y))(b(y)).
  Put theta=log 3 and eta=1-H_2(1/theta) with H_2 binary entropy.
  Fix positive u prime to six. Sample positive odd x first
  visiting u with exactly n odd departures, with probability
  proportional to 1/x. Optionally impose x<=2^n. For y on the
  path through arrival inclusive, including even sites, both
  max_y min(t(y),theta q(y)) and max_y max(t(y),theta q(y))
  divided by log n tend in probability to 1/eta. One may
  restrict both maxima to odd sites. This also holds on
  prescribing any one duration h with
  |h-2n|<=K sqrt(2n), uniformly for each fixed K>0, then also
  with uniform counting weights. All samples are nonempty for
  large n. For every fixed epsilon>0 the limits of L14524 (2)
  and (3) persist on requiring both normalized maxima within
  epsilon of 1/eta on each path through its own last odd parent,
  for both choices of sites.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13889, L14061, L14169, L14199, L14423, L14524]
created: 2026-12-24T03:51:09Z
updated: 2026-12-24T03:51:39Z
---

# theory/models_computation/tao_power_rate/L14527_longest_delay_on_first_arrivals

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14527_longest_delay_on_first_arrivals/_proof|_proof]]: Find binary blocks that force a long path from the least
ancestor. For the upper bound count the possible tilted
minima before a visit to the union of the ancestors' paths.
A bound at each strict arrival duration allows both counts
to be prescribed.

***

**Along a first arrival the longest delay from a least ancestor
has the same leading term on two clocks, even when both clocks
must be long at the same site.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers and binary
logarithms. Write $J_h(x)$ for the number of odd sites among
$x,\ldots,T^{h-1}x$. For every positive integer $y$ put
$$
 b(y)=\min\{v\ge1:T^i v=y\text{ for some }i\ge0\},\qquad
 t(y)=\min\{i\ge0:T^i b(y)=y\},\qquad q(y)=J_{t(y)}(b(y)).
$$
Set $\theta=\log 3$, $a=1/\theta$, $\eta=1-H_2(a)$, where
$H_2(v)=-v\log v-(1-v)\log(1-v)$.

Fix a positive integer $u$ prime to six. Sample positive odd $x$
whose **first** visit to $u$ has exactly $n$ odd departures.
Give them weights $1/x$ normalized to probability. One may
add the restriction $x\le2^n$. Write $h$ for the first visit
time. For $y$ ranging over $x,Tx,\ldots,T^h x$, put
$$
 D_-=\max_y\min(t(y),\theta q(y)),\qquad
 D_+=\max_y\max(t(y),\theta q(y)).
$$
As $n\to\infty$,
$$
          \frac{D_-}{\log n},\quad \frac{D_+}{\log n}
              \ \longrightarrow\ \frac1\eta
              \quad\text{in probability}.                       \tag{1}
$$
The same holds with both maxima restricted to odd $y$.
For each fixed $K>0$, (1) holds also on prescribing one integer
$h$ with $|h-2n|\le K\sqrt{2n}$, uniformly in this range.
With prescribed duration one may also use uniform counting
weights. These samples are nonempty for all sufficiently large $n$.

In [[theory/models_computation/tao_power_rate/L14524_two_clock_first_mergers/_index|L14524 (2) and (3)]]
fix any $\epsilon>0$. Retain only pairs for which on each path
through its own last odd parent, inclusive, both ratios in (1)
are within $\epsilon$ of $1/\eta$, using $\log n$ for the
denominator at merger depth $n$. One may require this for both
choices of sites at once. All the indicated limits persist.

## What it says

The least ancestor of a site encounters no visitor from a smaller
positive start through that site. Any such visitor could continue
to the site. The maximum uses every shortcut site, even or odd,
and the minimizing start can change with the site. A single
site witnesses the lower bound for both clocks.

## What it does not give

The path from $b(y)$ need not be part of the sampled path.
The result allows fixed positive merger weights on escape.
The same delays occur on first visits to the two fixed parents
$25,101$ of $19$, both of which reach one. There is no assertion
about a single infinite trajectory.

## What was on file and what is new

[[theory/g2_divergence/L14186_delayed_first_contact/_index|L14186]]
counts starts protected from smaller visitors and transfers
two lower bounds to least ancestors.
[[theory/g2_divergence/L14450_unrestricted_first_contact_records/_index|L14450]]
controls the record of the first smaller visitor from a random
start in an octave.
[[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index|L14199]]
centers a first-visit law at the time from the least start for
each target. Here the sampled target is fixed. We take the
maximum of the unrestricted least-ancestor delays over all
sites before and at arrival, and get a matching constant from
binary words alone. The
[[research/models_computation/tao_power_rate/meeting_time_densities|meeting time comparison]]
instead compares dates on pairs with a common parameter.

**The search behind "new".** The corpus search on 2026-12-24
covered the ledger, theory, research and library pages.
Terms included least ancestor, longest delay, first contact,
visitor time, $1-H_2$, $\log_3 2$ and $1/\eta$. The comparison
is internal. There was no literature search.

## Standing

Author-recorded at tier 0. The upper bound uses the idea from
working notes on first contact of counting tilted cuts that
reach a union of paths. The card author checked that argument
and derived the joint lower bound, the fixed-duration estimates
and the application to first mergers in the [proof](_proof.md).
The cited inputs are used at tier 0 without repeating their
proofs.

**Dependency roles.**
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
locates the starts at fixed duration.
[[theory/g2_divergence/L14061_residue_coverage_in_height_intervals/_index|L14061, proof before the mark construction]]
supplies binary words excluding high competing gains.
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169]]
gives the total reciprocal mass and L14199 (2) above gives
the mass at a prescribed central duration.
[[theory/g2_divergence/L14423_first_visit_variation_by_minimum/_index|L14423, proof (6)]]
gives the strict arrival error for all positive cut sites.
Only that estimate is needed from L14423.
L14524 above gives positive visitor density in proof (5)
and summable convergence over the parent pairs in (2).

## How to verify

In the lower bound check the endpoint class at each possible
incoming odd count, allowing unlimited duration. In the upper
bound keep the duration factor until summing the octaves.
Check the clock conversion on a prefix of a surviving word
before applying (1) to both paths.

## Roadmap

The proof gives no fluctuation scale for the maximum and
no upper bound excluding a positive first-merger limit
at fixed parents.
