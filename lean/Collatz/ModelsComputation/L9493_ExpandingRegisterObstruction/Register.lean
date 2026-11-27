/-
Collatz/ModelsComputation/L9493_ExpandingRegisterObstruction/Register.lean -- the
expanding register readouts (part (i)) of claim L9493: registers, regular
sublevels and the last charge.

Wiki claim: wiki/theory/models_computation/L9493_expanding_register_obstruction.

Section 1 of the card's proof. The registers after a word are its charge
`x = SUM_i P_i w(q_i,d_i)` and growth `p = P_L`. A positive charge at position
`i` is at least `delta P_i`, so beyond a fixed length only zero charges keep a
word in a sublevel: the left quotients of each sublevel language are finitely
many, and the sublevel is regular (Myhill–Nerode). Under the payment the unit
sublevels lie in a bounded odd-height set, which claim L9492 makes finite.
Pumping a zero-charge suffix then shows that every long unit numeral carries a
positive charge among its last `|Q| + 1` letters, which gives
`log h = SUM_i log lambda(q_i,d_i) + O(1)`.
-/
import Collatz.ModelsComputation.L9493_ExpandingRegisterObstruction.Windows
import Collatz.ModelsComputation.L9492_RegularBoundedOddHeight.Proof

namespace Collatz.L9493

open L9491

/-! ## Unit sublevels of a paying readout -/

/-- A paying nonnegative readout puts every unit sublevel in a bounded
odd-height set, so a regular unit sublevel is finite (claim L9492). -/
theorem finite_sublevel_of_regular {h : ℕ → ℝ} (h0 : ∀ n, 0 ≤ h n) (hp : Pays h) (B : ℝ)
    (hreg : (L9492.lsbLanguage 6 {n | 0 < n ∧ ¬ 3 ∣ n ∧ h n ≤ B}).IsRegular) :
    {n | 0 < n ∧ ¬ 3 ∣ n ∧ h n ≤ B}.Finite := by
  refine L9492.finite_of_lsb_regular (by norm_num) six_ne_two_pow (K := ⌊B⌋₊) ?_ hreg
  rintro n ⟨hn, h3, hB⟩
  have hpu : L9492.PaysUnitEdges fun n => ⌊h n⌋₊ := by
    intro m hm hm3
    have hs := hp m hm hm3
    rw [haltedT_eq (by omega)] at hs
    have hz : (0 : ℝ) ≤ ((m % 2 : ℕ) : ℝ) := Nat.cast_nonneg _
    constructor
    · exact Nat.floor_le_floor (by linarith)
    · intro hodd
      rw [hodd] at hs
      push_cast at hs
      have := Nat.floor_le_floor (R := ℝ) (show h (collatzT m) + 1 ≤ h m by linarith)
      rwa [Nat.floor_add_one (h0 _)] at this
  have := L9492.mem_heightSet_of_pays hpu _ n le_rfl hn h3
  exact L9492.heightSet_mono (Nat.floor_le_floor hB) this

