---
name: theory/spine_potential/record_incidence/L8726_absolute_fourier_endpoint_cost
title: "Growing absolute Fourier cost at an empty positive window"
desc: "Growing absolute Fourier cost at an empty positive window."
tags: []
sources: []
id: L8726
statement: "For every integer n>=24 put d=2^(n+2), Y=floor((3/2)^n), m=floor(n/8), and r_i=(-2^i 3^(-i-2) modulo d) in {0,...,d-1} for 0<=i<m. These are the source residues of the A/B words A^i B A^(n-i-1), and none lies in [1,Y]. With S(h)=sum_i exp(-2 pi i h r_i/d), D_Y(h)=sum_{j=1}^Y exp(2 pi i h j/d), and M=d^(-1) sum_{h modulo d}|S(h)D_Y(h)|, one has M^2 >= 3m^2 Y^2/((2m-1)(2Y^2+1)) >= m^2/(2m-1). Thus an absolute Fourier majorant for every separately charged same-count subfamily cannot have bounded endpoint error in this fixed window."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:04:11Z
updated: 2026-10-28T03:04:11Z
---

# Growing absolute Fourier cost at an empty positive window

[[theory/spine_potential/record_incidence/_index|..]]

[[theory/spine_potential/record_incidence/L8726_absolute_fourier_endpoint_cost/_proof|_proof]]: Exact pair-sum separation and second and fourth Fourier moments at a fixed empty window.

[[theory/spine_potential/record_incidence/L8726_absolute_fourier_endpoint_cost/evidence/_index|evidence/]]: Exact author replay for the stated finite obligations.

***

## Statement and conventions

For every integer n>=24 put d=2^(n+2), Y=floor((3/2)^n), m=floor(n/8), and r_i=(-2^i 3^(-i-2) modulo d) in {0,...,d-1} for 0<=i<m. These are the source residues of the A/B words A^i B A^(n-i-1), and none lies in [1,Y]. With S(h)=sum_i exp(-2 pi i h r_i/d), D_Y(h)=sum_{j=1}^Y exp(2 pi i h j/d), and M=d^(-1) sum_{h modulo d}|S(h)D_Y(h)|, one has M^2 >= 3m^2 Y^2/((2m-1)(2Y^2+1)) >= m^2/(2m-1). Thus an absolute Fourier majorant for every separately charged same-count subfamily cannot have bounded endpoint error in this fixed window.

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
uv run --no-sync python wiki/theory/spine_potential/record_incidence/L8726_absolute_fourier_endpoint_cost/evidence/main.py
```

The evidence index states the checked scope. The shared full replay takes
about a minute; the selected claim's check is no longer than that.

## Roadmap

The stated proposition has no remaining mathematical obligation at author
standing. Its limitations and role in the still-open exclusion problem are
recorded in the [[research/spine_potential/record_incidence/_index|conditional
counting sketch]].
