---
name: research/models_computation/height_preserving_phases
desc: "Exact averaging at fixed total height gives a polynomial local observation and an open common-frequency probability estimate."
tags: []
sources: []
created: 2026-10-24T21:00:00Z
updated: 2026-10-25T02:27:30Z
---

# research/models_computation/height_preserving_phases

[[research/models_computation/_index|..]]

[[research/models_computation/height_preserving_phases/evidence/_index|evidence/]]: Original-law tree averaging diagnostics with exact modular arithmetic, exact omitted mass and finite coefficient identities.

[[research/models_computation/height_preserving_phases/integer_lift_potentials|integer_lift_potentials]]: The integer-lift potential and its tested repairs fail; the full prefix recurrence still needs a global entropy or phase estimate.

[[research/models_computation/height_preserving_phases/restart_costs|restart_costs]]: A common-frequency restart gives unbounded dyadic depth at fixed positive probability, refuting constant local payment.

[[research/models_computation/height_preserving_phases/tree_averaging|tree_averaging]]: Height-preserving tree averages have an exact positive partition, coherent long heads and a rare-event observation bound.

[[research/models_computation/height_preserving_phases/weighted_restarts|weighted_restarts]]: An all-gap next-quiet bound and a continuous-profile obstruction leave a global actual-core estimate open.

[[research/models_computation/height_preserving_phases/whole_frequency_moments|whole_frequency_moments]]: A positive cyclic law reduces uniform decay to full-boundary smoothing; exact shortcut failures and separate integer interfaces remain.

***

This argument seeks a joint Fourier estimate for the affine offset and
total height of independent geometric valuation words. The local
observation is proved in
[[theory/models_computation/L1002_conditional_height_phase_observation/_index|L1002]]
at author tier 0. The uniform exponential estimate is open. All the
identities here concern an original probability law, not the trajectory
of a selected positive integer.

## Target and complete conditional sketch

Let $a_i$ be independent with $\Pr(a_i=a)=2^{-a}$ for $a\geq1$,
$A_i=\sum_{v\leq i}a_v$, and

$$
Y_n=\sum_{i=1}^n3^{i-1}2^{-A_i}\pmod{3^n},\qquad
\Phi_n(\xi,\tau)=\mathbb E[e_{3^n}(-\xi Y_n)e^{i\tau A_n}].
$$

The target (H) is $\sup_{3\nmid\xi,\tau}|\Phi_n(\xi,\tau)|
\leq C e^{-\gamma n}$ for some positive constants. The
[[theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_index|joint-Fourier
power-rate implication]] describes its conditional role in a density
argument. A power-density estimate alone does not prove convergence:
the predecessor counting and sufficient exponent interfaces remain
separate missing inputs.

1. Condition on the total height of each block. This retains the exact
   original law and makes block words conditionally independent.
2. Apply L1002 to each typical height fiber. This gives the positive
   kernel below without replacing a reached signed amplitude by a new law.
3. **[GAP H-F-L]** Prove an exponentially small lower tail for the sum
   of actual common-frequency observations in that kernel.
4. The resulting exponential kernel bound implies (H). This is a
   sufficient supplier; necessity for (H) is not asserted.
5. To reach universal convergence, the density argument still requires
   its predecessor and exponent inputs. The
   [[research/spine_potential/adjacent_pair_trace/quadratic_trace|fixed-annulus
   quadratic trace criterion]] remains an independent equivalent form
   of the whole conjecture, with its signed estimate open.

## Exact positive kernel

Fix a dyadic $m\geq8$ and write $n=mJ$. Let $B_j$ be the height of
block $j$, with independent law
$p_m(h)=\binom{h-1}{m-1}2^{-h}$, and put $H_j=B_1+\cdots+B_j$.
Conditional on all $B_j$, each block word is uniform on its full
composition fiber. Affine concatenation gives

$$
Y_n=\sum_{j=1}^J3^{m(j-1)}2^{-H_{j-1}}Y_m^{(j)}.
$$

Thus the conditional character is the product of block characters,
times $e^{i\tau H_J}$. Triangle inequality after this exact
conditioning, L1002, and $\sqrt{1-x}\leq e^{-x/2}$ give

$$
\sup_\tau|\Phi_n(\xi,\tau)|
\leq\mathbb E\exp\left[-\frac1{128m^6}\sum_{j=1}^J Q_j\right], \tag{1}
$$

$$
Q_j=\mathbf1_{\{7m/4\leq B_j\leq9m/4\}}
\left|1-e_{3^{n-m(j-1)}}(-\xi2^{-(H_j-1)})\right|^2. \tag{2}
$$

