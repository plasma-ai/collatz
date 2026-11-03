/-
Collatz/SpinePotential/L609_LifetimeOccupancyDensity/Lifetime.lean --
claim L609, N24.1: the lifetime occupation.

Below `n_(k+1)` the classes under `4078` hold at most `n_4078 - 1` lifetime
values (injectivity), and the classes `4078 ≤ j ≤ k` at most
`sum_j s_j (199/200)^j ≤ (398/197)(597/400)^k` visits (N24); the exponent
pair `(200/199)^80 < 3/2 < (200/199)^81` places `eta = log_r(200/199)`
strictly between `1/81` and `1/80`; for `V ≥ 1` with `n_K ≤ V < n_(K+1)`,
`(597/400)^K ≤ (597/400) V^(1-eta)` since `r^(1-eta) = 597/400` and
`V ≥ r^(K-1)`. The pushed factors are the same induction at their bases.
-/
import Collatz.SpinePotential.L609_LifetimeOccupancyDensity.Bootstrap

namespace Collatz.L609

open Filter

/-! ### The occupation count -/

/-- **N24.1's count.** A divergent positive orbit spends at most
`n_4078 + (796/197)(597/400)^k` times below any `M ≤ n_(k+1)`. -/
theorem occupation_le {n : ℕ} (hn : 1 ≤ n) (hdiv : L529.DivergentOrbit n) {M : ℕ} (k : ℕ)
    (hM : M ≤ afsClassStart (k + 1)) :
    {t : ℕ | collatzT^[t] n < M}.encard ≠ ⊤ ∧
      ({t : ℕ | collatzT^[t] n < M}.encard.toNat : ℝ) ≤
        afsClassStart 4078 + 796 / 197 * (597 / 400 : ℝ) ^ k := by
  have hV : ∀ j ∈ Finset.Icc 4078 k, VisitBound n (199 / 200) j :=
    fun j hj => bootstrap_holds.2.2 n hn hdiv j (Finset.mem_Icc.1 hj).1
  obtain ⟨hfin, hle⟩ := times_lt_count hn hdiv (a := 4078) (by norm_num) hM
    (fun j hj => (hV j hj).1)
  refine ⟨hfin, ?_⟩
  have hc := tier_induction_le (n := n) (lam := 199 / 200) (by norm_num) (by norm_num)
    (a := 4078) (b := k) (by norm_num) hV
  have e : (2 : ℝ) / 3 * ((3 / 2 * (199 / 200)) / (3 / 2 * (199 / 200) - 1) *
      (3 / 2 * (199 / 200)) ^ k) = 398 / 197 * (597 / 400) ^ k := by
    rw [show (3 / 2 * (199 / 200) : ℝ) = 597 / 400 by norm_num]
    ring
  have hq : (0 : ℝ) ≤ (597 / 400 : ℝ) ^ k := by positivity
  linarith

/-! ### The sparsity exponent -/

/-- `3/2 < (200/199)^81`, in logarithms. -/
theorem log_three_halves_lt : Real.log (3 / 2) < 81 * Real.log (200 / 199) := by
  have h := Real.log_pow (200 / 199 : ℝ) 81
  push_cast at h
  rw [← h]
  exact Real.log_lt_log (by norm_num) (by norm_num)

/-- `(200/199)^80 < 3/2`, in logarithms. -/
private theorem log_lt_three_halves : 80 * Real.log (200 / 199) < Real.log (3 / 2) := by
  have h := Real.log_pow (200 / 199 : ℝ) 80
  push_cast at h
  rw [← h]
  exact Real.log_lt_log (by positivity) (by norm_num)

/-- `log lambda = -log(1/lambda)`. -/
theorem log_lam_eq : Real.log (199 / 200) = -Real.log (200 / 199) := by
  rw [← Real.log_inv]
  norm_num

/-- `eta = log(200/199)/log(3/2)`. -/
private theorem sparsityExponent_eq :
    sparsityExponent (199 / 200) = Real.log (200 / 199) / Real.log (3 / 2) := by
  rw [sparsityExponent, Real.logb]
  norm_num

/-- `1/81 < eta < 1/80`: 81 is the least admissible exponent. -/
theorem sparsityExponent_bounds :
    1 / 81 < sparsityExponent (199 / 200) ∧ sparsityExponent (199 / 200) < 1 / 80 := by
  have hl : 0 < Real.log (3 / 2 : ℝ) := Real.log_pos (by norm_num)
  rw [sparsityExponent_eq, lt_div_iff₀ hl, div_lt_iff₀ hl]
  constructor <;> linarith [log_three_halves_lt, log_lt_three_halves]

/-- `r^(1-eta) = r lambda = 597/400`. -/
private theorem rpow_one_sub_sparsityExponent :
    ((3 : ℝ) / 2) ^ (1 - sparsityExponent (199 / 200)) = 597 / 400 := by
  rw [Real.rpow_sub (by norm_num), Real.rpow_one, sparsityExponent,
    Real.rpow_logb (by norm_num) (by norm_num) (by norm_num)]
  norm_num

