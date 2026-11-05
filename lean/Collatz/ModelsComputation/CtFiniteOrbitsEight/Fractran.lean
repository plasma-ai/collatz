import Collatz.ModelsComputation.CtFiniteOrbitsEight.FractranRobust

/-!
# Totality reduces to uniform FRACTRAN halting

Part of the eight-generator fragment (`Statement.lean`), in
`namespace Collatz.CtFiniteOrbits`, no claim surface. `tot_to_fractran`
replaces the premise the source page
`wiki/research/models_computation/ct_finite_orbits/eight_generators` takes from
Endrullis, Grabmayer and Hendriks (their Theorem 2.2): a computable family of
well-formed FRACTRAN programs, the program of `c` halting from every positive
integer exactly when `c` is a total code.

The program of `c` is the compiled wrapper `compile (m + 4) (wrap U m c)` of
one universal register machine `U` (`exists_univ`) whose registers lie below
`m = regBound U`. The wrapper halts from every configuration exactly when `c`
is total (`wrap_halts_iff`), and its compiled program halts from every
positive integer exactly when the wrapper halts from every configuration
(`uniformHalt_compile`). Only one fraction depends on `c`, its numerator
carrying the factor `pr 0 ^ c`, so the family is primitive recursive.
-/

namespace Collatz.CtFiniteOrbits

open Collatz.CtCycleFiniteness Function

namespace Conway

/-- A bound above every register of `U`, above `2`. -/
def regBound (U : RProg) : ℕ := (U.map RInstr.reg).foldr max 2 + 1

lemma le_foldr_max (l : List ℕ) (d : ℕ) : d ≤ l.foldr max d ∧ ∀ x ∈ l, x ≤ l.foldr max d := by
  induction l with
  | nil => simp
  | cons a l ih =>
    simp only [List.foldr_cons, List.mem_cons, forall_eq_or_imp]
    exact ⟨ih.1.trans (le_max_right _ _), le_max_left _ _,
      fun x hx => (ih.2 x hx).trans (le_max_right _ _)⟩

lemma two_lt_regBound (U : RProg) : 2 < regBound U := by
  have := (le_foldr_max (U.map RInstr.reg) 2).1
  simp only [regBound]
  omega

lemma reg_lt_regBound (U : RProg) : ∀ ι ∈ U, ι.reg < regBound U := by
  intro ι hι
  have := (le_foldr_max (U.map RInstr.reg) 2).2 ι.reg (List.mem_map_of_mem hι)
  simp only [regBound]
  omega

/-- The compiled wrapper: fixed fractions around the one fraction that
depends on `c`. -/
lemma compile_wrap (U : RProg) (m : ℕ) : ∃ A B : FracProg, ∃ u : ℕ × ℕ, ∃ a p d : ℕ,
    ∀ c, compile (m + 4) (wrap U m c) = A ++ (u :: (a * p ^ c, d) :: B) := by
  set Pre : CProg := (List.range U.length).map (fun q => CInstr.dec m (U.length + 1 + q) (stR U)) ++
    (CInstr.halt :: (U.map ofR ++ ((restart₁ m).code (stR U) (stA U m)).map ofR)) with hPre
  set Post : CProg := ((restart₂ m).code (stB U m) 0).map ofR with hPost
  have hw : ∀ c, wrap U m c = Pre ++ CInstr.add 0 c (stB U m) :: Post := by
    intro c
    simp [wrap, hPre, hPost, List.append_assoc]
  have hK : ∀ c, (wrap U m c).length = (wrap U m 0).length := fun c => by
    rw [length_wrap, length_wrap]
  refine ⟨cleanup (m + 4) (wrap U m 0).length ++ blocks (m + 4) 0 Pre,
    blocks (m + 4) (Pre.length + 1) Post,
    (pr (m + 4 + 2 * Pre.length), pr (m + 4 + 2 * Pre.length + 1)),
    pr (m + 4 + 2 * stB U m + 1), pr 0, pr (m + 4 + 2 * Pre.length), fun c => ?_⟩
  rw [compile, hK c, hw c, blocks_append, blocks]
  simp [stateFracs, instrFracs, List.append_assoc]

end Conway

open Conway

/-- A computable family of well-formed FRACTRAN programs, the program of `c`
halting from every positive integer exactly when `c` is a total code. -/
theorem tot_to_fractran : ∃ F : ℕ → FracProg, Computable F ∧
    ∀ c, (F c).WF ∧ (UniformHalt (F c) ↔ c ∈ Tot) := by
  obtain ⟨U, -, hUt, hU⟩ := exists_univ
  have hUr := reg_lt_regBound U
  have hm := two_lt_regBound U
  set m := regBound U
  refine ⟨fun c => compile (m + 4) (wrap U m c), ?_, fun c => ⟨compile_pos _ _, ?_⟩⟩
  · obtain ⟨A, B, u, a, p, d, hF⟩ := compile_wrap U m
    have hpow : Primrec₂ ((· ^ ·) : ℕ → ℕ → ℕ) := Primrec₂.unpaired'.1 Nat.Primrec.pow
    rw [show (fun c => compile (m + 4) (wrap U m c)) = fun c => A ++ (u :: (a * p ^ c, d) :: B)
      from funext hF]
    exact (Primrec.list_append.comp (Primrec.const A) (Primrec.list_cons.comp (Primrec.const u)
      (Primrec.list_cons.comp (Primrec.pair (Primrec.nat_mul.comp (Primrec.const a)
        (hpow.comp (Primrec.const p) Primrec.id)) (Primrec.const d)) (Primrec.const B)))).to_comp
  · rw [uniformHalt_compile (wrap_WF hUt hUr hm), ← wrap_halts_iff hUt hUr hm hU]
    constructor
    · intro h s v
      by_cases hs : s < (wrap U m c).length
      · exact h s hs v
      · refine ⟨1, ?_⟩
        rw [iter_one]
        simp [CProg.step, List.getElem?_eq_none (show (wrap U m c).length ≤ s by omega)]
    · intro h s _ v
      exact h s v

end Collatz.CtFiniteOrbits