Every factor has the same primitive $\xi$, the actual cumulative height,
and its decreasing conductor. For other $n$, condition on an initial
remainder of fewer than $m$ leaves and apply (1) to the suffix. The
inherited suffix frequency is still primitive.

**[GAP H-F-L]** For some fixed $m$ and $\delta,c>0$, prove uniformly
in primitive $\xi$ that

$$
\Pr\left(\sum_{j=1}^JQ_j\leq\delta J\right)\leq C e^{-cJ}. \tag{3}
$$

Splitting the expectation at $\delta J$ proves that (3) suffices.
Conversely, if the positive expectation in (1) is at most $C e^{-bJ}$,
then (3) follows for $\delta<128m^6b$ by exponential Markov bounds.
This equivalence concerns the positive supplier, not the original
Fourier modulus. Its strength relative to the full Collatz conjecture
is unknown and has not been independently assessed.

Letting $m$ grow proportionally to $n$ cannot produce a fixed positive
rate from this bound: $Q_j\leq4$, so the entire certified exponent is
at most $n/(32m^7)$. This limits the estimate's output, not the actual
Fourier loss.

[[theory/models_computation/tao_power_rate/L1171_unmarked_quadratic_path/_index|L1171's
unmarked quadratic comparison]] averages over height inside each operator
row and supplies a phase observation at every paired output height. It also
constructs an exact path law conditioned on terminal survival. Its uniform
entropy/phase bound (EO) is a separate sufficient input for (H) and remains
open; necessity for (H) is not asserted.

## Exact failure points and remaining attempt

The [tree averaging construction](tree_averaging.md) preserves each word's
height and multiset and gives another positive partition formula. Its
separate worst-frequency block bounds lose their useful phase relation.
The full-fiber operator permits the extra composition chains used by
L1002. Conditional Jensen gives
$|\psi_{m,h}|^2\leq\mathbb E[|Z_m|^2\mid A_m=h]$, which has the
wrong direction to transfer L1002's loss to tree orbits.

For example, at $m=2,h=4$ the numerators are $11,7,5$ on
$(1,3),(2,2),(3,1)$. At $t=1/3$, each tree orbit has constant phase,
whereas $|1-e(2t)|^2=3$. This rejects that comparison; it is not a
counterexample to a proposed tree inequality for $m\geq8$.

Consecutive sufficiently quiet phases satisfy an integer divisibility
identity. However, a constant charge for creating a new dyadic valuation,
even in conditional expectation, is false. The explicit
[common-frequency restart](restart_costs.md) creates valuation of order
$n$ on an event of fixed positive probability. Its continued quiet
height path has exponentially small probability, so it does not refute
(3). A credible next attempt must bound the total probability of jointly
compatible restart heights, with initial and terminal terms, rather than
pay for each restart by a conductor-independent constant.

## Weighted restarts and their remaining gap

[[theory/models_computation/L1003_weighted_quiet_restart_bound/_index|L1003's
weighted next-quiet estimate]] sums every white gap with original paired
probabilities, retaining the full successor core. It gives logarithmic
payment in crossing depths. Arbitrary shallow quiet returns remain
outside that local theorem.

[[theory/models_computation/L1004_continuous_profile_potential_obstruction/_index|L1004's
continuous-profile obstruction]] rules out an all-state fixed-block
potential whose leading exponential size depends continuously only on
normalized depth and core magnitude: its contraction is at most its
initial conductor charge. This includes finite positive sums of fixed
powers and subexponential corrections. The
[[research/models_computation/height_preserving_phases/weighted_restarts|complete
weighted-restart sketch]] retains the actual-core composition tests and
[GAP H-W], the global arithmetic estimate still required for the positive
phase supplier. Neither result refutes the joint Fourier hypothesis.

## Controls and evidence

Changing the additive sign conjugates all characters. L1002's local
argument also works for multiplier five. These facts prevent a direct
inference of individual convergence from the phase observation.
No step above selects the infinite valuation word of one positive
integer; that selection remains in the later density interfaces.

The [evidence](evidence/_index.md) retains the finite tree diagnostics.
L1002's own entry point retains exact fiber counts and restart witnesses.
All infinite identities and counterexamples are proved on these pages;
floating numerical values are diagnostics only.

[[research/models_computation/height_preserving_phases/whole_frequency_moments|Whole-frequency moments]] give a separate conditional route through the full boundary-generated law, with its smoothing input open.
