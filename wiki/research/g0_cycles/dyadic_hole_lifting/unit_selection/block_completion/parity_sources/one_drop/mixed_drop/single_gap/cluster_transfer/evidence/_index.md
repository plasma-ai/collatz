---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/cluster_transfer/evidence
desc: "Exact finite replay of cluster transfer, two failed reductions, unit expansion, reset and controls."
tags: []
sources: []
created: "2026-10-28T08:30:00Z"
updated: 2026-10-28T08:34:06Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/cluster_transfer/evidence

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/cluster_transfer/_index|..]]

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/cluster_transfer/evidence/main.py|main.py]]: ...

***

This evidence supports the finite identities and witnesses used in
[[theory/g0_cycles/L8598_conditional_bounded_strict_rarity/_proof|the conditional argument]].
It does not verify the external S-unit premise, cluster-case exhaustion,
asymptotic probability bound, or an effective onset. It is not an independent
examination of that argument.

## Run

From the repository root, with the declared repository environment:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/cluster_transfer/evidence/main.py
```

The default is the full domain; there is no quick mode. Expected runtime is
several minutes, memory below 1 GiB. The arithmetic obligations use exact
integers and rationals in gmpy2. No floating value establishes an obligation.
The main entry uses tools.Checker and runs every helper under python -O;
explicit guards remain active and any failure returns nonzero. Fresh JSON
and logs go to ignored output/. Cached output is not evidence.

## Inputs and checked domain

assets/literal_words.json retains the complete exponent words with input
labels 10,27,2473 (K=15601,E=24727); no random generator reconstructs these
words. Seeded selection in the helpers defines the finite additional label
recipes. assets/witnesses.json records the exact two counterexamples; main.py
requires literal reconstruction to agree with every recorded field.

- Carrier transfer: 75762 original forms; 593532 connector/prime checks,
  including 477541 predictions satisfying the separation hypotheses. A second
  wider partition checks non-singleton clusters. All 55,12,35 old mismatches
  are retained and tested against the old split's failed hypotheses.
- Projection: the zero lower slope, lower constant -1 and different upper
  fixed point are reconstructed with the actual canonical orientation and gcd.
- Repair: R+5C=-18 for d=1,...,2000; 17864 original wrap forms retain 122
  large nonzero post-closing slopes. The span-one witness has v2=3878.
- Unit expansion: 1123 clusters, 4410 signed pure-unit terms, 87 exact zero
  groups removed, with the remaining sum, degree bounds and all actual divisors
  checked. These checks supply no ineffective theorem constant.
- Reset: 3480 original forms verify the full affine reset, incoming ternary
  transfer and four-term upper expansion. No aligned example occurs in this
  declared domain; the aligned case rests on the separately stated proof.
- Controls: the native cycles of 3x-1 through 5 and 17 and 5x+1 through 13
  and 17 retain their exact recurrences and algebraic carrier predictions.

The tiny tested partition is not an asymptotic threshold. A finite pass
does not assert universal rarity, a rational avoiding word or L526.
