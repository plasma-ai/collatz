/-
Collatz/Wall/L175_WindowedFormatInfeasibility/Windows.lean -- the
shared windowed level-3 format vocabulary consumed by claim L175
(claim card collatz/theory/wall/format/L175_windowed_format_infeasibility) --
the format of claim L160 (claim card
collatz/theory/wall/format/L160_windowed_format_recomputation): the level-3
tables derived from the shortcut-map preimage conditions, the
windowed transfer operator and (T3R) feasibility, the cleared-integer
certificate shapes and their cast bridges, the max-ratio ceiling
bridge, the logb digit-bracket helpers, and the format values
`gammaW`/`gammaZ` as suprema over the feasible-rate sets.

Shared vocabulary in plain `namespace Collatz` (first consumer: L175;
promotion out of this folder is the area manager's call at the third
consumer). Four helpers consumed by several modules of the folder are
deliberately non-private (`rayClass_mem_range`, `liftMin_le_of_trio`,
`winWt_nonneg`, and the logb quartet `logb_ge/gt/lt/le_of_pow`).

`liveClass` must stay an `abbrev`: every `decide` site in the folder
leans on its derived `Decidable` instance.

`gammaW`/`gammaZ` are noncomputable `sSup` over `Set ℝ`; facts about
`gammaZ` are stated CONDITIONALLY on `BddAbove` here and in the
L160-side facts (`GammaFacts.lean` -- the boundedness hypothesis),
and claim L175 discharges the condition -- that conditional/discharge
handshake is the load-bearing seam of the pair.
-/
import Mathlib.Data.Finset.Max
import Mathlib.Analysis.SpecialFunctions.Log.Base

namespace Collatz
/-! ## The level-3 tables, derived from the preimage conditions -/
/-- The 18 unit classes mod 27. -/
def U27 : Finset ℕ := (Finset.range 27).filter (fun a => ¬ 3 ∣ a)
/-- Class `a` (mod 27) is LIVE for gauge `eps`: it is a unit, the odd
preimage exists (`3 ∣ 2a - eps`, shortcut-map preimage condition), and
the determined child is a unit (`¬ 9 ∣ 2a - eps`). -/
abbrev liveClass (eps : ℤ) (a : ℕ) : Prop :=
  ¬ (3 : ℤ) ∣ (a : ℤ) ∧ (2 * (a : ℤ) - eps) % 3 = 0 ∧
    ¬ (2 * (a : ℤ) - eps) % 9 = 0
/-- The determined mod-9 child class of a live class. -/
def child9 (eps : ℤ) (a : ℕ) : ℕ := (((2 * (a : ℤ) - eps) / 3) % 9).toNat
/-- The class at ray position `p` above `a`: `2^p a` mod 27. -/
def rayClass (p a : ℕ) : ℕ := 2 ^ p * a % 27
/-! ## The windowed transfer operator and (T3R) feasibility -/
/-- The format weight `(1/q)^(64p + G)` at ray position `p`. -/
def winWt (q : ℚ) (G : ℤ) (p : ℕ) : ℚ := (1 / q) ^ (64 * (p : ℤ) + G)
/-- Adversarial minimum of `u` over the lift trio of a mod-9 class. -/
def liftMin (u : ℕ → ℚ) (c : ℕ) : ℚ := min (u c) (min (u (c + 9)) (u (c + 18)))
/-- The windowed (ray-block) transfer operator at booking grid `G`,
window P = 40 (the (T3R) format definition of claim L160). -/
def winTransfer (G : ℤ) (q : ℚ) (eps : ℤ) (u : ℕ → ℚ) (a : ℕ) : ℚ :=
  ∑ p ∈ Finset.range 40,
    if liveClass eps (rayClass p a) then
      winWt q G p * liftMin u (child9 eps (rayClass p a))
    else 0
/-- (T3R) feasibility at rate `q`, gauge `eps`, booking `G`: a
positive vector on the unit classes satisfying the windowed transfer
inequality componentwise. -/
def T3RFeasible (G : ℤ) (q : ℚ) (eps : ℤ) : Prop :=
  ∃ u : ℕ → ℚ, (∀ a ∈ U27, 0 < u a) ∧ ∀ a ∈ U27, u a ≤ winTransfer G q eps u a
