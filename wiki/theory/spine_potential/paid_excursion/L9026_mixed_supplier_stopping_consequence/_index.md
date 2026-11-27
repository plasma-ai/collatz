---
name: theory/spine_potential/paid_excursion/L9026_mixed_supplier_stopping_consequence
desc: "The global mixed supplier forces a polynomial exceptional population and divergent eighth stopping-time moments."
tags: []
sources: []
id: L9026
statement: |
  For positive shortcut three let sigma(n) be the first time with
  3^o/2^t<1, allowing infinity. Let A(z) count z itself and the
  distinct positive integers reaching z by a nonempty live word.
  Suppose a constant C>=1 satisfies (8/5)^N<=C max(A(z),R_W,O_W)
  for every positive integer realization of every finite live word
  W ending at z, where N is its primitive factor count and R_W,O_W
  are the complete payments of L9019. Put kappa=2 log(8/5)/(3 log(3)).
  Then there is d>0 such that, for every sufficiently large r and
  X=27^r, at least X^kappa/(2C) distinct positive n<X have
  sigma(n)>d X^(kappa/3). They reach one common endpoint below X
  by live words with more than d X^(kappa/3) odd letters. In
  particular X^(-1) times the sum over 1<=n<X of
  min(sigma(n),d X^(kappa/3))^8 is at least a positive constant
  times X^(11 kappa/3-1), whose exponent is positive. Also there
  are an integer o>=1 and c_*>0 such that for every K>=0, with
  X=3^(o+K), some
  positive n<X visits at least c_* X^gamma distinct integers below
  X before sigma(n), where gamma=log(500/483)/log(3)>0.
  In particular max_(1<=n<X) sigma(n)>c_* X^gamma. This is a
  conditional consequence, not a contradiction or a refutation of
  the supplier. The first conclusion already forces infinitely many
  distinct long-excursion originals, without assuming sigma finite.
status: proved
tier: 0
depends_on: [L9017, L9019, L9024, L9025]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:35:46Z
---

# theory/spine_potential/paid_excursion/L9026_mixed_supplier_stopping_consequence

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9026_mixed_supplier_stopping_consequence/_proof|_proof]]: Exact residue-block averaging and distinct native source-endpoint incidences give the conditional stopping bound.

[[theory/spine_potential/paid_excursion/L9026_mixed_supplier_stopping_consequence/evidence/_index|evidence/]]: Exact shallow masses, distinct deep pairs, first-hit obstruction and fixed-original supplier hypotheses.

***

The [proof](_proof.md) uses the cubic pointwise word bound at a single
least positive endpoint to force many distinct long incoming paths.
A second argument averages short incoming words exactly over a
complete residue block and forces many selected endpoints onto one
unchanged orbit. Both arguments retain the positive native originals.

## Verification

Author-recorded, tier 0. The [evidence](evidence/_index.md) retains exact
complete-block counts, deduplicates actual ancestors, checks the native
controls, and tests the two quantitative hypotheses at a single stored
ordinary original. It does not decide the full ancestry supplier.

Run `uv run --no-sync python -O wiki/theory/spine_potential/paid_excursion/L9026_mixed_supplier_stopping_consequence/evidence/main.py`.

## Roadmap

The conditional statement is proved at author standing. An upper bound
incompatible with its forced visits remains open. The
[[research/spine_potential/paid_excursion/paid_ancestry/integer_tail|integer-tail analysis]]
keeps that gap separate from the proved Haar estimate and the complete
payment obstruction.
