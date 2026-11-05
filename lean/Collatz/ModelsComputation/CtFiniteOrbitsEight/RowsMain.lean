import Collatz.ModelsComputation.CtFiniteOrbitsEight.RowsMacro

/-!
# Finite components of the seven rows and the mask map

Part of the eight-generator fragment (`Statement.lean`), in
`namespace Collatz.CtFiniteOrbits`, auxiliary declarations in
`Collatz.CtFiniteOrbits.SevenRows`, no claim surface. The source page's
Section 10: for even `M ≥ 2` and `d ≥ 2`, every component of the undirected
graph of `rows M d` is finite exactly when the bounded mask map terminates
(`allComponentsFinite_rows_iff`).

* If the mask map terminates, every forward path ends
  (`halts_of_maskTerminates`): it ends or reaches a restart, whose target is
  canonical; a canonical mask above `2 M` dies, and a bounded one runs the
  mask map, whose termination is the induction. With more reserve the same path
  is followed further (`halts_of_halts_bump`), so the reserve is no constraint.
  Determinism and the clock then make every intended-sector component finite,
  and the other sectors have finite components anyway.
* If the mask map runs forever from `(A, N)`, the canonical configuration with
  reserve `a N` reaches canonical configurations of every later macro state
  with rising clocks, so its component is infinite.
-/

namespace Collatz.CtFiniteOrbits

open Collatz.CtCycleFiniteness Relation

namespace SevenRows

variable {M d : ℕ}

lemma halts_of_reach {x y : Fin 11 → ℕ} (h : Reach M d x y) (hy : Halts (Edge (rows M d)) y) :
    Halts (Edge (rows M d)) x := by
  obtain ⟨z, hz, hend⟩ := hy
  exact ⟨z, h.trans hz, hend⟩

lemma bump_cfg {N Y Z W Q V E T k : ℕ} :
    bump (cfg M d N Y Z W Q V E T) k = cfg M d N Y Z W Q V (E + k) T := by
  funext i
  fin_cases i <;> simp [bump, cfg]

/-- In the intended sector, it suffices that forward paths end from all
large reserves. -/
lemma halts_of_large_reserve (hd : 1 ≤ d) {N Y Z W Q V T E₀ : ℕ} (hY : Y ≤ M + 1)
    (hV : V ≤ d - 1) (h : ∀ E, E₀ ≤ E → Halts (Edge (rows M d)) (cfg M d N Y Z W Q V E T))
    (E : ℕ) : Halts (Edge (rows M d)) (cfg M d N Y Z W Q V E T) := by
  have h' := h (E + E₀) (by omega)
  rw [← bump_cfg] at h'
  exact halts_of_halts_bump hd (intended_cfg hY hV) E₀ h'

/-! ### The mask map -/

lemma maskStep_eq_some {A N A' N' : ℕ} (h : maskStep M d (A, N) = some (A', N')) :
    ∃ r, maskPick d A N = some r ∧ A' = M + A / 2 ^ r - 1 ∧ N' = (d + r) * N / d := by
  unfold maskStep at h
  cases hr : maskPick d A N with
  | none => simp [hr] at h
  | some r =>
    simp only [hr, Option.map_some, Option.some.injEq, Prod.mk.injEq] at h
    exact ⟨r, rfl, h.1.symm, h.2.symm⟩

