---
name: theory/g1_tower/L3453_contact_defect_image_update
desc: A scalar contact defect determines the exact next integral evaluation image, its odd index and an explicit coefficient lift.
tags: []
sources: []
id: L3453
statement: |
  Let Phi be an integer formal series, D>=1 and L>D. Let K(D,L)
  consist of integral pairs of degree at most D with Q Phi-P=O(X^L),
  and let Lambda(D,L) be their image (3^D P(2/3),3^D Q(2/3)).
  Write alpha(D,L)Z for the image of the first defect [X^L](Q Phi-P)
  on K(D,L), with alpha nonnegative, and beta=2 alpha(D-1,L).
  Then ker(ev_D)=(3X-2)K(D-1,L), and the quotient of Lambda(D,L)
  by Lambda(D,L+1) is alpha(D,L)Z/beta Z. If alpha=0 the image
  is unchanged; if alpha>0 and beta=0 its rank drops one; otherwise
  the finite index is beta/alpha. For a full image basis v,w with
  integral lifts u_v,u_w and defects c,d, the next image consists
  exactly of kv+lw with kc+ld divisible by beta. When beta>0 a
  Bezout lower-kernel witness gives an explicit integral lift
  ku_v+lu_w-((kc+ld)/beta)z, with ev(z)=0, defect(z)=beta and the
  triangle-inequality coefficient-height bound. Odd saturation of
  an image of index 2^h m, m odd, has index 2^h and multiplies back
  into the actual image by m, but need not have source precision h.
  If its B projection contains an odd integer and its graph phase
  is theta, the exact common precision for f in Z_2 is
  min(h,v2(theta-f)). An actual positive reset prefix has index
  9*2^25 and common precision 24 at (D,L)=(9,17).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:51:44Z
updated: 2026-10-27T11:51:44Z
---

# theory/g1_tower/L3453_contact_defect_image_update

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3453_contact_defect_image_update/_proof|_proof]]: The contact quotient follows by taking the first defect modulo the evaluation kernel; odd saturation retains a separate source phase.

[[theory/g1_tower/L3453_contact_defect_image_update/evidence/_index|evidence/]]: Complete contact quotients, actual coefficient lifts and an odd-saturation source-phase control.

***

**Standing.** Author-recorded algebraic proof and exact finite evidence, tier 0.
No cofinal coefficient-height or lift-phase bound is asserted.

The [_proof.md](_proof.md) derives the quotient, including its zero and
rank-drop cases. The phase-control source is realized by a positive shortcut-T
orbit through every stated reset; its infinite continuation is not specified.

**How to verify.** From the repository root, run
`uv run --no-sync python wiki/theory/g1_tower/L3453_contact_defect_image_update/evidence/main.py`.
The driver checks complete primitive kernels, actual lift corrections and
the source-phase counterexample. It uses exact integer and rational arithmetic.

## Roadmap

The [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/contact_lift_phases|contact and lift-phase sketch]] uses this quotient to transport actual coefficient
pairs at the same cut as their index. The next requirement is quantitative:
the Bezout correction and the phases of its lift cosets must be affordable.
[[theory/g1_tower/L3456_integral_lift_phase_bound/_index|L3456 gives exact lower certificates for those cosets]], together with a finite repair
by a different source row.
