/-
Collatz/G2Divergence/L8390_MergingAncestorFloors/Proof.lean -- proof of claim L8390.

Wiki claim: wiki/theory/g2_divergence/pole_excursions/L8390_merging_ancestor_floors
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Ancestor floor: along a literal word the odd-input count splits
  additively (`oddInputs_add`, `count_true_eq`), so the completion terms
  of an ancestor `a` and of `n` differ by the constant factor
  `P_n(t)/P_V` (`completionTerm_shift`); `a` is again a divergent H2
  source (`diverges_of_shift`, `isH2_shift`), L3924 supplies the
  completions with `kappa(n) >= n + 1`, and minimality of the completion
  of `n` gives `P_V <= P_n(t)` (`ancestorFloor_holds`).
* Inherited shortening: the affine scaling identity of the first `r`
  steps of `x` against `p` (`scaling`, `parity_of_scaling`) gives the
  endpoint `T^r(x) + 1 = 3^(r-z) c` for `x - p = 2^r c`; the number
  `u` has `u + 1 = 2^(r-z) c`, so its first `r-z` steps are odd
  (`odd_strip_formula`, `odd_strip_odd`) and reach the same value. The
  odd-input counts of `u` and `x` differ by the `z` even steps, so the
  completion terms differ by `2^z` (`inheritedShortening_holds`).
* Strip candidates: the strip length and end satisfy the one-step laws
  `stripLen_succ`, `stripEnd_succ`; every ancestor word splits at its
  last letter (`anc_cases`), and induction on the strip length gives the
  upper bounds for zero, one and two even steps (`bound0`, `bound1`,
  `bound2`, with the residue cases `even1`, `even2` and the exact strip
  length `stripLen_four`). Each applicable candidate is realized by an
  explicit word (`oddrun_mem`, `cand1_mem` to `cand4_mem`), and the
  maximum of the finite candidate set is the maximum of the ancestor
  multipliers (`strip_holds`).
-/
import Collatz.G2Divergence.L8390_MergingAncestorFloors.Statement
import Collatz.G1Tower.L3924_UniformCompletionComparison.Proof

namespace Collatz.L8390

open Filter Finset

/-! Positivity and odd-input counts -/

theorem collatzT_pos {n : ℕ} (h : 0 < n) : 0 < collatzT n := by
  unfold collatzT; split_ifs <;> omega

