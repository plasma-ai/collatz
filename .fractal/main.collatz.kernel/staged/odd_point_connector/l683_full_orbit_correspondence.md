70.5

# L683 full-orbit reduction — correspondence draft (CONVERGE seat)

## Standing and scope

**Tier 0, author-recorded (this seat's own construction, verified by this
seat's own gate — no independent adversarial cycle, no fidelity audit).**
Proposed landing module:

`lean/Collatz/G2Divergence/OddPointFullOrbit.lean`

Plain `namespace Collatz` throughout; zero claim surface (no
`Collatz.L<n>.*` constant, no manifest claim). It imports only the 70.5
connector `Collatz.G2Divergence.OddPointExtraction` (and, through it,
`Collatz.Core` and the landed plain L393 fragment).

## What it proves

The filed L683 row (`math/lemmas.md`, row 466) is a sentence with two
conjuncts:

> Every divergent positive T-orbit has convergent reciprocal sum over its odd
> points: sum_p 1/x_p < infinity — **and in fact the full actual-orbit
> reciprocal sum converges.**

This module proves the two conjuncts are **equivalent for every positive
start** — no divergence hypothesis needed, no estimate proved:

```lean
theorem summable_tOrbitReciprocal_iff_oddPointValues {n : ℕ} (hn : 1 ≤ n) :
    Summable (tOrbitReciprocal n) ↔
      Summable (fun j : ℕ => (oddPointValue n j)⁻¹)
```

with the same statement re-expressed in the odd-TIME subtype coordinates the
L683 reduction draft's first conjunct uses
(`summable_tOrbitReciprocal_iff_oddTimes`) and in the L393 coordinate
predicate (`summable_tOrbitReciprocal_iff_l393ReciprocalConvergent`).

Consequence for the assembly: the drafted
`GarciaTalFloor = ∀ n, 1 ≤ n → TOrbitDiverges n → (odd-time summable ∧ full
summable)` **collapses to its first conjunct**. Any future proof of the
odd-point estimate alone discharges the whole filed sentence; no separate
full-orbit argument is owed.

Quantitatively (same module):

```lean
theorem tsum_oddPointValues_le_tsum_tOrbitReciprocal   -- odd ≤ full
theorem tsum_tOrbitReciprocal_le_two_mul               -- full ≤ 2 · odd
```

so the full-orbit mass is pinned to within a factor 2 of the odd-point mass.

## The mathematical content, in one paragraph

Between consecutive odd points the shortcut orbit only halves. Writing `t_j`
for the actual shortcut-clock time of the `j`-th odd point `x_j`, every time
`k` sits at or before a first odd time `t_j ≥ k` (odd times are cofinal), and
the orbit value there is exactly

  `T^k(n) = 2^(t_j − k) · x_j`   (`orbit_eq_two_pow_mul_oddPoint`),

by the halving law inside the initial `v₂(n)` block and by the exact-division
identity `2^{v_i} x_{i+1} = 3 x_i + 1` inside an odd-to-odd block. Hence the
reciprocal at time `k` is `x_j⁻¹ · 2^{−(t_j−k)}`, and `k ↦ (j, t_j − k)` is
injective into `ℕ × ℕ` (time is recovered as `t_j − d`). Summability
therefore transfers from `∑_j x_j⁻¹` against the product majorant
`∑_{(j,d)} x_j⁻¹ 2^{−d} = 2 ∑_j x_j⁻¹`; the converse direction is the
subfamily bound along the injection `j ↦ t_j`.

## Exact correspondence to the filed row

| filed L683 phrase | kernel rendering |
|---|---|
| positive T-orbit of `n` | `collatzT^[·] n` with `1 ≤ n` (`Core/Maps.lean`) |
| its odd points `x_p`, Syracuse form | `oddPointValue n j = ((syracuse^[j] (oddPart n) : ℕ) : ℝ)` (70.5 connector) |
| `sum_p 1/x_p < infinity` | `Summable (fun j => (oddPointValue n j)⁻¹)` |
| the full actual-orbit reciprocal sum | `Summable (tOrbitReciprocal n)`, `tOrbitReciprocal n k = ((collatzT^[k] n : ℕ) : ℝ)⁻¹` |
| "and in fact ... converges" | the `←` direction of `summable_tOrbitReciprocal_iff_oddPointValues` |

The divergence hypothesis of the filed row is **not** consumed: the
equivalence is unconditional on positive starts, which is strictly stronger
than the filed sentence needs and cannot overstate it.

## Boundaries

- No summability of either series is proved anywhere in this module. It is an
  equivalence, exactly like the connector's reindex bridge.
- It does not prove L683, GT6Census, or any Garcia–Tal estimate, and it
  imports none of the leaf's territory.
- It asserts no tier. The kernel triple is necessary, not sufficient; the
  whole-statement fidelity audit is root-commissioned and separate.

## Verification record (this seat, re-runnable)

- `tmp/converge/scratch/regate2/`: both modules installed at their proposed
  paths in a purged copy-on-write clone; `lake build` over 8772 jobs;
  `lake exe audit --check` against the TRACKED manifest first (staleness
  control), then `--emit` + `--check`.
- `tmp/converge/scratch/probes/FullOrbitProbe.lean`: hand transcriptions with
  every definition unfolded to `collatzT` / `syracuse` / `oddPart`; the
  `GarciaTalFloor`-collapse form; `#eval` of the block index and orbit for
  `n = 96` and `n = 703`; two `decide +kernel` certificates of the block value
  law over `k < 21` (start 96, which falls into the 1→2→1 cycle) and `k < 12`
  (start 703); `#print axioms` for all fourteen declarations.
- `tmp/converge/scratch/probes/NegFullOrbit{Damping,Direction,Harmonic}.lean`:
  three negative controls (damping `1/3`, reversed exponent `k − t_j`,
  harmonic right-hand side), each rejected with a printed two-sided type
  mismatch.
