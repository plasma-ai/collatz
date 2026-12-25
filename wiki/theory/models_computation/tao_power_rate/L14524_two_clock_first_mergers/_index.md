---
name: theory/models_computation/tao_power_rate/L14524_two_clock_first_mergers
desc: |
  The reciprocal weight of first odd meetings at exactly n odd
  returns and 2n shortcut steps recovers the sum of squared
  escaping component densities. Two prescribed final gaps
  suffice to test for escape. Delaying contact with smaller
  starts preserves this test after shifting both counts.
tags: []
sources: []
id: L14524
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers. On positive
  odd x put g(x)=v_2(3x+1), Sx=(3x+1)/2^g(x) and
  G_j(x)=sum_(0<=i<j) g(S^i x). Components group paths meeting
  at possibly unequal dates. Write d_E for the natural density
  of component E and lambda_y for that of starts visiting odd
  y at any nonnegative date, both among all positive integers.
  Escape means tending to infinity. For p>1 the sum over escaping
  odd y of lambda_y^p-sum_(Su=y) lambda_u^p equals the sum of
  d_E^p over escaping components.
  Set c=ln(4/3)/2. For integer n>=1 take ordered pairs of odd
  starts x,x'<=2^n with G_n(x)=G_n(x')=2n, S^n x=S^n x'=y,
  u=S^(n-1)x distinct from v=S^(n-1)x', and y through S^(256n)y
  pairwise distinct. Their two odd paths through n intersect
  only at the last site. Give each pair weight 4 pi n/(c^2 x x').
  Grouped by (u,v) the weights converge in l^1 to lambda_u lambda_v
  on ordered distinct odd parents of a common escaping site,
  zero elsewhere. The total tends to the sum of d_E^2 over
  escaping components. These limits persist for any R_n>0
  tending to infinity on imposing either or both of
  max(u,v)<=R_n and max(x,x')<=(4/3)^n R_n.
  In the original sum retain only (y,u,v)=(18a+1,24a+1,96a+5),
  0<=a<=n integral. The first simultaneous T meeting is at
  2n-1. The restricted total tends to the sum of
  lambda_(24a+1) lambda_(96a+5) over integers a>=0 with
  18a+1 escaping. Its lower limit is zero iff no positive
  orbit escapes.
  Write W_n for this restricted vector indexed by a. Let H
  be the first T date reached by any smaller positive start
  at any date and B the odd count before H, both infinite
  if absent. Take integers U>=1,V>=0, A={H>U,B>V}, and
  p the natural density of A among all positive starts.
  Put alpha=log_3 2, beta=2alpha-1, l=2+ceil(max(U,V/alpha)).
  For some epsilon>0 uniformly for l<=epsilon n, p>0 and
  the following hold in l^1 over a. For i=0,1 impose A on
  both starts in W_n, replace the arrival counts (2n,n) by
  (2n+i l,n+i floor(alpha l)), retaining the same last parents,
  caps and distinctness test. Divide the weights by 4p^2 to
  obtain R_i. Then R_1=W_n+O(n^(-1/2)) and
  R_0=exp(-beta^2 l^2/(2n)) W_n+o(1). For some b>0,
  ||R_0||_1 << exp(-b l^2/n)+n(1+l)^(-16)+n^(-18).
  At l=floor(sqrt(2gamma n ln n)/beta) for fixed 0<gamma<1/2,
  n^gamma R_0=W_n+o(1). [map: shortcut T and odd return S]
status: proved
tier: 0
depends_on: [L13778, L13814, L13889, L13897, L14003, L14061, L14423, L14450]
created: 2026-12-24T03:50:03Z
updated: 2026-12-24T05:33:35Z
---

# theory/models_computation/tao_power_rate/L14524_two_clock_first_mergers

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14524_two_clock_first_mergers/_proof|_proof]]: Sum the increase of a power of visitor density on inverse trees.
At each parent cut the path at its first tilted minimum. Short
prefixes have negligible total weight. The remaining products
have a summable bound even on undetected cycles. Remove a
prescribed initial segment to compare two contact deadlines.

***

**The total weight of first odd meetings at two prescribed
counts detects escape even in the presence of additional cycles.**

## Statement

