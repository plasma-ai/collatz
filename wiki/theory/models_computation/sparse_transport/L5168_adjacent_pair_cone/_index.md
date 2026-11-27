---
name: theory/models_computation/sparse_transport/L5168_adjacent_pair_cone
title: "L5168: an integer cone for adjacent paired excursions"
desc: "A shifted integer cone makes the defect nonnegative at the first balanced return from an even adjacent pair."
tags: []
sources: []
id: L5168
statement: "Let T(n)=(3n+1)/2 for odd positive n and n/2 for even n. Start X0 even, Y0=X0+1, h0=0; set Xt=T^t(X0), Yt=T^t(Y0), and h(t+1)=ht+(Xt mod2)-(Yt mod2). At every time before the first positive-time return to h=0, write ht=-s with s>=1. Then Yt+1<=3^s(Xt+1). At that return, if it exists, Xt>=Yt. Neither existence of the return nor equality of the two integers is asserted."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:08:33Z
---

# L5168: an integer cone for adjacent paired excursions

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5168_adjacent_pair_cone/_proof|_proof]]: A shifted integer cone makes the defect nonnegative at the first balanced return from an even adjacent pair.

***

Let T(n)=(3n+1)/2 for odd positive n and n/2 for even n. Start X0 even, Y0=X0+1, h0=0; set Xt=T^t(X0), Yt=T^t(Y0), and h(t+1)=ht+(Xt mod2)-(Yt mod2). At every time before the first positive-time return to h=0, write ht=-s with s>=1. Then Yt+1<=3^s(Xt+1). At that return, if it exists, Xt>=Yt. Neither existence of the return nor equality of the two integers is asserted.



## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent review
or formal verification is asserted. Exact finite checks and control witnesses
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
