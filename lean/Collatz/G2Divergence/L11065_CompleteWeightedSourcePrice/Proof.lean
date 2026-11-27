/-
Collatz/G2Divergence/L11065_CompleteWeightedSourcePrice/Proof.lean -- proof of
claim L11065.

Wiki claim: wiki/theory/g2_divergence/L11065_complete_weighted_source_price
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Divisibility: the vanishing window `E_k = 0` for `h < k < ℓ` is the
  hypothesis of claim L4796's `vanish_dvd`, which gives
  `b^(ℓ-h-1) ∣ S_(h+1)`.
* Real solution: `S_(h+1) = ξ r^(h+1) B(x) - (M/a) ∑_i β_i T_(h+1-i)` with
  `T_n` the tail series (`S_decomp`, from `y_eq_xi`), and the tail sum
  reindexes to `∑_k E_(h+1+k) x^k` (`sum_tail_eq`).
* Tail charge: the first `K` terms vanish and each later `E_k` lies in
  `[-β⁻, β⁺]` (`convE_bounds`), so `(M/a) ∑ ...` lies in
  `c x^K [-β⁻, β⁺]` (`tail_bounds`), which gives the plain and the centered
  real bounds with `Q = max(β⁺, β⁻)`, `β⁺ + β⁻ = ‖B‖₁`, `β⁺ - β⁻ = B(1)`
  (`part_main`).
* Prices: dividing by `b^K` turns the bounds into the two stated prices; an
  integer multiple of `b^K` of absolute value below `b^K` is zero.
* Counterexample: the unique integral path `y_0 = 1` (`exY`, `exE`), the row
  `B = -2 - X + X^2 + X^3 - X^4 + 3 X^5`; the contact, Hankel, `A_5` and
  `S_6 = -32` facts by kernel evaluation, `q = -420` by evaluation, and
  `ξ < 512/315` from the first thirteen digits and a geometric tail bound
  (`ex_xi`).
-/
import Collatz.G2Divergence.L11065_CompleteWeightedSourcePrice.Statement
import Collatz.G2Divergence.L4796_OriginalStatePairing.Proof

namespace Collatz.L11065

open Collatz.L4796

open Finset

/-- `∑_(β_i>0) β_i` over `i ≤ h`, as `∑ max(β_i, 0)`. -/
noncomputable def posP (h : ℕ) (β : ℕ → ℤ) : ℝ :=
  ∑ i ∈ range (h + 1), max (β i : ℝ) 0

/-- `-∑_(β_i<0) β_i` over `i ≤ h`, as `∑ max(-β_i, 0)`. -/
noncomputable def negP (h : ℕ) (β : ℕ → ℤ) : ℝ :=
  ∑ i ∈ range (h + 1), max (-(β i : ℝ)) 0

lemma qMax_eq (h : ℕ) (β : ℕ → ℤ) : qMax h β = max (posP h β) (negP h β) := by
  unfold qMax posP negP
  rw [Finset.sum_filter, Finset.sum_filter, ← Finset.sum_neg_distrib]
  congr 1
  · refine Finset.sum_congr rfl fun i _ => ?_
    by_cases hi : 0 < β i
    · have : (0 : ℝ) < β i := by exact_mod_cast hi
      simp [hi, this.le]
    · have : (β i : ℝ) ≤ 0 := by exact_mod_cast not_lt.1 hi
      simp [hi, this]
  · refine Finset.sum_congr rfl fun i _ => ?_
    by_cases hi : β i < 0
    · have : (β i : ℝ) < 0 := by exact_mod_cast hi
      simp [hi, this.le]
    · have : (0 : ℝ) ≤ β i := by exact_mod_cast not_lt.1 hi
      simp [hi, this]

lemma pos_sub_neg (h : ℕ) (β : ℕ → ℤ) :
    posP h β - negP h β = ∑ i ∈ range (h + 1), (β i : ℝ) := by
  unfold posP negP
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  rcases le_total (β i : ℝ) 0 with hi | hi
  · simp [hi, neg_nonneg.2 hi]
  · simp [hi, neg_nonpos.2 hi]