/-- The unit sublevel numerals of `h` are regular when a regular word
language decides `h(n) ≤ B` on numerals. -/
theorem isRegular_unitSublevel_of {h : ℕ → ℝ} {B : ℝ} {L : Language (Fin 6)}
    (hL : L.IsRegular) (hLh : ∀ n, numeral 6 n ∈ L ↔ h n ≤ B) :
    (L9492.lsbLanguage 6 {n | 0 < n ∧ ¬ 3 ∣ n ∧ h n ≤ B}).IsRegular := by
  have hreg := (hL.inf (L9492.isRegular_not_three_dvd 6)).inf (L9492.isRegular_lastNonzero 6)
  convert hreg using 1
  ext w
  change (∃ n ∈ {n | 0 < n ∧ ¬ 3 ∣ n ∧ h n ≤ B}, w = L9492.numeral 6 n) ↔
    (w ∈ L ∧ ¬ 3 ∣ Nat.ofDigits 6 (w.map Fin.val)) ∧
      ∃ (u : List (Fin 6)) (a : Fin 6), w = u ++ [a] ∧ (a : ℕ) ≠ 0
  constructor
  · rintro ⟨n, ⟨hn, h3, hB⟩, rfl⟩
    refine ⟨⟨(hLh n).mpr hB, by rw [L9492.ofDigits_numeral (by norm_num)]; exact h3⟩, ?_⟩
    have hn0 : n ≠ 0 := by omega
    have hne : L9492.numeral 6 n ≠ [] := by
      intro h0
      have := L9492.length_numeral (b := 6) (by norm_num) n
      rw [h0, List.length_nil] at this
      exact Nat.digits_ne_nil_iff_ne_zero.2 hn0 (List.eq_nil_of_length_eq_zero this.symm)
    refine ⟨(L9492.numeral 6 n).dropLast, (L9492.numeral 6 n).getLast hne,
      (List.dropLast_append_getLast hne).symm, fun ha0 => ?_⟩
    have hd : Nat.digits 6 n =
        ((L9492.numeral 6 n).dropLast.map Fin.val) ++ [((L9492.numeral 6 n).getLast hne : ℕ)] := by
      rw [← L9492.numeral_map_val (by norm_num)]
      conv_lhs => rw [← List.dropLast_append_getLast hne]
      rw [List.map_append]
      rfl
    apply Nat.getLast_digit_ne_zero 6 hn0
    simp [hd, ha0]
  · rintro ⟨⟨hB, h3⟩, u, a, rfl, ha⟩
    set n := Nat.ofDigits 6 ((u ++ [a]).map Fin.val) with hn
    have hdig : Nat.digits 6 n = (u ++ [a]).map Fin.val := by
      refine Nat.digits_ofDigits 6 (by omega) _ (fun l hl => ?_) (fun _ => ?_)
      · obtain ⟨x, -, rfl⟩ := List.mem_map.1 hl
        exact x.isLt
      · simp [ha]
    have hnum : L9492.numeral 6 n = u ++ [a] :=
      (List.map_injective_iff.2 Fin.val_injective) (by rw [L9492.numeral_map_val (by norm_num), hdig])
    refine ⟨n, ⟨Nat.pos_of_ne_zero fun h0 => h3 (h0 ▸ dvd_zero 3), h3, ?_⟩, hnum.symm⟩
    exact (hLh n).mp (by rw [show numeral 6 n = L9492.numeral 6 n from rfl, hnum]; exact hB)

/-! ## Registers along a word -/

namespace RegisterReadout

variable {Q : Type} (R : RegisterReadout Q)

/-- The additive readout of the logarithmic multipliers
`g = SUM_i log lambda(q_i,d_i)`, which also carries the state. -/
noncomputable def logReadout : Readout 6 Q where
  start := R.start
  step := R.step
  weight q d := Real.log (R.mult q d)
  final _ := 0

/-- The product of the multipliers along a word read from `q`. -/
def growth : Q → List (Fin 6) → ℝ
  | _, [] => 1
  | q, d :: w => R.mult q d * growth (R.step q d) w

/-- The charge register `x` after a word read from `q` with `x = 0, p = 1`. -/
def charge : Q → List (Fin 6) → ℝ
  | _, [] => 0
  | q, d :: w => R.weight q d + R.mult q d * charge (R.step q d) w

/-- The output `x + p tau(q)` of a word read from `q` with `x = 0, p = 1`. -/
noncomputable def hw (q : Q) (w : List (Fin 6)) : ℝ :=
  R.charge q w + R.growth q w * R.final (R.logReadout.run q w)

theorem foldl_update (w : List (Fin 6)) : ∀ (q : Q) (x p : ℝ),
    w.foldl R.update (q, x, p) =
      (R.logReadout.run q w, x + p * R.charge q w, p * R.growth q w) := by
  induction w with
  | nil => intro q x p; simp [charge, growth, Readout.run]
  | cons d w ih =>
    intro q x p
    rw [List.foldl_cons]
    simp only [update]
    rw [ih]
    simp only [charge, growth, Readout.run, Prod.mk.injEq]
    refine ⟨rfl, by ring, by ring⟩

