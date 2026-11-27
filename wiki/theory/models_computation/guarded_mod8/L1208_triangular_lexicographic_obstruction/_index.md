---
name: theory/models_computation/guarded_mod8/L1208_triangular_lexicographic_obstruction
desc: "Positive triangular lexicographic stages cannot remove carry, boundary or live dynamic rules."
tags: []
sources: []
id: L1208
statement: |
  In the prefix-mod-16 guarded rewriting system T7 of L1200, let every
  symbol act on N^r, r finite, by a lower-triangular affine map with
  nonnegative integer coefficients and positive integer diagonal. Order
  N^r lexicographically with coordinate 1 highest, and compose every word
  consistently either forward or in reverse. If all A rules, all B rules
  and the 50 live D copies are weak for every argument, the canonical
  vector value is constant on {n>=H: 3 does not divide n, n outside E4}
  for some H, where E4 means hitting 7 modulo 8 within times 0 through 4.
  No A, B or live D rule is strict for every argument. A finite sequence
  of such rule-removal stages therefore removes only forced-hit D copies.
  The same conclusions hold for symbol maps whose coordinate k is
  a_(sigma,k)*z_k+P_(sigma,k)(z_1,...,z_(k-1)), with a_(sigma,k)>=1
  integral and P_(sigma,k) a nonnegative integer polynomial.
  [map: shortcut T; canonical value: finite labelled numeral evaluated at 0]
status: proved
tier: 0
depends_on: ["L1200", "L1201", "L1204"]
created: 2026-10-24T17:40:00Z
updated: 2026-10-24T17:47:26Z
---

# theory/models_computation/guarded_mod8/L1208_triangular_lexicographic_obstruction

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1208_triangular_lexicographic_obstruction/_proof|_proof]]: Positive scalar recurrences, endpoint residue connectivity and separate reversal induction.

***

The [proof](_proof.md) freezes one scalar priority at a time, using
the positive affine recurrence, a strongly connected residue graph and
expanding finite integer segments. It treats forward and reversed
composition separately, including coordinates with zero observable support.

## Standing

Author-recorded, tier 0. No independent review, formal verification or
SAT unsatisfiability certificate is asserted. The proof does not consume
the natural polynomial-configuration comparison. Its polynomial extension
allows nonlinear dependence only on higher-priority coordinates, not on
the coordinate being updated.

## Dependencies and scope

[[theory/models_computation/guarded_mod8/L1200_guarded_mod8_rewriting_equivalence/_index|L1200 defines the labelled system and canonical finite derivations]].
[[theory/models_computation/guarded_mod8/L1204_live_label_mask_and_block_pairs/_index|L1204 supplies the live/forced-hit split and E4 invariant]].
[[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_index|L1201 supplies the positive expanding families and their digit estimates]].
Only that arithmetic construction is consumed from L1201, not its arctic
value comparison. Every selected live rule occurs on a sufficiently large
unit step outside E4 at both ends.

## How to verify

Read the recurrence, both inductions and the rule-incidence argument in
the proof. From the repository root run
`uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/evidence/main.py`.
Its exact finite checks test the constructions and retained witnesses;
they do not verify a quantified asymptotic theorem or confer independent standing.

## Roadmap

No gap remains in this specified obstruction at author standing.
[[research/models_computation/guarded_mod8_termination/lexicographic_resets|The lexicographic research page]]
keeps internal matrix priorities and other order classes separate.
Conjecture 4.13 remains open; this obstruction does not establish termination.
