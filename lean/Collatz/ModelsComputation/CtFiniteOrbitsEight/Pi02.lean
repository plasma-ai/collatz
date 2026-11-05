import Collatz.ModelsComputation.CtFiniteOrbitsEight.Statement

/-!
# Totality is Π⁰₂-complete

Part of the eight-generator fragment (`Statement.lean`), in
`namespace Collatz.CtFiniteOrbits`, no claim surface. `tot_isPi02Complete`:
the set `Tot` of codes of total partial recursive functions is `Π⁰₂`
(`tot_isPi02`: the code `c` halts on `n` exactly when some bounded evaluation
`evaln k c n` returns) and `Π⁰₂`-hard (`tot_isPi02Hard`: for a `Π⁰₂` set
`∀ a, ∃ b, R (n, a, b)`, the search `m ↦ μ b. R (m.unpair.1, m.unpair.2, b)` is
partial recursive with some code `c₀`, and the s-m-n map `n ↦ curry c₀ n` is a
computable reduction to `Tot`).
-/

namespace Collatz.CtFiniteOrbits

open Nat.Partrec (Code)
open Encodable Denumerable

/-- Membership in `Tot` is `∀ n, ∃ k`, a bounded evaluation of the code
returning. -/
theorem tot_isPi02 : IsPi02 Tot := by
  refine ⟨fun p => (Code.evaln p.2.2 (ofNat Code p.1) p.2.1).isSome, ?_, ?_⟩
  · -- the bounded evaluation is primitive recursive
    have he : Primrec fun p : ℕ × ℕ × ℕ => Code.evaln p.2.2 (ofNat Code p.1) p.2.1 :=
      Code.primrec_evaln.comp (Primrec.pair (Primrec.pair (Primrec.snd.comp Primrec.snd)
        ((Primrec.ofNat Code).comp Primrec.fst)) (Primrec.fst.comp Primrec.snd))
    exact PrimrecPred.computablePred
      (Primrec.primrecPred ((Primrec.option_isSome.comp he).of_eq fun _ => by simp))
  · intro c
    refine forall_congr' fun n => ?_
    rw [Part.dom_iff_mem]
    constructor
    · rintro ⟨y, hy⟩
      obtain ⟨k, hk⟩ := Code.evaln_complete.1 hy
      exact ⟨k, Option.isSome_iff_exists.2 ⟨y, hk⟩⟩
    · rintro ⟨k, hk⟩
      obtain ⟨y, hy⟩ := Option.isSome_iff_exists.1 hk
      exact ⟨y, Code.evaln_complete.2 ⟨k, hy⟩⟩

/-- Every `Π⁰₂` set of naturals reduces to `Tot` through the s-m-n map. -/
theorem tot_isPi02Hard : IsPi02Hard Tot := by
  rintro T ⟨R, ⟨_, hR⟩, hT⟩
  -- the search for a witness `b`, with `n` and `a` paired into one input
  have hd : Computable fun q : ℕ × ℕ => decide (R (q.1.unpair.1, q.1.unpair.2, q.2)) :=
    hR.comp (Primrec.pair (Primrec.fst.comp (Primrec.unpair.comp Primrec.fst))
      (Primrec.pair (Primrec.snd.comp (Primrec.unpair.comp Primrec.fst)) Primrec.snd)).to_comp
  have hg : Partrec fun m : ℕ =>
      Nat.rfind fun b => Part.some (decide (R (m.unpair.1, m.unpair.2, b))) :=
    Partrec.rfind hd.partrec
  obtain ⟨c₀, hc₀⟩ := Code.exists_code.1 (Partrec.nat_iff.1 hg)
  refine ⟨fun n => encode (Code.curry c₀ n),
    (Primrec.encode.comp (Code.primrec₂_curry.comp (Primrec.const c₀) Primrec.id)).to_comp,
    fun n => ?_⟩
  rw [hT n]
  refine forall_congr' fun a => ?_
  rw [ofNat_encode, Code.eval_curry, hc₀]
  simp only [Nat.unpair_pair]
  constructor
  · rintro ⟨b, hb⟩
    exact Nat.rfind_dom.2 ⟨b, by simpa using hb, fun _ => trivial⟩
  · intro h
    obtain ⟨b, hb, -⟩ := Nat.rfind_dom.1 h
    exact ⟨b, by simpa using hb⟩

/-- Totality is `Π⁰₂`-complete. -/
theorem tot_isPi02Complete : IsPi02Complete Tot :=
  ⟨tot_isPi02, tot_isPi02Hard⟩

end Collatz.CtFiniteOrbits
