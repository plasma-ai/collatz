---
name: theory/g2_divergence/L4919_exact_primitive_fixed_precision_optimizer/_proof
title: Proof of L4919
desc: |
  Complete author argument with explicit scope, original prices and finite controls.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Proof of L4919

***

**Standing.** Author-recorded arguments and finite exact checks, without independent review or Lean verification. The sourcewise L528 supplier remains open. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/evidence/_index|The evidence page states the computational scope]].

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/_index|the unweighted prefix model]]; all prices refer to the original coefficients.

Five exact coefficient rows in the linked evidence owner's `assets/precision_rows.json` were
obtained by integer lattice reduction on the initial-zero and dyadic-output
constraints. The checker reads those vectors and independently reconstructs
their zeros, prices, full content and fixed-precision optima. It does not
replay the discovery search or assert price optimality.

## Scope of finite searches

1. A finite list of prices near y^0.4 does not prove an o(sqrt(y)) family.
   The specified search cap itself is asymptotically sub-square-root, but
   nonemptiness under that cap as y grows was not proved. The constant-price formula (B10) in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/ecce_boundary|the special exit construction]]
   separately proves a uniform constant-price family at bounded exit.
2. At y=655360910, the selected coefficient 1759216161 is not the nearest
   integer to 2^60/y; 1759216162 is nearer. The relevant class has an ODD
   coefficient. Odd rounding, with the asymmetric l1 objective, is required.
3. d=1 is not equality in Q<=y/d. Equality for y>1 requires the primitive
   constant coordinate to vanish. The positive fractions of y
   need not approach y. They are exact calibrations inside the consumer.
4. A finite basis-box search at raw threshold M neither restricts v2(f(y)) to M nor proves global
   optimality of its finite basis box. For the “at least M” class its
   supremum is y, not a finite-box value. Consequently a finite-box
   value is not a certified precision ceiling.

For a fixed integer y>1 and N>v2(y), the following finite calculation
gives the exact optimum among primitive forms with odd leading coefficient.
At exact primitive precision N, orient the
evaluation positively and write

    f=(a,2^N d-y a), a odd, d positive odd, gcd(a,d)=1.

For fixed d the l1 norm is minimized at the two admissible odd integers
bracketing 2^N d/y, skipping those not coprime to d. A feasible quality q0
from d=1 gives the rigorous cutoff d<=floor(y/q0), because Q<=y/d.
Checking these finitely many odd d proves the exact optimum. All arithmetic
in the replacement is integral or rational.

| y | N | d of the retained primitive row | exact optimal Q at N | retained row / optimum |
|---|---:|---:|---|---:|
| 656270 | 33 | 1 | 2^33/29651 | 1 |
| 655360910 | 60 | 1 | 2^60/2206396627 | 1 |
| 41943098254 | 66 | 1 | 2^66/5749739731 | 1 |
| 655360910 | 43 | 61 | 2^43/3411845 | 1 |
| 4194362254 | 42 | 529 | 2^42/619699 | 1 |

The original full-kernel rows attain these unrestricted fixed-precision
optima at the original prices retained with their exact coefficient vectors. This remains a finite statement. It is not an optimum
over all precisions at a price cap, a price minimum, or a cofinal supplier.

## Nonzero rational-source and determinant controls

For a rational two-adic source nu=p/q in lowest terms, q positive odd,
and a nonzero evaluated integer form A*nu+B, the integer pA+qB is
nonzero. Thus

    2^v2(A*nu+B)<=|pA+qB|<=max(|p|,q)(|A|+|B|).

Nonzero certificates at this source have bounded quality. A vanishing
form (q,-p) is a different case. The unrestricted seed characterization
in L1014 allows that case when it has no positive integer root; it does
not say that every rational noninteger source has arbitrarily strong
nonzero first failures.

For two integer rows with precisions M1,M2 at the same source,
2^min(M1,M2) divides their determinant. Its absolute value is bounded
by the product of their l1 norms. Eliminating the leading coordinate
produces a constant form whose primitive quality is exactly one when
nonzero. This excludes that elimination output as a height supplier;
it does not exclude joint row selection using additional orbit structure.
