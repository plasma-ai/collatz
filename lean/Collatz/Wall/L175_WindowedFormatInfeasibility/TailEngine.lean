/-
Collatz/Wall/L175_WindowedFormatInfeasibility/TailEngine.lean -- the
TAIL leg of claim L175's successor theorem: the depth-perturbed
potentials (`pot = -beta'`), the argmin-pot lift routing, the
scaled-power comparison that makes one exact row evaluation at
`Q0 = 21/20` cover ALL `q >= 21/20`, and the potential-conjugated
max-ratio kill `not_t3rFeasible_of_Q0_le` delivering
`tail_pos`/`tail_neg`. Claim-specific scaffolding in
`namespace Collatz.L175`.
-/
import Collatz.Wall.L175_WindowedFormatInfeasibility.Windows

namespace Collatz.L175
/-! ## The depth-perturbed potentials (the card's _proof.md Lemma 1),
as `pot = -beta'` -/
/-- `pot(a) = -beta'(a)`, gauge +1: 38 on {2,8,11,20}, 12 on {13,22},
76 on {17,26}, 0 elsewhere. -/
def potP : ℕ → ℕ := fun a => [0, 0, 38, 0, 0, 0, 0, 0, 38, 0, 0, 38, 0, 12, 0, 0, 0, 76, 0, 0, 38, 0, 12, 0, 0, 0, 76].getD a 0
/-- The mirror gauge: `potM(a) = potP((-a) mod 27)`. -/
def potM : ℕ → ℕ := fun a => [0, 76, 0, 0, 0, 12, 0, 38, 0, 0, 76, 0, 0, 0, 12, 0, 38, 0, 0, 38, 0, 0, 0, 0, 0, 38, 0].getD a 0
/-- Argmin-pot lift per mod-9 child class, gauge +1 (the tail-leg
routing: `liftMin` at the potential vector is bounded through this
lift). -/
def rtP : ℕ → ℕ := fun c => [0, 1, 2, 0, 4, 5, 0, 7, 8].getD c 0
/-- The mirror routing, gauge -1. -/
def rtM : ℕ → ℕ := fun c => [0, 19, 2, 0, 4, 23, 0, 7, 8].getD c 0
/-- The tail-leg selection (routing composed with the child map). -/
def selRtP : ℕ → ℕ := fun x => rtP (child9 1 x)
/-- The mirror tail-leg selection, gauge -1. -/
def selRtM : ℕ → ℕ := fun x => rtM (child9 (-1) x)
/-- The tail-leg routing is a valid lift selection, gauge +1. -/
theorem selRtP_valid : SelValid 1 selRtP := by decide
/-- The mirror routing is a valid lift selection, gauge -1. -/
theorem selRtM_valid : SelValid (-1) selRtM := by decide
/-! ## The scaled-power comparison (the TAIL leg's q-monotonicity) -/
/-- `q^e · Q0^E ≤ Q0^e · q^E` for `Q0 = 21/20 ≤ q` and `e ≤ E`: the
one-evaluation-covers-the-tail mechanism, symbolically in `q`. -/
private lemma pow_mul_pow_le {q : ℚ} (hq : (21 / 20 : ℚ) ≤ q) {e E : ℕ}
    (he : e ≤ E) :
    q ^ e * (21 / 20 : ℚ) ^ E ≤ (21 / 20 : ℚ) ^ e * q ^ E := by
  have h0 : (0 : ℚ) < 21 / 20 := by norm_num
  have hq0 : (0 : ℚ) < q := lt_of_lt_of_le h0 hq
  have hE : e + (E - e) = E := Nat.add_sub_cancel' he
  have hstep : (21 / 20 : ℚ) ^ (E - e) ≤ q ^ (E - e) :=
    pow_le_pow_left₀ h0.le hq _
  calc q ^ e * (21 / 20 : ℚ) ^ E
      = (q ^ e * (21 / 20 : ℚ) ^ e) * (21 / 20 : ℚ) ^ (E - e) := by
        conv_lhs => rw [← hE, pow_add]
        ring
    _ ≤ (q ^ e * (21 / 20 : ℚ) ^ e) * q ^ (E - e) :=
        mul_le_mul_of_nonneg_left hstep (by positivity)
    _ = (21 / 20 : ℚ) ^ e * q ^ E := by
        rw [show q ^ e * (21 / 20 : ℚ) ^ e * q ^ (E - e) =
          (21 / 20 : ℚ) ^ e * (q ^ e * q ^ (E - e)) from by ring,
          ← pow_add, hE]
