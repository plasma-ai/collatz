/-
Filed L325 clause (e): the self-contained DIV-CLOSE form, as plain-namespace
kernel content.

Filed text:
  "(e) DIV-CLOSE, self-contained form: on the T-clock write, for s_0 < k,
   N = k - s_0, O_k = #odd steps in [s_0, k), and call k W-tame iff
   3^{O_k} <= 2^{N+W}.  If sum_j 1/x_j < infinity on every divergent positive
   T-orbit, then every divergent orbit has, for every fixed W, only finitely
   many W-tame times k (tame values are distinct positive integers below
   x_{s_0} 2^W P_inf).  Contrapositive: a divergent orbit with infinitely many
   W-tame times has sum_j 1/x_j = infinity and non-summable dyadic occupancy
   sum_j V_j/2^j = infinity."

All declarations live in the plain `Collatz` namespace; this module introduces
no claim surface.
-/
import Collatz.G2Divergence.L325_DivcloseEquivalencePackage.DyadicOccupancy
import Collatz.G2Divergence.OddPointFullOrbit
import Collatz.G2Divergence.L581OrbitInstance
import Collatz.Core.ParityVec

namespace Collatz

open scoped BigOperators Topology

/-! ## T-clock renormalization coordinates

The filed clause runs on the T-clock, not the odd-point clock: `O_N` counts
odd steps, and the homogeneous factor is `3^{O_N}/2^N`.  The base point `m`
plays the role of the filed `x_{s_0}`; the shifted statement is recovered at
the end from `T^{s_0}(n)`. -/

/-- The T-clock homogeneous factor `3^{O_N} / 2^N`. -/
noncomputable def tclockR (m N : ℕ) : ℝ :=
  (3 : ℝ) ^ oddSteps m N / (2 : ℝ) ^ N

/-- The T-clock correction product: one factor `1 + 1/(3 x_i)` per ODD step,
and nothing at an even step (where the renormalized value does not move). -/
noncomputable def tclockP (m N : ℕ) : ℝ :=
  ∏ i ∈ Finset.range N,
    (if collatzT^[i] m % 2 = 1 then 1 + 1 / (3 * (collatzT^[i] m : ℝ)) else 1)

@[simp] theorem tclockR_zero (m : ℕ) : tclockR m 0 = 1 := by
  simp [tclockR, oddSteps]

@[simp] theorem tclockP_zero (m : ℕ) : tclockP m 0 = 1 := by
  simp [tclockP]

theorem oddSteps_succ (m N : ℕ) :
    oddSteps m (N + 1) = oddSteps m N + parityVec m N := by
  simp [oddSteps, Finset.sum_range_succ]

/-! ## The odd-step counter enumerates the odd points

The crux: at an odd time `N`, the number of odd steps before `N` is exactly
the index of the odd point sitting at time `N`.  Everything here is read off
the resident enumeration (`oddPointTime_surjective`, `oddPointTime_strictMono`,
`nextOddIndex`). -/

/-- At an odd time the next-odd-index lands exactly on that time. -/
theorem oddPointTime_nextOddIndex_of_odd {m : ℕ} (hm : 1 ≤ m) {N : ℕ}
    (hodd : collatzT^[N] m % 2 = 1) :
    oddPointTime m (nextOddIndex hm N) = N := by
  refine le_antisymm ?_ (le_oddPointTime_nextOddIndex hm N)
  obtain ⟨j, hj⟩ :=
    oddPointTime_surjective hm ⟨N, Nat.odd_iff.mpr hodd⟩
  have hjN : oddPointTime m j = N := congrArg Subtype.val hj
  have hle : nextOddIndex hm N ≤ j :=
    Nat.find_min' (exists_oddPointTime_ge hm N) (le_of_eq hjN.symm)
  calc oddPointTime m (nextOddIndex hm N)
      ≤ oddPointTime m j := (oddPointTime_strictMono hm).monotone hle
    _ = N := hjN