lemma pos_add_neg (h : ℕ) (β : ℕ → ℤ) :
    posP h β + negP h β = normOne h β := by
  unfold posP negP normOne
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  exact max_zero_add_max_neg_zero_eq_abs_self _

lemma posP_nonneg (h : ℕ) (β : ℕ → ℤ) : 0 ≤ posP h β :=
  Finset.sum_nonneg fun _ _ => le_max_right _ _

lemma negP_nonneg (h : ℕ) (β : ℕ → ℤ) : 0 ≤ negP h β :=
  Finset.sum_nonneg fun _ _ => le_max_right _ _

lemma convE_bounds {h n : ℕ} {β : ℕ → ℤ} {e : ℕ → ℕ} (he : ∀ n, e n ≤ 1) (hn : h ≤ n) :
    -negP h β ≤ (convE h β e n : ℝ) ∧ (convE h β e n : ℝ) ≤ posP h β := by
  rw [convE_of_ge hn]
  push_cast
  unfold posP negP
  rw [← Finset.sum_neg_distrib]
  constructor
  · refine Finset.sum_le_sum fun i _ => ?_
    rcases (by have := he (n - i); omega : e (n - i) = 0 ∨ e (n - i) = 1) with h0 | h0
    · simp [h0]
    · simp only [h0, Nat.cast_one, mul_one]
      linarith [le_max_left (-(β i : ℝ)) 0]
  · refine Finset.sum_le_sum fun i _ => ?_
    rcases (by have := he (n - i); omega : e (n - i) = 0 ∨ e (n - i) = 1) with h0 | h0
    · simp [h0]
    · simp only [h0, Nat.cast_one, mul_one]
      exact le_max_left _ _

lemma convE_abs_le {h n : ℕ} {β : ℕ → ℤ} {e : ℕ → ℕ} (he : ∀ n, e n ≤ 1) (hn : h ≤ n) :
    |(convE h β e n : ℝ)| ≤ posP h β + negP h β := by
  obtain ⟨h1, h2⟩ := convE_bounds (β := β) he hn
  have := posP_nonneg h β
  have := negP_nonneg h β
  rw [abs_le]; constructor <;> linarith

lemma sum_tail_eq {x : ℝ} (hx0 : 0 ≤ x) (hx1 : x < 1) {e : ℕ → ℕ} (he : ∀ n, e n ≤ 1)
    (h : ℕ) (β : ℕ → ℤ) :
    ∑ i ∈ range (h + 1), (β i : ℝ) * tailT x e (h + 1 - i)
      = ∑' k, (convE h β e (h + 1 + k) : ℝ) * x ^ k := by
  unfold tailT
  simp_rw [← tsum_mul_left]
  rw [← Summable.tsum_finsetSum (fun i _ => (summable_tail hx0 hx1 he _).mul_left _)]
  refine tsum_congr fun k => ?_
  rw [convE_of_ge (by omega)]
  push_cast
  rw [Finset.sum_mul]
  refine Finset.sum_congr rfl fun i hi => ?_
  have hi' : i ≤ h := by have := Finset.mem_range.1 hi; omega
  rw [show h + 1 + k - i = h + 1 - i + k by omega]
  ring

lemma summable_E {x : ℝ} (hx0 : 0 ≤ x) (hx1 : x < 1) {e : ℕ → ℕ} (he : ∀ n, e n ≤ 1)
    (h : ℕ) (β : ℕ → ℤ) (s : ℕ) (hs : h ≤ s) :
    Summable (fun k => (convE h β e (s + k) : ℝ) * x ^ k) := by
  refine Summable.of_norm_bounded
    ((summable_geometric_of_lt_one hx0 hx1).mul_left (posP h β + negP h β)) fun k => ?_
  rw [norm_mul, norm_pow, Real.norm_of_nonneg hx0, Real.norm_eq_abs]
  exact mul_le_mul_of_nonneg_right (convE_abs_le he (by omega)) (by positivity)

