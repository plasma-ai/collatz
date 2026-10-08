---
name: lean_wall_windows
desc: >
  The windowed level-3 format vocabulary in the Wall Lean corpus: what
  the L175 claim folder carries as shared `namespace Collatz` leaves,
  which parts of L160 those leaves do and do not formalize, and the
  build gotchas of this cluster.
tags: []
sources: []
created: 2026-07-24T07:18:48Z
updated: 2026-07-24T07:18:48Z
---

# lean_wall_windows

***

The L175 claim folder (`lean/Collatz/Wall/L175_WindowedFormatInfeasibility/`) is
the FIRST consumer of the L160 window vocabulary, so per the first-consumer rule
that vocabulary lives as shared leaves INSIDE the folder, in plain
`namespace Collatz` (mathlib naming, no L-prefixes). Promotion to
`Wall/Common.lean` follows the third-claim rule in `lean/README.md`: at the
third committed consumer, not before.

## Shared leaves (plain `namespace Collatz`)

- `Windows.lean` — the format definitions and bridges: `U27`, `liveClass` (an
  `abbrev`, and it must STAY one: every `decide` site in the cluster leans on
  its derived `Decidable` instance), `child9`, `rayClass`, `winWt`, `liftMin`,
  `winTransfer`, `T3RFeasible`, the cleared-integer certificate shapes
  (`liftMinN`/`winSumN`/`winSelN`/`vmaxN`, `FeasCert27`, `FeasCertM37`,
  `SelValid`, `CeilCert27`), the adversary lift selections `selPos`/`selNeg` (+
  validity), the cast bridges, the feasibility bridges
  `t3rFeasible_of_feasCert27/M37`, `t3rFeasible_mono_27`, the ceiling bridge
  `not_t3rFeasible_of_ceilCert27`, the logb digit quartet
  `logb_ge/gt/lt/le_of_pow`, and `feasSet`/`gammaW`/`gammaZ`. Four helpers
  consumed by `Corners.lean`, `TailEngine.lean`, `GammaFacts.lean` and
  `Proof.lean` are deliberately non-private: `rayClass_mem_range`,
  `liftMin_le_of_trio`, `winWt_nonneg`, the logb quartet. The cast and
  weight-arithmetic lemmas and `child9_trio_mem` stay `private`.
- `Certificates.lean` — the W1/W3 integer certificate vectors and kernel-checked
  pins: `uW1pos/neg`, `vW1pos/neg`, `uW3pos/neg`, `vW3pos/neg`, `w1_feasible_*`,
  `w1_ceiling_*`, `w3_feasible_*`, and the pin memberships `w1_pin_mem_*`,
  `w3_pin_mem_*`. `vW3pos`/`vW3neg` double as L175's corner-1 certificate
  vectors: `CornerCertsPos/Neg.lean` state corner certificate 1 directly on the
  W3 vectors, and the folder keeps no separate copy.
- `GammaFacts.lean` — the carried conditional gamma/price facts:
  `gammaZ_lower_pos/neg` (CONDITIONAL on `BddAbove (feasSet (-37) _)`, the
  explicit boundedness hypothesis; claim L175's proof discharges it, and that
  conditional/discharge handshake is the load-bearing seam of the pair: do not
  "simplify" it away), `priceB_pin`, `priceB_upper_digits`,
  `priceB_conditional_pos/neg`. Holds the four ^640000 digit certificates.

Claim-specific scaffolding (`namespace Collatz.L175`) lives in
`TailEngine.lean`, `Corners.lean`, `CornerCertsPos/Neg.lean`, `Proof.lean`.

Not formalized in this folder, because L175 does not consume them: L160's
from-scratch table statements (the live sets and child classes as enumerated
tables, the mod-27 negation intertwining, the doubling 18-cycle, the disjoint
lift trios), the `gammaW` bracket `(0.4393, 0.4495)` and its placement above the
windowed floor `7/16`, the W3 point infeasibility at `q = 100663/10^5` (the
interval theorem `not_t3rFeasible_Icc_of_cornerCertM37` in `Corners.lean`,
instantiated at corner 1, covers the point), the grid-soundness inequality
`3^64 > 2^101`, the delta reconciliation table, and the window-violation witness
family. The L160 card carries no `lean:` pin; a formalization of L160 adds those
beside these leaves.

## Build notes (this cluster)

- The big kernel `decide +kernel` certificates are CHEAP on this toolchain: the
  four ^640000 digit certificates (~3.2M-digit bignums) kernel-check in ~3 s
  total leaf-build time; the 26 corner certificates (52-digit endpoints at
  powers 2459/2560) take ~6 s per gauge leaf; the whole L175 folder builds in
  well under a minute solo. Budget minutes, not tens of minutes, unless the box
  is under heavy concurrent load.
- Instance-path pitfall: do NOT state a shared arithmetic certificate (e.g.
  `(100663 : ℕ)^320000 ≤ 2^3051 * 100000^320000`) in a minimal-import leaf (say
  `Mathlib.Data.Nat.Notation` only) and then consume it from a full-Mathlib
  module: the two environments elaborate `^` through different instance paths,
  and the defeq check at the use site tries to EVALUATE the giant powers
  (exponentiation threshold warning, then `maxRecDepth`). Either give the
  certificate leaf the same imports as its consumers, or keep the
  `decide +kernel` inline at the use site.