theorem iterate_pos {n : ℕ} (h : 0 < n) (t : ℕ) : 0 < collatzT^[t] n := by
  induction t with
  | zero => simpa using h
  | succ t ih => rw [Function.iterate_succ_apply']; exact collatzT_pos ih

theorem iterate_add_apply' (f : ℕ → ℕ) (m j x : ℕ) : f^[m + j] x = f^[j] (f^[m] x) := by
  rw [add_comm, Function.iterate_add_apply]

theorem oddInputs_add (a m j : ℕ) :
    L3924.oddInputs (m + j) (fun i => collatzT^[i] a) =
      L3924.oddInputs m (fun i => collatzT^[i] a) +
        L3924.oddInputs j (fun i => collatzT^[i] (collatzT^[m] a)) := by
  induction j with
  | zero => simp [L3924.oddInputs]
  | succ j ih =>
    rw [← add_assoc, L3924.oddInputs_succ, L3924.oddInputs_succ, ih, add_assoc]
    simp only [iterate_add_apply']

theorem oddInputs_succ_front (x : ℕ → ℕ) (L : ℕ) :
    L3924.oddInputs (L + 1) x =
      (if x 0 % 2 = 1 then 1 else 0) + L3924.oddInputs L (fun i => x (i + 1)) := by
  unfold L3924.oddInputs
  rw [Finset.card_filter, Finset.card_filter, Finset.sum_range_succ']
  simp [add_comm]

theorem count_true_eq (V : List Bool) :
    ∀ a, Realizes a V → V.count true = L3924.oddInputs V.length (fun i => collatzT^[i] a) := by
  induction V with
  | nil => intro a _; simp [L3924.oddInputs]
  | cons b V ih =>
    intro a h
    have h0 := h 0 (by simp)
    have h1 : Realizes (collatzT a) V := by
      intro i hi
      have := h (i + 1) (by simpa using hi)
      rw [Function.iterate_succ_apply] at this
      simpa using this
    rw [List.length_cons, oddInputs_succ_front, List.count_cons, ih _ h1]
    simp only [Function.iterate_zero, id_eq, beq_iff_eq] at h0 ⊢
    have : (fun i => collatzT^[i + 1] a) = fun i => collatzT^[i] (collatzT a) := by
      funext i; rw [Function.iterate_succ_apply]
    rw [this]
    by_cases hb : b = true
    · simp [hb] at h0 ⊢; simp [h0, add_comm]
    · simp [hb] at h0 ⊢; simp [h0]

/-! The ancestor floor -/

theorem completionTerm_shift {a n t : ℕ} {V : List Bool} (hV : Realizes a V)
    (hT : collatzT^[V.length] a = collatzT^[t] n) (j : ℕ) :
    L3924.completionTerm a (V.length + j) =
      orbitMultiplier n t / wordMultiplier V * L3924.completionTerm n (t + j) := by
  have e1 := oddInputs_add a V.length j
  have e2 := oddInputs_add n t j
  have hc := count_true_eq V a hV
  unfold L3924.completionTerm orbitMultiplier wordMultiplier
  rw [e1, e2, hT, ← hc, iterate_add_apply', iterate_add_apply', hT]
  rw [pow_add, pow_add, pow_add, pow_add]
  have h3 : (0 : ℝ) < 3 ^ V.count true := by positivity
  have h3' : (0 : ℝ) < 3 ^ L3924.oddInputs t (fun i => collatzT^[i] n) := by positivity
  have h2 : (0 : ℝ) < 2 ^ V.length := by positivity
  have h2' : (0 : ℝ) < 2 ^ t := by positivity
  have h3'' : (0 : ℝ) < 3 ^ L3924.oddInputs j (fun i => collatzT^[i] (collatzT^[t] n)) := by
    positivity
  have h2'' : (0 : ℝ) < 2 ^ j := by positivity
  field_simp

theorem tendsto_shift {f : ℕ → ℝ} {l : ℝ} (k : ℕ) (h : Tendsto f atTop (nhds l)) :
    Tendsto (fun j => f (k + j)) atTop (nhds l) :=
  ((tendsto_add_atTop_iff_nat k).mpr h).congr fun j => by rw [add_comm]

theorem tendsto_unshift {f : ℕ → ℝ} {l : ℝ} (k : ℕ)
    (h : Tendsto (fun j => f (k + j)) atTop (nhds l)) : Tendsto f atTop (nhds l) :=
  (tendsto_add_atTop_iff_nat k).mp (h.congr fun j => by rw [add_comm])

theorem diverges_of_shift {a n t ℓ : ℕ} (hT : collatzT^[ℓ] a = collatzT^[t] n)
    (h : Diverges n) : Diverges a := by
  refine (tendsto_add_atTop_iff_nat ℓ).mp ?_
  have := h.comp (tendsto_add_atTop_nat t)
  refine this.congr fun j => ?_
  show collatzT^[j + t] n = collatzT^[j + ℓ] a
  rw [add_comm j t, add_comm j ℓ, iterate_add_apply', iterate_add_apply', hT]

theorem depth_shift {a n t ℓ : ℕ} (hT : collatzT^[ℓ] a = collatzT^[t] n) (j : ℕ) :
    L4506.depth a (ℓ + j) = L4506.depth n (t + j) := by
  unfold L4506.depth
  rw [iterate_add_apply', iterate_add_apply', hT]

theorem score_shift {a n t ℓ : ℕ} (hT : collatzT^[ℓ] a = collatzT^[t] n) (j s : ℕ) :
    L4506.score a (ℓ + j) s = L4506.score n (t + j) s := by
  unfold L4506.score
  rw [show ℓ + j + s = ℓ + (j + s) by omega, show t + j + s = t + (j + s) by omega,
    depth_shift hT]

theorem isH2_shift {a n t ℓ : ℕ} (hT : collatzT^[ℓ] a = collatzT^[t] n)
    (h : L4506.IsH2 n) : L4506.IsH2 a := by
  obtain ⟨B, hB⟩ := h
  refine ⟨B, fun N => ?_⟩
  obtain ⟨k, hk, hpd, hdep⟩ := hB (N + t)
  obtain ⟨j, rfl⟩ : ∃ j, k = t + j := ⟨k - t, by omega⟩
  refine ⟨ℓ + j, by omega, fun s => ?_, ?_⟩
  · rw [score_shift hT, depth_shift hT]; exact hpd s
  · rw [depth_shift hT]; exact hdep

theorem ancestorFloor_holds : ancestorFloor := by
  intro n ⟨hn, hdiv, hh2⟩ hmin t a V ha hV hT
  have hge : ∀ m : ℕ, 0 < m → ∀ s, (1 : ℝ) ≤ collatzT^[s] m := fun m hm s => by
    exact_mod_cast iterate_pos hm s
  obtain ⟨Φn, hΦn, hΦ1, -⟩ := L3924.completionComparison_holds n 1 le_rfl (hge n hn) hdiv
  have hdiva := diverges_of_shift hT hdiv
  have hh2a := isH2_shift hT hh2
  obtain ⟨Φa, hΦa, -, -⟩ := L3924.completionComparison_holds a 1 le_rfl (hge a ha) hdiva
  have hmin' := hmin Φn hΦn a ⟨ha, hdiva, hh2a⟩ Φa hΦa
  set r : ℝ := orbitMultiplier n t / wordMultiplier V with hr
  have hlim : Tendsto (fun j => L3924.completionTerm a (V.length + j)) atTop (nhds (r * Φn)) := by
    have := (tendsto_shift t hΦn).const_mul r
    exact this.congr fun j => (completionTerm_shift hV hT j).symm
  have hlim' : Tendsto (fun j => L3924.completionTerm a (V.length + j)) atTop (nhds Φa) :=
    tendsto_shift V.length hΦa
  have hΦ : Φa = r * Φn := tendsto_nhds_unique hlim' hlim
  have hΦpos : 0 < Φn := by
    have : (0 : ℝ) ≤ n := Nat.cast_nonneg n
    linarith
  have hr1 : 1 ≤ r := by
    by_contra hlt
    have hlt := not_le.mp hlt
    nlinarith
  have hP : 0 < wordMultiplier V := by unfold wordMultiplier; positivity
  rw [hr, le_div_iff₀ hP] at hr1
  linarith

/-! The inherited shortening -/

theorem collatzT_cast (n : ℕ) : ((collatzT n : ℕ) : ℤ) = collatzTZ (n : ℤ) := by
  unfold collatzT collatzTZ
  split_ifs <;> omega

theorem iterate_cast (x i : ℕ) : ((collatzT^[i] x : ℕ) : ℤ) = collatzTZ^[i] (x : ℤ) := by
  induction i with
  | zero => simp
  | succ i ih => rw [Function.iterate_succ_apply', Function.iterate_succ_apply', collatzT_cast, ih]

theorem evenSteps_succ (i : ℕ) (p : ℤ) :
    evenSteps (i + 1) p = evenSteps i p + if collatzTZ^[i] p % 2 = 0 then 1 else 0 := by
  unfold evenSteps
  rw [Finset.card_filter, Finset.card_filter, Finset.sum_range_succ]

theorem evenSteps_le (i : ℕ) (p : ℤ) : evenSteps i p ≤ i := by
  induction i with
  | zero => simp [evenSteps]
  | succ i ih => rw [evenSteps_succ]; split_ifs <;> omega

theorem collatzTZ_even {a : ℤ} (h : a % 2 = 0) : 2 * collatzTZ a = a := by
  unfold collatzTZ; simp only [h, ite_true]; omega

theorem collatzTZ_odd {a : ℤ} (h : ¬ a % 2 = 0) : 2 * collatzTZ a = 3 * a + 1 := by
  unfold collatzTZ; simp only [h, ite_false]; omega

/-- Same parity of `x` and `p` at times `i < r`, from the scaling identity. -/
theorem parity_of_scaling {p x c : ℤ} {r i m : ℕ} (hx : x - p = 2 ^ r * c) (hi : i < r)
    (h1 : 2 ^ i * (collatzTZ^[i] x - collatzTZ^[i] p) = 3 ^ m * (x - p)) :
    collatzTZ^[i] x % 2 = collatzTZ^[i] p % 2 := by
  have e : (2 : ℤ) ^ r = 2 ^ i * 2 ^ (r - i) := by rw [← pow_add]; congr 1; omega
  have h2 : (2 : ℤ) ^ i * (collatzTZ^[i] x - collatzTZ^[i] p) =
      2 ^ i * (3 ^ m * 2 ^ (r - i) * c) := by rw [h1, hx, e]; ring
  have h3 := mul_left_cancel₀ (by positivity) h2
  have h4 : (2 : ℤ) ∣ collatzTZ^[i] x - collatzTZ^[i] p := by
    rw [h3]
    refine Dvd.dvd.mul_right (Dvd.dvd.mul_left ?_ _) _
    exact dvd_pow_self 2 (by omega)
  omega

/-- The affine scaling of the first `r` steps of `x` against `p`. -/
theorem scaling {p x c : ℤ} {r : ℕ} (hx : x - p = 2 ^ r * c) :
    ∀ i ≤ r, 2 ^ i * (collatzTZ^[i] x - collatzTZ^[i] p) = 3 ^ (i - evenSteps i p) * (x - p) := by
  intro i
  induction i with
  | zero => intro _; simp
  | succ i ih =>
    intro hi
    have h1 := ih (by omega)
    have hpar := parity_of_scaling hx (by omega : i < r) h1
    have hle := evenSteps_le i p
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', evenSteps_succ]
    by_cases he : collatzTZ^[i] p % 2 = 0
    · have he' : collatzTZ^[i] x % 2 = 0 := by omega
      have a1 := collatzTZ_even he
      have a2 := collatzTZ_even he'
      simp only [he, ite_true]
      rw [show i + 1 - (evenSteps i p + 1) = i - evenSteps i p by omega, ← h1, pow_succ]
      linear_combination 2 ^ i * (a2 - a1)
    · have he' : ¬ collatzTZ^[i] x % 2 = 0 := by omega
      have a1 := collatzTZ_odd he
      have a2 := collatzTZ_odd he'
      simp only [he, ite_false]
      rw [show i + 1 - (evenSteps i p + 0) = (i - evenSteps i p) + 1 by omega, pow_succ,
        pow_succ]
      linear_combination 2 ^ i * (a2 - a1) + 3 * h1

theorem odd_strip_formula {m c u : ℕ} (hu : u + 1 = 2 ^ m * c) :
    ∀ j ≤ m, collatzT^[j] u + 1 = 3 ^ j * 2 ^ (m - j) * c := by
  intro j
  induction j with
  | zero => intro _; simpa using hu
  | succ j ih =>
    intro hj
    have h1 := ih (by omega)
    have e : 2 ^ (m - j) = 2 * 2 ^ (m - (j + 1)) := by
      rw [← pow_succ']; congr 1; omega
    rw [e] at h1
    have h2 : collatzT^[j] u + 1 = 2 * (3 ^ j * 2 ^ (m - (j + 1)) * c) := by rw [h1]; ring
    have hodd : collatzT^[j] u % 2 = 1 := by omega
    have hT : collatzT (collatzT^[j] u) = (3 * collatzT^[j] u + 1) / 2 := collatzT_of_odd hodd
    rw [Function.iterate_succ_apply', hT]
    have h3 : (3 * collatzT^[j] u + 1) / 2 + 1 = 3 * (3 ^ j * 2 ^ (m - (j + 1)) * c) := by omega
    rw [h3]; ring

theorem odd_strip_odd {m c u : ℕ} (hu : u + 1 = 2 ^ m * c) {j : ℕ} (hj : j < m) :
    collatzT^[j] u % 2 = 1 := by
  have h1 := odd_strip_formula hu j hj.le
  have e : 2 ^ (m - j) = 2 * 2 ^ (m - j - 1) := by
    rw [← pow_succ']; congr 1; omega
  rw [e] at h1
  have h2 : collatzT^[j] u + 1 = 2 * (3 ^ j * 2 ^ (m - j - 1) * c) := by rw [h1]; ring
  omega

theorem oddInputs_of_all_odd (f : ℕ → ℕ) (m : ℕ) (h : ∀ i < m, f i % 2 = 1) :
    L3924.oddInputs m f = m := by
  unfold L3924.oddInputs
  rw [Finset.filter_true_of_mem (fun i hi => h i (Finset.mem_range.mp hi))]
  simp

theorem diverges_pos {x : ℕ} (h : Diverges x) : 0 < x := by
  by_contra h0
  have hx : x = 0 := by omega
  subst hx
  obtain ⟨N, hN⟩ := tendsto_atTop_atTop.mp h 1
  have := hN N le_rfl
  have h0 : ∀ t, collatzT^[t] 0 = 0 := by
    intro t; induction t with
    | zero => rfl
    | succ t ih => rw [Function.iterate_succ_apply', ih]; rfl
  rw [h0] at this
  omega

theorem oddInputs_eq_sub {p : ℤ} {x c : ℤ} {r : ℕ} (hx : x - p = 2 ^ r * c) (x0 : ℕ)
    (hx0 : (x0 : ℤ) = x) :
    L3924.oddInputs r (fun i => collatzT^[i] x0) = r - evenSteps r p := by
  have hsc := scaling hx
  have key := Finset.card_filter_add_card_filter_not (s := Finset.range r)
    (fun i => collatzTZ^[i] p % 2 = 0)
  have hcard : L3924.oddInputs r (fun i => collatzT^[i] x0) =
      ((Finset.range r).filter (fun i => ¬ collatzTZ^[i] p % 2 = 0)).card := by
    unfold L3924.oddInputs
    congr 1
    apply Finset.filter_congr
    intro i hi
    have hi' := Finset.mem_range.mp hi
    have hpar := parity_of_scaling hx hi' (hsc i hi'.le)
    have hc := iterate_cast x0 i
    rw [hx0] at hc
    rw [← hc] at hpar
    dsimp only
    omega
  rw [hcard]
  have : evenSteps r p = ((Finset.range r).filter (fun i => collatzTZ^[i] p % 2 = 0)).card := rfl
  simp only [Finset.card_range] at key
  omega

theorem inheritedShortening_holds : inheritedShortening := by
  intro p r z hpr hz x hdvd u hu hu0
  obtain ⟨c, hc⟩ := hdvd
  have hc' : (x : ℤ) - p = 2 ^ r * c := by linarith
  have hzr : z ≤ r := hz ▸ evenSteps_le r p
  have hd : ((x : ℤ) - p) / 2 ^ z = 2 ^ (r - z) * c := by
    rw [hc', show (2 : ℤ) ^ r = 2 ^ z * 2 ^ (r - z) by rw [← pow_add]; congr 1; omega,
      mul_assoc, Int.mul_ediv_cancel_left _ (by positivity)]
  have hu1 : (u : ℤ) + 1 = 2 ^ (r - z) * c := by rw [hu, hd]; ring
  have hcpos : 0 < c := by
    by_contra hneg
    have : 2 ^ (r - z) * c ≤ 0 := mul_nonpos_of_nonneg_of_nonpos (by positivity) (not_lt.mp hneg)
    omega
  obtain ⟨c', rfl⟩ : ∃ c' : ℕ, c = c' := ⟨c.toNat, by omega⟩
  have hu2 : u + 1 = 2 ^ (r - z) * c' := by exact_mod_cast hu1
  -- the endpoint of `x`
  have hsc := scaling hc' r le_rfl
  rw [hpr, ← hz] at hsc
  have hend : collatzT^[r] x + 1 = 3 ^ (r - z) * c' := by
    have h1 : ((collatzT^[r] x : ℕ) : ℤ) + 1 = 3 ^ (r - z) * c' := by
      rw [iterate_cast]
      have : (2 : ℤ) ^ r * (collatzTZ^[r] (x : ℤ) + 1) = 2 ^ r * (3 ^ (r - z) * c') := by
        rw [hc'] at hsc
        linear_combination hsc
      have := mul_left_cancel₀ (by positivity) this
      exact this
    exact_mod_cast h1
  have hmerge : collatzT^[r - z] u = collatzT^[r] x := by
    have := odd_strip_formula hu2 (r - z) le_rfl
    simp only [Nat.sub_self, pow_zero, mul_one] at this
    omega
  refine ⟨fun i hi => odd_strip_odd hu2 hi, hmerge, fun hdiv => ?_⟩
  have hx0 := diverges_pos hdiv
  obtain ⟨Φ, hΦ, -, -⟩ := L3924.completionComparison_holds x 1 le_rfl
    (fun s => by exact_mod_cast iterate_pos hx0 s) hdiv
  refine ⟨Φ, hΦ, ?_⟩
  have hSu : L3924.oddInputs (r - z) (fun i => collatzT^[i] u) = r - z :=
    oddInputs_of_all_odd _ _ fun i hi => odd_strip_odd hu2 hi
  have hSx : L3924.oddInputs r (fun i => collatzT^[i] x) = r - z := by
    rw [hz]; exact oddInputs_eq_sub hc' x rfl
  have hkey : ∀ j, L3924.completionTerm u ((r - z) + j) =
      L3924.completionTerm x (r + j) / 2 ^ z := by
    intro j
    rw [L3924.completionTerm_eq, L3924.completionTerm_eq, oddInputs_add, oddInputs_add, hSu,
      hSx, hmerge, iterate_add_apply', iterate_add_apply', hmerge]
    have h2 : (2 : ℝ) ^ (r + j) = 2 ^ ((r - z) + j) * 2 ^ z := by
      rw [← pow_add]; congr 1; omega
    rw [h2]
    have h3 : (0 : ℝ) < 3 ^ L3924.oddInputs j (fun i => collatzT^[i] (collatzT^[r] x)) := by
      positivity
    field_simp
  refine tendsto_unshift (r - z) ?_
  exact ((tendsto_shift r hΦ).div_const _).congr fun j => (hkey j).symm

/-! The ternary strip -/

theorem stripLen_zero {y : ℕ} (h : y % 3 ≠ 2) : stripLen y = 0 := by
  unfold stripLen
  apply padicValNat.eq_zero_of_not_dvd
  omega

theorem stripLen_succ {y : ℕ} (h : y % 3 = 2) : stripLen y = stripLen (oddPred y) + 1 := by
  obtain ⟨t, rfl⟩ : ∃ t, y = 3 * t + 2 := ⟨y / 3, by omega⟩
  have e1 : oddPred (3 * t + 2) = 2 * t + 1 := by unfold oddPred; omega
  unfold stripLen
  rw [e1, show 3 * t + 2 + 1 = 3 * (t + 1) by ring, show 2 * t + 1 + 1 = 2 * (t + 1) by ring,
    padicValNat.mul (by norm_num) (by omega), padicValNat.mul (by norm_num) (by omega),
    padicValNat_self, padicValNat.eq_zero_of_not_dvd (by norm_num : ¬ 3 ∣ 2)]
  ring

theorem stripEnd_succ {y : ℕ} (h : y % 3 = 2) : stripEnd y = stripEnd (oddPred y) := by
  unfold stripEnd
  rw [stripLen_succ h, Function.iterate_succ_apply]

theorem stripEnd_of {y : ℕ} (h : y % 3 ≠ 2) : stripEnd y = y := by
  unfold stripEnd
  rw [stripLen_zero h]; rfl

theorem oddPred_pos {y : ℕ} (h : y % 3 = 2) : 0 < oddPred y := by
  unfold oddPred; omega

theorem mod_of_stripLen {y n : ℕ} (h : stripLen y = n + 1) : y % 3 = 2 := by
  by_contra h2
  rw [stripLen_zero h2] at h
  omega

theorem stripEnd_mod (n : ℕ) : ∀ y, stripLen y = n → stripEnd y % 3 ≠ 2 := by
  induction n with
  | zero =>
    intro y h hy
    have : y % 3 ≠ 2 := by
      intro h2; have := stripLen_succ h2; omega
    rw [stripEnd_of this] at hy
    exact this hy
  | succ n ih =>
    intro y h
    have h2 := mod_of_stripLen h
    rw [stripEnd_succ h2]
    exact ih _ (by have := stripLen_succ h2; omega)

theorem stripEnd_pos (n : ℕ) : ∀ y, 0 < y → stripLen y = n → 0 < stripEnd y := by
  induction n with
  | zero =>
    intro y hy h
    have : y % 3 ≠ 2 := by
      intro h2; have := stripLen_succ h2; omega
    rw [stripEnd_of this]; exact hy
  | succ n ih =>
    intro y hy h
    have h2 := mod_of_stripLen h
    rw [stripEnd_succ h2]
    exact ih _ (oddPred_pos h2) (by have := stripLen_succ h2; omega)

theorem oddPred_iterate_pos : ∀ j y, 0 < y → j ≤ stripLen y → 0 < oddPred^[j] y := by
  intro j
  induction j with
  | zero => intro y hy _; simpa using hy
  | succ j ih =>
    intro y hy hj
    obtain ⟨n, hn⟩ : ∃ n, stripLen y = n + 1 := ⟨stripLen y - 1, by omega⟩
    have h2 := mod_of_stripLen hn
    rw [Function.iterate_succ_apply]
    exact ih _ (oddPred_pos h2) (by have := stripLen_succ h2; omega)

/-! Ancestor words -/

/-- The inverse multipliers of positive ancestors of `x` with at most `e` even steps. -/
def AncSet (e x : ℕ) : Set ℝ :=
  {c | ∃ (V : List Bool) (a : ℕ), 0 < a ∧ Realizes a V ∧
    collatzT^[V.length] a = x ∧ V.count false ≤ e ∧ c = wordMultiplier V}

theorem realizes_snoc {a : ℕ} {V : List Bool} {b : Bool} :
    Realizes a (V ++ [b]) ↔
      Realizes a V ∧ (collatzT^[V.length] a % 2 = 1 ↔ b = true) := by
  constructor
  · intro h
    refine ⟨fun i hi => ?_, ?_⟩
    · have := h i (by simp; omega)
      simpa [List.getElem_append_left hi] using this
    · have := h V.length (by simp)
      simpa using this
  · rintro ⟨h1, h2⟩ i hi
    by_cases hlt : i < V.length
    · simpa [List.getElem_append_left hlt] using h1 i hlt
    · have : i = V.length := by simp at hi; omega
      subst this
      simpa using h2

theorem wordMultiplier_snoc (V : List Bool) (b : Bool) :
    wordMultiplier (V ++ [b]) = (if b then 3 / 2 else 1 / 2) * wordMultiplier V := by
  unfold wordMultiplier
  cases b <;> simp [List.count_append, pow_succ] <;> field_simp

theorem anc_nil {e x : ℕ} (hx : 0 < x) : (1 : ℝ) ∈ AncSet e x :=
  ⟨[], x, hx, fun i hi => by simp at hi, rfl, by simp, by simp [wordMultiplier]⟩

theorem anc_odd {e x : ℕ} {c : ℝ} (hx : x % 3 = 2) (hc : c ∈ AncSet e (oddPred x)) :
    3 / 2 * c ∈ AncSet e x := by
  obtain ⟨V, a, ha, hV, hT, hcnt, rfl⟩ := hc
  have hodd : oddPred x % 2 = 1 := by unfold oddPred; omega
  refine ⟨V ++ [true], a, ha, ?_, ?_, ?_, ?_⟩
  · rw [realizes_snoc]; exact ⟨hV, by rw [hT]; simp [hodd]⟩
  · rw [List.length_append, List.length_singleton, Function.iterate_succ_apply', hT,
      collatzT_of_odd hodd]
    unfold oddPred; omega
  · simpa [List.count_append] using hcnt
  · rw [wordMultiplier_snoc]; simp

theorem anc_even {e x : ℕ} {c : ℝ} (hc : c ∈ AncSet e (2 * x)) :
    1 / 2 * c ∈ AncSet (e + 1) x := by
  obtain ⟨V, a, ha, hV, hT, hcnt, rfl⟩ := hc
  have heven : (2 * x) % 2 = 0 := by omega
  refine ⟨V ++ [false], a, ha, ?_, ?_, ?_, ?_⟩
  · rw [realizes_snoc]; exact ⟨hV, by rw [hT]; simp [heven]⟩
  · rw [List.length_append, List.length_singleton, Function.iterate_succ_apply', hT,
      collatzT_of_even heven]
    omega
  · simpa [List.count_append] using hcnt
  · rw [wordMultiplier_snoc]; simp

theorem anc_mono {e e' x : ℕ} (h : e ≤ e') {c : ℝ} (hc : c ∈ AncSet e x) : c ∈ AncSet e' x := by
  obtain ⟨V, a, ha, hV, hT, hcnt, hc⟩ := hc
  exact ⟨V, a, ha, hV, hT, by omega, hc⟩

theorem anc_cases {e x : ℕ} {c : ℝ} (hc : c ∈ AncSet e x) :
    c = 1 ∨ (x % 3 = 2 ∧ ∃ c' ∈ AncSet e (oddPred x), c = 3 / 2 * c') ∨
      (∃ e', e = e' + 1 ∧ ∃ c' ∈ AncSet e' (2 * x), c = 1 / 2 * c') := by
  obtain ⟨V, a, ha, hV, hT, hcnt, rfl⟩ := hc
  rcases List.eq_nil_or_concat V with rfl | ⟨L, b, hLb⟩
  · left; simp [wordMultiplier]
  · rw [List.concat_eq_append] at hLb
    subst hLb
    right
    obtain ⟨hL, hb⟩ := realizes_snoc.mp hV
    rw [List.length_append, List.length_singleton, Function.iterate_succ_apply'] at hT
    have hw : 0 < collatzT^[L.length] a := iterate_pos ha _
    cases b
    · right
      have heven : collatzT^[L.length] a % 2 = 0 := by simpa using hb
      rw [collatzT_of_even heven] at hT
      refine ⟨e - 1, ?_, wordMultiplier L, ⟨L, a, ha, hL, ?_, ?_, rfl⟩, ?_⟩
      · simp [List.count_append] at hcnt; omega
      · omega
      · simp [List.count_append] at hcnt; omega
      · rw [wordMultiplier_snoc]; simp
    · left
      have hodd : collatzT^[L.length] a % 2 = 1 := by simpa using hb
      rw [collatzT_of_odd hodd] at hT
      have hx : x % 3 = 2 := by omega
      refine ⟨hx, wordMultiplier L, ⟨L, a, ha, hL, ?_, ?_, rfl⟩, ?_⟩
      · unfold oddPred; omega
      · simpa [List.count_append] using hcnt
      · rw [wordMultiplier_snoc]; simp

/-! Upper bounds by the number of even steps -/

theorem multiplier_eq (a e : ℕ) : multiplier a e = (3 / 2 : ℝ) ^ a / 2 ^ e := by
  unfold multiplier; rw [div_pow, pow_add]; field_simp

theorem one_le_pow32 (n : ℕ) : (1 : ℝ) ≤ (3 / 2) ^ n := one_le_pow₀ (by norm_num)

theorem bound0 : ∀ n y, stripLen y = n → ∀ c ∈ AncSet 0 y, c ≤ (3 / 2 : ℝ) ^ n := by
  intro n
  induction n with
  | zero =>
    intro y hy c hc
    rcases anc_cases hc with rfl | ⟨h3, _⟩ | ⟨e', he', _⟩
    · simp
    · have := stripLen_succ h3; omega
    · omega
  | succ n ih =>
    intro y hy c hc
    have h2 := mod_of_stripLen hy
    rcases anc_cases hc with rfl | ⟨_, c', hc', rfl⟩ | ⟨e', he', _⟩
    · exact one_le_pow32 _
    · have := ih (oddPred y) (by have := stripLen_succ h2; omega) c' hc'
      rw [pow_succ]; linarith
    · omega

/-- The shape of the bound for at most one even step. -/
def Bd1 (y : ℕ) (c : ℝ) : Prop :=
  c ≤ (3 / 2 : ℝ) ^ stripLen y ∨
    (stripEnd y % 3 = 1 ∧
      c ≤ (3 / 2 : ℝ) ^ (stripLen y + stripLen (2 * stripEnd y)) / 2)

theorem even1 {y : ℕ} {c : ℝ} (hc : c ∈ AncSet 0 (2 * y)) : Bd1 y (1 / 2 * c) := by
  have hb := bound0 _ (2 * y) rfl c hc
  have h1 := one_le_pow32 (stripLen y)
  unfold Bd1
  have hm : y % 3 = 0 ∨ y % 3 = 1 ∨ y % 3 = 2 := by omega
  rcases hm with hm | hm | hm
  · left
    rw [stripLen_zero (by omega : (2 * y) % 3 ≠ 2)] at hb
    simp at hb
    linarith
  · right
    refine ⟨by rw [stripEnd_of (by omega)]; exact hm, ?_⟩
    rw [stripEnd_of (by omega : y % 3 ≠ 2), stripLen_zero (by omega : y % 3 ≠ 2)]
    simp only [zero_add]
    linarith
  · left
    rw [stripLen_zero (by omega : (2 * y) % 3 ≠ 2)] at hb
    simp at hb
    linarith

theorem bound1 : ∀ n y, stripLen y = n → ∀ c ∈ AncSet 1 y, Bd1 y c := by
  intro n
  induction n with
  | zero =>
    intro y hy c hc
    have h2 : y % 3 ≠ 2 := fun h2 => by have := stripLen_succ h2; omega
    rcases anc_cases hc with rfl | ⟨h3, _⟩ | ⟨e', he', c', hc', rfl⟩
    · left; rw [hy]; simp
    · exact absurd h3 h2
    · obtain rfl : e' = 0 := by omega
      exact even1 hc'
  | succ n ih =>
    intro y hy c hc
    have h2 := mod_of_stripLen hy
    rcases anc_cases hc with rfl | ⟨_, c', hc', rfl⟩ | ⟨e', he', c', hc', rfl⟩
    · left; exact one_le_pow32 _
    · have h4 := ih (oddPred y) (by have := stripLen_succ h2; omega) c' hc'
      unfold Bd1 at h4 ⊢
      rw [stripLen_succ h2, stripEnd_succ h2]
      rcases h4 with h4 | ⟨h5, h4⟩
      · left; rw [pow_succ]; linarith
      · right
        refine ⟨h5, ?_⟩
        rw [show stripLen (oddPred y) + 1 + stripLen (2 * stripEnd (oddPred y)) =
          (stripLen (oddPred y) + stripLen (2 * stripEnd (oddPred y))) + 1 by ring, pow_succ]
        linarith
    · obtain rfl : e' = 0 := by omega
      exact even1 hc'

theorem stripLen_four {y : ℕ} (h : y % 3 = 2) (hk : 2 ≤ stripLen y) : stripLen (4 * y) = 1 := by
  have h1 := stripLen_succ h
  obtain ⟨n, hn⟩ : ∃ n, stripLen (oddPred y) = n + 1 := ⟨stripLen (oddPred y) - 1, by omega⟩
  have h2 := mod_of_stripLen hn
  have h9 : y % 9 = 8 := by unfold oddPred at h2; omega
  have h4 : (4 * y) % 3 = 2 := by omega
  rw [stripLen_succ h4, stripLen_zero (by unfold oddPred; omega)]

/-- The shape of the bound for at most two even steps. -/
def Bd2 (y : ℕ) (c : ℝ) : Prop :=
  c ≤ (3 / 2 : ℝ) ^ stripLen y ∨
    (stripEnd y % 3 = 1 ∧
      c ≤ (3 / 2 : ℝ) ^ (stripLen y + stripLen (2 * stripEnd y)) / 2) ∨
    (stripEnd y % 3 = 1 ∧ stripEnd (2 * stripEnd y) % 3 = 1 ∧
      c ≤ (3 / 2 : ℝ) ^ (stripLen y + stripLen (2 * stripEnd y) +
        stripLen (2 * stripEnd (2 * stripEnd y))) / 4) ∨
    (1 ≤ stripLen y ∧
      c ≤ (3 / 2 : ℝ) ^ (stripLen y - 1 + stripLen (4 * oddPred^[stripLen y - 1] y)) / 4)

theorem even2 {y : ℕ} {c : ℝ} (hc : c ∈ AncSet 1 (2 * y)) : Bd2 y (1 / 2 * c) := by
  have hb := bound1 _ (2 * y) rfl c hc
  have h1 := one_le_pow32 (stripLen y)
  unfold Bd1 at hb
  unfold Bd2
  have hm : y % 3 = 0 ∨ y % 3 = 1 ∨ y % 3 = 2 := by omega
  rcases hm with hm | hm | hm
  · left
    have e0 := stripLen_zero (by omega : (2 * y) % 3 ≠ 2)
    have e1 := stripEnd_of (by omega : (2 * y) % 3 ≠ 2)
    rw [e0] at hb
    rcases hb with hb | ⟨hb, -⟩
    · simp at hb; linarith
    · rw [e1] at hb; omega
  · have e0 := stripLen_zero (by omega : y % 3 ≠ 2)
    have e1 := stripEnd_of (by omega : y % 3 ≠ 2)
    rcases hb with hb | ⟨hb, hb'⟩
    · right; left
      refine ⟨by rw [e1]; exact hm, ?_⟩
      rw [e1, e0]; simp only [zero_add]; linarith
    · right; right; left
      refine ⟨by rw [e1]; exact hm, by rw [e1]; exact hb, ?_⟩
      rw [e1, e0]; simp only [zero_add]
      linarith
  · have e0 := stripLen_zero (by omega : (2 * y) % 3 ≠ 2)
    have e1 := stripEnd_of (by omega : (2 * y) % 3 ≠ 2)
    obtain ⟨n, hn⟩ : ∃ n, stripLen y = n + 1 := by
      have := stripLen_succ hm; exact ⟨stripLen (oddPred y), this⟩
    rcases hb with hb | ⟨-, hb'⟩
    · left
      rw [e0] at hb
      simp at hb; linarith
    · rw [e1, e0, show 2 * (2 * y) = 4 * y by ring] at hb'
      simp only [zero_add] at hb'
      by_cases hk : 2 ≤ stripLen y
      · left
        rw [stripLen_four hm hk] at hb'
        have : (3 / 2 : ℝ) ^ 1 ≤ (3 / 2) ^ stripLen y := pow_le_pow_right₀ (by norm_num) (by omega)
        norm_num at hb' this
        linarith
      · right; right; right
        have hk1 : stripLen y = 1 := by omega
        refine ⟨by omega, ?_⟩
        rw [hk1]
        simp only [Nat.sub_self, Function.iterate_zero, id_eq, zero_add]
        linarith

theorem bound2 : ∀ n y, stripLen y = n → ∀ c ∈ AncSet 2 y, Bd2 y c := by
  intro n
  induction n with
  | zero =>
    intro y hy c hc
    have h2 : y % 3 ≠ 2 := fun h2 => by have := stripLen_succ h2; omega
    rcases anc_cases hc with rfl | ⟨h3, _⟩ | ⟨e', he', c', hc', rfl⟩
    · left; rw [hy]; simp
    · exact absurd h3 h2
    · obtain rfl : e' = 1 := by omega
      exact even2 hc'
  | succ n ih =>
    intro y hy c hc
    have h2 := mod_of_stripLen hy
    rcases anc_cases hc with rfl | ⟨_, c', hc', rfl⟩ | ⟨e', he', c', hc', rfl⟩
    · left; exact one_le_pow32 _
    · have h4 := ih (oddPred y) (by have := stripLen_succ h2; omega) c' hc'
      have hs := stripLen_succ h2
      have he := stripEnd_succ h2
      unfold Bd2 at h4 ⊢
      rw [hs, he]
      rcases h4 with h4 | ⟨h5, h4⟩ | ⟨h5, h6, h4⟩ | ⟨h5, h4⟩
      · left; rw [pow_succ]; linarith
      · right; left
        refine ⟨h5, ?_⟩
        rw [show stripLen (oddPred y) + 1 + stripLen (2 * stripEnd (oddPred y)) =
          (stripLen (oddPred y) + stripLen (2 * stripEnd (oddPred y))) + 1 by ring, pow_succ]
        linarith
      · right; right; left
        refine ⟨h5, h6, ?_⟩
        rw [show stripLen (oddPred y) + 1 + stripLen (2 * stripEnd (oddPred y)) +
            stripLen (2 * stripEnd (2 * stripEnd (oddPred y))) =
          (stripLen (oddPred y) + stripLen (2 * stripEnd (oddPred y)) +
            stripLen (2 * stripEnd (2 * stripEnd (oddPred y)))) + 1 by ring, pow_succ]
        linarith
      · right; right; right
        obtain ⟨m, hm⟩ : ∃ m, stripLen (oddPred y) = m + 1 := ⟨stripLen (oddPred y) - 1, by omega⟩
        refine ⟨by omega, ?_⟩
        rw [hm] at h4 ⊢
        simp only [Nat.add_sub_cancel] at h4 ⊢
        rw [Function.iterate_succ_apply]
        rw [show m + 1 + stripLen (4 * oddPred^[m] (oddPred y)) =
          (m + stripLen (4 * oddPred^[m] (oddPred y))) + 1 by ring, pow_succ]
        linarith
    · obtain rfl : e' = 1 := by omega
      exact even2 hc'

/-! The candidates are attained -/

theorem oddrun_mem : ∀ (j y : ℕ) (c : ℝ) (e : ℕ), 0 < y → j ≤ stripLen y →
    c ∈ AncSet e (oddPred^[j] y) → (3 / 2 : ℝ) ^ j * c ∈ AncSet e y := by
  intro j
  induction j with
  | zero => intro y c e _ _ hc; simpa using hc
  | succ j ih =>
    intro y c e hy hj hc
    obtain ⟨n, hn⟩ : ∃ n, stripLen y = n + 1 := ⟨stripLen y - 1, by omega⟩
    have h2 := mod_of_stripLen hn
    rw [Function.iterate_succ_apply] at hc
    have h3 := ih (oddPred y) c e (oddPred_pos h2) (by have := stripLen_succ h2; omega) hc
    have h4 := anc_odd h2 h3
    convert h4 using 1
    rw [pow_succ]; ring

theorem strip_mem {e z : ℕ} (hz : 0 < z) : (3 / 2 : ℝ) ^ stripLen z ∈ AncSet e z := by
  have := oddrun_mem (stripLen z) z 1 e hz le_rfl (anc_nil (stripEnd_pos _ z hz rfl))
  simpa using this

theorem cand1_mem {x : ℕ} (hx : 0 < x) : multiplier (stripLen x) 0 ∈ AncSet 2 x := by
  rw [multiplier_eq]; simpa using strip_mem hx

theorem cand2_mem {x : ℕ} (hx : 0 < x) :
    multiplier (stripLen x + stripLen (2 * stripEnd x)) 1 ∈ AncSet 2 x := by
  have hs := stripEnd_pos _ x hx rfl
  have h1 := strip_mem (e := 0) (by omega : 0 < 2 * stripEnd x)
  have h2 := anc_even h1
  have h3 := oddrun_mem (stripLen x) x _ 1 hx le_rfl h2
  have h4 := anc_mono (by omega : 1 ≤ 2) h3
  convert h4 using 1
  rw [multiplier_eq, pow_add]; ring

theorem cand3_mem {x : ℕ} (hx : 0 < x) :
    multiplier (stripLen x + stripLen (2 * stripEnd x) +
      stripLen (2 * stripEnd (2 * stripEnd x))) 2 ∈ AncSet 2 x := by
  have hs := stripEnd_pos _ x hx rfl
  have hs2 := stripEnd_pos _ (2 * stripEnd x) (by omega) rfl
  have h1 := strip_mem (e := 0) (by omega : 0 < 2 * stripEnd (2 * stripEnd x))
  have h2 := anc_even h1
  have h3 := oddrun_mem (stripLen (2 * stripEnd x)) (2 * stripEnd x) _ 1 (by omega) le_rfl h2
  have h4 := anc_even h3
  have h5 := oddrun_mem (stripLen x) x _ 2 hx le_rfl h4
  convert h5 using 1
  rw [multiplier_eq, pow_add, pow_add]; ring

theorem cand4_mem {x : ℕ} (hx : 0 < x) (hk : 1 ≤ stripLen x) :
    multiplier (stripLen x - 1 + stripLen (4 * oddPred^[stripLen x - 1] x)) 2 ∈ AncSet 2 x := by
  have hw := oddPred_iterate_pos (stripLen x - 1) x hx (by omega)
  have h1 := strip_mem (e := 0) (by omega : 0 < 4 * oddPred^[stripLen x - 1] x)
  rw [show 4 * oddPred^[stripLen x - 1] x = 2 * (2 * oddPred^[stripLen x - 1] x) by ring] at h1
  have h2 := anc_even h1
  have h3 := anc_even h2
  have h4 := oddrun_mem (stripLen x - 1) x _ 2 hx (by omega) h3
  convert h4 using 1
  rw [multiplier_eq, pow_add]
  rw [show 2 * (2 * oddPred^[stripLen x - 1] x) = 4 * oddPred^[stripLen x - 1] x by ring]
  ring

theorem candidates_mem {x : ℕ} (hx : 0 < x) {c : ℝ} (hc : c ∈ candidates x) :
    c ∈ AncSet 2 x := by
  rcases hc with rfl | ⟨-, rfl⟩ | ⟨-, -, rfl⟩ | ⟨hk, rfl⟩
  · exact cand1_mem hx
  · exact cand2_mem hx
  · exact cand3_mem hx
  · exact cand4_mem hx hk

theorem le_candidate {x : ℕ} {c : ℝ} (hc : Bd2 x c) : ∃ d ∈ candidates x, c ≤ d := by
  rcases hc with h | ⟨h1, h⟩ | ⟨h1, h2, h⟩ | ⟨h1, h⟩
  · exact ⟨_, Or.inl rfl, by rw [multiplier_eq]; simpa using h⟩
  · exact ⟨_, Or.inr (Or.inl ⟨h1, rfl⟩), by rw [multiplier_eq]; simpa using h⟩
  · exact ⟨_, Or.inr (Or.inr (Or.inl ⟨h1, h2, rfl⟩)), by rw [multiplier_eq]; norm_num; linarith⟩
  · exact ⟨_, Or.inr (Or.inr (Or.inr ⟨h1, rfl⟩)), by rw [multiplier_eq]; norm_num; linarith⟩

theorem strip_holds : strip := by
  intro x hx
  have hfin : (candidates x).Finite := by
    refine Set.Finite.subset (Set.toFinite {multiplier (stripLen x) 0,
      multiplier (stripLen x + stripLen (2 * stripEnd x)) 1,
      multiplier (stripLen x + stripLen (2 * stripEnd x) +
        stripLen (2 * stripEnd (2 * stripEnd x))) 2,
      multiplier (stripLen x - 1 + stripLen (4 * oddPred^[stripLen x - 1] x)) 2}) ?_
    rintro c (h | ⟨-, h⟩ | ⟨-, -, h⟩ | ⟨-, h⟩) <;> simp [h]
  obtain ⟨g, hg, hgmax⟩ := Set.exists_max_image (candidates x) id hfin ⟨_, Or.inl rfl⟩
  refine ⟨g, ⟨candidates_mem hx hg, fun c hc => ?_⟩, ⟨hg, fun c hc => hgmax c hc⟩⟩
  obtain ⟨d, hd, hcd⟩ := le_candidate (bound2 _ x rfl c hc)
  exact hcd.trans (hgmax d hd)

theorem claim : statement :=
  ⟨ancestorFloor_holds, inheritedShortening_holds, strip_holds⟩

end Collatz.L8390
