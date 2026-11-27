---
name: theory/g0_cycles/L10332_one_bit_ascent_charge
desc: "An explicit infinite family of literal ordinary prefixes defeats every constant repair of a one-source-bit-per-excess-ascent bound."
tags: []
sources: []
id: L10332
statement: |
  There exists a constant A>0 such that for every a,b>=1 and e,f>=2,
  with the canonical base source r, quotient W and ell=v_2(W) of L10328,
  ell>=1 and d=b+ell-2a>0 imply 2^d<=A*r.
status: refuted
tier: 0
depends_on: [L10328]
created: 2026-10-29T18:27:36Z
updated: 2026-10-29T18:27:36Z
---

# theory/g0_cycles/L10332_one_bit_ascent_charge

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10332_one_bit_ascent_charge/_refutation|_refutation]]: An explicit infinite family of literal ordinary prefixes defeats every constant repair of a one-source-bit-per-excess-ascent bound.

***

**Standing.** Author-recorded refutation, tier 0. No independent verification is claimed.

[[theory/g0_cycles/L10332_one_bit_ascent_charge/_refutation|The argument]] gives the full scope and proof.

For every $c\ge4$ the refutation constructs a literal ordinary
prefix with $a=1$, $e=2$, $f=3$, $\ell=c$ and
$2^d/r>(9/80)2^c$. These are least positive sources, with the same
middle cofactor in both equations. They lie in the proved safe region
for the weaker open R3 estimate, so they do not refute L10318.

## Roadmap

Use the original valuation charge, which permits a squared source
cofactor and base $3/2$. The stronger binary squared comparison has
passed a finite first test but is not a required premise.

## How to verify

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy/evidence/_index|shared exact evidence]] states the command, full finite domains and limitations. It recomputes the retained witnesses without reading cached results.
