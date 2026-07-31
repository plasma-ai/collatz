70.5

# L393 odd-point extraction discharge — correspondence draft

## Standing and scope

**Candidate correspondence awaiting adversarial audit.**  Proposed landing
module:

`lean/Collatz/G2Divergence/OddPointExtraction.lean`

The module is plain `namespace Collatz` vocabulary and creates no
`Collatz.L393.*` claim surface.  It instantiates only the already-landed
hypothesis-form content for L393(b); it does not enlarge that fragment to
clauses (c) or (d), change the L393 card, or warrant a tier.

## Identification discharged

The prior L393 correspondence disclosed one external identification:

> for an actual divergent positive shortcut-\(T\) orbit, its successive odd
> points tend to \(+\infty\), hence satisfy `L393Divergent`.

That identification was licensed in prose by the live tier-1 L325(a) row.  It
is now discharged in the kernel by:

```lean
theorem oddPointValue_diverges {n : ℕ} (hn : 1 ≤ n)
    (hDivergent : TOrbitDiverges n) :
    L393Divergent (oddPointValue n)
```

The proof defines the actual odd times, proves that they tend to infinity,
identifies the corresponding actual iterates with the Syracuse extraction,
and composes whole-orbit divergence with this cofinal subsequence and the
natural-to-real cast.

## Exact hypothesis-shape map

| L393 fragment input | Concrete discharge |
|---|---|
| `x : ℕ → ℝ` | `oddPointValue n`, the exact cast of `syracuse^[j] (oddPart n)` |
| `v : ℕ → ℕ` | `oddPointValuation n j = padicValNat 2 (3 * oddPointNat n j + 1)` |
| `hx : ∀ j, 0 < x j` | `oddPointValue_pos hn` |
| `hStep : ∀ j, x (j+1) = (3*x j+1)/2^(v j)` | `oddPointValue_step n`, derived from `two_pow_padicValNat_mul_oddPart` |
| `hDivergent : L393Divergent x` | `oddPointValue_diverges hn hDivergent` |
| pairwise-distinct odd values (the L326 guard) | `oddPointValue_injective hn hDivergent` |

The map-specific \(+1\) is literal in both
`oddPointValuation` and `oddPointValue_step`; no sign-generalized statement is
claimed.

## Concrete theorem faces

`l393_fakeDIV_empty_actualOrbit` has only these inputs:

1. a start `n` with `1 ≤ n`;
2. actual-orbit divergence `TOrbitDiverges n`;
3. the mathematical cell assumptions
   `L393CofinallyTame (l393Ratio (oddPointValuation n))` and
   `L393ReciprocalConvergent (oddPointValue n)`.

It concludes `False`.  No abstract `x`, `v`, positivity, recurrence, or
odd-point-divergence hypothesis remains.

`l393_quantified_dip_cost_actualOrbit` exposes the same concrete start and
divergence frame, plus exactly the cell-local tame/depth hypotheses.  Its
conclusion is the filed expression

\[
3\log 2\,
  \bigl(d-W-\log_2 x_0\bigr)
\leq
\sum_{j<p}\frac1{x_j}.
\]

The divergence input is mathematically redundant for this local inequality but
is retained to keep the concrete actual-divergent-orbit face uniform.

## Verification record

- `build_odd_extraction_03.log`: targeted module build.
- `verification_run1/lake_build.log`: full build after purging every
  Collatz/Audit build artifact from a copy-on-write clone.
- `verification_run1/audit_check.log`: universal audit, 3923 constants in
  116 modules, 27 claims, pass.
- `verification_run1/type_axiom_probe.log`: handwritten types elaborate and
  every load-bearing theorem reports exactly
  `[propext, Classical.choice, Quot.sound]`.
- `verification_run1/negative_control.log`: the \(3x-1\) recurrence is rejected
  against the proved \(3x+1\) theorem.

This is kernel-checking evidence for the candidate module, not a verification
tier or a non-author statement-fidelity audit.
