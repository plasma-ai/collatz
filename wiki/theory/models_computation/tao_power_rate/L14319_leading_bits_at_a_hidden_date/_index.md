---
name: theory/models_computation/tao_power_rate/L14319_leading_bits_at_a_hidden_date
desc: |
  For a hidden date between 5b and 6b, the information the odd
  count adds to the endpoint about r leading input bits grows
  as half the binary log of r on any escaping component. The
  normalized limit over all starts gives the escape density
  even if r grows arbitrarily slowly with b.
tags: []
sources: []
id: L14319
statement: |
  On positive integers use T(2v)=v, T(2v+1)=3v+2. Use binary logs
  and information in bits. For integers 1<=r<=b take independent
  uniform integers X in [2^b,2^(b+1)) and t in [5b,6b). Put
  V_r=floor(2^r(X/2^b-1)), Y=T^t X, J the number of odd
  departures before t from X. Keep t hidden. Let e be the natural
  density of starts tending to infinity. As r tends to infinity
  with r<=b, twice the conditional mutual information of V_r
  and J given Y, divided by log r, tends to e. On each fixed
  escaping component C under meeting at arbitrary offsets,
  this conditional mutual information is (log r)/2+O_C(1)
  uniformly for 1<=r<=b and all large b. The same estimate
  holds on the union of escapes if e>0. On each fixed cyclic
  component it is o(log r) as r tends to infinity with r<=b.
  For any event E determined by X with probability p>0, p times
  the mutual information of V_r and the pair (Y,J) under the
  law conditioned on E is at most (p/2)log r+O(1), with an
  absolute remainder uniform in b,r,E. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13790, L14031]
created: 2026-12-23T00:37:45Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14319_leading_bits_at_a_hidden_date

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14319_leading_bits_at_a_hidden_date/_proof|_proof]]: Stop a fair comparison at a height proportional to the number
of input bits observed. Bound information on arbitrary subsets
before dividing by their probabilities. A cover of inverse
offsets at the first tilted minimum gives the lower bound.

***

**The odd count at a hidden date reveals an additional
$\tfrac12\log_2 r+O_C(1)$ bits about the first $r$ input bits
after the leading one on each escaping component $C$.**

## Statement

Use the shortcut $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
Write $J_t(x)$ for the number of odd states at dates $0$ through
$t-1$ from $x$. For integers $1\le r\le b$ take independent
uniform integers $X,t$ with
$$
             2^b\le X<2^{b+1},\qquad 5b\le t<6b .
$$
Set
$$
 V_r=\lfloor 2^r(X/2^b-1)\rfloor,\qquad Y=T^t X,\qquad J=J_t(X).
$$
Use binary logs. With $H$ denoting entropy in bits, put
$$
 I(V_r,J\mid Y)=H(V_r\mid Y)-H(V_r\mid Y,J).
$$
The date $t$ is hidden in both terms. A subscript $E$ on $H$ or
$I$ means use the law conditioned on the event $E$.

Let $e$ be the natural density among positive integers of starts
whose trajectories tend to infinity. Along every sequence with
$r\to\infty$ and $r\le b$,
$$
               \frac{2I(V_r,J\mid Y)}{\log r}\longrightarrow e. \tag{1}
$$
Two starts are in the same component if their paths meet, allowing
different dates. For each fixed escaping component $C$, uniformly
in $1\le r\le b$ for all large $b$,
$$
              I_C(V_r,J\mid Y)=\tfrac12\log r+O_C(1).            \tag{2}
$$
Here $C$ denotes the event $X\in C$. The same bound holds with
$C$ the union of all escapes when $e>0$. On each fixed cyclic
component $I_C(V_r,J\mid Y)=o(\log r)$ in the limit of (1).

For every event $E$ determined by $X$ with probability $p>0$,
$$
            p I_E(V_r,(Y,J))\le \tfrac p2\log r+O(1).           \tag{3}
$$
The remainder is absolute, even for sets varying with $b,r$.
A probability times an information term on a null event counts
as zero.

## What it says

The statistic uses only the $b\,2^b$ equally likely input and date
pairs. It allows both the full input $V_b=X-2^b$ and any diverging
number of leading bits. Every nonempty component has positive
density. Thus a zero limit in (1) is equivalent to
[[theory/spine_potential/L529_no_divergent_orbit/_index|absence of divergent orbits, L529]].

## What it does not give

The proof does not force the limit to vanish. Even on escape the
information per bit tends to zero. Additional cycles contribute
zero to (1), just as the cycle through one does.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14024_three_bits_and_the_odd_count/_index|L14024]]
uses $r=3$. It gives a lower limit of at least $e$ and an upper
limit of at most $3e$ for the information in bits.
[[theory/models_computation/tao_power_rate/L14084_endpoint_information_and_moving_powers/_index|L14084]]
studies endpoint probabilities at prescribed dates. Here the
resolution grows jointly with the input length. Estimate (3)
bounds the cost of all omitted components at once.

[[theory/models_computation/tao_power_rate/L14197_gauge_of_unrestricted_strict_sections/_index|L14197]]
gives a Hausdorff measure for the unrestricted strict inverse
sections. The lower information estimate uses a cover at one
specified resolution from the proof of L14031.

**The search behind "new".** On 2026-12-23 the ledger, theory,
research and library pages were searched for hidden dates,
conditional mutual information, leading input bits, growing
resolution, $5b+U$ and $I(V_r,J\mid Y)$. The comparison concerns
the corpus. No literature search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. The result comes from
working notes on the information carried by the odd count.
Two Astra readers independent of the writers and the card author
checked the stopped comparison, the inverse cover, the estimate
on varying sets and the sum over components. The card author
derived the [proof](_proof.md) from the inputs below. The cited
statements and proof estimates were read and used at tier 0.
Their underlying estimates were not rederived. The readings of
the working notes confer no verification tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]]
give the density of every invariant set as the mass of one
probability law and identify its support.
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790, proof Section 1]]
couples a fresh start after one fair bit to the actual path
with the cumulative count retained.
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_index|L14031, proof Section 2, (3)]]
bounds the length of the neighborhood of the unrestricted strict
section uniformly in the ternary unit.

## How to verify

Check that both tilted minima lie past the local comparison,
that the reverse prefix satisfies strictness without a ballot
condition, and that the restart is uniform before testing $E$.
In the last entropy subtraction the date still has $b$ choices.
No finite computation is needed.

## Roadmap

A bound $I(V_r,J\mid Y)=o(\log r)$ along even one sequence
with $r\to\infty$ would exclude escape by (1).