/-- `lambda^k ≤ r^(-k/81)`. -/
private theorem lam_pow_le (k : ℕ) :
    (199 / 200 : ℝ) ^ k ≤ Real.rpow (3 / 2) (-(k : ℝ) / 81) := by
  show (199 / 200 : ℝ) ^ k ≤ (3 / 2 : ℝ) ^ (-(k : ℝ) / 81)
  rw [Real.rpow_def_of_pos (by norm_num),
    ← Real.exp_log (show (0 : ℝ) < (199 / 200) ^ k by positivity), Real.log_pow,
    Real.exp_le_exp, log_lam_eq]
  have hk : (0 : ℝ) ≤ k := Nat.cast_nonneg k
  nlinarith [mul_le_mul_of_nonneg_left log_three_halves_lt.le hk]

/-! ### The sublinear occupation -/

/-- The sublinear occupation: `#{t : x_t < V} ≤ n_4078 + C V^(1-eta)`. -/
theorem occupation_sublinear {n : ℕ} (hn : 1 ≤ n) (hdiv : L529.DivergentOrbit n) {V : ℕ}
    (hV : 1 ≤ V) :
    {t : ℕ | collatzT^[t] n < V}.encard ≠ ⊤ ∧
      ({t : ℕ | collatzT^[t] n < V}.encard.toNat : ℝ) ≤
        afsClassStart 4078 +
          796 / 197 * (597 / 400) * (V : ℝ) ^ (1 - sparsityExponent (199 / 200)) := by
  have hK1 : 1 ≤ afsLen V := L607.one_le_afsLen hV
  obtain ⟨hfin, hle⟩ :=
    occupation_le hn hdiv (afsLen V) (L607.lt_afsClassStart_afsLen_succ V).le
  refine ⟨hfin, hle.trans ?_⟩
  have hη0 : 0 ≤ 1 - sparsityExponent (199 / 200) := by
    linarith [sparsityExponent_bounds.2]
  have hVK : ((3 : ℝ) / 2) ^ (afsLen V - 1) ≤ V :=
    (L607.afsClassStart_bounds hK1).1.trans (by exact_mod_cast L607.afsClassStart_afsLen_le V)
  have h1 : (((3 : ℝ) / 2) ^ (afsLen V - 1)) ^ (1 - sparsityExponent (199 / 200)) ≤
      (V : ℝ) ^ (1 - sparsityExponent (199 / 200)) :=
    Real.rpow_le_rpow (by positivity) hVK hη0
  rw [← Real.rpow_natCast_mul (by norm_num), mul_comm ((afsLen V - 1 : ℕ) : ℝ),
    Real.rpow_mul_natCast (by norm_num), rpow_one_sub_sparsityExponent] at h1
  have h3 : (597 / 400 : ℝ) ^ afsLen V = 597 / 400 * (597 / 400) ^ (afsLen V - 1) := by
    rw [← pow_succ']
    congr 1
    omega
  rw [h3]
  nlinarith

/-! ### N24.1 -/

/-- **N24.1 (lifetime occupation).** The occupation count below `n_(k+1)`, the exponent
pair and `1/81 < eta < 1/80`, the sublinear occupation below `V`, and the pushed factors
`497/500`, `993/1000` at their least bases `4088`, `5209`. -/
theorem lifetimeOccupation_holds : lifetimeOccupation := by
  obtain ⟨-, h497, h497l, h993, h993l, -⟩ := closureFacts_holds
  refine ⟨fun n hn hdiv k => occupation_le hn hdiv k le_rfl, by norm_num, by norm_num,
    lam_pow_le, sparsityExponent_bounds.1, sparsityExponent_bounds.2,
    fun n hn hdiv => ⟨_, fun V hV => occupation_sublinear hn hdiv hV⟩,
    ⟨fun k hk _ => h497 k hk, h497l, h497, fun n hn hdiv k hk => ?_, by norm_num, by norm_num⟩,
    ⟨fun k hk _ => h993 k hk, h993l, h993, fun n hn hdiv k hk => ?_, by norm_num,
      by norm_num⟩⟩
  · have hb := visitBound_of_closure (lam := 497 / 500) (by norm_num) (by norm_num)
      (by norm_num) h497 hn hdiv k hk
    rwa [show ((497 / 500 : ℚ) : ℝ) = 497 / 500 by norm_num] at hb
  · have hb := visitBound_of_closure (lam := 993 / 1000) (by norm_num) (by norm_num)
      (by norm_num) h993 hn hdiv k hk
    rwa [show ((993 / 1000 : ℚ) : ℝ) = 993 / 1000 by norm_num] at hb

end Collatz.L609
