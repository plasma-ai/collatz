import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Truncation

/-!
# L715 support: Syracuse.TruncatedValuationPacking

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Syracuse/TruncatedValuationPacking.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Packing truncated valuation tuples

This file gives the strict finite packer used by the Proposition 1.9 route.
Lists of the wrong length or of total weight at least the cutoff are sent to
the overflow value `none`.
-/

namespace Collatz.L715.Tao

private theorem taoTupleWeight_eq_map_sum (as : List ℕ+) :
    taoTupleWeight as = (as.map fun a : ℕ+ => (a : ℕ)).sum := by
  unfold taoTupleWeight
  rw [List.bind_eq_flatMap]
  rw [show List.map (fun a : ℕ => a)
        (List.flatMap (fun a : ℕ+ => pure (a : ℕ)) as) =
      List.flatMap (fun a : ℕ+ => pure (a : ℕ)) as by
    exact List.map_id _]
  rw [show List.flatMap (fun a : ℕ+ => pure (a : ℕ)) as =
      List.map (fun a : ℕ+ => (a : ℕ)) as by
    simpa [Function.comp_def] using
      List.flatMap_pure_eq_map (fun a : ℕ+ => (a : ℕ)) as]

namespace BoundedValuationTuple

private noncomputable def getLength {n : ℕ} (as : List ℕ+)
    (hlen : as.length = n) : Fin n → ℕ+ :=
  fun i => as.get (Fin.cast hlen.symm i)

private theorem ofFn_getLength {n : ℕ} (as : List ℕ+)
    (hlen : as.length = n) :
    List.ofFn (getLength as hlen) = as := by
  subst n
  unfold getLength
  simpa only [Fin.cast_eq_self] using List.ofFn_get as

private theorem exists_toList_eq {n M : ℕ} (as : List ℕ+)
    (hlen : as.length = n) (hweight : taoTupleWeight as < M) :
    ∃ v : BoundedValuationTuple n M, toList v = as := by
  let f : Fin n → ℕ+ := getLength as hlen
  have hf : List.ofFn f = as := ofFn_getLength as hlen
  let g : Fin n → PNatBelow M := fun i => by
    have hmem : f i ∈ as := by
      rw [← hf]
      simp
    have hmemNat : (f i : ℕ) ∈ as.map (fun a : ℕ+ => (a : ℕ)) :=
      List.mem_map.mpr ⟨f i, hmem, rfl⟩
    have hle : (f i : ℕ) ≤ taoTupleWeight as := by
      rw [taoTupleWeight_eq_map_sum]
      exact List.le_sum_of_mem hmemNat
    exact ⟨⟨(f i : ℕ), hle.trans_lt hweight⟩, (f i).2⟩
  have hgweight : (Finset.univ.sum fun i =>
      (PNatBelow.toPNat (g i) : ℕ)) < M := by
    change (Finset.univ.sum fun i => (f i : ℕ)) < M
    have hmap : List.ofFn (fun i => (f i : ℕ)) =
        as.map (fun a : ℕ+ => (a : ℕ)) := by
      simpa [Function.comp_def] using
        congrArg (List.map fun a : ℕ+ => (a : ℕ)) hf
    calc
      (Finset.univ.sum fun i => (f i : ℕ)) =
          (List.ofFn (fun i => (f i : ℕ))).sum := List.sum_ofFn.symm
      _ = (as.map fun a : ℕ+ => (a : ℕ)).sum := congrArg List.sum hmap
      _ = taoTupleWeight as := (taoTupleWeight_eq_map_sum as).symm
      _ < M := hweight
  let v : BoundedValuationTuple n M := ⟨g, hgweight⟩
  refine ⟨v, ?_⟩
  change List.ofFn (fun i => PNatBelow.toPNat (g i)) = as
  change List.ofFn f = as
  exact hf

/-- Pack a list of the correct length and strict total weight into a bounded tuple. -/
noncomputable def ofList {n M : ℕ} (as : List ℕ+)
    (hlen : as.length = n) (hweight : taoTupleWeight as < M) :
    BoundedValuationTuple n M :=
  Classical.choose (exists_toList_eq as hlen hweight)

@[simp] theorem toList_ofList {n M : ℕ} (as : List ℕ+)
    (hlen : as.length = n) (hweight : taoTupleWeight as < M) :
    toList (ofList as hlen hweight) = as :=
  Classical.choose_spec (exists_toList_eq as hlen hweight)


end BoundedValuationTuple


end Collatz.L715.Tao
