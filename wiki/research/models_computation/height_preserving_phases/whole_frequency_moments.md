---
name: research/models_computation/height_preserving_phases/whole_frequency_moments
title: "Whole-frequency moments of the generated law"
desc: "A positive cyclic law reduces uniform decay to full-boundary smoothing; exact shortcut failures and separate integer interfaces remain."
tags: []
sources: []
created: 2026-10-25T02:30:00Z
updated: 2026-10-25T02:30:00Z
---

# Whole-frequency moments of the generated law

[[research/models_computation/height_preserving_phases/_index|..]]

***

The selected tool is the entire generated frequency field, rather than a
potential assigned independently to each arithmetic state.
[[theory/models_computation/L1006_generated_moment_smoothing/_index|L1006 proves the positive-law construction and the conditional moment inequality]];
its proof retains the complete derivations and counterexample limits.

## Conditional argument

1. With p(b)=(b-1)2^(-b), phi(t)=7/8+cos(2*pi*t)/8, construct F_n from
   the constant boundary using K_n[phi*lift F_(n-2)]. It is the Fourier
   transform of a single consistent probability law on the 3-adic integers.
2. For any fixed integer p, R_(n,p)=sum_units F_n^p is the central excess
   3^n mu_n^(*p)(0)-3^(n-1)mu_(n-1)^(*p)(0). Existence of an exponentially
   decaying fixed moment is equivalent to a uniform positive-field rate
   and to the EO positive-phase supplier. Moments p<=16 cannot work.
3. The quadratic expansion and exact height-gap resolvents prove
   R_(m+2,p)<= [9*(7/8)^p+W_p*(153/98)*sigma_(m,p)^(1-2/p)]R_(m,p).
4. **[GAP H-S64]** Prove eventual sigma_(m,64)<=3/5 on the actual field.
   [[theory/models_computation/L1007_generated_field_smoothing/_index|The exact open statement and its first test]] retain both boundary conditions.
   This would yield R_(n,64)<=C*(31/32)^(n/2), hence EO and (H).
5. **[GAP density]** A positive rate in (H) is not universal convergence.
   [[theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_index|The conditional density theorem]] still needs its predecessor lower-density
   and exponent-comparison inputs. No positive-integer orbit is selected by
   the Fourier construction itself.

Alternatively, [[theory/models_computation/L1008_quadratic_branch_supplier/_index|H-Q2]]
would supply the moment rate at exponent 32 by preserving more coarse-phase
information. H-S64 is not asserted to imply that particular bound. Neither
specific sufficient input has a proved necessity or strict-weakness result.

## Failed closures and possible repair

Every fixed-block arbitrary-input norm bound strong enough to pay for the
conductor expansion fails on coherent intervals of powers of two. Completing
these inputs to Fourier transforms of positive full-support probability
measures preserves the failure. One or two exact generated steps also leave
smoothing ratios greater than 99/100 at arbitrarily large conductors. These
families do not start from the original boundary F_0=1.

On the actual field, the height-three contribution is positive at the exact
first cells, and its proposed constant margin fails at m=4,p=64. Separate
branch norms and discarding the coarse phases fail at n=4,p=32. The eventual
H-S64 statement remains open after these shortcuts are rejected. Its first
test must control the actual moment mass on nearly invariant power intervals
and the mass outside them. A power-window census alone does not do that.

The base-five analogue admits a subexponential coherent family, although
its first finite moment comparisons also contract. The binary budget in
that construction fails at base three. Negation preserves the positive field,
so the 3x-1 distinction also requires the separate positive-integer interface.
No full-rate assertion follows from either the finite census or positivity.
