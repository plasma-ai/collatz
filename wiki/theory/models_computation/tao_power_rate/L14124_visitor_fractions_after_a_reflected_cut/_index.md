---
name: theory/models_computation/tao_power_rate/L14124_visitor_fractions_after_a_reflected_cut
desc: |
  At one reflected level the component fractions and the signed
  count at a hit have uniform limits on long enough cut prefixes,
  even from an intercept chosen using the past.
tags: []
sources: []
id: L14124
statement: |
  For shortcut T(2n)=n, T(2n+1)=3n+2 start at positive
  level d and integer intercept 1<=A<=3^d 2^o(d). At (l,z)
  draw a fresh fair b, set e=(z-b) mod 2, l'=l+e-b and
  z'=(3^e z+e+3^(l') b)/2. Kill at zero. Take subsequent
  arrivals at d with b=1. For every fixed r>0, uniformly over
  all available prefixes of at least r sqrt(d) such arrivals,
  the empirical component law of their intercepts tends to
  the ordinary density law in total variation in probability.
  At a hit of one at time n put S=2J_n-n, with J the odd
  count. Give misses score infinity. The fraction with
  S<=w sqrt(d) tends uniformly in real w to p Phi(w/sqrt(alpha)),
  with p the hit density and alpha=log_2(3)/(1-log_2(3)/2).
  The limits also hold after the stopped selection below.
  Assume the finite-place rational Subspace Theorem.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13744, L13778, L13786, L13790, L13794, L14123]
created: 2026-12-19T17:24:22Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14124_visitor_fractions_after_a_reflected_cut

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14124_visitor_fractions_after_a_reflected_cut/_proof|_proof]]: Select a return in a retained interval of binary observations.
Sum over ranks before averaging the real position, then
restart at cuts to control all long enough prefixes.

***

**At one level, a long sequence of cuts displays the ordinary
component frequencies even after a rare choice based on the past.**

## The experiment

Use the pair of [[theory/models_computation/tao_power_rate/L14123_mixing_at_a_fixed_reflected_level/_index|L14123]].
For the shortcut map $T(2n)=n$, $T(2n+1)=3n+2$ write
$J_n(x)$ for the odd count in $n$ steps from $x$. Write
$C(x)$ for the component under eventual meeting and $\mu$
for its natural density law from [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]].
Let $p=\mu(C(1))$. Assume the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].

Start with level $d$ tending to infinity and a positive integer
intercept $A$. At $(l,z)$ draw a fresh fair bit $b$ and set
$$
 e=(z-b)\bmod 2,\qquad l'=l+e-b,\qquad
 z'=(3^e z+e+3^{l'}b)/2 .
$$
Kill on arrival at level zero. A cut at $d$ is a landing
there with incoming $b=1$. Write $Y_1,\ldots,Y_V$ for the
intercepts at the strictly subsequent cuts at $d$ before killing.

For $x$ reaching one put $S(x)=2J_n(x)-n$ at any date
$n$ with $T^n x=1$. Each further lap adds zero. Otherwise put
$S(x)=+\infty$. Put $\theta=\log_2 3$, $\gamma=1-\theta/2$
and $\alpha=\theta/\gamma$. Let $\Phi$ be the standard normal
distribution function.

## The limits

For every sequence $1\le A\le3^d2^{o(d)}$ and every fixed
$r>0$, both quantities below tend to zero in probability.
An empty supremum counts as zero.
$$
 \begin{gathered}
 \sup_{r\sqrt d\le m\le V}
 d_{\rm TV}\left(\frac1m\sum_{i=1}^m\delta_{C(Y_i)},\mu\right),\\
 \sup_{r\sqrt d\le m\le V}\sup_{w\in\mathbb R}
 \left|\frac1m\sum_{i=1}^m [S(Y_i)\le w\sqrt d]
            -p\Phi(w/\sqrt\alpha)\right|.
 \end{gathered}
$$
Here total variation is the supremum over events. In particular
the fraction hitting one with $J_n\le\lfloor n/2\rfloor$
at the hit tends to $p/2$ on these prefixes. If $p<1$, the
probability that the next $\lceil r\sqrt d\rceil$ cuts exist
and all their intercepts hit one tends to zero. Allowing
$o(\sqrt d)$ exceptions gives the same conclusion.

## Selecting a cut

Start instead at $(0,1)$, killing at the first step if the level
does not become positive and thereafter on returning to zero.
Condition on reaching $k$. For fixed $0<a\le1$, choose one
actual cut at some $ak\le d\le k$ at its occurrence. The rule
may use the entire past, independent randomness and any test
of the present intercept, including whether it hits one.
Suppose the probability $s_k$ of selecting, given reaching $k$,
satisfies $\log(1/s_k)=o(k)$. Conditional also on selecting,
both limits apply at that level to cuts strictly after the choice.

A certificate using future bits needs a separate condition.
Use the filtration of bits seen so far and independent auxiliary
randomness. At a stopping time after the chosen cut the rule
must announce both selection and the identity of the cut.
Conditional on reaching $k$ and selecting, require that the number
of subsequent cuts at that level through announcement be
$o_{\Pr}(\sqrt k)$. Then both limits hold. This includes a delay of at most
$h$ steps with $h\log(k/s_k)=o(k)$. For inverse polynomial
selection probability this permits $h=o(k/\log k)$.
The rule can always evaluate hypothetical continuations determined
by the current history without reading the actual future.
There is no assertion for unrestricted retrospective choice,
for one prescribed subsequent index or for arbitrary shorter runs.

## Proof guide

The conclusion includes dates before the full state comparison
in [[theory/models_computation/tao_power_rate/L14123_mixing_at_a_fixed_reflected_level/_index|L14123]]. Sections 1 and 2 use [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]] through
[[theory/models_computation/tao_power_rate/L14123_mixing_at_a_fixed_reflected_level/_proof|L14123, proof §6]] to replace a short initial segment.
Sections 3 and 4 extend the sparse comparison of
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794]]. A return of specified rank determines a translation
preserving the bits through that return. Section 5 uses the
real density estimates of [[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]] after removing the rank
restriction. Section 6 uses the stopped count comparison of
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]]. The remaining sections pass from a centered
expectation to the two limits. The argument requires no
independence assumption on components at different shifts.

## Roadmap

The limits leave $p$ undetermined. They concern cuts after
the choice of level.
