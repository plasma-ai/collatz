import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Branch

/-!
# The compiled map simulates the machine

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. On a payload whose value is `u · ∏ P[j] ^ c j`, `hatT`
moves to the machine's next state and multiplies the value by the step's
prime or its inverse, keeping the label `u` (`hatT_sim`, `hatT_iterate_sim`).
It is injective on nonzero payload values (`hatT_inj`), and in the mode
without offset it permutes the zero payloads of the states (`zero_tgt_inj`).
-/

namespace Collatz.CtCycleFiniteness

variable {P : List ℕ} {odd : Bool} {M : Machine}

/-- The standing hypotheses of a compilation: distinct primes, odd in odd
mode, and a machine in the promise class with as many counters as primes. -/
structure Setup (P : List ℕ) (odd : Bool) (M : Machine) : Prop where
  prime : ∀ p ∈ P, p.Prime
  nodup : P.Nodup
  oddPrimes : odd = true → ∀ p ∈ P, p ≠ 2
  promise : Promise P.length M

/-- A divisor of an odd integer is odd. -/
lemma odd_of_dvd {v w : ℤ} (hv : Odd v) (hw : w ∣ v) : Odd w := by
  obtain ⟨k, rfl⟩ := hw
  exact (Int.odd_mul.mp hv).1

namespace Setup

variable (h : Setup P odd M)
include h

lemma wf : WellFormed P.length M := h.promise.1

lemma cd : CompleteDet P.length M := h.promise.2.1

lemma inj : StepInjective P.length M := h.promise.2.2

/-- The pattern an encoded payload reads is its counters' zero pattern. -/
lemma patZ_eq_pattern {u : ℤ} (hu : IsLabel P u) {c : Fin P.length → ℕ} {y : ℤ}
    (hy : eZ odd y = u * ppow P c) : patZ P odd y = pattern c := by
  unfold patZ pattern
  rw [hy]
  apply List.ext_getElem
  · simp
  · intro n h₁ h₂
    simp only [List.getElem_map, List.getElem_ofFn]
    exact decide_eq_decide.mpr (dvd_iff_pos h.prime h.nodup hu c ⟨n, by simpa using h₁⟩)

/-- In odd mode a label times a product of the primes is odd. -/
lemma odd_val {u : ℤ} (hodd : odd = true) (hu : Odd u) (c : Fin P.length → ℕ) :
    Odd (u * ppow P c) := by
  refine Int.odd_mul.mpr ⟨hu, ?_⟩
  unfold ppow
  refine Finset.prod_induction _ Odd (fun a b ha hb => Int.odd_mul.mpr ⟨ha, hb⟩) (by simp) ?_
  intro j _
  refine Odd.pow ?_
  have hp := h.prime _ (List.getElem_mem j.isLt)
  have hne := h.oddPrimes hodd _ (List.getElem_mem j.isLt)
  rcases hp.eq_two_or_odd' with h2 | ho
  · exact absurd h2 hne
  · exact_mod_cast ho

/-- Removing the offset recovers the payload. -/
lemma eZ_ediv_mult {v : ℤ} (hv : odd = true → Odd v) : eZ odd (v / mult odd) = v := by
  cases odd with
  | false => simp [eZ, mult, off]
  | true =>
    obtain ⟨k, rfl⟩ := hv rfl
    simp only [eZ, mult, off, ↓reduceIte]
    push_cast
    rw [show 2 * k + 1 = 1 + 2 * k by ring, Int.add_mul_ediv_left _ _ (by norm_num)]
    norm_num
    ring

