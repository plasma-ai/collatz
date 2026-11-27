---
name: theory/g1_tower/L12286_native_whole_image_correction_gap
title: An unbounded integral correction in a whole native image fiber
desc: At fixed normal order five, a literal family has a real coefficient lift of norm one third while every integral lift of the same complete original polynomial has norm at least A/4.
tags: []
sources: []
id: L12286
statement: |
  Let A be a positive multiple of six and let F be an integer formal series
  with F=1+A z^2+O(z^8). At n=5,N=8, impose deg Q_0<=4,
  deg Q_j<=3 for 1<=j<=4 and sum Q_j F^j=O(z^8). Put
  E(Q)=(81 Q_0(2/3),...,81 Q_4(2/3)) and let the coefficient norm
  count only Q_1,...,Q_4. For v_A=(-21-20A-16A^2/3,3,9,12,-3),
  the infimum of this 1-norm over real tuples in the fiber E(Q)=v_A
  is at most 1/3, whereas its minimum over all integral tuples lies
  between A/4 and 5A/3+58. For every even r>=2, A=2(2^r-1)
  is realized by the literal even-letter prefix of a positive integer
  shortcut orbit: take C to be the least positive residue of
  -(2^(r+3)+1)/9 modulo 2^(r+9), and start at x_0=C-1.
  Thus the whole-image integral correction is unbounded at this fixed
  order across literal finite sources. This asserts no obstruction to
  a cofinal bound for one fixed divergent H1 source.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T10:12:00Z
updated: 2026-10-29T10:20:49Z
---

# An unbounded integral correction in a whole native image fiber

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12286_native_whole_image_correction_gap/_proof|_proof]]: A fixed original image imposes 3 b_(2,0)+2 b_(2,1)=1, and the contact row then forces b_(1,3)=-A b_(2,1), giving a lower bound over the entire integral fiber.

***

The [proof](_proof.md) derives a linear constraint on every integral
representative of the complete five-coordinate image. It leaves all
representatives free and uses no prescribed input line or selected basis.

**Standing.** Author-recorded proof, tier 0. The lower and upper bounds
are explicit; no exact minimum or independent review is asserted.

This distinguishes the full original-image question from the
[[theory/g1_tower/L10565_proportional_gap_integral_evaluation_fibers/_index|fixed-input lower bounds]],
whose hypotheses constrain a different fiber. The
[[theory/g1_tower/L12285_native_contact_cofinal_image_rank/_index|cofinal full-rank theorem]]
supplies qualitative image availability and does not bound this correction.

## Roadmap

The stated family and full-fiber bounds are complete at author standing.
Their parameters vary the finite source at fixed order. Joint image
selection and integral correction on one fixed H1 source remain open.
