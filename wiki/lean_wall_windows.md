---
name: lean_wall_windows
desc: >
  The windowed level-3 format vocabulary in the Wall Lean corpus: what
  the L175 claim folder carries as shared `namespace Collatz` leaves,
  the dedup/de-privatization decisions, and the build gotchas future
  masons of this cluster (an eventual L160 owner and its siblings)
  need.
created: 2026-07-24T07:18:48Z
updated: 2026-07-24T07:18:48Z
---

# lean_wall_windows

The L175 claim folder (`lean/Collatz/Wall/L175_WindowedFormatInfeasibility/`) is
the FIRST consumer of the L160 window vocabulary, so per the first-consumer rule
that vocabulary lives as shared leaves INSIDE the folder, in plain
`namespace Collatz` (mathlib naming, no L-prefixes). Promotion to
`Wall/Common.lean` is the area manager's call at the third consumer.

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
  `logb_ge/gt/lt/le_of_pow`, and `feasSet`/`gammaW`/`gammaZ`. Helpers that were
  `private` in the frozen L160 module and re-proved verbatim by the frozen L175
  module are de-privatized here once: `rayClass_mem_range`,
  `liftMin_le_of_trio`, `winWt_nonneg`, the logb quartet.
- `Certificates.lean` — the W1/W3 integer certificate vectors and kernel-checked
  pins: `uW1pos/neg`, `vW1pos/neg`, `uW3pos/neg`, `vW3pos/neg`, `w1_feasible_*`,
  `w1_ceiling_*`, `w3_feasible_*`, and the pin memberships `w1_pin_mem_*`,
  `w3_pin_mem_*`. Note `vW3pos`/`vW3neg` double as L175's corner-1 certificate
  vectors (the frozen corpus kept byte-identical copies named `wC1`/`wC1m`;
  verified identical and deduplicated — corner certificate 1 is stated directly
  on the W3 vectors).
- `GammaFacts.lean` — the carried conditional gamma/price facts:
  `gammaZ_lower_pos/neg` (CONDITIONAL on `BddAbove (feasSet (-37) _)` — the F2
  hypothesis; claim L175's proof discharges it, and that conditional/discharge
  handshake is the load-bearing seam of the pair: do not "simplify" it away),
  `priceB_pin`, `priceB_upper_digits`, `priceB_conditional_pos/neg`. Holds the
  four ^640000 digit certificates.

Claim-specific scaffolding (`namespace Collatz.L175`) lives in
`TailEngine.lean`, `Corners.lean`, `CornerCertsPos/Neg.lean`, `Proof.lean`.

Deliberately NOT carried from the frozen L160 module (unconsumed by L175): the
W0 table theorems (`live_set_*`, `child_classes_*`, negation intertwining,
doubling-orbit, trio partition), the W1 headline placements, the W3
point-infeasibility pair and
`CeilCertM37`/`not_t3rFeasible_point_of_ceilCertM37` (subsumed by the successor
theorem), `gammaW_bracket/headline/le_ceiling`, `feasSet27_bddAbove_*`,
`grid_soundness`, and the packaged row theorem. An eventual L160 owner adds
those beside (or re-imports) these leaves.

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
- Cosmetic: `Corners.lean` carries one byte-faithful no-op `push_cast`
  (unusedTactic warning at the p = 0 branch of `cornSum_cast`), inherited from
  the frozen module; harmless, kept for carry fidelity.