On positive integers put $T(2v)=v$, $T(2v+1)=3v+2$. For positive
odd $x$ put
$$
 g(x)=v_2(3x+1),\qquad Sx=\frac{3x+1}{2^{g(x)}},\qquad
 G_j(x)=\sum_{0\le i<j}g(S^ix).
$$
Thus $S^jx=T^{G_j(x)}x$. Paths continue through one. A component
consists of starts whose forward paths meet, allowing different
dates. Escape means tending to infinity. Write $d_E$ for the
natural density of component $E$ and $\lambda_y$ for that of
starts visiting an odd $y$ under $T$, including time zero.
Both densities count all positive integers.

For every real $p>1$,
$$
 \sum_{y\ {\rm odd,\ escaping}}
   \left(\lambda_y^p-\sum_{Su=y}\lambda_u^p\right)
       =\sum_{E\ {\rm escaping}}d_E^p.                         \tag{1}
$$
All the differences are nonnegative.

For $n\ge1$ let $\mathcal J_n$ consist of ordered pairs of
positive odd starts $x,x'\le2^n$, including multiples of three,
such that
$$
 \begin{aligned}
 G_n(x)&=G_n(x')=2n,\qquad S^nx=S^nx'=y,\\
 u&=S^{n-1}x\ne S^{n-1}x'=v,\\
 &y,Sy,\ldots,S^{256n}y\ \text{are pairwise distinct}.
 \end{aligned}
$$
The only equality $S^i x=S^j x'$ with $0\le i,j\le n$ occurs
at $i=j=n$. Put $c=\tfrac12\ln(4/3)$ and, for each ordered pair
of distinct odd parents $Su=Sv=y$, let
$$
 W_n(u,v)=\frac{4\pi n}{c^2}
   \sum_{\substack{(x,x')\in\mathcal J_n\\
             S^{n-1}x=u,\ S^{n-1}x'=v}}\frac1{xx'} .
$$
Then
$$
 \begin{aligned}
 \sum_{u\ne v,\ Su=Sv}
   \left|W_n(u,v)-\lambda_u\lambda_v
               \mathbf1_{\{Su\ {\rm escapes}\}}\right|&\longrightarrow0,\\
 \frac{4\pi n}{c^2}\sum_{(x,x')\in\mathcal J_n}\frac1{xx'}
            &\longrightarrow\sum_{E\ {\rm escaping}}d_E^2 .
 \end{aligned}                                                   \tag{2}
$$
For any positive $R_n\to\infty$ both limits hold with either
or both additional restrictions $\max(u,v)\le R_n$ and
$\max(x,x')\le(4/3)^nR_n$.

Let $\mathcal B_n$ retain from $\mathcal J_n$ only the orientation
$$
       (y,u,v)=(18a+1,24a+1,96a+5),\qquad a=0,1,\ldots,n .
$$
Here the final gaps are two and four. The first simultaneous
meeting under $T$ is at date $2n-1$. One has
$$
 \frac{4\pi n}{c^2}\sum_{(x,x')\in\mathcal B_n}\frac1{xx'}
    \longrightarrow
     \sum_{\substack{a\ge0\\18a+1\ {\rm escapes}}}
          \lambda_{24a+1}\lambda_{96a+5}.                       \tag{3}
$$
In particular no positive orbit escapes if and only if
$$
              \liminf_{n\to\infty}
                n\sum_{(x,x')\in\mathcal B_n}\frac1{xx'}=0 .     \tag{4}
$$

### Delaying contact with smaller starts

Let $W_n$ denote the vector in (3) indexed by $a$, zero
outside the specified range. Write $J_t(x)$ for the number
of odd departures in the first $t$ shortcuts. Set
$$
 H(x)=\min\{i\ge0:T^i x=T^s b,\ 1\le b<x,\ s\ge0\},
 \qquad B(x)=J_{H(x)}(x),
$$
both infinite on absence. At an odd start $B$ indexes the
first shared odd site from zero, even if the first shared
site is even. For integers $U\ge1,V\ge0$ put
$$
 A=\{H>U,\ B>V\},\qquad
 \alpha=\log_3 2,\quad \beta=2\alpha-1,\quad
 l=2+\lceil\max(U,V/\alpha)\rceil .
$$
Write $p$ for the natural density of $A$ among **all**
positive starts, which exists and is positive.

For $i=0,1$ impose $A$ on both starts in (3). Require arrival
at $y$ at the two counts
$$
            (h,j)=(2n+i l,\ n+i\lfloor\alpha l\rfloor)
$$
through the same $u,v$ at odd depth $j-1$. Keep the caps
$x,x'\le2^n$, $0\le a\le n$ and the same distinctness test
through $S^{256n}y$. Give each pair weight $\pi n/(c^2p^2xx')$
and denote the resulting vector by $R_i$. There are absolute
$\epsilon,b>0$ such that uniformly for $l\le\epsilon n$,
in absolute sum over $a$,
$$
 \begin{aligned}
 R_1&=W_n+O(n^{-1/2}),\\
 R_0&=\exp(-\beta^2 l^2/(2n))W_n+o(1),\\
 \|R_0\|_1&\ll \exp(-b l^2/n)+n(1+l)^{-16}+n^{-18}.
 \end{aligned}                                                   \tag{14}
$$
Moreover for fixed $0<\gamma<1/2$,
$$
 l=\left\lfloor\sqrt{2\gamma n\ln n}/\beta\right\rfloor
          \quad\Longrightarrow\quad n^\gamma R_0=W_n+o(1).      \tag{15}
$$

## What it says

At $p=2$ each difference in (1) counts ordered pairs of
different parents with weight $\lambda_u\lambda_v$. The two
histories in (2) reach their common odd site after exactly
$n$ odd and $n$ even departures each. Neither count is averaged.
Equation (3) keeps only one parent pair at each selected site.
Every escaping component supplies at least one such pair.

Avoiding smaller visitors puts about $\alpha l$ odd departures
in the first $l$ steps. Restoring these steps and departures
to the arrival counts preserves the escape test. Holding the
original counts fixed instead gives a vanishing weight whenever
$l/\sqrt n\to\infty$, even after dividing by the two survival
probabilities. Thus that vanishing gives no upper bound in (4).
At the scale in (15) a bound $o(n^{-\gamma})$ along a subsequence
for the total of $R_0$ would suffice.

## What it does not give

The proof gives no upper estimate establishing (4). By (2),
discarding every fixed parent pair eventually would give a
zero limit even in the presence of escape. The test leaves
additional cycles undecided.

Testing only for a return to $y$ would miss entry into a cycle
elsewhere. For example $25$ and $101$ have common odd image $19$,
whose odd path runs through $29,11,17,13,5,1$. It never returns
to $19$. Both parents are nonperiodic and prime to three, so
the fixed-parent calculation in the [proof](_proof.md) would
give this pair positive limiting weight under that weaker test.

## What was on file and what is new

Equation (1) is also a consequence of the threshold count in
[[theory/models_computation/tao_power_rate/L14411_threshold_counts_for_visitor_densities/_index|L14411 (1)]].
On escaping components integrate its signed count against
$p t^{p-1}\,dt$ on $(0,1)$. At most $2/t$ terms of magnitude
one occur, so the integral converges absolutely for $p>1$.
For each odd $y$ sum the resulting shortcut differences along
$y,2y,4y,\ldots$. The even edges telescope. The remaining
visitor density at $2^k y$ is
$\lambda_y-\sum_{Su=y,\ g(u)\le k}\lambda_u$, tending to zero
by (6) in the proof. This leaves exactly the odd difference
in (1).

The local limit at one fixed odd parent $u$ already follows
from [[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index|L14199 (2)]]
for the singleton $\{u\}$. Its $F_u(h,j)$ sums $1/x$ over all
starts first reaching $u$ at date $h$ with $j$ odd departures.
Take $j=n-1$, $h=2n-g(u)$. In its notation $b/\gamma=2n+O_u(1)$
at both $h$ and $h-1$, so the Gaussian arguments tend to zero.
An even start first reaches $u$ after one initial halving and
a first visit from its half. Subtracting these starts gives
$$
 \sqrt{4\pi n}\left(F_u(h,j)-\tfrac12 F_u(h-1,j)\right)
                         \longrightarrow c\lambda_u .
$$
This fixed-target comparison precedes the test on the future.

[[theory/models_computation/tao_power_rate/L13905_first_entries_and_competing_parents/_index|L13905 (2)]]
already keeps both counts at first visits through different
odd parents. It uses weights $\sqrt b\,A/x$ on
$[2^b,2^{b+1})$ in a prescribed class modulo $A$, allowing
the counts, interval and class to vary by parent. The sum of
$C(u)C(v)$ over distinct ordered parents of $y$ is at most
$2C_y F_y$, summable over $y$ by its power bound below one.
That estimate uses the finite-place rational Subspace Theorem
and the integer checks of L13886. Here the proof obtains
summable domination after discarding short strict prefixes
and identifies the limiting mass of each pair directly.

[[theory/models_computation/tao_power_rate/L14361_increments_of_the_reciprocal_square/_index|L14361 (4)]]
counts different shortcut parents after contracting detected
cycles. Its limit includes every component.
[[theory/models_computation/tao_power_rate/L14365_filtered_histograms_at_two_odd_depths/_index|L14365 (3)]]
recovers a sum of cubes for escaping components. A corrected
size interval there selects the duration separately at each
terminal, and the paths may already have met.
[[theory/g2_divergence/L14447_sharp_meeting_lag_at_a_middle_minimum/_index|L14447 (1)]]
selects two branches with central counts for a meeting nine
steps before a prescribed middle minimum. Here the distinct
parents are odd, the two counts are common to all terminals
and the limit holds in absolute sum over the parent pairs.
The [[research/models_computation/tao_power_rate/meeting_time_densities|comparison by meeting lags]]
uses pairs with a common parameter and groups cycle densities
by period.
[[theory/models_computation/tao_power_rate/L14523_first_visit_moment_increments/_index|L14523 (1), (4)]]
recovers the same sum of squares from differences of first-visit
moments. Its parent sum includes a correction for first repeats
and a moving cutoff on the starts. Here the two counts are fixed
and the limit separates the individual parent pairs.

[[theory/g2_divergence/L14450_unrestricted_first_contact_records/_index|L14450 (2)]]
controls the absolute error in the first contact record in an
octave. L13905 (2) permits prescribed starting digits. Here (14)
conditions each path on two contact deadlines with unrestricted
visiting time. It compares the resulting weights at two choices
of the exact arrival counts, including exponentially rare delays.

**The search behind "new".** The search on 2026-12-24 covered
the ledger, theory and research pages and library cards. Terms
included “first merger”, “first odd meeting”, “distinct parents”,
“reciprocal square”, “filtered histogram”, $G_n(x)=2n$, $24a+1$
and $96a+5$. The comparison concerns the corpus only. There was
no literature search.

## Standing

Author-recorded at tier 0. The statement and argument come
from working notes on first odd meetings. A separate GPT-family
reader checked the transfer and the final gaps in (1) to (4). Independence
from the writers of the notes and the card author is unverified.
The card author derived the tree sum, the transfer at both
counts and the two-gap criterion in the [proof](_proof.md).
The strict arrival estimates and the law of tilted minima
are taken at tier 0 without repeating their proofs.
The comparisons with L13905, L14199 and L14411 are separate from
the proof.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]]
identifies component densities with masses of tilted minima.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1) and proof §§3 to 5]]
gives positive strict densities at odd units and the normalization
of the odd rows.
[[theory/g2_divergence/L14003_odd_and_shortcut_counts/_index|L14003, proof §§2 and 3]]
gives the cut formula and conservation of visitor density at
nonperiodic odd sites.
[[theory/g2_divergence/L14423_first_visit_variation_by_minimum/_index|L14423, proof (6)]]
supplies the absolute tail of the strict arrival errors,
including at periodic terminals.
For (14) and (15),
[[theory/g2_divergence/L14061_residue_coverage_in_height_intervals/_proof|L14061, the shared sample estimate]]
gives the lower count before first contact.
[[theory/g2_divergence/L14450_unrestricted_first_contact_records/_proof|L14450, proof §§1 to 3]]
gives the word count and the cost of truncating the visiting time.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds the range of possible starts.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
removes a prescribed ternary class while retaining both counts.

## How to verify

Check that the density at a strict cut counts initial halvings
while the two paths in (2) start odd. In the [proof](_proof.md)
bound the contribution of short prefixes before summing over
parents. For a long cycle check disjointness using unrestricted
strict prefixes at each retained cut. In (3) count the indicated
orientation only. In (14) check the initial halvings after the
prescribed prefix, the sign of the displacement and summability
over parents before scaling the error in (15).

## Roadmap

The missing estimate in (4) concerns fixed parents as well as
growing ones. A bound $o(1/n)$ for the unscaled restricted
sum along any unbounded subsequence would exclude escape.
