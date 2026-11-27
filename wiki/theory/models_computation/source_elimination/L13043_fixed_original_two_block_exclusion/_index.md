---
name: theory/models_computation/source_elimination/L13043_fixed_original_two_block_exclusion
title: "All-length two-block exclusion through first length four"
desc: "One fixed ordinary original admits no smaller donor in a complete genuinely separated two-even-block language with first even length at most four, without bounds on the later block or odd counts."
tags: []
sources: []
id: "L13043"
statement: "Set t*=7429+2^2048, N=527+243*2^3940*t*, n=(512*2^N-1129)/729 and X_ell=3^(ell+1)*2^(N-ell-1)-1 for 0<=ell<=N-1. For every such ell and every native inverse shortcut 3x+1 word O^j E^r O^u E^s O^v from X_ell, with integers 0<=j<=ell+1, 1<=r<=4, u>=1, s>=1 and v>=0, its positive ordinary endpoint q satisfies q>=n. Each X_ell is the actual source at clock 10+ell of n. The conclusion does not include u=0, r>=5, a third even block, or another source segment."
status: "proved"
tier: 0
depends_on: ["L13041", "L13042", "L12887"]
created: "2026-10-29T22:45:00Z"
updated: 2026-10-29T22:47:47Z
---

# All-length two-block exclusion through first length four

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L13043_fixed_original_two_block_exclusion/_proof|_proof]]: One fixed ordinary original admits no smaller donor in a complete genuinely separated two-even-block language with first even length at most four, without bounds on the later block or odd counts.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification, strict-keystone classification or conjecture solution is claimed.

The all-length quantifier is limited to the displayed genuinely separated two-block language and unchanged original. No bound is placed on the second even block or odd counts. This is not noncoverage by the full smaller-original bank.

**Dependency roles.** [[theory/models_computation/source_elimination/L13041_two_block_normal_form/_index|L13041 enumerates every potentially paying first intermediate without a reserve cutoff]]. [[theory/models_computation/source_elimination/L13042_terminal_exponent_closure/_index|L13042 closes all terminal lengths once a least exponent reaches the original-height bound]]. [[theory/models_computation/source_elimination/L12887_original_bank_separation/_index|L12887 fixes the ordinary input and its distinction from the paid t0 input]]. The finite logarithm calculation is derived and checked in this proof and its evidence.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/_index|The numerical-carry whole-conjecture sketch places this result at the open original-price selection link]].

## How to verify

From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/evidence/main.py --group terminal
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/evidence/_index|The evidence owner gives the complete domains, dependencies, failure behavior and exact-arithmetic method]].
The unbounded statements use the proof's reductions, not an extrapolation
from a finite search box.

## Roadmap

The stated result is complete at author standing. The universal native
original-price selector in the linked sketch remains open.
