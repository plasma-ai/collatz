---
name: theory/models_computation/tao_power_rate/L14321_frequencies_and_count_residues_at_a_hidden_date
desc: |
  For harmonic sampling and a hidden shortcut date, the first
  input harmonic has a Gaussian profile in the frequency of
  the odd count. Its amplitude detects escape. With the full
  input, count residues also detect additional cycles.
tags: []
sources: []
id: L14321
statement: |
  On positive integers use T(2v)=v, T(2v+1)=3v+2, binary logs,
  theta=log 3, gamma=1-theta/2, chi(w)=exp(2 pi i w) and
  ||w|| the distance to an integer. For integers b tending to
  infinity draw X in [2^b,2^(b+1)) with mass proportional to
  1/X and independently hide a uniform integer t in [5b,6b).
  Put Y=T^t X and J the number of odd departures in t steps.
  Let e be the natural density of escape and p_C the natural
  density of the basin of cycle C with k_C odd departures per
  least lap. For some constant A between e cos(1451 pi/(10000 ln 2))
  and e, uniformly in real a,
  sum_y |E[1_(Y=y) chi(aJ+log X)]| =
  A exp(-pi^2 b ||a-theta||^2/(2 gamma^3))+o(1).
  For integral m>=2 put Z=J mod m, I_b(m) the conditional
  mutual information in bits of X and Z given Y.
  For fixed m, I_b(m) tends to e log m plus the sum over cycles
  C of p_C log gcd(m,k_C). For every m=m_b tending to infinity,
  I_b(m)/log min(m,sqrt b) tends to e. If also m=o(sqrt b)
  and every fixed positive integer eventually divides m, the
  expected total variation distance between the laws of Z given
  (X,Y) and given Y tends to e plus the sum over cycles C of
  p_C(1-1/k_C). This last limit vanishes iff all starts reach 1,
  equivalently iff I_b(m) tends to zero for every fixed prime m.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13790, L13889, L13904, L14024]
created: 2026-12-23T00:42:50Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14321_frequencies_and_count_residues_at_a_hidden_date

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14321_frequencies_and_count_residues_at_a_hidden_date/_proof|_proof]]: Rotate the log input while shifting the hidden date and
the prefix length together. The resulting count shift
controls both frequencies and residues. A stopped fair
walk gives the shape at the exceptional frequency.

***

**At a hidden date the first harmonic of the input logarithm
detects escape in a frequency interval of width $b^{-1/2}$.
Count residues with the full input also detect extra cycles.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Write
$J_t(x)$ for the number of odd terms $T^i x$ with $0\le i<t$.
Logarithms are binary except for $\ln$. Put
$$
 \theta=\log 3,\qquad \gamma=1-\theta/2,\qquad
 \chi(w)=\exp(2\pi i w),\qquad
 \|w\|=\min_{j\in\mathbb Z}|w-j| .
$$
For positive integers $b$ tending to infinity draw an integer
$X$ in $[2^b,2^{b+1})$ with mass proportional to $1/X$.
Independently draw a uniform integer $t$ in $[5b,6b)$.
Keep $t$ hidden and put $Y=T^t X$, $J=J_t(X)$.

Group starts into components by meeting at arbitrary dates.
Let $p_C$ be the natural density of component $C$, and $e$
the sum for escaping components, where the path tends to
infinity. For each cyclic component let $k_C$ count odd
departures in one least shortcut lap.

**Moving frequency.** There is a constant $A$ with
$e\cos(1451\pi/(10000\ln 2))\le A\le e$ such that uniformly
over $a\in\mathbb R$,
$$
 \begin{aligned}
 P_b(a)&=\sum_y\left|\mathbb E
        [\mathbf1_{\{Y=y\}}\chi(aJ+\log X)]\right|\\
       &=A\exp\left(-\frac{\pi^2 b\|a-\theta\|^2}{2\gamma^3}\right)
          +o(1).
 \end{aligned}                                                   \tag{1}
$$
The [proof](_proof.md) identifies $A$ by the limiting product
corrections on the individual escaping components.

