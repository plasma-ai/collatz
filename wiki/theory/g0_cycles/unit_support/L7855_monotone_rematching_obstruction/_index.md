---
name: theory/g0_cycles/unit_support/L7855_monotone_rematching_obstruction
desc: |
  Proper componentwise descent cannot be rematched into cycles with the same edge count and exponent total.
tags: []
sources: []
id: L7855
statement: |
  Let mu>0 and c!=0 be real numbers, and let positive source states n_i
  with positive right sides satisfy mu*n_i+c=2^(a_i)*n_(i+1) cyclically,
  for i=1,...,k and E=sum a_i. Let 0<m_i<=n_i, with at least one strict
  inequality and every mu*m_i+c positive. No permutation pi and exponents b_i
  with sum b_i=E satisfy mu*m_i+c=2^(b_i)*m_(pi(i)) for every i.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:01:49Z
---

# theory/g0_cycles/unit_support/L7855_monotone_rematching_obstruction

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7855_monotone_rematching_obstruction/_proof|_proof]]: Self-contained author proof with its exact scope and limitations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is not independently reviewed.

The obstruction allows arbitrary rematching into a union of cycles and
a different exponent word, provided the total exponent stays fixed.
Admissible odd-index Pell descents retain their edge exponents, so this
excludes that proposed simultaneous-descent repair. It does not bound the
number of nonclosing descendants, or cover operations changing the exponent
total, deleting edges, or duplicating edges.

## Roadmap

The stated result is proved at author standing. [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/_index|The support-generation sketch]] retains the separate ordered-source growth gap; this result does not settle the positive periodic-point target.
