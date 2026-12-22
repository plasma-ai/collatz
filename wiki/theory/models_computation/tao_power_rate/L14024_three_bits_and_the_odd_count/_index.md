---
name: theory/models_computation/tao_power_rate/L14024_three_bits_and_the_odd_count
desc: |
  The odd count at a hidden date gives information about
  three leading input bits beyond the endpoint. The lower
  limit in bits is at least the density of escape. The
  upper limit is at most three times that density.
tags: []
sources: []
id: L14024
statement: |
  Use positive shortcut T(2v)=v, T(2v+1)=3v+2. For integers
  b>=3 put M=2^b. Take independent uniform integers X and U
  with M<=X<2M and 0<=U<b. Put V=floor(8(X-M)/M), t=5b+U,
  Y=T^t X, J the number of odd departures before t from X.
  In bits let I_b be the conditional mutual information
  I(V;J given Y), without conditioning on U. On every fixed
  component under eventual meeting with arbitrary time offsets,
  using the conditional law there, I_b tends to zero if there
  is a cycle and has lower limit at least one on escape. If
  e is the natural density of positive starts escaping to
  infinity, then e<=liminf I_b<=limsup I_b<=3e. A zero lower
  limit is equivalent to no divergent orbit. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13817, L13889, L13897]
created: 2026-12-16T21:25:43Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14024_three_bits_and_the_odd_count

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14024_three_bits_and_the_odd_count/_proof|_proof]]: Compare shifted prefixes by removing an odd modulus.
On a cycle the count difference can be paid by whole
laps. On escape the product restricts the input arc.

***

**How much do we learn about the start by keeping the odd
count as well as the site? The extra information detects
escape even if there are other cycles.**

## Statement

On positive integers use $T(2v)=v$, $T(2v+1)=3v+2$. For
an integer $b\ge3$, take independent uniform integers
$$
 M\le X<2M,\qquad 0\le U<b,\qquad M=2^b.
$$
Write $J_t(x)$ for the number of odd inputs at dates $0$
through $t-1$ from $x$. Set
$$
 V=\lfloor 8(X-M)/M\rfloor,\qquad t=5b+U,\qquad
 Y=T^t X,\qquad J=J_t(X).
$$
The three bits of $V$ follow the initial one. Use entropy
in bits and put
$$
 I_b=H(V\mid Y)-H(V\mid Y,J).
$$
In particular the date is hidden in both terms. The statistic
uses only the $bM$ equally likely pairs $(X,U)$.

Group starts whose forward orbits intersect, allowing different
dates. On each fixed component, using its conditional law,
$I_b$ tends to zero if the component contains a cycle and has
lower limit at least one otherwise. With $e$ the natural density
of starts escaping to infinity, the full law satisfies
$$
 e\le \liminf_{b\to\infty} I_b
  \le \limsup_{b\to\infty} I_b\le 3e .
$$
Thus a zero lower limit is equivalent to
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]].

## Scope and verification

Author-recorded at tier 0. Check the time shift on a cycle
with its own period and odd count. For the lower coefficient
check the estimate before the second cut in the proof of
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]],
including its finite checks. The stated product bound alone
gives a smaller positive coefficient.

## Roadmap

The two leading-digit observations in
[[theory/models_computation/tao_power_rate/L13912_two_leading_digit_observations/_index|L13912]]
read bits of late states. Here the three bits belong to the
input. The shifted comparison in
[[theory/g2_divergence/L14022_cost_of_a_time_shift/_index|L14022]]
retains a prescribed date and detects every component missing
one. The present comparison puts every cycle on the same side.
The upper bound needed to force a zero lower limit remains open.
Even that would leave the question of additional cycles.
