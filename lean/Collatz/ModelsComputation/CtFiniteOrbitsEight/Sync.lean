import Collatz.ModelsComputation.CtFiniteOrbitsEight.SyncTail

/-!
# Uniform halting of the mask program forces termination of the mask map

Part of the eight-generator fragment (`Statement.lean`), in
`namespace Collatz.CtFiniteOrbits`, no claim surface. Section 5 ("Uniform
synchronization of the positive mask") of the source page
`wiki/research/models_computation/ct_finite_orbits/eight_generators`, with
Sections 3 and 4 packaged as `SyncHyps`: if the FRACTRAN program `maskProg M d`
halts from every positive integer, the mask map terminates from every even
mask `A` with `M ≤ A ≤ 2 M` and every positive `N` (`sync_tail`).

An infinite mask run keeps `A` even and at most `2 M` and `N` positive, so
every accepted offset lies in `[1, H + 1]` (`maskStep_inv`). The phase count never
increases and drops at every offset outside `pres`, so on a tail it is
constant and every accepted offset is in `pres`. On that tail the run
synchronizes (`sync_eventually`): every accepted offset is a set bit of `M`
and every set bit of `M` is a set bit of the mask, so each step takes the
least applicable fraction of `maskProg M d` (`fracStep_maskProg`), and the
FRACTRAN run from a positive integer is infinite.
-/

namespace Collatz.CtFiniteOrbits

open Collatz.CtCycleFiniteness

/-! ### Infinite runs -/

/-- A run that never stops is a sequence of successful steps. -/
lemma sync_exists_run {α : Type*} {f : α → Option α} {a : α} (h : ¬ Stops f a) :
    ∃ s : ℕ → α, s 0 = a ∧ ∀ n, f (s n) = some (s (n + 1)) := by
  have hsome : ∀ n, ∃ b, iter f n a = some b := by
    intro n
    cases hn : iter f n a with
    | none => exact absurd ⟨n, hn⟩ h
    | some b => exact ⟨b, rfl⟩
  choose s hs using hsome
  refine ⟨s, by simpa using (hs 0).symm, fun n => ?_⟩
  have := hs (n + 1)
  rw [iter_succ, hs n] at this
  exact this

/-- A sequence of successful steps is a run that never stops. -/
lemma sync_not_stops {α : Type*} {f : α → Option α} {s : ℕ → α}
    (h : ∀ n, f (s n) = some (s (n + 1))) : ¬ Stops f (s 0) := by
  have hiter : ∀ n, iter f n (s 0) = some (s n) := by
    intro n
    induction n with
    | zero => rfl
    | succ n ih => rw [iter_succ, ih]; exact h n
  rintro ⟨n, hn⟩
  rw [hiter n] at hn
  cases hn

/-! ### The selection rule -/

/-- `maskPick` returns the least set bit of `A` whose fraction applies. -/
lemma maskPick_eq_some_iff {d A N r : ℕ} :
    maskPick d A N = some r ↔ A.testBit r = true ∧ d ∣ (d + r) * N ∧
      ∀ g < r, A.testBit g = true → ¬ d ∣ (d + g) * N := by
  rw [maskPick, List.find?_range_eq_some]
  simp only [Bool.and_eq_true, decide_eq_true_eq, List.mem_range, Bool.not_and,
    Bool.or_eq_true, Bool.not_eq_eq_eq_not, Bool.not_true, decide_eq_false_iff_not]
  constructor
  · rintro ⟨⟨h1, h2⟩, -, h3⟩
    refine ⟨h1, h2, fun g hg hgA => ?_⟩
    rcases h3 g hg with h | h
    · rw [h] at hgA; cases hgA
    · exact h
  · rintro ⟨h1, h2, h3⟩
    refine ⟨⟨h1, h2⟩, ?_, fun g hg => ?_⟩
    · have h2r := Nat.ge_two_pow_of_testBit h1
      have hsz := Nat.lt_size_self A
      exact (Nat.pow_lt_pow_iff_right (by norm_num)).1 (lt_of_le_of_lt h2r hsz)
    · by_cases hgA : A.testBit g = true
      · exact Or.inr (h3 g hg hgA)
      · exact Or.inl (by simpa using hgA)

/-- One FRACTRAN step of the mask program applies the least applicable set bit
of `M`. -/
lemma fracStep_maskProg (M d N : ℕ) :
    fracStep (maskProg M d) N = (maskPick d M N).map fun r => (d + r) * N / d := by
  rw [fracStep, maskProg, List.find?_map, List.find?_filter, Option.map_map, maskPick]
  congr 1
  congr 1
  funext a
  simp

/-! ### Invariants of the mask run -/

/-- One mask step keeps `A` even and at most `2 M` and `N` positive, and accepts an
offset in `[1, H + 1]`. -/
lemma maskStep_inv {M d H A N r : ℕ} (hd : 0 < d) (hM : M % 2 = 0) (hMH : M < 2 ^ (H + 1))
    (hAe : A % 2 = 0) (hA2 : A ≤ 2 * M) (hN : 0 < N)
    (hr : maskPick d A N = some r) :
    1 ≤ r ∧ r ≤ H + 1 ∧ (M + A / 2 ^ r - 1) % 2 = 0 ∧
      M + A / 2 ^ r - 1 ≤ 2 * M ∧ 0 < (d + r) * N / d := by
  obtain ⟨hbit, hdvd, -⟩ := maskPick_eq_some_iff.1 hr
  have hr1 : 1 ≤ r := by
    rcases Nat.eq_zero_or_pos r with h0 | h0
    · rw [h0, Nat.testBit_zero] at hbit
      simp [hAe] at hbit
    · exact h0
  have hrH : r ≤ H + 1 := by
    have h2r := Nat.ge_two_pow_of_testBit hbit
    have : 2 ^ r < 2 ^ (H + 2) := by rw [pow_succ]; omega
    have := (Nat.pow_lt_pow_iff_right (by norm_num)).1 this
    omega
  have hodd : A / 2 ^ r % 2 = 1 := by
    have := hbit
    rw [testBit_eq_div_two_pow, decide_eq_true_eq] at this
    exact this
  have hle : A / 2 ^ r ≤ A / 2 := Nat.div_le_div_left
    (by calc 2 = 2 ^ 1 := by norm_num
          _ ≤ 2 ^ r := Nat.pow_le_pow_right (by norm_num) hr1) (by norm_num)
  have hN' : N ≤ (d + r) * N / d := by
    rw [Nat.le_div_iff_mul_le hd]
    nlinarith
  generalize A / 2 ^ r = X at hodd hle ⊢
  exact ⟨hr1, hrH, by omega, by omega, by omega⟩

/-! ### The theorem -/

/-- Section 5: under the separation and phase hypotheses `SyncHyps`, uniform
halting of the mask program forces termination of the mask map. -/
theorem sync_tail {M d H : ℕ} {pres : ℕ → Prop} {Φ : ℕ → ℕ}
    (h : SyncHyps M d H pres Φ) (hP : UniformHalt (maskProg M d)) : MaskTerminates M d := by
  obtain ⟨hd, hMbits, hH, hMlt, hpres, hsep, hphase⟩ := h
  have hMp : ∀ g, M.testBit g = true → pres g := fun g hg => (hMbits g hg).2
  have hp2 : ∀ x, pres x → 2 ≤ x := fun x hx => (hpres x hx).1
  have hMe : M % 2 = 0 := sync_M_even hMp hp2
  intro A N hAe _ hA2 hN
  by_contra hns
  obtain ⟨s, hs0, hs⟩ := sync_exists_run hns
  -- the accepted offsets of the run
  have hstep : ∀ n, ∃ r, maskPick d (s n).1 (s n).2 = some r ∧
      s (n + 1) = (M + (s n).1 / 2 ^ r - 1, (d + r) * (s n).2 / d) := by
    intro n
    have := hs n
    rw [maskStep, Option.map_eq_some_iff] at this
    obtain ⟨r, hr, hrs⟩ := this
    exact ⟨r, hr, hrs.symm⟩
  choose r hr hsr using hstep
  -- the run keeps `A` even and at most `2 M` and `N` positive
  have hinv : ∀ n, (s n).1 % 2 = 0 ∧ (s n).1 ≤ 2 * M ∧ 0 < (s n).2 := by
    intro n
    induction n with
    | zero =>
      rw [hs0]
      exact ⟨Nat.even_iff.1 hAe, hA2, hN⟩
    | succ n ih =>
      obtain ⟨-, -, h1, h2, h3⟩ := maskStep_inv hd hMe hMlt ih.1 ih.2.1 ih.2.2 (hr n)
      rw [hsr n]
      exact ⟨h1, h2, h3⟩
  have hrange : ∀ n, 1 ≤ r n ∧ r n ≤ H + 1 := fun n =>
    let ⟨h1, h2, _⟩ := maskStep_inv hd hMe hMlt (hinv n).1 (hinv n).2.1 (hinv n).2.2 (hr n)
    ⟨h1, h2⟩
  -- the phase count never increases, so it is constant on a tail
  have hΦ : ∀ n, Φ (s (n + 1)).2 ≤ Φ (s n).2 ∧ (Φ (s (n + 1)).2 = Φ (s n).2 → pres (r n)) := by
    intro n
    rw [hsr n]
    exact hphase _ _ (hinv n).2.2 (hrange n).1 (hrange n).2 (maskPick_eq_some_iff.1 (hr n)).2.1
  have hmono : ∀ n m, n ≤ m → Φ (s m).2 ≤ Φ (s n).2 := by
    intro n m hnm
    induction m, hnm using Nat.le_induction with
    | base => exact le_rfl
    | succ m _ ih => exact le_trans (hΦ m).1 ih
  classical
  have hexv : ∃ v, ∃ n, Φ (s n).2 = v := ⟨_, 0, rfl⟩
  obtain ⟨T₀, hT₀⟩ := Nat.find_spec hexv
  have hconst : ∀ n, T₀ ≤ n → Φ (s n).2 = Φ (s T₀).2 := by
    intro n hn
    have h1 := hmono T₀ n hn
    have h2 : Nat.find hexv ≤ Φ (s n).2 := Nat.find_min' hexv ⟨n, rfl⟩
    omega
  have hpr : ∀ n, T₀ ≤ n → pres (r n) := fun n hn =>
    (hΦ n).2 (by rw [hconst n hn, hconst (n + 1) (by omega)])
  -- synchronization on the tail
  obtain ⟨T, hT⟩ := sync_eventually (A := fun t => (s (T₀ + t)).1) (r := fun t => r (T₀ + t))
    hMp hsep (fun t => hpr _ (by omega)) hp2 hH (fun t => by rw [← Nat.add_assoc, hsr])
    (fun t => (maskPick_eq_some_iff.1 (hr (T₀ + t))).1)
  -- after synchronization the mask run is the FRACTRAN run of the mask program
  have hfrac : ∀ j, fracStep (maskProg M d) (s (T₀ + T + j)).2 = some (s (T₀ + T + j + 1)).2 := by
    intro j
    obtain ⟨hg, hall⟩ := hT (T + j) (by omega)
    rw [← Nat.add_assoc] at hg hall
    obtain ⟨-, hdvd, hmin⟩ := maskPick_eq_some_iff.1 (hr (T₀ + T + j))
    have hpick : maskPick d M (s (T₀ + T + j)).2 = some (r (T₀ + T + j)) :=
      maskPick_eq_some_iff.2 ⟨hg, hdvd, fun g hgr hgM => hmin g hgr (hall g hgM)⟩
    rw [fracStep_maskProg, hpick, hsr]
    rfl
  have hpos : 0 < (s (T₀ + T + 0)).2 := (hinv _).2.2
  exact sync_not_stops (s := fun j => (s (T₀ + T + j)).2) hfrac (hP _ hpos)

end Collatz.CtFiniteOrbits
