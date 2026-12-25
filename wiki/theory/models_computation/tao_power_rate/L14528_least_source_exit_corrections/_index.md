---
name: theory/models_computation/tao_power_rate/L14528_least_source_exit_corrections
desc: |
  Take the least start for each first exit from a height cut.
  Its product loss summed over exits has a computable boundary
  term and an excess detecting escape. Requiring no earlier
  smaller visitor removes the boundary term at a sharp order.
  A power upper error without this restriction is equivalent
  to polynomial peak bounds, allowing cycles.
tags: []
sources: []
id: L14528
statement: |
  On positive integers take T(2u)=u, T(2u+1)=3u+2. For integer
  B>=2 group the starts through B that leave [1,B] by their
  first site above B. For each group G take its least start m_G,
  exit time t, exit site y and odd departure count J through
  that step. Sum l_G=1-m_G 3^J/(2^t y) over groups to give S_B.
  For each full escaping component E under eventual meeting
  at arbitrary dates let m_E be its minimum and q_E the product
  of 3z/(3z+1) over all odd sites on its orbit from m_E.
  Then L=sum_E (1-q_E) is finite with 1-q_E>1/(3m_E+1).
  There is a computable C>=ln(3/2)/6 such that S_B tends to C+L.
  For each fixed 0<gamma<=1/4, S_B=C+sum_(m_G<=B^gamma) l_G
  +O_gamma(B^(-c_gamma)) for some c_gamma>0. An upper bound
  S_B<=C+O(B^(-a)) for some a>0 holds iff sup_i T^i x=O(x^A)
  uniformly in positive x for some A>0, allowing cycles.
  Put H(x)=min{i>=0:T^i x=T^s z for some 1<=z<x,s>=0}, with
  empty minimum infinite. Restrict S_B to H(m_G)>k. For fixed
  integers k>=1 the limit is L+C_k, where C_k is comparable
  to 2^(-eta k)/k with absolute constants and eta=1-H_2(log_3 2)
  for binary entropy in bits. For any integers k=k(B) tending
  to infinity the limit is L, also for any selection containing
  all groups with H(m_G)>k and contained in the groups with
  T^i m_G>=m_G through i=k. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14061, L14450]
created: 2026-12-24T03:51:10Z
updated: 2026-12-24T03:51:39Z
---

# theory/models_computation/tao_power_rate/L14528_least_source_exit_corrections

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14528_least_source_exit_corrections/_proof|_proof]]: Sum the losses on disjoint paths, keeping their last steps
separate. Count the least sources by inverse words. For fixed
protection use the walk maximum on surviving words.

***

**The product loss along one path per first exit detects escape
after subtraction of a computable constant.** A growing deadline
for avoiding smaller visitors removes the constant.

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. At integer
$B\ge2$ keep the starts in $[1,B]$ that leave this interval and
group them by their first site $y>B$. Write $m_G$ for the least
start of a group $G$. Let $t$ be its first exit time and $J$
the number of odd departures at dates $0,\ldots,t-1$. Put
$$
 \ell_G=1-\frac{m_G3^J}{2^t y},\qquad S_B=\sum_G\ell_G.
$$
Two starts are in the same full component if their orbits meet,
allowing different dates. For each component $E$ whose orbits
escape to infinity write $m_E=\min E$ and put
$$
 q_E=\prod_{\substack{i\ge0\\T^i m_E\ {\rm odd}}}
       \frac{3T^i m_E}{3T^i m_E+1},\qquad L=\sum_E(1-q_E).
$$

**Limit.** There is a computable $C\ge\ln(3/2)/6$ such that
$$
 S_B\longrightarrow C+L,\qquad L<\infty,\qquad
                 1-q_E>\frac1{3m_E+1}.                         (1)
$$
In particular $S_B\to C$ exactly when no positive orbit escapes.

**First contact.** Define
$$
 H(x)=\min\{i\ge0:T^i x=T^s z\text{ for some }1\le z<x,\ s\ge0\},
