---
name: research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/evidence
title: "Exact native-interface evidence"
desc: "Rerunnable exact checks of primitive decompositions, full carry counterfamilies, endpoint budgets, source admission and native controls."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:17:18Z
---

# Exact native-interface evidence

[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/_index|..]]

[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/evidence/main.py|main.py]]: ...

***

From the repository root run

    uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/evidence/main.py

Default and --quick perform the same checks. Runtime is normally under
one minute, with a small fraction of a GiB of memory. The entry point
uses the shared Checker; every helper obligation raises explicitly,
so python -O cannot remove a mathematical check. All decisions use
arbitrary-precision integers or rational fractions. Floating diagnostic
ratios are not used to certify any inequality.

Required inputs are the formulas in the proof pages and local modules,
the eleven finite optima in
paid_excursion/evidence/assets/inputs.json, and the retained three-block
original in
wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/phases/assets/counterexamples.json.
The first path is relative to the paid_excursion research owner; the
second is repository-relative. The other long original is exactly
2^3988*407-1. Inputs resolve from the script's repository ancestors.
No scratch output, cached success, external network or Git revision
is read. Output is only a pass/fail report.

The six groups check:

- All terminal primitive decompositions for the eleven prescribed
  optima, six local families, seven two-run originals, eight many-run
  primitive originals and both long originals. Every new-low cut,
  local first dip, shifted carry, run merger, contraction and endpoint
  window is tested. The long originals are followed to exact first
  dips 16250 and 15728. The single-letter equality is kept.
- The constant-carry climbable family, long one-run excursions
  through h=5000, and the three- and seven-excursion originals.
  All 510 GE codes through eight blocks retain the complete
  affine congruence, primitive factors, carry sum and finite source
  price trial. The terminal 39->76 normalization guard is separate.
- The L11380 many-run construction at
  r=3,4,5,11,17,23,29,35,41,47,100,153,818,1483, including
  whole-word admission, bounded carry and the periodic source
  and endpoint equations. The relaxed three-run example retains
  its first parity failure and its distinct least admitted source.
- The literal original-27 additive-credit counterexample, the
  opposite-sign carry of native minus, and the native-five primitive
  numerical PR countercontrol at 38 repetitions. Five-map carry
  formulas are separately tested for r=1,3,5,17,41.
- The endpoint odd-budget trial on 35 specified prefixes and on
  all 131072 odd originals below 2^18, reaching 650495 live
  primitive occurrences. Capped paths fail this check rather than
  being classified as stopped. The complete sparse identity is
  tested on all 35 prefixes, including partial terminal runs.
  Actual continuations at 22 originals check 157217 full run
  blocks of sizes 1,2,3,4,8,16,32, paying every interior peak.
  Sampled fixed-r constants certify no uniform estimate; the
  1,2 cycle retains the lower requirement C_r>=r-2.
- The original selected mu0 corrections through the unchanged
  adjacent finite-phase harness and the repeated odd cores of
  original 27 at times 1/26 and 2/27.

The all-length statements in L11378-L11382 and L11385 are supplied
by their arguments and stated premises, not these finite checks.
In particular the ineffective fixed-run premise L5196 is only an
author-recorded input, and L11383/L11384 remain open. An unbounded
family is justified by its formula and limiting proof, not by the
largest enumerated parameter. No independent verification tier
is claimed.
