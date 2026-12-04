---
name: theory/spine_potential/record_incidence/L8724_fixed_source_counting_consumers
title: "Counting consequences of an infinite positive source"
desc: "Counting consequences of an infinite positive source."
tags: []
sources: []
id: L8724
statement: "Let F be the partial map F_A(k)=3k/2 on even positive integers and F_B(k)=(9k+1)/8 on positive integers congruent to 7 modulo 8. Let E_n be its n-step forward domain, R_n its n-step inverse domain, C_n(Y)=|E_n intersect [1,Y]| and J_n(Y)=|E_n intersect R_n intersect [1,Y]|. Put beta=ln(4/3)/(ln(3/2) ln(log_2 3)). If one positive integer k_0 has an infinite F-path, then for every fixed K>0 and rho>1, C_n(K rho^n) >= (ln(rho)/ln(3/2)) n + beta ln n - O_{k_0,K,rho}(1), and J_t(K(9/4)^t) >= t + beta ln t - O_{k_0,K}(1)."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:04:11Z
updated: 2026-10-28T03:04:11Z
---

# Counting consequences of an infinite positive source

[[theory/spine_potential/record_incidence/_index|..]]

[[theory/spine_potential/record_incidence/L8724_fixed_source_counting_consumers/_proof|_proof]]: Exact pullback with cutoff and a branch-count logarithmic excess.

[[theory/spine_potential/record_incidence/L8724_fixed_source_counting_consumers/evidence/_index|evidence/]]: Exact author replay for the stated finite obligations.

***

## Statement and conventions

Let F be the partial map F_A(k)=3k/2 on even positive integers and F_B(k)=(9k+1)/8 on positive integers congruent to 7 modulo 8. Let E_n be its n-step forward domain, R_n its n-step inverse domain, C_n(Y)=|E_n intersect [1,Y]| and J_n(Y)=|E_n intersect R_n intersect [1,Y]|. Put beta=ln(4/3)/(ln(3/2) ln(log_2 3)). If one positive integer k_0 has an infinite F-path, then for every fixed K>0 and rho>1, C_n(K rho^n) >= (ln(rho)/ln(3/2)) n + beta ln n - O_{k_0,K,rho}(1), and J_t(K(9/4)^t) >= t + beta ln t - O_{k_0,K}(1).

The partial map is always the literal positive-integer map, with the branch
congruences retained. Counts of finite residues do not assert that one fixed
ordinary source realizes all their depths.

## Standing

Proved at author standing (tier 0). The [full argument](_proof.md) records
its hypotheses and scope. No independent mathematical review or Lean
verification is claimed. The finite checks do not replace the argument's
infinite or asymptotic steps.

## How to verify

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/spine_potential/record_incidence/L8724_fixed_source_counting_consumers/evidence/main.py
```

The evidence index states the checked scope. The shared full replay takes
about a minute; the selected claim's check is no longer than that.

## Roadmap

The stated proposition has no remaining mathematical obligation at author
standing. Its limitations and role in the still-open exclusion problem are
recorded in the [[research/spine_potential/record_incidence/_index|conditional
counting sketch]].
