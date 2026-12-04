---
name: theory/spine_potential/L10512_binary_polynomial_clearing_obstruction
title: "Polynomial clearing cannot make aperiodic binary coefficients decay"
desc: "Reduction modulo a prime rules out coefficient decay after a nonzero polynomial multiplier, for aperiodic binary series and their affine state series."
tags: []
sources: []
id: L10512
statement: |
  Let F(z)=sum_(j>=0) e_j z^j have binary coefficients which are not
  eventually periodic. For every prime ell and every nonzero polynomial
  D in Q_ell[z], the coefficients of D F do not tend to zero ell-adically.
  The same assertion holds over any finite extension of Q_ell.
  If Y(z)=sum_(j>=0) y_j z^j satisfies
  (128-243z)Y=128y_0+115zF, no nonzero polynomial D over those fields
  can make the coefficients of D Y tend to zero either.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T22:50:00Z
updated: 2026-10-28T23:02:19Z
---

# Polynomial clearing cannot make aperiodic binary coefficients decay

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10512_binary_polynomial_clearing_obstruction/_proof|_proof]]: Reduction modulo a prime rules out coefficient decay after a nonzero polynomial multiplier, for aperiodic binary series and their affine state series.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
has no independent verification or Lean warrant.

The [[research/spine_potential/ge_bin_source_forms/short_forms|source-conditioned selection argument]]
explains the role and limits of this result in GE_bin, which remains open.

## Roadmap

There is no open deduction in the stated result. It does not supply an affordable nonvanishing form on every hypothetical positive source.

## How to verify

Read the statement and its proof. The
[[research/spine_potential/ge_bin_source_forms/evidence/_index|shared exact evidence]]
checks retained finite witnesses and algebra, not the infinite exclusion.
From the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~