**Count residues.** For integers $m\ge2$ put $Z=J\bmod m$ and
$I_b(m)=H(Z\mid Y)-H(Z\mid X,Y)$ in bits. For fixed $m$,
$$
 \lim_b I_b(m)=e\log m+
           \sum_{C\ \mathrm{cyclic}}p_C\log\gcd(m,k_C).         \tag{2}
$$
For every sequence $m=m_b\to\infty$,
$$
 \frac{I_b(m)}{\log\min(m,\sqrt b)}\longrightarrow e .          \tag{3}
$$
If also $m=o(\sqrt b)$ and every fixed positive integer
eventually divides $m$, then
$$
 \mathbb E\,d_{\mathrm{TV}}\bigl(
   \mathcal L(Z\mid X,Y),\mathcal L(Z\mid Y)\bigr)
 \longrightarrow e+\sum_{C\ \mathrm{cyclic}}p_C(1-1/k_C).       \tag{4}
$$
Here total variation is half the sum of absolute differences.
For example, take the largest factorial at most $b^{1/4}$ for
all large $b$. Vanishing of (4), or vanishing of (2) for every
fixed prime $m$, is equivalent to all positive starts reaching one.

## What it says

For any integer denominators $q=q_b\ge1$, (1) gives
$$
 \max_{j\in\mathbb Z} P_b(j/q)=
 A\exp\left(-\frac{\pi^2 b\|q\theta\|^2}{2\gamma^3 q^2}\right)+o(1)
$$
by choosing the nearest grid point. Every fixed denominator
misses the peak since $\theta$ is irrational. Along denominators
$q\to\infty$ with $\|q\theta\|\le1/q$, taking $b=q^4$ gives
a lower bound $A\exp(-\pi^2/(2\gamma^3))+o(1)$. Taking
$b=o(q^4)$ with $b\to\infty$ recovers $A$.

## What it does not give

Neither the amplitude nor the residue limits are shown to
vanish. Formula (3) alone leaves every cycle possible.
The cyclic terms in (2) and (4) use the count on the least
lap, which can differ from the shortcut period.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14024_three_bits_and_the_odd_count/_index|L14024]]
keeps three leading input bits at the same hidden date with
uniform starts. L14084 studies endpoint masses at prescribed
dates. L14091 and L14092 sample at odd returns. L14176 controls
dyadic characters at a fixed number of steps. Here the input
weight is harmonic, the frequency multiplies the odd count,
and the absolute value in (1) is taken separately at each
endpoint. Equations (2) through (4) retain the full start.

**The search behind this comparison.** On 2026-12-23 the
comparison covered the claim ledger and related theory,
research and library pages on hidden dates, count residues,
conditional information and harmonic sampling. It makes no
claim of priority.

## Standing

Proved at tier 0, recorded by Plasma AI. The result comes from
working notes on odd counts at hidden dates. Two Astra readers
independent of the writers and the card author checked the
harmonic shift, the peak and the two information limits. One
also checked the bounded distance test. The card author derived
the proof from the inputs below, using their stated estimates
and indicated proof sections at tier 0. The underlying proofs
and finite product checks were not repeated. These readings
confer no verification tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives component densities and their countable sum.
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790, proof Section 1]]
compares one step with a fair bit and a fresh uniform start,
keeping the adjusted count.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
supplies the log product bound before its second cut and
the finite checks used for the lower bound on $A$.
[[theory/models_computation/tao_power_rate/L13904_matching_two_intervals/_index|L13904, proof (6) and (8)]]
bounds the correction from large sites and gives the limiting
correction law on one escaping component.
[[theory/models_computation/tao_power_rate/L14024_three_bits_and_the_odd_count/_index|L14024, proof Sections 1 through 3]]
gives early entry on a fixed cyclic component, comparison of
endpoint laws on escape and comparison at arbitrary fixed
input cutoffs on a cycle.

## How to verify

Check the factor from partial summation when the cutoff
changes, the sign of the frequency shift and the centering of
the stopped count. For (3) compare the information from late
entries with the actual denominator even for slowly growing
$m$. No new finite computation is used.

## Roadmap

A proof of cancellation at $a=\theta$ would exclude escape.
A proof that (4) vanishes would also exclude every additional
cycle. Both estimates remain open.
