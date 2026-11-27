---
name: theory/g0_cycles/L2995_paid_prefix_core_cover
desc: "Exact prefix-order cores and conditional paid height exclusions with all run, length and cyclic-product costs retained."
tags: []
sources: []
id: L2995
statement: >-
  For a positive unit odd word with prefixes B_i,S_i, let F0=43289/1909 and R_i=(S_i-F0*2^B_i)/3^i. A block i..j is a contraction with fixed point at most F0 exactly when R_j<=R_i. Every such nonempty block has slope less than 24/25. For an ordinary positive cycle with all labels at least 33, parsed cyclically into these cores of length at most h and r>=1 nonempty unabsorbed one-runs of total length L, with M cores, let delta=1-3^K/2^A and Dr=sum_{j=0}^{r-1}(158497/100000)^j. Its smallest run start nstar satisfies nstar+1<r*(45198/1909)/delta, L<Dr*log2(r*(45198/1909)/(2*delta)), M<=10L+30r-1 and K<=(10h+1)L+30hr-h. If rooted at the actual minimum m>F0, any such parsing at that cut begins with an unabsorbed one-run and nstar=m. Conditional on m<(2^18433/3)K^(17/3) and convergence of every ordinary start below 2^71, no nontrivial cycle admits such a minimum-rooted parsing with (h,r) bounded by (32,64), (128,61), (512,58), or (2048,55). No uniform parsing supplier is claimed.
status: proved
tier: 0
depends_on: [L2982]
created: 2026-10-29T04:23:05Z
updated: 2026-10-29T04:23:05Z
---

# theory/g0_cycles/L2995_paid_prefix_core_cover

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2995_paid_prefix_core_cover/_proof|_proof]]: Exact prefix-order cores and conditional paid height exclusions with all run, length and cyclic-product costs retained.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the statement at its explicit scope. The positive unit-cycle target remains open.

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/evidence/main.py
```

[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/evidence/_index|The evidence owner declares the exact inputs, domains, dependencies and limitations]].
All necessary witnesses are retained; cached output is not evidence.

## Roadmap

The stated implication has no open mathematical obligation at author standing.
[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/_index|The selection sketch identifies the remaining uniform source supplier]];
finite successful images and conditional class exclusions do not provide it.
