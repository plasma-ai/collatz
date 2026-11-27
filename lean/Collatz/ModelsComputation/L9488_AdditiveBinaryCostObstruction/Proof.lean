/-
Collatz/ModelsComputation/L9488_AdditiveBinaryCostObstruction/Proof.lean -- proof of claim L9488.

Wiki claim: wiki/theory/models_computation/L9488_additive_binary_cost_obstruction (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Integrality: all weights have a common denominator `D`, so every
  value `h(m)` lies in `(1/D)ℤ` and a strict decrease is a decrease by
  at least `1/D` (`exists_den`, `value_int`, `step_le`).
* Component and prefix: a closed strongly connected component `C` is
  reachable after the bit `1`; the prefix word `1 :: v0` (an odd
  residue `a ≡ 3 mod 4` modulo `2^b`) enters it (`exists_closed_scc`).
* Uniform finite words (proof section 1): the Poisson equation
  `(I - P) f = g - μ` is solved on `C` by the maximum principle and
  rank-nullity (`exists_poisson`); the run cost splits as
  `μ * length + martingale + boundary` (`cost_eq`); the martingale has
  mean zero and second moment at most `2^L * L * K^2` over all `L`-bit
  words (`sum_mart`, `sum_mart_sq`), so the block extremal cost
  `gSum ℓ` is at most `2^ℓ * ℓ * γ` for large `ℓ` (`gSum_small`).
  Every run inside `C` is bracketed by the block extrema of its
  sliding `ℓ`-windows (`bracket`).
* Periodic tails (section 2): the 2-adic digits of `-C0/3^d` follow
  the remainder recurrence `rho`, which stays in `[-3^d, -1]` and has
  period divisible by `2 * 3^(d-1)` (order of 2 modulo `3^d`, by
  lifting the exponent: `order_two_mod_three_pow`, `rho_period`), so
  each `ℓ`-window occurs at most `(J/P + 1)(3^d/2^ℓ + 1)` times along
  `J` positions (`rho_count`, `window_rho`, `tail_windows`).
* Arithmetic progressions (section 3): a window of `c1 + m s` over a
  dyadic block of parameters occurs at most twice its uniform share
  (`ap_window_card`, `sum_top_windows`); the low `K` bits of the
  progression are a permutation of all `K`-bit words, so their
  martingale sums vanish (`sum_ap_mod`, `sum_ap_mart`). Unlike the
  prose, the parameter runs over a dyadic block, so the low bits of
  both heads are exactly uniform, only the high bits of the target need
  window counting, and one fixed block length `ℓ` serves throughout.
* The construction (section 4): a valuation cylinder `VP` of the
  prefix followed by valuations 2 (`vchain_exists`, `vchain_prefix`,
  `C0_not_three`), the residues of the parameter by the Chinese
  remainder theorem (`exists_param`, `source_eq`), and the source
  `n0`, the expanding run of `R` steps `3 mod 4` and the target `n1`
  (`vchain_of_eq`, `expand`, `chain_le`, `chain_point`). Every element
  is odd, prime to 3, above the orbit of 31 (bounded by 4616) and has
  successor above 17, so it lies outside `W` (`orbit31_le`,
  `familyW_syracuse`, `not_mem_W`).
* Contradiction (section 5): summing the chain inequality
  `h(n1) + R/D <= h(n0)` over the parameter block and comparing with
  the upper bound for the sources and the lower bound for the targets
  (`word_split`, `cost_upper`, `cost_lower`) gives
  `R/D <= (9/20) R/D + O(1)` (`key_bound`, `final_arith`), false for
  large `R` (`no_readout`).
-/
import Collatz.ModelsComputation.L9488_AdditiveBinaryCostObstruction.Statement

namespace Collatz.L9488

theorem ite_of_pos {α : Sort*} {c : Prop} [Decidable c] {a b : α} (h : c) :
    (if c then a else b) = a := by simp [h]

theorem ite_of_neg {α : Sort*} {c : Prop} [Decidable c] {a b : α} (h : ¬ c) :
    (if c then a else b) = b := by simp [h]

/-! ### Fixed-length binary words -/

/-- The low `L` bits of `x`, least significant first. -/
def bitsN : ℕ → ℕ → List Bool
  | 0, _ => []
  | L + 1, x => decide (x % 2 = 1) :: bitsN L (x / 2)

theorem bitsN_length (L x : ℕ) : (bitsN L x).length = L := by
  induction L generalizing x with
  | zero => rfl
  | succ L ih => simp [bitsN, ih]

theorem bitsN_add (L1 L2 x : ℕ) :
    bitsN (L1 + L2) x = bitsN L1 x ++ bitsN L2 (x / 2 ^ L1) := by
  induction L1 generalizing x with
  | zero => simp [bitsN]
  | succ L ih =>
    rw [Nat.add_right_comm, bitsN, bitsN, ih, Nat.div_div_eq_div_mul, pow_succ']
    rfl

theorem bitsN_mod (L x : ℕ) : bitsN L (x % 2 ^ L) = bitsN L x := by
  induction L generalizing x with
  | zero => rfl
  | succ L ih =>
    simp only [bitsN]
    have h1 : x % 2 ^ (L + 1) % 2 = x % 2 := by
      rw [pow_succ', Nat.mod_mul_right_mod]
    have h2 : x % 2 ^ (L + 1) / 2 = x / 2 % 2 ^ L := by
      rw [pow_succ', Nat.mod_mul_right_div_self]
    rw [h1, h2, ih]

theorem bits_pos {x : ℕ} (hx : 0 < x) :
    Nat.bits x = decide (x % 2 = 1) :: Nat.bits (x / 2) := by
  have h := Nat.bits_append_bit (x / 2) (decide (x % 2 = 1)) (by
    intro h0; have : x % 2 = 1 := by omega
    simp [this])
  rw [Nat.bit_val] at h
  have hx' : 2 * (x / 2) + (decide (x % 2 = 1)).toNat = x := by
    rcases Nat.mod_two_eq_zero_or_one x with h2 | h2 <;> (simp [h2]; omega)
  rw [hx'] at h
  exact h

theorem bits_split (L x : ℕ) (hx : 2 ^ L ≤ x) :
    Nat.bits x = bitsN L x ++ Nat.bits (x / 2 ^ L) := by
  induction L generalizing x with
  | zero => simp [bitsN]
  | succ L ih =>
    have hx0 : 0 < x := lt_of_lt_of_le (Nat.two_pow_pos _) hx
    have h2 : 2 ^ L ≤ x / 2 := by
      rw [Nat.le_div_iff_mul_le (by norm_num)]; rw [pow_succ] at hx; exact hx
    rw [bits_pos hx0, ih (x / 2) h2, bitsN, Nat.div_div_eq_div_mul, ← pow_succ']
    rfl

theorem bits_length_le (L x : ℕ) (hx : x < 2 ^ L) : (Nat.bits x).length ≤ L := by
  induction L generalizing x with
  | zero =>
    have : x = 0 := by simpa using hx
    subst this; simp
  | succ L ih =>
    rcases Nat.eq_zero_or_pos x with h0 | h0
    · subst h0; simp
    · rw [bits_pos h0]
      have : x / 2 < 2 ^ L := by
        rw [Nat.div_lt_iff_lt_mul (by norm_num)]; rw [pow_succ] at hx; exact hx
      simpa using ih (x / 2) this

theorem oddWord_eq {m : ℕ} (hm : 0 < m) : oddWord m = Nat.bits (m / 2) := by
  rw [oddWord, bits_pos hm]; rfl

/-- The number whose `|w|`-bit LSB-first word is `w`. -/
def natOf : List Bool → ℕ
  | [] => 0
  | b :: w => b.toNat + 2 * natOf w

theorem bitsN_natOf (w : List Bool) : bitsN w.length (natOf w) = w := by
  induction w with
  | nil => rfl
  | cons b w ih =>
    simp only [List.length_cons, bitsN, natOf]
    have h1 : (b.toNat + 2 * natOf w) / 2 = natOf w := by
      cases b <;> simp; omega
    rw [h1, ih]
    cases b <;> simp

theorem natOf_lt (w : List Bool) : natOf w < 2 ^ w.length := by
  induction w with
  | nil => simp [natOf]
  | cons b w ih =>
    simp only [natOf, List.length_cons, pow_succ]
    cases b <;> simp <;> omega

/-! ### Readout basics -/

namespace Readout

variable {Q : Type} (M : Readout Q)

theorem run_append (q : Q) (w1 w2 : List Bool) :
    M.run q (w1 ++ w2) = M.run (M.run q w1) w2 := by
  induction w1 generalizing q with
  | nil => rfl
  | cons b w ih => exact ih _

theorem cost_append (q : Q) (w1 w2 : List Bool) :
    M.cost q (w1 ++ w2) = M.cost q w1 + M.cost (M.run q w1) w2 := by
  induction w1 generalizing q with
  | nil => simp [cost, run]
  | cons b w ih =>
    simp only [List.cons_append, cost, run, ih]; ring

theorem cost_nonneg (hw : ∀ q b, 0 ≤ M.weight q b) (q : Q) (w : List Bool) :
    0 ≤ M.cost q w := by
  induction w generalizing q with
  | nil => simp [cost]
  | cons b w ih => simp only [cost]; exact add_nonneg (hw _ _) (ih _)

theorem cost_le (Kw : ℚ) (hK : ∀ q b, M.weight q b ≤ Kw) (q : Q) (w : List Bool) :
    M.cost q w ≤ w.length * Kw := by
  induction w generalizing q with
  | nil => simp [cost]
  | cons b w ih =>
    simp only [cost, List.length_cons, Nat.cast_add, Nat.cast_one]
    have := ih (M.step q b); have := hK q b; linarith

end Readout


namespace Readout

variable {Q : Type} (M : Readout Q)

/-! ### Integrality of the readout values -/

theorem rat_mul_den_int (r : ℚ) (D : ℕ) (h : r.den ∣ D) : ∃ z : ℤ, (D : ℚ) * r = z := by
  obtain ⟨k, hk⟩ := h
  refine ⟨k * r.num, ?_⟩
  rw [hk]; push_cast
  rw [← Rat.mul_den_eq_num]; ring

theorem exists_den [Fintype Q] :
    ∃ D : ℕ, 0 < D ∧ (∀ q b, ∃ z : ℤ, (D : ℚ) * M.weight q b = z) ∧
      (∀ q, ∃ z : ℤ, (D : ℚ) * M.final q = z) := by
  classical
  let D : ℕ := ∏ q : Q, ((M.weight q true).den * (M.weight q false).den * (M.final q).den)
  have hdvd : ∀ q, (M.weight q true).den * (M.weight q false).den * (M.final q).den ∣ D :=
    fun q => Finset.dvd_prod_of_mem _ (Finset.mem_univ q)
  refine ⟨D, ?_, ?_, ?_⟩
  · apply Finset.prod_pos; intro q _; positivity
  · intro q b
    apply rat_mul_den_int
    cases b
    · exact dvd_trans (dvd_trans (Dvd.intro_left _ rfl) (Dvd.intro _ rfl)) (hdvd q)
    · exact dvd_trans (dvd_trans (Dvd.intro _ rfl) (Dvd.intro _ rfl)) (hdvd q)
  · intro q
    exact rat_mul_den_int _ _ (dvd_trans (Dvd.intro_left _ rfl) (hdvd q))

theorem cost_int (D : ℕ) (hD : ∀ q b, ∃ z : ℤ, (D : ℚ) * M.weight q b = z)
    (q : Q) (w : List Bool) : ∃ z : ℤ, (D : ℚ) * M.cost q w = z := by
  induction w generalizing q with
  | nil => exact ⟨0, by simp [cost]⟩
  | cons b w ih =>
    obtain ⟨z1, h1⟩ := hD q b
    obtain ⟨z2, h2⟩ := ih (M.step q b)
    exact ⟨z1 + z2, by simp only [cost]; push_cast; rw [mul_add, h1, h2]⟩

theorem value_int (D : ℕ) (hD : ∀ q b, ∃ z : ℤ, (D : ℚ) * M.weight q b = z)
    (hF : ∀ q, ∃ z : ℤ, (D : ℚ) * M.final q = z) (m : ℕ) :
    ∃ z : ℤ, (D : ℚ) * M.value m = z := by
  obtain ⟨z1, h1⟩ := M.cost_int D hD M.start (oddWord m)
  obtain ⟨z2, h2⟩ := hF (M.run M.start (oddWord m))
  exact ⟨z1 + z2, by simp only [value]; push_cast; rw [mul_add, h1, h2]⟩

/-! ### A closed strongly connected component -/

/-- `q'` is reachable from `q`. -/
def Reach (q q' : Q) : Prop := ∃ w : List Bool, M.run q w = q'

theorem reach_refl (q : Q) : M.Reach q q := ⟨[], rfl⟩

theorem reach_trans {q1 q2 q3 : Q} (h1 : M.Reach q1 q2) (h2 : M.Reach q2 q3) :
    M.Reach q1 q3 := by
  obtain ⟨w1, rfl⟩ := h1; obtain ⟨w2, rfl⟩ := h2
  exact ⟨w1 ++ w2, M.run_append _ _ _⟩

theorem reach_step (q : Q) (b : Bool) : M.Reach q (M.step q b) := ⟨[b], rfl⟩

theorem exists_closed_scc [Fintype Q] (p : Q) :
    ∃ C : Finset Q, ∃ c ∈ C, M.Reach p c ∧ (∀ q ∈ C, ∀ b, M.step q b ∈ C) ∧
      (∀ q ∈ C, ∀ q' ∈ C, M.Reach q q') := by
  classical
  let S : Q → Finset Q := fun q => Finset.univ.filter (fun q' => M.Reach q q')
  have hne : (Finset.univ.filter (fun q => M.Reach p q)).Nonempty :=
    ⟨p, by simp [M.reach_refl]⟩
  obtain ⟨c, hc, hmin⟩ := Finset.exists_min_image _ (fun q => (S q).card) hne
  have hpc : M.Reach p c := by simpa using hc
  refine ⟨S c, c, by simp [S, M.reach_refl], hpc, ?_, ?_⟩
  · intro q hq b
    simp only [S, Finset.mem_filter, Finset.mem_univ, true_and] at hq ⊢
    exact M.reach_trans hq (M.reach_step q b)
  · intro q hq q' hq'
    simp only [S, Finset.mem_filter, Finset.mem_univ, true_and] at hq hq'
    have hsub : S q ⊆ S c := by
      intro x hx
      simp only [S, Finset.mem_filter, Finset.mem_univ, true_and] at hx ⊢
      exact M.reach_trans hq hx
    have hle := hmin q (by simpa using M.reach_trans hpc hq)
    have heq : S q = S c := Finset.eq_of_subset_of_card_le hsub hle
    have : q' ∈ S c := by simpa [S] using hq'
    rw [← heq] at this
    simpa [S] using this

theorem run_mem {C : Finset Q} (hC : ∀ q ∈ C, ∀ b, M.step q b ∈ C) {q : Q} (hq : q ∈ C)
    (w : List Bool) : M.run q w ∈ C := by
  induction w generalizing q with
  | nil => exact hq
  | cons b w ih => exact ih (hC q hq b)

end Readout


namespace Readout

variable {Q : Type} (M : Readout Q)

/-! ### The Poisson equation on a closed strongly connected component -/

theorem exists_poisson [Fintype Q] [DecidableEq Q] (C : Finset Q) {c : Q} (hc : c ∈ C)
    (hC : ∀ q ∈ C, ∀ b, M.step q b ∈ C) (hSC : ∀ q ∈ C, ∀ q' ∈ C, M.Reach q q')
    (g : Q → ℚ) :
    ∃ f : Q → ℚ, ∃ μ : ℚ, ∀ q ∈ C,
      g q - μ = f q - (f (M.step q false) + f (M.step q true)) / 2 := by
  classical
  let pr : Q → ((Q → ℚ) →ₗ[ℚ] ℚ) := fun q => LinearMap.proj q
  let L : (Q → ℚ) →ₗ[ℚ] (Q → ℚ) := LinearMap.pi (fun q =>
    if q ∈ C then pr q - (1 / 2 : ℚ) • (pr (M.step q false) + pr (M.step q true))
    else pr q)
  have hLC : ∀ f q, q ∈ C → L f q = f q - (f (M.step q false) + f (M.step q true)) / 2 := by
    intro f q hq
    simp only [L, pr, LinearMap.pi_apply, hq, ↓reduceIte, LinearMap.sub_apply,
      LinearMap.smul_apply, LinearMap.add_apply, LinearMap.proj_apply, smul_eq_mul]
    ring
  have hLN : ∀ f q, q ∉ C → L f q = f q := by
    intro f q hq
    simp [L, pr, hq]
  let ind : Q → ℚ := fun q => if q ∈ C then 1 else 0
  have hindC : ∀ q ∈ C, ind q = 1 := fun q hq => by simp [ind, hq]
  have hindN : ∀ q, q ∉ C → ind q = 0 := fun q hq => by simp [ind, hq]
  have hind0 : ind ≠ 0 := by
    intro h; have := congrFun h c; rw [hindC c hc] at this; simp at this
  -- the kernel is spanned by the indicator of C (maximum principle)
  have hker : LinearMap.ker L = (ℚ ∙ ind) := by
    apply le_antisymm
    · intro f hf
      rw [LinearMap.mem_ker] at hf
      have hfq : ∀ q, L f q = 0 := fun q => congrFun hf q
      obtain ⟨q1, hq1, hmax⟩ := Finset.exists_max_image C f ⟨c, hc⟩
      have hprop : ∀ w : List Bool, ∀ q ∈ C, f q = f q1 → f (M.run q w) = f q1 := by
        intro w
        induction w with
        | nil => intro q _ h; exact h
        | cons b w ih =>
          intro q hq h
          have h0 := hmax _ (hC q hq false)
          have h1 := hmax _ (hC q hq true)
          have he := hfq q
          rw [hLC f q hq] at he
          apply ih _ (hC q hq b)
          cases b <;> linarith
      rw [Submodule.mem_span_singleton]
      refine ⟨f q1, ?_⟩
      funext q
      by_cases hq : q ∈ C
      · obtain ⟨w, hw⟩ := hSC q1 hq1 q hq
        have := hprop w q1 hq1 rfl
        rw [hw] at this
        rw [Pi.smul_apply, hindC q hq, smul_eq_mul, mul_one, this]
      · have he := hfq q
        rw [hLN f q hq] at he
        rw [Pi.smul_apply, hindN q hq, smul_eq_mul, mul_zero, he]
    · intro f hf
      rw [Submodule.mem_span_singleton] at hf
      obtain ⟨a, rfl⟩ := hf
      rw [LinearMap.mem_ker]
      funext q
      by_cases hq : q ∈ C
      · rw [hLC _ q hq]
        simp only [Pi.smul_apply, hindC q hq, hindC _ (hC q hq false),
          hindC _ (hC q hq true), smul_eq_mul, Pi.zero_apply]
        ring
      · rw [hLN _ q hq]
        simp [hindN q hq]
  -- the indicator is not in the range (extremal principle)
  have hdisj : LinearMap.range L ⊓ (ℚ ∙ ind) = ⊥ := by
    rw [eq_bot_iff]
    intro x hx
    rw [Submodule.mem_inf, LinearMap.mem_range, Submodule.mem_span_singleton] at hx
    obtain ⟨⟨f, hf⟩, ⟨a, ha⟩⟩ := hx
    rw [Submodule.mem_bot]
    by_cases ha0 : a = 0
    · rw [← ha, ha0, zero_smul]
    · exfalso
      obtain ⟨q2, hq2, hmin⟩ := Finset.exists_min_image C f ⟨c, hc⟩
      have h := congrFun (hf.trans ha.symm) q2
      rw [hLC f q2 hq2, Pi.smul_apply, hindC q2 hq2, smul_eq_mul, mul_one] at h
      have h0 := hmin _ (hC q2 hq2 false)
      have h1 := hmin _ (hC q2 hq2 true)
      obtain ⟨q3, hq3, hmax⟩ := Finset.exists_max_image C f ⟨c, hc⟩
      have h' := congrFun (hf.trans ha.symm) q3
      rw [hLC f q3 hq3, Pi.smul_apply, hindC q3 hq3, smul_eq_mul, mul_one] at h'
      have h2 := hmax _ (hC q3 hq3 false)
      have h3 := hmax _ (hC q3 hq3 true)
      have : a ≤ 0 := by linarith
      have : 0 ≤ a := by linarith
      exact ha0 (by linarith)
  have hfr : Module.finrank ℚ (LinearMap.range L) + 1 = Fintype.card Q := by
    have h := LinearMap.finrank_range_add_finrank_ker L
    rw [hker, finrank_span_singleton hind0, Module.finrank_fintype_fun_eq_card] at h
    exact h
  have htop : LinearMap.range L ⊔ (ℚ ∙ ind) = ⊤ := by
    apply Submodule.eq_top_of_finrank_eq
    have h := Submodule.finrank_sup_add_finrank_inf_eq (LinearMap.range L) (ℚ ∙ ind)
    rw [hdisj, finrank_bot, finrank_span_singleton hind0, add_zero] at h
    rw [h, hfr, Module.finrank_fintype_fun_eq_card]
  have hg : g ∈ LinearMap.range L ⊔ (ℚ ∙ ind) := by rw [htop]; trivial
  obtain ⟨y, hy, z, hz, hyz⟩ := Submodule.mem_sup.mp hg
  obtain ⟨f, rfl⟩ := LinearMap.mem_range.mp hy
  obtain ⟨μ, rfl⟩ := Submodule.mem_span_singleton.mp hz
  refine ⟨f, μ, fun q hq => ?_⟩
  have h := congrFun hyz q
  rw [Pi.add_apply, Pi.smul_apply, hindC q hq, smul_eq_mul, mul_one, hLC f q hq] at h
  linarith

end Readout


theorem sum_range_two_mul (F : ℕ → ℚ) (n : ℕ) :
    ∑ x ∈ Finset.range (2 * n), F x = ∑ x ∈ Finset.range n, (F (2 * x) + F (2 * x + 1)) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [show 2 * (n + 1) = 2 * n + 1 + 1 by ring, Finset.sum_range_succ, Finset.sum_range_succ,
      ih, Finset.sum_range_succ]
    ring

theorem bitsN_even (L x : ℕ) : bitsN (L + 1) (2 * x) = false :: bitsN L x := by
  simp [bitsN]

theorem bitsN_odd (L x : ℕ) : bitsN (L + 1) (2 * x + 1) = true :: bitsN L x := by
  simp only [bitsN]
  have h1 : (2 * x + 1) / 2 = x := by omega
  rw [h1]; simp

namespace Readout

variable {Q : Type} (M : Readout Q)

/-! ### The martingale part of a run -/

/-- The martingale increment `w(q,b) - μ + f(next) - f(q)`. -/
def dinc (f : Q → ℚ) (μ : ℚ) (q : Q) (b : Bool) : ℚ :=
  M.weight q b - μ + f (M.step q b) - f q

/-- The martingale sum along a run. -/
def mart (f : Q → ℚ) (μ : ℚ) : Q → List Bool → ℚ
  | _, [] => 0
  | q, b :: w => M.dinc f μ q b + mart f μ (M.step q b) w

variable (f : Q → ℚ) (μ : ℚ)

theorem cost_eq (q : Q) (w : List Bool) :
    M.cost q w = μ * w.length + M.mart f μ q w + f q - f (M.run q w) := by
  induction w generalizing q with
  | nil => simp [cost, mart, run]
  | cons b w ih =>
    simp only [cost, mart, run, ih, dinc, List.length_cons, Nat.cast_add, Nat.cast_one]
    ring

theorem mart_append (q : Q) (w1 w2 : List Bool) :
    M.mart f μ q (w1 ++ w2) = M.mart f μ q w1 + M.mart f μ (M.run q w1) w2 := by
  induction w1 generalizing q with
  | nil => simp [mart, run]
  | cons b w ih => simp only [List.cons_append, mart, run, ih]; ring

theorem abs_mart_le (K : ℚ) (hK : ∀ q b, |M.dinc f μ q b| ≤ K) (q : Q) (w : List Bool) :
    |M.mart f μ q w| ≤ w.length * K := by
  induction w generalizing q with
  | nil => simp [mart]
  | cons b w ih =>
    simp only [mart, List.length_cons, Nat.cast_add, Nat.cast_one]
    have h1 := ih (M.step q b); have h2 := hK q b
    have := abs_add_le (M.dinc f μ q b) (M.mart f μ (M.step q b) w)
    linarith

/-- The Poisson equation on `C`, in the form the martingale needs. -/
def Poisson (C : Finset Q) : Prop :=
  ∀ q ∈ C, (M.weight q false + M.weight q true) / 2 - μ =
    f q - (f (M.step q false) + f (M.step q true)) / 2

theorem dinc_sum {C : Finset Q} (hP : M.Poisson f μ C) {q : Q} (hq : q ∈ C) :
    M.dinc f μ q false + M.dinc f μ q true = 0 := by
  have := hP q hq
  simp only [dinc]; linarith

theorem sum_mart {C : Finset Q} (hC : ∀ q ∈ C, ∀ b, M.step q b ∈ C) (hP : M.Poisson f μ C)
    (L : ℕ) : ∀ q ∈ C, ∑ x ∈ Finset.range (2 ^ L), M.mart f μ q (bitsN L x) = 0 := by
  induction L with
  | zero => intro q _; simp [bitsN, mart]
  | succ L ih =>
    intro q hq
    rw [pow_succ', sum_range_two_mul]
    simp only [bitsN_even, bitsN_odd, mart]
    rw [Finset.sum_congr rfl (fun x _ => by ring :
      ∀ x ∈ Finset.range (2 ^ L),
        M.dinc f μ q false + M.mart f μ (M.step q false) (bitsN L x) +
          (M.dinc f μ q true + M.mart f μ (M.step q true) (bitsN L x)) =
        (M.dinc f μ q false + M.dinc f μ q true) + M.mart f μ (M.step q false) (bitsN L x) +
          M.mart f μ (M.step q true) (bitsN L x))]
    rw [Finset.sum_add_distrib, Finset.sum_add_distrib, ih _ (hC q hq false),
      ih _ (hC q hq true), M.dinc_sum f μ hP hq]
    simp

theorem sum_mart_sq {C : Finset Q} (hC : ∀ q ∈ C, ∀ b, M.step q b ∈ C) (hP : M.Poisson f μ C)
    (K : ℚ) (hK : ∀ q b, |M.dinc f μ q b| ≤ K) (L : ℕ) :
    ∀ q ∈ C, ∑ x ∈ Finset.range (2 ^ L), (M.mart f μ q (bitsN L x)) ^ 2 ≤ 2 ^ L * L * K ^ 2 := by
  induction L with
  | zero => intro q _; simp [bitsN, mart]
  | succ L ih =>
    intro q hq
    rw [pow_succ', sum_range_two_mul]
    simp only [bitsN_even, bitsN_odd, mart]
    set d0 := M.dinc f μ q false
    set d1 := M.dinc f μ q true
    have hd : d0 + d1 = 0 := M.dinc_sum f μ hP hq
    rw [Finset.sum_congr rfl (fun x _ => by ring :
      ∀ x ∈ Finset.range (2 ^ L),
        (d0 + M.mart f μ (M.step q false) (bitsN L x)) ^ 2 +
          (d1 + M.mart f μ (M.step q true) (bitsN L x)) ^ 2 =
        (d0 ^ 2 + d1 ^ 2) + 2 * d0 * M.mart f μ (M.step q false) (bitsN L x) +
          2 * d1 * M.mart f μ (M.step q true) (bitsN L x) +
          (M.mart f μ (M.step q false) (bitsN L x)) ^ 2 +
          (M.mart f μ (M.step q true) (bitsN L x)) ^ 2)]
    rw [Finset.sum_add_distrib, Finset.sum_add_distrib, Finset.sum_add_distrib,
      Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum,
      M.sum_mart f μ hC hP L _ (hC q hq false), M.sum_mart f μ hC hP L _ (hC q hq true)]
    have h0 := ih _ (hC q hq false)
    have h1 := ih _ (hC q hq true)
    have hd0 : d0 ^ 2 ≤ K ^ 2 := by
      have := hK q false; rw [sq_le_sq]; exact le_trans this (le_abs_self K)
    have hd1 : d1 ^ 2 ≤ K ^ 2 := by
      have := hK q true; rw [sq_le_sq]; exact le_trans this (le_abs_self K)
    simp only [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
    push_cast
    have h2L : (0 : ℚ) ≤ 2 ^ L := by positivity
    have hm := mul_le_mul_of_nonneg_left (add_le_add hd0 hd1) h2L
    have e : (2 : ℚ) ^ (L + 1) * (L + 1) * K ^ 2 =
        2 ^ L * (K ^ 2 + K ^ 2) + 2 ^ L * L * K ^ 2 + 2 ^ L * L * K ^ 2 := by ring
    rw [e]
    linarith

theorem abs_le_aux (m lam : ℚ) (hl : 0 < lam) : |m| ≤ lam + m ^ 2 / lam := by
  rcases le_or_gt |m| lam with h | h
  · have : 0 ≤ m ^ 2 / lam := by positivity
    linarith
  · have h2 : |m| * lam ≤ m ^ 2 := by
      rw [← sq_abs]; nlinarith [abs_nonneg m]
    have : |m| ≤ m ^ 2 / lam := by rw [le_div_iff₀ hl]; exact h2
    linarith

/-- Block extremal cost: the sum over the component of the absolute
martingale on a word. -/
def gBlock (C : Finset Q) (w : List Bool) : ℚ :=
  ∑ q ∈ C, |M.mart f μ q w|

/-- The total block cost over all `ℓ`-bit words. -/
def gSum (C : Finset Q) (ℓ : ℕ) : ℚ :=
  ∑ x ∈ Finset.range (2 ^ ℓ), M.gBlock f μ C (bitsN ℓ x)

theorem gBlock_nonneg (C : Finset Q) (w : List Bool) : 0 ≤ M.gBlock f μ C w :=
  Finset.sum_nonneg (fun _ _ => abs_nonneg _)

theorem gBlock_le (C : Finset Q) (K : ℚ) (hK : ∀ q b, |M.dinc f μ q b| ≤ K) (w : List Bool) :
    M.gBlock f μ C w ≤ C.card * (w.length * K) := by
  unfold gBlock
  calc ∑ q ∈ C, |M.mart f μ q w| ≤ ∑ q ∈ C, (w.length * K : ℚ) :=
        Finset.sum_le_sum (fun q _ => M.abs_mart_le f μ K hK q w)
    _ = C.card * (w.length * K) := by simp

theorem gSum_le {C : Finset Q} (hC : ∀ q ∈ C, ∀ b, M.step q b ∈ C) (hP : M.Poisson f μ C)
    (K : ℚ) (hK : ∀ q b, |M.dinc f μ q b| ≤ K) (ℓ : ℕ) (lam : ℚ) (hl : 0 < lam) :
    M.gSum f μ C ℓ ≤ C.card * (2 ^ ℓ * lam + 2 ^ ℓ * ℓ * K ^ 2 / lam) := by
  unfold gSum gBlock
  rw [Finset.sum_comm]
  have : ∀ q ∈ C, ∑ x ∈ Finset.range (2 ^ ℓ), |M.mart f μ q (bitsN ℓ x)| ≤
      2 ^ ℓ * lam + 2 ^ ℓ * ℓ * K ^ 2 / lam := by
    intro q hq
    calc ∑ x ∈ Finset.range (2 ^ ℓ), |M.mart f μ q (bitsN ℓ x)|
        ≤ ∑ x ∈ Finset.range (2 ^ ℓ), (lam + (M.mart f μ q (bitsN ℓ x)) ^ 2 / lam) :=
          Finset.sum_le_sum (fun x _ => abs_le_aux _ _ hl)
      _ = 2 ^ ℓ * lam + (∑ x ∈ Finset.range (2 ^ ℓ), (M.mart f μ q (bitsN ℓ x)) ^ 2) / lam := by
          rw [Finset.sum_add_distrib, Finset.sum_div]; simp
      _ ≤ 2 ^ ℓ * lam + 2 ^ ℓ * ℓ * K ^ 2 / lam := by
          have := M.sum_mart_sq f μ hC hP K hK ℓ q hq
          have : (∑ x ∈ Finset.range (2 ^ ℓ), (M.mart f μ q (bitsN ℓ x)) ^ 2) / lam ≤
              2 ^ ℓ * ℓ * K ^ 2 / lam := div_le_div_of_nonneg_right this hl.le
          linarith
  calc ∑ q ∈ C, ∑ x ∈ Finset.range (2 ^ ℓ), |M.mart f μ q (bitsN ℓ x)|
      ≤ ∑ q ∈ C, (2 ^ ℓ * lam + 2 ^ ℓ * ℓ * K ^ 2 / lam : ℚ) := Finset.sum_le_sum this
    _ = C.card * (2 ^ ℓ * lam + 2 ^ ℓ * ℓ * K ^ 2 / lam) := by
        rw [Finset.sum_const, nsmul_eq_mul]

theorem gSum_small {C : Finset Q} (hC : ∀ q ∈ C, ∀ b, M.step q b ∈ C) (hP : M.Poisson f μ C)
    (K : ℚ) (hK : ∀ q b, |M.dinc f μ q b| ≤ K) (γ : ℚ) (hγ : 0 < γ) :
    ∃ ℓ0 : ℕ, ∀ ℓ ≥ ℓ0, M.gSum f μ C ℓ ≤ 2 ^ ℓ * ℓ * γ := by
  set n : ℚ := (C.card : ℚ)
  have hn : 0 ≤ n := by positivity
  set lam : ℚ := 2 * n * K ^ 2 / γ + 1
  have hl : 0 < lam := by positivity
  obtain ⟨ℓ0, hℓ0⟩ := exists_nat_gt (2 * n * lam / γ)
  refine ⟨ℓ0, fun ℓ hℓ => ?_⟩
  have h := M.gSum_le f μ hC hP K hK ℓ lam hl
  have hℓ' : (2 * n * lam / γ : ℚ) ≤ ℓ := by
    have : (ℓ0 : ℚ) ≤ ℓ := by exact_mod_cast hℓ
    linarith
  have h2 : (0 : ℚ) < 2 ^ ℓ := by positivity
  have hA : n * lam ≤ ℓ * γ / 2 := by
    rw [div_le_iff₀ hγ] at hℓ'; linarith
  have hB : n * (ℓ * K ^ 2 / lam) ≤ ℓ * γ / 2 := by
    have hlam : 2 * n * K ^ 2 ≤ γ * lam := by
      have : γ * lam = 2 * n * K ^ 2 + γ := by
        simp only [lam]; field_simp
      nlinarith
    rw [show n * (ℓ * K ^ 2 / lam) = ℓ * (n * K ^ 2) / lam by ring, div_le_iff₀ hl]
    have hℓ0' : (0 : ℚ) ≤ ℓ := by positivity
    nlinarith
  calc M.gSum f μ C ℓ ≤ n * (2 ^ ℓ * lam + 2 ^ ℓ * ℓ * K ^ 2 / lam) := h
    _ = 2 ^ ℓ * (n * lam + n * (ℓ * K ^ 2 / lam)) := by ring
    _ ≤ 2 ^ ℓ * (ℓ * γ / 2 + ℓ * γ / 2) := by gcongr
    _ = 2 ^ ℓ * ℓ * γ := by ring

end Readout


namespace Readout

variable {Q : Type} (M : Readout Q) (f : Q → ℚ) (μ : ℚ)

/-! ### Block bracketing of a run inside the component -/

theorem bracket_zero {C : Finset Q} (hC : ∀ q ∈ C, ∀ b, M.step q b ∈ C)
    (K : ℚ) (hK : ∀ q b, |M.dinc f μ q b| ≤ K) (hK0 : 0 ≤ K) (ℓ : ℕ) (hℓ : 1 ≤ ℓ) (L : ℕ) :
    ∀ x : ℕ, ∀ q ∈ C, |M.mart f μ q (bitsN L x)| ≤ ℓ * K +
      ∑ j ∈ Finset.range L,
        (if j % ℓ = 0 then M.gBlock f μ C (bitsN ℓ (x / 2 ^ j)) else 0) := by
  induction L using Nat.strong_induction_on with
  | _ L ih =>
    intro x q hq
    have hnn : ∀ (L' : ℕ) (x' : ℕ), 0 ≤ ∑ j ∈ Finset.range L',
        (if j % ℓ = 0 then M.gBlock f μ C (bitsN ℓ (x' / 2 ^ j)) else 0) := by
      intro L' x'
      apply Finset.sum_nonneg; intro j _
      split_ifs
      · exact M.gBlock_nonneg f μ C _
      · exact le_refl 0
    rcases lt_or_ge L ℓ with hL | hL
    · have h1 := M.abs_mart_le f μ K hK q (bitsN L x)
      rw [bitsN_length] at h1
      have : (L : ℚ) * K ≤ ℓ * K := by
        apply mul_le_mul_of_nonneg_right _ hK0; exact_mod_cast hL.le
      have := hnn L x
      linarith
    · obtain ⟨L', rfl⟩ := Nat.exists_eq_add_of_le hL
      rw [bitsN_add, M.mart_append]
      have hq' := M.run_mem hC hq (bitsN ℓ x)
      have h1 : |M.mart f μ q (bitsN ℓ x)| ≤ M.gBlock f μ C (bitsN ℓ x) :=
        Finset.single_le_sum (f := fun q => |M.mart f μ q (bitsN ℓ x)|)
          (fun _ _ => abs_nonneg _) hq
      have h2 := ih L' (by omega) (x / 2 ^ ℓ) _ hq'
      have h3 := abs_add_le (M.mart f μ q (bitsN ℓ x))
        (M.mart f μ (M.run q (bitsN ℓ x)) (bitsN L' (x / 2 ^ ℓ)))
      rw [Finset.sum_range_add]
      have h4 : M.gBlock f μ C (bitsN ℓ x) ≤ ∑ j ∈ Finset.range ℓ,
          (if j % ℓ = 0 then M.gBlock f μ C (bitsN ℓ (x / 2 ^ j)) else 0) := by
        have := Finset.single_le_sum (s := Finset.range ℓ)
          (f := fun j => if j % ℓ = 0 then M.gBlock f μ C (bitsN ℓ (x / 2 ^ j)) else 0)
          (fun j _ => by
            split_ifs
            · exact M.gBlock_nonneg f μ C _
            · exact le_refl 0)
          (Finset.mem_range.mpr (by omega : 0 < ℓ))
        simpa using this
      have h5 : ∑ j ∈ Finset.range L',
          (if (ℓ + j) % ℓ = 0 then M.gBlock f μ C (bitsN ℓ (x / 2 ^ (ℓ + j))) else 0) =
          ∑ j ∈ Finset.range L',
          (if j % ℓ = 0 then M.gBlock f μ C (bitsN ℓ (x / 2 ^ ℓ / 2 ^ j)) else 0) := by
        apply Finset.sum_congr rfl; intro j _
        rw [Nat.add_mod_left, Nat.div_div_eq_div_mul, ← pow_add]
      rw [h5]
      linarith

theorem bracket_offset {C : Finset Q} (hC : ∀ q ∈ C, ∀ b, M.step q b ∈ C)
    (K : ℚ) (hK : ∀ q b, |M.dinc f μ q b| ≤ K) (hK0 : 0 ≤ K) (ℓ : ℕ) (hℓ : 1 ≤ ℓ)
    (o : ℕ) (ho : o < ℓ) (L x : ℕ) (q : Q) (hq : q ∈ C) :
    |M.mart f μ q (bitsN L x)| ≤ 2 * ℓ * K +
      ∑ j ∈ Finset.range L,
        (if j % ℓ = o then M.gBlock f μ C (bitsN ℓ (x / 2 ^ j)) else 0) := by
  have hnn : 0 ≤ ∑ j ∈ Finset.range L,
      (if j % ℓ = o then M.gBlock f μ C (bitsN ℓ (x / 2 ^ j)) else 0) := by
    apply Finset.sum_nonneg; intro j _
    split_ifs
    · exact M.gBlock_nonneg f μ C _
    · exact le_refl 0
  have hℓK : (o : ℚ) * K ≤ ℓ * K := by
    apply mul_le_mul_of_nonneg_right _ hK0; exact_mod_cast ho.le
  have hℓK0 : (0 : ℚ) ≤ ℓ * K := by positivity
  rcases le_or_gt L o with hL | hL
  · have h1 := M.abs_mart_le f μ K hK q (bitsN L x)
    rw [bitsN_length] at h1
    have : (L : ℚ) * K ≤ o * K := by
      apply mul_le_mul_of_nonneg_right _ hK0; exact_mod_cast hL
    linarith
  · obtain ⟨L', rfl⟩ := Nat.exists_eq_add_of_le hL.le
    rw [bitsN_add, M.mart_append]
    have h1 := M.abs_mart_le f μ K hK q (bitsN o x)
    rw [bitsN_length] at h1
    have h2 := M.bracket_zero f μ hC K hK hK0 ℓ hℓ L' (x / 2 ^ o) _ (M.run_mem hC hq (bitsN o x))
    have h3 := abs_add_le (M.mart f μ q (bitsN o x))
      (M.mart f μ (M.run q (bitsN o x)) (bitsN L' (x / 2 ^ o)))
    rw [Finset.sum_range_add]
    have h4 : 0 ≤ ∑ j ∈ Finset.range o,
        (if j % ℓ = o then M.gBlock f μ C (bitsN ℓ (x / 2 ^ j)) else 0) := by
      apply Finset.sum_nonneg; intro j _
      split_ifs
      · exact M.gBlock_nonneg f μ C _
      · exact le_refl 0
    have h5 : ∑ j ∈ Finset.range L',
        (if j % ℓ = 0 then M.gBlock f μ C (bitsN ℓ (x / 2 ^ o / 2 ^ j)) else 0) ≤
        ∑ j ∈ Finset.range L',
        (if (o + j) % ℓ = o then M.gBlock f μ C (bitsN ℓ (x / 2 ^ (o + j))) else 0) := by
      apply Finset.sum_le_sum; intro j _
      by_cases hj : j % ℓ = 0
      · have : (o + j) % ℓ = o := by
          rw [Nat.add_mod, hj, add_zero, Nat.mod_mod, Nat.mod_eq_of_lt ho]
        rw [ite_of_pos hj, ite_of_pos this, Nat.div_div_eq_div_mul, ← pow_add]
      · rw [ite_of_neg hj]
        split_ifs
        · exact M.gBlock_nonneg f μ C _
        · exact le_refl 0
    linarith

theorem bracket {C : Finset Q} (hC : ∀ q ∈ C, ∀ b, M.step q b ∈ C)
    (K : ℚ) (hK : ∀ q b, |M.dinc f μ q b| ≤ K) (hK0 : 0 ≤ K) (ℓ : ℕ) (hℓ : 1 ≤ ℓ)
    (L x : ℕ) (q : Q) (hq : q ∈ C) :
    ℓ * |M.mart f μ q (bitsN L x)| ≤
      ∑ j ∈ Finset.range L, M.gBlock f μ C (bitsN ℓ (x / 2 ^ j)) + 2 * ℓ ^ 2 * K := by
  have h : ∀ o ∈ Finset.range ℓ, |M.mart f μ q (bitsN L x)| ≤ 2 * ℓ * K +
      ∑ j ∈ Finset.range L,
        (if j % ℓ = o then M.gBlock f μ C (bitsN ℓ (x / 2 ^ j)) else 0) :=
    fun o ho => M.bracket_offset f μ hC K hK hK0 ℓ hℓ o (Finset.mem_range.mp ho) L x q hq
  have hs := Finset.sum_le_sum h
  rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul, Finset.sum_add_distrib,
    Finset.sum_comm] at hs
  have he : ∑ j ∈ Finset.range L, ∑ o ∈ Finset.range ℓ,
      (if j % ℓ = o then M.gBlock f μ C (bitsN ℓ (x / 2 ^ j)) else 0) =
      ∑ j ∈ Finset.range L, M.gBlock f μ C (bitsN ℓ (x / 2 ^ j)) := by
    apply Finset.sum_congr rfl; intro j _
    rw [Finset.sum_ite_eq, ite_of_pos (Finset.mem_range.mpr (Nat.mod_lt _ (by omega)))]
  rw [he] at hs
  have : ∑ o ∈ Finset.range ℓ, (2 * ℓ * K : ℚ) = 2 * ℓ ^ 2 * K := by
    rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]; ring
  linarith

end Readout


/-! ### Counting lemmas for windows -/

theorem card_le_of_diam (S : Finset ℕ) (T : ℕ) (h : ∀ a ∈ S, ∀ b ∈ S, a ≤ b → b - a ≤ T) :
    S.card ≤ T + 1 := by
  rcases S.eq_empty_or_nonempty with hS | hS
  · simp [hS]
  · set a0 := S.min' hS
    have hsub : S ⊆ Finset.Icc a0 (a0 + T) := by
      intro b hb
      have h1 : a0 ≤ b := S.min'_le b hb
      have h2 := h a0 (S.min'_mem hS) b hb h1
      rw [Finset.mem_Icc]; omega
    have := Finset.card_le_card hsub
    rw [Nat.card_Icc] at this
    omega

theorem ap_window_card (c1 m K p ℓ v : ℕ) (hm : 0 < m) (h1 : 4 * m ≤ 2 ^ K) (h2 : K ≤ p)
    (h3 : 8 * 2 ^ (p - K + ℓ) ≤ m) (h4 : 8 * 2 ^ ℓ ≤ 2 ^ K) :
    ((Finset.Ico (2 ^ K) (2 ^ (K + 1))).filter
      (fun s => (c1 + m * s) / 2 ^ p % 2 ^ ℓ = v)).card * 2 ^ ℓ ≤ 2 * 2 ^ K := by
  set S := (Finset.Ico (2 ^ K) (2 ^ (K + 1))).filter
      (fun s => (c1 + m * s) / 2 ^ p % 2 ^ ℓ = v) with hSdef
  set kf : ℕ → ℕ := fun s => (c1 + m * s) / 2 ^ (p + ℓ) with hkf
  set A := m * 2 ^ K / 2 ^ (p + ℓ)
  set B := 2 ^ p / m
  have hP0 : 0 < 2 ^ p := Nat.two_pow_pos p
  have hE0 : 0 < 2 ^ ℓ := Nat.two_pow_pos ℓ
  have hkfe : ∀ s, (c1 + m * s) / 2 ^ p = 2 ^ ℓ * kf s + (c1 + m * s) / 2 ^ p % 2 ^ ℓ := by
    intro s
    simp only [hkf, pow_add, ← Nat.div_div_eq_div_mul]
    exact (Nat.div_add_mod _ _).symm
  -- each fiber of `kf` is short
  have hfib : ∀ k ∈ S.image kf, (S.filter (fun s => kf s = k)).card ≤ B + 1 := by
    intro k _
    apply card_le_of_diam
    intro a ha b hb hab
    simp only [hSdef, Finset.mem_filter] at ha hb
    have heq : (c1 + m * a) / 2 ^ p = (c1 + m * b) / 2 ^ p := by
      rw [hkfe a, hkfe b, ha.1.2, hb.1.2, ha.2, hb.2]
    have hlt : m * (b - a) < 2 ^ p := by
      have e1 := Nat.div_add_mod (c1 + m * a) (2 ^ p)
      have e2 := Nat.div_add_mod (c1 + m * b) (2 ^ p)
      have e3 := Nat.mod_lt (c1 + m * a) hP0
      have e4 := Nat.mod_lt (c1 + m * b) hP0
      rw [heq] at e1
      have : m * b = m * a + m * (b - a) := by
        rw [← Nat.mul_add, Nat.add_sub_cancel' hab]
      omega
    have : (b - a) * m ≤ 2 ^ p := by rw [mul_comm]; exact hlt.le
    exact (Nat.le_div_iff_mul_le hm).mpr this
  -- the image of `kf` is short
  have himg : (S.image kf).card ≤ A + 2 := by
    have := card_le_of_diam (S.image kf) (A + 1) (by
      intro k1 hk1 k2 hk2 hk
      simp only [Finset.mem_image] at hk1 hk2
      obtain ⟨s1, hs1, rfl⟩ := hk1
      obtain ⟨s2, hs2, rfl⟩ := hk2
      simp only [hSdef, Finset.mem_filter, Finset.mem_Ico] at hs1 hs2
      have hD0 : 0 < 2 ^ (p + ℓ) := Nat.two_pow_pos _
      have hdiff : c1 + m * s2 < c1 + m * s1 + m * 2 ^ K := by
        have : s2 < s1 + 2 ^ K := by rw [pow_succ] at hs2; omega
        nlinarith
      have e1 : c1 + m * s1 < kf s1 * 2 ^ (p + ℓ) + 2 ^ (p + ℓ) := Nat.lt_div_mul_add hD0
      have e2 : kf s2 * 2 ^ (p + ℓ) ≤ c1 + m * s2 := Nat.div_mul_le_self _ _
      have hk : (kf s2 - kf s1 - 1) * 2 ^ (p + ℓ) ≤ m * 2 ^ K := by
        rcases le_or_gt (kf s2) (kf s1 + 1) with h | h
        · have : kf s2 - kf s1 - 1 = 0 := by omega
          rw [this]; simp
        · obtain ⟨t, ht⟩ : ∃ t, kf s2 = kf s1 + 1 + t := ⟨kf s2 - kf s1 - 1, by omega⟩
          have h' : kf s2 - kf s1 - 1 = t := by omega
          have h'' : kf s2 * 2 ^ (p + ℓ) =
              kf s1 * 2 ^ (p + ℓ) + 2 ^ (p + ℓ) + t * 2 ^ (p + ℓ) := by rw [ht]; ring
          rw [h']
          omega
      have := (Nat.le_div_iff_mul_le (Nat.two_pow_pos (p + ℓ))).mpr hk
      omega)
    omega
  have hcard : S.card ≤ (A + 2) * (B + 1) := by
    rw [Finset.card_eq_sum_card_image kf S]
    calc ∑ k ∈ S.image kf, (S.filter (fun s => kf s = k)).card
        ≤ ∑ k ∈ S.image kf, (B + 1) := Finset.sum_le_sum hfib
      _ = (S.image kf).card * (B + 1) := by rw [Finset.sum_const, smul_eq_mul]
      _ ≤ (A + 2) * (B + 1) := Nat.mul_le_mul_right _ himg
  -- numerics
  have hA : A * 2 ^ (p + ℓ) ≤ m * 2 ^ K := Nat.div_mul_le_self _ _
  have hB : B * m ≤ 2 ^ p := Nat.div_mul_le_self _ _
  have hKp : 2 ^ K ≤ 2 ^ p := Nat.pow_le_pow_right (by norm_num) h2
  have hpK : 2 ^ p = 2 ^ K * 2 ^ (p - K) := by rw [← pow_add, Nat.add_sub_cancel' h2]
  have hAB : A * B * 2 ^ ℓ ≤ 2 ^ K := by
    have : A * B * 2 ^ ℓ * (m * 2 ^ p) ≤ 2 ^ K * (m * 2 ^ p) := by
      calc A * B * 2 ^ ℓ * (m * 2 ^ p) = (A * 2 ^ (p + ℓ)) * (B * m) := by ring
        _ ≤ (m * 2 ^ K) * 2 ^ p := Nat.mul_le_mul hA hB
        _ = 2 ^ K * (m * 2 ^ p) := by ring
    exact Nat.le_of_mul_le_mul_right this (Nat.mul_pos hm hP0)
  have hA2 : A * 2 ^ ℓ ≤ m := by
    have : A * 2 ^ ℓ * 2 ^ p ≤ m * 2 ^ p := by
      calc A * 2 ^ ℓ * 2 ^ p = A * 2 ^ (p + ℓ) := by ring
        _ ≤ m * 2 ^ K := hA
        _ ≤ m * 2 ^ p := Nat.mul_le_mul_left _ hKp
    exact Nat.le_of_mul_le_mul_right this hP0
  have hB2 : 8 * (B * 2 ^ ℓ) ≤ 2 ^ K := by
    have : 8 * (B * 2 ^ ℓ) * 2 ^ (p - K) ≤ 2 ^ K * 2 ^ (p - K) := by
      calc 8 * (B * 2 ^ ℓ) * 2 ^ (p - K) = B * (8 * 2 ^ (p - K + ℓ)) := by ring
        _ ≤ B * m := Nat.mul_le_mul_left _ h3
        _ ≤ 2 ^ p := hB
        _ = 2 ^ K * 2 ^ (p - K) := hpK
    exact Nat.le_of_mul_le_mul_right this (Nat.two_pow_pos _)
  calc S.card * 2 ^ ℓ ≤ (A + 2) * (B + 1) * 2 ^ ℓ := Nat.mul_le_mul_right _ hcard
    _ = A * B * 2 ^ ℓ + A * 2 ^ ℓ + 2 * (B * 2 ^ ℓ) + 2 * 2 ^ ℓ := by ring
    _ ≤ 2 * 2 ^ K := by omega

/-- Summing a nonnegative function of an `ℓ`-bit window over a set whose
window counts are bounded. -/
theorem sum_window_le (S : Finset ℕ) (φ : ℕ → ℕ) (G : ℕ → ℚ) (hG : ∀ v, 0 ≤ G v)
    (ℓ B : ℕ) (hB : ∀ v < 2 ^ ℓ, (S.filter (fun j => φ j % 2 ^ ℓ = v)).card ≤ B) :
    ∑ j ∈ S, G (φ j % 2 ^ ℓ) ≤ B * ∑ v ∈ Finset.range (2 ^ ℓ), G v := by
  rw [← Finset.sum_fiberwise_of_maps_to (s := S) (t := Finset.range (2 ^ ℓ))
    (g := fun j => φ j % 2 ^ ℓ)
    (fun j _ => Finset.mem_range.mpr (Nat.mod_lt _ (Nat.two_pow_pos ℓ)))]
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro v hv
  rw [Finset.sum_congr rfl (fun j hj => by rw [(Finset.mem_filter.mp hj).2] :
    ∀ j ∈ S.filter (fun j => φ j % 2 ^ ℓ = v), G (φ j % 2 ^ ℓ) = G v)]
  rw [Finset.sum_const, nsmul_eq_mul]
  have := hB v (Finset.mem_range.mp hv)
  have : ((S.filter (fun j => φ j % 2 ^ ℓ = v)).card : ℚ) ≤ B := by exact_mod_cast this
  exact mul_le_mul_of_nonneg_right this (hG v)


/-! ### The order of 2 modulo powers of 3 -/

theorem two_pow_odd_mod_three (t : ℕ) : 2 ^ (2 * t + 1) % 3 = 2 := by
  induction t with
  | zero => norm_num
  | succ t ih =>
    rw [show 2 * (t + 1) + 1 = 2 * t + 1 + 2 by ring, pow_add, Nat.mul_mod, ih]
    norm_num

theorem order_two_mod_three_pow (d n : ℕ) (hd : 1 ≤ d) (h : 3 ^ d ∣ 2 ^ n - 1) :
    2 * 3 ^ (d - 1) ∣ n := by
  have h3 : 3 ∣ 2 ^ n - 1 := dvd_trans (dvd_pow_self 3 (by omega)) h
  obtain ⟨n', hn'⟩ : ∃ n', n = 2 * n' := by
    rcases Nat.even_or_odd n with ⟨t, ht⟩ | ⟨t, ht⟩
    · exact ⟨t, by omega⟩
    · exfalso
      have := two_pow_odd_mod_three t
      rw [← ht] at this
      have h1 : 1 ≤ 2 ^ n := Nat.one_le_two_pow
      omega
  subst hn'
  rcases Nat.eq_zero_or_pos n' with h0 | h0
  · subst h0; simp
  have h4 : 2 ^ (2 * n') = 4 ^ n' := by rw [pow_mul]; norm_num
  rw [h4] at h
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have hv := padicValNat.pow_sub_pow (p := 3) (x := 4) (y := 1) (by decide) (by norm_num)
    (by norm_num) (by norm_num) (n := n') (by omega)
  rw [one_pow] at hv
  have hne : 4 ^ n' - 1 ≠ 0 := by
    have : 4 ≤ 4 ^ n' := by
      calc 4 = 4 ^ 1 := by norm_num
        _ ≤ 4 ^ n' := Nat.pow_le_pow_right (by norm_num) h0
    omega
  have hle : d ≤ padicValNat 3 (4 ^ n' - 1) := (padicValNat_dvd_iff_le hne).mp h
  rw [hv, show (4 : ℕ) - 1 = 3 by norm_num, padicValNat_self] at hle
  have : 3 ^ (d - 1) ∣ n' := by
    have := pow_padicValNat_dvd (p := 3) (n := n')
    exact dvd_trans (pow_dvd_pow 3 (by omega)) this
  exact Nat.mul_dvd_mul_left 2 this

/-! ### The 2-adic digit recurrence of a rational with denominator `3^d` -/

/-- The remainders `ρ_j` of the 2-adic expansion of `-C0/3^d`:
`ρ_0 = -C0`, `ρ_{j+1} = (ρ_j - 3^d * bit_j) / 2`. -/
def rho (d C0 : ℕ) : ℕ → ℤ
  | 0 => -(C0 : ℤ)
  | j + 1 => (rho d C0 j - 3 ^ d * (rho d C0 j % 2)) / 2

theorem rho_succ (d C0 j : ℕ) :
    2 * rho d C0 (j + 1) = rho d C0 j - 3 ^ d * (rho d C0 j % 2) := by
  rw [rho]
  apply Int.mul_ediv_cancel'
  obtain ⟨t, ht⟩ : Odd ((3 : ℤ) ^ d) := Odd.pow (by decide)
  rw [ht]
  have := Int.mul_ediv_add_emod (rho d C0 j) 2
  exact ⟨rho d C0 j / 2 - t * (rho d C0 j % 2), by linarith⟩

theorem rho_le (d C0 : ℕ) (hC : 1 ≤ C0) (j : ℕ) : rho d C0 j ≤ -1 := by
  induction j with
  | zero => simp [rho]; exact_mod_cast hC
  | succ j ih =>
    have h := rho_succ d C0 j
    have h3 : (1 : ℤ) ≤ 3 ^ d := one_le_pow₀ (by norm_num)
    rcases Int.emod_two_eq_zero_or_one (rho d C0 j) with he | he
    · rw [he, mul_zero, sub_zero] at h
      omega
    · rw [he, mul_one] at h
      omega

theorem rho_lower (d C0 j : ℕ) : -(C0 : ℤ) ≤ 2 ^ j * (rho d C0 j + 3 ^ d) := by
  induction j with
  | zero =>
    simp [rho]
  | succ j ih =>
    have h := rho_succ d C0 j
    have he := Int.emod_two_eq_zero_or_one (rho d C0 j)
    have h3 : (0 : ℤ) ≤ 3 ^ d := by positivity
    have h2 : (0 : ℤ) ≤ 2 ^ j := by positivity
    have : 2 ^ (j + 1) * (rho d C0 (j + 1) + 3 ^ d) =
        2 ^ j * (rho d C0 j - 3 ^ d * (rho d C0 j % 2) + 2 * 3 ^ d) := by
      rw [pow_succ, ← h]; ring
    rw [this]
    rcases he with he | he
    · rw [he]; nlinarith
    · rw [he]; nlinarith

theorem rho_ge (d C0 j : ℕ) (hj : C0 < 2 ^ j) : -(3 : ℤ) ^ d ≤ rho d C0 j := by
  have h := rho_lower d C0 j
  have hj' : (C0 : ℤ) < 2 ^ j := by exact_mod_cast hj
  by_contra hc
  push Not at hc
  have : rho d C0 j + 3 ^ d ≤ -1 := by omega
  have h2 : (0 : ℤ) < 2 ^ j := by positivity
  nlinarith

theorem rho_mod (d C0 j : ℕ) : (3 : ℤ) ^ d ∣ 2 ^ j * rho d C0 j + C0 := by
  induction j with
  | zero => simp [rho]
  | succ j ih =>
    have h := rho_succ d C0 j
    have : 2 ^ (j + 1) * rho d C0 (j + 1) + C0 =
        (2 ^ j * rho d C0 j + C0) - 3 ^ d * (2 ^ j * (rho d C0 j % 2)) := by
      rw [pow_succ, mul_assoc, h]; ring
    rw [this]
    exact dvd_sub ih (dvd_mul_right _ _)

theorem rho_period (d C0 : ℕ) (hd : 1 ≤ d) (h3 : ¬ 3 ∣ C0) (j j' : ℕ) (hjj : j ≤ j')
    (heq : rho d C0 j = rho d C0 j') : 2 * 3 ^ (d - 1) ∣ j' - j := by
  apply order_two_mod_three_pow d _ hd
  obtain ⟨n, rfl⟩ := Nat.exists_eq_add_of_le hjj
  rw [Nat.add_sub_cancel_left]
  have h1 := rho_mod d C0 j
  have h2 := rho_mod d C0 (j + n)
  rw [← heq] at h2
  have h4 : (3 : ℤ) ^ d ∣ (2 ^ j * rho d C0 j) * (2 ^ n - 1) := by
    have : (2 ^ j * rho d C0 j) * (2 ^ n - 1) =
        (2 ^ (j + n) * rho d C0 j + C0) - (2 ^ j * rho d C0 j + C0) := by ring
    rw [this]; exact dvd_sub h2 h1
  have hcop : IsCoprime ((3 : ℤ) ^ d) (2 ^ j * rho d C0 j) := by
    apply IsCoprime.pow_left
    rw [Prime.coprime_iff_not_dvd Int.prime_three]
    intro h3'
    have : (3 : ℤ) ∣ C0 := by
      have := (dvd_trans (dvd_pow_self (3 : ℤ) (by omega)) h1)
      have h5 := (Int.dvd_add_right h3').mp this
      exact h5
    exact h3 (by exact_mod_cast this)
  have h5 : (3 : ℤ) ^ d ∣ 2 ^ n - 1 := hcop.dvd_of_dvd_mul_left h4
  have h6 : ((2 ^ n - 1 : ℕ) : ℤ) = 2 ^ n - 1 := by
    rw [Nat.cast_sub Nat.one_le_two_pow]; push_cast; ring
  rw [← h6] at h5
  exact_mod_cast h5

theorem rho_count (d C0 : ℕ) (hd : 1 ≤ d) (hC : 1 ≤ C0) (h3 : ¬ 3 ∣ C0) (j0 : ℕ)
    (hj0 : C0 < 2 ^ j0) (T0 : ℕ) (hT0 : j0 ≤ T0) (J ℓ : ℕ) (c : ℤ) :
    ((Finset.Ico T0 (T0 + J)).filter (fun j => rho d C0 j ≡ c [ZMOD 2 ^ ℓ])).card ≤
      (J / (2 * 3 ^ (d - 1)) + 1) * (3 ^ d / 2 ^ ℓ + 1) := by
  set P := 2 * 3 ^ (d - 1)
  have hP : 0 < P := by positivity
  set S := (Finset.Ico T0 (T0 + J)).filter (fun j => rho d C0 j ≡ c [ZMOD 2 ^ ℓ])
  let φ : ℕ → ℕ × ℕ := fun j => ((rho d C0 j + 3 ^ d).toNat / 2 ^ ℓ, (j - T0) / P)
  have hmaps : ∀ j ∈ S, φ j ∈ Finset.range (3 ^ d / 2 ^ ℓ + 1) ×ˢ Finset.range (J / P + 1) := by
    intro j hj
    simp only [S, Finset.mem_filter, Finset.mem_Ico] at hj
    have hlo := rho_ge d C0 j (lt_of_lt_of_le hj0 (Nat.pow_le_pow_right (by norm_num)
      (le_trans hT0 hj.1.1)))
    have hhi := rho_le d C0 hC j
    simp only [φ, Finset.mem_product, Finset.mem_range]
    constructor
    · apply Nat.lt_succ_of_le
      apply Nat.div_le_div_right
      have : (rho d C0 j + 3 ^ d).toNat ≤ ((3 : ℤ) ^ d).toNat := by omega
      simpa using this
    · apply Nat.lt_succ_of_le
      apply Nat.div_le_div_right
      omega
  have hinj : Set.InjOn φ S := by
    intro j hj j' hj' he
    simp only [S, Finset.coe_filter, Finset.mem_Ico, Set.mem_ofPred_eq] at hj hj'
    simp only [φ, Prod.mk.injEq] at he
    have hlo := rho_ge d C0 j (lt_of_lt_of_le hj0 (Nat.pow_le_pow_right (by norm_num)
      (le_trans hT0 hj.1.1)))
    have hlo' := rho_ge d C0 j' (lt_of_lt_of_le hj0 (Nat.pow_le_pow_right (by norm_num)
      (le_trans hT0 hj'.1.1)))
    -- equal remainders
    have hr : rho d C0 j = rho d C0 j' := by
      have hm : (rho d C0 j + 3 ^ d) % 2 ^ ℓ = (rho d C0 j' + 3 ^ d) % 2 ^ ℓ := by
        have := (hj.2.trans hj'.2.symm)
        exact Int.ModEq.add_right _ this
      have hq : (rho d C0 j + 3 ^ d) / 2 ^ ℓ = (rho d C0 j' + 3 ^ d) / 2 ^ ℓ := by
        have e1 : ((rho d C0 j + 3 ^ d).toNat : ℤ) = rho d C0 j + 3 ^ d := Int.toNat_of_nonneg (by omega)
        have e2 : ((rho d C0 j' + 3 ^ d).toNat : ℤ) = rho d C0 j' + 3 ^ d :=
          Int.toNat_of_nonneg (by omega)
        rw [← e1, ← e2]
        have := he.1
        have : (((rho d C0 j + 3 ^ d).toNat / 2 ^ ℓ : ℕ) : ℤ) =
            (((rho d C0 j' + 3 ^ d).toNat / 2 ^ ℓ : ℕ) : ℤ) := by rw [this]
        push_cast at this
        exact this
      have e1 := Int.mul_ediv_add_emod (rho d C0 j + 3 ^ d) (2 ^ ℓ)
      have e2 := Int.mul_ediv_add_emod (rho d C0 j' + 3 ^ d) (2 ^ ℓ)
      rw [hm, hq] at e1
      linarith
    rcases le_total j j' with hle | hle
    · have hdv := rho_period d C0 hd h3 j j' hle hr
      have hq := he.2
      obtain ⟨t, ht⟩ := hdv
      have h1 := Nat.div_add_mod (j - T0) P
      have h2 := Nat.div_add_mod (j' - T0) P
      have h1' := Nat.mod_lt (j - T0) hP
      have h2' := Nat.mod_lt (j' - T0) hP
      rw [hq] at h1
      have : P * t < P * 1 := by
        rw [← ht]; omega
      have : t = 0 := by
        have := Nat.lt_of_mul_lt_mul_left this; omega
      subst this
      omega
    · have hdv := rho_period d C0 hd h3 j' j hle hr.symm
      have hq := he.2
      obtain ⟨t, ht⟩ := hdv
      have h1 := Nat.div_add_mod (j - T0) P
      have h2 := Nat.div_add_mod (j' - T0) P
      have h1' := Nat.mod_lt (j - T0) hP
      have h2' := Nat.mod_lt (j' - T0) hP
      rw [hq] at h1
      have : P * t < P * 1 := by
        rw [← ht]; omega
      have : t = 0 := by
        have := Nat.lt_of_mul_lt_mul_left this; omega
      subst this
      omega
  have := Finset.card_le_card_of_injOn φ hmaps hinj
  rw [Finset.card_product, Finset.card_range, Finset.card_range] at this
  rw [mul_comm]; exact this


/-! ### Valuation chains of the odd map -/

/-- The affine constant of a valuation word: `vB [] = 0`,
`vB (v :: V) = 3^|V| + 2^v * vB V`. -/
def vB : List ℕ → ℕ
  | [] => 0
  | v :: V => 3 ^ V.length + 2 ^ v * vB V

/-- `x` reaches `x'` through odd steps `3x+1 = 2^v x1` with the
valuations `V`. -/
def VChain : List ℕ → ℕ → ℕ → Prop
  | [], x, x' => x' = x
  | v :: V, x, x' => ∃ x1, 3 * x + 1 = 2 ^ v * x1 ∧ x1 % 2 = 1 ∧ VChain V x1 x'

theorem vchain_eq (V : List ℕ) : ∀ x x', VChain V x x' →
    3 ^ V.length * x + vB V = 2 ^ V.sum * x' := by
  induction V with
  | nil => intro x x' h; simp only [VChain] at h; subst h; simp [vB]
  | cons v V ih =>
    intro x x' h
    obtain ⟨x1, h1, _, h3⟩ := h
    have := ih x1 x' h3
    simp only [List.length_cons, List.sum_cons, vB]
    calc 3 ^ (V.length + 1) * x + (3 ^ V.length + 2 ^ v * vB V)
        = 3 ^ V.length * (3 * x + 1) + 2 ^ v * vB V := by ring
      _ = 3 ^ V.length * (2 ^ v * x1) + 2 ^ v * vB V := by rw [h1]
      _ = 2 ^ v * (3 ^ V.length * x1 + vB V) := by ring
      _ = 2 ^ (v + V.sum) * x' := by rw [this]; ring

theorem vB_odd (V : List ℕ) (hV : V ≠ []) (h1 : ∀ v ∈ V, 1 ≤ v) : vB V % 2 = 1 := by
  obtain ⟨w, W, rfl⟩ := List.exists_cons_of_ne_nil hV
  simp only [vB]
  have hw : 1 ≤ w := h1 w (by simp)
  have h3 : 3 ^ W.length % 2 = 1 := by rw [Nat.pow_mod]; norm_num
  have h2 : 2 ^ w % 2 = 0 := by
    obtain ⟨u, rfl⟩ := Nat.exists_eq_add_of_le hw
    rw [pow_add]; simp
  rw [Nat.add_mod, h3, Nat.mul_mod, h2]
  simp

theorem vchain_of_eq (V : List ℕ) (h1 : ∀ v ∈ V, 1 ≤ v) : ∀ x x', x' % 2 = 1 →
    3 ^ V.length * x + vB V = 2 ^ V.sum * x' → VChain V x x' := by
  induction V with
  | nil => intro x x' _ h; simp [vB] at h; exact h.symm
  | cons v V ih =>
    intro x x' hx' h
    simp only [List.length_cons, List.sum_cons, vB] at h
    have h1V : ∀ w ∈ V, 1 ≤ w := fun w hw => h1 w (by simp [hw])
    have he : 3 ^ V.length * (3 * x + 1) + 2 ^ v * vB V = 2 ^ v * (2 ^ V.sum * x') := by
      rw [← mul_assoc, ← pow_add, ← h]; ring
    have hdvd : 2 ^ v ∣ 3 ^ V.length * (3 * x + 1) := by
      have : 2 ^ v ∣ 3 ^ V.length * (3 * x + 1) + 2 ^ v * vB V := by
        rw [he]; exact dvd_mul_right _ _
      exact (Nat.dvd_add_left (dvd_mul_right _ _)).mp this
    have hcop : Nat.Coprime (2 ^ v) (3 ^ V.length) := Nat.Coprime.pow _ _ (by norm_num)
    obtain ⟨x1, hx1⟩ := hcop.dvd_of_dvd_mul_left hdvd
    have he2 : 3 ^ V.length * x1 + vB V = 2 ^ V.sum * x' := by
      have : 2 ^ v * (3 ^ V.length * x1 + vB V) = 2 ^ v * (2 ^ V.sum * x') := by
        rw [← he, hx1]; ring
      exact Nat.eq_of_mul_eq_mul_left (Nat.two_pow_pos v) this
    have hodd : x1 % 2 = 1 := by
      rcases eq_or_ne V [] with hV | hV
      · subst hV; simp [vB] at he2; omega
      · have hb := vB_odd V hV h1V
        have hs : 1 ≤ V.sum := by
          obtain ⟨w, W, rfl⟩ := List.exists_cons_of_ne_nil hV
          have := h1V w (by simp); simp; omega
        have h2 : 2 ^ V.sum % 2 = 0 := by
          obtain ⟨u, hu⟩ := Nat.exists_eq_add_of_le hs
          rw [hu, pow_add]; simp
        have h3 : 3 ^ V.length % 2 = 1 := by rw [Nat.pow_mod]; norm_num
        have hA : (3 ^ V.length * x1) % 2 = x1 % 2 := by rw [Nat.mul_mod, h3]; simp
        have hB : (2 ^ V.sum * x') % 2 = 0 := by rw [Nat.mul_mod, h2]; simp
        omega
    exact ⟨x1, hx1, hodd, ih h1V x1 x' hx' he2⟩

theorem vchain_append (V1 V2 : List ℕ) : ∀ x x'', VChain (V1 ++ V2) x x'' →
    ∃ x', VChain V1 x x' ∧ VChain V2 x' x'' := by
  induction V1 with
  | nil => intro x x'' h; exact ⟨x, rfl, h⟩
  | cons v V ih =>
    intro x x'' h
    obtain ⟨x1, h1, h2, h3⟩ := h
    obtain ⟨x', h4, h5⟩ := ih x1 x'' h3
    exact ⟨x', ⟨x1, h1, h2, h4⟩, h5⟩

theorem vchain_prefix (V : List ℕ) (x x' u u' b : ℕ) (hb : b ≤ V.sum)
    (h1 : VChain V x x') (h2 : VChain V u u') : x % 2 ^ b = u % 2 ^ b := by
  have e1 := vchain_eq V x x' h1
  have e2 := vchain_eq V u u' h2
  have hz : ((2 : ℤ) ^ V.sum) ∣ (3 : ℤ) ^ V.length * ((u : ℤ) - x) := by
    refine ⟨(u' : ℤ) - x', ?_⟩
    have e1' : (3 : ℤ) ^ V.length * x + vB V = 2 ^ V.sum * x' := by exact_mod_cast e1
    have e2' : (3 : ℤ) ^ V.length * u + vB V = 2 ^ V.sum * u' := by exact_mod_cast e2
    linear_combination e2' - e1'
  have hcop : IsCoprime ((2 : ℤ) ^ V.sum) ((3 : ℤ) ^ V.length) := by
    apply IsCoprime.pow
    rw [Int.isCoprime_iff_gcd_eq_one]; rfl
  have h3 := hcop.dvd_of_dvd_mul_left hz
  have h4 : ((2 ^ b : ℕ) : ℤ) ∣ (u : ℤ) - x := by
    push_cast
    exact dvd_trans (pow_dvd_pow 2 hb) h3
  exact (Nat.modEq_iff_dvd.mpr h4)

theorem vchain_exists (n : ℕ) : ∀ x, x % 2 = 1 → ∃ V x', V.length = n ∧ (∀ v ∈ V, 1 ≤ v) ∧
    VChain V x x' ∧ x' % 2 = 1 := by
  induction n with
  | zero => intro x hx; exact ⟨[], x, rfl, by simp, rfl, hx⟩
  | succ n ih =>
    intro x hx
    obtain ⟨k, m, hm, hkm⟩ := Nat.exists_eq_two_pow_mul_odd (n := 3 * x + 1) (by omega)
    have hm2 : m % 2 = 1 := Nat.odd_iff.mp hm
    have hk : 1 ≤ k := by
      rcases Nat.eq_zero_or_pos k with h | h
      · subst h; simp at hkm; omega
      · exact h
    obtain ⟨V, x', h1, h2, h3, h4⟩ := ih m hm2
    refine ⟨k :: V, x', by simp [h1], ?_, ⟨m, hkm, hm2, h3⟩, h4⟩
    intro v hv
    simp only [List.mem_cons] at hv
    rcases hv with rfl | hv
    · exact hk
    · exact h2 v hv

theorem vchain_le (V : List ℕ) : ∀ x x', VChain V x x' → 1 ≤ x → x' ≤ 4 ^ V.length * x := by
  induction V with
  | nil => intro x x' h _; simp only [VChain] at h; subst h; simp
  | cons v V ih =>
    intro x x' h hx
    obtain ⟨x1, h1, h2, h3⟩ := h
    have hx1 : 1 ≤ x1 := by omega
    have hle : x1 ≤ 4 * x := by
      have : x1 ≤ 2 ^ v * x1 := Nat.le_mul_of_pos_left _ (Nat.two_pow_pos v)
      omega
    have := ih x1 x' h3 hx1
    simp only [List.length_cons, pow_succ]
    calc x' ≤ 4 ^ V.length * x1 := this
      _ ≤ 4 ^ V.length * (4 * x) := Nat.mul_le_mul_left _ hle
      _ = 4 ^ V.length * 4 * x := by ring

theorem vchain_not3 (V : List ℕ) : ∀ x x', VChain V x x' → V ≠ [] → ¬ 3 ∣ x' := by
  induction V with
  | nil => intro x x' _ h; exact absurd rfl h
  | cons v V ih =>
    intro x x' h _
    obtain ⟨x1, h1, _, h3⟩ := h
    rcases eq_or_ne V [] with hV | hV
    · subst hV
      simp only [VChain] at h3; subst h3
      rintro ⟨t, rfl⟩
      have : 3 * x + 1 = 3 * (2 ^ v * t) := by rw [h1]; ring
      omega
    · exact ih x1 x' h3 hV

theorem syracuse_of_step {x v x1 : ℕ} (h : 3 * x + 1 = 2 ^ v * x1) (hx1 : x1 % 2 = 1) :
    syracuse x = x1 := by
  rw [syracuse, h, oddPart_two_pow_mul (Nat.odd_iff.mpr hx1)]

/-! ### The resolved invariant `W` -/

theorem haltedT_one_iter (k : ℕ) : haltedT^[k] 1 = 1 := by
  induction k with
  | zero => rfl
  | succ k ih => rw [Function.iterate_succ_apply', ih]; rfl

theorem orbit31_small : ∀ k < 68, haltedT^[k] 31 ≤ 4616 := by
  decide +kernel

theorem orbit31_end : haltedT^[67] 31 = 1 := by
  decide +kernel

theorem orbit31_le {n : ℕ} (hn : n ∈ orbit31) : n ≤ 4616 := by
  obtain ⟨k, rfl⟩ := hn
  rcases lt_or_ge k 68 with hk | hk
  · exact orbit31_small k hk
  · obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le (show 67 ≤ k by omega)
    rw [add_comm, Function.iterate_add_apply, orbit31_end, haltedT_one_iter]
    norm_num

theorem familyW_syracuse {n : ℕ} (hn : n ∈ familyW) : syracuse n ≤ 17 := by
  obtain ⟨c, hc, t, rfl⟩ := hn
  have h4 : 4 ^ t % 3 = 1 := by rw [Nat.pow_mod]; norm_num
  have h4p : 1 ≤ 4 ^ t := Nat.one_le_pow _ _ (by norm_num)
  have h4e : 4 ^ t = 2 ^ (2 * t) := by rw [pow_mul]; norm_num
  simp only [Finset.mem_insert, Finset.mem_singleton] at hc
  rcases hc with rfl | rfl | rfl | rfl
  · have : 3 * ((4 * 4 ^ t - 1) / 3) + 1 = 2 ^ (2 * t + 2) * 1 := by
      rw [pow_add, ← h4e]; omega
    rw [syracuse_of_step this (by norm_num)]; norm_num
  · have : 3 * ((10 * 4 ^ t - 1) / 3) + 1 = 2 ^ (2 * t + 1) * 5 := by
      rw [pow_add, ← h4e]; omega
    rw [syracuse_of_step this (by norm_num)]; norm_num
  · have : 3 * ((34 * 4 ^ t - 1) / 3) + 1 = 2 ^ (2 * t + 1) * 17 := by
      rw [pow_add, ← h4e]; omega
    rw [syracuse_of_step this (by norm_num)]
  · have : 3 * ((52 * 4 ^ t - 1) / 3) + 1 = 2 ^ (2 * t + 2) * 13 := by
      rw [pow_add, ← h4e]; omega
    rw [syracuse_of_step this (by norm_num)]; norm_num

theorem not_mem_W {x : ℕ} (hx : x % 2 = 1) (h1 : 4616 < x) (h2 : 17 < syracuse x) :
    x ∉ resolvedW := by
  rintro ⟨k, o, ho, rfl⟩
  have hk : k = 0 := by
    rcases Nat.eq_zero_or_pos k with h | h
    · exact h
    · exfalso
      obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le h
      rw [pow_add, pow_one, mul_assoc] at hx
      omega
  subst hk
  rw [pow_zero, one_mul] at h1 h2
  rcases ho with ⟨ho, _⟩ | ho
  · have := orbit31_le ho; omega
  · have := familyW_syracuse ho; omega


namespace Readout

variable {Q : Type} (M : Readout Q)

/-- The assumed certificate property of the readout. -/
def Hyp : Prop :=
  ∀ m : ℕ, Odd m → 1 < m → ¬ 3 ∣ m → m ∉ resolvedW → syracuse m ∉ resolvedW →
    M.value (syracuse m) ≤ M.value m ∧ (m % 4 = 3 → M.value (syracuse m) < M.value m)

variable {M}

theorem step_le (hyp : M.Hyp) (D : ℕ) (hD0 : 0 < D)
    (hDv : ∀ m, ∃ z : ℤ, (D : ℚ) * M.value m = z) {x v x1 : ℕ}
    (h : 3 * x + 1 = 2 ^ v * x1) (hx1 : x1 % 2 = 1) (hx : x % 2 = 1) (h3 : ¬ 3 ∣ x)
    (hbig : 4616 < x) (hbig1 : 4616 < x1) (hs : 17 < syracuse x1) :
    M.value x1 ≤ M.value x ∧ (x % 4 = 3 → M.value x1 + 1 / D ≤ M.value x) := by
  have hs0 : syracuse x = x1 := syracuse_of_step h hx1
  obtain ⟨h1, h2⟩ := hyp x (Nat.odd_iff.mpr hx) (by omega) h3
    (not_mem_W hx hbig (by rw [hs0]; omega)) (by rw [hs0]; exact not_mem_W hx1 hbig1 hs)
  rw [hs0] at h1 h2
  refine ⟨h1, fun h4 => ?_⟩
  have hlt := h2 h4
  obtain ⟨z1, hz1⟩ := hDv x1
  obtain ⟨z2, hz2⟩ := hDv x
  have hDq : (0 : ℚ) < D := by exact_mod_cast hD0
  have : (z1 : ℚ) < z2 := by
    rw [← hz1, ← hz2]; exact mul_lt_mul_of_pos_left hlt hDq
  have hz : z1 + 1 ≤ z2 := by exact_mod_cast this
  have hz' : (z1 : ℚ) + 1 ≤ z2 := by exact_mod_cast hz
  rw [← hz1, ← hz2] at hz'
  have : M.value x1 + 1 / D = (D * M.value x1 + 1) / D := by field_simp
  rw [this, div_le_iff₀ hDq]
  linarith

theorem chain_le (hyp : M.Hyp) (D : ℕ) (hD0 : 0 < D)
    (hDv : ∀ m, ∃ z : ℤ, (D : ℚ) * M.value m = z) (V : List ℕ) :
    ∀ x x', VChain V x x' → x % 2 = 1 → ¬ 3 ∣ x → 4617 * 4 ^ V.length ≤ x' →
      17 < syracuse x' → M.value x' ≤ M.value x ∧ 17 < syracuse x := by
  induction V with
  | nil =>
    intro x x' h _ _ _ hs
    simp only [VChain] at h; subst h
    exact ⟨le_refl _, hs⟩
  | cons v V ih =>
    intro x x' h hx h3 hbig hs
    obtain ⟨x1, h1, h2, hc⟩ := h
    have h3' : ¬ 3 ∣ x1 := by
      rintro ⟨t, rfl⟩
      have : 3 * x + 1 = 3 * (2 ^ v * t) := by rw [h1]; ring
      omega
    simp only [List.length_cons, pow_succ] at hbig
    obtain ⟨hv1, hs1⟩ := ih x1 x' hc h2 h3' (by nlinarith [Nat.one_le_pow V.length 4 (by norm_num)]) hs
    have hx1pos : 1 ≤ x1 := by omega
    have hle1 := vchain_le V x1 x' hc hx1pos
    have hbig1 : 4616 < x1 := by
      have : 4617 * (4 ^ V.length * 4) ≤ 4 ^ V.length * x1 := le_trans hbig hle1
      have h4 : 0 < 4 ^ V.length := by positivity
      nlinarith
    have hbig0 : 4616 < x := by
      have hxpos : 1 ≤ x := by omega
      have := vchain_le (v :: V) x x' ⟨x1, h1, h2, hc⟩ hxpos
      simp only [List.length_cons, pow_succ] at this
      have h4 : 0 < 4 ^ V.length * 4 := by positivity
      nlinarith
    have := step_le hyp D hD0 hDv h1 h2 hx h3 hbig0 hbig1 hs1
    refine ⟨le_trans hv1 this.1, ?_⟩
    rw [syracuse_of_step h1 h2]; omega

theorem expand (hyp : M.Hyp) (D : ℕ) (hD0 : 0 < D)
    (hDv : ∀ m, ∃ z : ℤ, (D : ℚ) * M.value m = z) (R : ℕ) :
    ∀ y, 4617 ≤ y → ¬ 3 ∣ 2 ^ (R + 1) * y - 1 → 17 < syracuse (2 * 3 ^ R * y - 1) →
      M.value (2 * 3 ^ R * y - 1) + R / D ≤ M.value (2 ^ (R + 1) * y - 1) ∧
        17 < syracuse (2 ^ (R + 1) * y - 1) := by
  induction R with
  | zero =>
    intro y _ _ hs
    simp only [pow_zero, mul_one, zero_add, pow_one, Nat.cast_zero, zero_div, add_zero] at hs ⊢
    exact ⟨le_refl _, hs⟩
  | succ R ih =>
    intro y hy h3 hs
    have e1 : 2 * 3 ^ R * (3 * y) = 2 * 3 ^ (R + 1) * y := by ring
    have hs' : 17 < syracuse (2 * 3 ^ R * (3 * y) - 1) := by rw [e1]; exact hs
    set t := 2 ^ (R + 1) * y with ht
    have ht2 : 2 ^ (R + 1 + 1) * y = 2 * t := by rw [ht]; ring
    have ht3 : 2 ^ (R + 1) * (3 * y) = 3 * t := by rw [ht]; ring
    have htbig : 4617 ≤ t := by
      have : 1 ≤ 2 ^ (R + 1) := Nat.one_le_two_pow
      rw [ht]; nlinarith
    have h3' : ¬ 3 ∣ 2 ^ (R + 1) * (3 * y) - 1 := by rw [ht3]; omega
    obtain ⟨hv, hsz⟩ := ih (3 * y) (by omega) h3' hs'
    rw [e1, ht3] at hv
    rw [ht3] at hsz
    have hstep : 3 * (2 ^ (R + 1 + 1) * y - 1) + 1 = 2 ^ 1 * (3 * t - 1) := by
      rw [ht2]; omega
    have hodd1 : (3 * t - 1) % 2 = 1 := by
      have : t % 2 = 0 := by rw [ht, pow_succ]; simp [Nat.mul_mod, Nat.mul_assoc]
      omega
    have hodd : (2 ^ (R + 1 + 1) * y - 1) % 2 = 1 := by rw [ht2]; omega
    obtain ⟨_, hstr⟩ := step_le hyp D hD0 hDv hstep hodd1 hodd h3 (by rw [ht2]; omega)
      (by omega) hsz
    have h4 : (2 ^ (R + 1 + 1) * y - 1) % 4 = 3 := by
      have : t % 2 = 0 := by rw [ht, pow_succ]; simp [Nat.mul_mod, Nat.mul_assoc]
      rw [ht2]; omega
    have := hstr h4
    refine ⟨?_, ?_⟩
    · push_cast
      have : ((R : ℚ) + 1) / D = R / D + 1 / D := by ring
      rw [this]; linarith
    · rw [syracuse_of_step hstep hodd1]; omega

end Readout


/-! ### Words of the constructed integers -/

theorem prefix_bits (v0 : List Bool) :
    bitsN (v0.length + 1) ((3 + 4 * natOf v0) / 2) = true :: v0 := by
  have : (3 + 4 * natOf v0) / 2 = 2 * natOf v0 + 1 := by omega
  rw [this, bitsN_odd, bitsN_natOf]

theorem prefix_lt (v0 : List Bool) : 3 + 4 * natOf v0 < 2 ^ (v0.length + 2) := by
  have := natOf_lt v0
  rw [pow_add]; omega

theorem word_split (v0 : List Bool) (n α t Z' : ℕ) (hb : v0.length + 2 ≤ Z')
    (hα : n % 2 ^ Z' = α) (ht : n / 2 ^ Z' = t) (ht1 : 1 ≤ t)
    (ha : α % 2 ^ (v0.length + 2) = 3 + 4 * natOf v0) :
    oddWord n = (true :: v0) ++ (bitsN (Z' - (v0.length + 2)) (α / 2 ^ (v0.length + 2)) ++
      Nat.bits t) := by
  set b := v0.length + 2 with hbdef
  have hn : 2 ^ Z' ≤ n := by
    have := Nat.div_add_mod n (2 ^ Z')
    rw [ht] at this; nlinarith
  have hn0 : 0 < n := lt_of_lt_of_le (Nat.two_pow_pos _) hn
  rw [oddWord_eq hn0]
  have hZ : Z' = (Z' - 1) + 1 := by omega
  have h2 : 2 ^ (Z' - 1) ≤ n / 2 := by
    rw [Nat.le_div_iff_mul_le (by norm_num), ← pow_succ, ← hZ]; exact hn
  rw [bits_split (Z' - 1) (n / 2) h2]
  have h3 : n / 2 / 2 ^ (Z' - 1) = t := by
    rw [Nat.div_div_eq_div_mul, ← pow_succ', ← hZ, ht]
  rw [h3]
  have hsplit : Z' - 1 = (b - 1) + (Z' - b) := by omega
  rw [hsplit, bitsN_add, List.append_assoc]
  congr 1
  · -- the prefix
    rw [← bitsN_mod, show b - 1 = v0.length + 1 by omega]
    have : n / 2 % 2 ^ (v0.length + 1) = (3 + 4 * natOf v0) / 2 := by
      have e1 : n % 2 ^ b = 3 + 4 * natOf v0 := by
        rw [← ha, ← hα, Nat.mod_mod_of_dvd]; exact pow_dvd_pow 2 hb
      rw [← e1, hbdef, pow_succ' 2 (v0.length + 1), Nat.mod_mul_right_div_self]
    rw [this, prefix_bits]
  · congr 1
    rw [← bitsN_mod (Z' - b) (n / 2 / 2 ^ (b - 1))]
    congr 1
    have key : n % 2 ^ Z' / 2 ^ b = n / 2 ^ b % 2 ^ (Z' - b) := by
      have : 2 ^ Z' = 2 ^ b * 2 ^ (Z' - b) := by rw [← pow_add]; congr 1; omega
      rw [this, Nat.mod_mul_right_div_self]
    rw [Nat.div_div_eq_div_mul, ← pow_succ', show b - 1 + 1 = b by omega, ← hα, key]

namespace Readout

variable {Q : Type} (M : Readout Q)

theorem value_split (u w : List Bool) (n : ℕ) (h : oddWord n = u ++ w) :
    M.value n = M.cost M.start u + M.cost (M.run M.start u) w +
      M.final (M.run (M.run M.start u) w) := by
  rw [value, h, M.cost_append, M.run_append]

variable (f : Q → ℚ) (μ : ℚ)

theorem cost_upper (hw : ∀ q b, 0 ≤ M.weight q b) (F Kw Fs : ℚ) (hF : ∀ q, |f q| ≤ F)
    (hKw : ∀ q b, M.weight q b ≤ Kw) (hFs : ∀ q, M.final q ≤ Fs)
    (q : Q) (mid : List Bool) (t K : ℕ) (ht1 : 2 ^ K ≤ t) (ht2 : t < 2 ^ (K + 3)) :
    M.cost q (mid ++ Nat.bits t) + M.final (M.run q (mid ++ Nat.bits t)) ≤
      μ * mid.length + M.mart f μ q mid + μ * K +
        M.mart f μ (M.run q mid) (bitsN K t) + 4 * F + 3 * Kw + Fs := by
  rw [bits_split K t ht1, M.cost_append, M.cost_append, M.cost_eq f μ, M.cost_eq f μ]
  have hlen : (Nat.bits (t / 2 ^ K)).length ≤ 3 := by
    apply bits_length_le
    rw [Nat.div_lt_iff_lt_mul (Nat.two_pow_pos K), ← pow_add, add_comm]; exact ht2
  have hKw0 : 0 ≤ Kw := le_trans (hw M.start true) (hKw M.start true)
  have h1 := M.cost_le Kw hKw (M.run (M.run q mid) (bitsN K t)) (Nat.bits (t / 2 ^ K))
  have h2 : ((Nat.bits (t / 2 ^ K)).length : ℚ) * Kw ≤ 3 * Kw := by
    apply mul_le_mul_of_nonneg_right _ hKw0; exact_mod_cast hlen
  have h3 := hFs (M.run q (mid ++ (bitsN K t ++ Nat.bits (t / 2 ^ K))))
  have e1 := abs_le.mp (hF q)
  have e2 := abs_le.mp (hF (M.run q mid))
  have e3 := abs_le.mp (hF (M.run (M.run q mid) (bitsN K t)))
  rw [bitsN_length]
  linarith [e1.1, e1.2, e2.1, e2.2, e3.1, e3.2]

theorem cost_lower (hw : ∀ q b, 0 ≤ M.weight q b) (hf : ∀ q, 0 ≤ M.final q)
    (F : ℚ) (hF : ∀ q, |f q| ≤ F) (q : Q) (X K J : ℕ) (hX : 2 ^ (K + J) ≤ X) :
    μ * (K + J) + M.mart f μ q (bitsN K X) +
        M.mart f μ (M.run q (bitsN K X)) (bitsN J (X / 2 ^ K)) - 2 * F ≤
      M.cost q (Nat.bits X) + M.final (M.run q (Nat.bits X)) := by
  rw [bits_split (K + J) X hX, M.cost_append, bitsN_add, M.cost_append, M.cost_eq f μ,
    M.cost_eq f μ]
  have h1 := M.cost_nonneg hw (M.run q (bitsN K X ++ bitsN J (X / 2 ^ K)))
    (Nat.bits (X / 2 ^ (K + J)))
  have h2 := hf (M.run q (bitsN K X ++ bitsN J (X / 2 ^ K) ++ Nat.bits (X / 2 ^ (K + J))))
  have e1 := abs_le.mp (hF q)
  have e3 := abs_le.mp (hF (M.run (M.run q (bitsN K X)) (bitsN J (X / 2 ^ K))))
  rw [bitsN_length, bitsN_length]
  linarith [e1.1, e1.2, e3.1, e3.2]

end Readout

/-! ### Sums over an arithmetic progression of parameters -/

theorem sum_ap_mod (F : ℕ → ℚ) (c' m' K : ℕ) (hm' : m' % 2 = 1) :
    ∑ s ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)), F ((c' + m' * s) % 2 ^ K) =
      ∑ x ∈ Finset.range (2 ^ K), F x := by
  set I := Finset.Ico (2 ^ K) (2 ^ (K + 1))
  set i : ℕ → ℕ := fun s => (c' + m' * s) % 2 ^ K
  have hinj : Set.InjOn i I := by
    intro s1 hs1 s2 hs2 he
    simp only [I, Finset.coe_Ico, Set.mem_Ico] at hs1 hs2
    have h1 : c' + m' * s1 ≡ c' + m' * s2 [MOD 2 ^ K] := he
    have h2 : m' * s1 ≡ m' * s2 [MOD 2 ^ K] := Nat.ModEq.add_left_cancel' c' h1
    have hcop : Nat.gcd (2 ^ K) m' = 1 := by
      apply Nat.Coprime.pow_left
      rw [Nat.coprime_two_left]; exact Nat.odd_iff.mpr hm'
    have h3 : s1 ≡ s2 [MOD 2 ^ K] := Nat.ModEq.cancel_left_of_coprime hcop h2
    have hd1 := Nat.div_add_mod s1 (2 ^ K)
    have hd2 := Nat.div_add_mod s2 (2 ^ K)
    have hq1 : s1 / 2 ^ K = 1 := by
      apply le_antisymm
      · rw [Nat.div_le_iff_le_mul_add_pred (Nat.two_pow_pos K)]; rw [pow_succ] at hs1; omega
      · rw [Nat.le_div_iff_mul_le (Nat.two_pow_pos K)]; omega
    have hq2 : s2 / 2 ^ K = 1 := by
      apply le_antisymm
      · rw [Nat.div_le_iff_le_mul_add_pred (Nat.two_pow_pos K)]; rw [pow_succ] at hs2; omega
      · rw [Nat.le_div_iff_mul_le (Nat.two_pow_pos K)]; omega
    have : s1 % 2 ^ K = s2 % 2 ^ K := h3
    rw [hq1, this] at hd1; rw [hq2] at hd2; omega
  have himg : I.image i = Finset.range (2 ^ K) := by
    apply Finset.eq_of_subset_of_card_le
    · intro x hx
      simp only [Finset.mem_image] at hx
      obtain ⟨s, _, rfl⟩ := hx
      exact Finset.mem_range.mpr (Nat.mod_lt _ (Nat.two_pow_pos K))
    · rw [Finset.card_image_of_injOn hinj, Finset.card_range, Nat.card_Ico, pow_succ]; omega
  rw [← himg, Finset.sum_image hinj]

namespace Readout

variable {Q : Type} (M : Readout Q) (f : Q → ℚ) (μ : ℚ)

theorem sum_ap_mart {C : Finset Q} (hC : ∀ q ∈ C, ∀ b, M.step q b ∈ C) (hP : M.Poisson f μ C)
    (q : Q) (hq : q ∈ C) (c' m' K : ℕ) (hm' : m' % 2 = 1) :
    ∑ s ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)), M.mart f μ q (bitsN K (c' + m' * s)) = 0 := by
  rw [Finset.sum_congr rfl (fun s _ => by rw [← bitsN_mod])]
  rw [sum_ap_mod (fun x => M.mart f μ q (bitsN K x)) c' m' K hm']
  exact M.sum_mart f μ hC hP K q hq

theorem gBlock_mod (C : Finset Q) (ℓ x : ℕ) :
    M.gBlock f μ C (bitsN ℓ x) = M.gBlock f μ C (bitsN ℓ (x % 2 ^ ℓ)) := by
  rw [bitsN_mod]

theorem sum_top_windows (C : Finset Q) (c1 m K J ℓ : ℕ) (hm : 0 < m) (h1 : 4 * m ≤ 2 ^ K)
    (h3 : 8 * 2 ^ (J + ℓ) ≤ m) (h4 : 8 * 2 ^ ℓ ≤ 2 ^ K) :
    ∑ s ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)), ∑ j ∈ Finset.range J,
        M.gBlock f μ C (bitsN ℓ ((c1 + m * s) / 2 ^ K / 2 ^ j)) ≤
      J * (((2 * 2 ^ K / 2 ^ ℓ : ℕ) : ℚ) * M.gSum f μ C ℓ) := by
  rw [Finset.sum_comm]
  have : ∀ j ∈ Finset.range J, ∑ s ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)),
      M.gBlock f μ C (bitsN ℓ ((c1 + m * s) / 2 ^ K / 2 ^ j)) ≤
      ((2 * 2 ^ K / 2 ^ ℓ : ℕ) : ℚ) * M.gSum f μ C ℓ := by
    intro j hj
    have hj' := Finset.mem_range.mp hj
    rw [Finset.sum_congr rfl (fun s _ => by
      rw [Nat.div_div_eq_div_mul, ← pow_add, M.gBlock_mod f μ C ℓ])]
    apply sum_window_le _ _ (fun v => M.gBlock f μ C (bitsN ℓ v))
      (fun v => M.gBlock_nonneg f μ C _)
    intro v _
    have h3' : 8 * 2 ^ (K + j - K + ℓ) ≤ m := by
      rw [show K + j - K = j by omega]
      exact le_trans (Nat.mul_le_mul_left 8 (Nat.pow_le_pow_right (by norm_num) (by omega))) h3
    have := ap_window_card c1 m K (K + j) ℓ v hm h1 (by omega) h3' h4
    exact (Nat.le_div_iff_mul_le (Nat.two_pow_pos ℓ)).mpr this
  calc _ ≤ ∑ j ∈ Finset.range J, ((2 * 2 ^ K / 2 ^ ℓ : ℕ) : ℚ) * M.gSum f μ C ℓ :=
        Finset.sum_le_sum this
    _ = J * (((2 * 2 ^ K / 2 ^ ℓ : ℕ) : ℚ) * M.gSum f μ C ℓ) := by
        rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]

end Readout


/-! ### The low bits of the source: a 3-adic periodic tail -/

theorem rho_rel (d C0 n y Z : ℕ) (h : 3 ^ d * n + C0 = 2 ^ Z * y) :
    ∀ i ≤ Z, (3 : ℤ) ^ d * ((n / 2 ^ i : ℕ) : ℤ) = 2 ^ (Z - i) * y + rho d C0 i := by
  intro i
  induction i with
  | zero =>
    intro _
    simp only [pow_zero, Nat.div_one, Nat.sub_zero, rho]
    have : ((3 ^ d * n + C0 : ℕ) : ℤ) = ((2 ^ Z * y : ℕ) : ℤ) := by rw [h]
    push_cast at this; linarith
  | succ i ih =>
    intro hi
    have h1 := ih (by omega)
    set N := n / 2 ^ i with hN
    have hN1 : n / 2 ^ (i + 1) = N / 2 := by rw [hN, Nat.div_div_eq_div_mul, pow_succ]
    rw [hN1]
    have hZi : Z - i = (Z - (i + 1)) + 1 := by omega
    obtain ⟨t, ht⟩ : Odd ((3 : ℤ) ^ d) := Odd.pow (by decide)
    -- parities agree
    have hpar : (N : ℤ) % 2 = rho d C0 i % 2 := by
      have : (2 : ℤ) ∣ rho d C0 i - N := by
        refine ⟨t * N - 2 ^ (Z - (i + 1)) * y, ?_⟩
        rw [hZi, pow_succ] at h1; rw [ht] at h1; linarith
      exact Int.modEq_iff_dvd.mpr this
    have hNd : (N : ℤ) = 2 * ((N / 2 : ℕ) : ℤ) + (N : ℤ) % 2 := by
      have := Nat.div_add_mod N 2
      have h' : ((N % 2 : ℕ) : ℤ) = (N : ℤ) % 2 := by push_cast; rfl
      rw [← h']; exact_mod_cast this.symm
    have hr := rho_succ d C0 i
    rw [hpar] at hNd
    have : 2 * ((3 : ℤ) ^ d * ((N / 2 : ℕ) : ℤ)) =
        2 * (2 ^ (Z - (i + 1)) * y + rho d C0 (i + 1)) := by
      rw [hZi, pow_succ] at h1
      rw [hNd] at h1
      linear_combination h1 - hr
    linarith

theorem window_rho (d C0 n y Z i ℓ v : ℕ) (h : 3 ^ d * n + C0 = 2 ^ Z * y) (hi : i + ℓ ≤ Z)
    (hv : n / 2 ^ i % 2 ^ ℓ = v) : rho d C0 i ≡ 3 ^ d * v [ZMOD 2 ^ ℓ] := by
  have h1 := rho_rel d C0 n y Z h i (by omega)
  have h2 : ((n / 2 ^ i : ℕ) : ℤ) ≡ v [ZMOD 2 ^ ℓ] := by
    rw [← hv]; exact_mod_cast (Nat.mod_modEq _ _).symm
  have h3 : (2 : ℤ) ^ (Z - i) * y ≡ 0 [ZMOD 2 ^ ℓ] := by
    rw [Int.modEq_zero_iff_dvd]
    exact dvd_mul_of_dvd_left (pow_dvd_pow 2 (by omega)) _
  have h4 := h2.mul_left ((3 : ℤ) ^ d)
  rw [h1] at h4
  have := h4.sub h3
  simpa using this

namespace Readout

variable {Q : Type} (M : Readout Q) (f : Q → ℚ) (μ : ℚ)

theorem tail_windows (C : Finset Q) (K' : ℚ) (hK : ∀ q b, |M.dinc f μ q b| ≤ K')
    (d C0 n y Z Z' b ℓ j0 : ℕ) (hd : 1 ≤ d) (hC : 1 ≤ C0) (h3 : ¬ 3 ∣ C0)
    (hj0 : C0 < 2 ^ j0) (h : 3 ^ d * n + C0 = 2 ^ Z * y) :
    ∑ j ∈ Finset.range (Z' - b), M.gBlock f μ C (bitsN ℓ (n / 2 ^ b / 2 ^ j)) ≤
      (((Z / (2 * 3 ^ (d - 1)) + 1) * (3 ^ d / 2 ^ ℓ + 1) : ℕ) : ℚ) * M.gSum f μ C ℓ +
        (j0 + (Z' - Z + ℓ) : ℕ) * (C.card * (ℓ * K')) := by
  have hj0' : 1 ≤ j0 := by
    rcases Nat.eq_zero_or_pos j0 with h0 | h0
    · subst h0; simp at hj0; omega
    · exact h0
  set good : ℕ → Prop := fun j => j0 ≤ b + j ∧ b + j + ℓ ≤ Z
  rw [← Finset.sum_filter_add_sum_filter_not (Finset.range (Z' - b)) good]
  have hG : ∀ x, M.gBlock f μ C (bitsN ℓ x) ≤ C.card * (ℓ * K') := by
    intro x
    have := M.gBlock_le f μ C K' hK (bitsN ℓ x)
    rwa [bitsN_length] at this
  apply add_le_add
  · rw [Finset.sum_congr rfl (fun j _ => by
      rw [Nat.div_div_eq_div_mul, ← pow_add, M.gBlock_mod f μ C ℓ])]
    apply sum_window_le _ (fun j => n / 2 ^ (b + j)) (fun v => M.gBlock f μ C (bitsN ℓ v))
      (fun v => M.gBlock_nonneg f μ C _)
    intro v _
    calc ((Finset.range (Z' - b)).filter good |>.filter
          (fun j => n / 2 ^ (b + j) % 2 ^ ℓ = v)).card
        ≤ ((Finset.Ico j0 (j0 + Z)).filter
            (fun i => rho d C0 i ≡ 3 ^ d * (v : ℤ) [ZMOD 2 ^ ℓ])).card := by
          apply Finset.card_le_card_of_injOn (fun j => b + j)
          · intro j hj
            simp only [Finset.mem_coe, Finset.mem_filter, Finset.mem_range, good] at hj
            simp only [Finset.mem_coe, Finset.mem_filter, Finset.mem_Ico]
            refine ⟨⟨hj.1.2.1, by omega⟩, ?_⟩
            have := window_rho d C0 n y Z (b + j) ℓ v h hj.1.2.2 hj.2
            exact_mod_cast this
          · intro j1 _ j2 _ he; simpa using he
      _ ≤ (Z / (2 * 3 ^ (d - 1)) + 1) * (3 ^ d / 2 ^ ℓ + 1) :=
          rho_count d C0 hd hC h3 j0 hj0 j0 le_rfl Z ℓ _
  · calc ∑ j ∈ (Finset.range (Z' - b)).filter (fun j => ¬ good j),
          M.gBlock f μ C (bitsN ℓ (n / 2 ^ b / 2 ^ j))
        ≤ ∑ j ∈ (Finset.range (Z' - b)).filter (fun j => ¬ good j),
          (C.card * (ℓ * K') : ℚ) := Finset.sum_le_sum (fun j _ => hG _)
      _ = ((Finset.range (Z' - b)).filter (fun j => ¬ good j)).card * (C.card * (ℓ * K')) := by
          rw [Finset.sum_const, nsmul_eq_mul]
      _ ≤ (j0 + (Z' - Z + ℓ) : ℕ) * (C.card * (ℓ * K')) := by
          have hK0 : 0 ≤ K' := le_trans (abs_nonneg _) (hK M.start true)
          apply mul_le_mul_of_nonneg_right _ (by positivity)
          have hsub : (Finset.range (Z' - b)).filter (fun j => ¬ good j) ⊆
              Finset.range j0 ∪ Finset.Ico (Z - b - ℓ) (Z' - b) := by
            intro j hj
            simp only [Finset.mem_filter, Finset.mem_range, good, not_and_or, not_le] at hj
            simp only [Finset.mem_union, Finset.mem_range, Finset.mem_Ico]
            omega
          have := le_trans (Finset.card_le_card hsub) (Finset.card_union_le _ _)
          rw [Finset.card_range, Nat.card_Ico] at this
          have : ((Finset.range (Z' - b)).filter (fun j => ¬ good j)).card ≤ j0 + (Z' - Z + ℓ) := by
            omega
          exact_mod_cast this

end Readout


/-! ### Arithmetic of the construction -/

theorem pow_bound (R : ℕ) : 2 ^ R * (R + 2) ≤ 2 * 3 ^ R := by
  induction R with
  | zero => norm_num
  | succ R ih =>
    rw [pow_succ, pow_succ]
    nlinarith [Nat.pow_le_pow_left (show 2 ≤ 3 by norm_num) R]

theorem pow_bound' (A R : ℕ) (h : 2 * A ≤ R + 2) : A * 2 ^ R ≤ 3 ^ R := by
  have := pow_bound R
  nlinarith [Nat.two_pow_pos R]

theorem exists_inv (x n : ℕ) (h : Nat.Coprime x n) : ∃ i, x * i ≡ 1 [MOD n] := by
  refine ⟨x ^ (Nat.totient n - 1), ?_⟩
  rcases Nat.eq_zero_or_pos n with hn | hn
  · subst hn
    have : x = 1 := by simpa using h
    subst this; simp [Nat.ModEq]
  · have ht := Nat.totient_pos.mpr hn
    rw [← pow_succ', Nat.sub_add_cancel ht]
    exact Nat.ModEq.pow_totient h

theorem source_eq (d Z C0 y : ℕ) (hy3 : 2 ^ Z * y ≡ C0 + 3 ^ d [MOD 3 ^ (d + 1)])
    (hbig : C0 ≤ 2 ^ Z * y) :
    3 ^ d * ((2 ^ Z * y - C0) / 3 ^ d) + C0 = 2 ^ Z * y ∧
      (2 ^ Z * y - C0) / 3 ^ d % 3 = 1 := by
  set w := 2 ^ Z * y - C0 with hw
  have hw' : w + C0 = 2 ^ Z * y := by omega
  have h1 : w ≡ 3 ^ d [MOD 3 ^ (d + 1)] := by
    have : w + C0 ≡ 3 ^ d + C0 [MOD 3 ^ (d + 1)] := by rw [hw', add_comm (3 ^ d)]; exact hy3
    exact Nat.ModEq.add_right_cancel' C0 this
  have h2 : w % 3 ^ (d + 1) = 3 ^ d := by
    have : 3 ^ d < 3 ^ (d + 1) := Nat.pow_lt_pow_right (by norm_num) (by omega)
    rw [h1, Nat.mod_eq_of_lt this]
  have h3 : w = 3 ^ d * (3 * (w / 3 ^ (d + 1)) + 1) := by
    have := Nat.div_add_mod w (3 ^ (d + 1))
    rw [h2] at this
    rw [pow_succ] at this ⊢
    nlinarith
  have h4 : w / 3 ^ d = 3 * (w / 3 ^ (d + 1)) + 1 := by
    rw [h3, Nat.mul_div_cancel_left _ (by positivity)]
    rw [← h3]
  refine ⟨?_, ?_⟩
  · rw [h4, ← h3, hw']
  · rw [h4]; omega

theorem syracuse_three_mod_four {n : ℕ} (hn : n % 4 = 3) : syracuse n = (3 * n + 1) / 2 := by
  apply syracuse_of_step (v := 1)
  · omega
  · omega


theorem vB_append (V1 V2 : List ℕ) :
    vB (V1 ++ V2) = 3 ^ V2.length * vB V1 + 2 ^ V1.sum * vB V2 := by
  induction V1 with
  | nil => simp [vB]
  | cons v V1 ih =>
    simp only [List.cons_append, vB, List.length_append, ih, List.sum_cons]
    rw [pow_add, pow_add]; ring

theorem C0_not_three (W : List ℕ) : ¬ 3 ∣ 2 ^ (W ++ [2]).sum + vB (W ++ [2]) := by
  rw [vB_append, List.sum_append]
  simp only [List.length_singleton, pow_one, List.sum_singleton, vB, List.length_nil, pow_zero,
    mul_zero, add_zero]
  intro h
  have h' : 3 ∣ 5 * 2 ^ W.sum := by
    have e : ∀ x : ℕ, x = 5 * 2 ^ W.sum + 3 * vB W → 3 ∣ x → 3 ∣ 5 * 2 ^ W.sum := by
      intro x hx hd; rw [hx] at hd; exact (Nat.dvd_add_left (dvd_mul_right 3 _)).mp hd
    exact e _ (by ring) h
  rcases (Nat.Prime.dvd_mul Nat.prime_three).mp h' with h5 | h2
  · norm_num at h5
  · have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h2; norm_num at this


theorem exists_param (Z R d b a C0 : ℕ) (hb : 1 ≤ b) (ha : a % 2 = 1) :
    ∃ y0, 1 ≤ y0 ∧ y0 < 2 * (3 ^ (d + 1) * 2 ^ (b - 1)) ∧ ∀ s, 2 ^ Z * (y0 + 3 ^ (d + 1) * 2 ^ (b - 1) * s) ≡ C0 + 3 ^ d
        [MOD 3 ^ (d + 1)] ∧
      2 * 3 ^ R * (y0 + 3 ^ (d + 1) * 2 ^ (b - 1) * s) ≡ a + 1 [MOD 2 ^ b] := by
  have hcop1 : Nat.Coprime (2 ^ Z) (3 ^ (d + 1)) := Nat.Coprime.pow _ _ (by norm_num)
  obtain ⟨i3, hi3⟩ := exists_inv _ _ hcop1
  have hcop2 : Nat.Coprime (3 ^ R) (2 ^ (b - 1)) := Nat.Coprime.pow _ _ (by norm_num)
  obtain ⟨i2, hi2⟩ := exists_inv _ _ hcop2
  have hcop3 : Nat.Coprime (3 ^ (d + 1)) (2 ^ (b - 1)) := Nat.Coprime.pow _ _ (by norm_num)
  have hcrt := (Nat.chineseRemainder hcop3 (i3 * (C0 + 3 ^ d)) (i2 * ((a + 1) / 2))).2
  set y1 := (Nat.chineseRemainder hcop3 (i3 * (C0 + 3 ^ d)) (i2 * ((a + 1) / 2)) : ℕ)
  have hcrt1 := hcrt.1
  have hcrt2 := hcrt.2
  have hlt := Nat.chineseRemainder_lt_mul hcop3 (i3 * (C0 + 3 ^ d)) (i2 * ((a + 1) / 2))
    (by positivity) (by positivity)
  refine ⟨y1 + 3 ^ (d + 1) * 2 ^ (b - 1), Nat.le_add_left _ _ |>.trans'
      (Nat.one_le_iff_ne_zero.mpr (by positivity)), by omega, fun s => ⟨?_, ?_⟩⟩
  · have h1 : y1 + 3 ^ (d + 1) * 2 ^ (b - 1) + 3 ^ (d + 1) * 2 ^ (b - 1) * s ≡ y1
        [MOD 3 ^ (d + 1)] := by
      unfold Nat.ModEq
      rw [show y1 + 3 ^ (d + 1) * 2 ^ (b - 1) + 3 ^ (d + 1) * 2 ^ (b - 1) * s =
        y1 + 3 ^ (d + 1) * (2 ^ (b - 1) * (s + 1)) by ring, Nat.add_mul_mod_self_left]
    calc 2 ^ Z * (y1 + 3 ^ (d + 1) * 2 ^ (b - 1) + 3 ^ (d + 1) * 2 ^ (b - 1) * s)
        ≡ 2 ^ Z * y1 [MOD 3 ^ (d + 1)] := Nat.ModEq.mul_left _ h1
      _ ≡ 2 ^ Z * (i3 * (C0 + 3 ^ d)) [MOD 3 ^ (d + 1)] := Nat.ModEq.mul_left _ hcrt1
      _ = (2 ^ Z * i3) * (C0 + 3 ^ d) := by ring
      _ ≡ 1 * (C0 + 3 ^ d) [MOD 3 ^ (d + 1)] := Nat.ModEq.mul_right _ hi3
      _ = C0 + 3 ^ d := one_mul _
  · have h1 : y1 + 3 ^ (d + 1) * 2 ^ (b - 1) + 3 ^ (d + 1) * 2 ^ (b - 1) * s ≡ y1
        [MOD 2 ^ (b - 1)] := by
      unfold Nat.ModEq
      rw [show y1 + 3 ^ (d + 1) * 2 ^ (b - 1) + 3 ^ (d + 1) * 2 ^ (b - 1) * s =
        y1 + 2 ^ (b - 1) * (3 ^ (d + 1) * (s + 1)) by ring, Nat.add_mul_mod_self_left]
    have h2 : 3 ^ R * (y1 + 3 ^ (d + 1) * 2 ^ (b - 1) + 3 ^ (d + 1) * 2 ^ (b - 1) * s) ≡
        (a + 1) / 2 [MOD 2 ^ (b - 1)] :=
      calc 3 ^ R * (y1 + 3 ^ (d + 1) * 2 ^ (b - 1) + 3 ^ (d + 1) * 2 ^ (b - 1) * s)
          ≡ 3 ^ R * y1 [MOD 2 ^ (b - 1)] := Nat.ModEq.mul_left _ h1
        _ ≡ 3 ^ R * (i2 * ((a + 1) / 2)) [MOD 2 ^ (b - 1)] := Nat.ModEq.mul_left _ hcrt2
        _ = (3 ^ R * i2) * ((a + 1) / 2) := by ring
        _ ≡ 1 * ((a + 1) / 2) [MOD 2 ^ (b - 1)] := Nat.ModEq.mul_right _ hi2
        _ = (a + 1) / 2 := one_mul _
    have h3 := Nat.ModEq.mul_left' 2 h2
    rw [show 2 * 2 ^ (b - 1) = 2 ^ b by rw [← pow_succ']; congr 1; omega,
      show 2 * ((a + 1) / 2) = a + 1 by omega, ← mul_assoc] at h3
    exact h3


namespace Readout

variable {Q : Type} {M : Readout Q}

theorem chain_point (hyp : M.Hyp) (D : ℕ) (hD0 : 0 < D)
    (hDv : ∀ m, ∃ z : ℤ, (D : ℚ) * M.value m = z) (V : List ℕ) (hV1 : ∀ v ∈ V, 1 ≤ v)
    (hVne : V ≠ []) (R y n0 : ℕ)
    (h : 3 ^ V.length * n0 + vB V = 2 ^ V.sum * (2 ^ (R + 1) * y - 1))
    (hn0 : n0 % 2 = 1) (hn03 : ¬ 3 ∣ n0) (hz : 4617 * 4 ^ V.length ≤ 2 ^ (R + 1) * y - 1)
    (hy : 4617 ≤ y) (h4 : (2 * 3 ^ R * y - 1) % 4 = 3) :
    M.value (2 * 3 ^ R * y - 1) + R / D ≤ M.value n0 := by
  have hzodd : (2 ^ (R + 1) * y - 1) % 2 = 1 := by
    have : (2 ^ (R + 1) * y) % 2 = 0 := by rw [pow_succ]; simp [Nat.mul_mod, Nat.mul_assoc]
    have : 1 ≤ 2 ^ (R + 1) * y := Nat.one_le_iff_ne_zero.mpr (by positivity)
    omega
  have hchain := vchain_of_eq V hV1 n0 _ hzodd h
  have hz3 := vchain_not3 V n0 _ hchain hVne
  have hs1 : 17 < syracuse (2 * 3 ^ R * y - 1) := by
    rw [syracuse_three_mod_four h4]
    have : 1 ≤ 3 ^ R := Nat.one_le_pow _ _ (by norm_num)
    have : 2 * 4617 ≤ 2 * 3 ^ R * y := by nlinarith
    omega
  obtain ⟨hv1, hs⟩ := expand hyp D hD0 hDv R y hy hz3 hs1
  obtain ⟨hv2, _⟩ := chain_le hyp D hD0 hDv V n0 _ hchain hn0 hn03 hz hs
  linarith

end Readout


namespace Readout

variable {Q : Type}

set_option maxHeartbeats 2000000 in
theorem key_bound (M : Readout Q) (hw : ∀ q b, 0 ≤ M.weight q b) (hf : ∀ q, 0 ≤ M.final q)
    (hyp : M.Hyp) (D : ℕ) (hD0 : 0 < D) (hDv : ∀ m, ∃ z : ℤ, (D : ℚ) * M.value m = z)
    (C : Finset Q) (c : Q) (hcC : c ∈ C) (hC : ∀ q ∈ C, ∀ b, M.step q b ∈ C)
    (v0 : List Bool) (hrun : M.run M.start (true :: v0) = c)
    (f : Q → ℚ) (μ : ℚ) (hP : M.Poisson f μ C)
    (K' F Kw Fs : ℚ) (hK : ∀ q b, |M.dinc f μ q b| ≤ K') (hK0 : 0 ≤ K')
    (hF : ∀ q, |f q| ≤ F) (hKw : ∀ q b, M.weight q b ≤ Kw) (hFs : ∀ q, M.final q ≤ Fs)
    (γ : ℚ) (hγ : 0 < γ) (ℓ : ℕ) (hℓ1 : 1 ≤ ℓ) (hG : M.gSum f μ C ℓ ≤ 2 ^ ℓ * ℓ * γ)
    (V : List ℕ) (hV1 : ∀ v ∈ V, 1 ≤ v) (hVne : V ≠ [])
    (hprefix : ∀ n n', VChain V n n' → n % 2 ^ (v0.length + 2) = 3 + 4 * natOf v0)
    (hC03 : ¬ 3 ∣ 2 ^ V.sum + vB V) (hPℓ : 2 ^ ℓ ≤ 2 * 3 ^ (V.length - 1))
    (hd1 : 1 ≤ V.length)
    (R : ℕ) (hR1 : 2 * (8 * 2 ^ (V.sum + ℓ)) ≤ R) (hR2 : 2 ^ V.sum + vB V ≤ R) (hR3 : 4 ≤ R) :
    (R : ℚ) / D ≤ (5 / 2) * (((V.sum + R + 1 : ℕ) : ℚ) + ((2 * 3 ^ (V.length - 1) : ℕ) : ℚ)) * γ +
      2 * ((V.sum + R : ℕ) : ℚ) * γ +
      ((((2 ^ V.sum + vB V + (v0.length + 2 - 1 + ℓ) : ℕ) : ℚ) * (C.card * (ℓ * K'))) / ℓ +
        4 * ℓ * K' + 6 * F + 3 * Kw + Fs) := by
  -- abbreviations
  obtain ⟨b, hbdef⟩ : ∃ b, b = v0.length + 2 := ⟨_, rfl⟩
  obtain ⟨a, hadef⟩ : ∃ a, a = 3 + 4 * natOf v0 := ⟨_, rfl⟩
  obtain ⟨d, hddef⟩ : ∃ d, d = V.length := ⟨_, rfl⟩
  obtain ⟨S, hSdef⟩ : ∃ S, S = V.sum := ⟨_, rfl⟩
  obtain ⟨C0, hC0def⟩ : ∃ C0, C0 = 2 ^ S + vB V := ⟨_, rfl⟩
  obtain ⟨P, hPdef⟩ : ∃ P, P = 2 * 3 ^ (d - 1) := ⟨_, rfl⟩
  rw [← hbdef, ← hadef] at hprefix
  rw [← hSdef, ← hC0def] at hC03 hR2
  rw [← hddef, ← hPdef] at hPℓ
  rw [← hddef] at hd1
  rw [← hSdef] at hR1
  rw [← hSdef, ← hddef, ← hPdef, ← hbdef, ← hC0def]
  have ha_lt : a < 2 ^ b := by rw [hadef, hbdef]; exact prefix_lt v0
  have ha4 : a % 4 = 3 := by omega
  have hb2 : 2 ≤ b := by omega
  have hC0 : 1 ≤ C0 := by have := Nat.one_le_two_pow (n := S); omega
  have hDq : (0 : ℚ) < D := by exact_mod_cast hD0
  have hℓq : (0 : ℚ) < ℓ := by exact_mod_cast hℓ1
  -- derived parameters
  obtain ⟨Z, hZdef⟩ : ∃ Z, Z = S + R + 1 := ⟨_, rfl⟩
  obtain ⟨Z', hZ'def⟩ : ∃ Z', Z' = Z + b - 1 := ⟨_, rfl⟩
  obtain ⟨m, hmdef⟩ : ∃ m, m = 3 ^ (R + d + 1) := ⟨_, rfl⟩
  obtain ⟨K, hKdef⟩ : ∃ K, K = 2 * (R + d + 1) + ℓ + 3 := ⟨_, rfl⟩
  obtain ⟨M0, hM0def⟩ : ∃ M0, M0 = 3 ^ (d + 1) * 2 ^ (b - 1) := ⟨_, rfl⟩
  obtain ⟨J, hJdef⟩ : ∃ J, J = S + R := ⟨_, rfl⟩
  rw [← hZdef, ← hJdef]
  have hJ : Z' - b = J := by omega
  have hm0 : 0 < m := by rw [hmdef]; positivity
  have hmodd : m % 2 = 1 := by rw [hmdef, Nat.pow_mod]; norm_num
  -- the parameter progression
  obtain ⟨y0, hy0, hy0lt, hpar⟩ := exists_param Z R d b a C0 (by omega) (by omega)
  rw [← hM0def] at hpar hy0lt
  have hM0pos : 0 < M0 := by rw [hM0def]; positivity
  have hZbig : C0 ≤ 2 ^ Z := by
    have h1 : C0 < 2 ^ C0 := Nat.lt_two_pow_self
    have h2 : 2 ^ C0 ≤ 2 ^ Z := Nat.pow_le_pow_right (by norm_num) (by omega)
    omega
  have hyp1 : ∀ s, 1 ≤ y0 + M0 * s := fun s => le_trans hy0 (Nat.le_add_right _ _)
  -- sources and targets
  obtain ⟨n0f, hn0fdef⟩ : ∃ n0f : ℕ → ℕ, n0f = fun s => (2 ^ Z * (y0 + M0 * s) - C0) / 3 ^ d :=
    ⟨_, rfl⟩
  have hn0 : ∀ s, 3 ^ d * n0f s + C0 = 2 ^ Z * (y0 + M0 * s) ∧ n0f s % 3 = 1 := by
    intro s; rw [hn0fdef]
    exact source_eq d Z C0 _ (hpar s).1 (le_trans hZbig (Nat.le_mul_of_pos_right _ (hyp1 s)))
  obtain ⟨n1f, hn1fdef⟩ : ∃ n1f : ℕ → ℕ, n1f = fun s => 2 * 3 ^ R * (y0 + M0 * s) - 1 :=
    ⟨_, rfl⟩
  have hn1mod : ∀ s, n1f s % 2 ^ b = a := by
    intro s
    have h1 : 1 ≤ 2 * 3 ^ R * (y0 + M0 * s) := by
      have := hyp1 s; have : 1 ≤ 3 ^ R := Nat.one_le_pow _ _ (by norm_num); nlinarith
    have h2 : n1f s + 1 ≡ a + 1 [MOD 2 ^ b] := by
      have : n1f s + 1 = 2 * 3 ^ R * (y0 + M0 * s) := by rw [hn1fdef]; dsimp only; omega
      rw [this]; exact (hpar s).2
    have h3 := Nat.ModEq.add_right_cancel' 1 h2
    rw [h3, Nat.mod_eq_of_lt ha_lt]
  have hzeq : ∀ s, 3 ^ V.length * n0f s + vB V =
      2 ^ V.sum * (2 ^ (R + 1) * (y0 + M0 * s) - 1) := by
    intro s
    have h := (hn0 s).1
    have e : 2 ^ Z * (y0 + M0 * s) = 2 ^ S * (2 ^ (R + 1) * (y0 + M0 * s)) := by
      rw [hZdef, show S + R + 1 = S + (R + 1) by ring, pow_add, mul_assoc]
    rw [Nat.mul_sub_one, ← hddef, ← hSdef, ← e]
    omega
  have hzodd : ∀ s, (2 ^ (R + 1) * (y0 + M0 * s) - 1) % 2 = 1 := by
    intro s
    have : (2 ^ (R + 1) * (y0 + M0 * s)) % 2 = 0 := by
      rw [pow_succ]; simp [Nat.mul_mod, Nat.mul_assoc]
    have : 1 ≤ 2 ^ (R + 1) * (y0 + M0 * s) :=
      Nat.one_le_iff_ne_zero.mpr (by have := hyp1 s; positivity)
    omega
  have hn0mod : ∀ s, n0f s % 2 ^ b = a := fun s =>
    hprefix _ _ (vchain_of_eq V hV1 (n0f s) _ (hzodd s) (hzeq s))
  have hn0lin : ∀ s, n0f s = n0f 0 + 3 * 2 ^ Z' * s := by
    intro s
    have h1 := (hn0 s).1
    have h0 := (hn0 0).1
    have e : 2 ^ Z * M0 = 3 ^ d * (3 * 2 ^ Z') := by
      rw [hM0def, hZ'def, show Z + b - 1 = Z + (b - 1) by omega, pow_add, pow_succ]; ring
    have : 3 ^ d * n0f s = 3 ^ d * (n0f 0 + 3 * 2 ^ Z' * s) := by
      have h0' : 3 ^ d * n0f 0 + C0 = 2 ^ Z * y0 := by simpa using h0
      have : 2 ^ Z * (y0 + M0 * s) = 2 ^ Z * y0 + 3 ^ d * (3 * 2 ^ Z') * s := by
        rw [← e]; ring
      rw [this] at h1
      nlinarith
    exact Nat.eq_of_mul_eq_mul_left (by positivity) this
  have hn1lin : ∀ s, n1f s = n1f 0 + 2 ^ b * m * s := by
    intro s
    have e : 2 * 3 ^ R * M0 = 2 ^ b * m := by
      rw [hM0def, hmdef, show 2 ^ b = 2 * 2 ^ (b - 1) by rw [← pow_succ']; congr 1; omega,
        show R + d + 1 = R + (d + 1) by ring, pow_add]; ring
    have h1 : 1 ≤ 2 * 3 ^ R * y0 := by
      have : 1 ≤ 3 ^ R := Nat.one_le_pow _ _ (by norm_num); nlinarith
    rw [hn1fdef]
    simp only [mul_zero, add_zero]
    rw [show 2 * 3 ^ R * (y0 + M0 * s) = 2 * 3 ^ R * y0 + (2 * 3 ^ R * M0) * s by ring, e]
    omega
  -- the chain inequality on every large parameter
  have h2b : 2 ∣ 2 ^ b := dvd_pow_self 2 (by omega)
  have h4b : 4 ∣ 2 ^ b := by
    rw [show b = 2 + (b - 2) by omega, pow_add]; exact dvd_mul_right _ _
  have hn0odd : ∀ s, n0f s % 2 = 1 := by
    intro s; rw [← Nat.mod_mod_of_dvd _ h2b, hn0mod s]; omega
  have hn14 : ∀ s, n1f s % 4 = 3 := by
    intro s; rw [← Nat.mod_mod_of_dvd _ h4b, hn1mod s, ha4]
  have hK13 : 2 ^ (2 * d + 13) ≤ 2 ^ K := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hylarge : ∀ s, 2 ^ K ≤ s → 2 ^ K ≤ y0 + M0 * s := by
    intro s hs
    have : s ≤ M0 * s := Nat.le_mul_of_pos_left _ hM0pos
    omega
  have hchain : ∀ s, 2 ^ K ≤ s → M.value (n1f s) + R / D ≤ M.value (n0f s) := by
    intro s hs
    have hy := hylarge s hs
    have h4d : 4617 * 4 ^ V.length ≤ 2 ^ (R + 1) * (y0 + M0 * s) - 1 := by
      rw [← hddef]
      have e : 4 ^ d = 2 ^ (2 * d) := by rw [pow_mul]; norm_num
      have h1 : 4617 * 4 ^ d ≤ 2 ^ (2 * d + 13) := by
        rw [e, pow_add, mul_comm]; exact Nat.mul_le_mul_left _ (by norm_num)
      have h2 : 2 * (y0 + M0 * s) ≤ 2 ^ (R + 1) * (y0 + M0 * s) :=
        Nat.mul_le_mul_right _ (by
          calc 2 = 2 ^ 1 := by norm_num
            _ ≤ 2 ^ (R + 1) := Nat.pow_le_pow_right (by norm_num) (by omega))
      have h3 := hyp1 s
      omega
    have h4617 : 4617 ≤ y0 + M0 * s := by
      have : 4617 ≤ 2 ^ (2 * d + 13) := by
        calc 4617 ≤ 2 ^ 13 := by norm_num
          _ ≤ 2 ^ (2 * d + 13) := Nat.pow_le_pow_right (by norm_num) (by omega)
      omega
    have h3 : ¬ 3 ∣ n0f s := by have := (hn0 s).2; omega
    have h4 : (2 * 3 ^ R * (y0 + M0 * s) - 1) % 4 = 3 := by
      have := hn14 s; rw [hn1fdef] at this; exact this
    have := chain_point hyp D hD0 hDv V hV1 hVne R (y0 + M0 * s) (n0f s) (hzeq s) (hn0odd s)
      h3 h4d h4617 h4
    rw [hn1fdef]; exact this
  -- the words of the sources
  obtain ⟨α, hαdef⟩ : ∃ α, α = n0f 0 % 2 ^ Z' := ⟨_, rfl⟩
  obtain ⟨c0, hc0def⟩ : ∃ c0, c0 = n0f 0 / 2 ^ Z' := ⟨_, rfl⟩
  have hbZ' : b ≤ Z' := by omega
  have hα : α % 2 ^ b = a := by
    rw [hαdef, Nat.mod_mod_of_dvd _ (pow_dvd_pow 2 hbZ'), hn0mod 0]
  have hn0mod' : ∀ s, n0f s % 2 ^ Z' = α := by
    intro s
    rw [hn0lin s, hαdef, show 3 * 2 ^ Z' * s = 2 ^ Z' * (3 * s) by ring,
      Nat.add_mul_mod_self_left]
  have hn0div : ∀ s, n0f s / 2 ^ Z' = c0 + 3 * s := by
    intro s
    rw [hn0lin s, hc0def, show 3 * 2 ^ Z' * s = 2 ^ Z' * (3 * s) by ring,
      Nat.add_mul_div_left _ _ (Nat.two_pow_pos Z')]
  have hc0 : c0 ≤ 5 := by
    have h0 := (hn0 0).1
    simp only [mul_zero, add_zero] at h0
    have e : 2 ^ Z * (2 * M0) = 3 ^ d * (6 * 2 ^ Z') := by
      rw [hM0def, hZ'def, show Z + b - 1 = Z + (b - 1) by omega, pow_add, pow_succ]; ring
    have h1 : 3 ^ d * n0f 0 < 3 ^ d * (6 * 2 ^ Z') := by
      rw [← e]
      have := Nat.mul_lt_mul_of_pos_left hy0lt (Nat.two_pow_pos Z)
      omega
    have h2 := Nat.lt_of_mul_lt_mul_left h1
    rw [hc0def]
    have := (Nat.div_lt_iff_lt_mul (Nat.two_pow_pos Z')).mpr (by linarith : n0f 0 < 6 * 2 ^ Z')
    omega
  have hword0 : ∀ s, 1 ≤ s → oddWord (n0f s) =
      (true :: v0) ++ (bitsN (Z' - b) (α / 2 ^ b) ++ Nat.bits (c0 + 3 * s)) := by
    intro s hs
    have := word_split v0 (n0f s) α (c0 + 3 * s) Z' (by omega) (hn0mod' s) (hn0div s)
      (by omega) (by rw [← hbdef, ← hadef]; exact hα)
    rw [← hbdef] at this; exact this
  obtain ⟨c1, hc1def⟩ : ∃ c1, c1 = n1f 0 / 2 ^ b := ⟨_, rfl⟩
  have hn1div : ∀ s, n1f s / 2 ^ b = c1 + m * s := by
    intro s
    rw [hn1lin s, hc1def, mul_assoc, Nat.add_mul_div_left _ _ (Nat.two_pow_pos b)]
  have hword1 : ∀ s, 1 ≤ s → oddWord (n1f s) = (true :: v0) ++ Nat.bits (c1 + m * s) := by
    intro s hs
    have := word_split v0 (n1f s) a (c1 + m * s) b (by omega) (hn1mod s)
      (hn1div s) (by nlinarith)
      (by rw [← hadef, Nat.mod_eq_of_lt (by rw [← hbdef]; exact ha_lt)])
    rw [← hbdef, Nat.sub_self] at this
    simpa [bitsN] using this
  -- size conditions
  obtain ⟨mid, hmiddef⟩ : ∃ mid, mid = bitsN (Z' - b) (α / 2 ^ b) := ⟨_, rfl⟩
  obtain ⟨cu, hcudef⟩ : ∃ cu, cu = M.cost M.start (true :: v0) := ⟨_, rfl⟩
  have hmJ : 8 * 2 ^ (J + ℓ) ≤ m := by
    have h1 := pow_bound' (8 * 2 ^ (S + ℓ)) R (by omega)
    have h2 : 3 ^ R ≤ m := by rw [hmdef]; exact Nat.pow_le_pow_right (by norm_num) (by omega)
    have e : 8 * 2 ^ (J + ℓ) = 8 * 2 ^ (S + ℓ) * 2 ^ R := by
      rw [hJdef, show S + R + ℓ = (S + ℓ) + R by ring, pow_add]; ring
    omega
  have h4m : 4 * m ≤ 2 ^ K := by
    have h1 : m ≤ 4 ^ (R + d + 1) := by rw [hmdef]; exact Nat.pow_le_pow_left (by norm_num) _
    have e1 : (4 : ℕ) ^ (R + d + 1) = 2 ^ (2 * (R + d + 1)) := by rw [pow_mul]; norm_num
    have e2 : 4 * 2 ^ (2 * (R + d + 1)) = 2 ^ (2 * (R + d + 1) + 2) := by rw [pow_add]; ring
    have e : 4 * 4 ^ (R + d + 1) = 2 ^ (2 * (R + d + 1) + 2) := by rw [e1, e2]
    have h2 : 2 ^ (2 * (R + d + 1) + 2) ≤ 2 ^ K := Nat.pow_le_pow_right (by norm_num) (by omega)
    omega
  have h8ℓ : 8 * 2 ^ ℓ ≤ 2 ^ K := by
    rw [show 8 * 2 ^ ℓ = 2 ^ (ℓ + 3) by rw [pow_add]; ring]
    exact Nat.pow_le_pow_right (by norm_num) (by omega)
  have hqm : M.run c mid ∈ C := M.run_mem hC hcC mid
  -- the value bounds
  have hup : ∀ s, 2 ^ K ≤ s → s < 2 ^ (K + 1) →
      M.value (n0f s) ≤ cu + (μ * ((Z' - b : ℕ) : ℚ) + M.mart f μ c mid + μ * K +
        M.mart f μ (M.run c mid) (bitsN K (c0 + 3 * s)) + 4 * F + 3 * Kw + Fs) := by
    intro s hs1 hs2
    have hs : 1 ≤ s := le_trans Nat.one_le_two_pow hs1
    rw [M.value_split _ _ _ (hword0 s hs), hrun, ← hcudef, ← hmiddef]
    have h1 : 2 ^ K ≤ c0 + 3 * s := by omega
    have h2 : c0 + 3 * s < 2 ^ (K + 3) := by
      rw [pow_succ] at hs2
      rw [show K + 3 = K + 1 + 2 by ring, pow_add, pow_succ]
      have : 1 ≤ 2 ^ K := Nat.one_le_two_pow
      omega
    have := M.cost_upper f μ hw F Kw Fs hF hKw hFs c mid (c0 + 3 * s) K h1 h2
    have hlen : (mid.length : ℚ) = ((Z' - b : ℕ) : ℚ) := by rw [hmiddef, bitsN_length]
    rw [hlen] at this
    linarith
  have hX : ∀ s, 2 ^ K ≤ s → 2 ^ (K + J) ≤ c1 + m * s := by
    intro s hs1
    have h1 : 2 ^ J ≤ m := by
      have : 2 ^ J ≤ 8 * 2 ^ (J + ℓ) := by
        rw [pow_add]
        calc 2 ^ J ≤ 2 ^ J * 2 ^ ℓ := Nat.le_mul_of_pos_right _ (Nat.two_pow_pos ℓ)
          _ ≤ 8 * (2 ^ J * 2 ^ ℓ) := Nat.le_mul_of_pos_left _ (by norm_num)
      omega
    calc 2 ^ (K + J) = 2 ^ J * 2 ^ K := by rw [pow_add]; ring
      _ ≤ m * s := Nat.mul_le_mul h1 hs1
      _ ≤ c1 + m * s := Nat.le_add_left _ _
  have hlo : ∀ s, 2 ^ K ≤ s →
      cu + (μ * ((K : ℚ) + J) + M.mart f μ c (bitsN K (c1 + m * s)) +
        M.mart f μ (M.run c (bitsN K (c1 + m * s))) (bitsN J ((c1 + m * s) / 2 ^ K)) -
          2 * F) ≤ M.value (n1f s) := by
    intro s hs1
    have hs : 1 ≤ s := le_trans Nat.one_le_two_pow hs1
    rw [M.value_split _ _ _ (hword1 s hs), hrun, ← hcudef]
    have := M.cost_lower f μ hw hf F hF c (c1 + m * s) K J (hX s hs1)
    linarith
  -- summing over the parameter block
  obtain ⟨I, hIdef⟩ : ∃ I : Finset ℕ, I = Finset.Ico (2 ^ K) (2 ^ (K + 1)) := ⟨_, rfl⟩
  obtain ⟨W, hWdef⟩ : ∃ W : ℚ, W = 2 ^ K := ⟨_, rfl⟩
  have hW : 0 < W := by rw [hWdef]; positivity
  have hIcard : (I.card : ℚ) = W := by
    rw [hIdef, Nat.card_Ico, hWdef]
    have : 2 ^ (K + 1) - 2 ^ K = 2 ^ K := by rw [pow_succ]; omega
    rw [this]; push_cast; ring
  have hmemI : ∀ s ∈ I, 2 ^ K ≤ s ∧ s < 2 ^ (K + 1) := fun s hs => by
    rw [hIdef, Finset.mem_Ico] at hs; exact hs
  have hS1 : ∑ s ∈ I, M.value (n1f s) + W * ((R : ℚ) / D) ≤ ∑ s ∈ I, M.value (n0f s) := by
    have := Finset.sum_le_sum (fun s hs => hchain s (hmemI s hs).1)
    rw [Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul, hIcard] at this
    exact this
  have hS0 : ∑ s ∈ I, M.value (n0f s) ≤ W * (cu + (μ * ((Z' - b : ℕ) : ℚ) +
      M.mart f μ c mid + μ * K + 4 * F + 3 * Kw + Fs)) := by
    have h1 := Finset.sum_le_sum (fun s hs => hup s (hmemI s hs).1 (hmemI s hs).2)
    have h2 : ∑ s ∈ I, M.mart f μ (M.run c mid) (bitsN K (c0 + 3 * s)) = 0 := by
      rw [hIdef]; exact M.sum_ap_mart f μ hC hP _ hqm c0 3 K (by norm_num)
    calc ∑ s ∈ I, M.value (n0f s)
        ≤ ∑ s ∈ I, (cu + (μ * ((Z' - b : ℕ) : ℚ) + M.mart f μ c mid + μ * K +
          M.mart f μ (M.run c mid) (bitsN K (c0 + 3 * s)) + 4 * F + 3 * Kw + Fs)) := h1
      _ = ∑ s ∈ I, ((cu + (μ * ((Z' - b : ℕ) : ℚ) + M.mart f μ c mid + μ * K + 4 * F +
          3 * Kw + Fs)) + M.mart f μ (M.run c mid) (bitsN K (c0 + 3 * s))) := by
          apply Finset.sum_congr rfl; intro s _; ring
      _ = W * (cu + (μ * ((Z' - b : ℕ) : ℚ) + M.mart f μ c mid + μ * K + 4 * F + 3 * Kw +
          Fs)) := by
          rw [Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul, hIcard, h2, add_zero]
  obtain ⟨N2, hN2def⟩ : ∃ N2 : ℕ, N2 = 2 * 2 ^ K / 2 ^ ℓ := ⟨_, rfl⟩
  have hN2 : (N2 : ℚ) * 2 ^ ℓ = 2 * W := by
    have : N2 * 2 ^ ℓ = 2 * 2 ^ K := by
      rw [hN2def]; apply Nat.div_mul_cancel
      exact dvd_mul_of_dvd_right (pow_dvd_pow 2 (by omega)) 2
    rw [hWdef]; exact_mod_cast this
  have hlow : ∑ s ∈ I, M.mart f μ c (bitsN K (c1 + m * s)) = 0 := by
    rw [hIdef]; exact M.sum_ap_mart f μ hC hP c hcC c1 m K hmodd
  have htop1 : ∑ s ∈ I, (ℓ : ℚ) * |M.mart f μ (M.run c (bitsN K (c1 + m * s)))
      (bitsN J ((c1 + m * s) / 2 ^ K))| ≤ J * (N2 * M.gSum f μ C ℓ) + W * (2 * ℓ ^ 2 * K') := by
    have hT := fun s (_ : s ∈ I) => M.bracket f μ hC K' hK hK0 ℓ hℓ1 J ((c1 + m * s) / 2 ^ K)
      (M.run c (bitsN K (c1 + m * s))) (M.run_mem hC hcC _)
    have hsw := M.sum_top_windows f μ C c1 m K J ℓ hm0 h4m hmJ h8ℓ
    rw [← hN2def, ← hIdef] at hsw
    calc _ ≤ ∑ s ∈ I, (∑ j ∈ Finset.range J,
          M.gBlock f μ C (bitsN ℓ ((c1 + m * s) / 2 ^ K / 2 ^ j)) + 2 * ℓ ^ 2 * K') :=
          Finset.sum_le_sum hT
      _ = ∑ s ∈ I, ∑ j ∈ Finset.range J,
          M.gBlock f μ C (bitsN ℓ ((c1 + m * s) / 2 ^ K / 2 ^ j)) + W * (2 * ℓ ^ 2 * K') := by
          rw [Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul, hIcard]
      _ ≤ _ := by linarith
  have htop2 : -((J * (N2 * M.gSum f μ C ℓ) + W * (2 * ℓ ^ 2 * K')) / ℓ) ≤
      ∑ s ∈ I, M.mart f μ (M.run c (bitsN K (c1 + m * s))) (bitsN J ((c1 + m * s) / 2 ^ K)) := by
    have h1 : ∑ s ∈ I, (ℓ : ℚ) * |M.mart f μ (M.run c (bitsN K (c1 + m * s)))
        (bitsN J ((c1 + m * s) / 2 ^ K))| = ℓ * ∑ s ∈ I, |M.mart f μ (M.run c (bitsN K
        (c1 + m * s))) (bitsN J ((c1 + m * s) / 2 ^ K))| := by rw [Finset.mul_sum]
    have h2 : -∑ s ∈ I, |M.mart f μ (M.run c (bitsN K (c1 + m * s)))
        (bitsN J ((c1 + m * s) / 2 ^ K))| ≤ ∑ s ∈ I, M.mart f μ (M.run c (bitsN K
        (c1 + m * s))) (bitsN J ((c1 + m * s) / 2 ^ K)) := by
      rw [← Finset.sum_neg_distrib]; exact Finset.sum_le_sum (fun s _ => neg_abs_le _)
    rw [h1] at htop1
    have h3 : ∑ s ∈ I, |M.mart f μ (M.run c (bitsN K (c1 + m * s)))
        (bitsN J ((c1 + m * s) / 2 ^ K))| ≤ (J * (N2 * M.gSum f μ C ℓ) + W * (2 * ℓ ^ 2 * K')) / ℓ := by
      rw [le_div_iff₀ hℓq]; linarith
    linarith
  have hS1lo : W * (cu + (μ * ((K : ℚ) + J) - 2 * F)) -
      (J * (N2 * M.gSum f μ C ℓ) + W * (2 * ℓ ^ 2 * K')) / ℓ ≤ ∑ s ∈ I, M.value (n1f s) := by
    have h1 := Finset.sum_le_sum (fun s hs => hlo s (hmemI s hs).1)
    have e : ∑ s ∈ I, (cu + (μ * ((K : ℚ) + J) + M.mart f μ c (bitsN K (c1 + m * s)) +
        M.mart f μ (M.run c (bitsN K (c1 + m * s))) (bitsN J ((c1 + m * s) / 2 ^ K)) -
          2 * F)) = W * (cu + (μ * ((K : ℚ) + J) - 2 * F)) +
        ∑ s ∈ I, M.mart f μ c (bitsN K (c1 + m * s)) +
        ∑ s ∈ I, M.mart f μ (M.run c (bitsN K (c1 + m * s))) (bitsN J ((c1 + m * s) / 2 ^ K)) := by
      rw [← hIcard, ← nsmul_eq_mul, ← Finset.sum_const, ← Finset.sum_add_distrib,
        ← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl; intro s _; ring
    rw [e, hlow] at h1
    linarith
  -- the averaged inequality
  have hJq : ((Z' - b : ℕ) : ℚ) = J := by rw [hJ]
  have hgs : (N2 : ℚ) * M.gSum f μ C ℓ ≤ 2 * W * ℓ * γ := by
    have h0 : (0 : ℚ) ≤ N2 := by positivity
    calc (N2 : ℚ) * M.gSum f μ C ℓ ≤ N2 * (2 ^ ℓ * ℓ * γ) := mul_le_mul_of_nonneg_left hG h0
      _ = (N2 * 2 ^ ℓ) * ℓ * γ := by ring
      _ = 2 * W * ℓ * γ := by rw [hN2]
  have hJ0 : (0 : ℚ) ≤ J := by positivity
  have hJg : (J : ℚ) * (N2 * M.gSum f μ C ℓ) ≤ J * (2 * W * ℓ * γ) :=
    mul_le_mul_of_nonneg_left hgs hJ0
  have hdiv : (J * (N2 * M.gSum f μ C ℓ) + W * (2 * ℓ ^ 2 * K')) / ℓ ≤
      W * (2 * J * γ + 2 * ℓ * K') := by
    rw [div_le_iff₀ hℓq]
    nlinarith
  have hmain : (R : ℚ) / D ≤ M.mart f μ c mid + 6 * F + 3 * Kw + Fs + 2 * J * γ + 2 * ℓ * K' := by
    rw [hJq] at hS0
    have : W * ((R : ℚ) / D) ≤ W * (M.mart f μ c mid + 6 * F + 3 * Kw + Fs + 2 * J * γ +
        2 * ℓ * K') := by nlinarith
    exact le_of_mul_le_mul_left this hW
  -- the periodic tail
  have hmid : mid = bitsN (Z' - b) (n0f 0 / 2 ^ b) := by
    rw [hmiddef, ← bitsN_mod (Z' - b) (n0f 0 / 2 ^ b)]
    congr 1
    have : 2 ^ Z' = 2 ^ b * 2 ^ (Z' - b) := by rw [← pow_add]; congr 1; omega
    rw [hαdef, this, Nat.mod_mul_right_div_self]
  have hbr := M.bracket f μ hC K' hK hK0 ℓ hℓ1 (Z' - b) (n0f 0 / 2 ^ b) c hcC
  rw [← hmid] at hbr
  have h00 : 3 ^ d * n0f 0 + C0 = 2 ^ Z * y0 := by simpa using (hn0 0).1
  have htw := M.tail_windows f μ C K' hK d C0 (n0f 0) y0 Z Z' b ℓ C0 hd1 hC0 hC03
    Nat.lt_two_pow_self h00
  rw [← hPdef, show Z' - Z + ℓ = b - 1 + ℓ by omega] at htw
  obtain ⟨A, hAdef⟩ : ∃ A : ℕ, A = (Z / P + 1) * (3 ^ d / 2 ^ ℓ + 1) := ⟨_, rfl⟩
  rw [← hAdef] at htw
  have hA : A * 2 ^ ℓ * 2 ≤ 5 * (Z + P) := by
    have h1 : (3 ^ d / 2 ^ ℓ + 1) * 2 ^ ℓ ≤ 3 ^ d + P := by
      have := Nat.div_mul_le_self (3 ^ d) (2 ^ ℓ)
      rw [add_mul, one_mul]; omega
    have h2 : 2 * (3 ^ d + P) = 5 * P := by
      have : 3 ^ d = 3 * 3 ^ (d - 1) := by rw [← pow_succ']; congr 1; omega
      rw [hPdef, this]; ring
    have h3 : Z / P * P ≤ Z := Nat.div_mul_le_self Z P
    calc A * 2 ^ ℓ * 2 = (Z / P + 1) * ((3 ^ d / 2 ^ ℓ + 1) * 2 ^ ℓ) * 2 := by rw [hAdef]; ring
      _ ≤ (Z / P + 1) * (3 ^ d + P) * 2 := by gcongr
      _ = (Z / P + 1) * (5 * P) := by rw [← h2]; ring
      _ = 5 * (Z / P * P) + 5 * P := by ring
      _ ≤ 5 * (Z + P) := by omega
  have hAq : (A : ℚ) * 2 ^ ℓ * 2 ≤ 5 * ((Z : ℚ) + P) := by exact_mod_cast hA
  have hgs2 : (A : ℚ) * M.gSum f μ C ℓ ≤ A * (2 ^ ℓ * ℓ * γ) :=
    mul_le_mul_of_nonneg_left hG (by positivity)
  have htail : M.mart f μ c mid ≤ (5 / 2) * ((Z : ℚ) + P) * γ +
      (((C0 + (b - 1 + ℓ) : ℕ) : ℚ) * (C.card * (ℓ * K'))) / ℓ + 2 * ℓ * K' := by
    have h1 : (ℓ : ℚ) * M.mart f μ c mid ≤ ℓ * |M.mart f μ c mid| :=
      mul_le_mul_of_nonneg_left (le_abs_self _) hℓq.le
    have h2 : (ℓ : ℚ) * M.mart f μ c mid ≤ ℓ * ((5 / 2) * ((Z : ℚ) + P) * γ +
        (((C0 + (b - 1 + ℓ) : ℕ) : ℚ) * (C.card * (ℓ * K'))) / ℓ + 2 * ℓ * K') := by
      have e : (ℓ : ℚ) * ((5 / 2) * ((Z : ℚ) + P) * γ +
          (((C0 + (b - 1 + ℓ) : ℕ) : ℚ) * (C.card * (ℓ * K'))) / ℓ + 2 * ℓ * K') =
          (5 / 2) * ((Z : ℚ) + P) * ℓ * γ +
          ((C0 + (b - 1 + ℓ) : ℕ) : ℚ) * (C.card * (ℓ * K')) + 2 * ℓ ^ 2 * K' := by
        have hc : ∀ X : ℚ, (ℓ : ℚ) * (X / ℓ) = X := fun X => by field_simp
        rw [mul_add, mul_add, hc]; ring
      rw [e]
      have h3 : (A : ℚ) * (2 ^ ℓ * ℓ * γ) ≤ (5 / 2) * ((Z : ℚ) + P) * ℓ * γ := by
        have : (A : ℚ) * (2 ^ ℓ * ℓ * γ) = (A * 2 ^ ℓ * 2) * (ℓ * γ) / 2 := by ring
        rw [this]
        have hlg : (0 : ℚ) ≤ ℓ * γ := by positivity
        nlinarith
      linarith
    exact le_of_mul_le_mul_left h2 hℓq
  push_cast
  push_cast at htail hmain
  linarith

end Readout


theorem final_arith (D R X Y Cn : ℚ) (hD : 0 < D)
    (h : R / D ≤ 5 / 2 * X * (1 / (10 * D)) + 2 * Y * (1 / (10 * D)) + Cn) :
    R ≤ X / 4 + Y / 5 + D * Cn := by
  have h' := mul_le_mul_of_nonneg_left h hD.le
  have e1 : D * (R / D) = R := by field_simp
  have e2 : D * (5 / 2 * X * (1 / (10 * D)) + 2 * Y * (1 / (10 * D)) + Cn) =
      X / 4 + Y / 5 + D * Cn := by field_simp; ring
  rw [e1, e2] at h'
  exact h'

namespace Readout

variable {Q : Type}

theorem no_readout [Fintype Q] (M : Readout Q) (hw : ∀ q b, 0 ≤ M.weight q b)
    (hf : ∀ q, 0 ≤ M.final q) (hyp : M.Hyp) : False := by
  classical
  -- integrality of the values
  obtain ⟨D, hD0, hDw, hDf⟩ := M.exists_den
  have hDv : ∀ m, ∃ z : ℤ, (D : ℚ) * M.value m = z := M.value_int D hDw hDf
  have hDq : (0 : ℚ) < D := by exact_mod_cast hD0
  -- a closed strongly connected component and a prefix entering it
  obtain ⟨C, c, hcC, hpc, hC, hSC⟩ := M.exists_closed_scc (M.step M.start true)
  obtain ⟨v0, hv0⟩ := hpc
  have hrun : M.run M.start (true :: v0) = c := hv0
  -- the Poisson equation
  obtain ⟨f, μ, hP⟩ := M.exists_poisson C hcC hC hSC
    (fun q => (M.weight q false + M.weight q true) / 2)
  have hP' : M.Poisson f μ C := hP
  -- constants
  obtain ⟨K', hK'def⟩ : ∃ K' : ℚ, K' = ∑ q, ∑ b : Bool, |M.dinc f μ q b| := ⟨_, rfl⟩
  have hK : ∀ q b, |M.dinc f μ q b| ≤ K' := by
    intro q b
    rw [hK'def]
    calc |M.dinc f μ q b| ≤ ∑ b' : Bool, |M.dinc f μ q b'| :=
          Finset.single_le_sum (f := fun b' => |M.dinc f μ q b'|) (fun _ _ => abs_nonneg _)
            (Finset.mem_univ b)
      _ ≤ _ := Finset.single_le_sum (f := fun q => ∑ b' : Bool, |M.dinc f μ q b'|)
            (fun _ _ => Finset.sum_nonneg (fun _ _ => abs_nonneg _)) (Finset.mem_univ q)
  have hK0 : 0 ≤ K' := le_trans (abs_nonneg _) (hK c true)
  obtain ⟨F, hFdef⟩ : ∃ F : ℚ, F = ∑ q, |f q| := ⟨_, rfl⟩
  have hF : ∀ q, |f q| ≤ F := fun q => by
    rw [hFdef]
    exact Finset.single_le_sum (f := fun q => |f q|) (fun _ _ => abs_nonneg _) (Finset.mem_univ q)
  have hF0 : 0 ≤ F := le_trans (abs_nonneg _) (hF c)
  obtain ⟨Kw, hKwdef⟩ : ∃ Kw : ℚ, Kw = ∑ q, ∑ b : Bool, M.weight q b := ⟨_, rfl⟩
  have hKw : ∀ q b, M.weight q b ≤ Kw := by
    intro q b
    rw [hKwdef]
    calc M.weight q b ≤ ∑ b' : Bool, M.weight q b' :=
          Finset.single_le_sum (f := fun b' => M.weight q b') (fun _ _ => hw _ _)
            (Finset.mem_univ b)
      _ ≤ _ := Finset.single_le_sum (f := fun q => ∑ b' : Bool, M.weight q b')
            (fun _ _ => Finset.sum_nonneg (fun _ _ => hw _ _)) (Finset.mem_univ q)
  have hKw0 : 0 ≤ Kw := le_trans (hw c true) (hKw c true)
  obtain ⟨Fs, hFsdef⟩ : ∃ Fs : ℚ, Fs = ∑ q, M.final q := ⟨_, rfl⟩
  have hFs : ∀ q, M.final q ≤ Fs := fun q => by
    rw [hFsdef]
    exact Finset.single_le_sum (f := fun q => M.final q) (fun _ _ => hf _) (Finset.mem_univ q)
  have hFs0 : 0 ≤ Fs := le_trans (hf c) (hFs c)
  -- the block length
  obtain ⟨γ, hγdef⟩ : ∃ γ : ℚ, γ = 1 / (10 * D) := ⟨_, rfl⟩
  have hγ : 0 < γ := by rw [hγdef]; positivity
  obtain ⟨ℓ0, hℓ0⟩ := M.gSum_small f μ hC hP' K' hK γ hγ
  obtain ⟨ℓ, hℓdef⟩ : ∃ ℓ, ℓ = ℓ0 + 1 := ⟨_, rfl⟩
  have hℓ1 : 1 ≤ ℓ := by omega
  have hG : M.gSum f μ C ℓ ≤ 2 ^ ℓ * ℓ * γ := hℓ0 ℓ (by omega)
  -- the valuation word: a cylinder of the prefix, then valuations 2
  obtain ⟨VP, xP, hVPlen, hVP1, hVPc, _⟩ :=
    vchain_exists (v0.length + 2) (3 + 4 * natOf v0) (by omega)
  obtain ⟨V, hVdef⟩ : ∃ V : List ℕ, V = VP ++ List.replicate ℓ 2 ++ [2] := ⟨_, rfl⟩
  have hV1 : ∀ v ∈ V, 1 ≤ v := by
    intro v hv
    simp only [hVdef, List.mem_append, List.mem_replicate, List.mem_singleton] at hv
    rcases hv with (hv | ⟨_, rfl⟩) | rfl
    · exact hVP1 v hv
    · norm_num
    · norm_num
  have hVne : V ≠ [] := by simp [hVdef]
  have hd : V.length = v0.length + 2 + ℓ + 1 := by simp [hVdef, hVPlen]; omega
  have hd1 : 1 ≤ V.length := by omega
  have hC03 : ¬ 3 ∣ 2 ^ V.sum + vB V := by
    rw [hVdef]; exact C0_not_three (VP ++ List.replicate ℓ 2)
  have hPℓ : 2 ^ ℓ ≤ 2 * 3 ^ (V.length - 1) := by
    have h1 : 2 ^ ℓ ≤ 3 ^ ℓ := Nat.pow_le_pow_left (by norm_num) ℓ
    have h2 : 3 ^ ℓ ≤ 3 ^ (V.length - 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
    omega
  have hprefix : ∀ n n', VChain V n n' → n % 2 ^ (v0.length + 2) = 3 + 4 * natOf v0 := by
    intro n n' hn
    rw [hVdef, List.append_assoc] at hn
    obtain ⟨x', hx1, _⟩ := vchain_append VP _ n n' hn
    have := vchain_prefix VP n x' _ xP (v0.length + 2) (by
      have := List.length_le_sum_of_one_le VP hVP1; omega) hx1 hVPc
    rw [this, Nat.mod_eq_of_lt (prefix_lt v0)]
  -- the expansion length
  obtain ⟨Cn, hCndef⟩ : ∃ Cn : ℚ, Cn =
      (((2 ^ V.sum + vB V + (v0.length + 2 - 1 + ℓ) : ℕ) : ℚ) * (C.card * (ℓ * K'))) / ℓ +
        4 * ℓ * K' + 6 * F + 3 * Kw + Fs := ⟨_, rfl⟩
  have hCn : 0 ≤ Cn := by rw [hCndef]; positivity
  obtain ⟨E, hEdef⟩ : ∃ E : ℚ, E =
      (5 / 2) * ((V.sum : ℚ) + 1 + ((2 * 3 ^ (V.length - 1) : ℕ) : ℚ)) + 2 * V.sum := ⟨_, rfl⟩
  have hE : 0 ≤ E := by rw [hEdef]; positivity
  obtain ⟨Rf, hRf⟩ := exists_nat_gt (E + 10 * D * Cn)
  obtain ⟨R, hRdef⟩ : ∃ R, R = Rf + 2 * (8 * 2 ^ (V.sum + ℓ)) + (2 ^ V.sum + vB V) + 4 :=
    ⟨_, rfl⟩
  have h := M.key_bound hw hf hyp D hD0 hDv C c hcC hC v0 hrun f μ hP' K' F Kw Fs hK hK0 hF
    hKw hFs γ hγ ℓ hℓ1 hG V hV1 hVne hprefix hC03 hPℓ hd1 R
    (by rw [hRdef]; apply Nat.le_add_right_of_le; apply Nat.le_add_right_of_le
        exact Nat.le_add_left _ _)
    (by rw [hRdef]; apply Nat.le_add_right_of_le; exact Nat.le_add_left _ _)
    (by rw [hRdef]; exact Nat.le_add_left _ _)
  rw [← hCndef, hγdef] at h
  have h2 := final_arith D R _ _ Cn hDq h
  push_cast at h2
  have hRq : (Rf : ℚ) ≤ R := by exact_mod_cast (show Rf ≤ R by
    rw [hRdef]; apply Nat.le_add_right_of_le; apply Nat.le_add_right_of_le
    exact Nat.le_add_right _ _)
  have hDC : 0 ≤ (D : ℚ) * Cn := by positivity
  rw [hEdef] at hRf
  push_cast at hRf
  nlinarith

end Readout

theorem claim : statement := by
  intro Q _ M hw hf hyp
  exact M.no_readout hw hf hyp

end Collatz.L9488