/-! ## Cleared-integer certificates (kernel `decide` targets) -/
/-- ℕ-valued adversarial trio minimum. -/
def liftMinN (u : ℕ → ℕ) (c : ℕ) : ℕ := min (u c) (min (u (c + 9)) (u (c + 18)))
/-- Cleared windowed sum: the (T3R) right side at `q = qn/qd`, all
denominators cleared, powers factored through `qn^64`/`qd^64` (kernel
economy).  The term at position `p` is
`(qd^64)^p (qn^64)^(39-p) · minlift`. -/
def winSumN (qn qd : ℕ) (eps : ℤ) (u : ℕ → ℕ) (a : ℕ) : ℕ :=
  ∑ p ∈ Finset.range 40,
    if liveClass eps (rayClass p a) then
      (qd ^ 64) ^ p * (qn ^ 64) ^ (39 - p) * liftMinN u (child9 eps (rayClass p a))
    else 0
/-- Cleared σ-selected windowed sum (min replaced by the selected
lift, the max-ratio ceiling shape). -/
def winSelN (qn qd : ℕ) (eps : ℤ) (v : ℕ → ℕ) (σ : ℕ → ℕ) (a : ℕ) : ℕ :=
  ∑ p ∈ Finset.range 40,
    if liveClass eps (rayClass p a) then
      (qd ^ 64) ^ p * (qn ^ 64) ^ (39 - p) * v (σ (rayClass p a))
    else 0
