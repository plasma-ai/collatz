70.5

# L393 on actual orbits — correspondence draft (CONVERGE seat)

**Tier 0, author-recorded.** Proposed landing module:
`lean/Collatz/G2Divergence/L393ActualOrbits.lean`. Imports the divergence
bridge and the landed `L393_ExactFactorization.Factorization`; plain
namespace, zero claim surface.

## The two disclosures it converts into theorems

The frozen L393 staging README ("The known rendering choices, all disclosed
in the note and audited as safe-direction") lists three. Two of them live
outside the kernel:

> (i) hypothesis-form over ι-indexed coordinate packages (**actual positive
> T-orbits instantiate through the filed L325 interface as prose** — Seam B
> forbids importing a kernel-absent L325 surface);
> (ii) `L393Divergent` = odd points → ∞, **licensed by the tier-1 L325(a)
> equivalence**.

This module discharges both without importing any L325 surface — the L325
content it needs is re-proved from the orbit itself:

**(ii)** `TOrbitDiverges_iff_oddPointValue_diverges (hn : 1 ≤ n) :
TOrbitDiverges n ↔ L393Divergent (oddPointValue n)`.
The forward direction is the 70.5 connector's `oddPointValue_diverges`; the
converse is new here (the odd points are orbit values, so unbounded odd
points make an unbounded orbit, and the divergence bridge turns unbounded
into divergent). With the equivalence, the fragment's hypothesis is neither
stronger nor weaker than the filed word — the safe-direction argument becomes
an exact match.

**(i)** the concrete family is exhibited:
`L393OrbitIndex := {m : ℕ // 1 ≤ m}`, `l393OrbitValue o := oddPointValue o.1`,
`l393OrbitValuation o := oddPointValuation o.1`, with positivity and the
Syracuse recurrence proved for every member, giving

```lean
l393_killDIV_iff_wholeTameSideEmpty_actualOrbits :
    L393KillDIV l393OrbitValue (fun o => l393Ratio (l393OrbitValuation o)) ↔
      L393WholeTameSideEmpty l393OrbitValue
        (fun o => l393Ratio (l393OrbitValuation o))
```

— clause (b)'s identification of `kill(DIV)` with emptiness of the whole
cofinally-tame side, **on the family of all actual positive shortcut orbits**,
plus the orbit-language read-back

```lean
l393_wholeTameSideEmpty_actualOrbits_iff :
    L393WholeTameSideEmpty … ↔
      ∀ n, 1 ≤ n → TOrbitDiverges n →
        ¬ L393CofinallyTame (l393Ratio (oddPointValuation n))
```

## Boundaries

- The third disclosed rendering choice (`L393CofinallyTame` as the cofinal
  dyadic-bound form) was already bridged in-kernel by the landed
  `l393_ratioDrifts_iff_not_cofinallyTame`; nothing is added here.
- Nothing here proves `kill(DIV)`, `FLOOR`, or that any orbit diverges. It is
  an instantiation plus an equivalence of divergence readings.
- Clauses (c) and (d) of the filed L393 row remain out of kernel scope, as
  the staging states.
- No tier asserted; the L393 row is untouched.

## Filing constraint

The natural home for this note is the L393 staging directory
(`.fractal/main.collatz.kernel/staged/l393/`), which is **frozen** by root
radio `A7353AE3` until `verify_l393_fidelity` reports. Hold it here, or file
under a new unfrozen path and cross-link once the steward's verdict lands.
