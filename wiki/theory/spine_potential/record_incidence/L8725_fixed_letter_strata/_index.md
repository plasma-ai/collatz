---
name: theory/spine_potential/record_incidence/L8725_fixed_letter_strata
title: "Eventual clearance of fixed letter-count strata"
desc: "Eventual clearance of fixed letter-count strata."
tags: []
sources: []
id: L8725
statement: "For the partial positive-integer map F_A(k)=3k/2 on even k and F_B(k)=(9k+1)/8 on k congruent to 7 modulo 8, fix K>0 and a nonnegative integer H. If 1<=rho<2, then for all sufficiently large n no source 1<=k<=K rho^n admits n steps with at most H B letters. If 1<=rho<8, then for all sufficiently large n no such source admits n steps with at most H A letters. These conclusions use the fixed-dimensional finite-place rational Subspace Theorem and assert no effective threshold or uniformity in H."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:04:11Z
updated: 2026-10-28T03:04:11Z
---

# Eventual clearance of fixed letter-count strata

[[theory/spine_potential/record_incidence/_index|..]]

[[theory/spine_potential/record_incidence/L8725_fixed_letter_strata/_proof|_proof]]: Fixed forms, product and height bounds, and induction excluding every exceptional hyperplane.

[[theory/spine_potential/record_incidence/L8725_fixed_letter_strata/evidence/_index|evidence/]]: Exact author replay for the stated finite obligations.

***

## Statement and conventions

For the partial positive-integer map F_A(k)=3k/2 on even k and F_B(k)=(9k+1)/8 on k congruent to 7 modulo 8, fix K>0 and a nonnegative integer H. If 1<=rho<2, then for all sufficiently large n no source 1<=k<=K rho^n admits n steps with at most H B letters. If 1<=rho<8, then for all sufficiently large n no such source admits n steps with at most H A letters. These conclusions use the fixed-dimensional finite-place rational Subspace Theorem and assert no effective threshold or uniformity in H.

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
uv run --no-sync python wiki/theory/spine_potential/record_incidence/L8725_fixed_letter_strata/evidence/main.py
```

The evidence index states the checked scope. The shared full replay takes
about a minute; the selected claim's check is no longer than that. The
classical Subspace Theorem used by L8725 is an external published premise,
not an executable certificate.

## Roadmap

The stated proposition has no remaining mathematical obligation at author
standing. Its limitations and role in the still-open exclusion problem are
recorded in the [[research/spine_potential/record_incidence/_index|conditional
counting sketch]].
