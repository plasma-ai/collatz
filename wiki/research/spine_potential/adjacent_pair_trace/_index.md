---
name: research/spine_potential/adjacent_pair_trace
desc: "Fair-pair absorption, exact actual-integer energy formulations, and the open signed arithmetic transfer, with scoped failed suppliers."
tags: []
sources: []
created: 2026-10-24T12:19:46Z
updated: 2026-10-24T22:51:42Z
---

# research/spine_potential/adjacent_pair_trace

[[research/spine_potential/_index|..]]

[[research/spine_potential/adjacent_pair_trace/actual_clock_repair|actual_clock_repair]]: The exact integer holding clock leaves parity-direction bias uncontrolled; a stationary bounded-drift repair requires unbounded downward jumps in its initial budget.

[[research/spine_potential/adjacent_pair_trace/annular_payment/_index|annular_payment/]]: Exact original-annulus valuation centering and floor sums; failed bounded and cross-run payments, with the all-time arithmetic estimate open.

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/_index|arithmetic_correction/]]: A fixed-annulus argument with scoped arithmetic obstructions and an open signed payment for surviving future records.

[[research/spine_potential/adjacent_pair_trace/evidence/_index|evidence/]]: Re-runnable bounded transition, signed-transfer, spatial-operator and odd-count-energy checks; no asymptotic inference.

[[research/spine_potential/adjacent_pair_trace/pair_kernel|pair_kernel]]: Exact pair states, fair-prefix compression, signed boundary transfer, and counterexamples to proposed reset bounds.

[[research/spine_potential/adjacent_pair_trace/quadratic_trace|quadratic_trace]]: An exact whole-conjecture equivalence, its signed covariance and mixed-scale identities, and failed fair-energy and logarithmic corrections.

[[research/spine_potential/adjacent_pair_trace/scale_energy|scale_energy]]: The scale-summed trace criterion, failure of every positive diagonal gradient norm on arbitrary profiles, and the remaining signed forcing estimate.

***

The target is convergence of every positive integer under the shortcut
map T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n. It remains open.
These are author-recorded research arguments; no independent verification
or novelty claim is asserted.

The complete conditional argument is: a bad positive integer has odd-count
frequency bounded below by log(2)/log(10/3)>1/2; a start reaching 1 has
frequency 1/2; a least bad integer would therefore give an adjacent edge
with linearly separated odd counts. [GAP QE] Subquadratic annular squared
odd-count discrepancy would exclude that edge. Conversely convergence
makes that discrepancy bounded on each finite annulus. Thus the missing
estimate is exactly equivalent to the conjecture. The signed covariance
identity and mixed-scale recurrence name an arithmetic comparison to attack;
neither bounds it.

[[research/spine_potential/adjacent_pair_trace/quadratic_trace|The complete
quadratic argument]] proves this equivalence, identifies the positive-integer
use, and tests the proposal against actual 3x-1 and 5x+1 cycles.
[[research/spine_potential/adjacent_pair_trace/pair_kernel|The pair-state
argument]] supplies an exact two-integer observable, a contracting moment
under fair prefix bits, and a signed transfer formula to the actual integer
trace. That formula does not create fresh bits after the prefix is exhausted.


[[theory/models_computation/L1000_fair_pair_absorption/_index|L1000]] proves
fair absorption from every integer state and a survival upper bound
$O_{s,\alpha}((\log H/H)^\alpha)$ for each $0<\alpha<1/2$. An explicit
holding clock and a proper Lyapunov function give a summable fair reference
at every superquadratic polynomial horizon. The theorem holds for both
signs of the odd offset; its actual late signed-transfer estimate remains
open. All of this theorem's standing is author tier 0.

The [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/_index|valuation correction]]
cancels common odd runs and rewrites the actual energy increment as a
signed reset term. Its linear bound on each fixed original annulus is also
equivalent to convergence. L1400 and L1401 refute specified pointwise
finite-pole and discounted-potential suppliers; they do not exclude every
state-dependent signed, endpoint-dependent or averaged correction. The
stronger unit-slope estimate remains open, and convergence has not been
shown to imply it.

The failed proposed steps are state-uniform parity reset, monotone late
reset error, unconditional domination by fair-kernel survival, a stationary
proper logarithmic corrector with bounded remainder, and an all-time
fair-energy bound with coefficient one. Each has an explicit counterexample.
These failures leave quantitative signed or arithmetic-corrector estimates
open; they do not exclude all coupling or energy methods.

The [[research/spine_potential/adjacent_pair_trace/actual_clock_repair|actual
holding-clock repair]] identifies the exact deterministic clock v_2(X-Y)
and its inability to control mismatch direction. L1001 proves that every
stationary quadratically coercive potential with uniformly bounded drift
must have unbounded downward unit jumps in its initial adjacent budget.
This excludes a monotone endpoint height repair, while leaving irregular
arithmetic budgets and bounds tied to the original annulus open.

[[research/spine_potential/adjacent_pair_trace/scale_energy|The scale-summed
attempt]] retains an equivalent single weighted energy, refutes the generic
operator bound for every positive diagonal gradient weight, and identifies
the uncontrolled signed forcing after a discounted nonlocal repair. Its
threshold profiles refute the generic bound, not the estimate restricted
to actual odd-count profiles.

The [[research/spine_potential/adjacent_pair_trace/annular_payment/_index|original-annulus
payment argument]] retains two residual generations, bounded conditional
pole centering, and exact finite-cell floor discrepancies with their full
reference tails. The centered unit-slope proposal fails on actual integer
annuli. Cross-time collection cancels identical congruence charges, but
distinct reset runs can reinforce each other. A positive-rational control
rules out payment from the shared pole/reset structure and finitely many
lags alone. The integer-specific signed all-time estimate remains open
and equivalent to convergence; the uncentered unit-slope proposal is not
refuted by these tests. This argument has its own complete finite
evidence entry point, linked on its page.

## Finite evidence

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/evidence/main.py
```

The default run reconstructs the exact bounded diagnostics, including both
complete k=8,H=24 survival cones and the k=20 late-error table. It also
checks reduced transitions against original endpoints, all prefix laws
through k=10, exact scale identities, the energy identities, and the control
cycles. The spatial-operator module checks threshold blocks for L=1,...,64
under all three maps, signed gradient composition, bounded actual forcing
and dyadic cancellation, and the two-step centered observable. The general
all-weight obstruction is analytic, not inferred from those finite tests.
Expected runtime is roughly one minute, under 2 GiB. No solver,
source theorem or infinite-time conclusion is used. The --quick option
omits the k=20 diagnostics, the two large cones and the longer energy
samples; it does not verify those omitted numerical assertions.
All generated output is disposable under evidence/output/.
