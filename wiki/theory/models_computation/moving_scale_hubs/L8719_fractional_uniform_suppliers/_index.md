---
name: theory/models_computation/moving_scale_hubs/L8719_fractional_uniform_suppliers
title: Uniform fractional return and discrepancy bounds
desc: Two open finite-height estimates for actual first-exit components would close the fractional boundedness consumer.
id: L8719
statement: 'For shortcut 3x+1, use the actual-source quantities p=5/3, E_A, F_A and Zhat_A of L8718, with J=ceil(2 log_2(A)/3). There exist constants K_Q,K_Z>=0 and A0>=2 such that F_A<=2E_A+K_Q A and Zhat_A<=K_Z A for every dyadic A>=A0.'
status: open
depends_on:
- L8718
created: 2026-10-28T01:35:00Z
updated: 2026-10-28T03:23:11Z
---

# Uniform fractional return and discrepancy bounds

[[theory/models_computation/moving_scale_hubs/_index|..]]

***

**Dependency roles.**
[[theory/models_computation/moving_scale_hubs/L8718_fractional_component_consumer/_index|L8718 defines the quantities, pays their complete tails and proves their joint sufficiency]].
The two inequalities themselves are unproved. Neither an implication from
boundedness nor a strict weakening of boundedness is established.

For source scales 256,512,1024,2048,4096 the stronger complete return
inequality holds with \(K_Q=3\). For source scales 256,512,1024,2048 the
stronger complete discrepancy inequality holds with \(K_Z=11\).
Both controls also admit small finite constants. These are calibrated
finite certificates, not evidence of eventual validity or separation of
the maps. Every two-cohort panel uses only original integers below 4096.

The [[research/models_computation/moving_scale_hubs/fractional_potential|component-price sketch]]
retains the positive covariance, boundary roots and nonlinear remainder.
An arbitrary-input norm bound and a favorable corrected covariance sign
fail at explicit finite witnesses; those failures do not refute this
actual-source, eventual statement.

The [[research/models_computation/moving_scale_hubs/residue_forcing|exact residue hierarchy]]
includes both boundary roots and the missing fine digit. Its full-box
Poisson equation admits an oscillation resolvent at most \(3d\) at
modulus \(3^d\), but its forcing includes the unknown cohort discrepancy
and its stationary projection leaves a mean price unpaid. The
[[research/models_computation/moving_scale_hubs/root_first_dip|first-dip root partition]]
retains landing multiplicities and the fractional cross price; its
weighted-landing bound also lacks a uniform estimate. Neither supplier
in this card is discharged. The
[[research/models_computation/moving_scale_hubs/fractional_potential|relaxed consumer]]
shows that errors \(O(A^{17/16})\) would already suffice, but those
antecedents are open too.

## How to reproduce the finite tests

From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --credit-only
~~~

The [[research/models_computation/moving_scale_hubs/evidence/_index|evidence contract]]
specifies complete ternary stopping, exact cube-root enclosures and rigorous
quinary future bounds.

## Roadmap

Prove the uniform return comparison and the uniform discrepancy bound,
or refute either with its eventual, all-dyadic quantifiers retained.
The quadratic supplier L8715 remains a distinct open route; no implication
between the two suppliers is asserted.