$$
with empty minimum infinite. Let $\alpha=\log_3 2$ and
$\eta=1-H_2(\alpha)$, where $H_2$ is binary entropy in bits.
For fixed integer $k\ge1$,
$$
 \sum_{G:\ H(m_G)>k}\ell_G\longrightarrow L+C_k,\qquad
                   C_k\asymp 2^{-\eta k}/k                      (2)
$$
with absolute comparison constants. For **any** integers
$k=k(B)\to\infty$ this sum tends to $L$. The latter conclusion
holds for any selection containing all groups with $H(m_G)>k$
and contained in those with $T^i m_G\ge m_G$ for $0\le i\le k$.
For example one may test just the finitely many pairs $i,s\le k$.

**Power error.** For each fixed $0<\gamma\le1/4$ there is
$c_\gamma>0$ with
$$
 S_B=C+\sum_{G:\ m_G\le B^\gamma}\ell_G
                    +O_\gamma(B^{-c_\gamma}).                  (3)
$$
There exists $a>0$ with $S_B\le C+O(B^{-a})$ if and only if
there exists $A>0$ with $\sup_{i\ge0}T^i x=O(x^A)$ uniformly
in positive integers $x$.

## What it says

The constant comes from exits reached in bounded time followed
by a limit in the time bound. Optimizing the starting site
keeps the additive offsets even in that limit. The remaining
loss charges each escaping component once, regardless of how
many pieces of it occur at a cut.

## What it does not give

The estimates do not bound the contribution from small exiting
minima by a quantity tending to zero. The peak condition allows
additional cycles. Equation (2) takes the box limit at fixed
deadline and gives no relative error for a growing deadline.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13824_reciprocal_minima_at_a_cut/_index|L13824]]
already splits the sum of reciprocal minima into a computable
boundary contribution and a full graph term. Its rate criterion
at infinity also requires convergence to one. Here the loss
uses the entire path from the minimum to the exit. A fixed
cycle contributes nothing to the excess. The proof gives the
order of the boundary term after imposing first contact.

[[theory/g2_divergence/L14029_polynomial_peaks_after_a_low_visit/_index|L14029, Peaks]]
also characterizes polynomial peaks while allowing cycles.
It tests decay of the sum or maximum after a low visit at
fixed counts. Here the unrestricted sum of losses requires
a positive boundary subtraction.

[[theory/models_computation/tao_power_rate/L13825_entropy_of_cut_components/_index|L13825]]
uses entropy and
[[theory/models_computation/tao_power_rate/L14187_mass_of_stopped_components/_index|L14187]]
uses reciprocal group masses.
[[theory/models_computation/tao_power_rate/L14398_odd_exit_groups_and_merger_sizes/_index|L14398]]
counts the odd inverse tree.
[[theory/models_computation/tao_power_rate/L14323_common_cover_for_stopped_corrections/_index|L14323]]
uses the same stopped product to count occupied cells over
all starts. The full product occurs in
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_proof|L14316, proof §4]].

**The search behind "new".** The comparison covered those
statements and a search in theory and research for least source
corrections, protected exits or minima and first exit losses.
It concerns the statistic and the first contact order only.
No literature search was made.

## Standing

Proved at tier 0. The card author derived the least path and
first contact arguments in working notes. A separate GPT-family
reader checked them and supplied the quantitative cutoff and
the reduction of the survival bound to the two inputs below.
The card author derived these steps again in the [proof](_proof.md).
No independent verification is claimed.

**Dependency roles.**
[[theory/g2_divergence/L14450_unrestricted_first_contact_records/_index|L14450 (1), (2)]]
gives the comparison record and its absolute error on octaves.
[[theory/g2_divergence/L14061_residue_coverage_in_height_intervals/_index|L14061]]
gives the lower bound for the unrestricted survivor sample
and its proof (2a) gives the centered walk estimate. We use
only these elementary parts, taken at tier 0. The unfiltered
and growing deadline arguments are self-contained.

## How to verify

Check disjointness including exit labels, the tie in the inverse
tree and the two truncations of the loss. For (2) keep the
shortest visitor at the first reference date when removing the
visitor cutoff. In (3) check the ordering of slopes at growing
depth and the threshold widths for integer exits.

## Roadmap

An upper bound $\liminf_B S_B\le C$ would exclude escape.
Additional cycles require a separate test.
