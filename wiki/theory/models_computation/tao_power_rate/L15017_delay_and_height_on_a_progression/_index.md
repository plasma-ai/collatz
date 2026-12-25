---
name: theory/models_computation/tao_power_rate/L15017_delay_and_height_on_a_progression
desc: |
  A power saving for late arrivals in one progression at each
  scale gives a logarithmic bound for every start. A polynomial
  height bound outside a similar exceptional set extends to all
  starts.
tags: []
sources: []
id: L15017
statement: |
  Assume the finite-place rational Subspace Theorem. On positive
  integers take T(2v)=v, T(2v+1)=3v+2. Let t(x) be the time
  to 1, zero at 1, infinity on a miss, and S(x)=sup_{r>=0} T^r x.
  Fix B>=0 and a finite set of odd primes. For each integer N>=1
  choose m=2^j q<=N^B with j>=0, q odd and supported on the set,
  and any a mod m. Put P_N={Nm<x<=2Nm:x=a mod m}. Let i count
  odd departures in the first j steps from a positive representative
  of a, Q=3^i q, mu=2/ln(4/3), b_N=j+mu ln(QN).
  (i) Fix A>0 and 0<d<1. There is kappa>0 such that for all
  large N and each positive integer y<=N^d, at least kappa N/y
  members x of P_N have S(x)>=S(y) and
  t(x)-b_N>=t(y)-mu ln y+A sqrt(ln N). When t(y) is finite
  these x have t(x) finite. Constants are uniform in the family.
  (ii) Let C>0 and 0<delta<1. If the number of x in P_N with
  t(x)>b_N+C ln N is O(N^(1-delta)), every start reaches 1 and
  for each L>0 and all sufficiently large y,
  t(y)<=(mu+C/delta) ln y-L sqrt(ln y).
  Counting only visitors gives this bound for visitors.
  If the number with S(x)>N^C is O(N^(1-delta)), then
  S(y)=O(y^(C/delta)). Conversely, global logarithmic time or
  polynomial height gives the respective test without exceptions
  for all large N with suitable C. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14134]
created: 2026-12-24T12:19:54Z
updated: 2026-12-24T12:27:03Z
---

# theory/models_computation/tao_power_rate/L15017_delay_and_height_on_a_progression

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15017_delay_and_height_on_a_progression/_proof|_proof]]: Remove the prescribed binary prefix. Use a positive interval
of delays on the new scale to reproduce a given time and
height many times.

***

**A single family of progressions suffices to test a time or
height bound on all starts.**

## Statement

Fix $B\ge0$. At each scale $N$ choose a modulus $m=2^jq\le N^B$
with $q$ odd and a residue $a$ modulo $m$. The odd primes
dividing the moduli must come from a fixed finite set.
Take the $N$ starts

$$
 P_N=\{Nm<x\le 2Nm:x\equiv a\bmod m\}.
$$

Let $S(x)$ be the supremum of the orbit and let $t(x)$ be the
first time to $1$, infinite on a miss. With $i$ the number of
odd departures among the first $j$ steps, put
$b_N=j+\mu\ln(3^iqN)$ and $\mu=2/\ln(4/3)$.

If the number of starts in $P_N$ with $t(x)>b_N+C\ln N$ is
$O(N^{1-\delta})$ for some $C>0$ and $0<\delta<1$, every
start reaches $1$. The time is bounded above by
$(\mu+C/\delta)\ln y-L\sqrt{\ln y}$ for every fixed $L>0$
and all sufficiently large $y$. A corresponding assumption
on $S(x)>N^C$ gives $S(y)\ll y^{C/\delta}$.

## Standing

Proved, tier 0, with the Subspace Theorem input in
[[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]].
The proof uses its first visit estimate with an odd modulus.
The two hypotheses on the exceptional counts are open.
Restricting the first test to visitors leaves the misses out
of the conclusion. Polynomial height implies eventual repetition
without identifying the cycle.

## How to verify

Check the target divisible by three, the image of the whole
progression, and the slack in the modulus condition when
$y=N^d$. Choose the scale only after fixing the delay and
the lower bound constant.

## Roadmap

- [x] Transfer time and height tests from one progression.
- [ ] Obtain a power saving for either exceptional count.
