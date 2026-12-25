---
name: theory/models_computation/tao_power_rate/L14550_first_odd_mergers_of_neighbors
desc: |
  For neighboring starts the ordered parents at the first
  odd merger carry a joint law of both visit times and odd
  counts. Requiring a low visit on each path loses at most
  a power of the threshold in the limit. The total mass
  detects escape but its vanishing is open.
tags: []
sources: []
id: L14550
statement: |
  Assume the finite-place rational Subspace Theorem and the
  three integer vector bounds of L14098. Use positive shortcut
  T(2v)=v, T(2v+1)=3v+2, odd return S and Z_t=(T^t,J_t)
  with J_t counting odd departures before t. Put theta=log_2 3,
  gamma=1-theta/2. For integer b tending to infinity draw x
  uniformly in [2^b,2^(b+1)) and use x,x+1 in that order.
  Condition on unequal Z_(5b). Observe floor(b/2) through 5b
  inclusive. Retain a pair if neither observed path repeats a
  site and exactly one common odd site y has distinct observed
  immediate odd predecessors u,v. Other common odd sites are
  allowed. At y record each date h and count j as
  A=gamma^(3/2)(h-b/gamma)/(theta sqrt b)
  and B=gamma^(3/2)(j-b/(2 gamma))/sqrt b. For each bounded
  continuous test on (A_1,B_1,A_2,B_2) the retained subprobability
  integrals grouped by (u,v) converge in l1 to the integral on
  (a,a,c,c) with density 2|a-c|exp(-2a^2-2c^2)/sqrt(pi) in a,c
  times lambda_u lambda_v if u!=v and Su=Sv escapes, zero otherwise.
  Here lambda_u is the density of all positive starts visiting u.
  Total retained mass tends to the sum of squared densities of
  escaping components under meetings at arbitrary dates.
  For each fixed integer D>=2 requiring both paths to visit
  below D during observation through their own visit to y
  costs O(D^(s-1)) in conditional upper limit for some fixed
  s<0.906311. Outside at most 2 floor(D/2)-1 odd sites y the
  resulting conditional mass tends to zero.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13889, L14098, L14130, L14131, L14401, L14423]
created: 2026-12-24T06:25:07Z
updated: 2026-12-24T07:26:11Z
---

# theory/models_computation/tao_power_rate/L14550_first_odd_mergers_of_neighbors

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14550_first_odd_mergers_of_neighbors/_proof|_proof]]: Transfer the fair pair of counts to two fixed visits.
Sum over inverse levels to exhaust the parent masses.
First entry to one path controls the loss from demanding
a small site on the other path before the merger.

***

**At the first odd merger of two neighboring paths, the two
arrival dates and their odd counts have the same limiting
law for every ordered pair of parents of positive limiting
mass.**

## Statement

Assume the finite-place rational Subspace Theorem and the
three integer vector bounds of L14098. On positive integers use
$T(2v)=v$, $T(2v+1)=3v+2$. For odd $u$ put
$g(u)=v_2(3u+1)$ and $Su=(3u+1)/2^{g(u)}$. Write
$Z_t(x)=(T^t x,J_t(x))$ with $J_t$ counting odd departures
strictly before date $t$. Put
$$
 \theta=\log_2 3,\qquad \gamma=1-\theta/2 .
$$
Let $\lambda_u$ be the natural density among all positive
integers of starts ever visiting $u$, counting time zero.
Group orbits meeting at possibly unequal dates into components.
Write $d_E$ for the natural density of a component $E$.
Escape means tending to infinity.

For an integer $b$ tending to infinity, take $x$ uniform on
the integers of $[2^b,2^{b+1})$. Use $x,x+1$ in that order,
without clipping. Condition on unequal $Z_{5b}$ and denote
this conditional law by $\Pr_b$. The conditioning event
has probability of order $b^{-1/2}$.

Observe both paths from $\lfloor b/2\rfloor$ through $5b$
inclusive. Retain a pair on the event $R$ that each path
separately has no repeated site during observation and
exactly one common odd site $y$ has two distinct immediately
preceding odd sites $u,v$, both observed. Thus $Su=Sv=y$.
Other common odd sites with identical predecessors are
allowed. There can be a common even site before $y$.