/-- One step: `hatT` follows the machine on an encoded payload. -/
lemma hatT_sim {i : ℕ} (hi : i < M.1) {u : ℤ} (hu : IsLabel P u) {c : Fin P.length → ℕ}
    {y : ℤ} (hy : eZ odd y = u * ppow P c) :
    (hatT P odd M (i, y)).1 = (step M (i, c)).1 ∧
      eZ odd (hatT P odd M (i, y)).2 = u * ppow P (step M (i, c)).2 := by
  have hpat := h.patZ_eq_pattern hu hy
  obtain ⟨hmem, -, hpat'⟩ := pick_spec h.cd hi c
  obtain ⟨-, -, hctr, hop, -, hdec⟩ := h.wf _ hmem
  have hz : hatT P odd M (i, y) =
      ((pick M.2 i (pattern c)).tgt, branchZ P odd (pick M.2 i (pattern c)) y) := by
    simp only [hatT, hpat]
  rw [hz]
  refine ⟨rfl, ?_⟩
  show eZ odd (branchZ P odd (pick M.2 i (pattern c)) y) =
    u * ppow P ((pick M.2 i (pattern c)).act c)
  set ι := pick M.2 i (pattern c)
  have hdec' : ι.op = 0 → ∀ j : Fin P.length, (j : ℕ) = ι.ctr → 0 < c j := by
    intro h0 j hj
    have hg := hdec h0
    rw [hpat'] at hg
    have hj' : ι.ctr < (pattern c).length := by simpa [pattern] using hctr
    rw [List.getD_eq_getElem _ _ hj'] at hg
    simp only [pattern, List.getElem_ofFn, decide_eq_true_eq] at hg
    convert hg using 2
    exact Fin.ext hj
  have hval := mul_div_act h.prime hctr hop u c hdec'
  unfold branchZ
  rw [hy, hval]
  apply h.eZ_ediv_mult
  intro hodd
  refine h.odd_val hodd ?_ _
  have hodd_y : Odd (eZ odd y) := by
    simp only [eZ, mult, off, hodd, ↓reduceIte]
    exact ⟨y, by push_cast; ring⟩
  rw [hy] at hodd_y
  exact odd_of_dvd hodd_y (dvd_mul_right u _)

/-- The machine's step keeps states below the state count. -/
lemma step_lt {i : ℕ} (hi : i < M.1) (c : Fin P.length → ℕ) : (step M (i, c)).1 < M.1 := by
  obtain ⟨hmem, -, -⟩ := pick_spec h.cd hi c
  exact (h.wf _ hmem).2.1

/-- Iterated: `hatT` follows the machine's orbit. -/
lemma hatT_iterate_sim (t : ℕ) {i : ℕ} (hi : i < M.1) {u : ℤ} (hu : IsLabel P u)
    {c : Fin P.length → ℕ} {y : ℤ} (hy : eZ odd y = u * ppow P c) :
    ((hatT P odd M)^[t] (i, y)).1 = ((step M)^[t] (i, c)).1 ∧
      eZ odd ((hatT P odd M)^[t] (i, y)).2 = u * ppow P ((step M)^[t] (i, c)).2 ∧
      ((step M)^[t] (i, c)).1 < M.1 := by
  induction t generalizing i c y with
  | zero => exact ⟨rfl, hy, hi⟩
  | succ t ih =>
    obtain ⟨h1, h2⟩ := h.hatT_sim hi hu hy
    have hlt := h.step_lt hi c
    rw [Function.iterate_succ_apply, Function.iterate_succ_apply]
    have hz : hatT P odd M (i, y) = ((step M (i, c)).1, (hatT P odd M (i, y)).2) := by
      ext
      · exact h1
      · rfl
    rw [hz]
    exact ih hlt h2

/-- `hatT` is injective on payloads with nonzero value. -/
lemma hatT_inj {i₁ i₂ : ℕ} (hi₁ : i₁ < M.1) (hi₂ : i₂ < M.1) {y₁ y₂ : ℤ}
    (hy₁ : eZ odd y₁ ≠ 0) (hy₂ : eZ odd y₂ ≠ 0)
    (heq : hatT P odd M (i₁, y₁) = hatT P odd M (i₂, y₂)) : i₁ = i₂ ∧ y₁ = y₂ := by
  obtain ⟨u₁, c₁, hu₁, hc₁⟩ := decomp_exists h.prime hy₁
  obtain ⟨u₂, c₂, hu₂, hc₂⟩ := decomp_exists h.prime hy₂
  obtain ⟨hs₁, hv₁⟩ := h.hatT_sim hi₁ hu₁ hc₁
  obtain ⟨hs₂, hv₂⟩ := h.hatT_sim hi₂ hu₂ hc₂
  rw [heq] at hs₁ hv₁
  rw [hv₁] at hv₂
  obtain ⟨huu, hcc⟩ := decomp_unique h.prime h.nodup hu₁ hu₂ hv₂
  have hstep : step M (i₁, c₁) = step M (i₂, c₂) := Prod.ext (hs₁.symm.trans hs₂) hcc
  obtain ⟨rfl, rfl⟩ := h.inj i₁ hi₁ i₂ hi₂ c₁ c₂ hstep
  refine ⟨rfl, eZ_injective (odd := odd) ?_⟩
  rw [hc₁, hc₂, huu]

/-- `hatT` keeps a nonzero payload value nonzero. -/
lemma hatT_ne_zero {i : ℕ} (hi : i < M.1) {y : ℤ} (hy : eZ odd y ≠ 0) :
    eZ odd (hatT P odd M (i, y)).2 ≠ 0 := by
  obtain ⟨u, c, hu, hc⟩ := decomp_exists h.prime hy
  rw [(h.hatT_sim hi hu hc).2]
  refine mul_ne_zero ?_ (ppow_ne_zero h.prime _)
  rintro rfl
  simp at hc
  exact hy hc

end Setup

section zero

variable {P : List ℕ} {M : Machine}

/-- In the mode without offset, the zero payload stays zero. -/
lemma hatT_zero (i : ℕ) : (hatT P false M (i, 0)).2 = 0 := by
  simp [hatT, branchZ, eZ, mult, off]

/-- In the mode without offset, the state map on zero payloads is injective. -/
lemma Setup.zero_tgt_inj (h : Setup P false M) {i₁ i₂ : ℕ} (hi₁ : i₁ < M.1) (hi₂ : i₂ < M.1)
    (heq : (hatT P false M (i₁, 0)).1 = (hatT P false M (i₂, 0)).1) : i₁ = i₂ := by
  -- a configuration with every counter positive reads the zero payload's pattern
  have hpat0 : ∀ c : Fin P.length → ℕ, (∀ j, 0 < c j) → patZ P false 0 = pattern c := by
    intro c hc
    apply List.ext_getElem
    · simp [patZ, pattern]
    · intro n h₁ h₂
      simp [patZ, pattern, eZ, mult, off, hc]
  let c₁ : Fin P.length → ℕ := fun _ => 3
  have hc₁ : ∀ j, 0 < c₁ j := fun _ => by norm_num [c₁]
  obtain ⟨hm₂, -, -⟩ := pick_spec h.cd hi₂ c₁
  have hop₂ := (h.wf _ hm₂).2.2.2.1
  set ι₁ := pick M.2 i₁ (pattern c₁) with hι₁
  set ι₂ := pick M.2 i₂ (pattern c₁) with hι₂
  -- the first step's image has every counter at least two
  let a₁ : Fin P.length → ℕ := ι₁.act c₁
  have ha₁ : ∀ j, 2 ≤ a₁ j := by
    intro j
    show 2 ≤ (if (j : ℕ) = ι₁.ctr then 3 + ι₁.op - 1 else 3)
    split_ifs <;> omega
  -- a configuration of `i₂` with every counter positive and the same image
  let c₂ : Fin P.length → ℕ := fun j => if (j : ℕ) = ι₂.ctr then a₁ j + 1 - ι₂.op else a₁ j
  have hc₂ : ∀ j, 0 < c₂ j := by
    intro j
    have := ha₁ j
    show 0 < (if (j : ℕ) = ι₂.ctr then a₁ j + 1 - ι₂.op else a₁ j)
    split_ifs <;> omega
  have hact : ι₂.act c₂ = a₁ := by
    funext j
    have := ha₁ j
    show (if (j : ℕ) = ι₂.ctr then
        (if (j : ℕ) = ι₂.ctr then a₁ j + 1 - ι₂.op else a₁ j) + ι₂.op - 1
      else (if (j : ℕ) = ι₂.ctr then a₁ j + 1 - ι₂.op else a₁ j)) = a₁ j
    split_ifs <;> omega
  have htgt : ι₁.tgt = ι₂.tgt := by
    have e₁ : (hatT P false M (i₁, 0)).1 = ι₁.tgt := by simp only [hatT, hpat0 c₁ hc₁, ι₁]
    have e₂ : (hatT P false M (i₂, 0)).1 = ι₂.tgt := by simp only [hatT, hpat0 c₁ hc₁, ι₂]
    rw [← e₁, ← e₂, heq]
  have hpat₂ : pattern c₂ = pattern c₁ := by rw [← hpat0 c₁ hc₁, ← hpat0 c₂ hc₂]
  have hs : step M (i₁, c₁) = step M (i₂, c₂) := by
    show (ι₁.tgt, ι₁.act c₁) =
      ((pick M.2 i₂ (pattern c₂)).tgt, (pick M.2 i₂ (pattern c₂)).act c₂)
    rw [hpat₂, ← hι₂, hact, htgt]
  exact (h.inj i₁ hi₁ i₂ hi₂ c₁ c₂ hs).1

end zero

end Collatz.CtCycleFiniteness
