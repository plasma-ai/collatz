---
name: theory/g1_tower/L3978_dyadic_defect_source_irrationality/evidence
desc: Formal coefficient divisors, complete ordinary-source polynomials, exact Taylor valuations, rational cubic bounds, controls and the TM rank boundary.
tags: []
sources: []
created: 2026-10-28T21:03:33Z
updated: 2026-10-28T21:50:19Z
---

# theory/g1_tower/L3978_dyadic_defect_source_irrationality/evidence

[[theory/g1_tower/L3978_dyadic_defect_source_irrationality/_index|..]]

[[theory/g1_tower/L3978_dyadic_defect_source_irrationality/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3978_dyadic_defect_source_irrationality/evidence/main.py
```

Default orders are $N=2,4,8,16$, each at offsets $2N$ and $2N+1$.
The driver checks both formal polynomial divisors with the actual
rational parameters reduced modulo 1000000007. For $N\le8$, all
$N+1$ source interpolation nodes are tested, which checks every
modular source coefficient; at $N=16$, nodes zero and one are probes.
A modular nonzero coefficient gives an upper bound on rational
formal content. The written proof supplies the lower bound; the
driver never infers a universal rational divisor from modular samples.

The rational complete original polynomial is then independently
interpolated and checked at an extra point, cleared by its least
denominator and divided by its full coefficient gcd. Source values
are recomputed from complete ordinary words at two precisions.
Every Taylor coefficient at the reference source is checked against
its exact formula, and the actual later defect is included in the
source valuation. No positive root is removed from a scan.

The driver verifies the rational cubic margin, finite instances of
the neighboring-offset interlacing and truncation bounds, and the
retained seed-seven, 3x-1 and 5x+1 controls. Its TM scope tests find
full dense rank at $Q=1$ for orders 4, 6, 8, 12, 16 and 24, and rank
at most five after the specified sampling without binary carries.
The complete source prices of that repair are checked at orders
2, 4 and 6. These negative finite prices are not asymptotic upper
bounds or a refutation of other TM constructions.

Dense formal content is also checked at orders 2, 4, 6, 8, 12 and 16.
The explicit monic highest-source coefficient constrains every rational
common factor; its modular gcd with the constant-source coefficient
certifies that the rational formal content is exactly $Q^{N(N-1)}$
in these cases. This does not bound the specialized integer gcd.
The composed cyclotomic divisor for sampling without carries is
tested at orders 6, 8 and 12, at source nodes zero and one.

A second TM test retains the two-dimensional original polynomial
image obtained by imposing seven formal cancellations instead of
eight at degrees two in both variables. It reconstructs the primitive
normal and the saturated integer plane, refutes double rational
nullspace as a saturation algorithm on this instance, and verifies
the guarded primitive quadratic with precision 1203. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/two_direction_image|image calculation and its cofinal gap]]
are distinct from the clean-window theorem.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/gaussian_contact|contact tests in the Gaussian-base variable]]
rebuild ten maximal-contact kernels, their first residuals and
complete primitive original polynomials. Their two independent
source evaluations, least denominator, full gcd and mod-three
guards are checked. Every tested nonlinear price is negative by
exact integer comparison. This finite test supplies no all-degree
price bound.

Full polynomials, gcds, denominators and diagnostics go to ignored
`output/certificates.json`, never used as input. All inputs are in
the tree; the retained complete-source helpers under L3975, L3969
and the source-arithmetic research page are dependencies. Runtime
is under a few minutes. `--quick` retains source orders 2 and 4,
the full dense-content grid, and composed-divisor order six; it omits
the wider TM price probes and reduces the Gaussian-base contact
grid to degree pairs $(1,2),(2,2),(3,2)$. All guards survive
`python -O`.

These finite checks support the author-recorded proofs of
[[theory/g1_tower/L3977_clean_recurrence_cyclotomic_content/_index|L3977]]
and [[theory/g1_tower/L3978_dyadic_defect_source_irrationality/_index|L3978]].
They do not prove L527.
