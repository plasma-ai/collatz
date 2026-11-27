---
name: theory/g1_tower/L3590_normal_cut_root_geometry
desc: A planar coefficient norm relates area, root length and real width, preventing uncharged volume from supplying root-free gain.
tags: []
sources: []
id: L3590
statement: |
  Let M be an integer, h a norm on R^2, A the area of {h<=1},
  r=h(1,-M), b=max_(h(a,c)<=1)|Ma+c|, and D a positive integer.
  Then 2b<=Ar<=4b. For V=DA, b^2/V<=Ar^2/(4D)<=4b^2/V.
  Every z in Z^2 with Mz_1+z_2 a nonzero multiple of D has h(z)>=D/b.
  The least such norm mu satisfies D/b<=mu<=D/b+r/2.
  If V>4b^2, every source-lattice vector of norm at most 2 sqrt(D/A)
  lies on the actual-root line. Thus bounded b and V tending to infinity
  force failure of the relative-root volume test Ar^2>4D.
  The rational norms h_n(a,c)=|a|+|c-2a|/(2/3)^n at M=7,D=2^(2n)
  have V and r tending to infinity, but b=9 and Ar^2/(4D) tending to zero.
  These conclusions apply to the full normal-cut coefficient norm of L3200;
  no unbounded gain or infinite H1 integer orbit is asserted.
status: proved
tier: 0
depends_on: [L3200]
created: 2026-10-27T03:17:04Z
updated: 2026-10-27T03:30:17Z
---

# theory/g1_tower/L3590_normal_cut_root_geometry

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3590_normal_cut_root_geometry/_proof|_proof]]: Central chords, a source lattice and an exact strip model identify relative root length as the missing volume condition.

***

**Standing.** Author-recorded proof, tier 0. The stated finite-dimensional or explicitly constructed conclusion is proved here; no independent review or solution of L527 is claimed.

**Dependency role.** [[theory/g1_tower/L3200_normal_cut_quotient_norm/_index|L3200 supplies the complete normal-cut coefficient norm and unique rational lift]]. The planar inequalities themselves hold for every norm.

The complete argument is in [_proof.md](_proof.md). [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/root_geometry/_index|The source-root geometry argument records the failed supplier, its exact finite controls and its arithmetic repair]]. [[theory/g1_tower/L3184_primitive_quotient_width/_index|L3184 supplies a compatible paid affine-slice comparison]], not a new lower supplier.

**How to verify.** Read the proof and run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/root_geometry/evidence/main.py`. It recomputes seven exact norm polygons and six abstract strips, retaining the original source and full coefficient cost. The first four polygons are full normal-cut norms; the three cycle controls are two-row subspace norms.

## Roadmap

The stated geometric comparison is complete. The open L527 input is an arithmetic exclusion of persistent root capture, with the actual coefficient-prefix rule and its escaping height paid.