For path $i=1,2$ write $h_i$ for its date at $y$ and $j_i$
for its odd count there, both measured from date zero. Set
$$
 \begin{aligned}
 A_i&=\frac{\gamma^{3/2}}{\theta\sqrt b}(h_i-b/\gamma),\\
 B_i&=\frac{\gamma^{3/2}}{\sqrt b}(j_i-b/(2\gamma)).
 \end{aligned}
$$
Put $w_{uv}=\lambda_u\lambda_v$ for distinct odd $u,v$
with $Su=Sv$ escaping and zero for all other odd pairs.
For each bounded continuous real function $f$ on $\mathbb R^4$,
let $I_b(u,v)$ be its integral on $(A_1,B_1,A_2,B_2)$
restricted to $R$ with these ordered parents under $\Pr_b$,
without further normalization. Then
$$
 \begin{aligned}
 \sum_{u,v}|I_b(u,v)-w_{uv}I(f)|&\longrightarrow0,\\
 I(f)&=\int_{\mathbb R^2} f(a,a,c,c)
         \frac{2|a-c|}{\sqrt\pi}e^{-2a^2-2c^2}\,da\,dc,\\
 \Pr_b(R)&\longrightarrow \sum_{E\text{ escaping}}d_E^2 .
 \end{aligned}                                               \tag{1}
$$

For integer $D\ge2$ let $R_D$ additionally require each
path to visit a site below $D$ during observation through
its own visit to $y$ inclusive. There is a fixed $s<0.906311$
such that for each fixed $D$ some set $Y_D$ of at most
$2\lfloor D/2\rfloor-1$ odd sites satisfies
$$
 \begin{aligned}
 \limsup_{b\to\infty}\Pr_b(R\setminus R_D)&\ll D^{s-1},\\
 \Pr_b(R_D,\ y\notin Y_D)&\longrightarrow0 .
 \end{aligned}                                               \tag{2}
$$

## What it says

In the probability density in (1), $a+c$ and $c-a$ are
independent with densities $e^{-z^2}/\sqrt\pi$ and
$|z|e^{-z^2}$ respectively, by change of variables.
For any fixed $0<r<t$, retaining only $r<B_2-B_1<t$
therefore multiplies the limiting mass by
$(e^{-r^2}-e^{-t^2})/2$. A zero lower limit even with
this further restriction would exclude every escape.

## What it does not give

The clocks converge against continuous tests. Only the
parent coordinates have convergence in absolute sum.
The site count in (2) gives neither a height bound on
those sites nor a deadline for finding them.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
gives a product law for finite landing labels on permanent
disagreement.
[[theory/models_computation/tao_power_rate/L14417_sharp_deadlines_for_neighboring_visits/_index|L14417]]
gives a deadline to witness an intersection.
The two-starts paper already gives both counts on separate
fair paths. Here the observation identifies the two parents
at the actual odd merger, both centered clocks there and
the loss from requiring two low visits.

**The search behind this comparison.** The comparison covered
the two-starts paper and the claims on neighboring visits,
permanent disagreement, first visits by minimum and collisions
on two clocks. It makes no outside priority claim.

## Standing

Author-recorded at tier 0. The [proof](_proof.md) uses the
following inputs at their stated standing.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_proof|L14401 §§1 to 3]]
transfers counted states to a restart and gives separated
labels.
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
bounds fluctuations of the remaining times, and
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
translates times to counts.
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
supplies finite target and component densities.
[[theory/g2_divergence/L14423_first_visit_variation_by_minimum/_index|L14423]]
bounds first-entry variation with the image exponent of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]].
The finite-place input enters the label comparison and the
image bound. The vector checks enter the latter.

## How to verify

Check the scale of the fair counts and the unconditional
restart error before conditioning. Use fixed visits before
exhausting the parent pairs. In (2) keep the second path
fixed until the first-entry estimate has been summed.

## Roadmap

An upper bound making the retained mass vanish on a
subsequence would settle the escape question. The limiting
law allows both orders of arrival at any fixed
parent pair of positive limiting mass.
