---
name: theory/models_computation/source_elimination/L13041_two_block_normal_form
title: "Complete inverse two-block reserve normal form"
desc: "Whole ternary divisibility and the full original price reduce every inverse word with two even blocks to pre-crossing or post-crossing reserve equations."
tags: []
sources: []
id: "L13041"
statement: "Fix integers N>=1, 0<=m<=N, r,s>=1 and u,v>=0. Starting at z_m=3^m*2^(N-m)-1, apply inverse E^r O^u E^s O^v, with E(x)=2x and O(x)=(2x-1)/3 when positive integral. Put R=2^r-1, S=2^s-1, H=3^m*2^(N-m+r)-R, K=2^(s+u)*R+3^u*S, and L=3^m*2^(N-m+r+s+u)-K. The word is native if and only if 3^(u+v) divides L, and its endpoint satisfies q+1=2^v*L/3^(u+v). If q<n and n+1<2^N, then u+v>m and m=v3(K). Writing a=v3(R), every payer is in exactly one of the regimes u<=a, m=u+v3(2^(s+u)*R/3^u+S), or m=a, u=a+e with 1<=e<=v3(2^(N-a+r)-R/3^a). The full residual divisibility and exact price in these regimes are given by equations (3) and (5) of the proof."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T22:45:00Z"
updated: 2026-10-29T22:47:47Z
---

# Complete inverse two-block reserve normal form

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L13041_two_block_normal_form/_proof|_proof]]: Whole ternary divisibility and the full original price reduce every inverse word with two even blocks to pre-crossing or post-crossing reserve equations.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification, strict-keystone classification or conjecture solution is claimed.

The identities have no reserve or odd-count cutoff. They enumerate a two-even-block language; they do not assert that an affordable word exists. The u=0 degeneration is a single even block.

**Dependency roles.** The normal form follows directly from the two inverse affine maps and positive integer price comparisons.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/_index|The numerical-carry whole-conjecture sketch places this result at the open original-price selection link]].

## How to verify

From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/evidence/main.py --group normal
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/evidence/_index|The evidence owner gives the complete domains, dependencies, failure behavior and exact-arithmetic method]].
The unbounded statements use the proof's reductions, not an extrapolation
from a finite search box.

## Roadmap

The stated result is complete at author standing. The universal native
original-price selector in the linked sketch remains open.
