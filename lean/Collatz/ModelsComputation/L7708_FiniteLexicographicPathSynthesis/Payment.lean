/-
Collatz/ModelsComputation/L7708_FiniteLexicographicPathSynthesis/Payment.lean -- part of the
proof of claim L7708: maximal scalar payment, greedy completeness
and the coordinate bound.
-/
import Collatz.ModelsComputation.L7708_FiniteLexicographicPathSynthesis.Walks

namespace Collatz.L7708

/-! The cone and the linear costs -/

lemma inCone_zero {k r : ℕ} (g : Fin r → Fin k → ℚ) : InCone g 0 :=
  ⟨0, fun _ => le_rfl, by simp⟩

lemma inCone_add {k r : ℕ} {g : Fin r → Fin k → ℚ} {θ θ' : Fin k → ℚ} (h : InCone g θ)
    (h' : InCone g θ') : InCone g (θ + θ') := by
  obtain ⟨μ, hμ, rfl⟩ := h
  obtain ⟨μ', hμ', rfl⟩ := h'
  refine ⟨μ + μ', fun j => add_nonneg (hμ j) (hμ' j), ?_⟩
  simp only [Pi.add_apply, add_smul, Finset.sum_add_distrib]

lemma inCone_smul {k r : ℕ} {g : Fin r → Fin k → ℚ} {θ : Fin k → ℚ} (h : InCone g θ) {a : ℚ}
    (ha : 0 ≤ a) : InCone g (a • θ) := by
  obtain ⟨μ, hμ, rfl⟩ := h
  refine ⟨a • μ, fun j => mul_nonneg ha (hμ j), ?_⟩
  simp only [Finset.smul_sum, Pi.smul_apply, smul_eq_mul, mul_smul]

lemma linCost_add {E : Type} {k : ℕ} (L : E → Fin k → ℚ) (θ θ' : Fin k → ℚ) (e : E) :
    linCost L (θ + θ') e = linCost L θ e + linCost L θ' e := by
  simp only [linCost, Pi.add_apply, mul_add, Finset.sum_add_distrib]

lemma linCost_zero {E : Type} {k : ℕ} (L : E → Fin k → ℚ) (e : E) : linCost L 0 e = 0 := by
  simp [linCost]

lemma linCost_smul {E : Type} {k : ℕ} (L : E → Fin k → ℚ) (a : ℚ) (θ : Fin k → ℚ) (e : E) :
    linCost L (a • θ) e = a * linCost L θ e := by
  simp only [linCost, Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => by ring

lemma walkCost_mul {E : Type} (a : ℚ) (c : E → ℚ) (w : List E) :
    walkCost (fun e => a * c e) w = a * walkCost c w :=
  List.sum_map_mul_left w c a

namespace Graph

variable {V E : Type} (G : Graph V E) {k r : ℕ} (g : Fin r → Fin k → ℚ) (L : E → Fin k → ℚ)

/-- A weak scalar candidate on `H`: a cone point with potentials, zero at the start and the
finish, making every reduced cost on `H` nonnegative. -/
def Feasible (H : Set E) (θ : Fin k → ℚ) (p : V → ℚ) : Prop :=
  InCone g θ ∧ p G.start = 0 ∧ p G.finish = 0 ∧ ∀ f ∈ H, 0 ≤ G.reduced (linCost L θ) p f

lemma reduced_add (θ θ' : Fin k → ℚ) (p p' : V → ℚ) (e : E) :
    G.reduced (linCost L (θ + θ')) (p + p') e =
      G.reduced (linCost L θ) p e + G.reduced (linCost L θ') p' e := by
  simp only [reduced, linCost_add, Pi.add_apply]
  ring

lemma Feasible.add {H : Set E} {θ θ' : Fin k → ℚ} {p p' : V → ℚ} (h : G.Feasible g L H θ p)
    (h' : G.Feasible g L H θ' p') : G.Feasible g L H (θ + θ') (p + p') := by
  refine ⟨inCone_add h.1 h'.1, by simp [h.2.1, h'.2.1], by simp [h.2.2.1, h'.2.2.1], ?_⟩
  intro f hf
  rw [G.reduced_add]
  exact add_nonneg (h.2.2.2 f hf) (h'.2.2.2 f hf)

lemma feasible_zero (H : Set E) : G.Feasible g L H 0 0 := by
  refine ⟨inCone_zero g, rfl, rfl, fun f _ => ?_⟩
  simp [reduced, linCost_zero]

lemma payable_iff (H : Set E) (e : E) :
    G.Payable g L H e ↔ e ∈ H ∧ ∃ θ p, G.Feasible g L H θ p ∧ 0 < G.reduced (linCost L θ) p e := by
  unfold Payable Feasible
  constructor
  · rintro ⟨he, θ, hθ, p, hS, hZ, hf, hpos⟩
    exact ⟨he, θ, p, ⟨hθ, hS, hZ, hf⟩, hpos⟩
  · rintro ⟨he, θ, p, ⟨hθ, hS, hZ, hf⟩, hpos⟩
    exact ⟨he, θ, hθ, p, hS, hZ, hf, hpos⟩

/-- Nonpayable edges have zero reduced cost for every weak candidate. -/
lemma reduced_eq_zero_of_not_payable {H : Set E} {θ : Fin k → ℚ} {p : V → ℚ}
    (h : G.Feasible g L H θ p) {e : E} (he : e ∈ H) (hn : ¬ G.Payable g L H e) :
    G.reduced (linCost L θ) p e = 0 := by
  rcases (h.2.2.2 e he).lt_or_eq with hpos | hz
  · exact absurd ((G.payable_iff g L H e).2 ⟨he, θ, p, h, hpos⟩) hn
  · exact hz.symm

/-- Maximal payment: a single weak candidate pays every payable edge, by summing one witness
per payable edge. -/
theorem exists_maximal [Fintype E] (H : Set E) :
    ∃ θ p, G.Feasible g L H θ p ∧ ∀ e, G.Payable g L H e → 0 < G.reduced (linCost L θ) p e := by
  classical
  have key : ∀ T : Finset E, (∀ e ∈ T, G.Payable g L H e) →
      ∃ θ p, G.Feasible g L H θ p ∧ ∀ e ∈ T, 0 < G.reduced (linCost L θ) p e := by
    intro T
    induction T using Finset.induction_on with
    | empty => exact fun _ => ⟨0, 0, G.feasible_zero g L H, by simp⟩
    | insert e T heT ih =>
      intro hT
      obtain ⟨θ, p, hf, hpos⟩ := ih fun f hf => hT f (Finset.mem_insert_of_mem hf)
      obtain ⟨he, θ', p', hf', hpos'⟩ := (G.payable_iff g L H e).1 (hT e (Finset.mem_insert_self e T))
      refine ⟨θ + θ', p + p', hf.add G g L hf', ?_⟩
      intro f hfT
      rw [G.reduced_add]
      rcases Finset.mem_insert.1 hfT with rfl | hfT
      · exact add_pos_of_nonneg_of_pos (hf.2.2.2 f he) hpos'
      · have hfH : f ∈ H := ((G.payable_iff g L H f).1 (hT f (Finset.mem_insert_of_mem hfT))).1
        exact add_pos_of_pos_of_nonneg (hpos f hfT) (hf'.2.2.2 f hfH)
  obtain ⟨θ, p, hf, hpos⟩ := key (Finset.univ.filter fun e => G.Payable g L H e)
    (fun e he => (Finset.mem_filter.1 he).2)
  exact ⟨θ, p, hf, fun e he => hpos e (Finset.mem_filter.2 ⟨Finset.mem_univ e, he⟩)⟩

lemma payStep_subset (H : Set E) : G.payStep g L H ⊆ H :=
  fun _ he => (G.trim_subset _ he).1

/-- Greedy completeness: a successful tuple of length `d` on a trimmed graph leaves no
complete walk after `d` stages of maximal payment. -/
theorem not_hasComplete_of_succeeds [Fintype E] (hA : G.Absorbing) :
    ∀ (d : ℕ) (H : Set E), G.trim H = H → ∀ θ : Fin d → Fin k → ℚ, (∀ h, InCone g (θ h)) →
      G.Succeeds L H θ → ¬ G.HasComplete ((G.payStep g L)^[d] H) := by
  intro d
  induction d with
  | zero =>
    rintro H - θ - hs ⟨w, hw⟩
    exact not_lexPos_zero _ (hs w hw)
  | succ d ih =>
    intro H hH θ hθ hs
    have hc0 : ∀ w, G.IsWalk H G.start w G.finish → 0 ≤ walkCost (linCost L (θ 0)) w :=
      fun w hw => (hs w hw).head_nonneg
    obtain ⟨p, hS, hZ, hp⟩ := G.exists_potential_rat hA hH _ hc0
    have hfeas : G.Feasible g L H (θ 0) p := ⟨hθ 0, hS, hZ, hp⟩
    rw [Function.iterate_succ_apply]
    refine ih _ (G.trim_trim _) (Fin.tail θ) (fun h => hθ h.succ) ?_
    intro w hw
    have hwH : G.IsWalk H G.start w G.finish := G.walk_mono hw (G.payStep_subset g L H)
    have hz : walkCost (linCost L (θ 0)) w = 0 := by
      rw [← G.walkCost_reduced_complete _ p hS hZ hw]
      refine walkCost_eq_zero _ _ fun e he => ?_
      have he' := G.trim_subset _ (G.walk_mem hw e he)
      exact G.reduced_eq_zero_of_not_payable g L hfeas he'.1 he'.2
    rcases (lexPos_succ _).1 (hs w hwH) with h' | ⟨-, h'⟩
    · exact absurd hz (ne_of_gt h')
    · exact h'

/-- Soundness of maximal payment: if `n` stages leave no complete walk, the `n` maximal
payments form a successful tuple. -/
theorem succeeds_of_not_hasComplete [Fintype E] :
    ∀ (n : ℕ) (H : Set E), ¬ G.HasComplete ((G.payStep g L)^[n] H) →
      ∃ θ : Fin n → Fin k → ℚ, (∀ h, InCone g (θ h)) ∧ G.Succeeds L H θ := by
  intro n
  induction n with
  | zero =>
    intro H hH
    exact ⟨fun h => h.elim0, fun h => h.elim0, fun w hw => absurd ⟨w, hw⟩ hH⟩
  | succ n ih =>
    intro H hH
    rw [Function.iterate_succ_apply] at hH
    obtain ⟨θ', hθ', hs'⟩ := ih _ hH
    obtain ⟨θ, p, hf, hpos⟩ := G.exists_maximal g L H
    refine ⟨Fin.cons θ θ', fun h => Fin.cases hf.1 (fun h => hθ' h) h, ?_⟩
    intro w hw
    have hred : walkCost (linCost L θ) w = walkCost (G.reduced (linCost L θ) p) w :=
      (G.walkCost_reduced_complete _ p hf.2.1 hf.2.2.1 hw).symm
    have hnn : ∀ e ∈ w, 0 ≤ G.reduced (linCost L θ) p e :=
      fun e he => hf.2.2.2 e (G.walk_mem hw e he)
    rw [lexPos_succ]
    simp only [Fin.cons_zero]
    by_cases hpay : ∃ e ∈ w, G.Payable g L H e
    · obtain ⟨e, he, hpe⟩ := hpay
      left
      rw [hred]
      exact walkCost_pos _ w hnn he (hpos e hpe)
    · right
      rw [not_exists] at hpay
      have hz : ∀ e ∈ w, G.reduced (linCost L θ) p e = 0 := fun e he =>
        G.reduced_eq_zero_of_not_payable g L hf (G.walk_mem hw e he) fun h => hpay e ⟨he, h⟩
      refine ⟨by rw [hred]; exact walkCost_eq_zero _ _ hz, ?_⟩
      have hw' : G.IsWalk (G.payStep g L H) G.start w G.finish :=
        G.walk_trim (G.walk_of_mem hw fun e he => ⟨G.walk_mem hw e he, fun h => hpay e ⟨he, h⟩⟩)
      exact hs' w hw'

end Graph

/-! Stabilization of a decreasing iteration -/

lemma iterate_antitone {E : Type} (f : Set E → Set E) (hf : ∀ H, f H ⊆ H) (H : Set E) :
    ∀ m n, m ≤ n → f^[n] H ⊆ f^[m] H := by
  intro m n hmn
  induction n, hmn using Nat.le_induction with
  | base => exact le_rfl
  | succ n _ ih =>
    rw [Function.iterate_succ_apply']
    exact (hf _).trans ih

lemma iterate_card_subset {E : Type} [Fintype E] (f : Set E → Set E) (hf : ∀ H, f H ⊆ H)
    (H : Set E) (d : ℕ) : f^[Fintype.card E] H ⊆ f^[d] H := by
  rcases le_or_gt d (Fintype.card E) with hd | hd
  · exact iterate_antitone f hf H _ _ hd
  -- some stage at or before `|E|` is stationary
  have hstat : ∃ j ≤ Fintype.card E, f^[j + 1] H = f^[j] H := by
    by_contra hno'
    have hno : ∀ j ≤ Fintype.card E, f^[j + 1] H ≠ f^[j] H := fun j hj h => hno' ⟨j, hj, h⟩
    have hcard : ∀ j ≤ Fintype.card E + 1, (f^[j] H).ncard + j ≤ H.ncard := by
      intro j hj
      induction j with
      | zero => simp
      | succ j ih =>
        have hlt : (f^[j + 1] H).ncard < (f^[j] H).ncard := by
          apply Set.ncard_lt_ncard
          rw [Function.iterate_succ_apply']
          exact ssubset_of_subset_of_ne (hf _) (by
            rw [← Function.iterate_succ_apply' f j H]
            exact hno j (by omega))
          exact Set.toFinite _
        have := ih (by omega)
        omega
    have h1 := hcard _ le_rfl
    have h2 := Set.ncard_le_card H
    rw [Nat.card_eq_fintype_card] at h2
    omega
  obtain ⟨j, hj, hfix⟩ := hstat
  have hconst : ∀ n, j ≤ n → f^[n] H = f^[j] H := by
    intro n hn
    induction n, hn using Nat.le_induction with
    | base => rfl
    | succ n _ ih =>
      rw [Function.iterate_succ_apply', ih, ← Function.iterate_succ_apply' f j H, hfix]
  rw [hconst (Fintype.card E) hj, hconst d (by omega)]

/-! The cone parts of the claim -/

theorem maxPayment_holds : maxPayment := by
  intro V E _ G k r g L _ hA
  constructor
  · rintro ⟨d, θ, hθ, hs⟩ hc
    have hs' : G.Succeeds L (G.trim Set.univ) θ :=
      fun w hw => hs w (G.walk_mono hw (Set.subset_univ _))
    apply G.not_hasComplete_of_succeeds g L hA d _ (G.trim_trim _) θ hθ hs'
    exact hc.mono G (iterate_card_subset _ (G.payStep_subset g L) _ d)
  · intro hc
    obtain ⟨θ, hθ, hs⟩ := G.succeeds_of_not_hasComplete g L _ _ hc
    exact ⟨_, θ, hθ, fun w hw => hs w (G.walk_trim hw)⟩

theorem coordinateBound_holds : coordinateBound := by
  intro V E _ G k r g L hSZ hA hex
  have hc := ((maxPayment_holds V E G k r g L hSZ hA).1 hex)
  obtain ⟨θ, hθ, hs⟩ := G.succeeds_of_not_hasComplete g L _ _ hc
  choose N hN c' hc' using fun h => exists_int_scale (linCost L (θ h))
  refine ⟨Fintype.card E, fun h => (N h : ℚ) • θ h, le_rfl,
    fun h => inCone_smul (hθ h) (by positivity), fun h e => ⟨c' h e, ?_⟩, ?_⟩
  · rw [linCost_smul, hc']
  · intro w hw
    have := (hs w (G.walk_trim hw))
    have hfun : ∀ h, linCost L ((N h : ℚ) • θ h) = fun e => (N h : ℚ) * linCost L (θ h) e :=
      fun h => funext (linCost_smul L _ _)
    show LexPos fun h => walkCost (linCost L ((N h : ℚ) • θ h)) w
    simp only [hfun, walkCost_mul]
    exact (lexPos_mul_iff (fun h => (N h : ℚ)) _ fun h => by exact_mod_cast hN h).2 this

end Collatz.L7708
