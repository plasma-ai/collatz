---
name: theory/models_computation/non_well_founded_loop_exclusion/L5355_signed_arctic_uniform_drop_obstruction
desc: "Finite signed max-plus automata cannot decrease on every shortcut Collatz edge with a uniform positive drop on either parity."
tags: []
sources: []
id: L5355
statement: |
  Let g(n), n>=1, be finite and real and computed by a finite max-plus
  weighted automaton on the binary digits below the leading 1, with
  arbitrary real finite weights and -infinity for missing transitions.
  Initial and final weights and affine coordinates are allowed. For
  T(n)=n/2 at even n and T(n)=(3n+1)/2 at odd n, there is no delta>0
  such that g(n)>=g(T(n))+delta*1_E(n) for every n>=2, when E is all
  even n>=2, all odd n>=3, or all n>=2. Consequently the undeleted
  mixed binary-ternary system admits no finite-dimensional affine
  max-plus interpretation with weak contextual auxiliary comparisons
  and a fixed positive scalar margin on either dynamic rule.
status: proved
tier: 0
lean: Collatz.L5355.claim
depends_on: ["L5354", "L1201"]
created: 2026-10-26T00:00:00Z
updated: 2026-11-11T20:14:31Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5355_signed_arctic_uniform_drop_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5355_signed_arctic_uniform_drop_obstruction/_proof|_proof]]: Minimum support configurations, biased parity smoothing and two opposite integer drifts.

[[theory/models_computation/non_well_founded_loop_exclusion/L5355_signed_arctic_uniform_drop_obstruction/evidence/_index|evidence/]]: Finite Boolean support structure and exact matched-suffix integer segment checks.

***

The [proof](_proof.md) matches source and endpoint support
configurations on actual positive integer orbit segments. It uses
expanding segments when the minimum rate is nonnegative and contracting
segments when that rate is negative. Thus allowing negative weights
does not repair the uniform-drop certificate.

**Dependency roles.**
[[theory/models_computation/non_well_founded_loop_exclusion/L5354_biased_parity_block_mixing/_index|L5354 supplies uniform short binary windows for the biased parity family]].
The finite-support rate argument in
[[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_index|L1201, proof Sections C--E, supplies the nonnegative automaton comparison]];
the proof restates the relevant structural steps and applies that comparison
to a length-shifted automaton. Both inputs have author standing only.
The Collatz inequality is always applied to the original signed value.

This excludes the finite signed max-plus construction in the
[[research/models_computation/non_well_founded_loop_exclusion/_index|whole-cycle loop-exclusion sketch]].
It proves no cycle theorem. Ordinary sum-product matrices, nonlinear
interpretations and arbitrary vector orders are outside the statement.
Pointwise strict scalar descent with no common positive margin is also
outside the general value-level statement. A finite system of AZ strict
coefficient inequalities does supply such a common margin.

## Verification

Author-recorded, tier 0. The declaration named in the `lean:` field,
`Collatz.L5355.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, and the
sparse rate comparison and the matching argument have no independent
review, so the tier stays as recorded; finite checks do not certify
them. The Lean proof carries its own copy of L5342's min-plus machinery,
in `Machinery.lean`, instead of importing it, so L5355 has no dependency
edge to L5342.

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/non_well_founded_loop_exclusion/L5355_signed_arctic_uniform_drop_obstruction/evidence/main.py
```

The checker enumerates all one- and two-state pairs of Boolean digit
supports, tests the minimal-ideal group and row actions when zero is
absent, and constructs 1020 exact positive integer segments with matched
suffixes. The proof supplies all asymptotic probability and rate arguments.

## Roadmap

The stated uniform-drop obstruction is complete at author standing.
The remaining construction in the linked sketch uses ordinary real
matrices with shrinking margins or an order outside the scalar class.