theorem value_eq (n : ℕ) : R.value n = R.hw R.start (numeral 6 n) := by
  unfold value hw
  simp only
  rw [foldl_update]
  simp only
  ring

theorem growth_append (q : Q) (u v : List (Fin 6)) :
    R.growth q (u ++ v) = R.growth q u * R.growth (R.logReadout.run q u) v := by
  induction u generalizing q with
  | nil => simp [growth, Readout.run]
  | cons d u ih =>
    simp only [List.cons_append, growth, ih, Readout.run]
    rw [show R.logReadout.step = R.step from rfl]
    ring

theorem charge_append (q : Q) (u v : List (Fin 6)) :
    R.charge q (u ++ v) =
      R.charge q u + R.growth q u * R.charge (R.logReadout.run q u) v := by
  induction u generalizing q with
  | nil => simp [charge, growth, Readout.run]
  | cons d u ih =>
    simp only [List.cons_append, charge, growth, ih, Readout.run]
    rw [show R.logReadout.step = R.step from rfl]
    ring

theorem hw_append (q : Q) (u v : List (Fin 6)) :
    R.hw q (u ++ v) = R.charge q u + R.growth q u * R.hw (R.logReadout.run q u) v := by
  unfold hw
  rw [charge_append, growth_append, Readout.run_append]
  ring

theorem hw_nil (q : Q) : R.hw q [] = R.final q := by
  simp [hw, charge, growth, Readout.run]

theorem hw_cons (q : Q) (d : Fin 6) (w : List (Fin 6)) :
    R.hw q (d :: w) = R.weight q d + R.mult q d * R.hw (R.step q d) w := by
  unfold hw
  simp only [charge, growth, Readout.run]
  rw [show R.logReadout.step = R.step from rfl]
  ring

variable {R}

