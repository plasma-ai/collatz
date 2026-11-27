---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/completion_window
desc: "Completion-window identities and least-divergent neighbor exclusions give conditional tightness, while first gain and completion comparison remain open."
tags: []
sources: []
created: 2026-10-27T12:14:27Z
updated: 2026-10-27T12:14:27Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/completion_window

***

The shifted finite identity is

\[
 J_t=\frac{x_t+1}{A_t}=n+1+E_t,\qquad
 E_t=\sum_{s<t,\ x_s\text{ even}}\frac1{A_s},\qquad
 L_t=J_t-\frac1{A_t}.
\]

An odd step preserves $J_t$ and an even step increases it by $1/A_t$.
For a divergent three-map orbit,
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|the finite reciprocal bound]]
supplies $L_t\uparrow L<\infty$. Since $x_t\to\infty$,
$A_t=x_t/L_t\to\infty$, hence

\[
 L=n+1+E>n+1.
\]

The strict inequality uses an even input. An infinite initial odd run
would require the fixed positive integer $n+1$ divisible by every
power of two. The identity is also the shifted-completion identity in
[[theory/models_computation/pair_trace/L6016_shifted_completion_comparison/_index|the source-comparison bound]].
These are author-recorded consequences of the held completion argument,
not a new source-supply theorem.

## Conditional windows and the precise comparison gap

Let $n_0$ be the least divergent positive integer, if one exists.
It is greater than seven and $3\pmod4$: an even first step or the
two-step prefix of a $1\pmod4$ source would descend below it.
The three neighbors are nondivergent because

\[
 T(n_0+1)=(n_0+1)/2<n_0,\quad
 T^2(n_0+2)=(3n_0+7)/4<n_0,\quad
 T(n_0+3)=(n_0+3)/2<n_0.
\]

Only nondivergence of smaller integers is used, not their convergence
to one. If the divergent joining class of $n_0$ has no member in
$(n_0,L(n_0))$, any member $y$ with $L(y)\leq L(n_0)$ must be
$n_0$. This makes $n_0$ the unique minimum-completion source. A
strict incoming gain gives $L(y)=L(n_0)/\gamma<L(n_0)$, a
contradiction; an extra return from $n_0$ would make it periodic.
Thus the unrestricted incoming envelope equals $A_t$.

The literal window is empty of other class members if $E(n_0)\leq3$.
Even $E(n_0)\leq4$ suffices for unique minimum completion: every
other class member has $y\geq n_0+4$, and
$L(y)>y+1\geq n_0+5\geq L(n_0)$.
For a unit envelope, equality requires a unit attainer. If $3\mid n_0$,
its own head is nonunit and the equality is not established. At time
zero such an endpoint has no unit ancestors at all. Endpoint 3 is a
literal example of this structural fact, not a divergent counterexample.
Unit minimum completion must be minimized separately.

If a window contains another divergent class member $y=n_0+d$, then
$d\geq4$. A smaller completion would require exactly

\[
 E(y)<E(n_0)-d.
\]

Window membership yields only $d<1+E(n_0)$ and provides no upper
bound on $E(y)$. This comparison is unknown on the hypothetical
divergent pair. Minimizing again within a finite pool repairs
normalization but still does not force a first improving head.

Conditional tightness does not refute the construction route. If $H$
asserts existence of the normalized divergent source and $G$ the
existence of a gain, the extremal argument proves $H\Rightarrow\neg G$.
A constructive contradiction seeks $H\Rightarrow G$. The first
implication neither disproves the second nor makes that proof method
unavailable. No actual positive integer satisfying $H$ is supplied.
The all-start gain supplier remains open. The
[unequal-tail lifts](unequal_tail_lifts.md) give correctly guarded
subfamilies even with small finite $E_t$, without asserting coverage.

## Controls and stopping-time precision

For odd multiplier $a$ and offset $b$, set $c=b/(a-2)$. The exact
finite identity is $(x_t+c)/A_t=n+c+cE_t$. At multiplier five,
$c=1/3$. A computed finite value of $J_t$ is a lower finite
approximation, not an upper bound on the uncomputed limit.
[[theory/models_computation/pair_trace/L6029_five_map_tight_prefix/_index|The finite five-map control]]
retains its all-time extension only under both unboundedness and
$L_5(7)<8$. Neither hypothesis follows from its finite computation.
The three-map reciprocal argument is not imported for five.

The predicates $E_{\sigma-1}\leq3$ and $E_\sigma\leq3$ are
distinct when $\sigma$ is the first coefficient contraction. At 71,
$\sigma=51$ and

\[
 E_{50}=\frac{1689411648103400}{617673396283947}\leq3,
 \qquad
 E_{51}=\frac{6194134851152824}{1853020188851841}>3.
\]

A count using one convention cannot be quoted for the other. Neither
finite statistic gives a proportion of hypothetical divergent minima.

At 27's first gain time 59 the endpoint is 23. Both the empty unit
head from 23 and the one-step nonunit head $15\to23$ are gains.
These sources are distinct; unit and unrestricted envelopes should
not be conflated. The earlier visits to 31, 47 and 251 remain legal.

## Why two decreasing budgets do not force every inverse path

At endpoint 31 retain $B=\gamma z$ and $H=\gamma(z+1)$.
Choose inverse blocks with $e\in\{3,4,5,6\}$ so that
$y=(2^ez-1)/3$ is a unit. Such a choice always exists by the
residue-modulo-nine table in
[[theory/models_computation/pair_trace/L6035_required_excursion_height/_proof|the explicit inverse-ray construction]].
It has $y>2z$ and $\gamma'=3\gamma/2^e\leq3\gamma/8$, while

\[
 B'=B-\gamma/2^e,\qquad
 H'=H-\gamma(1-2^{1-e}).
\]

Starting with $B=31,H=32$, the total loss of $B$ is below
$\frac18\sum_{j\geq0}(3/8)^j=1/5$. Hence this legal nonrepeating
unit inverse ray has $B>154/5$, bounded decreasing $H$, and
$\gamma\to0$. It refutes an assertion that every continuation must
gain. It does not refute an existential choice of a different path.
The [shared evidence](evidence/_index.md) checks the full conductor
of a 128-block prefix as well as the identities, controls and timing
example above.
