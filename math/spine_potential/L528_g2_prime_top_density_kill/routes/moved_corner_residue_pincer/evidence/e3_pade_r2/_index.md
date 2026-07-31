---
name: spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e3_pade_r2
desc: |
  The r=2 Pade determinant leg: the page's asserted machine results
  made re-runnable (4,032 regime pairs, raw ratio -1/24, cleared -6,
  266,240-triple rescaling sweep, v_3(alpha) = 0 identically), plus
  the sharpening -- the ratio is a polynomial identity
  det = -(1/24)(a1 a2 (a1-a2))^3, so r=2 nonvanishing is free at
  every distinct nonzero parameter pair and the finite sweep is a
  corollary.
tags: []
sources: []
created: 2026-07-31T03:35:00Z
updated: 2026-07-31T03:37:04Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e3_pade_r2

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e3_pade_r2/FORMULATION|FORMULATION]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e3_pade_r2/determinant_probe.py|determinant_probe.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e3_pade_r2/independent_h1.out|independent_h1.out]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e3_pade_r2/independent_h1.py|independent_h1.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e3_pade_r2/output/_index|output/]]: ...

***

Contents: `FORMULATION.md` (pins, both normalizations, scope-honesty
line on the sweep's tautology status), `determinant_probe.py` (the
driver: 4,032 pairs, the rescaling sweep, two mutation controls; exit
0 = green), `independent_h1.py` (independent implementation from the
source's printed formulas: arbitrary-parameter ratios, the clearing
factors, the `v_3` wall, and the polynomial-identity grid proof; exit
0 = green), `output/results.json`, `independent_h1.out`. The
reproduction CONFIRMS the page prose — no number changed; the identity
strengthens it (the degeneracy horn cannot be forced at `r = 2` by any
parameter choice).
