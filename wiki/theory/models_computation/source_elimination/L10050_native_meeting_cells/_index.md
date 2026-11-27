---
name: theory/models_computation/source_elimination/L10050_native_meeting_cells
desc: Exact native affine meeting cells retain numerical roots, independent clocks and original canonical prices.
tags: []
sources: []
id: L10050
statement: "Let T(x)=x/2 for even x and (3x+1)/2 for odd x. Fix rational alpha,beta and two finite binary words w,v of lengths t,q, odd counts o,p and affine constants kappa_w,kappa_v. On positive integral sources X for which w is native at X and v is native at the positive integral entry alpha*X+beta, equality of the endpoints is exactly L*X+B=0, where L=2^q*3^o-2^t*3^p*alpha and B=2^q*kappa_w-2^t*(3^p*beta+kappa_v). Thus the meeting set is the whole native domain if L=B=0, empty if L=0 and B!=0, and the native-domain intersection with the singleton {-B/L} otherwise. A payment additionally requires a positive integral original donor of canonical rank Q below the unchanged original source rank R, with its head-to-entry clock retained."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T17:30:31Z
updated: 2026-10-28T17:30:31Z
---

# theory/models_computation/source_elimination/L10050_native_meeting_cells

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10050_native_meeting_cells/_limits|_limits]]: Exact counterexamples to bounded carry, formal-only donor coverage and payment by donor termination deadlines.

[[theory/models_computation/source_elimination/L10050_native_meeting_cells/_proof|_proof]]: Exact affine classification, exponent-carry decoding, canonical rank and the limits of finite numerical roots.

***

The [proof](_proof.md) gives the exact decoder, both formal absorption
gates, the numerical diagonal, and the canonical-rank reduction. Standing
is author-recorded; no independent verification is claimed.

The [[research/models_computation/native_quotient/_index|native-quotient sketch]]
uses this classification as a consumer of witnesses. Classification does
not establish the existence of a witness for any remaining source.

Run `uv run --no-sync python -O wiki/research/models_computation/native_quotient/evidence/main.py --part cells`.
The finite coverage and limitations are stated in that evidence owner's
[[research/models_computation/native_quotient/evidence/_index|reproduction contract]].

## Roadmap

The classification is closed at author scope. The open continuation is
an original-priced native supplier, as specified by the research sketch.
