---
name: theory/models_computation/weak_proper_interpretations/L5980_necessary_counter_cycle_growth
desc: "Every weak nonnegative length-plus-counter value needs a positive one-digit cycle region and a decrease at the leading state."
tags: []
sources: []
id: L5980
statement: |
  Let p(1)>=0 be a finite vector, p(2n+b)=G_b(p(n)), where each
  coordinate G_bi is max(0,op{p_j+w_bij:j in S_bi}) with finite real
  weights, nonempty supports, and op either min or max. If
  W(n)=floor(log_2 n)+p_0(n) is weak under every shortcut 3x+1 edge
  above 1, then lim_N (G_1^N(p(1)))_0/N exists and is at least
  log_2(3)-1. There are a set S containing coordinate 0 and potentials
  v_i such that every enabled edge from a min row in S stays in S
  and obeys w_1ij+v_j>=v_i+1/2, while each max row in S has at least
  one such edge. Also G_0(p(1)) fails to dominate p(1)
  coordinatewise, so the all-zero initial vector is impossible.
status: proved
tier: 0
lean: Collatz.L5980.claim
depends_on: [L5347]
created: 2026-10-27T09:00:00Z
updated: 2026-11-11T20:50:35Z
---

# theory/models_computation/weak_proper_interpretations/L5980_necessary_counter_cycle_growth

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5980_necessary_counter_cycle_growth/_proof|_proof]]: All-ones growth, a re-derived positional cycle argument, and the leading-state obstruction.

[[theory/models_computation/weak_proper_interpretations/L5980_necessary_counter_cycle_growth/evidence/_index|evidence/]]: Exact finite one-digit games, positive cycle potentials, all-ones integer segments and bounded-cycle controls.

***

## Meaning

Actual all-ones integers force positive asymptotic growth of the repeated
one-digit map. The [proof](_proof.md) re-derives the required finite-game
cycle bound from discounted Bellman equations. It gives a necessary finite
Boolean and linear constraint, with no irrational coefficient in the
potential inequalities. The leading-state decrease follows directly from
3->5 and monotonicity.

The hypothesis can never be satisfied. The
[[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|floored lattice length obstruction]]
(L8281) proves at author standing that no counter of this sparse floored
format, with nonempty supports, is weak, and the Lean holds the same
exclusion as `Collatz.L5980.not_weak` through
`Collatz.L5980.stepG_family`. So these necessary conditions hold only
vacuously: the
[[research/models_computation/weak_proper_interpretations/counter_construction|sparse counter construction]]
has no model of this format with the
[[theory/models_computation/weak_proper_interpretations/L5346_counter_joint_state_criterion/_index|four actual invariant sets]].
The one-digit rate does not imply a finite-state rate approximation on
arbitrary mixed fair words. A self weight of -1 in a max zero readout is
enough for even weakness; the stronger guard 1 is not assumed here.

## Standing and verification

Author-recorded, tier 0. The proof has no independent whole-statement
examination. The declaration named in the `lean:` field,
`Collatz.L5980.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). Its
proof does not follow the game argument: it uses the Lean segment
x=2^(J+1)w-2 -> ... -> 3^Jw-1=x+2^N of the
[[theory/models_computation/weak_proper_interpretations/L5347_complete_floored_counter_obstruction/_index|complete floored counter obstruction]]
(L5347), along which monotonicity and the upper translation inequality of
the floored step maps, which need only nonempty supports, give
W(x+2^N)>W(x) once J is large. So no counter of this format is weak on the
edges above 1, and the growth, cycle-region and leading-state conclusions
hold vacuously. No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays 0. The
finite evidence checks specified identities and interfaces;
it does not certify the universal asymptotic argument or orbit boundedness.
Its checks remain active under `python -O`.

Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5980_necessary_counter_cycle_growth/evidence/main.py`
from the repository root. Exact finite games, rational potential witnesses,
actual integer segments and native bounded cycles are checked.

## Roadmap

The necessary conditions have an author proof, and they hold only
vacuously: no counter of this format is weak (L8281 at author standing,
`Collatz.L5980.not_weak` in Lean). No four-set model of this format
exists, and nothing on this card stays open in this format.