theorem growth_ge (hA : R.Admissible) {lmin : ℝ} (hl : ∀ q d, lmin ≤ R.mult q d) (hl1 : 1 ≤ lmin)
    (q : Q) (w : List (Fin 6)) : lmin ^ w.length ≤ R.growth q w := by
  induction w generalizing q with
  | nil => simp [growth]
  | cons d w ih =>
    simp only [growth, List.length_cons, pow_succ']
    have h1 := ih (R.step q d)
    exact mul_le_mul (hl q d) h1 (by positivity) (by linarith [hA.2.2 q d])

theorem one_le_growth (hA : R.Admissible) (q : Q) (w : List (Fin 6)) : 1 ≤ R.growth q w := by
  have := growth_ge hA (lmin := 1) (fun q d => (hA.2.2 q d).le) le_rfl q w
  simpa using this

theorem growth_le {lmax : ℝ} (hA : R.Admissible) (hl : ∀ q d, R.mult q d ≤ lmax)
    (q : Q) (w : List (Fin 6)) : R.growth q w ≤ lmax ^ w.length := by
  induction w generalizing q with
  | nil => simp [growth]
  | cons d w ih =>
    simp only [growth, List.length_cons, pow_succ']
    have h0 : (0 : ℝ) ≤ R.growth (R.step q d) w := by
      linarith [one_le_growth hA (R.step q d) w]
    exact mul_le_mul (hl q d) (ih _) h0 (by linarith [hA.2.2 q d, hl q d])

theorem charge_nonneg (hA : R.Admissible) (q : Q) (w : List (Fin 6)) : 0 ≤ R.charge q w := by
  induction w generalizing q with
  | nil => simp [charge]
  | cons d w ih =>
    simp only [charge]
    have := hA.2.2 q d
    have := ih (R.step q d)
    have := hA.1 q d
    positivity

theorem hw_nonneg (hA : R.Admissible) (q : Q) (w : List (Fin 6)) : 0 ≤ R.hw q w := by
  unfold hw
  have := charge_nonneg hA q w
  have := one_le_growth hA q w
  have := hA.2.1 (R.logReadout.run q w)
  positivity

/-- The charge is at most `c (P_L - 1)` with `c (lambda_min - 1) ≥ w_max`. -/
theorem charge_le (hA : R.Admissible) {lmin c : ℝ} (hl : ∀ q d, lmin ≤ R.mult q d)
    (hc : ∀ q d, R.weight q d ≤ c * (lmin - 1)) (hc0 : 0 ≤ c) (q : Q) (w : List (Fin 6)) :
    R.charge q w ≤ c * (R.growth q w - 1) := by
  induction w generalizing q with
  | nil => simp [charge, growth]
  | cons d w ih =>
    simp only [charge, growth]
    have h1 := ih (R.step q d)
    have h2 := hc q d
    have h3 := hl q d
    have h4 : 0 < R.mult q d := by linarith [hA.2.2 q d]
    have h5 : R.mult q d * R.charge (R.step q d) w ≤
        R.mult q d * (c * (R.growth (R.step q d) w - 1)) := mul_le_mul_of_nonneg_left h1 h4.le
    nlinarith

theorem log_growth (hA : R.Admissible) (q : Q) (w : List (Fin 6)) :
    Real.log (R.growth q w) = R.logReadout.cost q w := by
  induction w generalizing q with
  | nil => simp [growth, Readout.cost]
  | cons d w ih =>
    simp only [growth, Readout.cost]
    have h1 : 0 < R.mult q d := by linarith [hA.2.2 q d]
    have h2 : 0 < R.growth (R.step q d) w := by linarith [one_le_growth hA (R.step q d) w]
    rw [Real.log_mul h1.ne' h2.ne', ih]
    rfl

theorem logReadout_value (hA : R.Admissible) (n : ℕ) :
    R.logReadout.value n = Real.log (R.growth R.start (numeral 6 n)) := by
  unfold Readout.value
  rw [log_growth hA]
  simp [logReadout]

/-- A nonzero output is at least the smallest positive weight `delta`. -/
theorem hw_dichotomy (hA : R.Admissible) {δ : ℝ} (hδw : ∀ q d, 0 < R.weight q d → δ ≤ R.weight q d)
    (hδf : ∀ q, 0 < R.final q → δ ≤ R.final q) (q : Q) (w : List (Fin 6)) :
    R.hw q w = 0 ∨ δ ≤ R.hw q w := by
  induction w generalizing q with
  | nil =>
    rw [hw_nil]
    rcases (hA.2.1 q).lt_or_eq with h | h
    · exact Or.inr (hδf q h)
    · exact Or.inl h.symm
  | cons d w ih =>
    rw [hw_cons]
    have hm := hA.2.2 q d
    have h0 := hw_nonneg hA (R.step q d) w
    rcases (hA.1 q d).lt_or_eq with hpos | hzero
    · right
      have := hδw q d hpos
      have : 0 ≤ R.mult q d * R.hw (R.step q d) w := by positivity
      linarith
    · rw [← hzero, zero_add]
      rcases ih (R.step q d) with h | h
      · left; rw [h, mul_zero]
      · right; nlinarith

/-! ## Regular sublevels (section 1) -/

/-- Every sublevel of the output is a regular language: beyond length `N`
only zero charges keep a word in it, so its left quotients are those of the
short words, the zero-output languages of the states, and the empty
language. -/
theorem isRegular_hwSublevel [Finite Q] (hA : R.Admissible) {δ : ℝ} (hδ : 0 < δ)
    (hδw : ∀ q d, 0 < R.weight q d → δ ≤ R.weight q d)
    (hδf : ∀ q, 0 < R.final q → δ ≤ R.final q) {lmin : ℝ} (hl : ∀ q d, lmin ≤ R.mult q d)
    (hl1 : 1 < lmin) (B : ℝ) :
    Language.IsRegular ({w | R.hw R.start w ≤ B} : Set (List (Fin 6))) := by
  set L : Language (Fin 6) := {w | R.hw R.start w ≤ B} with hL
  obtain ⟨N, hN⟩ := pow_unbounded_of_one_lt (B / δ) hl1
  have hBN : B < δ * lmin ^ N := by rw [div_lt_iff₀ hδ] at hN; linarith
  apply Language.IsRegular.of_finite_range_leftQuotient
  have hsub : Set.range L.leftQuotient ⊆
      (L.leftQuotient '' {u | u.length < N} ∪ Set.range fun q => {v | R.hw q v = 0}) ∪
        {(0 : Language (Fin 6))} := by
    rintro _ ⟨u, rfl⟩
    by_cases hu : u.length < N
    · exact Or.inl (Or.inl ⟨u, hu, rfl⟩)
    · push Not at hu
      have hg : lmin ^ N ≤ R.growth R.start u :=
        (pow_le_pow_right₀ hl1.le hu).trans (growth_ge hA hl hl1.le _ _)
      have hc0 := charge_nonneg hA R.start u
      by_cases hc : R.charge R.start u ≤ B
      · refine Or.inl (Or.inr ⟨R.logReadout.run R.start u, ?_⟩)
        ext v
        change R.hw (R.logReadout.run R.start u) v = 0 ↔ R.hw R.start (u ++ v) ≤ B
        rw [hw_append]
        constructor
        · intro h0; rw [h0, mul_zero, add_zero]; exact hc
        · intro hle
          rcases hw_dichotomy hA hδw hδf (R.logReadout.run R.start u) v with h0 | hge
          · exact h0
          · exfalso
            have h1 : δ * lmin ^ N ≤ R.growth R.start u * R.hw (R.logReadout.run R.start u) v := by
              have : 0 ≤ lmin ^ N := by positivity
              nlinarith
            linarith
      · refine Or.inr (Set.mem_singleton_iff.mpr ?_)
        ext v
        rw [Language.mem_leftQuotient]
        change R.hw R.start (u ++ v) ≤ B ↔ v ∈ (0 : Language (Fin 6))
        simp only [Language.notMem_zero, iff_false, not_le]
        rw [hw_append]
        push Not at hc
        have := hw_nonneg hA (R.logReadout.run R.start u) v
        have : 0 ≤ R.growth R.start u := by linarith [one_le_growth hA R.start u]
        nlinarith
  refine Set.Finite.subset ?_ hsub
  refine Set.Finite.union (Set.Finite.union ?_ (Set.finite_range _)) (Set.finite_singleton _)
  exact (List.finite_length_lt (Fin 6) N).image _

/-- Properness: every unit sublevel of a paying admissible readout is
finite. -/
theorem proper [Finite Q] (hA : R.Admissible) (hp : Pays R.value) {δ : ℝ} (hδ : 0 < δ)
    (hδw : ∀ q d, 0 < R.weight q d → δ ≤ R.weight q d)
    (hδf : ∀ q, 0 < R.final q → δ ≤ R.final q) {lmin : ℝ} (hl : ∀ q d, lmin ≤ R.mult q d)
    (hl1 : 1 < lmin) (B : ℝ) : {n | 0 < n ∧ ¬ 3 ∣ n ∧ R.value n ≤ B}.Finite := by
  refine finite_sublevel_of_regular (fun n => by rw [value_eq]; exact hw_nonneg hA _ _) hp B
    (isRegular_unitSublevel_of (isRegular_hwSublevel hA hδ hδw hδf hl hl1 B) fun n => ?_)
  rw [value_eq]
  rfl

/-! ## The last charge (section 1) -/

theorem numeral_last_ne_zero {n : ℕ} (hn : 0 < n) {w : List (Fin 6)} {a : Fin 6}
    (h : numeral 6 n = w ++ [a]) : (a : ℕ) ≠ 0 := by
  have hd : Nat.digits 6 n = w.map Fin.val ++ [(a : ℕ)] := by
    rw [← L9492.numeral_map_val (b := 6) (by norm_num)]
    rw [show L9492.numeral 6 n = numeral 6 n from rfl, h, List.map_append]
    rfl
  intro h0
  apply Nat.getLast_digit_ne_zero 6 (by omega : n ≠ 0)
  simp [hd, h0]

/-- A canonical word is the numeral of its value. -/
theorem numeral_ofDigits {w : List (Fin 6)} {u : List (Fin 6)} {a : Fin 6}
    (hw : w = u ++ [a]) (ha : (a : ℕ) ≠ 0) :
    numeral 6 (Nat.ofDigits 6 (w.map Fin.val)) = w := by
  have hdig : Nat.digits 6 (Nat.ofDigits 6 (w.map Fin.val)) = w.map Fin.val := by
    refine Nat.digits_ofDigits 6 (by omega) _ (fun l hl => ?_) (fun _ => ?_)
    · obtain ⟨x, -, rfl⟩ := List.mem_map.1 hl
      exact x.isLt
    · subst hw; simp [ha]
  exact (List.map_injective_iff.2 Fin.val_injective)
    (by rw [show numeral 6 _ = L9492.numeral 6 _ from rfl, L9492.numeral_map_val (by norm_num),
      hdig])

theorem pump_run (q : Q) {x : List (Fin 6)} (hx : R.logReadout.run q x = q)
    (hcx : R.charge q x = 0) :
    ∀ k : ℕ, R.logReadout.run q (List.replicate k x).flatten = q ∧
      R.charge q (List.replicate k x).flatten = 0 := by
  intro k
  induction k with
  | zero => simp [Readout.run, charge]
  | succ k ih =>
    rw [List.replicate_succ, List.flatten_cons, Readout.run_append, charge_append, hx, ih.1,
      ih.2, hcx]
    simp

/-- Section 1: in a unit numeral, the last `|Q| + 1` letters carry a positive
charge or a positive terminal weight. Otherwise a repeated state inside the
zero suffix pumps into infinitely many units with the same output. -/
theorem last_charge [Fintype Q] (hA : R.Admissible) (hp : Pays R.value) {δ : ℝ} (hδ : 0 < δ)
    (hδw : ∀ q d, 0 < R.weight q d → δ ≤ R.weight q d)
    (hδf : ∀ q, 0 < R.final q → δ ≤ R.final q) {lmin : ℝ} (hl : ∀ q d, lmin ≤ R.mult q d)
    (hl1 : 1 < lmin) {n : ℕ} (hn : 0 < n) (h3 : ¬ 3 ∣ n) {u v : List (Fin 6)}
    (hnum : numeral 6 n = u ++ v) (hu : u ≠ []) (hv : v.length = Fintype.card Q + 1) :
    R.hw (R.logReadout.run R.start u) v ≠ 0 := by
  intro hzero
  set q₀ := R.logReadout.run R.start u with hq₀
  have hzero0 := hzero
  -- a repeated state among the first `|Q| + 1` prefixes of `v`
  obtain ⟨i, j, hij, heq⟩ := Fintype.exists_ne_map_eq_of_card_lt
    (fun k : Fin (Fintype.card Q + 1) => R.logReadout.run q₀ (v.take k)) (by simp)
  have key : ∀ a b : ℕ, a < b → b < v.length →
      R.logReadout.run q₀ (v.take a) = R.logReadout.run q₀ (v.take b) → False := by
    intro a b hab hb hrun
    set v₁ := v.take a
    set x := (v.drop a).take (b - a)
    set v₂ := v.drop b
    have hvb : v.take b = v₁ ++ x := by
      rw [show b = a + (b - a) by omega, List.take_add]
    have hv : v = v₁ ++ (x ++ v₂) := by
      rw [← List.append_assoc, ← hvb, List.take_append_drop]
    have hxlen : x.length = b - a := by simp [x]; omega
    have hv₂ : v₂ ≠ [] := by
      intro h; have := congrArg List.length h; simp [v₂] at this; omega
    set q' := R.logReadout.run q₀ v₁
    have hx : R.logReadout.run q' x = q' := by
      rw [← Readout.run_append, ← hvb]; exact hrun.symm
    -- the zero suffix splits into zero pieces
    rw [hv, hw_append] at hzero
    have g1 := one_le_growth hA q₀ v₁
    have c1 := charge_nonneg hA q₀ v₁
    have w1 := hw_nonneg hA q' (x ++ v₂)
    have hc1 : R.charge q₀ v₁ = 0 := by nlinarith
    have hw1 : R.hw q' (x ++ v₂) = 0 := by
      rw [hc1, zero_add] at hzero
      rcases mul_eq_zero.mp hzero with h | h
      · linarith
      · exact h
    have hw1' := hw1
    rw [hw_append, hx] at hw1
    have g2 := one_le_growth hA q' x
    have c2 := charge_nonneg hA q' x
    have w2 := hw_nonneg hA q' v₂
    have hc2 : R.charge q' x = 0 := by nlinarith
    have hw2 : R.hw q' v₂ = 0 := by
      rw [hc2, zero_add] at hw1
      rcases mul_eq_zero.mp hw1 with h | h
      · linarith
      · exact h
    -- the pumped words
    set W : ℕ → List (Fin 6) := fun k => u ++ (v₁ ++ ((List.replicate k x).flatten ++ v₂))
    have hval : ∀ k, R.hw R.start (W k) = R.value n := by
      intro k
      obtain ⟨hr, hc⟩ := pump_run q' hx hc2 k
      have e1 : R.hw R.start (W k) = R.charge R.start u := by
        simp only [W, hw_append, ← hq₀]
        rw [show R.logReadout.run q₀ v₁ = q' from rfl, hr, hc, hw2, hc1]
        ring
      have e2 : R.value n = R.charge R.start u := by
        rw [value_eq, hnum, hw_append, ← hq₀, hzero0]
        ring
      rw [e1, e2]
    obtain ⟨v₂', a₂, hv₂'⟩ := List.eq_nil_or_concat v₂ |>.resolve_left hv₂
    rw [List.concat_eq_append] at hv₂'
    have ha₂ : (a₂ : ℕ) ≠ 0 := by
      refine numeral_last_ne_zero hn (w := u ++ (v₁ ++ (x ++ v₂'))) ?_
      rw [hnum, hv, hv₂']; simp
    obtain ⟨d₀, u', hu'⟩ := List.exists_cons_of_ne_nil hu
    set m : ℕ → ℕ := fun k => Nat.ofDigits 6 ((W k).map Fin.val)
    have hmnum : ∀ k, numeral 6 (m k) = W k := by
      intro k
      refine numeral_ofDigits (u := u ++ (v₁ ++ ((List.replicate k x).flatten ++ v₂')))
        (a := a₂) ?_ ha₂
      simp only [W, hv₂']; simp
    have hn3 : n % 3 = (d₀ : ℕ) % 3 := by
      have := L9492.ofDigits_numeral (b := 6) (by norm_num) n
      rw [show L9492.numeral 6 n = numeral 6 n from rfl, hnum, hu'] at this
      rw [← this]
      simp only [List.cons_append, List.map_cons, Nat.ofDigits_cons]
      omega
    have hm3 : ∀ k, m k % 3 = (d₀ : ℕ) % 3 := by
      intro k
      simp only [m, W, hu', List.cons_append, List.map_cons, Nat.ofDigits_cons]
      omega
    have hmpos : ∀ k, 0 < m k := by
      intro k
      rcases Nat.eq_zero_or_pos (m k) with h | h
      · exfalso
        have := hmnum k
        rw [h, numeral_zero] at this
        simp [W, hu'] at this
      · exact h
    -- infinitely many units with the same output
    have hfin := proper hA hp hδ hδw hδf hl hl1 (R.value n)
    apply Set.not_infinite.mpr hfin
    refine Set.infinite_of_injective_forall_mem (f := m) (fun k₁ k₂ h => ?_) (fun k => ?_)
    · have := congrArg List.length ((hmnum k₁).symm.trans (h ▸ hmnum k₂))
      simp only [W, List.length_append, List.length_flatten, List.map_replicate,
        List.sum_replicate, smul_eq_mul, hxlen] at this
      have : k₁ * (b - a) = k₂ * (b - a) := by omega
      exact Nat.eq_of_mul_eq_mul_right (by omega) this
    · refine ⟨hmpos k, fun h => h3 ?_, ?_⟩
      · have := hm3 k; omega
      · rw [value_eq, hmnum k, hval k]
  rcases lt_or_gt_of_ne (Fin.val_ne_of_ne hij) with h | h
  · exact key i j h (by rw [hv]; exact j.isLt) heq
  · exact key j i h (by rw [hv]; exact i.isLt) heq.symm

end RegisterReadout

end Collatz.L9493
