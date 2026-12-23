---
name: theory/models_computation/tao_power_rate/L14440_boundary_regularity_of_critical_odd_counts
desc: |
  At any one nonzero point of either boundary ray, a pointwise
  Lipschitz bound on the critical odd count profile is equivalent
  to finiteness of positive cycles. So is local boundedness of
  the smoothed count ratio from inside the sector.
tags: []
sources: []
id: L14440
statement: |
  On positive integers take T(2u)=u, T(2u+1)=3u+2 and let J_N
  count odd departures before N. Set gamma=1-log_2(3)/2.
  For positive integers b put N=floor(b/gamma) and take X
  uniform in 1,...,2^b. For real z>0 let F(z) be the limit of
  Pr(2 J_N(X)<=N-z sqrt(N)) as b tends to infinity.
  Separately let positive integers k tend to infinity, take Y
  uniform in 1,...,2^floor(gamma k) and U independent with law
  Bin(s,1/2) for positive integers s tending to infinity with
  s=o(k). Set n=k+s and j=floor((n-z sqrt(k))/2). Let R(z)
  be the limit of Pr(J_k(Y)+U=j)/(2^(-n) binom(n,j)).
  Both limits exist and extend holomorphically to the sector
  z nonzero, |arg z|<pi/4, where R=-F'/phi for the standard
  normal density phi. F extends continuously to both open rays.
  With finitely many positive cycles F and R extend to entire
  functions. With infinitely many cycles, for each sigma in
  {-1,1} and r>0 the trace f_sigma(r)=F(r exp(sigma i pi/4))
  fails |f_sigma(r+h)-f_sigma(r)|=O(|h|) for real h tending
  to zero. F has no holomorphic continuation there and R is
  unbounded on the intersection of the sector with every disk
  centered there. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13782, L13790, L14364]
created: 2026-12-23T03:05:52Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14440_boundary_regularity_of_critical_odd_counts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14440_boundary_regularity_of_critical_odd_counts/_proof|_proof]]: Disjoint visitors give a lower bound on each basin density.
The resulting frequency gaps isolate a term of an absolutely
convergent series. Transfer to the two boundary rays and
identify the smoothed ratio with a normalized derivative.

***

**Regularity at one nonzero boundary point of the critical
odd count profile detects finiteness of the positive cycles.**
The same test works by bounding the smoothed local count ratio
near that point.

## Statement

Let $T(2u)=u$ and $T(2u+1)=3u+2$ on the positive integers. Write
$J_N(x)$ for the number of odd $T^i x$ with $0\le i<N$. Set
$\theta=\log_2 3$, $\gamma=1-\theta/2$. Define two functions
for fixed real $z>0$.

For each positive integer $b$ put $N=\lfloor b/\gamma\rfloor$
and draw $X$ uniformly from $1,\ldots,2^b$. Put
$$
 F(z)=\lim_{b\to\infty}\Pr(2J_N(X)\le N-z\sqrt N).
$$
Separately, for each positive integer $k$ draw $Y$ uniformly
from $1,\ldots,2^{\lfloor\gamma k\rfloor}$. Take independent
$U\sim\operatorname{Bin}(s,1/2)$ with positive integers $s=s(k)$
tending to infinity and $s=o(k)$. Put
$$
 n=k+s,\qquad j=\left\lfloor\frac{n-z\sqrt k}{2}\right\rfloor,
 \qquad
 R(z)=\lim_{k\to\infty}
       \frac{\Pr(J_k(Y)+U=j)}{2^{-n}\binom nj}.
$$
Both limits exist and have holomorphic extensions to
$\Omega=\{z\ne0:|\arg z|<\pi/4\}$. Throughout $\Omega$,
$$
 R(z)=-F'(z)/\phi(z),\qquad
 \phi(z)=e^{-z^2/2}/\sqrt{2\pi}.
$$
The function $F$ extends continuously to both open rays bounding
$\Omega$. For $\sigma\in\{-1,1\}$ and $r>0$ write
$\zeta=r e^{\sigma i\pi/4}$ and $f_\sigma(r)=F(\zeta)$.

With finitely many positive cycles, $F$ and $R$ extend to entire
functions. With infinitely many, at every such $\zeta$ the bound
$$
        |f_\sigma(r+h)-f_\sigma(r)|=O(|h|)
                 \qquad(h\to0,\ h\in\mathbb R)
$$
fails. No holomorphic continuation of $F$ across $\zeta$ exists,
and $R$ is unbounded on $\Omega\cap\{|z-\zeta|<\epsilon\}$
for every $\epsilon>0$.

## What it says

The trace test needs only differences from a single fixed point.
The [proof](_proof.md) isolates a frequency using the separation
of distinct rational odd fractions. A lower bound for the basin
density at each fraction forces an increment too large for the
test if the mixture has infinitely many scales.

## What it does not give

No estimate here establishes regularity at any point. Unboundedness
in a neighborhood does not assert divergence along a prescribed
approach. The analytic conclusions apply to the limits taken on
the real axis. Cycles with the same odd fraction contribute only
their combined basin density. Finiteness would still allow extra
cycles and escaping orbits.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13791_critical_gap_intervals/_index|L13791]]
tests boundedness near zero for a different profile of gap counts.
[[theory/models_computation/tao_power_rate/L14193_two_inverse_tests_for_extra_cycles/_index|L14193]]
uses a sum of inverse means and
[[theory/models_computation/tao_power_rate/L14207_balanced_counts_summed_over_terminal_sites/_index|L14207]]
uses a reciprocal sum at a balanced count to test finiteness.
[[theory/g2_divergence/L14052_cycle_densities_from_fixed_differences/_index|L14052]]
recovers the grouped densities from fixed differences.
The natural boundary in
[[theory/g2_divergence/L14153_natural_boundary_of_an_escaping_orbit/_index|L14153]]
belongs to the state series of an individual escape. Here the
two rays concern distributions averaged over starts. Every
nonzero point on either ray gives both tests for finiteness.

**The search behind "new".** On 2026-12-23 the comparison covered
the ledger, theory, research and library pages for critical odd
counts, $\Phi(-z/a)$, fair suffixes, boundary rays, $\pi/4$
and pointwise Lipschitz bounds. No outside literature search
was made.

## Standing

Proved, tier 0. The statement and argument come from working notes
on the critical count profile and a comparison with the smoothed
ratio. Two Astra readers separate from the writer and the card's
author checked the frequency isolation, trace transfer and ratio
test. The card's author derived the weight estimate, separation
and both tests using the following tier 0 results as stated,
without rederiving their proofs. No independent verification
record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790 (1)]]
gives the real lower tail and its basin weights.
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
at zero prescribed ternary digits bounds visits to each
off-cycle predecessor from below.
[[theory/models_computation/tao_power_rate/L14364_local_odd_counts_with_a_fair_suffix/_index|L14364 (2)]]
identifies the real ratio limit for every diverging sublinear
fair suffix.

## How to verify

Check the shortcut period in the lap product and the use of
individual basin densities before grouping equal fractions.
In the Fourier integral include frequency zero in the gap.
Differentiate the difference in Section 3 only inside the
half disk, then take the trace. In Section 4 check both
the reciprocal scale and the normalizing density.

## Roadmap

An independent regularity bound at one nonzero point in either
test would establish finiteness. Uniqueness of the positive
cycle and exclusion of escape require further arguments.
