import Collatz.ModelsComputation.CtFiniteOrbitsEight.SyncShadow

/-!
# Synchronization of a phase-preserving mask tail

Part of the eight-generator fragment (`Statement.lean`), in
`namespace Collatz.CtFiniteOrbits`, no claim surface. The synchronization
argument of Section 5 ("Uniform synchronization of the positive mask") of the
source page `wiki/research/models_computation/ct_finite_orbits/eight_generators`,
for an abstract infinite tail of mask updates `A (t + 1) = M + A t / 2 ^ r t - 1`
in which each accepted offset `r t` is a set bit of `A t` and lies in `pres`.

The error `e t = S t - A t` against the shadow `S` (`syncShadow`) eventually
lies in `{1, 2}` (`syncErr_eventually`). A genuine acceptance (a set bit of `M`)
then gives error one and an odd shadow (`sync_genuine`), which persists
(`sync_propagate`); an endless run of nongenuine acceptances is impossible by
the crossing-bit argument (`sync_not_all_nongenuine`). Hence eventually every
accepted offset is a set bit of `M` and every set bit of `M` is a set bit of
the actual mask (`sync_eventually`).
-/

namespace Collatz.CtFiniteOrbits

section tail

variable {M H : ℕ} {pres : ℕ → Prop} {A r : ℕ → ℕ}
  (hMp : ∀ g, M.testBit g = true → pres g)
  (hsep : ∀ g, M.testBit g = true → ∀ rs : List ℕ, 2 ≤ rs.length → (∀ x ∈ rs, pres x) →
    rs.sum ≠ g)
  (hr : ∀ t, pres (r t))
  (hp2 : ∀ x, pres x → 2 ≤ x)
  (hH : M.testBit H = true)
  (hA : ∀ t, A (t + 1) = M + A t / 2 ^ r t - 1)
  (hbit : ∀ t, (A t).testBit (r t) = true)

/-- The error between the shadow and the mask. -/
def syncErr (M : ℕ) (A r : ℕ → ℕ) (t : ℕ) : ℤ := (syncShadow M r t : ℤ) - A t

include hr hp2 in
/-- Every accepted shift is by at least `4`. -/
lemma sync_four_le (t : ℕ) : 4 ≤ 2 ^ r t := by
  calc 4 = 2 ^ 2 := by norm_num
    _ ≤ 2 ^ r t := Nat.pow_le_pow_right (by norm_num) (hp2 _ (hr t))

include hH in
/-- `M` is positive: it has a set bit. -/
lemma sync_M_pos : 1 ≤ M := by
  have := Nat.ge_two_pow_of_testBit hH
  have := Nat.one_le_two_pow (n := H)
  omega

include hMp hp2 in
/-- `M` is even: its bit `0` is not in `pres`. -/
lemma sync_M_even : M % 2 = 0 := by
  have h0 : M.testBit 0 = false := by
    by_contra hne
    rw [Bool.not_eq_false] at hne
    have := hp2 _ (hMp 0 hne)
    omega
  rw [Nat.testBit_zero] at h0
  simpa using h0

include hH hA in
/-- The error recurrence `e (t + 1) = 1 + ⌊S t / 2 ^ r t⌋ - ⌊A t / 2 ^ r t⌋`. -/
lemma syncErr_succ (t : ℕ) :
    syncErr M A r (t + 1) =
      1 + ((syncShadow M r t / 2 ^ r t : ℕ) : ℤ) - ((A t / 2 ^ r t : ℕ) : ℤ) := by
  have hM := sync_M_pos hH
  rw [syncErr, syncShadow, hA]
  generalize syncShadow M r t / 2 ^ r t = b
  generalize A t / 2 ^ r t = a
  omega

include hr hp2 hH hA in
/-- The error eventually lies in `{1, 2}`, from a positive time on. -/
lemma syncErr_eventually :
    ∃ T, 1 ≤ T ∧ ∀ t, T ≤ t → syncErr M A r t = 1 ∨ syncErr M A r t = 2 := by
  have hstep := fun t => syncErr_step (S := syncShadow M r t) (A := A t) (sync_four_le hr hp2 t)
  -- the error reaches `{1, 2}` by descent of its absolute value
  have hreach : ∀ n t, (syncErr M A r t).natAbs ≤ n →
      ∃ t', t ≤ t' ∧ (syncErr M A r t' = 1 ∨ syncErr M A r t' = 2) := by
    intro n
    induction n with
    | zero =>
      intro t ht
      refine ⟨t + 1, by omega, ?_⟩
      rw [syncErr_succ hH hA]
      rcases (hstep t).2 with h | h | h | h | h
      · exact Or.inl h
      · exact Or.inr h
      · rw [syncErr] at ht; omega
      · rw [syncErr] at ht; omega
      · rw [syncErr] at ht; omega
    | succ n ih =>
      intro t ht
      rcases (hstep t).2 with h | h | h | h | h
      · exact ⟨t + 1, by omega, by rw [syncErr_succ hH hA]; exact Or.inl h⟩
      · exact ⟨t + 1, by omega, by rw [syncErr_succ hH hA]; exact Or.inr h⟩
      · obtain ⟨t', ht', h'⟩ := ih (t + 1) (by rw [syncErr_succ hH hA, syncErr] at *; omega)
        exact ⟨t', by omega, h'⟩
      · exact ⟨t, le_rfl, Or.inl h⟩
      · exact ⟨t, le_rfl, Or.inr h⟩
  obtain ⟨T, hT, hTe⟩ := hreach _ 1 le_rfl
  refine ⟨T, hT, fun t ht => ?_⟩
  induction t, ht using Nat.le_induction with
  | base => exact hTe
  | succ t _ ih =>
    rw [syncErr_succ hH hA]
    exact (hstep t).1 (by rw [syncErr] at ih; exact ih)

