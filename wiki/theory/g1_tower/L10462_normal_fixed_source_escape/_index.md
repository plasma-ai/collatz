---
name: theory/g1_tower/L10462_normal_fixed_source_escape
title: Cofinal fixed-source escape at exact normal orders
desc: Adjacent normal approximants cannot remain captured by one fixed evaluation unless the original series is rational, regardless of ternary reduction.
id: L10462
statement: |
  Let F be a nonrational formal power series with rational coefficients,
  q a nonzero rational number and C a fixed rational number.
  For each n>=3 choose any nonzero polynomial Q_n of degree at most n-2
  such that [Q_n F]_l=0 for n<=l<2n-2, and put P_n=[Q_n F]_<n.
  Such Q_n exist. Then P_n(q)+C Q_n(q)!=0 for infinitely many n.
  More precisely P_n Q_(n+1)-P_(n+1)Q_n is a scalar multiple of z^(2n-2);
  if both pairs are captured by C at q, that scalar is zero.
  Clearing coefficient denominators gives integral representatives, with
  no height bound. No hypothesis on reduction modulo three is required.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:15:00Z
updated: 2026-10-29T03:24:25Z
---

# Cofinal fixed-source escape at exact normal orders

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10462_normal_fixed_source_escape/_proof|_proof]]: The cross product is a monomial; a common nonzero evaluation root forces equality, and consecutive equality would make the series rational.

***

The [proof](_proof.md) uses the exact adjacent-order degree boundary.
It applies when every fixed primitive ternary reduction is polynomial.
It does not assert rank two at an individual normal order; the linear
kernel is generically one-dimensional.

**Standing.** Author-recorded proof, tier 0. No independent review or
coefficient-price conclusion is claimed. Compared with the rectangular
rank statement of L10449, the fixed evaluation supplies the extra root
at the normal-order boundary.

The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/selected_source_characters|source-character sketch]]
explains why full H1 gives nonrationality and how the supplied forms enter
the degree-four module. Availability and affordable selection remain
different conclusions.

## Roadmap

The stated qualitative escape is closed at author standing. A quantitative
price at these same cofinal orders remains open.
