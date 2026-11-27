---
name: theory/models_computation/weak_proper_interpretations/L5984_low_boolean_rank_counter_obstruction
desc: "A readout-relevant Boolean product of rank at most three excludes a constant-free floored sparse counter certificate in every finite dimension."
tags: []
sources: []
id: L5984
statement: |
  Let H_bi(x) be a min or max of a nonempty finite set of x_j+w_bij
  with finite real weights, and G_bi=max(0,H_bi), for b=0,1.
  Set p(1)>=0, p(2n+b)=G_b(p(n)), W(n)=floor(log_2 n)+p_0(n).
  Discard coordinates outside the transitive dependency closure of readout 0.
  For the restricted Boolean maps F_b, a max row tests intersection with
  its support and a min row tests containment of its support. If some
  product F_w has an image of cardinality at most three, including the
  empty and full subsets, then the readout has a fixed finite-state
  uniform fair-word rate and W fails weakness at an actual shortcut
  3x+1 edge n>=3. This holds in every finite dimension and for all row
  types, with no constant arguments except the outer zero floors.
status: proved
tier: 0
lean: Collatz.L5984.claim
depends_on: ["L5347", "L5348"]
created: 2026-10-27T11:50:49Z
updated: 2026-11-10T01:57:08Z
---

# theory/models_computation/weak_proper_interpretations/L5984_low_boolean_rank_counter_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5984_low_boolean_rank_counter_obstruction/_proof|_proof]]: Reset words control weighted group errors, scalar rates, and outer zero floors.

[[theory/models_computation/weak_proper_interpretations/L5984_low_boolean_rank_counter_obstruction/evidence/_index|evidence/]]: Exact finite interfaces and retained mathematical inputs; asymptotic proofs remain author-recorded.

***

## Meaning

The [proof](_proof.md) constructs a synchronizing phase and two ordered
groups at rank three. It bounds weighted errors, treats reversed group
rates by a last-separated-interval argument, and clips common rates at
zero by an explicit supersolution. Boolean rank means image cardinality
on subsets, not matrix rank.

**Dependency roles.** [[theory/models_computation/weak_proper_interpretations/L5347_complete_floored_counter_obstruction/_index|L5347]] supplies the scalar sliding-block
transfer and arithmetic sandwich; [[theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support/_index|L5348]] supplies actual expanding
integer segments with closed endpoint support for the fixed-state rate
consumer. These are author-recorded premises, not independently verified
inputs. No rate, configuration, or smoothing argument of L5342 is consumed.

## Standing and verification

Author-recorded, tier 0. No independent whole-statement examination is
retained. The declaration named in the `lean:` field,
`Collatz.L5984.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). Its
proof follows the sections of the prose proof, with the expected rates over
random fair words replaced by averages over all words of one length and the
counting bound that most words are fair; the failing edge comes from the
expanding segment of L5347's proof, which needs no rank hypothesis. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the tier stays 0.
The finite evidence tests the stated interfaces and exact inputs;
it does not certify the universal asymptotic argument or Collatz boundedness.
The proof and every consumed author result retain that qualification.

Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5984_low_boolean_rank_counter_obstruction/evidence/main.py`
from the repository root. The finite checks test restricted reset spreads,
one-sided comparisons, envelope widths, and floor supersolutions.

## Roadmap

The theorem closes its stated class. The
[[research/models_computation/weak_proper_interpretations/sparse_support_geometry|remaining image geometry]] retains
three-level and diamond cases outside this two-group proof.