/-- Max entry of a certificate vector over U27 (the TAIL's `v_max`). -/
def vmaxN (v : ℕ → ℕ) : ℕ := U27.sup v
/-- Cleared feasibility certificate, `G = 27` booking: multiplying the
(T3R) row at `q = qn/qd` through by `qn^2523` (`2523 = 64·39 + 27`). -/
abbrev FeasCert27 (qn qd : ℕ) (eps : ℤ) (u : ℕ → ℕ) : Prop :=
  ∀ a ∈ U27, 0 < u a ∧ u a * qn ^ 2523 ≤ qd ^ 27 * winSumN qn qd eps u a
/-- Cleared feasibility certificate, `G = -37` booking: multiplying
the (T3R) row through by `qn^2459 · qd^37` (`2459 = 64·39 - 37`). -/
abbrev FeasCertM37 (qn qd : ℕ) (eps : ℤ) (u : ℕ → ℕ) : Prop :=
  ∀ a ∈ U27, 0 < u a ∧ u a * (qn ^ 2459 * qd ^ 37) ≤ winSumN qn qd eps u a
/-- Valid lift selection: at every live class the selected lift is a
unit class belonging to the child's lift trio. -/
abbrev SelValid (eps : ℤ) (σ : ℕ → ℕ) : Prop :=
  ∀ b ∈ Finset.range 27, liveClass eps b →
    σ b ∈ U27 ∧ (σ b = child9 eps b ∨ σ b = child9 eps b + 9 ∨
      σ b = child9 eps b + 18)
/-- Cleared infeasibility certificate, `G = 27`: the
`M_σ v + TAIL ≤ v` row at `q = qn/qd`, multiplied through by
`(qn^64 - qd^64) · qn^2523`; the exact geometric TAIL clears to
`qd^2587 · v_max` (`2587 = 64·40 + 27`) and supplies strictness. -/
abbrev CeilCert27 (qn qd : ℕ) (eps : ℤ) (v : ℕ → ℕ) (σ : ℕ → ℕ) : Prop :=
  ∀ a ∈ U27, 0 < v a ∧
    (qn ^ 64 - qd ^ 64) * (qd ^ 27 * winSelN qn qd eps v σ a) +
        qd ^ 2587 * vmaxN v ≤
      (qn ^ 64 - qd ^ 64) * (qn ^ 2523 * v a)
/-! ## The format-stable adversary lift selection -/
/-- The format-stable adversary lift selection,
gauge +1: 2→19, 8→23, 11→25, 17→11, 20→4, 26→8. -/
def selPos : ℕ → ℕ := fun b => [0, 0, 19, 0, 0, 0, 0, 0, 23, 0, 0, 25, 0, 0, 0, 0, 0, 11, 0, 0, 4, 0, 0, 0, 0, 0, 8].getD b 0
/-- The mirror selection, gauge -1: 1→19, 7→23, 10→16, 16→2, 19→4,
25→8. -/
def selNeg : ℕ → ℕ := fun b => [0, 19, 0, 0, 0, 0, 0, 23, 0, 0, 16, 0, 0, 0, 0, 0, 2, 0, 0, 4, 0, 0, 0, 0, 0, 8, 0].getD b 0
/-- `selPos` is a valid lift selection at gauge +1 (kernel-checked). -/
theorem selPos_valid : SelValid 1 selPos := by decide
/-- The mirror selection is valid at gauge -1 (kernel-checked). -/
theorem selNeg_valid : SelValid (-1) selNeg := by decide
/-! ## Cast bridges: cleared-integer certificates ↔ the ℚ operator -/
private lemma liftMin_cast (u : ℕ → ℕ) (c : ℕ) :
    liftMin (fun x => (u x : ℚ)) c = (liftMinN u c : ℚ) := by
  unfold liftMin liftMinN
  push_cast [Nat.cast_min]
  rfl
private lemma winWt_27_eq_natpow (q : ℚ) (p : ℕ) :
    winWt q 27 p = (1 / q) ^ (64 * p + 27) := by
  unfold winWt
  rw [show (64 * (p : ℤ) + 27) = ((64 * p + 27 : ℕ) : ℤ) by push_cast; ring,
    zpow_natCast]
lemma winWt_nonneg {q : ℚ} (hq : 0 < q) (G : ℤ) (p : ℕ) :
    0 ≤ winWt q G p := by
  unfold winWt
  have h1 : (0 : ℚ) < 1 / q := by positivity
  positivity
/-- Weight-times-clearing identity, `G = 27` booking. -/
private lemma winWt_27_mul (qn qd : ℕ) (hqn : 0 < qn) (hqd : 0 < qd)
    {p : ℕ} (hp : p ≤ 39) :
    winWt ((qn : ℚ) / qd) 27 p * (qn : ℚ) ^ 2523 =
      ((qd : ℚ) ^ 64) ^ p * ((qn : ℚ) ^ 64) ^ (39 - p) * (qd : ℚ) ^ 27 := by
  have hqn0 : ((qn : ℚ)) ≠ 0 := by positivity
  have hqd0 : ((qd : ℚ)) ≠ 0 := by positivity
  rw [winWt_27_eq_natpow, one_div_div, div_pow]
  rw [show ((qn : ℚ) ^ 64) ^ (39 - p) = (qn : ℚ) ^ 2523 / ((qn : ℚ) ^ 64) ^ p /
      (qn : ℚ) ^ 27 by
    rw [eq_div_iff (by positivity), eq_div_iff (by positivity), ← pow_mul,
      ← pow_mul, ← pow_add, ← pow_add]
    congr 1
    omega]
  rw [show ((qd : ℚ) ^ 64) ^ p = (qd : ℚ) ^ (64 * p) by rw [← pow_mul]]
  field_simp
  ring
/-- Weight-times-clearing identity, `G = -37` booking. -/
private lemma winWt_M37_mul (qn qd : ℕ) (hqn : 0 < qn) (hqd : 0 < qd)
    {p : ℕ} (hp : p ≤ 39) :
    winWt ((qn : ℚ) / qd) (-37) p * ((qn : ℚ) ^ 2459 * (qd : ℚ) ^ 37) =
      ((qd : ℚ) ^ 64) ^ p * ((qn : ℚ) ^ 64) ^ (39 - p) := by
  have hqn0 : ((qn : ℚ)) ≠ 0 := by positivity
  have hqd0 : ((qd : ℚ)) ≠ 0 := by positivity
  have hq0 : (1 / ((qn : ℚ) / qd)) ≠ 0 := by positivity
  unfold winWt
  rw [zpow_add₀ hq0]
  rw [show (64 * (p : ℤ)) = ((64 * p : ℕ) : ℤ) by push_cast; ring, zpow_natCast]
  rw [show ((-37 : ℤ)) = -((37 : ℕ) : ℤ) by norm_num, zpow_neg, zpow_natCast]
  rw [one_div_div, div_pow, div_pow, inv_div]
  rw [show ((qn : ℚ) ^ 64) ^ (39 - p) = (qn : ℚ) ^ 2496 / ((qn : ℚ) ^ 64) ^ p by
    rw [eq_div_iff (by positivity), ← pow_mul, ← pow_mul, ← pow_add]
    congr 1
    omega]
  rw [show ((qd : ℚ) ^ 64) ^ p = (qd : ℚ) ^ (64 * p) by rw [← pow_mul]]
  rw [show ((qn : ℚ)) ^ 2496 = (qn : ℚ) ^ 37 * (qn : ℚ) ^ 2459 by
    rw [← pow_add]]
  field_simp
  ring
/-- Sum-level cast, `G = 27`: the ℚ windowed sum over any ℕ term
picker `F`, multiplied by `qn^2523`, equals the cleared ℕ sum. -/
private lemma winSum_cast_27 (qn qd : ℕ) (hqn : 0 < qn) (hqd : 0 < qd)
    (eps : ℤ) (F : ℕ → ℕ) (a : ℕ) :
    (∑ p ∈ Finset.range 40,
        if liveClass eps (rayClass p a) then
          winWt ((qn : ℚ) / qd) 27 p * (F p : ℚ)
        else 0) * (qn : ℚ) ^ 2523 =
      ((qd ^ 27 * ∑ p ∈ Finset.range 40,
          if liveClass eps (rayClass p a) then
            (qd ^ 64) ^ p * (qn ^ 64) ^ (39 - p) * F p
          else 0 : ℕ) : ℚ) := by
  rw [Nat.cast_mul, Nat.cast_sum, Finset.sum_mul, Finset.mul_sum]
  refine Finset.sum_congr rfl fun p hp => ?_
  rw [Finset.mem_range] at hp
  split_ifs with hlive
  · push_cast
    rw [mul_right_comm, winWt_27_mul qn qd hqn hqd (by omega)]
    ring
  · simp
/-- Sum-level cast, `G = -37`. -/
private lemma winSum_cast_M37 (qn qd : ℕ) (hqn : 0 < qn) (hqd : 0 < qd)
    (eps : ℤ) (F : ℕ → ℕ) (a : ℕ) :
    (∑ p ∈ Finset.range 40,
        if liveClass eps (rayClass p a) then
          winWt ((qn : ℚ) / qd) (-37) p * (F p : ℚ)
        else 0) * ((qn : ℚ) ^ 2459 * (qd : ℚ) ^ 37) =
      ((∑ p ∈ Finset.range 40,
          if liveClass eps (rayClass p a) then
            (qd ^ 64) ^ p * (qn ^ 64) ^ (39 - p) * F p
          else 0 : ℕ) : ℚ) := by
  rw [Nat.cast_sum, Finset.sum_mul]
  refine Finset.sum_congr rfl fun p hp => ?_
  rw [Finset.mem_range] at hp
  split_ifs with hlive
  · push_cast
    rw [mul_right_comm, winWt_M37_mul qn qd hqn hqd (by omega)]
  · simp
/-! ## Feasibility bridges (certificate ⇒ (T3R) feasible) -/
/-- FLOOR bridge, `G = 27`: a cleared feasibility certificate at
`qn/qd` witnesses (T3R) feasibility -- the certificate vector itself,
read over ℚ. -/
theorem t3rFeasible_of_feasCert27 {qn qd : ℕ} {eps : ℤ} {u : ℕ → ℕ}
    (hqn : 0 < qn) (hqd : 0 < qd) (cert : FeasCert27 qn qd eps u) :
    T3RFeasible 27 ((qn : ℚ) / qd) eps := by
  refine ⟨fun x => (u x : ℚ),
    fun a ha => by show (0 : ℚ) < (u a : ℚ); exact_mod_cast (cert a ha).1,
    fun a ha => ?_⟩
  have h2523 : (0 : ℚ) < (qn : ℚ) ^ 2523 := by positivity
  refine le_of_mul_le_mul_right ?_ h2523
  have hcast : winTransfer 27 ((qn : ℚ) / qd) eps (fun x => (u x : ℚ)) a *
      (qn : ℚ) ^ 2523 = ((qd ^ 27 * winSumN qn qd eps u a : ℕ) : ℚ) := by
    unfold winTransfer
    simp only [liftMin_cast]
    exact winSum_cast_27 qn qd hqn hqd eps
      (fun p => liftMinN u (child9 eps (rayClass p a))) a
  rw [hcast]
  show (u a : ℚ) * (qn : ℚ) ^ 2523 ≤ _
  exact_mod_cast (cert a ha).2
/-- FLOOR bridge, `G = -37`. -/
theorem t3rFeasible_of_feasCertM37 {qn qd : ℕ} {eps : ℤ} {u : ℕ → ℕ}
    (hqn : 0 < qn) (hqd : 0 < qd) (cert : FeasCertM37 qn qd eps u) :
    T3RFeasible (-37) ((qn : ℚ) / qd) eps := by
  refine ⟨fun x => (u x : ℚ),
    fun a ha => by show (0 : ℚ) < (u a : ℚ); exact_mod_cast (cert a ha).1,
    fun a ha => ?_⟩
  have hmul : (0 : ℚ) < (qn : ℚ) ^ 2459 * (qd : ℚ) ^ 37 := by positivity
  refine le_of_mul_le_mul_right ?_ hmul
  have hcast : winTransfer (-37) ((qn : ℚ) / qd) eps (fun x => (u x : ℚ)) a *
      ((qn : ℚ) ^ 2459 * (qd : ℚ) ^ 37) =
      ((winSumN qn qd eps u a : ℕ) : ℚ) := by
    unfold winTransfer
    simp only [liftMin_cast]
    exact winSum_cast_M37 qn qd hqn hqd eps
      (fun p => liftMinN u (child9 eps (rayClass p a))) a
  rw [hcast]
  show (u a : ℚ) * ((qn : ℚ) ^ 2459 * (qd : ℚ) ^ 37) ≤ _
  exact_mod_cast (cert a ha).2
/-! ## Monotone transfer (`G = 27` only: every exponent positive) -/
/-- The lift trio of a live class consists of unit classes. -/
private lemma child9_trio_mem {eps : ℤ} {b : ℕ} (hb : liveClass eps b) :
    child9 eps b ∈ U27 ∧ child9 eps b + 9 ∈ U27 ∧ child9 eps b + 18 ∈ U27 := by
  obtain ⟨-, h3, h9⟩ := hb
  set x : ℤ := 2 * (b : ℤ) - eps with hx
  obtain ⟨t, ht⟩ : (3 : ℤ) ∣ x := by omega
  have hmod : x % 9 = 3 * (t % 3) := by omega
  have ht3 : ¬ (3 : ℤ) ∣ t := by
    intro hdvd
    obtain ⟨s, hs⟩ := hdvd
    omega
  have hdiv : x / 3 = t := by omega
  have hnonneg : 0 ≤ t % 9 := Int.emod_nonneg t (by norm_num)
  have hlt : t % 9 < 9 := Int.emod_lt_of_pos t (by norm_num)
  have hc : (child9 eps b : ℤ) = t % 9 := by
    unfold child9
    rw [← hx, hdiv, Int.toNat_of_nonneg hnonneg]
  have hc9 : child9 eps b < 9 := by omega
  have hcnd : ¬ (3 : ℤ) ∣ (child9 eps b : ℤ) := by
    rw [hc]
    omega
  have hcnd' : ¬ 3 ∣ child9 eps b := by
    intro hdvd
    exact hcnd (by exact_mod_cast hdvd)
  refine ⟨?_, ?_, ?_⟩ <;>
    · simp only [U27, Finset.mem_filter, Finset.mem_range]
      constructor
      · omega
      · intro hdvd
        exact hcnd' (by omega)
/-- The adversarial min never exceeds a trio member. -/
lemma liftMin_le_of_trio {u : ℕ → ℚ} {c t : ℕ}
    (ht : t = c ∨ t = c + 9 ∨ t = c + 18) : liftMin u c ≤ u t := by
  unfold liftMin
  rcases ht with rfl | rfl | rfl
  · exact min_le_left _ _
  · exact (min_le_right _ _).trans (min_le_left _ _)
  · exact (min_le_right _ _).trans (min_le_right _ _)
/-- For the `G = 27` booking every exponent `64p + 27` is positive, so
the operator is monotone DECREASING in `q` and feasibility transfers
DOWNWARD: feasible at `q` implies feasible at any `1 < q' ≤ q`.
(For `G = -37` the `p = 0` weight is `q^{+37}`, increasing in `q` --
this lemma is exactly what the C1 = 0 booking does NOT have; closing
that gap is the theorem of claim L175.) -/
theorem t3rFeasible_mono_27 {q q' : ℚ} (hq' : 0 < q') (hqq : q' ≤ q) {eps : ℤ}
    (h : T3RFeasible 27 q eps) : T3RFeasible 27 q' eps := by
  obtain ⟨u, hpos, hle⟩ := h
  have hq : 0 < q := lt_of_lt_of_le hq' hqq
  refine ⟨u, hpos, fun a ha => (hle a ha).trans ?_⟩
  unfold winTransfer
  refine Finset.sum_le_sum fun p hp => ?_
  split_ifs with hlive
  · have htrio := child9_trio_mem hlive
    have hm : 0 ≤ liftMin u (child9 eps (rayClass p a)) := by
      have h1 := hpos _ htrio.1
      have h2 := hpos _ htrio.2.1
      have h3 := hpos _ htrio.2.2
      unfold liftMin
      exact le_min h1.le (le_min h2.le h3.le)
    refine mul_le_mul_of_nonneg_right ?_ hm
    rw [winWt_27_eq_natpow, winWt_27_eq_natpow]
    exact pow_le_pow_left₀ (by positivity)
      (one_div_le_one_div_of_le hq' hqq) _
  · exact le_refl 0
/-! ## Ceiling bridge (selection + max-ratio) -/
lemma rayClass_mem_range (p a : ℕ) : rayClass p a ∈ Finset.range 27 :=
  Finset.mem_range.mpr (Nat.mod_lt _ (by norm_num))
/-- CEILING bridge, `G = 27` (with the certified upward transfer): a
cleared infeasibility certificate at `qn/qd` forbids (T3R)
feasibility at EVERY `q ≥ qn/qd`.  Max-ratio argument: at the unit
`A` maximizing `u/v`, the transfer row for `u` is dominated by the
σ-selected row for `v` scaled by the ratio, and the certificate's
strict drop (TAIL > 0) closes the loop. -/
theorem not_t3rFeasible_of_ceilCert27 {qn qd : ℕ} {eps : ℤ} {v σ : ℕ → ℕ}
    (hqd : 0 < qd) (hdn : qd < qn) (hsel : SelValid eps σ)
    (cert : CeilCert27 qn qd eps v σ) :
    ∀ q : ℚ, (qn : ℚ) / qd ≤ q → ¬ T3RFeasible 27 q eps := by
  intro q hq hfeas
  have hqn : 0 < qn := hqd.trans hdn
  have hqnQ : (0 : ℚ) < (qn : ℚ) := by exact_mod_cast hqn
  have hqdQ : (0 : ℚ) < (qd : ℚ) := by exact_mod_cast hqd
  have hqhi : (0 : ℚ) < (qn : ℚ) / qd := by positivity
  obtain ⟨u, hpos, hle⟩ := t3rFeasible_mono_27 hqhi hq hfeas
  have hU : U27.Nonempty := ⟨1, by decide⟩
  obtain ⟨A, hA, hmax⟩ := U27.exists_max_image (fun a => u a / (v a : ℚ)) hU
  have hvpos : ∀ b ∈ U27, (0 : ℚ) < (v b : ℚ) := fun b hb => by
    exact_mod_cast (cert b hb).1
  have hkey : ∀ b ∈ U27, u b * (v A : ℚ) ≤ u A * (v b : ℚ) := by
    intro b hb
    have h1 := hmax b hb
    rw [div_le_div_iff₀ (hvpos b hb) (hvpos A hA)] at h1
    linarith
  -- the strict cleared row at A
  have hstrictN : qd ^ 27 * winSelN qn qd eps v σ A < qn ^ 2523 * v A := by
    have hc := (cert A hA).2
    have hvmax : 0 < vmaxN v :=
      lt_of_lt_of_le (cert A hA).1 (Finset.le_sup hA)
    have htail : 0 < qd ^ 2587 * vmaxN v := by positivity
    have hD : 0 < qn ^ 64 - qd ^ 64 := by
      have := Nat.pow_lt_pow_left hdn (n := 64) (by norm_num)
      omega
    have h1 : (qn ^ 64 - qd ^ 64) * (qd ^ 27 * winSelN qn qd eps v σ A) <
        (qn ^ 64 - qd ^ 64) * (qn ^ 2523 * v A) := by omega
    exact Nat.lt_of_mul_lt_mul_left h1
  have hstrictQ : ((qd ^ 27 * winSelN qn qd eps v σ A : ℕ) : ℚ) <
      (qn : ℚ) ^ 2523 * (v A : ℚ) := by
    exact_mod_cast hstrictN
  -- transfer row at A dominated by the σ-selected row
  have hsel_le : winTransfer 27 ((qn : ℚ) / qd) eps u A ≤
      ∑ p ∈ Finset.range 40,
        if liveClass eps (rayClass p A) then
          winWt ((qn : ℚ) / qd) 27 p * u (σ (rayClass p A))
        else 0 := by
    unfold winTransfer
    refine Finset.sum_le_sum fun p hp => ?_
    split_ifs with hlive
    · exact mul_le_mul_of_nonneg_left
        (liftMin_le_of_trio (hsel _ (rayClass_mem_range p A) hlive).2)
        (winWt_nonneg hqhi 27 p)
    · exact le_refl 0
  -- ratio step: selected u-row · v A  ≤  u A · selected v-row
  have hratio : (∑ p ∈ Finset.range 40,
        if liveClass eps (rayClass p A) then
          winWt ((qn : ℚ) / qd) 27 p * u (σ (rayClass p A))
        else 0) * (v A : ℚ) ≤
      u A * ∑ p ∈ Finset.range 40,
        if liveClass eps (rayClass p A) then
          winWt ((qn : ℚ) / qd) 27 p * (v (σ (rayClass p A)) : ℚ)
        else 0 := by
    rw [Finset.sum_mul, Finset.mul_sum]
    refine Finset.sum_le_sum fun p hp => ?_
    split_ifs with hlive
    · have hmem := hsel _ (rayClass_mem_range p A) hlive
      have h1 := hkey _ hmem.1
      have hwt := winWt_nonneg hqhi 27 p
      calc winWt ((qn : ℚ) / qd) 27 p * u (σ (rayClass p A)) * (v A : ℚ)
          = winWt ((qn : ℚ) / qd) 27 p *
              (u (σ (rayClass p A)) * (v A : ℚ)) := by ring
        _ ≤ winWt ((qn : ℚ) / qd) 27 p *
              (u A * (v (σ (rayClass p A)) : ℚ)) :=
            mul_le_mul_of_nonneg_left h1 hwt
        _ = u A * (winWt ((qn : ℚ) / qd) 27 p *
              (v (σ (rayClass p A)) : ℚ)) := by ring
    · simp
  -- assemble the contradiction
  have huA : 0 < u A := hpos A hA
  have hvA : (0 : ℚ) < (v A : ℚ) := hvpos A hA
  have h2523 : (0 : ℚ) < (qn : ℚ) ^ 2523 := by positivity
  have hcastSel : (∑ p ∈ Finset.range 40,
        if liveClass eps (rayClass p A) then
          winWt ((qn : ℚ) / qd) 27 p * (v (σ (rayClass p A)) : ℚ)
        else 0) * (qn : ℚ) ^ 2523 =
      ((qd ^ 27 * winSelN qn qd eps v σ A : ℕ) : ℚ) :=
    winSum_cast_27 qn qd hqn hqd eps (fun p => v (σ (rayClass p A))) A
  have hchain : u A * (v A : ℚ) * (qn : ℚ) ^ 2523 <
      u A * ((qn : ℚ) ^ 2523 * (v A : ℚ)) := by
    calc u A * (v A : ℚ) * (qn : ℚ) ^ 2523
        ≤ (∑ p ∈ Finset.range 40,
            if liveClass eps (rayClass p A) then
              winWt ((qn : ℚ) / qd) 27 p * u (σ (rayClass p A))
            else 0) * (v A : ℚ) * (qn : ℚ) ^ 2523 := by
          refine mul_le_mul_of_nonneg_right
            (mul_le_mul_of_nonneg_right ((hle A hA).trans hsel_le) hvA.le)
            h2523.le
      _ ≤ u A * (∑ p ∈ Finset.range 40,
            if liveClass eps (rayClass p A) then
              winWt ((qn : ℚ) / qd) 27 p * (v (σ (rayClass p A)) : ℚ)
            else 0) * (qn : ℚ) ^ 2523 :=
          mul_le_mul_of_nonneg_right hratio h2523.le
      _ = u A * ((∑ p ∈ Finset.range 40,
            if liveClass eps (rayClass p A) then
              winWt ((qn : ℚ) / qd) 27 p * (v (σ (rayClass p A)) : ℚ)
            else 0) * (qn : ℚ) ^ 2523) := by ring
      _ = u A * ((qd ^ 27 * winSelN qn qd eps v σ A : ℕ) : ℚ) := by
          rw [hcastSel]
      _ < u A * ((qn : ℚ) ^ 2523 * (v A : ℚ)) :=
          mul_lt_mul_of_pos_left hstrictQ huA
  have heq : u A * (v A : ℚ) * (qn : ℚ) ^ 2523 =
      u A * ((qn : ℚ) ^ 2523 * (v A : ℚ)) := by ring
  rw [heq] at hchain
  exact lt_irrefl _ hchain
/-! ## logb bracket helpers (integer power check → exponent digit) -/
lemma logb_ge_of_pow {an ad M N : ℕ} (han : 0 < an) (had : 0 < ad)
    (hN : 0 < N) (h : 2 ^ M * ad ^ N ≤ an ^ N) :
    (M : ℝ) / N ≤ Real.logb 2 ((an : ℝ) / ad) := by
  have had0 : (0 : ℝ) < (ad : ℝ) := by exact_mod_cast had
  have han0 : (0 : ℝ) < (an : ℝ) := by exact_mod_cast han
  have hpow : (2 : ℝ) ^ M ≤ ((an : ℝ) / ad) ^ N := by
    rw [div_pow, le_div_iff₀ (by positivity)]
    exact_mod_cast h
  have h1 : Real.logb 2 ((2 : ℝ) ^ M) ≤ Real.logb 2 (((an : ℝ) / ad) ^ N) :=
    Real.logb_le_logb_of_le one_lt_two (by positivity) hpow
  rw [Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one one_lt_two] at h1
  have hN0 : (0 : ℝ) < (N : ℝ) := by exact_mod_cast hN
  rw [div_le_iff₀ hN0]
  nlinarith [h1]
lemma logb_gt_of_pow {an ad M N : ℕ} (han : 0 < an) (had : 0 < ad)
    (hN : 0 < N) (h : 2 ^ M * ad ^ N < an ^ N) :
    (M : ℝ) / N < Real.logb 2 ((an : ℝ) / ad) := by
  have had0 : (0 : ℝ) < (ad : ℝ) := by exact_mod_cast had
  have han0 : (0 : ℝ) < (an : ℝ) := by exact_mod_cast han
  have hpow : (2 : ℝ) ^ M < ((an : ℝ) / ad) ^ N := by
    rw [div_pow, lt_div_iff₀ (by positivity)]
    exact_mod_cast h
  have h1 : Real.logb 2 ((2 : ℝ) ^ M) < Real.logb 2 (((an : ℝ) / ad) ^ N) :=
    Real.logb_lt_logb one_lt_two (by positivity) hpow
  rw [Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one one_lt_two] at h1
  have hN0 : (0 : ℝ) < (N : ℝ) := by exact_mod_cast hN
  rw [div_lt_iff₀ hN0]
  nlinarith [h1]
lemma logb_lt_of_pow {an ad M N : ℕ} (han : 0 < an) (had : 0 < ad)
    (hN : 0 < N) (h : an ^ N < 2 ^ M * ad ^ N) :
    Real.logb 2 ((an : ℝ) / ad) < (M : ℝ) / N := by
  have had0 : (0 : ℝ) < (ad : ℝ) := by exact_mod_cast had
  have han0 : (0 : ℝ) < (an : ℝ) := by exact_mod_cast han
  have hpow : ((an : ℝ) / ad) ^ N < (2 : ℝ) ^ M := by
    rw [div_pow, div_lt_iff₀ (by positivity)]
    exact_mod_cast h
  have h1 : Real.logb 2 (((an : ℝ) / ad) ^ N) < Real.logb 2 ((2 : ℝ) ^ M) :=
    Real.logb_lt_logb one_lt_two (by positivity) hpow
  rw [Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one one_lt_two] at h1
  have hN0 : (0 : ℝ) < (N : ℝ) := by exact_mod_cast hN
  rw [lt_div_iff₀ hN0]
  nlinarith [h1]
lemma logb_le_of_pow {an ad M N : ℕ} (han : 0 < an) (had : 0 < ad)
    (hN : 0 < N) (h : an ^ N ≤ 2 ^ M * ad ^ N) :
    Real.logb 2 ((an : ℝ) / ad) ≤ (M : ℝ) / N := by
  have had0 : (0 : ℝ) < (ad : ℝ) := by exact_mod_cast had
  have han0 : (0 : ℝ) < (an : ℝ) := by exact_mod_cast han
  have hpow : ((an : ℝ) / ad) ^ N ≤ (2 : ℝ) ^ M := by
    rw [div_pow, div_le_iff₀ (by positivity)]
    exact_mod_cast h
  have h1 : Real.logb 2 (((an : ℝ) / ad) ^ N) ≤ Real.logb 2 ((2 : ℝ) ^ M) :=
    Real.logb_le_logb_of_le one_lt_two (by positivity) hpow
  rw [Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one one_lt_two] at h1
  have hN0 : (0 : ℝ) < (N : ℝ) := by exact_mod_cast hN
  rw [le_div_iff₀ hN0]
  nlinarith [h1]
/-! ## Format values as suprema over the feasible rate sets -/
/-- The set of feasible rates (as reals) at booking `G`, gauge `eps`. -/
def feasSet (G : ℤ) (eps : ℤ) : Set ℝ :=
  {x : ℝ | ∃ q : ℚ, x = (q : ℝ) ∧ 1 < q ∧ T3RFeasible G q eps}
/-- The windowed format value `gamma_w = 64 · log2(sup feasible q)`
(C1-on booking). -/
noncomputable def gammaW (eps : ℤ) : ℝ := 64 * Real.logb 2 (sSup (feasSet 27 eps))
/-- The C1 = 0 control value `gamma(C1=0) = 64 · log2(sup feasible q)`
(`G = -37` booking). -/
noncomputable def gammaZ (eps : ℤ) : ℝ :=
  64 * Real.logb 2 (sSup (feasSet (-37) eps))

end Collatz
