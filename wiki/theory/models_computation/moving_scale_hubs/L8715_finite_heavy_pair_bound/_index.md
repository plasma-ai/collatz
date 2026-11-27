---
name: theory/models_computation/moving_scale_hubs/L8715_finite_heavy_pair_bound
title: Uniform finite heavy birth-pair bound
desc: The missing arithmetic estimate compares heavy birth pairs with old heavy energy at every sufficiently large dyadic scale.
id: L8715
statement: For shortcut 3x+1, use the complete fixed-source quantities, J_A=ceil(3 log_2(A)/5), m_A=floor(A^(1/4)), E_A^H and Bhat_A^H defined in L8714. There exist C>=0 and A0>=8 such that Bhat_A^H<=(12/5)E_A^H+C A^(5/4) for every dyadic A>=A0.
status: open
depends_on:
- L8714
created: 2026-10-28T00:18:24Z
updated: 2026-10-28T00:18:24Z
---

# Uniform finite heavy birth-pair bound

[[theory/models_computation/moving_scale_hubs/_index|..]]

***

**Dependency roles.**
[[theory/models_computation/moving_scale_hubs/L8714_finite_pair_consumer/_index|L8714 defines the quantities and proves the conditional consumer]].
It pays the light destinations and remote contribution explicitly.

The statement remains open. It implies boundedness with the retained boxed
floor; no converse or strict weakening of that target is established.
There is no independent keystone classification.

The [[research/models_computation/moving_scale_hubs/pair_potential|actual-component sketch]]
keeps complete births, later mergers, newborn-only heavy components and
certified absorption. At source scales 256,512,1024,2048 the estimate holds
with \(C=27\). Analogous control tests hold with \(C=2\) for \(3x-1\)
and \(C=3\) for \(5x+1\). These finite certificates prove neither
eventual validity nor arithmetic separation.

## How to reproduce the finite tests

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --pairs-only
~~~

The [[research/models_computation/moving_scale_hubs/evidence/_index|evidence contract]]
specifies the original-source cohort and unresolved quinary tails.

## Roadmap

Prove the displayed uniform actual-source estimate. A root-corrected
second-moment comparison is first-tested, but its positive covariance and
merger terms remain unpaid. Separate signs, a uniform arbitrary-input norm,
and dropping light parents before transport do not supply it.
The stronger linear-error supplier L8711 remains distinct and open.