include hMp hsep hr hp2 hH hA hbit in
/-- A genuine acceptance with error in `{1, 2}` sets the error to one and makes
the shadow odd: a borrow would flip the genuine bit to zero. -/
lemma sync_genuine {t : ℕ} (ht : 1 ≤ t) (he : syncErr M A r t = 1 ∨ syncErr M A r t = 2)
    (hg : M.testBit (r t) = true) :
    syncErr M A r (t + 1) = 1 ∧ syncShadow M r (t + 1) % 2 = 1 := by
  have hS := testBit_syncShadow_pres hMp hsep hr ht (hr t)
  rw [hg, testBit_eq_div_two_pow, decide_eq_true_eq] at hS
  have hAb := hbit t
  rw [testBit_eq_div_two_pow, decide_eq_true_eq] at hAb
  have hq := sync_four_le hr hp2 t
  have hM := sync_M_even hMp hp2
  rw [syncErr] at he
  obtain ⟨ε, hε, hεA⟩ : ∃ ε : ℕ, (ε = 1 ∨ ε = 2) ∧ A t + ε = syncShadow M r t := by
    rcases he with he | he
    · exact ⟨1, Or.inl rfl, by omega⟩
    · exact ⟨2, Or.inr rfl, by omega⟩
  by_cases hb : ε ≤ syncShadow M r t % 2 ^ r t
  · have hdiv := sync_noBorrow (by omega) hεA hb
    refine ⟨?_, ?_⟩
    · rw [syncErr_succ hH hA, hdiv]
      ring
    · rw [syncShadow]
      omega
  · have hdiv := sync_borrow (q := 2 ^ r t) hεA (by omega) (by omega)
    omega

include hr hp2 hH hA hbit hMp in
/-- Error one with an odd shadow persists: the shadow bit at zero prevents
every borrow, and the accepted bit carries over to the shadow. -/
lemma sync_propagate {t : ℕ} (he : syncErr M A r t = 1) (hodd : syncShadow M r t % 2 = 1) :
    syncErr M A r (t + 1) = 1 ∧ syncShadow M r (t + 1) % 2 = 1 := by
  have hAb := hbit t
  rw [testBit_eq_div_two_pow, decide_eq_true_eq] at hAb
  have hq := sync_four_le hr hp2 t
  have hM := sync_M_even hMp hp2
  rw [syncErr] at he
  have hεA : A t + 1 = syncShadow M r t := by omega
  have hmod : 1 ≤ syncShadow M r t % 2 ^ r t := by
    have h2 : 2 ∣ 2 ^ r t := dvd_pow_self 2 (by have := hp2 _ (hr t); omega)
    have := Nat.mod_mod_of_dvd (syncShadow M r t) h2
    omega
  have hdiv := sync_noBorrow (by omega) hεA hmod
  refine ⟨?_, ?_⟩
  · rw [syncErr_succ hH hA, hdiv]
    ring
  · rw [syncShadow]
    omega

/-- With error one and an odd shadow, the mask agrees with the shadow at every
positive position. -/
lemma sync_testBit_eq {t g : ℕ} (he : syncErr M A r t = 1) (hodd : syncShadow M r t % 2 = 1)
    (hg : 1 ≤ g) : (A t).testBit g = (syncShadow M r t).testBit g := by
  rw [syncErr] at he
  have hεA : A t + 1 = syncShadow M r t := by omega
  have hmod : 1 ≤ syncShadow M r t % 2 ^ g := by
    have h2 : 2 ∣ 2 ^ g := dvd_pow_self 2 (by omega)
    have := Nat.mod_mod_of_dvd (syncShadow M r t) h2
    omega
  rw [testBit_eq_div_two_pow, testBit_eq_div_two_pow,
    sync_noBorrow (Nat.two_pow_pos g) hεA hmod]

