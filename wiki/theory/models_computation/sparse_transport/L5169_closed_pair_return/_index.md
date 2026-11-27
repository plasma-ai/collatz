---
name: theory/models_computation/sparse_transport/L5169_closed_pair_return
title: "L5169: an exactly guarded closed pair return"
desc: "Explicit paired words return X=3Y+2 to itself and retain the binary guard and the shifted ternary valuation."
tags: []
sources: []
id: L5169
statement: "For the 3x+1 shortcut map, let k>=7, r=k-6, and start at positive integers X=3Y+2. The words WX=EOEEE E O^r E EEOEOEO EOO and WY=EEEOO O^(r+1) E OEEOEEE OEE, with spaces meaning concatenation, are legal exactly when k=v2(Y+8) and 3^(k-6)*(Y+8)/2^k=1025 mod2048. Equivalently Fk(Y)=[3^k(Y+8)+295*2^k]/2^(k+11) is an integer. Both words have length k+11 and k odd letters; their output is Xprime=3Yprime+2, Yprime=Fk(Y), with Yprime=5 mod9. If 3 does not divide Y+8, then v3(2^11*(Yprime+8)-16679)=k. For k>=19, Fk(Y)>Y."
status: proved
tier: 0
lean: Collatz.L5169.claim
depends_on: []
created: 2026-10-26T23:00:00Z
updated: 2026-11-23T20:33:20Z
---

# L5169: an exactly guarded closed pair return

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5169_closed_pair_return/_proof|_proof]]: Explicit paired words return X=3Y+2 to itself and retain the binary guard and the shifted ternary valuation.

***

For the 3x+1 shortcut map, let k>=7, r=k-6, and start at positive integers X=3Y+2. The words WX=EOEEE E O^r E EEOEOEO EOO and WY=EEEOO O^(r+1) E OEEOEEE OEE, with spaces meaning concatenation, are legal exactly when k=v2(Y+8) and 3^(k-6)*(Y+8)/2^k=1025 mod2048. Equivalently Fk(Y)=[3^k(Y+8)+295*2^k]/2^(k+11) is an integer. Both words have length k+11 and k odd letters; their output is Xprime=3Yprime+2, Yprime=Fk(Y), with Yprime=5 mod9. If 3 does not divide Y+8, then v3(2^11*(Yprime+8)-16679)=k. For k>=19, Fk(Y)>Y.



## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. The declaration named
in the `lean:` field, `Collatz.L5169.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as
recorded and no independent review is asserted. Exact finite checks and control witnesses
are in [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/excursions/_index|the coupled-excursion evidence]].
From the repository root run:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/excursions/main.py
```

The executable checks have their declared finite scope; the universal
statement rests on the displayed mathematical argument.

## Roadmap

The stated proposition is proved. Its role and its limits for source
transport are set out in [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/pair_returns|the coupled-return construction]].
No all-source merger or occupation estimate follows from this result alone.
