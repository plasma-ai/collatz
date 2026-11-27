---
name: theory/g1_tower/L10742_primitive_contact_directions
desc: "Every rank-two integral image contains every primitive affine direction after full output-content division, while sufficiently wide rectangular contacts have relative index supported at two and three."
tags: []
sources: []
id: L10742
statement: |
  Let Phi be an integer-linear map from an integral coefficient lattice
  to Z^2 with rank-two image L. Every primitive pair in Z^2 is the
  primitive part of Phi(v) for some integral v. More explicitly, if
  lifted image-basis rows are (A,B),(0,C), with A,C>0, then a primitive
  pair (x,y) has a lift with image AC(x,y).
  For integers d>=1,N,S>=0,B, let Phi_H(p,q) equal
  (2^d 3^S pbar,2^d B pbar+2^N qbar), where p,q have degree at most H,
  pbar=3^(Hd)p(2^d/3^d), and qbar is defined similarly. Let Lambda_H
  consist of the integral pairs satisfying p f+q=O(w^h) at zero and
  p g+q=O(w^(H-h)) at infinity, with f a rational formal power
  series in w and g a rational formal power series in 1/w.
  If H>=2h>=0, put c=2^(hd)3^((H-h)d). Then
  c Phi_H(Z[w]_(<=H)^2) is contained in Phi_H(Lambda_H), which is
  contained in Phi_H(Z[w]_(<=H)^2). Its relative index divides c^2.
  No coefficient-lift norm, nonroot value or useful source gain is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T17:57:00Z
updated: 2026-10-28T18:11:54Z
---

# theory/g1_tower/L10742_primitive_contact_directions

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10742_primitive_contact_directions/_proof|_proof]]: Complete author argument with every source, denominator, content and scope condition retained.

***

**Standing.** Author-recorded, tier0. The complete [proof](_proof.md)
has no independent whole-statement review or formal warrant.

**Significance.** The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/priced_sections/_index|original-source construction sketch]] uses this result
at its stated scope. It does not prove L527 or supply a uniform cofinal
estimate on one actual H1 source.

**Integrality and controls.** The integer-polynomial consumer uses one
fixed positive ordinary integer and a nonzero actual value. Finite parity
realizers, rational sources and 2-adic words do not replace that hypothesis.
The algebraic statements do not exclude the inhabited signed or quinary
controls; no positive-three H1 selector is silently transferred to them.

**How to verify.** Read the proof and the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/priced_sections/finite_tests|exact finite comparisons]]. From the repository
root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/priced_sections/evidence/main.py
```

The finite tests check complete original coefficients, content, norm and
source precision. The general statements rely on the proof, not a census.

## Roadmap

The stated algebraic or conditional estimate is proved at author standing.
The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/priced_sections/_index|cofinal original gain and arbitrary-H1 selection]]
remain open; no strictly weaker keystone classification is asserted.