/-- The next macro state is again an even mask in `[M, 2 M]` with positive
input, and its canonical `Z` is the one restart leaves. -/
lemma next_state (hM : Even M) (hd : 1 ≤ d) {A N r : ℕ} (hA2 : A ≤ 2 * M) (hAe : Even A)
    (hN : 1 ≤ N) (hr : maskPick d A N = some r) :
    Even (M + A / 2 ^ r - 1) ∧ M ≤ M + A / 2 ^ r - 1 ∧ M + A / 2 ^ r - 1 ≤ 2 * M ∧
      1 ≤ (d + r) * N / d ∧ (M + A / 2 ^ r - 1 - M) / 2 = (A / 2 ^ r - 1) / 2 := by
  obtain ⟨-, ⟨hbit, -⟩, -⟩ := maskPick_eq_some hr
  have hr1 : 1 ≤ r := by
    by_contra h0
    obtain rfl : r = 0 := by omega
    rw [Nat.testBit_zero, decide_eq_true_iff] at hbit
    obtain ⟨i, rfl⟩ := hAe
    omega
  have hle : A / 2 ^ r ≤ A / 2 :=
    Nat.div_le_div_left (Nat.le_self_pow (by omega) 2) (by norm_num)
  have hN' : 1 ≤ (d + r) * N / d :=
    (Nat.le_div_iff_mul_le (by omega)).2 (by nlinarith)
  rw [Nat.testBit_eq_decide_div_mod_eq, decide_eq_true_iff] at hbit
  generalize A / 2 ^ r = m at hbit hle ⊢
  obtain ⟨j, rfl⟩ := hM
  exact ⟨⟨j + (m - 1) / 2, by omega⟩, by omega, by omega, hN', by omega⟩

/-! ### Termination gives finite components -/

