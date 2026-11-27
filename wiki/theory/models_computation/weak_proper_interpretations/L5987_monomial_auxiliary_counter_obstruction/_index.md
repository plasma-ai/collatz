---
name: theory/models_computation/weak_proper_interpretations/L5987_monomial_auxiliary_counter_obstruction
desc: "Monomial auxiliary permutations exclude weak length-plus-readout values, covering 210 of 385 specified supports."
tags: []
sources: []
id: L5987
statement: |
  Let p(1) be a finite nonnegative vector with coordinates (a,b,c).
  For each digit use constant-free floored additive min/max maps with finite
  real weights and nonempty supports. The zero readout has only a as an
  argument. The one readout is a minimum over at least two of a,b,c.
  Each auxiliary row is a maximum over exactly one auxiliary argument and
  optionally a, and the two auxiliary arguments form a permutation of b,c
  for each digit. Then W(n)=floor(log_2 n)+a(n), with the actual leading
  binary digit omitted from the subsequent updates, increases on some
  shortcut Collatz edge n>=2. No magnitude or sign bound on the weights,
  and no zero-self guard, is assumed.
status: proved
tier: 0
lean: Collatz.L5987.claim
depends_on: ["L5347"]
created: 2026-10-27T15:00:00Z
updated: 2026-11-11T20:50:35Z
---

# theory/models_computation/weak_proper_interpretations/L5987_monomial_auxiliary_counter_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5987_monomial_auxiliary_counter_obstruction/_proof|_proof]]: Order words, signed clipping, separate identity lanes, and explicit floor transfer give the stated obstruction.

[[theory/models_computation/weak_proper_interpretations/L5987_monomial_auxiliary_counter_obstruction/evidence/_index|evidence/]]: Exact finite interface checks; the infinite mathematical arguments retain author standing.

***

## Scope and argument

The [proof](_proof.md) uses a low-readout order word, an exact clipping
inequality for the difference of the auxiliary coordinates, and scalar
interval comparisons. Identity permutations require a separate moving-cap
argument. Floors are treated explicitly; sublinear unfloored spread alone
is not a floor theorem.

**Dependency.** The proof consumes only the arithmetic sandwich implication
in [[theory/models_computation/weak_proper_interpretations/L5347_complete_floored_counter_obstruction/_proof|L5347, Section 1]].
It does not consume L5342. The support list retained with
[[theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/_index|L5985]]
is finite census data, not a premise of this structural theorem. Exactly
210 of its 385 entries meet the hypotheses: 180 with a transposition and
30 identity cases. The remaining 175 entries are outside this proof.

## Standing and verification

Author-recorded, tier 0; no independent examination is retained. The
arithmetic input keeps its author qualification. The declaration named in
the `lean:` field, `Collatz.L5987.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). Its proof takes L5347's shorter Lean route instead of the
rate arguments: it uses L5347's Lean segment x=2^(J+1)w-2 -> ... ->
3^Jw-1=x+2^N, and monotonicity and the upper translation inequality of the
floored step maps, which need only nonempty supports, give W(x+2^N)>W(x)
once J is large. No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays 0. The
[evidence](evidence/_index.md) recomputes the support classification and
tests order words, clipping, decoupling, moving caps, and native bounded
control cycles. It does not certify the asymptotic reasoning.

The three exact phase examples in the evidence refute extensions that
discard a persistent auxiliary rate or a terminal readout phase. They
are not weak certificates. The original finite necessary formula remains
UNKNOWN; excluding its universal completion is not deciding that formula.

## Roadmap

The stated exclusion has an author proof. Independent scrutiny of the
rate, moving-cap and floor arguments would test its pivotal uncertainties.
No construction in this format remains open: L8281 proves at author
standing that no constant-free floored counter with nonempty supports is
weak, and the Lean holds the exclusion as `Collatz.L5980.not_weak`
through `Collatz.L5980.stepG_family`, so
[[research/models_computation/weak_proper_interpretations/counter_construction|the four-set construction]]
and
[[research/models_computation/weak_proper_interpretations/transfer_barriers/_index|the residual phase and transfer analysis]]
leave nothing to construct in this format.
L529 remains open.
