---
name: theory/spine_potential/L1564_negative_five_exit_companion
desc: A paid Mersenne companion after a negative-five shadow exit, an infinite guarded joining family, and an obstruction to uniformly bounded adjacent joining clocks.
tags: []
sources: []
id: L1564
statement: |
  Let T be shortcut 3x+1 and J(x)=2^d q^9 for x+1=2^d q with q odd.
  For odd r>=3 put n=8^r-5, m=4^r-1 and z=(9^r-5)/4. Then
  J(m)<J(n), T^(3r+2)(n)=z and T^(2r+2)(m)=z+1. Consequently
  any common future of z and z+1 gives an original-J-paid donor m for n.
  If r is congruent to 11 modulo 16, their literal words 10001 and 01100
  join, so T^(3r+7)(n)=T^(2r+7)(m)=(9^(r+1)+31)/128.
  If r=75+96h with integer h>=0, every original state through time 3r+7
  has J at least J(n). Nevertheless, for every integer L>=0 there is an
  odd r>=3 such that T^s(z) differs from T^t(z+1) for all 0<=s,t<=L.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:25:00Z
updated: 2026-10-28T03:44:25Z
---

# theory/spine_potential/L1564_negative_five_exit_companion

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1564_negative_five_exit_companion/_proof|_proof]]: Proof of the original-paid exit companion, its no-prefix-saving subfamily and the unbounded adjacent joining horizon.

[[theory/spine_potential/L1564_negative_five_exit_companion/evidence/_index|evidence/]]: Exact positive words and original-height comparisons for the exit companion, with exponent lifts and finite negative-shadow separation.

***

The donor is selected at the original source, so its payment does not
depend on transporting a local saving back through an expensive prefix.
The construction reaches an adjacent pair after the original shadow
ends. It joins that pair on the stated exponent class.

For odd \(r\), the cofactor \((n+1)/4\) is one of \(1,19,10\)
modulo 27. These sources avoid the two three-extra-odd cells of
[[theory/spine_potential/L1563_negative_five_join_clock/_index|L1563]]
and the additional \(25\bmod27\) candidate; their shadow cofactor
is 1, so the two-extra-odd \(9\mid s\) cell also does not apply.
For \(r=75+96h\), the source has shifted depth 2 and is
\(75\bmod216\), disjoint from the five stated
[[theory/spine_potential/L1559_guarded_proper_height_cylinders/_index|L1559 families]].
This is a comparison with those specified families, not a novelty
assertion against every construction in the corpus.

**Research role.** [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/_index|Proper-height joins place this paid companion in the complete integer-height induction and isolate its remaining source-coverage gap]].

## Verification

Author-recorded, tier 0. The proof is elementary and self-contained. The finite checks
calibrate the identities; they do not establish an infinite coalescence
assertion. No independent examination or formalization is claimed.

## Roadmap

[[theory/spine_potential/L1556_proper_height_join_consumer/_index|Universal lower-height common futures imply the conjecture]].
The present theorem supplies an infinite exponent family. It does not
prove that the adjacent pair merges for every odd exponent, that an
arbitrary minimum bad source has this form, or that a fixed joining
horizon suffices. The last assertion is expressly refuted here.
