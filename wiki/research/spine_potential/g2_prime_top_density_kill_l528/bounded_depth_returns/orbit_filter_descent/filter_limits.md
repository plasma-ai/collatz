---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/filter_limits
title: "Adaptive filters and the scope of their obstructions"
desc: "Minimal-slope stabilization, positive-limit representations, exact image repair and corrected finite-language failure premises."
tags: []
sources: []
created: 2026-10-26T14:56:58Z
updated: 2026-10-26T17:52:39Z
---

# Adaptive filters and the scope of their obstructions

***

At paired endpoints $128x_{t+1}=243x_t+251+36e_t$, with $e_t=0,1$
encoding the literal words 1110110 and 1101110. Integer coefficients act
on endpoints of one ordinary integer orbit. The polynomial
$F=-1-X^2+X^4+X^5+X^6+X^7-X^8$ has coefficient sum one. On a finite
positive witness retained in `evidence/assets/first_filter_fixture.json`,
its first image is literal but its second image fails: if $z_0,z_1$ are
the second filtered predictions, the forced seven-bit word is 1111000 and
$3T^7(z_0)=z_1-1$. The evidence reconstructs the entire input and both
predictions. No infinite realization is inferred from this witness.

[[theory/g2_divergence/L4500_restricted_return_phase_descent/_index|L4500's phase maps repair the first image at its original source]],
including the rational descent $B=(17A-33-12e)/26$. On the fixture they
replay 36 subsequent blocks with $0<B_0<A_0<F(S)x_0<x_0$. This
does not show that another phase operation can be iterated indefinitely.

## Moving degree

[[theory/g2_divergence/L4504_minimal_slope_adaptive_filter_barrier/_index|L4504 proves eventual degree stabilization for the minimal slopes $115/128^D$]]
if the output has five odd steps in every seven-step block, the degree
is $o((243/128)^t)$ and the integer correction is $O(D+1)$. Arbitrarily
long zero runs then contradict the bounded-offset transition graph.
Changing the output growth rate or permitting macroscopic corrections is
outside this theorem.

[[theory/g2_divergence/L4505_positive_limit_filter_representation/_index|L4505 constructs bounded coefficients with slopes tending to a positive limit]].
It represents every already-existing output with a smaller positive real
leading component by corrections $O(D+1)$ at a sufficiently large degree.
This escapes the preceding theorem but imports the output into its slope
and error. Selection of one integer output from the input alone is open.

The same fixed 319-bit ordinary input in the fixture gives a calibration.
For slope $17/32$ the source errors at degrees $43,44,45$ are
$664885,67501,577$. Searching all 9201 offsets in $[-4600,4600]$ at
degree 45 gives maximum literal survival in the five-odd/seven-step
profile of $44,5,5,6,5$ blocks for slopes $17/32,1/2,1/3,1/4,1/8$.
The first slope's two full survivors are the known $B_0$ and $B_0-1$;
the latter is not asserted to define another universal map. These are
tests at one fixed finite source, not exclusions of infinite inputs.

## What finite profile tests do and do not say

Suppose state $s$ uses $y=\rho_sx+\beta_s$, an input edge has length
$K$, weight $A$, carry $c$, and the output edge has $L,B,d$. Exact
affine locking requires

\[
\rho_t/\rho_s=3^{B-A}2^{K-L},\qquad
d=2^L(\rho_t c/2^K+\beta_t)-3^B\beta_s.
\]

Around a finite state cycle, total input and output lengths and odd counts
must agree, by unique factorization in 2 and 3. In particular simply
switching between the $17/32$ and $23/32$ maps cannot give an affine
edge identity: $23/17$ is not a 2,3-unit. This does not exclude other
adaptive operations or unbounded state.

The retained common-slope solver treats every whole two-return parity
cylinder, keeps the input length and weight on each output edge, and
lets the output word vary. Slopes have denominators dividing every
cylinder modulus; constant-state loops bound the offsets by their legal
carry lists. Arc consistency and exhaustive branching then check every
edge. In this exact finite model, the only contractions for depths
$\{2,3\}$ are $A,B$, and the only one for $\{2,4\}$ is $C$.
There are none for $\{3,4\}$, $\{2,3,4\}$, or the return-word
alphabets $\{110,1110,1100\}$ and $\{110,1110,11100\}$.
There is no coefficient-height cutoff in this model. More context,
different slopes and clocks, odd congruences and nonlocal state are outside it.

## Corrected failed premises

An affine carry cube does **not** force bitwise affine output coding.
The carries $5,11,14,20=5+6e_1+9e_0$ are the words
1100,1001,0101,0011. Their third output bit is 0001 on the four inputs,
a nonlinear function. This refutes that algebraic inference, not every
possible no-closure theorem for literal affine maps.
[[theory/g2_divergence/L4507_paired_local_selfmap_rigidity/_index|L4507 supplies a narrower full-paired-language local self-map theorem]]
by finite mixed differences and rational-root divisibility. Its proof uses
formal tapes, so it cannot itself eliminate one positive integer orbit.

For a finite partial deterministic automaton driven by the full shift, an
empty robust safe set gives a finite word killing all states. Every surviving
state has a killing word; otherwise its reachable states would form a
nonempty safe set. Append such a word repeatedly. Determinism makes the
surviving set strictly smaller at each repetition, and dead states do not
resurrect. Word completeness can defeat a fixed such certificate. It supplies
neither an occurrence-time bound nor an exclusion of unbounded adaptive
degree. L4504 needs its additional leading-component and growth hypotheses.

For nondeterministic adaptive rules, an empty causal safe set alone does
not establish a common killing word: choices may depend on the entire
future. For example, let state a read only 0 and state b read only 1, with
either permitted transition reaching both a and b. Neither state is
causally safe, but starting from {a,b} leaves {a,b} reachable after every
finite word. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/adaptive_arithmetic|arithmetic rule tests]]
check that more permissive coverage separately by propagating subsets of
reachable rules.

A head/middle/tail marker ansatz is only that ansatz. Failure of fixed
endpoint markers is not a classification of arbitrary equal-weight output
words. Likewise a finite coefficient census is not a theorem about a
nonlinear or residue-dependent supplier. The present live continuation
uses later transformed targets and odd congruence state, with its exact
missing input stated in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/prefix_coverage|the original-prefix analysis]].
