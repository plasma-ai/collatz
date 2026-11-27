---
name: theory/g0_cycles/L11802_literal_defect_reset/_proof
desc: "Exact literal repair of two chart defects and a complete delayed-return counterexample."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11802_literal_defect_reset/_proof

***

## The two literal joins

Let \(C_a=3^{a+4}+2^{a+1}\). A unit odd word w has affine map
\(T_w(x)=(3^{|w|}x+\rho(w))/2^{\sum w}\).
Computing these two coefficients for the words in the statement gives
\[
J P_4=T_{(2,2,3,1,4,1)}A,\qquad
J P_4=T_{(1,3,3,1,4,1)}B.
\]
Each target has six odd steps and thirteen shortcut steps. The old
A-to-G and B-to-G joins would require eight odd steps, thirteen total
steps and respectively integer numerators22175 and20717; neither decodes.
The new J=(G+5)/9 joins are literal but lose two odd steps. Any compatible
return to the normal component must pay that clock change and close at
the same shared value.

## Complete source and delayed certificate

For w=(4,3^51,2^8,0), form P_total by exact affine composition, put
\(D=2^{661}-3^{417}\) and \(X=C/D\). The evidence reconstructs both
physical laps, all phase values and their valuations, the missing-43
condition, and distinctness. The least physical value has floor232; the
canonical start displayed is the minimum canonical phase.

Iterate the binary unit map from G(X) using its odd-denominator rational
parity. It has no repeated value or absorbed subunit endpoint at any time
through661. At time685, with426 odd steps, the endpoint is in(0,1).
The certificate independently reconstructs the parity prefix from the
source residue and checks its exact numerator inequality. These are
finite facts about a completely specified rational source. They refute a
bound of one canonical circuit for all such rational words. They do not
refute a bound restricted to hypothetical ordinary integer cycles.

## Why closing the new word does not close the source value

Rotate the padding to \((3^{51},2^8,0,4)\). All joins remain in G/A/B
until the last04. Use the displayed A-to-J repair there. Exact composition
gives a literal f with counts(415,661) and
\[
T_fG=JP_{\rm total}.
\]
At the source fixed point X, its target endpoint is
\((G(X)+5)/9\), unequal to G(X); hence this is a literal path, not a
new recurrent shared value.

The fixed point of f itself has determinant
\(D_f=2^{661}-3^{415}\). A common divisor of D and D_f divides
\(8\cdot3^{415}\), while both determinants are prime to six. Thus
\(\gcd(D,D_f)=1\). Exact numerator comparison puts the fixed point
strictly between3 and4, so its denominator is greater than one. That
reduced denominator divides D_f and is coprime to the source reduced
denominator q, which divides D.

Every localized linear or affine combination of source values lies in
\(q^{-1}\mathbb Z[1/6]\). The new denominator is also prime to six,
so the target's fixed point cannot lie in this module. Declaring the
repaired word closed at its own fixed point therefore loses admission
from the original integer source.

## Scope of the reset tests

The replay also tests every padding string of lengths1 through4 over0..6
as a J-to-G/A/B return, allowing binary words with even cuts. None exists.
It tests every prefix up to one full circuit after every04 or14 defect
on the retained61, square-free179 and grouped61 sources; none resets to
the required chart. These are finite tests, not a theorem excluding all
source-dependent or multiple-chart resets. The compatible global return
is the live open link.

**Verification record.** Exact author identities and finite replay, tier0.
No independent review or solution of L526 is asserted.
