---
name: research/models_computation/all_degrees_annotation_kill_l109/doors/keyed_limit_representations
desc: |
  Open door: kill finite-modulus-KEYED limit representations of
  p -> N_p — functions of the signature alone plus limit structure,
  with no polynomial reading of (j, a, val). Incomparable to the
  class killed by L109; not discharged here. Recipe on record: pump
  one Parikh component along a compatible period (L108
  (iii-b)/(iii-c)) to get same-class unbounded d_p while rho grows
  on a strictly different exponential scale; Lemma E supplies the
  scale step.
tags: []
sources: []
status: open
created: 2026-07-23T17:45:00Z
updated: 2026-10-07T21:01:57Z
---

# research/models_computation/all_degrees_annotation_kill_l109/doors/keyed_limit_representations

[[research/models_computation/all_degrees_annotation_kill_l109/doors/_index|..]]

***

The all-degrees defeat has two readings. The FORMULA reading —
polynomial forms evaluated on the word data (j, a_p, val(p)), keyed
on a fixed modulus — is what L109 kills. The KEYED-LIMIT reading
targets representations that are functions of the signature ALONE
plus limit structure (per-cell limits, eventual constancy,
periodicity in the key), with no polynomial reading of the inputs.
The two classes are incomparable: polynomials-with-inputs are not
keyed-only, and keyed-limit representations need not be polynomial.
L109 does NOT discharge the keyed-limit kill, and no claim row for
it exists in this corpus.

The recipe on record for whoever builds it: consume the
denominator-realization claim
([[theory/models_computation/L108_denominator_realization/_index|L108]]) —
pump one Parikh component along a compatible period per its
(iii-b)/(iii-c) to produce same-signature words with unbounded
distinct denominators d_p, while rho_p grows on a strictly different
exponential scale, so any keyed-only limit value is forced to
disagree with N_p infinitely often within one cell. L108's pumping
holds the residue of d_p mod M fixed, not the whole signature
(j mod M, a_p mod M, val(p) mod M): keeping the pumped words in one
signature cell is a step the recipe still owes. Lemma E
([_proof.md](../../../../../theory/models_computation/L109_all_degrees_annotation_kill/_proof.md)) supplies the two-scale separation step.
Such a kill would be tier-chained to L108, unlike L109 itself, which
consumes nothing.