/-- The next-odd-index at time `N` IS the number of odd steps before `N`. -/
theorem nextOddIndex_eq_oddSteps {m : ℕ} (hm : 1 ≤ m) (N : ℕ) :
    nextOddIndex hm N = oddSteps m N := by
  induction N with
  | zero =>
      have h0 : nextOddIndex hm 0 = 0 :=
        Nat.le_zero.mp (Nat.find_min' (exists_oddPointTime_ge hm 0) (Nat.zero_le _))
      simp [h0, oddSteps]
  | succ N ih =>
      by_cases hodd : collatzT^[N] m % 2 = 1
      · have hpar : parityVec m N = 1 := by simp [parityVec, hodd]
        have hat : oddPointTime m (nextOddIndex hm N) = N :=
          oddPointTime_nextOddIndex_of_odd hm hodd
        have hup : N + 1 ≤ oddPointTime m (nextOddIndex hm N + 1) := by
          have hlt : oddPointTime m (nextOddIndex hm N)
              < oddPointTime m (nextOddIndex hm N + 1) :=
            (oddPointTime_strictMono hm) (by omega)
          omega
        have hle : nextOddIndex hm (N + 1) ≤ nextOddIndex hm N + 1 :=
          Nat.find_min' (exists_oddPointTime_ge hm (N + 1)) hup
        have hge : nextOddIndex hm N + 1 ≤ nextOddIndex hm (N + 1) := by
          by_contra hcon
          have hmono : oddPointTime m (nextOddIndex hm (N + 1))
              ≤ oddPointTime m (nextOddIndex hm N) :=
            (oddPointTime_strictMono hm).monotone (by omega)
          have := le_oddPointTime_nextOddIndex hm (N + 1)
          omega
        rw [oddSteps_succ, hpar, ← ih]
        omega
      · have hpar : parityVec m N = 0 := by
          have : collatzT^[N] m % 2 = 0 := by omega
          simp [parityVec, this]
        have hne : oddPointTime m (nextOddIndex hm N) ≠ N := by
          intro hcon
          have hoddN := oddPointTime_is_odd hm (nextOddIndex hm N)
          rw [hcon] at hoddN
          have := Nat.odd_iff.mp hoddN
          omega
        have hup : N + 1 ≤ oddPointTime m (nextOddIndex hm N) := by
          have := le_oddPointTime_nextOddIndex hm N
          omega
        have hle : nextOddIndex hm (N + 1) ≤ nextOddIndex hm N :=
          Nat.find_min' (exists_oddPointTime_ge hm (N + 1)) hup
        have hge : nextOddIndex hm N ≤ nextOddIndex hm (N + 1) :=
          Nat.find_min' (exists_oddPointTime_ge hm N)
            (le_trans (Nat.le_succ N) (le_oddPointTime_nextOddIndex hm (N + 1)))
        rw [oddSteps_succ, hpar, add_zero, ← ih]
        omega

/-- At an odd time, the orbit value IS the odd point at index `O_N`. -/
theorem oddPointNat_oddSteps {m : ℕ} (hm : 1 ≤ m) {N : ℕ}
    (hodd : collatzT^[N] m % 2 = 1) :
    oddPointNat m (oddSteps m N) = collatzT^[N] m := by
  rw [← nextOddIndex_eq_oddSteps hm N, ← oddPointTime_orbit hm,
    oddPointTime_nextOddIndex_of_odd hm hodd]

/-- The T-clock correction product IS the odd-point correction product at the
matching index -- so the filed `P_inf` really does control the T-clock. -/
theorem tclockP_eq_divcloseP {m : ℕ} (hm : 1 ≤ m) (N : ℕ) :
    tclockP m N = divcloseP m (oddSteps m N) := by
  induction N with
  | zero => simp [oddSteps]
  | succ N ih =>
      rw [tclockP, Finset.prod_range_succ, ← tclockP, ih]
      by_cases hodd : collatzT^[N] m % 2 = 1
      · have hpar : parityVec m N = 1 := by simp [parityVec, hodd]
        have hval : oddPointValue m (oddSteps m N) = (collatzT^[N] m : ℝ) := by
          unfold oddPointValue
          rw [oddPointNat_oddSteps hm hodd]
        rw [oddSteps_succ, hpar, divcloseP_succ, hval, if_pos hodd]
      · have hpar : parityVec m N = 0 := by
          have : collatzT^[N] m % 2 = 0 := by omega
          simp [parityVec, this]
        rw [oddSteps_succ, hpar, add_zero, if_neg hodd, mul_one]

/-! ## The T-clock renormalization identity -/

/-- **`x_N = x_0 · (3^{O_N}/2^N) · P^{clock}_N`**, exactly, for every positive
start and every `N`.  This is the sign-site again: at an odd step the affine
`+1` is exactly the factor `1 + 1/(3 x_N)`. -/
theorem tclock_orbit_eq {m : ℕ} (hm : 1 ≤ m) (N : ℕ) :
    ((collatzT^[N] m : ℕ) : ℝ) = (m : ℝ) * tclockR m N * tclockP m N := by
  induction N with
  | zero => simp
  | succ N ih =>
      have hx : 1 ≤ collatzT^[N] m := collatzT_iterate_pos_plain hm N
      have hx0 : (0 : ℝ) < (collatzT^[N] m : ℝ) := by exact_mod_cast hx
      by_cases hodd : collatzT^[N] m % 2 = 1
      · have hpar : parityVec m N = 1 := by simp [parityVec, hodd]
        have hnext : collatzT^[N + 1] m = (3 * collatzT^[N] m + 1) / 2 := by
          rw [Function.iterate_succ_apply', collatzT_of_odd hodd]
        have hcast : ((collatzT^[N + 1] m : ℕ) : ℝ)
            = (3 * (collatzT^[N] m : ℝ) + 1) / 2 := by
          rw [hnext,
            Nat.cast_div (by omega : (2 : ℕ) ∣ 3 * collatzT^[N] m + 1)
              (by norm_num : (2 : ℝ) ≠ 0)]
          push_cast
          ring
        rw [hcast, tclockR, tclockP, Finset.prod_range_succ, ← tclockP,
          oddSteps_succ, hpar, if_pos hodd]
        rw [tclockR] at ih
        have key : (m : ℝ) * ((3 : ℝ) ^ (oddSteps m N + 1) / (2 : ℝ) ^ (N + 1)) *
            (tclockP m N * (1 + 1 / (3 * (collatzT^[N] m : ℝ))))
            = ((m : ℝ) * ((3 : ℝ) ^ oddSteps m N / (2 : ℝ) ^ N) * tclockP m N) *
              ((3 : ℝ) / 2 * (1 + 1 / (3 * (collatzT^[N] m : ℝ)))) := by
          rw [pow_succ, pow_succ]
          ring
        rw [key, ← ih]
        field_simp
      · have hev : collatzT^[N] m % 2 = 0 := by omega
        have hpar : parityVec m N = 0 := by simp [parityVec, hev]
        have hnext : collatzT^[N + 1] m = collatzT^[N] m / 2 := by
          rw [Function.iterate_succ_apply', collatzT_of_even hev]
        have hcast : ((collatzT^[N + 1] m : ℕ) : ℝ) = (collatzT^[N] m : ℝ) / 2 := by
          rw [hnext,
            Nat.cast_div (by omega : (2 : ℕ) ∣ collatzT^[N] m)
              (by norm_num : (2 : ℝ) ≠ 0)]
          norm_num
        rw [hcast, tclockR, tclockP, Finset.prod_range_succ, ← tclockP,
          oddSteps_succ, hpar, add_zero, if_neg hodd, mul_one]
        rw [tclockR] at ih
        rw [ih, pow_succ]
        ring

/-! ## `W`-tame times and the filed value bound -/

/-- Filed: the time `N` steps past the base is `W`-tame iff
`3^{O_N} ≤ 2^{N+W}`. -/
def TClockTame (m W N : ℕ) : Prop :=
  3 ^ oddSteps m N ≤ 2 ^ (N + W)

theorem tclockR_le_of_tame {m W N : ℕ} (htame : TClockTame m W N) :
    tclockR m N ≤ (2 : ℝ) ^ W := by
  have hcast : ((3 : ℝ)) ^ oddSteps m N ≤ (2 : ℝ) ^ (N + W) := by
    exact_mod_cast htame
  rw [tclockR, div_le_iff₀ (by positivity : (0 : ℝ) < (2 : ℝ) ^ N)]
  calc (3 : ℝ) ^ oddSteps m N ≤ (2 : ℝ) ^ (N + W) := hcast
    _ = (2 : ℝ) ^ W * (2 : ℝ) ^ N := by rw [pow_add]; ring

/-- **Filed: "tame values are ... below `x_{s_0} 2^W P_inf`".** -/
theorem tame_value_le {m : ℕ} (hm : 1 ≤ m) {C : ℝ}
    (hC : ∀ p : ℕ, divcloseP m p ≤ C) {W N : ℕ} (htame : TClockTame m W N) :
    ((collatzT^[N] m : ℕ) : ℝ) ≤ (m : ℝ) * 2 ^ W * C := by
  have hmpos : (0 : ℝ) < (m : ℝ) := by exact_mod_cast hm
  have hPpos : 0 < divcloseP m (oddSteps m N) := divcloseP_pos hm _
  rw [tclock_orbit_eq hm N, tclockP_eq_divcloseP hm N]
  calc (m : ℝ) * tclockR m N * divcloseP m (oddSteps m N)
      ≤ (m : ℝ) * 2 ^ W * divcloseP m (oddSteps m N) :=
        mul_le_mul_of_nonneg_right
          (mul_le_mul_of_nonneg_left (tclockR_le_of_tame htame) hmpos.le)
          hPpos.le
    _ ≤ (m : ℝ) * 2 ^ W * C :=
        mul_le_mul_of_nonneg_left (hC (oddSteps m N)) (by positivity)

/-- The filed `P_inf` itself, as the supremum of the increasing partial
products. -/
noncomputable def divclosePInf (m : ℕ) : ℝ := ⨆ p : ℕ, divcloseP m p

theorem divcloseP_le_PInf {m : ℕ} (hfin : divcloseProductFinite m) (p : ℕ) :
    divcloseP m p ≤ divclosePInf m := by
  obtain ⟨C, hC⟩ := hfin
  exact le_ciSup ⟨C, fun _ hx => by rcases hx with ⟨q, rfl⟩; exact hC q⟩ p

/-- The filed bound with the filed constant: a `W`-tame value never exceeds
`x_{s_0} · 2^W · P_inf`. -/
theorem tame_value_le_PInf {m : ℕ} (hm : 1 ≤ m)
    (hfin : divcloseProductFinite m) {W N : ℕ} (htame : TClockTame m W N) :
    ((collatzT^[N] m : ℕ) : ℝ) ≤ (m : ℝ) * 2 ^ W * divclosePInf m :=
  tame_value_le hm (divcloseP_le_PInf hfin) htame

/-! ## Finitely many tame times -/

/-- **Filed clause (e), base-point form**: on a divergent positive orbit whose
correction product is finite, only finitely many times are `W`-tame -- because
the tame values are distinct positive integers below one fixed bound. -/
theorem finite_tame_times_of_productFinite {m : ℕ} (hm : 1 ≤ m)
    (hdiv : TOrbitDiverges m) (hfin : divcloseProductFinite m) (W : ℕ) :
    {N : ℕ | TClockTame m W N}.Finite := by
  obtain ⟨C, hC⟩ := hfin
  have hinj : Function.Injective (fun k : ℕ => collatzT^[k] m) :=
    orbit_injective_of_tendsto_atTop_plain collatzT m hdiv
  set B : ℕ := ⌊(m : ℝ) * 2 ^ W * C⌋₊ with hB
  have hsub : {N : ℕ | TClockTame m W N} ⊆
      (fun k : ℕ => collatzT^[k] m) ⁻¹' (Set.Iic B) := by
    intro N hN
    have hle := tame_value_le hm hC hN
    have : (collatzT^[N] m : ℕ) ≤ B := by
      rw [hB]
      exact Nat.le_floor (by exact_mod_cast hle)
    exact this
  exact Set.Finite.subset
    (Set.Finite.preimage hinj.injOn (Set.finite_Iic B)) hsub

/-- The filed DIV-CLOSE hypothesis: "sum_j 1/x_j < infinity on EVERY divergent
positive T-orbit". -/
def DivCloseReciprocalFloor : Prop :=
  ∀ n : ℕ, 1 ≤ n → TOrbitDiverges n → divcloseOddReciprocalSummable n

/-- A tail of a divergent orbit diverges. -/
theorem TOrbitDiverges_iterate {n : ℕ} (hdiv : TOrbitDiverges n) (s : ℕ) :
    TOrbitDiverges (collatzT^[s] n) := by
  have hcomp : (fun k => collatzT^[k] (collatzT^[s] n))
      = (fun k => collatzT^[k] n) ∘ (fun k => k + s) := by
    funext k
    simp [Function.iterate_add_apply]
  rw [TOrbitDiverges, hcomp]
  exact hdiv.comp (Filter.tendsto_add_atTop_nat s)

/-- **Filed clause (e), the implication, in the filed shape**: under the
DIV-CLOSE floor, every divergent positive orbit has, for every base time `s_0`
and every fixed `W`, only finitely many `W`-tame times `k > s_0`. -/
theorem divclose_finite_tame_times (hfloor : DivCloseReciprocalFloor)
    {n : ℕ} (hn : 1 ≤ n) (hdiv : TOrbitDiverges n) (s₀ W : ℕ) :
    {k : ℕ | s₀ < k ∧ TClockTame (collatzT^[s₀] n) W (k - s₀)}.Finite := by
  have hm : 1 ≤ collatzT^[s₀] n := collatzT_iterate_pos_plain hn s₀
  have hmdiv : TOrbitDiverges (collatzT^[s₀] n) := TOrbitDiverges_iterate hdiv s₀
  have hfin : divcloseProductFinite (collatzT^[s₀] n) :=
    (divclose_odd_reciprocal_iff_product_finite hm).1
      (hfloor _ hm hmdiv)
  have hbase := finite_tame_times_of_productFinite hm hmdiv hfin W
  refine Set.Finite.subset (hbase.image (fun N => N + s₀)) ?_
  intro k hk
  obtain ⟨hlt, htame⟩ := hk
  exact ⟨k - s₀, htame, by show k - s₀ + s₀ = k; omega⟩

/-- **Filed clause (e), the contrapositive**: a divergent positive orbit with
infinitely many `W`-tame times has BOTH a divergent odd-point reciprocal sum
and a non-summable dyadic occupancy. -/
theorem divclose_infinite_tame_forces_divergence {m : ℕ} (hm : 1 ≤ m)
    (hdiv : TOrbitDiverges m) {W : ℕ}
    (hinf : {N : ℕ | TClockTame m W N}.Infinite) :
    ¬ divcloseOddReciprocalSummable m ∧ ¬ divcloseOccupancySummable m := by
  have hkill : divcloseOddReciprocalSummable m → False := by
    intro hsum
    exact hinf (finite_tame_times_of_productFinite hm hdiv
      ((divclose_odd_reciprocal_iff_product_finite hm).1 hsum) W)
  refine ⟨hkill, fun hocc => hkill ?_⟩
  exact (divclose_odd_reciprocal_iff_occupancy hm
    (oddPointNat_injective hm hdiv)).2 hocc

end Collatz
