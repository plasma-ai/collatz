---
name: theory/g1_tower/L10779_repunit_coefficient_height
desc: |
  Rationally split repunit quadratics fail, and every surviving large-depth coefficient has exponential height.
tags: []
sources: []
id: L10779
statement: |
  Use the partial prime-power repunit parameters of L10778, impose the signed integer clock and z<=Z, and let d>=max(256,2h). Then F_v(T)=2v T^2-s T+s2 is irreducible over Q. With L=max(ln(2v),ln 3), one has e<4608 L[ln(e/L+1)+12]^2. If e>=2^23, then ln(2v)>e/2^22. In particular this exponential lower bound holds for all such candidates at d>=max(512,2h); it also holds at d>=max(256,2h) if 3^(d u1) divides 2^e+s1 for some integer u1>=1. Every full partner further satisfies ln w>e/2^22-hu ln 2 for the odd part w of v whenever the exponential bound applies. Thus v a power of two cannot supply a full partner at d>=max(256,2^24 h). These bounds concern this repunit subclass, not arbitrary inverse products or arbitrary cycles.
status: proved
tier: 0
depends_on: [L10778, L10773, L328]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T04:39:56Z
---

# theory/g1_tower/L10779_repunit_coefficient_height

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10779_repunit_coefficient_height/_proof|_proof]]: Rationally split repunit quadratics fail, and every surviving large-depth coefficient has exponential height.

***

The coefficient $v$ in the exact quadratic repunit interface must grow
exponentially in the repunit exponent $e$. The rationally factored alternative
is excluded. The interval between this lower bound and the exact upper size
endpoint remains open; an exponential lower bound does not select a residue
or rule out all residues.

**Dependency roles.**
[[theory/g1_tower/L10778_repunit_clock_selection/_index|L10778 supplies
the partial-power interface and first-drop law]];
[[theory/g1_tower/L10773_equal_clock_small_inverse/_index|L10773 supplies
the clock-and-size estimate]]; and
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the
three-map separation used in those estimates]]. The additional published
premise is
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud--Laurent
(1996), Theorem 3]]. Its explicit degree dependence permits changing quadratic
fields; no moving-field Subspace Theorem is used.


**Standing.** Proved at author-recorded tier 0 by the complete argument in
[_proof.md](_proof.md), with the published premises stated there. No independent
review or Lean verification is claimed.

**How to verify.** Read the proof and its exact scope, then run from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py
~~~

The finite checks test identities, integer anchors and specified controls.
They do not replace the infinite arguments or prove an unbounded cycle family.

## Roadmap

The stated claim has no remaining mathematical gap at author standing. The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/repunit_selection|unbounded-depth arithmetic selection and full decoder]]
remain open.
