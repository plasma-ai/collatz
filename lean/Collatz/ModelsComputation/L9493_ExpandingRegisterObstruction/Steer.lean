/-
Collatz/ModelsComputation/L9493_ExpandingRegisterObstruction/Steer.lean -- literal
cylinder steering under a bounded loss, for claim L9493.

Wiki claim: wiki/theory/models_computation/L9493_expanding_register_obstruction.

Section 2 of the card's proof uses the steering of the proof of claim L9491
with a weaker premise: the additive readout `g` may lose a fixed amount `A`
along a trajectory, `g(T^N x) ≤ g(x) + A`, instead of being weakly
decreasing. The averaged comparison of the Lean proof of claim L9491
(`steer_mean`, `mixed_common_mean`) carries the fixed loss through, and the
unit-reachable closed states still have one common mean.
-/
import Collatz.ModelsComputation.L9493_ExpandingRegisterObstruction.Windows

namespace Collatz.L9493

open L9491

section SteerLoss

variable {B : ℕ} [NeZero B] {Q : Type} {M : Readout B Q} {W : ℝ}

/-- `steer_mean` of claim L9491 under a bounded loss `A`. -/
theorem steer_mean_loss (hB : 1 < B) (h3B : 3 ∣ B) (hM : M.Nonneg) (hW : ∀ q d, M.weight q d ≤ W)
    (hWf : ∀ q, M.final q ≤ W) {X₀ : ℕ} {A : ℝ}
    (hbl : ∀ x N, ¬ 3 ∣ x → 2 ^ (N + 1) ≤ x → X₀ ≤ collatzT^[N] x →
      M.value (collatzT^[N] x) ≤ M.value x + A)
    {b a d v N j M' t₀ Δ : ℕ} (hb : 1 ≤ b) (ha : ¬ 3 ∣ a) (hab : a < B ^ b) (hvd : v < B ^ d)
    (hM'pos : 0 < M') (hM'j : M' ∣ B ^ j) (ht₀ : t₀ < M')
    (hsteer : ∀ σ : ℕ, collatzT^[N] (a + B ^ b * (t₀ + M' * σ)) = v + B ^ d * (σ + Δ))
    (K : ℕ) (hK : N + 1 ≤ K) (hKX : X₀ ≤ B ^ K) :
    ∃ r < B ^ j, meanCost M (M.run M.start (pad B d v)) K - W * (b + j + 2) - A ≤
      meanCost M (M.run (M.run M.start (pad B b a)) (pad B j r)) K := by
  obtain ⟨A', hA'⟩ := hM'j
  have hB0 : 0 < B := by omega
  have hA'pos : 0 < A' := by
    rcases Nat.eq_zero_or_pos A' with h | h
    · rw [h, mul_zero] at hA'; exact absurd hA' (pow_ne_zero _ (by omega))
    · exact h
  have hBK : 0 < B ^ K := pow_pos hB0 K
  set P := A' * B ^ K with hP
  set q₁ := M.run M.start (pad B b a)
  set q₂ := M.run M.start (pad B d v)
  -- the source and target values
  set src : ℕ → ℕ := fun i => a + B ^ b * (t₀ + M' * (P + i)) with hsrc
  set tgt : ℕ → ℕ := fun i => v + B ^ d * (P + i + Δ) with htgt
  have hdesc : ∀ i, M.value (tgt i) ≤ M.value (src i) + A := by
    intro i
    show M.value (v + B ^ d * (P + i + Δ)) ≤ M.value (src i) + A
    have hX : X₀ ≤ collatzT^[N] (a + B ^ b * (t₀ + M' * (P + i))) := by
      rw [hsteer (P + i)]
      have h3 : B ^ K ≤ P := Nat.le_mul_of_pos_left _ hA'pos
      have : P ≤ B ^ d * (P + i + Δ) := by
        calc P ≤ P + i + Δ := by omega
          _ ≤ _ := Nat.le_mul_of_pos_left _ (pow_pos hB0 d)
      omega
    rw [← hsteer (P + i)]
    refine hbl _ N ?_ ?_ hX
    · intro h3
      have : 3 ∣ B ^ b * (t₀ + M' * (P + i)) :=
        Dvd.dvd.mul_right (h3B.trans (dvd_pow_self B (by omega : b ≠ 0))) _
      rw [add_comm] at h3
      exact ha ((Nat.dvd_add_right this).mp h3)
    · have h1 : 2 ^ (N + 1) ≤ 2 ^ K := Nat.pow_le_pow_right (by norm_num) hK
      have h2 : 2 ^ K ≤ B ^ K := Nat.pow_le_pow_left hB K
      have h3 : B ^ K ≤ P := Nat.le_mul_of_pos_left _ hA'pos
      have h4 : P ≤ M' * (P + i) := by
        calc P ≤ P + i := Nat.le_add_right _ _
          _ ≤ M' * (P + i) := Nat.le_mul_of_pos_left _ hM'pos
      have h5 : M' * (P + i) ≤ B ^ b * (t₀ + M' * (P + i)) := by
        calc M' * (P + i) ≤ t₀ + M' * (P + i) := Nat.le_add_left _ _
          _ ≤ _ := Nat.le_mul_of_pos_left _ (pow_pos hB0 b)
      show 2 ^ (N + 1) ≤ a + B ^ b * (t₀ + M' * (P + i))
      omega
  -- upper bound on the sources
  have hupper : ∀ i₁ < A', ∀ ρ < B ^ K, M.value (src (i₁ + A' * ρ)) ≤
      W * (b + j + 2) + M.cost (M.run q₁ (pad B j (t₀ + M' * i₁))) (pad B K ρ) := by
    intro i₁ hi₁ ρ hρ
    have hr : t₀ + M' * i₁ < B ^ j := by
      rw [hA']
      calc t₀ + M' * i₁ < M' + M' * i₁ := by omega
        _ = M' * (i₁ + 1) := by ring
        _ ≤ M' * A' := Nat.mul_le_mul_left _ hi₁
    have e : src (i₁ + A' * ρ) = a + B ^ b * ((t₀ + M' * i₁) + B ^ j * (ρ + B ^ K * 1)) := by
      simp only [hsrc, hP]
      congr 2
      rw [hA']; ring
    rw [e, Readout.value, numeral_add hB b hab (by positivity), numeral_add hB j hr (by positivity),
      numeral_add hB K hρ one_pos, numeral_one hB]
    simp only [Readout.cost_append, Readout.run_append]
    have c1 := Readout.cost_le hW M.start (pad B b a)
    have c2 := Readout.cost_le hW q₁ (pad B j (t₀ + M' * i₁))
    have c3 := Readout.cost_le hW (M.run (M.run q₁ (pad B j (t₀ + M' * i₁))) (pad B K ρ))
      [Fin.ofNat B 1]
    have c4 := hWf (M.run (M.run (M.run q₁ (pad B j (t₀ + M' * i₁))) (pad B K ρ)) [Fin.ofNat B 1])
    simp only [length_pad, List.length_singleton] at c1 c2 c3
    push_cast at c3
    linarith
  -- lower bound on the targets
  have hlower : ∀ i, M.cost q₂ (pad B K ((Δ + i) % B ^ K)) ≤ M.value (tgt i) := by
    intro i
    have hZ : B ^ K ≤ P + i + Δ := by
      have : B ^ K ≤ P := Nat.le_mul_of_pos_left _ hA'pos
      omega
    have e : (P + i + Δ) % B ^ K = (Δ + i) % B ^ K := by
      rw [hP, show A' * B ^ K + i + Δ = (Δ + i) + B ^ K * A' by ring, Nat.add_mul_mod_self_left]
    have hpadZ : pad B K (P + i + Δ) = pad B K ((Δ + i) % B ^ K) := by
      rw [← pad_mod K (P + i + Δ), e]
    calc M.cost q₂ (pad B K ((Δ + i) % B ^ K))
        = M.cost (M.run M.start (pad B d v)) (pad B K (P + i + Δ)) := by rw [hpadZ]
      _ ≤ M.cost M.start (pad B d v ++ (pad B K (P + i + Δ) ++
            numeral B ((P + i + Δ) / B ^ K))) := cost_mid_le hM _ _ _ _
      _ = M.cost M.start (numeral B (tgt i)) := by
          rw [htgt]
          simp only
          rw [numeral_add hB d hvd (by omega), numeral_eq_pad_append hB K hZ]
      _ ≤ M.value (tgt i) := cost_le_value hM _
  -- sum and compare
  have hsum : (A' : ℝ) * ((B : ℝ) ^ K * meanCost M q₂ K) ≤
      (A' : ℝ) * ((B : ℝ) ^ K * (W * (b + j + 2) + A)) +
        ∑ i₁ ∈ Finset.range A', (B : ℝ) ^ K * meanCost M (M.run q₁ (pad B j (t₀ + M' * i₁))) K := by
    have hBKr : (B : ℝ) ^ K = ((B ^ K : ℕ) : ℝ) := by push_cast; ring
    have h1 : ∑ i ∈ Finset.range (B ^ K * A'), M.cost q₂ (pad B K ((Δ + i) % B ^ K)) =
        A' • ∑ ρ ∈ Finset.range (B ^ K), M.cost q₂ (pad B K ρ) :=
      sum_periodic (fun r => M.cost q₂ (pad B K r)) (B ^ K) A' Δ
    have h2 : ∑ ρ ∈ Finset.range (B ^ K), M.cost q₂ (pad B K ρ) = (B : ℝ) ^ K * meanCost M q₂ K := by
      unfold meanCost avgW
      field_simp [(powB_pos (B := B) K).ne']
    have h3 : ∑ i ∈ Finset.range (B ^ K * A'), M.cost q₂ (pad B K ((Δ + i) % B ^ K)) ≤
        ∑ i ∈ Finset.range (B ^ K * A'), M.value (src i) + ((B ^ K * A' : ℕ) : ℝ) * A := by
      have := Finset.sum_le_sum fun i (_ : i ∈ Finset.range (B ^ K * A')) =>
        (hlower i).trans (hdesc i)
      rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at this
      exact this
    have hR : ∑ i ∈ Finset.range (B ^ K * A'), M.value (src i) =
        ∑ i₁ ∈ Finset.range A', ∑ ρ ∈ Finset.range (B ^ K), M.value (src (i₁ + A' * ρ)) := by
      rw [mul_comm]; exact sum_range_mul_split _ _ _
    have h4 : ∀ i₁ ∈ Finset.range A', ∑ ρ ∈ Finset.range (B ^ K), M.value (src (i₁ + A' * ρ)) ≤
        (B : ℝ) ^ K * (W * (b + j + 2)) +
          (B : ℝ) ^ K * meanCost M (M.run q₁ (pad B j (t₀ + M' * i₁))) K := by
      intro i₁ hi₁
      have := Finset.sum_le_sum fun ρ (hρ : ρ ∈ Finset.range (B ^ K)) =>
        hupper i₁ (Finset.mem_range.mp hi₁) ρ (Finset.mem_range.mp hρ)
      rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at this
      refine this.trans (le_of_eq ?_)
      congr 1
      · rw [hBKr]
      · unfold meanCost avgW
        field_simp [(powB_pos (B := B) K).ne']
    have h5 := h3.trans (add_le_add (hR.le.trans (Finset.sum_le_sum h4)) le_rfl)
    rw [h1, h2, Finset.sum_add_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul,
      nsmul_eq_mul] at h5
    push_cast at h5
    linarith
  -- an averaging argument picks a good successor
  by_contra hcon
  push Not at hcon
  have hlt : ∀ i₁ ∈ Finset.range A', (B : ℝ) ^ K * meanCost M (M.run q₁ (pad B j (t₀ + M' * i₁))) K <
      (B : ℝ) ^ K * (meanCost M q₂ K - W * (b + j + 2) - A) := by
    intro i₁ hi₁
    have hr : t₀ + M' * i₁ < B ^ j := by
      rw [hA']
      calc t₀ + M' * i₁ < M' + M' * i₁ := by omega
        _ = M' * (i₁ + 1) := by ring
        _ ≤ M' * A' := Nat.mul_le_mul_left _ (Finset.mem_range.mp hi₁)
    exact mul_lt_mul_of_pos_left (hcon _ hr) (powB_pos K)
  have hne : (Finset.range A').Nonempty := Finset.nonempty_range_iff.mpr hA'pos.ne'
  have := Finset.sum_lt_sum_of_nonempty hne hlt
  rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul] at this
  nlinarith

end SteerLoss

/-- `mixed_common_mean` of claim L9491 under a bounded loss `A`: the
unit-reachable closed states have one common mean. -/
theorem mixed_common_mean_loss {α β : ℕ} (hα : 1 ≤ α) (hβ : 1 ≤ β) {B : ℕ} [NeZero B]
    (hBdef : B = 2 ^ α * 3 ^ β)
    {Q : Type} [Fintype Q] (M : Readout B Q) (hM : M.Nonneg) {W : ℝ}
    (hW : ∀ q d, M.weight q d ≤ W) (hWf : ∀ q, M.final q ≤ W) (hW0 : 0 ≤ W)
    {X₀ : ℕ} {A : ℝ} (hA0 : 0 ≤ A)
    (hbl : ∀ x N, ¬ 3 ∣ x → 2 ^ (N + 1) ≤ x → X₀ ≤ collatzT^[N] x →
      M.value (collatzT^[N] x) ≤ M.value x + A) :
    ∃ (S : Finset Q) (k₀ : ℕ) (μ C' : ℝ), (∀ q ∈ S, ∀ d, M.step q d ∈ S) ∧
      (∀ i₀, k₀ ≤ i₀ → 1 ≤ i₀ → ∀ x, ¬ 3 ∣ x → M.run M.start (pad _ i₀ x) ∈ S) ∧
      0 ≤ μ ∧ μ ≤ W ∧ 0 ≤ C' ∧ ∀ q ∈ S, ∀ L : ℕ, |meanCost M q L - μ * L| ≤ C' := by
  classical
  have hB : 1 < B := by
    have : 2 ≤ 2 ^ α := Nat.le_self_pow (by omega) 2
    have : 1 ≤ 3 ^ β := Nat.one_le_pow _ _ (by norm_num)
    rw [hBdef]; nlinarith
  have h3B : 3 ∣ B := by
    rw [hBdef]; exact Dvd.dvd.mul_left (dvd_pow_self 3 (by omega : β ≠ 0)) _
  obtain ⟨k₀, hk₀⟩ := reachFrom_stable M
  set S := reachFrom M k₀ with hSdef
  have hcl := reachFrom_closed M h3B k₀
  have hS : S.Nonempty := ⟨_, (mem_reachFrom M).mpr ⟨max k₀ 1, le_max_left _ _, le_max_right _ _,
    1, by norm_num, rfl⟩⟩
  have hrep : ∀ q ∈ S, ∀ D, ∃ d, D ≤ d ∧ 1 ≤ d ∧ ∃ v, ¬ 3 ∣ v ∧ v < B ^ d ∧
      M.run M.start (pad B d v) = q := by
    intro q hq D
    have hq' : q ∈ reachFrom M (max D k₀) := by rw [hk₀ _ (le_max_right _ _)]; exact hq
    rw [mem_reachFrom] at hq'
    obtain ⟨k', hk', hk1, a, ha, rfl⟩ := hq'
    refine ⟨k', (le_max_left _ _).trans hk', hk1, a % B ^ k', not_three_dvd_mod h3B hk1 ha,
      Nat.mod_lt _ (pow_pos (by omega) _), by rw [pad_mod]⟩
  have hpair : ∀ q₁ ∈ S, ∀ q₂ ∈ S, ∃ (j : ℕ) (C : ℝ) (L₀ : ℕ), 0 ≤ C ∧ ∀ K, L₀ ≤ K →
      ∃ r < B ^ j, meanCost M q₂ K - C ≤ meanCost M (M.run q₁ (pad B j r)) K := by
    intro q₁ hq₁ q₂ hq₂
    obtain ⟨b, -, hb, a, ha, hab, rfl⟩ := hrep q₁ hq₁ 1
    obtain ⟨e, he⟩ := steer hα hβ hb ha
    rw [← hBdef] at he
    obtain ⟨d, hed, hd, v, hv, hvd, rfl⟩ := hrep q₂ hq₂ e
    have hβd : e ≤ β * d := hed.trans (Nat.le_mul_of_pos_left d hβ)
    obtain ⟨N, j, M', t₀, Δ, hM'pos, hM'j, ht₀, hsteer⟩ := he d hβd v hv hvd
    refine ⟨j, W * (b + j + 2) + A, N + 1 + X₀, by positivity, fun K hK => ?_⟩
    have hKX : X₀ ≤ B ^ K := by
      have : K < B ^ K := Nat.lt_pow_self hB
      omega
    obtain ⟨r, hr, h⟩ := steer_mean_loss hB h3B hM hW hWf hbl hb ha hab hvd hM'pos hM'j ht₀
      hsteer K (by omega) hKX
    exact ⟨r, hr, by linarith⟩
  choose! jf Cf Lf hC hjCL using hpair
  set lam := (S ×ˢ S).sup (fun p => jf p.1 p.2) + 1
  set Ctot := ∑ p ∈ S ×ˢ S, Cf p.1 p.2
  set L₀ := (S ×ˢ S).sup fun p => Lf p.1 p.2
  have hmax : ∃ (lam : ℕ) (C : ℝ) (L₀ : ℕ), 1 ≤ lam ∧ 0 ≤ C ∧ ∀ L, L₀ ≤ L → ∀ q ∈ S,
      ∃ j ≤ lam, ∃ r < B ^ j,
        S.sup' hS (fun q => meanCost M q L) - C ≤ meanCost M (M.run q (pad B j r)) L := by
    refine ⟨lam, Ctot, L₀, by omega, Finset.sum_nonneg fun p hp => hC _ (Finset.mem_product.mp hp).1
      _ (Finset.mem_product.mp hp).2, fun L hL q hq => ?_⟩
    obtain ⟨q₂, hq₂, hq₂eq⟩ := Finset.exists_mem_eq_sup' hS (fun q => meanCost M q L)
    have hmem : (q, q₂) ∈ S ×ˢ S := Finset.mem_product.mpr ⟨hq, hq₂⟩
    have hL' : Lf q q₂ ≤ L :=
      (Finset.le_sup (f := fun p => Lf p.1 p.2) hmem).trans hL
    obtain ⟨r, hr, hgood⟩ := hjCL q hq q₂ hq₂ L hL'
    refine ⟨jf q q₂, ?_, r, hr, ?_⟩
    · have := Finset.le_sup (f := fun p => jf p.1 p.2) hmem
      simp only at this
      omega
    · have hCle : Cf q q₂ ≤ Ctot :=
        Finset.single_le_sum (f := fun p => Cf p.1 p.2)
          (fun p hp => hC _ (Finset.mem_product.mp hp).1 _ (Finset.mem_product.mp hp).2) hmem
      rw [hq₂eq]
      linarith
  obtain ⟨μ, C', hμ0, hμW, hC', hdev⟩ := common_mean hS hcl hM hW hW0 hmax
  refine ⟨S, k₀, μ, C', hcl, fun i₀ hi₀ hi1 x hx => ?_, hμ0, hμW, hC', hdev⟩
  rw [hSdef, mem_reachFrom]
  exact ⟨i₀, hi₀, hi1, x, hx, rfl⟩

end Collatz.L9493