include hMp hsep hr hp2 hH hbit in
/-- An endless run of nongenuine acceptances with error in `{1, 2}` is
impossible: the top bit of a fresh copy of `M` crosses below an accepted
offset at a positive position, where it outweighs the error. -/
lemma sync_not_all_nongenuine {u : ℕ} (hu : 1 ≤ u)
    (hall : ∀ t, u ≤ t → (syncErr M A r t = 1 ∨ syncErr M A r t = 2) ∧
      M.testBit (r t) = false) : False := by
  have hr1 : ∀ i, 1 ≤ r i := fun i => by have := hp2 _ (hr i); omega
  have hex : ∃ j, H < syncSum r u (j + 1) := ⟨H, by have := le_syncSum hr1 u (H + 1); omega⟩
  classical
  set j := Nat.find hex with hjdef
  have hj : H < syncSum r u (j + 1) := Nat.find_spec hex
  have hle : syncSum r u j ≤ H := by
    rcases hjc : j with _ | j'
    · simp [syncSum]
    · have := Nat.find_min hex (show j' < j by omega)
      omega
  rw [syncSum] at hj
  -- the top bit of the copy inserted at time `u` sits at `x` at time `u + j`
  set x := H - syncSum r u j with hx
  have hxS : (syncShadow M r (u + j)).testBit x = true := by
    rw [testBit_syncShadow hMp hsep hr]
    refine ⟨j, by omega, ?_⟩
    rw [show u + j - j = u by omega, show x + syncSum r u j = H by omega]
    exact hH
  have hxlt : x < r (u + j) := by omega
  have hlow : 2 ^ x ≤ syncShadow M r (u + j) % 2 ^ r (u + j) := by
    apply Nat.ge_two_pow_of_testBit
    rw [Nat.testBit_mod_two_pow, hxS, decide_eq_true hxlt, Bool.and_true]
  -- a nongenuine acceptance needs a borrow, so the lower part is below the error
  have hborrow : syncShadow M r (u + j) % 2 ^ r (u + j) < 2 := by
    obtain ⟨he, hng⟩ := hall (u + j) (by omega)
    have hS := testBit_syncShadow_pres hMp hsep hr (t := u + j) (by omega) (hr (u + j))
    rw [hng, testBit_eq_div_two_pow, decide_eq_false_iff_not] at hS
    have hAb := hbit (u + j)
    rw [testBit_eq_div_two_pow, decide_eq_true_eq] at hAb
    rw [syncErr] at he
    obtain ⟨ε, hε, hεA⟩ : ∃ ε : ℕ, (ε = 1 ∨ ε = 2) ∧ A (u + j) + ε = syncShadow M r (u + j) := by
      rcases he with he | he
      · exact ⟨1, Or.inl rfl, by omega⟩
      · exact ⟨2, Or.inr rfl, by omega⟩
    by_contra hge
    have hdiv := sync_noBorrow (q := 2 ^ r (u + j)) (Nat.two_pow_pos _) hεA (by omega)
    rw [hdiv] at hAb
    exact hS hAb
  have hx0 : x = 0 := by
    by_contra hx0
    have : 2 ^ 1 ≤ 2 ^ x := Nat.pow_le_pow_right (by norm_num) (by omega)
    omega
  have hHj : H = syncSum r u j := by omega
  rcases j with _ | _ | j
  · have := hp2 _ (hMp H hH)
    simp [syncSum] at hHj
    omega
  · have hng := (hall u le_rfl).2
    simp [syncSum] at hHj
    rw [← hHj, hH] at hng
    exact Bool.noConfusion hng
  · exact sync_sep_window hsep hr hH (by omega) hHj

include hMp hsep hr hp2 hH hA hbit in
/-- Synchronization: eventually every accepted offset is a set bit of `M`, and
every set bit of `M` is a set bit of the mask. -/
theorem sync_eventually :
    ∃ T, ∀ t, T ≤ t → M.testBit (r t) = true ∧
      ∀ g, M.testBit g = true → (A t).testBit g = true := by
  obtain ⟨T₀, hT₀, hT₀e⟩ := syncErr_eventually hr hp2 hH hA
  by_cases hgen : ∃ t, T₀ ≤ t ∧ M.testBit (r t) = true
  · obtain ⟨t₀, ht₀, hg⟩ := hgen
    have hsync : ∀ t, t₀ + 1 ≤ t → syncErr M A r t = 1 ∧ syncShadow M r t % 2 = 1 := by
      intro t ht
      induction t, ht using Nat.le_induction with
      | base => exact sync_genuine hMp hsep hr hp2 hH hA hbit (by omega) (hT₀e _ ht₀) hg
      | succ t _ ih => exact sync_propagate hMp hr hp2 hH hA hbit ih.1 ih.2
    refine ⟨t₀ + 1, fun t ht => ?_⟩
    obtain ⟨he, hodd⟩ := hsync t ht
    refine ⟨?_, fun g hg' => ?_⟩
    · have hpos : 1 ≤ r t := by have := hp2 _ (hr t); omega
      rw [← testBit_syncShadow_pres hMp hsep hr (t := t) (by omega) (hr t),
        ← sync_testBit_eq he hodd hpos]
      exact hbit t
    · have hpos : 1 ≤ g := by have := hp2 _ (hMp g hg'); omega
      rw [sync_testBit_eq he hodd hpos]
      exact testBit_syncShadow_of_testBit hMp hsep hr (by omega) hg'
  · exfalso
    refine sync_not_all_nongenuine hMp hsep hr hp2 hH hbit hT₀ fun t ht => ⟨hT₀e t ht, ?_⟩
    by_contra hne
    exact hgen ⟨t, ht, by simpa using hne⟩

end tail

end Collatz.CtFiniteOrbits
