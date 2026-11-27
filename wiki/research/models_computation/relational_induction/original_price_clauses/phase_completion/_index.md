---
name: research/models_computation/relational_induction/original_price_clauses/phase_completion
desc: "An exact obstruction to fixed-head affine identities, a different paid head for an unbounded two-block guard, and the remaining finite-input trace."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:27:12Z
---

# research/models_computation/relational_induction/original_price_clauses/phase_completion

[[research/models_computation/relational_induction/original_price_clauses/_index|..]]

[[research/models_computation/relational_induction/original_price_clauses/phase_completion/evidence/_index|evidence/]]: Exact convergence signatures, full ordinary provenance, literal rung seed, price bounds and guarded unbounded-macro calibrations.

***

The full-C target is complete finite native coverage at the unchanged
original price, with a decreasing trace. The actual original n and
its genuine top-bit head remain part of every state's provenance.
The [[research/models_computation/relational_induction/original_price_clauses/prefixed_funnel|paid prefixed funnel]]
closes the full r=53 terminal progression, but its wider complementary
return still needs complete rules.

## Why simply extending one certified pair can fail

On the two-block escape, write u+1=64z. After the source word
(OEO)^2 its state is 3^6*z-7; after O^6 the certified head is
3^6*z-1. The source escape EEEE OOEO has native guard
3^6*z-7=176 modulo 256. The certified head's corresponding
eight letters are EOOEOOOE, and the resulting pair is

    (a,9a-5), a=(3^9*z+179)/256.

This exact reduction does not give a merger. Longer fixed affine
identities with the same certified head need not exist.
Both the two-block and three-block escapes have this same reversed
pair. On its full native residue Z=27 modulo 32768,
[[theory/models_computation/relational_induction/L8277_guarded_block_returns/_index|L8277 supplies a return to (9v+2,v)]]
with v<u after composition with either escape. These are decreasing
subguards, not coverage of all binary residues of the reversed pair.
[[theory/models_computation/relational_induction/L8275_affine_identity_signature/_index|L8275 gives a complete diagnostic]]
when both evaluated starts have finite convergence certificates.
Put s(v)=2*kappa(v)-tau(v). For parameterized starts with slope
ratio 3^p*2^q, a native word identity through the input exists
exactly when s(y)-s(x)=2p+q. The defect is preserved by native
advancement and fixed incoming prefixes. This criterion requires the
source's certificate; it is not a convergence algorithm for an unknown
source.

Let S be the full source word in L8274, F0=S EOEE O^4 EO
(OEO)^2 EEEE OOEO, and R=F0 EEOOEOEE. The least positive
native multiple of 9 on R is a concrete 1096-bit original. For its
terminal w=(T_S(n)+6)/256, source X=3^5*w-1 and all five
nontrivial integral rungs Y_delta=3^(5-delta)*w-1 have defect
-193. The genuine pair n,n-2^1095 has defect -150. Thus no
number of additional fixed affine identity clauses between those
selected paths covers this ordinary input. The assertion that every
such input has a longer identity with the selected certified head is
false, even though both paths actually converge.

The specified rung bank has entries 2^(5-delta)*w-1 for
0<=delta<=5, with any fixed incoming prefix at those entries.
The zeroth entry is an unpaid positive multiple of 3 whose ancestors
are larger doublings. The remaining five have the nonzero defect.
This rules out that bank's proposed completion. It does not exclude
negative shifts, other coefficients, later incoming targets, other
smaller originals, or guarded equalities on singleton inputs.

## Two tested repairs

The original just displayed is paid by its full source word R:
its first descent is at clock 1097. More generally R has slope
3^692/2^1097<1 and price threshold C_R/(2^1097-3^692)<119,
below every positive native multiple of 9 on R. This closes the
entire R guard. Advancing a fixed pair cannot change its defect;
selecting the new smaller original T_R(n) does change the pair.
It is a physical descent clause, with no unsupported transfer from
the old head's certificate.

A different repair covers an unbounded two-block subfamily where the
earlier alternative head m2 is unpaid. The exact seed in
[[theory/models_computation/relational_induction/L8276_paid_rung_seed/_index|L8276]]
has length 582 on each side and gives

    T_F(3^25*Z-1)=T_G(Z-1).

For e>=28, x=T_S(n)=2^e*w-6 and the full native F guard, use

    m=2^(e-28)*w-1=(x+6)/2^28-1<n.

Its original-price slope is 3^676/2^1093<1 and its intercept is
strictly between -1 and zero. The source and head follow

    n --S EOEE O^(e-4) F--> same endpoint,
    m --O^(e-28) G-------> same endpoint.

These clocks are e+1647 and e+554. The fixed source seed begins
EO (OEO)^2 EEEE OOEO. Its full guard, not that prefix alone,
is necessary. Ordinary CRT supplies infinitely many qualifying
originals for each e. For e>=238 the source stays above n
throughout the displayed certificate. This closes genuinely unpaid
two-block histories using a different original head, rather than
relying on physical descent there.

The first ordinary calibration has e=64,q=2 and the full native
source provenance. Its rung-1 pair has opposite cycle phases, so
merely extending that pair fails the signature test; the rung-25
seed merges at local clock 582. The universal statement follows
from the exact seed identity, original price and CRT guard. It is
not inferred from the calibration.

## Remaining link

The false completion rule was: continue the selected certified pair
until a native affine identity appears. Its failure persists under
arbitrary word lengths and fixed incoming prefixes. The strongest
repair tested here changes the paid original and carries the complete
guard through an unbounded terminal run. This supplies a real
additional local clause; its fixed 582-bit guard does not complete
all two-block or other returns.

The finite-input calculus is more expressive than a bank of affine
identities. A native word longer than the original bit length can
isolate a singleton inside the genuine bit interval, and an equality
there need not be an identity in a free affine parameter. Those
arithmetic guards remain allowed. No theorem yet guarantees a paid
clause at every such terminal guard or a decreasing trace through
all history-dependent transitions. The finite source examples cannot
supply that universal input.

Semantic finite paid coverage remains C-equivalent. B2 is only a
sufficient proposed bound, with C=>B2 unknown. The ordinary GE_bin,
E3 and E11 exclusions remain open. No other recognized external
open-problem implication is known here. All displayed results retain
author standing; the altered-map top-bit controls remain unresolved.
