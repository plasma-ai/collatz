---
name: theory/models_computation/weak_proper_interpretations/L5347_complete_floored_counter_obstruction
desc: "Complete constant-free floored min/max counters cannot give a weak length-plus-counter value."
tags: []
sources: []
id: L5347
statement: |
  Fix a finite dimension d>=1, a nonnegative initial vector p(1),
  and, for each binary digit b and coordinate i, a choice of min or max
  over all d arguments p_j+w_bij with finite real weights. Put
  G_b(p)_i=max(0,op_bi{p_j+w_bij:0<=j<d}),
  p(2n+b)=G_b(p(n)), and W(n)=floor(log_2 n)+p_0(n).
  Then some ordinary integer n>=2 satisfies W(n)<W(C(n)), where
  C is the shortcut 3x+1 map. This excludes every dimension and row
  pattern of this complete constant-free format, not sparse formats.
status: proved
tier: 0
lean: Collatz.L5347.claim
depends_on: []
created: 2026-10-27T09:00:00Z
updated: 2026-11-25T21:37:51Z
---

# theory/models_computation/weak_proper_interpretations/L5347_complete_floored_counter_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5347_complete_floored_counter_obstruction/_proof|_proof]]: Integral sandwich transfer, complete-map decoupling, and a last-floor rate argument.

[[theory/models_computation/weak_proper_interpretations/L5347_complete_floored_counter_obstruction/evidence/_index|evidence/]]: Exact complete-image decoupling and domain-envelope inequalities on a fixed finite sample.

***

## Statement and role

Completeness means that every counter occurs in every row; only the outer
floor is a constant argument. Weights may be negative and the initial vector
is arbitrary and finite. Since W is at least binary length, properness is
automatic, but global weakness is impossible in this class.

The [proof](_proof.md) constructs actual integral expanding segments with
fair binary endpoints. Subadditive upper and superadditive lower envelopes
then exclude every complete row pattern, including patterns without a reset
digit. The last-floor and large-spread estimates retain their full quantifiers.
Neither a finite solver outcome nor L5342 is a premise.

This discharges the complete-format case of the
[[research/models_computation/weak_proper_interpretations/counter_construction|counter construction]]; missing arguments
remain a substantive change of hypotheses. The
[[theory/models_computation/weak_proper_interpretations/L5346_counter_joint_state_criterion/_index|four-set criterion]]
cannot be fulfilled by a model in the excluded format.

## Standing and verification

Author-recorded, tier 0. The proof has no independent whole-statement
examination. The declaration named in the `lean:` field,
`Collatz.L5347.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). Its
proof takes a shorter route than the prose proof: the segment
x=2^(J+1)w-2 -> ... -> 3^Jw-1=x+2^N, with 3^J-2^(J+1) dividing 2^N-1, ends
at a number whose binary word ends with the word of x, so monotonicity and
the upper translation inequality of the step maps give W(x+2^N)>W(x) once
J is large. No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays 0.
The finite evidence checks specified identities and interfaces;
it does not certify the universal asymptotic argument or orbit boundedness.
Its checks remain active under `python -O`.

Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5347_complete_floored_counter_obstruction/evidence/main.py`
from the repository root. The checker tests complete-image decoupling and
domain envelopes in exact integer arithmetic.

## Roadmap

The stated exclusion has no remaining mathematical gap at author standing.
The [[research/models_computation/weak_proper_interpretations/counter_construction|sparse construction]] is excluded as
well, by [[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|the floored lattice obstruction]]
at author standing, and in the kernel by `Collatz.L5980.not_weak`, which
runs along this claim's direct segment.
