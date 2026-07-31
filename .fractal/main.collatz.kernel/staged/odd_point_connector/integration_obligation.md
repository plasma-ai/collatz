70.5

# Integration obligation: connector vs. L683 reduction draft

**Status: verified collision, with the exact reconciliation.** ATTACK's
summary names this obligation; this note settles it mechanically so RESOLVE /
REVIEW / the `l683o3` leaf do not have to re-derive it.

## The collision, checked byte-for-byte

The staged L683 reduction draft
(`tmp/resolve/prev/70.3-run/promote/l683o3_seed_amendment/L683QualitativeTarget.lean`,
671 lines) and the 70.5 connector
(`tmp/attack/candidate/OddPointExtraction.lean`) both declare, in the plain
`Collatz` namespace:

| declaration | draft | connector | comparison |
|---|---|---|---|
| `TOrbitDiverges` | line 39 | line 16 | **textually identical** (definition and doc comment) |
| `OddTOrbitTime` | line 43 | line 20 | **textually identical** |
| `tOrbitReciprocal` | line 47 | line 24 | **textually identical** |
| orbit injectivity from divergence | `orbit_injective_of_tendsto_atTop` (line 75) | `orbit_injective_of_tendsto_atTop_plain` (line 337) | **identical statement and proof body, differing only in the name** |

Checked by extracting each block from both files and comparing strings
(script inline in the convergence record, §4): the first three compare equal
character-for-character; the fourth compares equal after normalizing
whitespace and the single name.

Both modules therefore **cannot be installed unchanged**: Lean rejects the
duplicate declarations in one namespace.

## The reconciliation (recommended shape)

The connector lands first (it is the 70.5 product and carries no leaf
dependency). Therefore:

1. `L683QualitativeTarget.lean` — whenever it lands — **deletes** its four
   declarations above and adds
   `import Collatz.G2Divergence.OddPointExtraction`.
2. Its single use-site rename: `orbit_injective_of_tendsto_atTop` →
   `orbit_injective_of_tendsto_atTop_plain` (the connector's name). No other
   edit is implied: `GarciaTalFloor`, `SynchronouslyCollides`, the majorants,
   `GT6Dyadic`, `GT6Census`, and every theorem body keep their current
   meaning, because the imported definitions are the same terms.
3. Nothing in the connector changes.

An equally valid inversion (rename the connector's lemma to the draft's
name before landing) is available while the connector is unlanded; the point
is that the reconciliation is a **pure deletion plus one identifier**, not a
mathematical merge.

## The payoff, once both land

The draft's filed-content predicate is

```lean
def GarciaTalFloor : Prop :=
  ∀ n : ℕ, 1 ≤ n → TOrbitDiverges n →
    Summable (fun k : OddTOrbitTime n => tOrbitReciprocal n k.1) ∧
    Summable (tOrbitReciprocal n)
```

With `Collatz/G2Divergence/OddPointFullOrbit.lean` (this seat's addition)
imported, its second conjunct is a **theorem-level corollary** of the first:

```lean
(summable_tOrbitReciprocal_iff_oddTimes hn).2 hOddTimes
```

so `GarciaTalFloor` is equivalent to the odd-point-only statement. The
practical consequence for the `l683o3` leaf: a GT6-style census bound needs
to control **only** the odd-point (equivalently odd-time) reciprocal mass.
The draft's own full-orbit derivation (`garciaTalFloor_of_gt6`, via the
dyadic majorant over all times) remains valid but is no longer load-bearing
for the filed sentence's second half.

This does not weaken the leaf's task in the direction that matters (someone
still has to prove the odd-point estimate), and it does not touch
`GT6Dyadic` / `GT6Census`.
