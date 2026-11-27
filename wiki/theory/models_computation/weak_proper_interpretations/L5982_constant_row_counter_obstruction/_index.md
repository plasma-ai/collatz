---
name: theory/models_computation/weak_proper_interpretations/L5982_constant_row_counter_obstruction
desc: "Complete floored counters with a constant in every row except the odd min readout cannot supply a weak length-plus-counter value."
tags: []
sources: []
id: L5982
statement: |
  Let p(1)>=0 and p(2n+b)=G_b(p(n)) in any finite dimension.
  Each coordinate G_bi is the outer maximum of zero with a min
  or max of all shifted counter coordinates, with finite real
  weights. Include a finite constant argument in every row except
  the readout row (b,i)=(1,0). Require the zero readout row to be
  max and the one readout row to be min. Then
  W(n)=floor(log_2 n)+p_0(n) fails W(n)>=W(C(n)) at some
  ordinary integer n>=2. Missing arguments and omitted constants
  in auxiliary min rows are outside this statement.
status: proved
tier: 0
lean: Collatz.L5982.claim
depends_on: []
created: 2026-10-27T09:00:00Z
updated: 2026-11-11T20:50:35Z
---

# theory/models_computation/weak_proper_interpretations/L5982_constant_row_counter_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5982_constant_row_counter_obstruction/_proof|_proof]]: Suffix expansion, a Boolean reset filter, and weighted renewal and floor bounds.

[[theory/models_computation/weak_proper_interpretations/L5982_constant_row_counter_obstruction/evidence/_index|evidence/]]: Exact suffix-lifting, complete zero-reset, constant-minimum and bounded-defect interface checks.

***

## Meaning

The [proof](_proof.md) first shows that every fixed suffix must carry
unbounded counter credit in a hypothetical weak value. A constant-bearing
auxiliary minimum would create a bounded reset suffix, so every auxiliary
row must be a maximum. The resulting zero digit resets normalized spread;
a renewal-tail argument and a last-small-height estimate give a fair-word
rate incompatible with actual expanding integer segments.

The Boolean reset test in the proof is a necessary condition for more
general constant-bearing maps, not a sufficient invariant. The separate
[[theory/models_computation/weak_proper_interpretations/L5347_complete_floored_counter_obstruction/_index|constant-free obstruction]] handles all complete row
patterns without assuming this placement of constants.

## Standing and verification

Author-recorded, tier 0. The proof has no independent whole-statement
examination. The declaration named in the `lean:` field,
`Collatz.L5982.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). Its
proof takes a shorter route than the prose proof: the segment
x=2^(J+1)w-2 -> ... -> 3^Jw-1=x+2^N, with 3^J-2^(J+1) dividing 2^N-1, ends
at a number whose binary word ends with the word of x, so monotonicity and
the upper translation inequality of the step maps give W(x+2^N)>W(x) once
J is large; it uses neither the row-pattern hypotheses nor the placement
of the constants. No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays 0.
The finite evidence checks specified identities and interfaces;
it does not certify the universal asymptotic argument or orbit boundedness.
Its checks remain active under `python -O`.

Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5982_constant_row_counter_obstruction/evidence/main.py`
from the repository root. The finite checks cover the suffix lifting and
the explicitly stated reset interfaces, not the universal renewal estimate.

## Roadmap

The restricted constant-bearing family has an author exclusion. The
[[research/models_computation/weak_proper_interpretations/counter_construction|sparse construction]]
has no model in the constant-free floored format with nonempty supports:
L8281 proves at author standing that no counter of that format is weak,
and the Lean holds the exclusion as `Collatz.L5980.not_weak` through
`Collatz.L5980.stepG_family`. Nothing stays open in that format.
