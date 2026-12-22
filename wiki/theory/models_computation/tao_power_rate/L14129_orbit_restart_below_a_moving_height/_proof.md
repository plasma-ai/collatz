---
name: theory/models_computation/tao_power_rate/L14129_orbit_restart_below_a_moving_height/_proof
desc: |
  Couple one parity replacement after a delay at the current
  height. Bound the total failure probability by occupation of
  unit intervals and the remaining delays by the last height.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-22T07:43:19Z
---

***

For [[theory/models_computation/tao_power_rate/L14129_orbit_restart_below_a_moving_height/_index|L14129]]
use the construction of `fair_walk_coupling` in
`paper/parts/p01_one_random_start/fair_walk_coupling.tex`.
Write $P_w$ for the uniform law through $2^w$ and
$Z_d(y)=(T^dy,J_d(y))$. The increments of $v_i$ are independent
with mean $-\gamma=\theta/2-1<0$ and bounded below by $-1$.
The strong law of large numbers for independent identically
distributed integrable variables gives finite passage almost
surely. The last step gives $r-1<v_\tau\le r$.

## One replacement

At height $w>2$ put $d=\lfloor w^{1/8}\rfloor$. Compare
$Z_{1+d}(y)$ for $y$ of law $P_w$ with
$(T^du,\xi+J_d(u))$ for a fair bit $\xi$ and
$u$ of law $P_{w-1+\theta\xi}$ given $\xi$.

The parity probabilities for $y$ are $1/2+O(2^{-w})$.
On even inputs $Ty$ has law $P_{w-1}$. On odd inputs it is
uniform on the class $2\bmod 3$ through $2^{w-1+\theta}+1/2$.
Deleting the half unit changes at most one point, at cost
$O(2^{-w})$ in total variation. Put $D=\lfloor2^{w-1+\theta}\rfloor$.
For large $w$, $D\ge\max(3,2^d)$. Thus `eng_residue_lemma` (iii)
in `paper/parts/p07_machinery/ternary_digits.tex` applies to
$[1,D]$ with time $d$ and modulus three. Removing the restriction
in the joint law of $Z_d$ costs $O_B(d^{-B})$ in sum norm for
each $B>0$. Add one to the count on this branch.

Match the common masses of the two pair laws and then sample
the inputs given the pairs. With $B=8(A+2)$ the probability
of disagreement is $O_A(w^{-A-2})$ for every $A>0$, enlarging
the constant for bounded $w$. This same coupling works for all
$A$. Once the pairs agree their subsequent updates agree.

## Successive replacements

Start with $y_0=x$. At stage $s<\tau$, conditional on the exposed
bits, $y_s$ has law $P_{v_s}$. Use the preceding joint law at
$w=v_s$ to draw $(\xi_{s+1},y_{s+1})$ given $y_s$. Averaging over
$y_s$ recovers that joint law, so the new bit is fair given the
prefix and the new start has law $P_{v_{s+1}}$ given the longer
prefix. This proves the induction. Set $x'=y_\tau$ and append
independent unused bits. On each stopping prefix the law of
$x'$ is $P_{v_\tau}$, unchanged on revealing the unused bits.

By `walk_averaging` (a) in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`,
the expected number of visits to any unit interval is bounded
absolutely. Indeed, after the first visit, a return $k$ steps
later requires the fresh increments to sum to at least $-1$.
For $\gamma k>1$, Hoeffding's one-sided bound for the $k$ fair
bits gives $\exp(-2(\gamma k-1)^2/(k\theta^2))$, summable in $k$.
See `lem_binomial_estimates` (iii) in
`paper/parts/p07_machinery/probability_and_analysis.tex`.
Using only the prefix at each active stage, the probability of
any failure is bounded by a constant depending on $A$ times
$$
 \mathbb E\sum_{s<\tau}v_s^{-A-2}
 \ll\sum_{j\ge0}(r+j)^{-A-2}\ll_A r^{-A}.
$$

## The delay

On success compare the successive experiments at time $n$.
Stage $s$ counts $A_s$ and continues from $y_s$ for $n-s$
steps when $n\ge s$. A replacement can change the count only
if $s<n\le s+\lfloor v_s^{1/8}\rfloor$, then by at most $n-s$.
At earlier times both experiments count the same bits.
At later times both coordinates agree.

Put $m=\min(n,\tau)$. In the indicated range $a=n-s$ satisfies
$a^8\le v_s\le v_m+a$ because each drop is at most one.
If $a>v_m$ this gives $a^8<2a$, and otherwise $a^8\le2v_m$.
Thus $a\ll(1+v_m)^{1/8}$. Summing the possible $a$ gives
`fair_walk_coupling_count` in the form
$$
 |J_n(x)-A_m-J_{n-m}(x')|\ll(1+v_m)^{1/4}.
$$
For $n\ge\tau+cr^{1/8}$, $m=\tau$ and $v_m\le r$. With $c$
large enough no $s<\tau$ can still be in the indicated range.
Every adjacent pair of experiments then agrees in both
coordinates. Comparing stage zero to stage $\tau$ gives
`fair_walk_coupling_tail` simultaneously for all such $n$.
