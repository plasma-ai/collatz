---
name: theory/models_computation/L1001_initial_budget_downward_jumps
desc: "Any stationary potential with quadratic discrepancy coercivity and uniformly bounded drift has unbounded downward jumps on initial adjacent pairs."
tags: []
sources: []
id: L1001
statement: |
  Let T be the shortcut 3x+1 map, and from each n>=1 set
  X_t=T^t(n), Y_t=T^t(n+1), d_t=A_t(n)-A_t(n+1), where A_t
  counts odd entries before time t. Call the pair active until a
  synchronous meeting or both trajectories have visited 1. Suppose a
  finite real function Phi(d,X,Y), constants a>0 and B,K>=0 satisfy
  Phi(d_t,X_t,Y_t)>=a*d_t^2-B at every active configuration and
  Phi(d_(t+1),X_(t+1),Y_(t+1))<=Phi(d_t,X_t,Y_t)+K whenever both
  configurations are active, uniformly over n and t. Then the initial
  budget f(n)=Phi(0,n,n+1) satisfies
  sup_(n>=1) (f(n)-f(n+1))=infinity. In particular f cannot be
  eventually nondecreasing or have a uniformly bounded downward
  unit increment. The function is stationary: it has no additional
  dependence on elapsed time, absolute odd counts or the original annulus.
status: proved
tier: 0
depends_on: [L1401]
created: 2026-10-24T16:31:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/L1001_initial_budget_downward_jumps

[[theory/models_computation/_index|..]]

[[theory/models_computation/L1001_initial_budget_downward_jumps/_proof|_proof]]: An expanding return gives a contracting inverse selector for regular initial budgets, contradicting the quadratic cost of explicit outward prefixes.

[[theory/models_computation/L1001_initial_budget_downward_jumps/evidence/_index|evidence/]]: Exact return-word, affine-intercept, inverse-selector and finite positive-pair clock checks for the initial-budget theorem.

***

The [proof](_proof.md) combines two positive-integer families. The starts
$2^L-1,2^L$ force an initial budget of order $L^2$. An expanding adjacent
return makes any budget with uniformly bounded downward unit increments
at most logarithmic in its argument. These requirements conflict.

**Standing: author tier 0.** The finite return identity is re-derived from
its two parity words; the asymptotic contradiction is an analytic proof.
No independent review, Lean proof or convergence conclusion is asserted.

**Dependency role.** Only the 22-step expanding adjacent return from
[[theory/models_computation/pair_trace/L1401_discounted_potential_obstruction/return_witnesses|L1401's
retained witnesses]] is consumed. Its discounted-potential exclusions are
not hypotheses of this result.

## Scope

The function may depend arbitrarily on the current endpoints and on the
odd-count difference. Thus it may include the primitive intercept and the
actual holding clock $v_2(X-Y)$, which are determined by those arguments.
The bounded drift and the quadratic lower bound have constants independent
of the original start. A bound depending on the original annulus is a
different hypothesis.

Without the regularity condition on the initial budget, existence of such
a stationary potential is equivalent to universal convergence; the proof
explains both implications. This theorem excludes a regularity assumption
on that equivalent supplier. It does not exclude arbitrary arithmetic
potentials, signed annular estimates or time-dependent corrections.

The [[research/spine_potential/adjacent_pair_trace/actual_clock_repair|actual
clock attempt]] explains how the obstruction defeats a monotone endpoint
height repair of the fair-kernel argument, and identifies the surviving
signed-transfer gap.

## Verification

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/L1001_initial_budget_downward_jumps/evidence/main.py

The driver reconstructs both return words and affine constants, checks
the exact integer inverse selector used in the proof, and verifies the
outward and holding-clock families at their stated finite fixtures.
These checks support the formulas; they do not replace the proof of the
unbounded-jump conclusion.

## Roadmap

The stated downward-jump obstruction for stationary coercive bounded-drift potentials is closed at author standing (tier 0; no independent review or Lean formalization). Resolving the surviving signed-transfer or annulus-dependent gap in [[research/spine_potential/adjacent_pair_trace/actual_clock_repair|the actual-clock attempt]] remains open.