/-- Row transfer: a strict row at `Q0 = 21/20` transfers to ALL
`q ≥ Q0` when every exponent is dominated (`e p ≤ E`). -/
private lemma sum_pow_lt_pow {q : ℚ} (hq : (21 / 20 : ℚ) ≤ q) {E : ℕ}
    {s : Finset ℕ} {e : ℕ → ℕ} (he : ∀ p ∈ s, e p ≤ E)
    (h0 : (∑ p ∈ s, (21 / 20 : ℚ) ^ e p) < (21 / 20 : ℚ) ^ E) :
    (∑ p ∈ s, q ^ e p) < q ^ E := by
  have hQ0 : (0 : ℚ) < 21 / 20 := by norm_num
  have hq0 : (0 : ℚ) < q := lt_of_lt_of_le hQ0 hq
  have hE20 : (0 : ℚ) < (21 / 20 : ℚ) ^ E := pow_pos hQ0 E
  have hkey : (∑ p ∈ s, q ^ e p) * (21 / 20 : ℚ) ^ E ≤
      (∑ p ∈ s, (21 / 20 : ℚ) ^ e p) * q ^ E := by
    rw [Finset.sum_mul, Finset.sum_mul]
    exact Finset.sum_le_sum fun p hp => pow_mul_pow_le hq (he p hp)
  have h2 : (∑ p ∈ s, (21 / 20 : ℚ) ^ e p) * q ^ E <
      (21 / 20 : ℚ) ^ E * q ^ E :=
    mul_lt_mul_of_pos_right h0 (pow_pos hq0 E)
  have hfin : (∑ p ∈ s, q ^ e p) * (21 / 20 : ℚ) ^ E <
      q ^ E * (21 / 20 : ℚ) ^ E := by
    calc (∑ p ∈ s, q ^ e p) * (21 / 20 : ℚ) ^ E
        ≤ (∑ p ∈ s, (21 / 20 : ℚ) ^ e p) * q ^ E := hkey
      _ < (21 / 20 : ℚ) ^ E * q ^ E := h2
      _ = q ^ E * (21 / 20 : ℚ) ^ E := by ring
  exact lt_of_mul_lt_mul_right hfin hE20.le
/-- Cleared ℕ row at `Q0` (kernel target) → the ℚ row at `Q0`. -/
private lemma q0_row_of_nat {E : ℕ} {s : Finset ℕ} {e : ℕ → ℕ}
    (he : ∀ p ∈ s, e p ≤ E)
    (hN : (∑ p ∈ s, 21 ^ e p * 20 ^ (E - e p)) < 21 ^ E) :
    (∑ p ∈ s, (21 / 20 : ℚ) ^ e p) < (21 / 20 : ℚ) ^ E := by
  have h20 : (0 : ℚ) < (20 : ℚ) ^ E := by positivity
  have hcast : (∑ p ∈ s, (21 / 20 : ℚ) ^ e p) * (20 : ℚ) ^ E =
      ((∑ p ∈ s, 21 ^ e p * 20 ^ (E - e p) : ℕ) : ℚ) := by
    rw [Nat.cast_sum, Finset.sum_mul]
    refine Finset.sum_congr rfl fun p hp => ?_
    have hEp : e p + (E - e p) = E := Nat.add_sub_cancel' (he p hp)
    push_cast
    rw [div_pow, show (20 : ℚ) ^ E = 20 ^ e p * 20 ^ (E - e p) from by
      rw [← pow_add, hEp]]
    field_simp
  have h21 : (21 / 20 : ℚ) ^ E * (20 : ℚ) ^ E = (21 : ℚ) ^ E := by
    rw [div_pow]
    field_simp
  have hlt : (∑ p ∈ s, (21 / 20 : ℚ) ^ e p) * (20 : ℚ) ^ E <
      (21 / 20 : ℚ) ^ E * (20 : ℚ) ^ E := by
    rw [hcast, h21]
    exact_mod_cast hN
  exact lt_of_mul_lt_mul_right hlt h20.le
