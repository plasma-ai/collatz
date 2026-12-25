---
name: theory/models_computation/tao_power_rate/L15018_two_thresholds_for_even_departures/_proof
desc: |
  Compare the height with the product of the branch multipliers
  up to the first repetition, then count complete laps.
tags: []
sources: []
created: 2026-12-24T12:19:54Z
updated: 2026-12-24T12:27:03Z
---

# theory/models_computation/tao_power_rate/L15018_two_thresholds_for_even_departures/_proof

***

For [[theory/models_computation/tao_power_rate/L15018_two_thresholds_for_even_departures/_index|L15018]]
## The product up to the first repetition

Use $c_0=1-\log_3 2$. The exact identity is

$$
 T^n x=x\,3^{c_0 n-E_n(x)}
 \prod_{\substack{0\le r<n\\ T^r x\ \mathrm{odd}}}
        (1+1/(3T^r x)).
$$

The product is at least one. If the departure sites are
distinct, its logarithm is bounded by an absolute constant.
Indeed the lemma `lemma_reciprocal_bound_distinct_sites`
in `paper/parts/front_matter/conventions_and_engines.tex`
at cutoff one bounds the sum of reciprocals above one, and
one itself occurs at most once.

If $S(x)$ is polynomial in $x$, the lower bound on $T^n x$
gives $\mathcal B(c_0)$ on taking logarithms. Conversely,
if $\mathcal B(c_0)$ holds, the upper bound at the first
occurrence of every site gives $T^n x\ll x3^{K\ln(2x)}$ there.
This bounds $S(x)$ by a polynomial.

## Entrance into a cycle

Since $\mathcal B(0)$ holds and the orbit of $1$ alternates,
$0\le c_*\le1/2$. If $c_*>c_0$, choose a $c>c_0$ for which
$\mathcal B(c)$ holds. While departure sites are distinct,

$$
         1\le T^n x\ll x\,3^{-(c-c_0)n+K\ln(2x)} .
$$

Hence the first repetition occurs by $O(\ln(2x))$, uniformly.
On a cycle of least site $u$ with even proportion $e$,
arbitrarily many laps give $e\ge c$. By the positive-cycle bound
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3 (ii)]],
every cycle satisfies

$$
          c_0<e\le1-\frac{\ln 2}{\ln(3+1/u)}.
$$

In fact every positive cycle has at least one odd departure.
Each odd step has multiplier strictly above $3/2$ and at most
$(3+1/u)/2$, and each even step has multiplier $1/2$.
The upper bound tends to $c_0$. Thus only finitely many
minima are possible, and a minimum determines its cycle.

Conversely, suppose there are finitely many cycles and every
start enters one in logarithmic time. Let $e_{\min}$ be their
least even proportion. Each full lap contributes at least
that proportion of even departures. At most $O(\ln(2x))$
steps precede entry or belong to a final incomplete lap,
since the cycle lengths are bounded. This proves
$\mathcal B(e_{\min})$ and $c_*=e_{\min}>c_0$.

## Endpoints

The cycle inequality at $e\ge1/2$ forces $u=1$. Conversely,
logarithmic time to $1$ gives the entrance bound and leaves
only the cycle of $1$, which has even proportion $1/2$.
If every positive integer below $M$ reaches $1$, any other
cycle has minimum at least $M$. Either the supremum is at most
$c_0$, or it is attained. In the second case apply the cycle
inequality to a cycle other than that of $1$ if one exists.
