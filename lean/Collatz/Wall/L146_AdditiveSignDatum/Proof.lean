/-
Collatz/Wall/L146_AdditiveSignDatum/Proof.lean -- proof of claim L146.

Wiki claim: wiki/theory/wall/sign_datum/L146_additive_sign_datum (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Well-posedness: `q n + c` is even for odd `n` (`odd_step_even`) and at
  least `3n - 1 ≥ 2`; the halving keeps even positives positive.
* (I): `-c/q = -c'/q'` clears to `c q' = c' q`, and `|c| = |c'| = 1` with
  `q, q' > 0` forces `(q, c) = (q', c')`.
* (P1): the branch congruence `q u = z - c` solved for `u`; `u` is
  positive (`z - c ≥ 1`) and odd (`z - c` is odd, `q` odd).
* (P2): multiplying the chain relations (`chain_prod`) and the
  telescoping `prod_shift` give the cleared law (`cleared_law`);
  factoring each `q v_j + c = q v_j (1 + c/(q v_j))` gives the cocycle
  form (`cocycle_form`); concatenation splits the product
  (`glue_chain`, `glue_cocycle`); the one-step chains `((q+c)/2, 1)` and
  `((3q+c)/2, 3)` share the word `(1)` with different `P_F`
  (`value_dependent`); every factor sits on the side of 1 of `c`
  (`factor_side`, `cocycle_side`).
* (P3): the channel recursion read at the back of the word
  (`wordRho_append`, `foldl_rhoStep_fst`) and induction over the orbit
  in the integer form `2^e x_j = q^a x_0 + c rho` (`display_int`);
  positivity from the first odd letter (`foldl_rhoStep_snd_pos`).
* Proposition 1: positivity and one-step recovery are rearrangements;
  the forward orbit of `v_r` retraces the chain segment by segment (an
  odd step then `σ_j` halvings, `segment`, `halving`, `retrace`), so the
  P3 display at `v_r` reads `2^E v_0 = q^r v_r + c rho`
  (`retrace_display`), and with the cocycle form
  `P_F = 1 + c rho/(q^r v_r)`.
* (II): `-(-c) = c` gives the involution and the symmetry; a step of an
  argument whose conclusion consumes exhibits a consuming expressible
  statement.
* (III): the port instances are `display_int` (with witness `x_j`) and
  rho positivity; the grade trichotomy by `Nat.find` on the least
  entailing depth and monotonicity of entailment (`models_mono`); Lemma
  D by soundness in the two sign structures (`sound`), and degeneracy is
  its instance; the fence by `3^N mod 8 ∈ {1, 3}`
  (`three_pow_mod_eight`), the witness `3^2 - 1 = 8`, the attachment
  through the reduct (`attach_step`), and Lemma D for the blind
  fragment (`signExp_model_blind`).
* (IV): attribution includes consumption by definition, and
  `(-c) sign(-x) = c sign(x)`.
-/
import Collatz.Wall.L146_AdditiveSignDatum.Statement
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Collatz.L146

open FirstOrder FirstOrder.Language

/-! ### Family facts -/

theorem IsFamily.q_pos {q : ℕ} {c : ℤ} (h : IsFamily q c) : (0 : ℤ) < q := by
  have := h.2.1; omega

theorem IsFamily.three_le {q : ℕ} {c : ℤ} (h : IsFamily q c) : (3 : ℤ) ≤ q := by
  have := h.2.1; omega

theorem IsFamily.q_odd {q : ℕ} {c : ℤ} (h : IsFamily q c) : (q : ℤ) % 2 = 1 := by
  obtain ⟨k, hk⟩ := h.1; omega

theorem IsFamily.c_odd {q : ℕ} {c : ℤ} (h : IsFamily q c) : c % 2 = 1 := by
  rcases h.2.2 with rfl | rfl <;> decide

/-- The odd step lands on an even value: `q n + c` is even for odd `n`. -/
theorem odd_step_even {q : ℕ} {c : ℤ} (h : IsFamily q c) {n : ℤ} (hn : n % 2 = 1) :
    ((q : ℤ) * n + c) % 2 = 0 := by
  have hq : Odd (q : ℤ) := Int.odd_iff.mpr h.q_odd
  have hn' : Odd n := Int.odd_iff.mpr hn
  have hc : Odd c := Int.odd_iff.mpr h.c_odd
  exact Int.even_iff.mp ((hq.mul hn').add_odd hc)

theorem famMap_odd {q : ℕ} {c : ℤ} {n : ℤ} (hn : n % 2 = 1) : famMap q c n = q * n + c := by
  simp [famMap, show n % 2 ≠ 0 by omega]

theorem famMap_even {q : ℕ} {c : ℤ} {n : ℤ} (hn : n % 2 = 0) : famMap q c n = n / 2 := by
  simp [famMap, hn]

theorem wellPosed_holds : wellPosed := by
  intro q c h n hn
  rcases Int.emod_two_eq_zero_or_one n with he | ho
  · rw [famMap_even he]
    exact ⟨by omega, fun h' => by omega⟩
  · rw [famMap_odd ho]
    refine ⟨?_, fun _ => odd_step_even h ho⟩
    have h3 := h.three_le
    rcases h.2.2 with rfl | rfl <;> nlinarith

theorem namedInstances_holds : namedInstances := by
  refine ⟨⟨by decide, le_rfl, Or.inl rfl⟩, ⟨by decide, le_rfl, Or.inr rfl⟩,
    ⟨by decide, by norm_num, Or.inl rfl⟩, fun n _ => ?_, rfl, rfl⟩
  simp only [charterC, famMap, collatzC]
  rcases Nat.mod_two_eq_zero_or_one n with h | h
  · have h' : (n : ℤ) % 2 = 0 := by omega
    simp only [h', h, ite_true]; push_cast; omega
  · have h' : ¬ (n : ℤ) % 2 = 0 := by omega
    have h'' : ¬ n % 2 = 0 := by omega
    simp only [h', h'', ite_false]; push_cast; ring

/-! ### (I) The datum -/

theorem datumPair_holds : datumPair := by
  intro q c q' c' h h'
  constructor
  · intro hd
    have hq : (q : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr (by have := h.2.1; omega)
    have hq' : (q' : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr (by have := h'.2.1; omega)
    simp only [delta] at hd
    field_simp at hd
    have hz : c * q' = c' * q := by exact_mod_cast (by linarith : (c : ℚ) * q' = c' * q)
    have h1 := h.q_pos
    have h2 := h'.q_pos
    rcases h.2.2 with rfl | rfl <;> rcases h'.2.2 with rfl | rfl
    · exact ⟨by omega, rfl⟩
    · omega
    · omega
    · exact ⟨by omega, rfl⟩
  · rintro ⟨rfl, rfl⟩; rfl

/-! ### (P1) -/

theorem p1_holds : p1 := by
  intro q c h z hz
  have hq := h.q_pos
  refine ⟨⟨fun ⟨hze, u, hu, huo, hm⟩ => ⟨hze, ?_⟩, fun ⟨hze, hcong⟩ => ⟨hze, ?_⟩⟩, ?_⟩
  · rw [famMap_odd huo] at hm
    exact (Int.modEq_iff_dvd.mpr ⟨-u, by linarith⟩)
  · obtain ⟨k, hk⟩ := (Int.modEq_iff_dvd.mp hcong.symm)
    -- z - c = q k
    have hkpos : 0 < k := by
      have hc := h.2.2
      have : 0 < (q : ℤ) * k := by rcases hc with rfl | rfl <;> omega
      exact pos_of_mul_pos_right this hq.le
    have hko : k % 2 = 1 := by
      rcases Int.emod_two_eq_zero_or_one k with h0 | h1
      · exfalso
        have hc := h.c_odd
        have : ((q : ℤ) * k) % 2 = 0 := by
          rw [Int.mul_emod, h0]; simp
        omega
      · exact h1
    exact ⟨k, hkpos, hko, by rw [famMap_odd hko]; linarith⟩
  · intro u _ huo hm
    rw [famMap_odd huo] at hm
    refine ⟨?_, ?_⟩
    · rw [← hm, add_sub_cancel_right, Int.mul_ediv_cancel_left _ hq.ne']
    · have hq' : (q : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr (by have := h.2.1; omega)
      have hmq : (z : ℚ) = q * u + c := by exact_mod_cast hm.symm
      rw [hmq]; field_simp; ring

/-! ### (P2) -/

/-- Products over `Icc 1 r` are products over `range r` shifted by one. -/
theorem prod_Icc_one {M : Type} [CommMonoid M] (f : ℕ → M) (r : ℕ) :
    ∏ j ∈ Finset.Icc 1 r, f j = ∏ j ∈ Finset.range r, f (j + 1) := by
  induction r with
  | zero => simp
  | succ n ih => rw [Finset.prod_Icc_succ_top (by omega), ih, Finset.prod_range_succ]

/-- Multiplying the chain relations: `prod (q v_{j+1} + c) = 2^E prod v_j`. -/
theorem chain_prod {q : ℕ} {c : ℤ} {v : ℕ → ℤ} {σ : ℕ → ℕ} :
    ∀ r : ℕ, (∀ j < r, (q : ℤ) * v (j + 1) + c = 2 ^ σ j * v j) →
      ∏ j ∈ Finset.range r, ((q : ℤ) * v (j + 1) + c)
        = 2 ^ chainE r σ * ∏ j ∈ Finset.range r, v j := by
  intro r
  induction r with
  | zero => intro _; simp [chainE]
  | succ n ih =>
    intro hrel
    rw [Finset.prod_range_succ, ih (fun j hj => hrel j (by omega)), hrel n (by omega),
      Finset.prod_range_succ]
    simp only [chainE, Finset.sum_range_succ, pow_add]
    ring

/-- The telescoping `v_r prod_{j<r} v_j = v_0 prod_{j<r} v_{j+1}`. -/
theorem prod_shift (v : ℕ → ℤ) (r : ℕ) :
    v r * ∏ j ∈ Finset.range r, v j = v 0 * ∏ j ∈ Finset.range r, v (j + 1) := by
  rw [mul_comm, ← Finset.prod_range_succ, Finset.prod_range_succ', mul_comm]

/-- (P2) The exact cleared law. -/
theorem cleared_law {q : ℕ} {c : ℤ} {r : ℕ} {v : ℕ → ℤ} {σ : ℕ → ℕ}
    (hch : IsBackChain q c r v σ) :
    (q : ℤ) ^ r * v r * ∏ j ∈ Finset.Icc 1 r, ((q : ℤ) * v j + c)
      = 2 ^ chainE r σ * v 0 * ∏ j ∈ Finset.Icc 1 r, ((q : ℤ) * v j) := by
  rw [prod_Icc_one, prod_Icc_one, chain_prod r (fun j hj => (hch.2 j hj).2),
    Finset.prod_mul_distrib, Finset.prod_const, Finset.card_range]
  have := prod_shift v r
  linear_combination (2 : ℤ) ^ chainE r σ * (q : ℤ) ^ r * this

theorem cocycle_eq_div {q : ℕ} {c : ℤ} {r : ℕ} {v : ℕ → ℤ} (hq : (q : ℚ) ≠ 0)
    (hv : ∀ j, 1 ≤ j → j ≤ r → (v j : ℚ) ≠ 0) :
    cocycle q c r v = (∏ j ∈ Finset.Icc 1 r, ((q : ℚ) * v j + c))
      / ∏ j ∈ Finset.Icc 1 r, ((q : ℚ) * v j) := by
  rw [cocycle, ← Finset.prod_div_distrib]
  refine Finset.prod_congr rfl fun j hj => ?_
  obtain ⟨h1, h2⟩ := Finset.mem_Icc.mp hj
  have := hv j h1 h2
  field_simp

/-- (P2) `q^r v_r P_F = 2^E v_0`. -/
theorem cocycle_form {q : ℕ} {c : ℤ} {r : ℕ} {v : ℕ → ℤ} {σ : ℕ → ℕ}
    (h : IsFamily q c) (hch : IsBackChain q c r v σ) :
    (q : ℚ) ^ r * v r * cocycle q c r v = 2 ^ chainE r σ * v 0 := by
  have hq : (q : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr (by have := h.2.1; omega)
  have hv : ∀ j, 1 ≤ j → j ≤ r → (v j : ℚ) ≠ 0 := fun j _ hj => by
    have := hch.1 j hj; exact_mod_cast this.ne'
  have hD : (∏ j ∈ Finset.Icc 1 r, ((q : ℚ) * v j)) ≠ 0 :=
    Finset.prod_ne_zero_iff.mpr fun j hj => by
      obtain ⟨h1, h2⟩ := Finset.mem_Icc.mp hj; exact mul_ne_zero hq (hv j h1 h2)
  rw [cocycle_eq_div hq hv]
  have hcl : ((q : ℤ) ^ r * v r * ∏ j ∈ Finset.Icc 1 r, ((q : ℤ) * v j + c) : ℤ)
      = 2 ^ chainE r σ * v 0 * ∏ j ∈ Finset.Icc 1 r, ((q : ℤ) * v j) := cleared_law hch
  have hclQ : ((q : ℚ) ^ r * v r * ∏ j ∈ Finset.Icc 1 r, ((q : ℚ) * v j + c))
      = 2 ^ chainE r σ * v 0 * ∏ j ∈ Finset.Icc 1 r, ((q : ℚ) * v j) := by
    exact_mod_cast hcl
  field_simp
  linear_combination hclQ

/-- The concatenation of two backward chains is a backward chain. -/
theorem glue_chain {q : ℕ} {c : ℤ} {r s : ℕ} {v w : ℕ → ℤ} {σ τ : ℕ → ℕ}
    (hv : IsBackChain q c r v σ) (hw : IsBackChain q c s w τ) (h0 : w 0 = v r) :
    IsBackChain q c (r + s) (glueV r v w) (glueσ r σ τ) := by
  refine ⟨fun j hj => ?_, fun j hj => ?_⟩
  · unfold glueV
    split_ifs with h
    · exact hv.1 j h
    · exact hw.1 (j - r) (by omega)
  · by_cases hjr : j + 1 ≤ r
    · have e1 : glueV r v w (j + 1) = v (j + 1) := by simp [glueV, hjr]
      have e2 : glueV r v w j = v j := by simp [glueV, show j ≤ r by omega]
      have e3 : glueσ r σ τ j = σ j := by simp [glueσ, show j < r by omega]
      rw [e1, e2, e3]; exact hv.2 j (by omega)
    · have e1 : glueV r v w (j + 1) = w (j - r + 1) := by
        simp only [glueV, hjr, ite_false]; congr 1; omega
      have e2 : glueV r v w j = w (j - r) := by
        unfold glueV
        split_ifs with h
        · have : j = r := by omega
          subst this; simp [h0]
        · rfl
      have e3 : glueσ r σ τ j = τ (j - r) := by simp [glueσ, show ¬ j < r by omega]
      rw [e1, e2, e3]; exact hw.2 (j - r) (by omega)

/-- The cocycle is multiplicative under concatenation. -/
theorem glue_cocycle (q : ℕ) (c : ℤ) (r s : ℕ) (v w : ℕ → ℤ) :
    cocycle q c (r + s) (glueV r v w) = cocycle q c r v * cocycle q c s w := by
  simp only [cocycle, prod_Icc_one, Finset.prod_range_add]
  congr 1
  · refine Finset.prod_congr rfl fun j hj => ?_
    have := Finset.mem_range.mp hj
    simp [glueV, show j + 1 ≤ r by omega]
  · refine Finset.prod_congr rfl fun j _ => ?_
    simp [glueV, show ¬ r + j + 1 ≤ r by omega, show r + j + 1 - r = j + 1 by omega]

theorem cocycle_one (q : ℕ) (c : ℤ) (v : ℕ → ℤ) :
    cocycle q c 1 v = 1 + (c : ℚ) / ((q : ℚ) * v 1) := by
  simp [cocycle]

/-- (P2) `P_F` is not a function of the exponent word: the one-step chains
`((q + c)/2, 1)` and `((3q + c)/2, 3)` share the word `(1)`. -/
theorem value_dependent {q : ℕ} {c : ℤ} (h : IsFamily q c) :
    ¬ ∃ f : ℕ → List ℕ → ℚ, ∀ r v σ, 1 ≤ r → IsBackChain q c r v σ →
      cocycle q c r v = f r ((List.range r).map σ) := by
  rintro ⟨f, hf⟩
  have h3 := h.three_le
  have hqo := h.q_odd
  have hc := h.2.2
  -- two one-step chains with the same exponent word (1)
  have hA : IsBackChain q c 1 (fun j => if j = 0 then ((q : ℤ) + c) / 2 else 1) (fun _ => 1) := by
    refine ⟨fun j _ => ?_, fun j hj => ?_⟩
    · dsimp only; split_ifs <;> rcases hc with rfl | rfl <;> omega
    · obtain rfl : j = 0 := by omega
      simp only [zero_add, one_ne_zero, ite_false, ite_true, pow_one]
      rcases hc with rfl | rfl <;> refine ⟨rfl, ?_⟩ <;> omega
  have hB : IsBackChain q c 1 (fun j => if j = 0 then (3 * (q : ℤ) + c) / 2 else 3)
      (fun _ => 1) := by
    refine ⟨fun j _ => ?_, fun j hj => ?_⟩
    · dsimp only; split_ifs <;> rcases hc with rfl | rfl <;> omega
    · obtain rfl : j = 0 := by omega
      simp only [zero_add, one_ne_zero, ite_false, ite_true, pow_one]
      rcases hc with rfl | rfl <;> refine ⟨rfl, ?_⟩ <;> omega
  have e := (hf _ _ _ le_rfl hA).trans (hf _ _ _ le_rfl hB).symm
  rw [cocycle_one, cocycle_one] at e
  simp only [one_ne_zero, ite_false] at e
  have hq : (q : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr (by have := h.2.1; omega)
  have hc0 : (c : ℚ) ≠ 0 := by rcases hc with rfl | rfl <;> norm_num
  field_simp at e
  push_cast at e
  apply hc0
  nlinarith [e]

/-- Each cocycle factor `1 + c/(q v)` lies on the side of 1 of `c`. -/
theorem factor_side {q : ℕ} {c : ℤ} (h : IsFamily q c) {x : ℤ} (hx : 0 < x) :
    (c = 1 → 1 < 1 + (c : ℚ) / ((q : ℚ) * x)) ∧
      (c = -1 → 0 < 1 + (c : ℚ) / ((q : ℚ) * x) ∧ 1 + (c : ℚ) / ((q : ℚ) * x) < 1) := by
  have h3 : (3 : ℚ) ≤ q := by exact_mod_cast h.2.1
  have hx1 : (1 : ℚ) ≤ x := by exact_mod_cast hx
  have hqx : (3 : ℚ) ≤ q * x := by nlinarith
  have hpos : (0 : ℚ) < q * x := by linarith
  refine ⟨fun hc => ?_, fun hc => ?_⟩
  · subst hc
    have : (0 : ℚ) < 1 / (q * x) := by positivity
    push_cast; linarith
  · subst hc
    have h1 : (1 : ℚ) / (q * x) ≤ 1 / 3 := by
      rw [div_le_div_iff₀ hpos (by norm_num)]; linarith
    have h2 : (0 : ℚ) < 1 / (q * x) := by positivity
    push_cast
    rw [neg_div]
    constructor <;> linarith

/-- (P2) The side of 1 is uniform along the chain. -/
theorem cocycle_side {q : ℕ} {c : ℤ} (h : IsFamily q c) {v : ℕ → ℤ} :
    ∀ r, 1 ≤ r → (∀ j ≤ r, 0 < v j) →
      (c = 1 → 1 < cocycle q c r v) ∧ (c = -1 → 0 < cocycle q c r v ∧ cocycle q c r v < 1) := by
  intro r hr
  induction r, hr using Nat.le_induction with
  | base =>
    intro hv
    rw [cocycle_one]
    exact factor_side h (hv 1 le_rfl)
  | succ n hn ih =>
    intro hv
    have ih' := ih (fun j hj => hv j (by omega))
    have hf := factor_side h (hv (n + 1) le_rfl)
    have hsplit : cocycle q c (n + 1) v
        = cocycle q c n v * (1 + (c : ℚ) / ((q : ℚ) * v (n + 1))) := by
      simp only [cocycle]; rw [Finset.prod_Icc_succ_top (by omega)]
    rw [hsplit]
    refine ⟨fun hc => ?_, fun hc => ?_⟩
    · have a := ih'.1 hc; have b := hf.1 hc; nlinarith
    · obtain ⟨a1, a2⟩ := ih'.2 hc; obtain ⟨b1, b2⟩ := hf.2 hc
      exact ⟨mul_pos a1 b1, by nlinarith⟩

theorem p2_holds : p2 := by
  refine ⟨fun q c _ r v σ _ hch => cleared_law hch,
    fun q c h r v σ _ hch => cocycle_form h hch,
    fun q c _ r s v w σ τ hv hw h0 => ⟨glue_chain hv hw h0, glue_cocycle q c r s v w⟩,
    fun q c h => value_dependent h, fun q c h r v σ hr hch => ?_⟩
  have hs := cocycle_side h r hr hch.1
  rcases h.2.2 with hc | hc
  · have := hs.1 hc
    exact ⟨⟨fun _ => hc, fun _ => this⟩,
      ⟨fun h' => absurd h' (by linarith), fun h' => by subst hc; norm_num at h'⟩⟩
  · obtain ⟨_, h2⟩ := hs.2 hc
    exact ⟨⟨fun h' => absurd h' (by linarith), fun h' => by subst hc; norm_num at h'⟩,
      ⟨fun _ => hc, fun _ => h2⟩⟩

/-! ### (P3) -/

/-- The first component of the channel recursion counts the halvings. -/
theorem foldl_rhoStep_fst (q : ℕ) (w : List Bool) :
    ∀ p : ℕ × ℕ, (w.foldl (rhoStep q) p).1 = p.1 + w.count false := by
  induction w with
  | nil => intro p; simp
  | cons b w ih =>
    intro p
    rw [List.foldl_cons, ih, List.count_cons]
    cases b <;> simp [rhoStep]; omega

/-- The channel recursion, read at the back of the word. -/
theorem wordRho_append (q : ℕ) (w : List Bool) (b : Bool) :
    wordRho q (w ++ [b]) = if b then q * wordRho q w + 2 ^ w.count false else wordRho q w := by
  have h1 := foldl_rhoStep_fst q w (0, 0)
  simp only [zero_add] at h1
  simp only [wordRho, List.foldl_append, List.foldl_cons, List.foldl_nil]
  cases b <;> simp [rhoStep, h1]

theorem foldl_rhoStep_snd_mono {q : ℕ} (hq : 1 ≤ q) (w : List Bool) :
    ∀ p : ℕ × ℕ, p.2 ≤ (w.foldl (rhoStep q) p).2 := by
  induction w with
  | nil => intro p; simp
  | cons b w ih =>
    intro p
    rw [List.foldl_cons]
    refine le_trans ?_ (ih _)
    cases b
    · simp [rhoStep]
    · simp only [rhoStep, ite_true]
      nlinarith [Nat.one_le_two_pow (n := p.1)]

/-- `rho > 0` once the word has an odd letter. -/
theorem foldl_rhoStep_snd_pos {q : ℕ} (hq : 1 ≤ q) (w : List Bool) :
    ∀ p : ℕ × ℕ, 1 ≤ w.count true → 0 < (w.foldl (rhoStep q) p).2 := by
  induction w with
  | nil => intro p h; simp at h
  | cons b w ih =>
    intro p h
    rw [List.foldl_cons]
    cases b
    · exact ih _ (by simpa using h)
    · refine lt_of_lt_of_le ?_ (foldl_rhoStep_snd_mono hq w _)
      simp only [rhoStep, ite_true]
      have := Nat.one_le_two_pow (n := p.1)
      omega

theorem orbit_succ (q : ℕ) (c : ℤ) (x₀ : ℤ) (j : ℕ) :
    orbit q c x₀ (j + 1) = famMap q c (orbit q c x₀ j) := by
  simp only [orbit]; exact Function.iterate_succ_apply' _ _ _

theorem parityWord_succ (q : ℕ) (c : ℤ) (x₀ : ℤ) (j : ℕ) :
    parityWord q c x₀ (j + 1)
      = parityWord q c x₀ j ++ [decide (orbit q c x₀ j % 2 = 1)] := by
  simp [parityWord, List.range_succ]

theorem count_append_letter (w : List Bool) :
    (w ++ [true]).count true = w.count true + 1 ∧ (w ++ [true]).count false = w.count false ∧
      (w ++ [false]).count true = w.count true ∧
      (w ++ [false]).count false = w.count false + 1 := by
  simp [List.count_append]

/-- The integer form of the orbit-affine display. -/
theorem display_int (q : ℕ) (c : ℤ) (x₀ : ℤ) :
    ∀ j : ℕ, (2 : ℤ) ^ (parityWord q c x₀ j).count false * orbit q c x₀ j
      = (q : ℤ) ^ (parityWord q c x₀ j).count true * x₀
        + c * wordRho q (parityWord q c x₀ j) := by
  intro j
  induction j with
  | zero => simp [parityWord, orbit, wordRho]
  | succ n ih =>
    obtain ⟨h1, h2, h3, h4⟩ := count_append_letter (parityWord q c x₀ n)
    rw [parityWord_succ, orbit_succ, wordRho_append]
    rcases Int.emod_two_eq_zero_or_one (orbit q c x₀ n) with he | ho
    · have hd : decide (orbit q c x₀ n % 2 = 1) = false := by simp [he]
      rw [hd, famMap_even he, h3, h4]
      simp only [Bool.false_eq_true, ite_false]
      have hx : orbit q c x₀ n = 2 * (orbit q c x₀ n / 2) := by omega
      rw [pow_succ]
      linear_combination ih - (2 : ℤ) ^ (parityWord q c x₀ n).count false * hx
    · have hd : decide (orbit q c x₀ n % 2 = 1) = true := by simp [ho]
      rw [hd, famMap_odd ho, h1, h2]
      simp only [ite_true]
      push_cast
      rw [pow_succ]
      linear_combination (q : ℤ) * ih

theorem p3_holds : p3 := by
  refine ⟨fun q => ⟨rfl, fun w => ?_⟩, fun q c _ x₀ _ j => ?_, fun q c h w hw => ?_⟩
  · rw [wordRho_append, wordRho_append]; simp
  · have hd := display_int q c x₀ j
    have hd' : (2 : ℚ) ^ (parityWord q c x₀ j).count false * (orbit q c x₀ j : ℚ)
        = (q : ℚ) ^ (parityWord q c x₀ j).count true * x₀
          + c * wordRho q (parityWord q c x₀ j) := by exact_mod_cast hd
    rw [eq_div_iff (by positivity), ← hd']
    ring
  · exact foldl_rhoStep_snd_pos (by have := h.2.1; omega) w _ hw

/-! ### Proposition 1 (b): the forward orbit retraces the chain -/

theorem orbit_succ' (q : ℕ) (c : ℤ) (x : ℤ) (n : ℕ) :
    orbit q c x (n + 1) = orbit q c (famMap q c x) n := by
  simp only [orbit]; exact Function.iterate_succ_apply _ _ _

theorem orbit_add (q : ℕ) (c : ℤ) (x : ℤ) (m n : ℕ) :
    orbit q c x (m + n) = orbit q c (orbit q c x m) n := by
  simp only [orbit]; rw [add_comm]; exact Function.iterate_add_apply _ _ _ _

theorem parityWord_cons (q : ℕ) (c : ℤ) (x : ℤ) (n : ℕ) :
    parityWord q c x (n + 1) = decide (x % 2 = 1) :: parityWord q c (famMap q c x) n := by
  simp only [parityWord, List.range_succ_eq_map, List.map_cons, List.map_map]
  refine congrArg _ (List.map_congr_left fun i _ => ?_)
  simp only [Function.comp, orbit_succ']

theorem parityWord_add (q : ℕ) (c : ℤ) (x : ℤ) (m : ℕ) :
    ∀ n, parityWord q c x (m + n) = parityWord q c x m ++ parityWord q c (orbit q c x m) n := by
  intro n
  induction n with
  | zero => simp [parityWord]
  | succ n ih =>
    rw [← add_assoc, parityWord_succ, ih, parityWord_succ, List.append_assoc, orbit_add]

/-- `k` halvings take `2^k v` to `v` through even values. -/
theorem halving (q : ℕ) (c : ℤ) :
    ∀ (k : ℕ) (v : ℤ), orbit q c (2 ^ k * v) k = v ∧
      parityWord q c (2 ^ k * v) k = List.replicate k false := by
  intro k
  induction k with
  | zero => intro v; simp [orbit, parityWord]
  | succ k ih =>
    intro v
    have h2 : (2 : ℤ) ^ (k + 1) * v = 2 * (2 ^ k * v) := by ring
    have he : (2 ^ (k + 1) * v) % 2 = 0 := by rw [h2]; omega
    have hf : famMap q c (2 ^ (k + 1) * v) = 2 ^ k * v := by
      rw [famMap_even he, h2]; omega
    rw [orbit_succ', parityWord_cons, hf, (ih v).1, (ih v).2, List.replicate_succ]
    simp [he]

/-- One chain step forward: an odd step then `s` halvings. -/
theorem segment {q : ℕ} {c : ℤ} {u v : ℤ} {s : ℕ} (hu : u % 2 = 1)
    (hrel : (q : ℤ) * u + c = 2 ^ s * v) :
    orbit q c u (s + 1) = v ∧ parityWord q c u (s + 1) = true :: List.replicate s false := by
  have hf : famMap q c u = 2 ^ s * v := by rw [famMap_odd hu, hrel]
  rw [orbit_succ', parityWord_cons, hf, (halving q c s v).1, (halving q c s v).2]
  simp [hu]

/-- Prop. 1 (b): the forward orbit of `v_r` retraces the chain, with `r` odd
steps and `E` halvings. -/
theorem retrace {q : ℕ} {c : ℤ} {v : ℕ → ℤ} {σ : ℕ → ℕ} :
    ∀ r, (∀ j < r, v (j + 1) % 2 = 1 ∧ (q : ℤ) * v (j + 1) + c = 2 ^ σ j * v j) →
      orbit q c (v r) (r + chainE r σ) = v 0 ∧
        (parityWord q c (v r) (r + chainE r σ)).count true = r ∧
        (parityWord q c (v r) (r + chainE r σ)).count false = chainE r σ := by
  intro r
  induction r with
  | zero => intro _; simp [chainE, orbit, parityWord]
  | succ r ih =>
    intro hch
    obtain ⟨o, l, w⟩ := ih fun j hj => hch j (by omega)
    obtain ⟨hs1, hs2⟩ := segment (hch r (by omega)).1 (hch r (by omega)).2
    have hL : r + 1 + chainE (r + 1) σ = (σ r + 1) + (r + chainE r σ) := by
      simp only [chainE, Finset.sum_range_succ]; omega
    have hE : chainE (r + 1) σ = chainE r σ + σ r := by
      simp only [chainE, Finset.sum_range_succ]
    rw [hL, orbit_add, hs1, parityWord_add, hs1, hs2, hE]
    refine ⟨o, ?_, ?_⟩
    · simp [List.count_append, l, List.count_replicate]
    · simp [List.count_append, w]; omega

/-- Prop. 1 (b): `2^E v_0 = q^r v_r + c rho` on the retraced segment. -/
theorem retrace_display {q : ℕ} {c : ℤ} {r : ℕ} {v : ℕ → ℤ} {σ : ℕ → ℕ}
    (hch : IsBackChain q c r v σ) :
    (2 : ℤ) ^ chainE r σ * v 0
      = q ^ r * v r + c * wordRho q (parityWord q c (v r) (r + chainE r σ)) := by
  obtain ⟨o, l, w⟩ := retrace r hch.2
  have hd := display_int q c (v r) (r + chainE r σ)
  rw [o, l, w] at hd
  exact hd

theorem prop1_holds : prop1 := by
  refine ⟨fun q c h => ⟨?_, fun v hv => ?_, fun e => by positivity⟩,
    fun q c _ z u _ huo hm => ?_, fun q c _ r v σ hch j hj => ?_,
    fun q c _ x₀ j ho => ?_, fun q c h r v σ _ hch => ?_⟩
  · have := h.q_pos; have : (0 : ℚ) < q := by exact_mod_cast this
    positivity
  · have := h.q_pos; have : (0 : ℚ) < q := by exact_mod_cast this
    have : (0 : ℚ) < v := by exact_mod_cast hv
    positivity
  · rw [famMap_odd huo] at hm; linarith
  · have := (hch.2 j hj).2; linarith
  · rw [orbit_succ, famMap_odd ho]; ring
  · obtain ⟨o, l, w⟩ := retrace r hch.2
    have hdisp := retrace_display hch
    refine ⟨o, l, w, hdisp, ?_⟩
    have hcf := cocycle_form h hch
    have hq : (0 : ℚ) < q := by exact_mod_cast h.q_pos
    have hv : (0 : ℚ) < v r := by exact_mod_cast hch.1 r le_rfl
    have hdQ : (2 : ℚ) ^ chainE r σ * v 0
        = (q : ℚ) ^ r * v r + c * wordRho q (parityWord q c (v r) (r + chainE r σ)) := by
      exact_mod_cast hdisp
    rw [hdQ] at hcf
    have hne : (q : ℚ) ^ r * v r ≠ 0 := by positivity
    field_simp
    linear_combination hcf

/-! ### (II) The consumption criterion -/

theorem consumesAt_swap (S : Schema) (q : ℕ) (c : ℤ) :
    ConsumesAt S q c ↔ ConsumesAt S q (-c) := by
  simp only [ConsumesAt, neg_neg]; tauto

theorem criterion_holds : criterion := by
  refine ⟨fun F => by simp [swapF], fun q c h => ?_, fun q c => rfl,
    consumesAt_swap, fun s q c => ?_, fun G hG A hA => ?_⟩
  · refine ⟨h.1, h.2.1, ?_⟩
    rcases h.2.2 with rfl | rfl
    · exact Or.inr rfl
    · exact Or.inl (by simp [swapF])
  · simp only [StepUnsoundAt, ← consumesAt_swap]
  · rintro ⟨q, c, hf, s, hs, -, hc⟩
    exact hG _ (hA s hs) ⟨q, c, hf, hc⟩

/-! ### (III) Port inventory -/

theorem portInventory_holds : portInventory := by
  intro q c h d x₀ _ j _
  exact ⟨⟨orbit q c x₀ j, (display_int q c x₀ j).symm⟩,
    fun hw => foldl_rhoStep_snd_pos (by have := h.2.1; omega) _ _ hw⟩

/-! ### (III) Grades -/

/-- Entailment is monotone in the theory. -/
theorem models_mono {L : Language.{0, 0}} {T T' : L.Theory} (h : T ⊆ T') {S : L.Sentence}
    (hT : T ⊨ᵇ S) : T' ⊨ᵇ S := by
  rw [Theory.models_sentence_iff] at hT ⊢
  intro M
  exact hT (M.subtheoryModel h)

theorem portUpTo_sub_all {L : Language.{0, 0}} (inst : ℕ → L.Theory) (d : ℕ) :
    portUpTo inst d ⊆ portAll inst :=
  fun _ ⟨j, _, hm⟩ => ⟨j, hm⟩

/-- (III) Exactly one grade holds; the bounded depth is the least `d`. -/
theorem gradeVerdict_holds : gradeVerdict := by
  intro L A Bl inst S
  have bounded_all : ∀ d, PortBounded A Bl inst S d → (A ∪ Bl ∪ portAll inst) ⊨ᵇ S :=
    fun d hd => models_mono (Set.union_subset_union_right _ (portUpTo_sub_all inst d)) hd.1
  refine ⟨?_, fun d d' hd hd' => ?_, fun d hd => ⟨fun hu => hu.2 d hd.1,
    fun hb => hb (bounded_all d hd)⟩, fun hu hb => hb hu.1⟩
  · by_cases hall : (A ∪ Bl ∪ portAll inst) ⊨ᵇ S
    · by_cases hex : ∃ d, (A ∪ Bl ∪ portUpTo inst d) ⊨ᵇ S
      · classical
        exact Or.inl ⟨Nat.find hex, Nat.find_spec hex, fun d' hd' => Nat.find_min hex hd'⟩
      · exact Or.inr (Or.inl ⟨hall, fun d hd => hex ⟨d, hd⟩⟩)
    · exact Or.inr (Or.inr hall)
  · by_contra hne
    rcases Nat.lt_or_gt_of_ne hne with hlt | hlt
    · exact hd'.2 d hlt hd.1
    · exact hd.2 d' hlt hd'.1

/-! ### (III) Lemma D -/

/-- Soundness: a model of `T` realizes every consequence of `T`. -/
theorem sound {L : Language.{0, 0}} {T : L.Theory} {S : L.Sentence} (h : T ⊨ᵇ S)
    (M : Type) [L.Structure M] [Nonempty M] (hM : M ⊨ T) : M ⊨ S := by
  have := hM
  exact Theory.models_sentence_iff.1 h (Theory.ModelType.of T M)

theorem lemmaD_holds : lemmaD := by
  intro L M _ a b B S ha hb hS
  refine ⟨fun h => ?_, fun h => ?_⟩
  · have h1 := sound h (SignExp M a) ha
    have h2 := sound h (SignExp M b) hb
    exact hS.1 h1 h2
  · have h1 := sound h (SignExp M a) ha
    have h2 := sound h (SignExp M b) hb
    rw [Sentence.realize_not] at h1 h2
    exact h2 (by_contra fun h3 => h1 (hS.2 h3))

theorem degeneracy_holds : degeneracy := by
  intro L M _ a b A Bl inst S ha hb hS h
  exact (lemmaD_holds L M a b _ S ha hb hS).1 h

/-! ### (III) The fence -/

theorem realize_capL_one : ℤ ⊨ capL ExpFun.one ↔ ∀ x : ℤ, ¬ 8 ∣ (3 : ℤ) ^ x.toNat + 1 :=
  Iff.rfl

theorem realize_capL_mone : ℤ ⊨ capL ExpFun.mone ↔ ∀ x : ℤ, ¬ 8 ∣ (3 : ℤ) ^ x.toNat + -1 :=
  Iff.rfl

theorem realize_sAtt (a : ℤ) :
    SignExp ℤ a ⊨ sAtt ↔ ∀ x : ℤ, ¬ 8 ∣ (3 : ℤ) ^ x.toNat + a :=
  Iff.rfl

/-- `3^N mod 8 ∈ {1, 3}`: the raw datum. -/
theorem three_pow_mod_eight (N : ℕ) : (3 : ℤ) ^ N % 8 = 1 ∨ (3 : ℤ) ^ N % 8 = 3 := by
  induction N with
  | zero => left; norm_num
  | succ n ih => rw [pow_succ]; omega

theorem cap_plus (x : ℤ) : ¬ 8 ∣ (3 : ℤ) ^ x.toNat + 1 := by
  have := three_pow_mod_eight x.toNat; omega

theorem cap_minus_fails : 8 ∣ (3 : ℤ) ^ (2 : ℤ).toNat + -1 := by decide

/-- The diagram axiom `c = 1` attaches the c-free cap to `S_att`. -/
theorem attach_step (M : Type) [expL[[Unit]].Structure M]
    (h1 : M ⊨ (expL.lhomWithConstants Unit).onSentence (capL ExpFun.one))
    (h2 : M ⊨ diagramPlus) : M ⊨ sAtt := by
  let : expL.Structure M := (expL.lhomWithConstants Unit).reduct M
  rw [LHom.realize_onSentence] at h1
  simp only [diagramPlus, Sentence.Realize, Formula.realize_equal,
    Term.realize_constants] at h2
  simp only [capL, sAtt, Sentence.Realize, Formula.Realize, BoundedFormula.realize_all,
    BoundedFormula.realize_not, BoundedFormula.realize_rel₁, Term.realize_functions_apply₂,
    Term.realize_functions_apply₁, Term.realize_var, Term.realize_constants] at h1 ⊢
  intro x
  rw [h2]
  exact h1 x

/-- Both sign structures model the sign-blind fragment. -/
theorem signExp_model_blind (a : ℤ) : SignExp ℤ a ⊨ blindTheory := by
  rw [blindTheory, LHom.onTheory_model]
  exact (Theory.model_iff _).2 fun φ hφ => (mem_completeTheory.1 hφ : ℤ ⊨ φ)

theorem fence_holds : fence := by
  have hA : SignExp ℤ 1 ⊨ sAtt := (realize_sAtt 1).2 cap_plus
  have hB : ¬ SignExp ℤ (-1) ⊨ sAtt := fun h => (realize_sAtt (-1)).1 h 2 cap_minus_fails
  refine ⟨?_, ?_, ⟨hA, hB⟩, ?_, ?_⟩
  · refine Theory.models_sentence_of_mem ⟨capL ExpFun.one, ?_, rfl⟩
    exact mem_completeTheory.2 (realize_capL_one.2 cap_plus)
  · refine Theory.models_sentence_of_mem ⟨∼(capL ExpFun.mone), ?_, rfl⟩
    refine mem_completeTheory.2 ?_
    rw [Sentence.realize_not, realize_capL_mone]
    exact fun h => h 2 cap_minus_fails
  · rw [Theory.models_sentence_iff]
    intro M
    have hm : M ⊨ blindTheory ∪ {diagramPlus} := M.is_model
    have h1 : M ⊨ (expL.lhomWithConstants Unit).onSentence (capL ExpFun.one) := by
      refine Theory.realize_sentence_of_mem (blindTheory ∪ {diagramPlus}) (Or.inl ?_)
      exact ⟨capL ExpFun.one, mem_completeTheory.2 (realize_capL_one.2 cap_plus), rfl⟩
    have h2 : M ⊨ diagramPlus :=
      Theory.realize_sentence_of_mem (blindTheory ∪ {diagramPlus}) (Or.inr rfl)
    exact attach_step M h1 h2
  · exact lemmaD_holds expL ℤ 1 (-1) blindTheory sAtt (signExp_model_blind 1)
      (signExp_model_blind (-1)) ⟨fun _ => hB, fun _ => hA⟩

/-! ### (IV) Attribution -/

theorem attribution_holds : attribution := by
  refine ⟨fun S D h => h.1, fun q => ⟨trivial, fun c x V => ?_⟩⟩
  simp [Atom.read, Int.sign_neg]

/-! ### The claim -/

theorem claim : statement :=
  ⟨wellPosed_holds, namedInstances_holds, datumPair_holds, p1_holds, p2_holds, p3_holds,
    prop1_holds, criterion_holds, portInventory_holds, gradeVerdict_holds, lemmaD_holds,
    degeneracy_holds, fence_holds, attribution_holds⟩

end Collatz.L146
