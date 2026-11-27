---
name: theory/spine_potential/paid_excursion/L11394_native_signed_upper_estimate
title: "L11394: Native signed admission upper estimate"
desc: "An open sufficient estimate on the phase-preserving Fejer mass; no necessity from Collatz is asserted."
tags: []
sources: []
id: L11394
statement: |
  For each (p,q,r) in {(9,8,0),(2187,2048,0),(243,128,106)},
  let A_L be the L-step integral original residues for
  qv'=pv+r+e, e in {0,1}, as defined in L11391. Put
  H_L=2^(L-1), K_H(t)=|sum_(j=0..H-1)exp(2 pi i j t)|^2/H^2,
  and S_L=sum_(a in A_L)K_(H_L)(a/q^L). Then
  liminf_(L->infinity) S_L/L < 4 log(q/2)/(pi^2 log(p/q)).
status: open
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T08:00:52Z
---

# L11394: Native signed admission upper estimate

[[theory/spine_potential/paid_excursion/_index|..]]

***

This is an optional sufficient supplier to
[[theory/spine_potential/paid_excursion/L11391_signed_admission_consumer/_index|the fixed-original consumer]].
It would exclude the three positive native infinite block languages.
The conjecture implies those exclusions, but necessity of this
quantitative supplier from the conjecture is not proved. Nor would
the three exclusions by themselves imply the general price S or L529.
No keystone or strict-weakness classification is claimed.

## Verification

[[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|First tests]]
compute all three masses through depth 20 and retain both phases
and fixed nonpositive atoms. They neither prove nor refute the
asymptotic assertion. Exact counterexamples refute only
[[theory/spine_potential/paid_excursion/L11393_two_unit_fejer_charge/_index|particular small per-level charges]].

## Roadmap

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/signed_counting|signed counting sketch]]
isolates the missing upper estimate. A weighted estimate on the
off-diagonal primitive frequencies could supply it. Alternatively,
the explicit endpoint discrepancies in
[[theory/spine_potential/paid_excursion/L11392_complete_endpoint_amortization/_index|the positive-count identity]]
have their own sufficient consumer. No equivalence between these
two possible upper estimates is asserted. Fixed finite narrow-band
closure and the generic absolute tail estimate do not pay the gap.
