---
name: theory/g0_cycles/L2960_descent_guarded_context_polynomials
desc: "Descent guards permit nonzero context polynomials beyond the first ordinary lift, with exact degree and forcing-dependent factorial costs."
tags: []
sources: []
id: L2960
statement: >-
  For integers 0<r<Delta and d>=1, P_d(m)=product_(0<=j<d)((m-r)/Delta-j)/d! is integer-valued on r+Delta*Z and satisfies |P_d(m)|<1 for 0<m<r+d*Delta, with zeros exactly r+j*Delta for 0<=j<d. If every such zero has a justified strict forward descent for the unit odd Collatz map, this context cannot occur at the minimum of a positive ordinary unit cycle in that interval. Any nonzero polynomial integer-valued on the class and strictly below one in absolute value throughout the same interval has degree at least d. The fixed divisor of product_(0<=j<d)(u-c*j), over integer u and nonzero integer c, is g_d(c)=product_(p not dividing c) p^(v_p(d!)); literal clearing by q multiplies P_d by q^d*d!/g_d(q). In the eight-row context with past exponent 2 and future (1,1,1,1,1,2,1), the sixteen retained strict descents exclude minima below 26047. No uniform guard supplier or representation as a prescribed actual-row evaluation minor is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T19:34:40Z
updated: 2026-10-27T19:45:02Z
---

# theory/g0_cycles/L2960_descent_guarded_context_polynomials

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2960_descent_guarded_context_polynomials/_proof|_proof]]: Descent guards permit nonzero context polynomials beyond the first ordinary lift, with exact degree and forcing-dependent factorial costs.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and
the declared exact evidence support the stated scope. No independent
verification, formalization, or solution of L526 is claimed.

**Dependency scope.** The integer-valued polynomial, fixed divisor and descent arguments are included here. [[theory/g0_cycles/L2955_affine_context_lattice/_index|L2955]] supplies the contextual comparison with a certificate that must be nonzero using only the local class; it is not an input to this proof. The 306-state calculation compares the polynomial with the explicit [[theory/g0_cycles/L2957_partial_quadratic_context/_index|eight-row quadratic]], whose identity and value are independently reconstructed here.

## How to verify

Read the proof and run the [[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/evidence/_index|shared exact evidence]]
from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/evidence/main.py
```

The evidence checks the declared finite domains and retained witnesses;
the general deductions use the written proof. Cached output is not a premise.

## Roadmap

The scoped proposition is complete at author standing. The
[[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/_index|uniform closed-source context and nonvanishing supplier]]
remains open.