/-- From a canonical configuration of an even mask `A ≥ M`, every forward path
ends when the mask map terminates. -/
lemma halts_canonical (hM : Even M) (hd : 2 ≤ d) (hMT : MaskTerminates M d) {A N : ℕ}
    (hAe : Even A) (hA : M ≤ A) (hN : 1 ≤ N) (E T : ℕ) :
    Halts (Edge (rows M d)) (cfg M d N (M + 1) ((A - M) / 2) 0 0 0 E T) := by
  by_cases hA2 : A ≤ 2 * M
  · obtain ⟨n, hn⟩ := hMT A N hAe hA hA2 hN
    induction n generalizing A N E T with
    | zero => simp at hn
    | succ n ih =>
      refine halts_of_large_reserve (E₀ := aRate M * N) (by omega) le_rfl (Nat.zero_le _)
        (fun E hE => ?_) E
      rw [iter_succ'] at hn
      cases hstep : maskStep M d (A, N) with
      | none =>
        have hr : maskPick d A N = none := by simpa [maskStep] using hstep
        exact macro_none hM hd hA hA2 hAe hN hr hE
      | some p =>
        obtain ⟨A', N'⟩ := p
        rw [hstep] at hn
        obtain ⟨r, hr, rfl, rfl⟩ := maskStep_eq_some hstep
        obtain ⟨hAe', hA', hA2', hN', hZ⟩ := next_state hM (by omega) hA2 hAe hN hr
        obtain ⟨E', T', hE', -, h⟩ := macro_some hM hd hA hA2 hAe hN hr hE
        rw [← hZ] at h
        exact halts_of_reach h (ih hAe' hA' hN' E' T' hA2' hn)
  · exact halts_of_large_reserve (E₀ := 4 * N + M) (by omega) le_rfl (Nat.zero_le _)
      (fun E hE => macro_big hM hd (by omega) hAe hN hE) E

/-- When the mask map terminates, every forward path ends. -/
theorem halts_of_maskTerminates (hM : Even M) (hd : 2 ≤ d) (hMT : MaskTerminates M d)
    (c : Fin 11 → ℕ) : Halts (Edge (rows M d)) c := by
  obtain ⟨c', hcc', hc' | hc'⟩ := reach_restart_or_halts (M := M) (d := d) c
  · obtain ⟨c₀, h⟩ := hc'
    obtain ⟨hD, hc⟩ := restart_target h
    refine halts_of_reach hcc' ?_
    have hA : (M + 2 * c' 2 - M) / 2 = c' 2 := by omega
    rw [hc, ← hA]
    exact halts_canonical hM hd hMT (by obtain ⟨j, rfl⟩ := hM; exact ⟨j + c' 2, by omega⟩)
      (by omega) hD _ _
  · exact ⟨c', hcc', hc'⟩

/-- When the mask map terminates, every component is finite. -/
theorem allComponentsFinite_of_maskTerminates (hM : Even M) (hd : 2 ≤ d)
    (hMT : MaskTerminates M d) : AllComponentsFinite (rows M d) := by
  intro c
  by_cases hc : Intended M d c
  · exact finite_component_of_halts (S := {c | Intended M d c}) (clock := fun c => c 10)
      (fun x y hx hxy =>
        hxy.elim (intended_of_edge (by omega) hx) (intended_of_edge' (by omega) hx))
      (fun x y y' hx => edge_det hx) (fun x y ⟨ρ, hρ, h⟩ => fires_clock hρ h) (finite_pred _) hc
      (halts_of_maskTerminates hM hd hMT c)
  · exact finite_component_of_not_intended (by omega) hc

/-! ### A run that never stops gives an infinite component -/

/-- When the mask map runs forever from some state, some component is infinite. -/
theorem not_allComponentsFinite (hM : Even M) (hd : 2 ≤ d) (h : ¬MaskTerminates M d) :
    ¬AllComponentsFinite (rows M d) := by
  simp only [MaskTerminates, not_forall] at h
  obtain ⟨A, N, hAe, hA, hA2, hN, hs⟩ := h
  -- the canonical configuration of `(A, N)` with reserve `a N` reaches canonical
  -- configurations of later macro states at every clock
  have key : ∀ n, ∃ A' N' E' T', Even A' ∧ M ≤ A' ∧ A' ≤ 2 * M ∧ 1 ≤ N' ∧
      ¬Stops (maskStep M d) (A', N') ∧ aRate M * N' ≤ E' ∧ n ≤ T' ∧
      Reach M d (cfg M d N (M + 1) ((A - M) / 2) 0 0 0 (aRate M * N) 0)
        (cfg M d N' (M + 1) ((A' - M) / 2) 0 0 0 E' T') := by
    intro n
    induction n with
    | zero => exact ⟨A, N, _, 0, hAe, hA, hA2, hN, hs, le_rfl, le_rfl, ReflTransGen.refl⟩
    | succ n ih =>
      obtain ⟨A', N', E', T', hAe', hA', hA2', hN', hs', hE', hT', h'⟩ := ih
      cases hstep : maskStep M d (A', N') with
      | none => exact absurd ⟨1, by rw [iter_one]; exact hstep⟩ hs'
      | some p =>
        obtain ⟨A'', N''⟩ := p
        have hs'' : ¬Stops (maskStep M d) (A'', N'') := fun hs'' =>
          hs' (stops_of_iter (maskStep M d) (n := 1) (by rw [iter_one]; exact hstep) hs'')
        obtain ⟨r, hr, rfl, rfl⟩ := maskStep_eq_some hstep
        obtain ⟨hAe'', hA'', hA2'', hN'', hZ⟩ := next_state hM (by omega) hA2' hAe' hN' hr
        obtain ⟨E'', T'', hE'', hT'', h''⟩ := macro_some hM hd hA' hA2' hAe' hN' hr hE'
        rw [← hZ] at h''
        exact ⟨_, _, E'', T'', hAe'', hA'', hA2'', hN'', hs'', hE'', by omega, h'.trans h''⟩
  intro hfin
  obtain ⟨B, hB⟩ := ((hfin (cfg M d N (M + 1) ((A - M) / 2) 0 0 0 (aRate M * N) 0)).image
    (fun c => c 10)).bddAbove
  obtain ⟨A', N', E', T', -, -, -, -, -, -, hT', h'⟩ := key (B + 1)
  have := hB (Set.mem_image_of_mem (fun c => c 10)
    (show _ ∈ component (rows M d) _ from ReflTransGen.mono (fun a b h => Or.inl h) _ _ h'))
  simp [cfg] at this
  omega

end SevenRows

open SevenRows

/-- The seven rows have only finite components exactly when the bounded mask
map terminates. -/
theorem allComponentsFinite_rows_iff {M d : ℕ} (hM : Even M) (_hM2 : 2 ≤ M) (hd : 2 ≤ d) :
    AllComponentsFinite (rows M d) ↔ MaskTerminates M d :=
  ⟨fun h => by_contra fun h' => not_allComponentsFinite hM hd h' h,
    allComponentsFinite_of_maskTerminates hM hd⟩

end Collatz.CtFiniteOrbits