/-- Weight-times-clearing, symbolically in `q`: `winWt q (-37) p ·
q^2459 = q^(2496 - 64p)` (`p ≤ 39`). -/
private lemma winWt_M37_mul_pow {q : ℚ} (hq : 0 < q) {p : ℕ} (hp : p ≤ 39) :
    winWt q (-37) p * q ^ 2459 = q ^ (2496 - 64 * p) := by
  have hq0 : q ≠ 0 := ne_of_gt hq
  unfold winWt
  rw [one_div, inv_zpow, ← zpow_neg,
    show (-(64 * (p : ℤ) + -37)) =
      ((2496 - 64 * p : ℕ) : ℤ) - ((2459 : ℕ) : ℤ) from by push_cast; omega,
    zpow_sub₀ hq0, zpow_natCast, zpow_natCast]
  field_simp
/-! ## The TAIL leg (`q ≥ 21/20`): potential-conjugated kill -/
/-- The generic tail kill: a valid selection whose potential row
system has every slot exponent dominated AND every cleared `Q0`-row
strict kills feasibility at EVERY `q ≥ 21/20` (max-ratio argument at
the potential vector `v_q(a) = q^pot(a)`). -/
private lemma not_t3rFeasible_of_Q0_le (eps : ℤ) (pot σ : ℕ → ℕ)
    (hsel : SelValid eps σ)
    (hslack : ∀ a ∈ U27, ∀ p ∈ Finset.range 40,
      liveClass eps (rayClass p a) →
        2496 - 64 * p + pot (σ (rayClass p a)) ≤ 2459 + pot a)
    (hrowN : ∀ a ∈ U27, (∑ p ∈ Finset.range 40,
        if liveClass eps (rayClass p a) then
          21 ^ (2496 - 64 * p + pot (σ (rayClass p a))) *
            20 ^ ((2459 + pot a) - (2496 - 64 * p + pot (σ (rayClass p a))))
        else 0) < 21 ^ (2459 + pot a)) :
    ∀ q : ℚ, (21 / 20 : ℚ) ≤ q → ¬ T3RFeasible (-37) q eps := by
  intro q hq hfeas
  have hq0 : (0 : ℚ) < q := lt_of_lt_of_le (by norm_num) hq
  obtain ⟨u, hpos, hle⟩ := hfeas
  have hU : U27.Nonempty := ⟨1, by decide⟩
  obtain ⟨A, hA, hmax⟩ := U27.exists_max_image (fun a => u a / q ^ pot a) hU
  have hvpos : ∀ b : ℕ, (0 : ℚ) < q ^ pot b := fun b => pow_pos hq0 _
  have hkey : ∀ b ∈ U27, u b * q ^ pot A ≤ u A * q ^ pot b := by
    intro b hb
    have h1 := hmax b hb
    rw [div_le_div_iff₀ (hvpos b) (hvpos A)] at h1
    linarith
  -- transfer row at A dominated by the routed selection
  have hsel_le : winTransfer (-37) q eps u A ≤
      ∑ p ∈ Finset.range 40,
        if liveClass eps (rayClass p A) then
          winWt q (-37) p * u (σ (rayClass p A))
        else 0 := by
    unfold winTransfer
    refine Finset.sum_le_sum fun p hp => ?_
    split_ifs with hlive
    · exact mul_le_mul_of_nonneg_left
        (liftMin_le_of_trio (hsel _ (rayClass_mem_range p A) hlive).2)
        (winWt_nonneg hq0 (-37) p)
    · exact le_refl 0
  -- ratio step at the max-ratio row
  have hratio : (∑ p ∈ Finset.range 40,
        if liveClass eps (rayClass p A) then
          winWt q (-37) p * u (σ (rayClass p A))
        else 0) * q ^ pot A ≤
      u A * ∑ p ∈ Finset.range 40,
        if liveClass eps (rayClass p A) then
          winWt q (-37) p * q ^ pot (σ (rayClass p A))
        else 0 := by
    rw [Finset.sum_mul, Finset.mul_sum]
    refine Finset.sum_le_sum fun p hp => ?_
    split_ifs with hlive
    · have hmem := hsel _ (rayClass_mem_range p A) hlive
      have h1 := hkey _ hmem.1
      have hwt := winWt_nonneg hq0 (-37) p
      calc winWt q (-37) p * u (σ (rayClass p A)) * q ^ pot A
          = winWt q (-37) p * (u (σ (rayClass p A)) * q ^ pot A) := by ring
        _ ≤ winWt q (-37) p * (u A * q ^ pot (σ (rayClass p A))) :=
            mul_le_mul_of_nonneg_left h1 hwt
        _ = u A * (winWt q (-37) p * q ^ pot (σ (rayClass p A))) := by ring
    · simp
  -- the strict potential row at A (Q0 evaluation + scaled transfer)
  have hstrictQ : (∑ p ∈ Finset.range 40,
      if liveClass eps (rayClass p A) then
        winWt q (-37) p * q ^ pot (σ (rayClass p A))
      else 0) < q ^ pot A := by
    have hesub : ∀ p ∈ (Finset.range 40).filter
        (fun p => liveClass eps (rayClass p A)),
        2496 - 64 * p + pot (σ (rayClass p A)) ≤ 2459 + pot A := by
      intro p hp
      rw [Finset.mem_filter] at hp
      exact hslack A hA p hp.1 hp.2
    have hNfilt : (∑ p ∈ (Finset.range 40).filter
        (fun p => liveClass eps (rayClass p A)),
          21 ^ (2496 - 64 * p + pot (σ (rayClass p A))) *
            20 ^ ((2459 + pot A) -
              (2496 - 64 * p + pot (σ (rayClass p A))))) <
        21 ^ (2459 + pot A) := by
      rw [Finset.sum_filter]
      exact hrowN A hA
    have hq0row := q0_row_of_nat hesub hNfilt
    have hqrow := sum_pow_lt_pow hq hesub hq0row
    rw [Finset.sum_filter] at hqrow
    have hiden : (∑ p ∈ Finset.range 40,
        if liveClass eps (rayClass p A) then
          winWt q (-37) p * q ^ pot (σ (rayClass p A))
        else 0) * q ^ 2459 =
        ∑ p ∈ Finset.range 40,
          if liveClass eps (rayClass p A) then
            q ^ (2496 - 64 * p + pot (σ (rayClass p A)))
          else 0 := by
      rw [Finset.sum_mul]
      refine Finset.sum_congr rfl fun p hp => ?_
      rw [Finset.mem_range] at hp
      split_ifs with hlive
      · rw [mul_right_comm, winWt_M37_mul_pow hq0 (by omega), ← pow_add]
      · simp
    have h2459 : (0 : ℚ) < q ^ 2459 := pow_pos hq0 _
    have hfin : (∑ p ∈ Finset.range 40,
        if liveClass eps (rayClass p A) then
          winWt q (-37) p * q ^ pot (σ (rayClass p A))
        else 0) * q ^ 2459 < q ^ pot A * q ^ 2459 := by
      rw [hiden, show q ^ pot A * q ^ 2459 = q ^ (2459 + pot A) from by
        rw [← pow_add, Nat.add_comm]]
      exact hqrow
    exact lt_of_mul_lt_mul_right hfin h2459.le
  -- assemble the contradiction
  have huA : 0 < u A := hpos A hA
  have hchain : u A * q ^ pot A < u A * q ^ pot A := by
    calc u A * q ^ pot A
        ≤ winTransfer (-37) q eps u A * q ^ pot A :=
          mul_le_mul_of_nonneg_right (hle A hA) (hvpos A).le
      _ ≤ (∑ p ∈ Finset.range 40,
            if liveClass eps (rayClass p A) then
              winWt q (-37) p * u (σ (rayClass p A))
            else 0) * q ^ pot A :=
          mul_le_mul_of_nonneg_right hsel_le (hvpos A).le
      _ ≤ u A * ∑ p ∈ Finset.range 40,
            if liveClass eps (rayClass p A) then
              winWt q (-37) p * q ^ pot (σ (rayClass p A))
            else 0 := hratio
      _ < u A * q ^ pot A := mul_lt_mul_of_pos_left hstrictQ huA
  exact lt_irrefl _ hchain
/-- TAIL kill, gauge +1: no feasible vector at any `q ≥ 21/20`. -/
theorem tail_pos : ∀ q : ℚ, (21 / 20 : ℚ) ≤ q →
    ¬ T3RFeasible (-37) q 1 :=
  not_t3rFeasible_of_Q0_le 1 potP selRtP selRtP_valid (by decide)
    (by decide +kernel)
/-- TAIL kill, gauge -1 (mirror tables). -/
theorem tail_neg : ∀ q : ℚ, (21 / 20 : ℚ) ≤ q →
    ¬ T3RFeasible (-37) q (-1) :=
  not_t3rFeasible_of_Q0_le (-1) potM selRtM selRtM_valid (by decide)
    (by decide +kernel)

end Collatz.L175
