/-
Odd-point extraction for actual shortcut-T orbits.

Scratch candidate for iteration 70.5.  All declarations are deliberately in
the plain `Collatz` namespace: this is interface vocabulary for the already
landed L393(a)+(b) fragment and the L683 reduction, not a claim surface.
-/
import Collatz.Core
import Collatz.G2Divergence.L393_ExactFactorization.FakeDiv

namespace Collatz

/-! ## Actual-orbit and odd-point coordinates -/

/-- The actual shortcut-`T` orbit of `n` tends to infinity. -/
def TOrbitDiverges (n : ℕ) : Prop :=
  Filter.Tendsto (fun k => collatzT^[k] n) Filter.atTop Filter.atTop

/-- Times at which the actual shortcut-`T` orbit point is odd. -/
def OddTOrbitTime (n : ℕ) :=
  {k : ℕ // Odd (collatzT^[k] n)}

/-- The reciprocal attached to the `k`-th actual shortcut-`T` iterate. -/
noncomputable def tOrbitReciprocal (n k : ℕ) : ℝ :=
  ((collatzT^[k] n : ℕ) : ℝ)⁻¹

/-- The `j`-th odd point: start at the odd part, then iterate Syracuse. -/
def oddPointNat (n j : ℕ) : ℕ :=
  syracuse^[j] (oddPart n)

/-- The exact real coordinate of the `j`-th odd point. -/
noncomputable def oddPointValue (n j : ℕ) : ℝ :=
  (oddPointNat n j : ℝ)

/-- The number of shortcut steps from odd point `j` to odd point `j+1`. -/
def oddPointValuation (n j : ℕ) : ℕ :=
  padicValNat 2 (3 * oddPointNat n j + 1)

/-- The actual shortcut-clock time of odd point `j`. -/
def oddPointTime (n : ℕ) : ℕ → ℕ
  | 0 => padicValNat 2 n
  | j + 1 => oddPointValuation n j + oddPointTime n j

@[simp] theorem oddPointTime_zero (n : ℕ) :
    oddPointTime n 0 = padicValNat 2 n := rfl

@[simp] theorem oddPointTime_succ (n j : ℕ) :
    oddPointTime n (j + 1) =
      oddPointValuation n j + oddPointTime n j := rfl

/-! ## Oddness, positivity, and the exact Syracuse recurrence -/

/-- The odd part of a positive natural is odd. -/
theorem oddPart_odd_of_pos {n : ℕ} (hn : 1 ≤ n) : Odd (oddPart n) := by
  rw [Nat.odd_iff]
  by_contra h
  have h2 : 2 ∣ oddPart n := by omega
  obtain ⟨t, ht⟩ := h2
  have hdvd : 2 ^ (padicValNat 2 n + 1) ∣ n := by
    obtain ⟨c, hc⟩ := (pow_padicValNat_dvd : 2 ^ padicValNat 2 n ∣ n)
    have hc' : oddPart n = c :=
      show n / 2 ^ padicValNat 2 n = c from
        Nat.div_eq_of_eq_mul_right (by positivity) hc
    refine ⟨t, ?_⟩
    calc
      n = 2 ^ padicValNat 2 n * c := hc
      _ = 2 ^ padicValNat 2 n * (2 * t) := by rw [← hc', ht]
      _ = 2 ^ (padicValNat 2 n + 1) * t := by ring
  exact pow_succ_padicValNat_not_dvd (by omega) hdvd

/-- Syracuse always lands on an odd natural. -/
theorem syracuse_odd_plain (n : ℕ) : Odd (syracuse n) := by
  unfold syracuse
  exact oddPart_odd_of_pos (by omega)

/-- Every extracted point from a positive start is odd. -/
theorem oddPointNat_odd {n : ℕ} (hn : 1 ≤ n) (j : ℕ) :
    Odd (oddPointNat n j) := by
  cases j with
  | zero =>
      simpa [oddPointNat] using oddPart_odd_of_pos hn
  | succ j =>
      rw [oddPointNat, Function.iterate_succ_apply']
      exact syracuse_odd_plain _

/-- Every extracted point from a positive start is positive. -/
theorem oddPointNat_pos {n : ℕ} (hn : 1 ≤ n) (j : ℕ) :
    1 ≤ oddPointNat n j := by
  obtain ⟨q, hq⟩ := oddPointNat_odd hn j
  omega

/-- The real extraction coordinates are positive. -/
theorem oddPointValue_pos {n : ℕ} (hn : 1 ≤ n) (j : ℕ) :
    0 < oddPointValue n j := by
  have hpos : 0 < oddPointNat n j := by
    have := oddPointNat_pos hn j
    omega
  simpa [oddPointValue] using (Nat.cast_pos.mpr hpos : (0 : ℝ) < _)

/-- Every odd-to-odd jump takes at least one shortcut step. -/
theorem oddPointValuation_pos {n : ℕ} (hn : 1 ≤ n) (j : ℕ) :
    1 ≤ oddPointValuation n j := by
  unfold oddPointValuation
  apply one_le_padicValNat_of_dvd
  · have := oddPointNat_pos hn j
    omega
  · apply Nat.dvd_of_mod_eq_zero
    have hodd := Nat.odd_iff.mp (oddPointNat_odd hn j)
    omega

/-- Integer exact-division form of the odd-point recurrence. -/
theorem oddPointNat_step_mul (n j : ℕ) :
    2 ^ oddPointValuation n j * oddPointNat n (j + 1) =
      3 * oddPointNat n j + 1 := by
  rw [oddPointNat, Function.iterate_succ_apply']
  exact two_pow_padicValNat_mul_oddPart _

/-- Exact real Syracuse recurrence consumed by the L393 fragment. -/
theorem oddPointValue_step (n j : ℕ) :
    oddPointValue n (j + 1) =
      (3 * oddPointValue n j + 1) / (2 : ℝ) ^ oddPointValuation n j := by
  have hmul :
      (2 : ℝ) ^ oddPointValuation n j * oddPointValue n (j + 1) =
        3 * oddPointValue n j + 1 := by
    simpa [oddPointValue] using
      congrArg (fun z : ℕ => (z : ℝ)) (oddPointNat_step_mul n j)
  apply (eq_div_iff (pow_ne_zero _ (by norm_num : (2 : ℝ) ≠ 0))).2
  nlinarith

/-! ## The extracted points occur at the declared actual times -/

/-- While `i` remains inside the 2-part of `m`, shortcut iteration is
literal repeated halving. -/
theorem iterate_T_div_pow_plain :
    ∀ i m : ℕ, i ≤ padicValNat 2 m → collatzT^[i] m = m / 2 ^ i
  | 0, m, _ => by simp
  | i + 1, m, hi => by
      have hdvd : 2 ^ (i + 1) ∣ m :=
        (padicValNat_dvd_iff (i + 1) m).mpr (Or.inr hi)
      have h2 : m % 2 = 0 := by
        obtain ⟨c, hc⟩ := hdvd
        have h : m = 2 * (2 ^ i * c) := by rw [hc]; ring
        omega
      have h21 : padicValNat 2 2 = 1 :=
        padicValNat.prime_pow (p := 2) 1
      have hv : i ≤ padicValNat 2 (m / 2) := by
        rw [padicValNat.div_of_dvd (Nat.dvd_of_mod_eq_zero h2), h21]
        omega
      rw [Function.iterate_succ_apply, collatzT_of_even h2,
        iterate_T_div_pow_plain i (m / 2) hv, Nat.div_div_eq_div_mul,
        ← pow_succ']

/-- From an odd input, the first `j` shortcut steps divide `3n+1` by
`2^j`, up through its exact 2-adic valuation. -/
theorem iterate_T_of_odd_plain {n : ℕ} (hodd : n % 2 = 1)
    {j : ℕ} (hj : 1 ≤ j) (hjv : j ≤ padicValNat 2 (3 * n + 1)) :
    collatzT^[j] n = (3 * n + 1) / 2 ^ j := by
  obtain ⟨i, rfl⟩ : ∃ i, j = i + 1 := ⟨j - 1, by omega⟩
  have h31 : (3 * n + 1) % 2 = 0 := by omega
  have h21 : padicValNat 2 2 = 1 :=
    padicValNat.prime_pow (p := 2) 1
  have hv : i ≤ padicValNat 2 ((3 * n + 1) / 2) := by
    rw [padicValNat.div_of_dvd (Nat.dvd_of_mod_eq_zero h31), h21]
    omega
  rw [Function.iterate_succ_apply, collatzT_of_odd hodd,
    iterate_T_div_pow_plain i _ hv, Nat.div_div_eq_div_mul, ← pow_succ']

/-- The initial odd part is reached at time `v₂(n)`. -/
theorem iterate_T_oddPart_plain (n : ℕ) :
    collatzT^[padicValNat 2 n] n = oddPart n :=
  iterate_T_div_pow_plain _ n le_rfl

/-- One Syracuse step is exactly `v₂(3n+1)` shortcut steps. -/
theorem iterate_T_syracuse_plain {n : ℕ} (hodd : n % 2 = 1) :
    collatzT^[padicValNat 2 (3 * n + 1)] n = syracuse n := by
  have h31 : (3 * n + 1) % 2 = 0 := by omega
  have hv1 : 1 ≤ padicValNat 2 (3 * n + 1) :=
    one_le_padicValNat_of_dvd (by omega) (Nat.dvd_of_mod_eq_zero h31)
  rw [iterate_T_of_odd_plain hodd hv1 le_rfl]
  rfl

/-- The recursively declared odd time really carries the recursively declared
odd point on the actual shortcut orbit. -/
theorem oddPointTime_orbit {n : ℕ} (hn : 1 ≤ n) :
    ∀ j : ℕ, collatzT^[oddPointTime n j] n = oddPointNat n j
  | 0 => iterate_T_oddPart_plain n
  | j + 1 => by
      rw [oddPointTime_succ, Function.iterate_add_apply,
        oddPointTime_orbit hn j]
      calc
        collatzT^[oddPointValuation n j] (oddPointNat n j) =
            syracuse (oddPointNat n j) :=
          iterate_T_syracuse_plain
            (Nat.odd_iff.mp (oddPointNat_odd hn j))
        _ = oddPointNat n (j + 1) := by
          simp [oddPointNat, Function.iterate_succ_apply']

/-- Every declared odd time belongs to the actual odd-time subtype. -/
theorem oddPointTime_is_odd {n : ℕ} (hn : 1 ≤ n) (j : ℕ) :
    Odd (collatzT^[oddPointTime n j] n) := by
  rw [oddPointTime_orbit hn j]
  exact oddPointNat_odd hn j

/-- Odd times increase strictly. -/
theorem oddPointTime_strictMono {n : ℕ} (hn : 1 ≤ n) :
    StrictMono (oddPointTime n) := by
  apply strictMono_nat_of_lt_succ
  intro j
  rw [oddPointTime_succ]
  have := oddPointValuation_pos hn j
  omega

/-- Odd times tend to infinity. -/
theorem oddPointTime_tendsto_atTop {n : ℕ} (hn : 1 ≤ n) :
    Filter.Tendsto (oddPointTime n) Filter.atTop Filter.atTop :=
  (oddPointTime_strictMono hn).tendsto_atTop

/-! ## No odd times are skipped -/

private theorem div_two_pow_even_before_valuation {m r : ℕ}
    (hr : r < padicValNat 2 m) :
    (m / 2 ^ r) % 2 = 0 := by
  obtain ⟨c, hc⟩ :
      ∃ c : ℕ, m = 2 ^ (r + 1) * c :=
    (padicValNat_dvd_iff (r + 1) m).mpr (Or.inr (by omega))
  rw [hc, pow_succ, mul_assoc,
    Nat.mul_div_cancel_left _ (Nat.pow_pos (by norm_num))]
  omega

/-- Before the initial `v₂(n)` halving block ends, every orbit value is even. -/
theorem iterate_T_even_before_oddPart {n r : ℕ}
    (hr : r < padicValNat 2 n) :
    (collatzT^[r] n) % 2 = 0 := by
  rw [iterate_T_div_pow_plain r n (by omega)]
  exact div_two_pow_even_before_valuation hr

/-- Strictly between an odd point and its successor, every orbit value is
even. -/
theorem iterate_T_even_between_odd {x r : ℕ}
    (hx : Odd x) (hr0 : 0 < r)
    (hr : r < padicValNat 2 (3 * x + 1)) :
    (collatzT^[r] x) % 2 = 0 := by
  rw [iterate_T_of_odd_plain (Nat.odd_iff.mp hx) hr0 (by omega)]
  exact div_two_pow_even_before_valuation hr

/-- Every actual odd orbit time is one of the declared odd times. -/
theorem oddPointTime_surjective {n : ℕ} (hn : 1 ≤ n) :
    Function.Surjective
      (fun j : ℕ =>
        (⟨oddPointTime n j, oddPointTime_is_odd hn j⟩ :
          OddTOrbitTime n)) := by
  intro k
  have hex : ∃ J : ℕ, k.1 < oddPointTime n J := by
    have ht := oddPointTime_tendsto_atTop hn
    rw [Filter.tendsto_atTop_atTop] at ht
    obtain ⟨J, hJ⟩ := ht (k.1 + 1)
    exact ⟨J, (Nat.lt_succ_self k.1).trans_le (hJ J le_rfl)⟩
  generalize hfind : Nat.find hex = J
  have hkJ : k.1 < oddPointTime n J := by
    rw [← hfind]
    exact Nat.find_spec hex
  cases J with
  | zero =>
      have heven := iterate_T_even_before_oddPart hkJ
      have hodd := Nat.odd_iff.mp k.2
      omega
  | succ j =>
      have hnot : ¬ k.1 < oddPointTime n j :=
        Nat.find_min hex (by rw [hfind]; exact Nat.lt_succ_self j)
      have hle : oddPointTime n j ≤ k.1 := by omega
      by_cases heq : k.1 = oddPointTime n j
      · refine ⟨j, Subtype.ext ?_⟩
        exact heq.symm
      · have hlt : oddPointTime n j < k.1 :=
          lt_of_le_of_ne hle (Ne.symm heq)
        obtain ⟨r, hr⟩ := Nat.exists_eq_add_of_lt hlt
        have hr0 : 0 < r + 1 := by omega
        have hrval : r + 1 < oddPointValuation n j := by
          rw [oddPointTime_succ] at hkJ
          omega
        have hevenLocal :
            (collatzT^[r + 1] (oddPointNat n j)) % 2 = 0 :=
          iterate_T_even_between_odd (oddPointNat_odd hn j) hr0 hrval
        have hkdecomp :
            k.1 = r + 1 + oddPointTime n j := by omega
        have heven : (collatzT^[k.1] n) % 2 = 0 := by
          rw [hkdecomp, Function.iterate_add_apply,
            oddPointTime_orbit hn j]
          exact hevenLocal
        have hodd := Nat.odd_iff.mp k.2
        omega

/-- The odd-time enumeration is injective. -/
theorem oddPointTime_injective {n : ℕ} (hn : 1 ≤ n) :
    Function.Injective
      (fun j : ℕ =>
        (⟨oddPointTime n j, oddPointTime_is_odd hn j⟩ :
          OddTOrbitTime n)) := by
  intro i j hij
  apply (oddPointTime_strictMono hn).injective
  exact congrArg Subtype.val hij

/-- Order-preserving enumeration of every actual odd time. -/
noncomputable def oddPointTimeEquiv (n : ℕ) (hn : 1 ≤ n) :
    ℕ ≃ OddTOrbitTime n :=
  Equiv.ofBijective
    (fun j : ℕ =>
      (⟨oddPointTime n j, oddPointTime_is_odd hn j⟩ :
        OddTOrbitTime n))
    ⟨oddPointTime_injective hn, oddPointTime_surjective hn⟩

@[simp] theorem oddPointTimeEquiv_val (n : ℕ) (hn : 1 ≤ n) (j : ℕ) :
    (oddPointTimeEquiv n hn j).1 = oddPointTime n j := rfl

/-! ## Divergence and distinctness discharge -/

/-- A divergent actual shortcut orbit has divergent extracted odd points. -/
theorem oddPointValue_diverges {n : ℕ} (hn : 1 ≤ n)
    (hDivergent : TOrbitDiverges n) :
    L393Divergent (oddPointValue n) := by
  have hnat :
      Filter.Tendsto (oddPointNat n) Filter.atTop Filter.atTop := by
    have hsub :=
      hDivergent.comp (oddPointTime_tendsto_atTop hn)
    have hfun :
        (fun j => collatzT^[oddPointTime n j] n) =
          oddPointNat n := by
      funext j
      exact oddPointTime_orbit hn j
    change Filter.Tendsto
      (fun j => collatzT^[oddPointTime n j] n)
      Filter.atTop Filter.atTop at hsub
    rwa [hfun] at hsub
  exact tendsto_natCast_atTop_atTop.comp hnat

/-- A sequence tending to infinity cannot repeat an orbit value. -/
theorem orbit_injective_of_tendsto_atTop_plain (f : ℕ → ℕ) (n : ℕ)
    (hdiv :
      Filter.Tendsto (fun k => f^[k] n) Filter.atTop Filter.atTop) :
    Function.Injective (fun k => f^[k] n) := by
  intro i j heq
  by_contra hij
  have no_repeat_forward :
      ∀ {a b : ℕ}, a < b → f^[a] n ≠ f^[b] n := by
    intro a b hab hab_eq
    let p := b - a
    have hp_pos : 1 ≤ p := by
      dsimp [p]
      omega
    have hp_fix : f^[p] (f^[a] n) = f^[a] n := by
      rw [← Function.iterate_add_apply]
      have hpa : p + a = b := by
        dsimp [p]
        omega
      rw [hpa, hab_eq]
    have hp_mul_fix : ∀ q : ℕ, f^[p * q] (f^[a] n) = f^[a] n := by
      intro q
      induction q with
      | zero => simp
      | succ q ih =>
          rw [Nat.mul_succ, Function.iterate_add_apply, hp_fix, ih]
    rw [Filter.tendsto_atTop_atTop] at hdiv
    obtain ⟨N, hN⟩ := hdiv (f^[a] n + 1)
    have hq_le : N + 1 ≤ p * (N + 1) := by
      have := Nat.mul_le_mul_right (N + 1) hp_pos
      simpa using this
    have hlarge : N ≤ p * (N + 1) + a := by omega
    have hbound := hN (p * (N + 1) + a) hlarge
    rw [Function.iterate_add_apply, hp_mul_fix (N + 1)] at hbound
    omega
  rcases lt_or_gt_of_ne hij with hij' | hji'
  · exact (no_repeat_forward hij' heq).elim
  · exact (no_repeat_forward hji' heq.symm).elim

/-- Extracted odd naturals are pairwise distinct on a divergent orbit. -/
theorem oddPointNat_injective {n : ℕ} (hn : 1 ≤ n)
    (hDivergent : TOrbitDiverges n) :
    Function.Injective (oddPointNat n) := by
  intro i j hij
  apply (oddPointTime_strictMono hn).injective
  apply orbit_injective_of_tendsto_atTop_plain collatzT n hDivergent
  simpa only [oddPointTime_orbit hn] using hij

/-- Extracted real coordinates are pairwise distinct on a divergent orbit. -/
theorem oddPointValue_injective {n : ℕ} (hn : 1 ≤ n)
    (hDivergent : TOrbitDiverges n) :
    Function.Injective (oddPointValue n) := by
  intro i j hij
  apply oddPointNat_injective hn hDivergent
  apply Nat.cast_injective (R := ℝ)
  simpa [oddPointValue] using hij

/-! ## Concrete L393(b) instantiations -/

/-- Clause L393(b), with every abstract sequence hypothesis discharged by an
actual divergent positive shortcut orbit. -/
theorem l393_fakeDIV_empty_actualOrbit
    (n : ℕ) (hn : 1 ≤ n) (hDivergent : TOrbitDiverges n)
    (hTame : L393CofinallyTame (l393Ratio (oddPointValuation n)))
    (hConv : L393ReciprocalConvergent (oddPointValue n)) :
    False :=
  l393_fakeDIV_empty_syracuse
    (oddPointValue n) (oddPointValuation n)
    (oddPointValue_pos hn) (oddPointValue_step n)
    (oddPointValue_diverges hn hDivergent) hTame hConv

/-- The filed quantified dip cost on an actual divergent positive shortcut
orbit, with no abstract coordinate hypotheses remaining. -/
theorem l393_quantified_dip_cost_actualOrbit
    (n : ℕ) (hn : 1 ≤ n) (_hDivergent : TOrbitDiverges n)
    {p d W : ℕ}
    (hTame :
      l393Ratio (oddPointValuation n) p ≤ (2 : ℝ) ^ W)
    (hDepth : (2 : ℝ) ^ d ≤ oddPointValue n p) :
    3 * Real.log 2 *
        ((d : ℝ) - (W : ℝ) - l393Log2 (oddPointValue n 0)) ≤
      l393ReciprocalPartial (oddPointValue n) p :=
  l393_quantified_dip_cost_syracuse
    (oddPointValue n) (oddPointValuation n)
    (oddPointValue_pos hn) (oddPointValue_step n)
    hTame hDepth

/-! ## L683 odd-time/odd-point reindex bridge -/

/-- Summability over the actual odd-time subtype is exactly summability over
the natural-indexed extracted odd-point reciprocals. -/
theorem summable_oddTimes_iff_oddPointValues
    (n : ℕ) (hn : 1 ≤ n) :
    Summable
        (fun k : OddTOrbitTime n => tOrbitReciprocal n k.1) ↔
      Summable (fun j : ℕ => (oddPointValue n j)⁻¹) := by
  let e := oddPointTimeEquiv n hn
  have hreindex :=
    e.summable_iff
      (f := fun k : OddTOrbitTime n => tOrbitReciprocal n k.1)
  rw [← hreindex]
  apply summable_congr
  intro j
  simp only [Function.comp_apply, e, oddPointTimeEquiv_val,
    tOrbitReciprocal, oddPointValue, oddPointTime_orbit hn]

/-- The same bridge stated in the L393 reciprocal-coordinate vocabulary. -/
theorem summable_oddTimes_iff_l393ReciprocalConvergent
    (n : ℕ) (hn : 1 ≤ n) :
    Summable
        (fun k : OddTOrbitTime n => tOrbitReciprocal n k.1) ↔
      L393ReciprocalConvergent (oddPointValue n) := by
  rw [summable_oddTimes_iff_oddPointValues n hn]
  simp only [L393ReciprocalConvergent, one_div]

end Collatz
