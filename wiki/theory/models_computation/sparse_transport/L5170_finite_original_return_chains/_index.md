---
name: theory/models_computation/sparse_transport/L5170_finite_original_return_chains
title: "L5170: finite return chains with unchanged original records"
desc: "Every finite sequence of expanding closed returns is realized by one original pair of ranks R and R/2 without forward rank payment."
tags: []
sources: []
id: L5170
statement: "For each nonempty finite sequence k1,...,km>=19 there are arbitrarily large positive odd v with gcd(v,6)=1 such that H=2^15*v-1 and p=2^14*v-1 have canonical ranks R=2^15*v and R/2. After their initial O^15 and O^14 prefixes, they realize all the paired closed words of L5169 in order. Write Y0=3^14*v-1 and rho(n)=(u+1)*(2/3)^v3(u+1), where u=oddpart(n). For every H-side literal time from 15 through 15+sum_i(ki+11), rho(T^t H)>R; before time 15 it equals R. The source v may depend on the entire finite sequence. No infinite execution on one fixed positive integer, all-source merger or exclusion of other clock offsets is asserted."
status: proved
tier: 0
lean: Collatz.L5170.claim
depends_on: ["L5169"]
created: 2026-10-26T23:00:00Z
updated: 2026-11-24T18:27:42Z
---

# L5170: finite return chains with unchanged original records

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5170_finite_original_return_chains/_proof|_proof]]: Every finite sequence of expanding closed returns is realized by one original pair of ranks R and R/2 without forward rank payment.

***

For each nonempty finite sequence k1,...,km>=19 there are arbitrarily large positive odd v with gcd(v,6)=1 such that H=2^15*v-1 and p=2^14*v-1 have canonical ranks R=2^15*v and R/2. After their initial O^15 and O^14 prefixes, they realize all the paired closed words of L5169 in order. Write Y0=3^14*v-1 and rho(n)=(u+1)*(2/3)^v3(u+1), where u=oddpart(n). For every H-side literal time from 15 through 15+sum_i(ki+11), rho(T^t H)>R; before time 15 it equals R. The source v may depend on the entire finite sequence. No infinite execution on one fixed positive integer, all-source merger or exclusion of other clock offsets is asserted.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5169_closed_pair_return/_index|L5169 supplies the exact local words, guards and boundary phases]]; the original-record rank estimate is proved here.

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. The declaration named
in the `lean:` field, `Collatz.L5170.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); its proof uses the Lean proof of L5169. No `Fidelity.lean`
pins and no independent whole-statement fidelity audit of that declaration
are retained, so the tier stays as recorded and no independent review is
asserted. Exact finite checks and control witnesses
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
