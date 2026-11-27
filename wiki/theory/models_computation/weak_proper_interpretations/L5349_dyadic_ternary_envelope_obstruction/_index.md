---
name: theory/models_computation/weak_proper_interpretations/L5349_dyadic_ternary_envelope_obstruction
desc: "No geometrically weighted doubling envelope of finitely many signed dyadic ternary-valuation detectors is both proper and weak."
tags: []
sources: []
id: L5349
statement: |
  For 1<lambda<=2, 0<delta<=1 and a finite nonempty set Q of
  signed powers of two with nonnegative exponents, put f(0)=0,
  f(m)=abs(m)*(lambda/3)^v_3(abs(m)) for nonzero integers m, and
  M_Q(n)=inf{delta^j*f(2^j*n+q):j>=0,q in Q}. If delta<1/2,
  M_Q vanishes everywhere. If delta=1/2, it vanishes whenever
  3 does not divide n. If delta>1/2, there is an actual odd
  shortcut Collatz edge x->2^k, with x>1, on which M_Q(x)<M_Q(2^k).
  Hence no such M_Q is simultaneously uniformly proper in canonical
  binary length and weak on all positive shortcut edges above the 1,2 tail.
status: proved
tier: 0
lean: Collatz.L5349.claim
depends_on: []
created: 2026-10-27T09:00:00Z
updated: 2026-11-10T01:57:08Z
---

# theory/models_computation/weak_proper_interpretations/L5349_dyadic_ternary_envelope_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5349_dyadic_ternary_envelope_obstruction/_proof|_proof]]: Distinct arithmetic roots and uniform infinite-tail bounds exclude the discounted closure.

[[theory/models_computation/weak_proper_interpretations/L5349_dyadic_ternary_envelope_obstruction/evidence/_index|evidence/]]: Exact detector identities, parity-closure failures and 51 infinite-infimum witnesses with certified tails.

***

## Meaning

The detector F(n)=(n+1)*(lambda/3)^v_3(n+1) is proper and obeys every
odd comparison, but fails even weakness. Discounted doubling infima
restore even weakness. The [proof](_proof.md) excludes the whole discounted
family, including both signs and every finite enlargement by dyadic offsets.
It compares a cheap source term with the entire infinite target infimum.

The obstruction uses a source root whose odd part is 5 or 11. Fixed target
terms have bounded valuation there, and an exact tail bound covers every
remaining term. It does not cover arbitrary integer offsets, infinite offset
sets, or general nonlinear arithmetic readouts. The
[[research/models_computation/weak_proper_interpretations/arithmetic_compression|arithmetic construction note]] explains
why the detector and the parity closures do not yet yield a certificate.

## Standing and verification

Author-recorded, tier 0. The proof has no independent whole-statement
examination. The declaration named in the `lean:` field,
`Collatz.L5349.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded. The finite evidence checks specified identities
and interfaces; it does not certify the universal asymptotic argument or
orbit boundedness. Its checks remain active under `python -O`.

Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5349_dyadic_ternary_envelope_obstruction/evidence/main.py`
from the repository root. The checker replays 51 exact witnesses with
certified infinite target tails, the elementary detector identities, and
the native bounded control cycles.

## Roadmap

The stated family exclusion has no remaining mathematical gap at author
standing. A different readout with both universal parity inequalities is
not supplied by the exclusion.