lemma tail_bounds {a b M : ℕ} (hba : b < a) (hM : 0 < M) {e : ℕ → ℕ} (he : ∀ n, e n ≤ 1)
    (h ℓ : ℕ) (β : ℕ → ℤ) (hℓ : h + 1 ≤ ℓ)
    (hE : ∀ k, h < k → k < ℓ → convE h β e k = 0) :
    -(((M : ℝ) / (a - b)) * ((b : ℝ) / a) ^ (ℓ - h - 1) * negP h β)
        ≤ (M : ℝ) / a * ∑ i ∈ range (h + 1), (β i : ℝ) * tailT ((b : ℝ) / a) e (h + 1 - i) ∧
      (M : ℝ) / a * ∑ i ∈ range (h + 1), (β i : ℝ) * tailT ((b : ℝ) / a) e (h + 1 - i)
        ≤ ((M : ℝ) / (a - b)) * ((b : ℝ) / a) ^ (ℓ - h - 1) * posP h β := by
  have ha0 : (0 : ℝ) < a := by exact_mod_cast (by omega : 0 < a)
  have hM0 : (0 : ℝ) < M := by exact_mod_cast hM
  have hab : (0 : ℝ) < (a : ℝ) - b := by
    have : (b : ℝ) < a := by exact_mod_cast hba
    linarith
  have hx0 : 0 ≤ (b : ℝ) / a := by positivity
  have hx1 : (b : ℝ) / a < 1 := by
    rw [div_lt_one ha0]; exact_mod_cast hba
  set x : ℝ := (b : ℝ) / a with hx
  set K := ℓ - h - 1 with hK
  have hℓK : h + 1 + K = ℓ := by omega
  rw [sum_tail_eq hx0 hx1 he]
  set f : ℕ → ℝ := fun k => (convE h β e (h + 1 + k) : ℝ) * x ^ k with hf
  have hfs : Summable f := summable_E hx0 hx1 he h β (h + 1) (by omega)
  have hsplit := hfs.sum_add_tsum_nat_add K
  have hzero : ∑ i ∈ range K, f i = 0 := by
    refine Finset.sum_eq_zero fun i hi => ?_
    have := Finset.mem_range.1 hi
    simp only [hf]
    rw [hE (h + 1 + i) (by omega) (by omega)]; simp
  rw [hzero, zero_add] at hsplit
  have hg : ∀ j, f (j + K) = x ^ K * ((convE h β e (ℓ + j) : ℝ) * x ^ j) := by
    intro j
    simp only [hf]
    rw [show h + 1 + (j + K) = ℓ + j by omega, pow_add]; ring
  have hgs : Summable (fun j => (convE h β e (ℓ + j) : ℝ) * x ^ j) :=
    summable_E hx0 hx1 he h β ℓ (by omega)
  have hsum : ∑' k, f k = x ^ K * ∑' j, (convE h β e (ℓ + j) : ℝ) * x ^ j := by
    rw [← hsplit, ← tsum_mul_left]
    exact tsum_congr hg
  have hgeo : Summable (fun j : ℕ => x ^ j) := summable_geometric_of_lt_one hx0 hx1
  have hup : ∑' j, (convE h β e (ℓ + j) : ℝ) * x ^ j ≤ posP h β * (1 - x)⁻¹ := by
    have := hgs.tsum_le_tsum (g := fun j => posP h β * x ^ j) (fun j => ?_)
      (hgeo.mul_left _)
    · rw [tsum_mul_left, tsum_geometric_of_lt_one hx0 hx1] at this
      exact this
    · exact mul_le_mul_of_nonneg_right (convE_bounds (β := β) he (by omega)).2
        (by positivity)
  have hlo : -(negP h β * (1 - x)⁻¹) ≤ ∑' j, (convE h β e (ℓ + j) : ℝ) * x ^ j := by
    have := (hgeo.mul_left (-negP h β)).tsum_le_tsum (g := fun j => (convE h β e (ℓ + j) : ℝ) * x ^ j)
      (fun j => ?_) hgs
    · rw [tsum_mul_left, tsum_geometric_of_lt_one hx0 hx1] at this
      linarith
    · exact mul_le_mul_of_nonneg_right (convE_bounds (β := β) he (by omega)).1
        (by positivity)
  rw [hsum]
  have hxK : 0 ≤ x ^ K := by positivity
  have hc : (M : ℝ) / a * (1 - x)⁻¹ = (M : ℝ) / (a - b) := by
    rw [hx]; field_simp
  have hMa : 0 ≤ (M : ℝ) / a := by positivity
  constructor
  · calc -((M : ℝ) / (a - b) * x ^ K * negP h β)
        = (M : ℝ) / a * (x ^ K * (-(negP h β * (1 - x)⁻¹))) := by
          rw [← hc]; ring
      _ ≤ _ := by gcongr
  · calc (M : ℝ) / a * (x ^ K * ∑' j, (convE h β e (ℓ + j) : ℝ) * x ^ j)
        ≤ (M : ℝ) / a * (x ^ K * (posP h β * (1 - x)⁻¹)) := by gcongr
      _ = _ := by rw [← hc]; ring

lemma xi_nonneg {a b M : ℕ} (hba : b < a) (hb0 : 0 < b) (hM : 0 < M)
    {y : ℕ → ℤ} {e : ℕ → ℕ} (hp : ∀ n, IsPath a b M y e n) (hpos : ∀ n, 0 < y n) :
    0 ≤ xiReal a b M y e := by
  have ha0 : (0 : ℝ) < a := by exact_mod_cast (by omega : 0 < a)
  have hM0 : (0 : ℝ) < M := by exact_mod_cast hM
  have hx0 : 0 ≤ (b : ℝ) / a := by positivity
  have hx1 : (b : ℝ) / a < 1 := by
    rw [div_lt_one ha0]; exact_mod_cast hba
  have he : ∀ n, e n ≤ 1 := fun n => (hp (n + 1) n (by omega)).1
  have h0 : (0 : ℝ) < y 0 := by exact_mod_cast hpos 0
  have h1 := (tailT_bounds hx0 hx1 he 0).1
  have : xiReal a b M y e = y 0 + (M : ℝ) / a * tailT ((b : ℝ) / a) e 0 := by
    unfold xiReal tailT; simp
  rw [this]
  have : 0 ≤ (M : ℝ) / a * tailT ((b : ℝ) / a) e 0 := by positivity
  linarith

lemma S_decomp {a b M : ℕ} (hba : b < a) (hb0 : 0 < b)
    {y : ℕ → ℤ} {e : ℕ → ℕ} (hp : ∀ n, IsPath a b M y e n) (h : ℕ) (β : ℕ → ℤ) :
    (stateS h β y (h + 1) : ℝ)
      = xiReal a b M y e * ((a : ℝ) / b) ^ (h + 1)
            * Polynomial.aeval ((b : ℝ) / a) (polyB h β)
        - (M : ℝ) / a * ∑ i ∈ range (h + 1), (β i : ℝ) * tailT ((b : ℝ) / a) e (h + 1 - i) := by
  have ha0 : (0 : ℝ) < a := by exact_mod_cast (by omega : 0 < a)
  have hb0' : (0 : ℝ) < b := by exact_mod_cast hb0
  have hy := y_eq_xi hba hb0 hp
  have hRx : (a : ℝ) / b * ((b : ℝ) / a) = 1 := by field_simp
  unfold stateS
  push_cast
  rw [aeval_polyB, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i hi => ?_
  have hi' : i ≤ h := by have := Finset.mem_range.1 hi; omega
  rw [hy (h + 1 - i)]
  have h1 : ((a : ℝ) / b) ^ (h + 1 - i)
      = ((a : ℝ) / b) ^ (h + 1) * ((b : ℝ) / a) ^ i := by
    have h2 : ((a : ℝ) / b) ^ (h + 1) = ((a : ℝ) / b) ^ (h + 1 - i) * ((a : ℝ) / b) ^ i := by
      rw [← pow_add]; congr 1; omega
    rw [h2, mul_assoc, ← mul_pow, hRx, one_pow, mul_one]
  rw [h1]
  ring

lemma main_bounds {a b M : ℕ} (hba : b < a) (hb0 : 0 < b) (hM : 0 < M)
    {y : ℕ → ℤ} {e : ℕ → ℕ} (hp : ∀ n, IsPath a b M y e n)
    (h ℓ : ℕ) (β : ℕ → ℤ) (hℓ : h + 1 ≤ ℓ)
    (hE : ∀ k, h < k → k < ℓ → convE h β e k = 0) :
    ∃ τ : ℝ, (stateS h β y (h + 1) : ℝ)
        = xiReal a b M y e * ((a : ℝ) / b) ^ (h + 1)
            * Polynomial.aeval ((b : ℝ) / a) (polyB h β) - τ ∧
      -(((M : ℝ) / (a - b)) * ((b : ℝ) / a) ^ (ℓ - h - 1) * negP h β) ≤ τ ∧
      τ ≤ ((M : ℝ) / (a - b)) * ((b : ℝ) / a) ^ (ℓ - h - 1) * posP h β := by
  have he : ∀ n, e n ≤ 1 := fun n => (hp (n + 1) n (by omega)).1
  obtain ⟨h1, h2⟩ := tail_bounds hba hM he h ℓ β hℓ hE
  exact ⟨_, S_decomp hba hb0 hp h β, h1, h2⟩

lemma part_main {a b t M : ℕ} (hb : b = 2 ^ t) (hba : b < a) (ha : Odd a)
    (hM : 0 < M) {y : ℕ → ℤ} {e : ℕ → ℕ} (hp : ∀ n, IsPath a b M y e n)
    (hpos : ∀ n, 0 < y n) (h ℓ : ℕ) (β : ℕ → ℤ) (hℓ : h + 1 ≤ ℓ)
    (hE : ∀ k, h < k → k < ℓ → convE h β e k = 0) :
    (b : ℤ) ^ (ℓ - h - 1) ∣ stateS h β y (h + 1) ∧
      |(stateS h β y (h + 1) : ℝ)|
        ≤ xiReal a b M y e * ((a : ℝ) / b) ^ (h + 1)
              * |Polynomial.aeval ((b : ℝ) / a) (polyB h β)|
          + ((M : ℝ) / (a - b)) * ((b : ℝ) / a) ^ (ℓ - h - 1) * qMax h β ∧
    (xiReal a b M y e * a * |qVal a b h β| / (b : ℝ) ^ ℓ
        + ((M : ℝ) / (a - b)) * qMax h β / (a : ℝ) ^ (ℓ - h - 1) < 1 →
      stateS h β y (h + 1) = 0) ∧
    (|xiReal a b M y e * a * qVal a b h β / (b : ℝ) ^ ℓ
          - ((M : ℝ) / (a - b)) * Polynomial.aeval (1 : ℝ) (polyB h β)
              / (2 * (a : ℝ) ^ (ℓ - h - 1))|
        + ((M : ℝ) / (a - b)) * normOne h β / (2 * (a : ℝ) ^ (ℓ - h - 1)) < 1 →
      stateS h β y (h + 1) = 0) := by
  have hb0 : 0 < b := by rw [hb]; positivity
  have ha0 : (0 : ℝ) < a := by exact_mod_cast (by omega : 0 < a)
  have hb0' : (0 : ℝ) < b := by exact_mod_cast hb0
  have hM0 : (0 : ℝ) < M := by exact_mod_cast hM
  have hab : (0 : ℝ) < (a : ℝ) - b := by
    have : (b : ℝ) < a := by exact_mod_cast hba
    linarith
  have hdvd : (b : ℤ) ^ (ℓ - h - 1) ∣ stateS h β y (h + 1) :=
    vanish_dvd hb ha (hp ℓ) (by omega) hE
  have hξ := xi_nonneg hba hb0 hM hp hpos
  obtain ⟨τ, hS, hlo, hhi⟩ := main_bounds hba hb0 hM hp h ℓ β hℓ hE
  set ξ := xiReal a b M y e with hξdef
  set Bx : ℝ := Polynomial.aeval ((b : ℝ) / a) (polyB h β) with hBx
  set X : ℝ := ((M : ℝ) / (a - b)) * ((b : ℝ) / a) ^ (ℓ - h - 1) with hX
  set K := ℓ - h - 1 with hK
  have hX0 : 0 ≤ X := by positivity
  have hpn := posP_nonneg h β
  have hnn := negP_nonneg h β
  have hB1 : Polynomial.aeval (1 : ℝ) (polyB h β) = posP h β - negP h β := by
    rw [aeval_polyB, pos_sub_neg]; simp
  have hnorm := pos_add_neg h β
  have hP : |ξ * ((a : ℝ) / b) ^ (h + 1) * Bx| = ξ * ((a : ℝ) / b) ^ (h + 1) * |Bx| := by
    rw [abs_mul, abs_of_nonneg (by positivity : 0 ≤ ξ * ((a : ℝ) / b) ^ (h + 1))]
  have hτ : |τ| ≤ X * qMax h β := by
    rw [qMax_eq, abs_le]
    constructor
    · have := le_max_right (posP h β) (negP h β)
      have := le_max_left (posP h β) (negP h β)
      nlinarith
    · have := le_max_left (posP h β) (negP h β)
      nlinarith
  have hℓK : ℓ = h + 1 + K := by omega
  have hb1 : (b : ℤ) ^ K = (b : ℤ) ^ K := rfl
  have hfin : ∀ r : ℝ, |r| < (b : ℝ) ^ K → ∀ z : ℤ, (z : ℝ) = r → (b : ℤ) ^ K ∣ z → z = 0 := by
    intro r hr z hz hd
    refine Int.eq_zero_of_abs_lt_dvd hd ?_
    have : ((|z| : ℤ) : ℝ) < ((b : ℤ) ^ K : ℤ) := by
      push_cast; rw [hz]; exact hr
    exact_mod_cast this
  have h1 : |(stateS h β y (h + 1) : ℝ)|
      ≤ ξ * ((a : ℝ) / b) ^ (h + 1) * |Bx| + X * qMax h β := by
    rw [hS]
    calc |ξ * ((a : ℝ) / b) ^ (h + 1) * Bx - τ|
        ≤ |ξ * ((a : ℝ) / b) ^ (h + 1) * Bx| + |τ| := abs_sub _ _
      _ ≤ _ := by rw [hP]; linarith
  have hQ : ξ * a * |qVal a b h β| / (b : ℝ) ^ ℓ
        + ((M : ℝ) / (a - b)) * qMax h β / (a : ℝ) ^ K
      = (ξ * ((a : ℝ) / b) ^ (h + 1) * |Bx| + X * qMax h β) / (b : ℝ) ^ K := by
    unfold qVal
    rw [abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ (a : ℝ) ^ h), hℓK, hX, ← hBx,
      div_pow, div_pow]
    field_simp
    ring
  refine ⟨hdvd, h1, fun hlt => ?_, fun hlt => ?_⟩
  · rw [hQ, div_lt_one (by positivity)] at hlt
    exact hfin _ (lt_of_le_of_lt h1 hlt) _ rfl hdvd
  · -- centered price
    set Z : ℝ := ξ * a * qVal a b h β / (b : ℝ) ^ ℓ
        - ((M : ℝ) / (a - b)) * Polynomial.aeval (1 : ℝ) (polyB h β)
            / (2 * (a : ℝ) ^ K) with hZ
    have hZe : (b : ℝ) ^ K * Z
        = ξ * ((a : ℝ) / b) ^ (h + 1) * Bx - X * Polynomial.aeval (1 : ℝ) (polyB h β) / 2 := by
      rw [hZ]; unfold qVal; rw [hℓK, hX, ← hBx, div_pow, div_pow]
      field_simp
      ring
    have hWe : (b : ℝ) ^ K * (((M : ℝ) / (a - b)) * normOne h β / (2 * (a : ℝ) ^ K))
        = X * normOne h β / 2 := by
      rw [hX, div_pow]; field_simp
    have h3 : |(stateS h β y (h + 1) : ℝ)|
        ≤ |ξ * ((a : ℝ) / b) ^ (h + 1) * Bx - X * Polynomial.aeval (1 : ℝ) (polyB h β) / 2|
          + X * normOne h β / 2 := by
      rw [hS]
      have hτ2 : |τ - X * Polynomial.aeval (1 : ℝ) (polyB h β) / 2| ≤ X * normOne h β / 2 := by
        rw [abs_le, hB1, ← hnorm]
        constructor <;> nlinarith
      calc |ξ * ((a : ℝ) / b) ^ (h + 1) * Bx - τ|
          = |(ξ * ((a : ℝ) / b) ^ (h + 1) * Bx
                - X * Polynomial.aeval (1 : ℝ) (polyB h β) / 2)
              - (τ - X * Polynomial.aeval (1 : ℝ) (polyB h β) / 2)| := by ring_nf
        _ ≤ _ := abs_sub _ _
        _ ≤ _ := by linarith
    have hbK : (0 : ℝ) < (b : ℝ) ^ K := by positivity
    have : |ξ * ((a : ℝ) / b) ^ (h + 1) * Bx - X * Polynomial.aeval (1 : ℝ) (polyB h β) / 2|
          + X * normOne h β / 2
        = (b : ℝ) ^ K * (|Z|
          + ((M : ℝ) / (a - b)) * normOne h β / (2 * (a : ℝ) ^ K)) := by
      rw [mul_add, ← abs_of_pos hbK, ← abs_mul, abs_of_pos hbK, hZe, hWe]
    have hlt' : |Z| + ((M : ℝ) / (a - b)) * normOne h β / (2 * (a : ℝ) ^ K) < 1 := hlt
    have : |(stateS h β y (h + 1) : ℝ)| < (b : ℝ) ^ K := by
      calc _ ≤ _ := h3
        _ = _ := this
        _ < (b : ℝ) ^ K * 1 := by gcongr
        _ = _ := mul_one _
    exact hfin _ this _ rfl hdvd

/-- The state of the actual complete-digit source `y_0 = 1`, `2 y_(n+1) = 3 y_n + e_n`. -/
def exY : ℕ → ℤ
  | 0 => 1
  | n + 1 => (3 * exY n + exY n % 2) / 2

/-- The digits of the complete-digit source: `e_n = y_n mod 2`. -/
def exE (n : ℕ) : ℕ := (exY n % 2).toNat

/-- The coefficients of `B = -2 - X + X^2 + X^3 - X^4 + 3 X^5`. -/
def exB (i : ℕ) : ℤ := [-2, -1, 1, 1, -1, 3].getD i 0

lemma exY_pos (n : ℕ) : 0 < exY n := by
  induction n with
  | zero => simp [exY]
  | succ n ih => simp only [exY]; omega

lemma exE_le (n : ℕ) : exE n ≤ 1 := by
  unfold exE; omega

lemma exY_rec (n : ℕ) : (2 : ℤ) * exY (n + 1) = 3 * exY n + (exE n : ℤ) := by
  have h1 : (exE n : ℤ) = exY n % 2 := by unfold exE; omega
  rw [h1]; simp only [exY]; omega

lemma exPath (n : ℕ) : IsPath 3 2 1 exY exE n := by
  intro k _
  refine ⟨exE_le k, ?_⟩
  have := exY_rec k
  push_cast
  linarith

lemma exE_vals : (List.range 13).map exE = [1, 0, 1, 1, 0, 0, 0, 1, 1, 0, 1, 0, 0] := by
  decide +kernel

lemma ex_conv : ∀ k, 5 < k → k < 11 → convE 5 exB exE k = 0 := by
  intro k hk1 hk2
  interval_cases k <;> decide +kernel

lemma ex_hankel : ¬ (3 : ℤ) ∣ Matrix.det (Matrix.of fun i j : Fin 6 => (exE (i + j) : ℤ)) := by
  decide +kernel

lemma ex_E5 : ¬ (3 : ℤ) ∣ convE 5 exB exE 5 := by decide +kernel

lemma ex_S : stateS 5 exB exY 6 ≠ 0 := by decide +kernel

lemma ex_q : qVal 3 2 5 exB = -420 := by
  unfold qVal
  rw [aeval_polyB]
  simp [Finset.sum_range_succ, exB]
  norm_num

lemma ex_xi : xiReal 3 2 1 exY exE < 512 / 315 := by
  have hv : exE 0 = 1 ∧ exE 1 = 0 ∧ exE 2 = 1 ∧ exE 3 = 1 ∧ exE 4 = 0 ∧ exE 5 = 0 ∧
      exE 6 = 0 ∧ exE 7 = 1 ∧ exE 8 = 1 ∧ exE 9 = 0 ∧ exE 10 = 1 ∧ exE 11 = 0 ∧
      exE 12 = 0 := by decide +kernel
  obtain ⟨v0, v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12⟩ := hv
  have hx0 : (0 : ℝ) ≤ 2 / 3 := by norm_num
  have hx1 : (2 / 3 : ℝ) < 1 := by norm_num
  have he : ∀ n, exE n ≤ 1 := exE_le
  have hs : Summable (fun n => (exE n : ℝ) * (2 / 3 : ℝ) ^ n) := by
    simpa using summable_tail hx0 hx1 he 0
  have hsplit := hs.sum_add_tsum_nat_add 13
  have htail : ∑' n, (exE (n + 13) : ℝ) * (2 / 3 : ℝ) ^ (n + 13)
      ≤ ∑' n : ℕ, (2 / 3 : ℝ) ^ (n + 13) := by
    refine Summable.tsum_le_tsum (fun n => ?_) ((summable_nat_add_iff 13).2 hs)
      ((summable_nat_add_iff 13).2 (summable_geometric_of_lt_one hx0 hx1))
    have : (exE (n + 13) : ℝ) ≤ 1 := by exact_mod_cast he (n + 13)
    calc (exE (n + 13) : ℝ) * (2 / 3 : ℝ) ^ (n + 13) ≤ 1 * (2 / 3 : ℝ) ^ (n + 13) := by gcongr
      _ = _ := one_mul _
  have hgeo : ∑' n : ℕ, (2 / 3 : ℝ) ^ (n + 13) = (2 / 3 : ℝ) ^ 13 * 3 := by
    simp_rw [pow_add]
    rw [tsum_mul_right, tsum_geometric_of_lt_one hx0 hx1]
    norm_num
  unfold xiReal
  simp only [Nat.cast_ofNat, Nat.cast_one]
  have h0 : ((exY 0 : ℤ) : ℝ) = 1 := by simp [exY]
  rw [h0, ← hsplit]
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, v0, v1, v2, v3, v4, v5, v6, v7, v8,
    v9, v10, v11, v12]
  have := htail.trans_eq hgeo
  norm_num at this ⊢
  linarith

theorem claim : statement := by
  refine ⟨?_, ?_⟩
  · intro a b t M hb ht hba ha hM0 hM y e hp hpos h ℓ β hℓ hE
    obtain ⟨h1, h2, h3, h4⟩ := part_main hb hba ha hM0 hp hpos h ℓ β hℓ hE
    exact ⟨⟨h1, h2⟩, h3, h4⟩
  · refine ⟨exY, exE, exB, exPath, exY_pos, rfl, rfl, rfl, rfl, rfl, rfl, rfl, ex_conv,
      ex_hankel, ex_E5, ?_, ex_S⟩
    rw [ex_q]
    have := ex_xi
    have h0 : (0 : ℝ) ≤ xiReal 3 2 1 exY exE := by
      linarith [xi_nonneg (a := 3) (b := 2) (M := 1) (by norm_num) (by norm_num)
        (by norm_num) exPath exY_pos]
    rw [abs_neg, abs_of_pos (by norm_num : (0 : ℝ) < 420), div_lt_one (by positivity)]
    nlinarith

end Collatz.L11065
