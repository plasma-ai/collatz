---
name: theory/models_computation/guarded_mod8/L1209_bounded_automatic_zero_run_obstruction
desc: "A bounded automatic upper priority cannot make the zero-run value weak on all guarded unit steps."
tags: []
sources: []
id: L1209
statement: |
  Write Z(w) for the sum of 2^r over the zero runs of a finite binary
  word w, including empty runs between consecutive ones and at both ends.
  Let U be any finite-valued nonnegative integer function of positive
  integers computed by a deterministic finite automaton with output
  reading the standard binary expansion most significant digit first.
  For every H>=1, there exists n with both n and Tn in
  Omega_H={x>=H: 3 does not divide x and x does not hit 7 modulo 8 at
  times 0 through 4}, such that
  (U(n),Z(bin(n))) <_lex (U(Tn),Z(bin(Tn))).
  [map: shortcut T; order: upper value U first; bin includes leading 1]
status: proved
tier: 0
lean: Collatz.L1209.claim
depends_on: ["L1201"]
created: 2026-10-24T17:40:00Z
updated: 2026-11-06T20:43:05Z
---

# theory/models_computation/guarded_mod8/L1209_bounded_automatic_zero_run_obstruction

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1209_bounded_automatic_zero_run_obstruction/_proof|_proof]]: An interior forced window, regular source transfer and a finite endpoint minimum.

[[theory/models_computation/guarded_mod8/L1209_bounded_automatic_zero_run_obstruction/diagnostics|diagnostics]]: An exact upper-value drop despite a source minimum, and weighted-tail counterexamples.

***

The [proof](_proof.md) forces an interior output zero run while
controlling the input's weighted zero runs. A finite monoid construction
keeps both endpoints in a common set of configurations and realizes its
minimum with positive source density. This is what permits an exact
upper-priority equality; source density alone would be insufficient.

## Standing

Author-recorded, tier 0. The proof and its auxiliary carry, tail and regular
language transfer lemmas are written out. No independent review is claimed.
The conclusion applies to the particular lower value Z and every bounded
automatic upper value. It does not classify arbitrary lower weighted
automata or arbitrary unbounded upper values. The declaration named in the
`lean:` field, `Collatz.L1209.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); it states and proves the full statement for every finite
automaton with output and every H. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, and the tier stays as recorded.

## Dependency and integrality

[[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_index|L1201 Section D supplies fixed-word occurrence in finite U/W Terras residues]].
That is the only external mathematical input to the endpoint configuration
construction. The natural polynomial-configuration theorem is not used.
The witnesses are finite positive Collatz segments, not infinite rational
or 2-adic orbits. The proof includes each segment's affine translation,
unit condition and E4 mask.

## How to verify

Read the proof's carry bound, regular-language coupling and final
configuration minimum. [The diagnostics](diagnostics.md) give a source-only
minimum counterexample and its repaired endpoints. From the repository root run
`uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/evidence/main.py`.
Its exact finite checks test the constructions and retained witnesses;
they do not verify a quantified asymptotic theorem or confer independent standing.

## Roadmap

The stated bounded-upper obstruction is complete at author standing.
[[research/models_computation/guarded_mod8_termination/heavy_windows|The general heavy-path test]]
states the conditional extension to an unbounded natural upper value and
the remaining accepted-output support problem for other lower automata.
Neither this result nor that conditional extension proves Conjecture 4.13.
