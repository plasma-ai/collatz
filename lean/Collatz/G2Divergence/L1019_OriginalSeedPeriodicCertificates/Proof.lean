/-
Collatz/G2Divergence/L1019_OriginalSeedPeriodicCertificates/Proof.lean --
proof of claim L1019.

Wiki claim: wiki/theory/g2_divergence/L1019_original_seed_periodic_certificates
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Two-adic arithmetic: odd integers are units of `ℤ_2`, powers of 2 cancel,
  and a point divisible by every power of 2 vanishes.
* Affine calculus: `Aff w x y` is the affine identity
  `2^l y = 3^O x + C_w`; it splits and concatenates along `w ++ w'`
  (`aff_append`, `aff_split`) and unfolds one letter at a time
  (`aff_cons`, `aff_singleton`).
* Seeds: `IsSeed s nu` is equivalent to the existence of `Aff (pre s n) nu y`
  for every `n` (`isSeed_aff`, `aff_isSeed`); two seeds agree modulo `2^L` on
  tapes agreeing before `L` (`agree_dvd`), differ in valuation exactly at the
  first mismatch (`mismatch_not_dvd`), and a seed determines its tape and
  orbit (`seed_tape_eq`).
* The seed of `v u^infinity`: the fixed point `y = C_u / Delta` of the
  period pulls back through `v` to `r = -B_0 / A_0` (`exists_seed`).
* Integer orbits: the shortcut orbit of a natural number is the
  `ℤ_2`-orbit (`isSeed_nat`); a seed equal to `n` forces a periodic orbit,
  contradicting divergence (`not_diverges_of_periodic`).
* Sizes: `0 ≤ C_w ≤ 3^l - 2^l`, positivity when `w` has an odd letter, the
  sign analysis for `3^o > 2^p`, and the height bound.
-/
import Collatz.G2Divergence.L1019_OriginalSeedPeriodicCertificates.Statement

namespace Collatz.L1019

/-! ## Two-adic arithmetic -/

theorem two_ne_zero' : (2 : PadicInt 2) ≠ 0 := by
  intro h
  have := congrArg (fun z : PadicInt 2 => ‖z‖) h
  simp at this

theorem not_two_dvd_one : ¬ (2 : PadicInt 2) ∣ 1 := by
  intro h
  have h2 : IsUnit (2 : PadicInt 2) := isUnit_of_dvd_one h
  have := PadicInt.p_nonunit (p := 2)
  exact this (by simpa using h2)

theorem pow_cancel {n : ℕ} {a b : PadicInt 2} (h : (2 : PadicInt 2) ^ n * a = 2 ^ n * b) :
    a = b :=
  mul_left_cancel₀ (pow_ne_zero n two_ne_zero') h

theorem isUnit_int_of_odd {m : ℤ} (h : Odd m) : IsUnit (m : PadicInt 2) := by
  rw [PadicInt.isUnit_iff]
  have h1 : ¬ ‖(m : PadicInt 2)‖ < 1 := by
    rw [PadicInt.norm_int_lt_one_iff_dvd]
    rintro ⟨c, hc⟩
    rcases h with ⟨j, hj⟩
    push_cast at hc
    omega
  exact le_antisymm (PadicInt.norm_le_one _) (not_lt.mp h1)

theorem isUnit_three_pow (n : ℕ) : IsUnit ((3 : PadicInt 2) ^ n) := by
  have h : IsUnit (((3 : ℤ) : PadicInt 2)) := isUnit_int_of_odd (by decide)
  simpa using h.pow n

theorem eq_zero_of_pow_dvd {z : PadicInt 2} (h : ∀ n : ℕ, (2 : PadicInt 2) ^ n ∣ z) : z = 0 := by
  by_contra hz
  have := h (z.valuation + 1)
  have h2 := (PadicInt.mem_span_pow_iff_le_valuation z hz (z.valuation + 1)).mp
    (by rw [Ideal.mem_span_singleton]; simpa using this)
  omega

theorem exists_three_pow_mul (k : ℕ) (z : PadicInt 2) : ∃ y : PadicInt 2, 3 ^ k * y = z := by
  obtain ⟨u, hu⟩ := isUnit_three_pow k
  refine ⟨((u⁻¹ : (PadicInt 2)ˣ) : PadicInt 2) * z, ?_⟩
  rw [← hu, ← mul_assoc, Units.mul_inv, one_mul]

/-! ## Deposits and the affine identity -/

theorem oddCount_append (w w' : List Bool) :
    oddCount (w ++ w') = oddCount w + oddCount w' := by
  simp [oddCount, List.count_append]

theorem oddCount_le (w : List Bool) : oddCount w ≤ w.length := by
  simpa [oddCount] using List.count_le_length (a := true) (l := w)

theorem deposit_append (w w' : List Bool) :
    deposit (w ++ w') = 3 ^ oddCount w' * deposit w + 2 ^ w.length * deposit w' := by
  induction w with
  | nil => simp [deposit]
  | cons b w ih =>
    simp only [List.cons_append, deposit, oddCount_append, List.length_cons, ih]
    ring

/-- The affine identity `2^l y = 3^O x + C_w` of a word `w`. -/
def Aff (w : List Bool) (x y : PadicInt 2) : Prop :=
  2 ^ w.length * y = 3 ^ oddCount w * x + (deposit w : PadicInt 2)

theorem aff_nil {x y : PadicInt 2} : Aff [] x y ↔ y = x := by
  simp [Aff, oddCount, deposit]

theorem aff_unique {w : List Bool} {x y y' : PadicInt 2} (h : Aff w x y) (h' : Aff w x y') :
    y = y' :=
  pow_cancel (h.trans h'.symm)

theorem aff_append {w w' : List Bool} {x y z : PadicInt 2} (h : Aff w x y) (h' : Aff w' y z) :
    Aff (w ++ w') x z := by
  unfold Aff at *
  rw [deposit_append, oddCount_append, List.length_append]
  push_cast
  calc 2 ^ (w.length + w'.length) * z
      = 2 ^ w.length * (2 ^ w'.length * z) := by ring
    _ = 2 ^ w.length * (3 ^ oddCount w' * y + (deposit w' : PadicInt 2)) := by rw [h']
    _ = 3 ^ oddCount w' * (2 ^ w.length * y) + 2 ^ w.length * (deposit w' : PadicInt 2) := by ring
    _ = _ := by rw [h]; ring

theorem aff_split {w w' : List Bool} {x z : PadicInt 2} (h : Aff (w ++ w') x z) :
    ∃ y, Aff w x y ∧ Aff w' y z := by
  unfold Aff at h
  rw [deposit_append, oddCount_append, List.length_append] at h
  push_cast at h
  obtain ⟨y, hy⟩ := exists_three_pow_mul (oddCount w')
    (2 ^ w'.length * z - (deposit w' : PadicInt 2))
  have h3 : (3 : PadicInt 2) ^ oddCount w' ≠ 0 := (isUnit_three_pow _).ne_zero
  refine ⟨y, ?_, ?_⟩
  · unfold Aff
    refine mul_left_cancel₀ h3 ?_
    calc 3 ^ oddCount w' * (2 ^ w.length * y)
        = 2 ^ w.length * (3 ^ oddCount w' * y) := by ring
      _ = 2 ^ w.length * (2 ^ w'.length * z - (deposit w' : PadicInt 2)) := by rw [hy]
      _ = _ := by linear_combination h
  · unfold Aff
    linear_combination (-1 : PadicInt 2) * hy

theorem aff_singleton {b : Bool} {x z : PadicInt 2} :
    Aff [b] x z ↔ 2 * z = 3 ^ b.toNat * x + (b.toNat : PadicInt 2) := by
  cases b <;> simp [Aff, oddCount, deposit]

theorem aff_singleton_parity {b : Bool} {x z : PadicInt 2} (h : Aff [b] x z) :
    (2 : PadicInt 2) ∣ x - (b.toNat : PadicInt 2) := by
  rw [aff_singleton] at h
  cases b
  · simp at h
    exact ⟨z, by simpa using h.symm⟩
  · simp at h
    refine ⟨z - x - 1, ?_⟩
    simp only [Bool.toNat_true, Nat.cast_one]
    linear_combination (-1 : PadicInt 2) * h

/-! ## Seeds and tape prefixes -/

/-- The first `n` letters of a tape. -/
def pre (s : ℕ → Bool) (n : ℕ) : List Bool :=
  (List.range n).map s

theorem length_pre (s : ℕ → Bool) (n : ℕ) : (pre s n).length = n := by
  simp [pre]

theorem pre_succ (s : ℕ → Bool) (n : ℕ) : pre s (n + 1) = pre s n ++ [s n] := by
  simp [pre, List.range_succ]

theorem pre_eq_of_agree {s s' : ℕ → Bool} {L : ℕ} (h : ∀ n, n < L → s n = s' n) :
    pre s L = pre s' L := by
  unfold pre
  apply List.map_congr_left
  intro n hn
  exact h n (List.mem_range.mp hn)

theorem isSeed_aff {s : ℕ → Bool} {nu : PadicInt 2} {x : ℕ → PadicInt 2}
    (h0 : x 0 = nu) (hx : ∀ n : ℕ, 2 * x (n + 1) = 3 ^ (s n).toNat * x n + ((s n).toNat : PadicInt 2))
    (n : ℕ) : Aff (pre s n) nu (x n) := by
  induction n with
  | zero => simp [pre, aff_nil, h0]
  | succ n ih =>
    rw [pre_succ]
    exact aff_append ih (aff_singleton.mpr (hx n))

theorem aff_isSeed {s : ℕ → Bool} {nu : PadicInt 2}
    (h : ∀ n : ℕ, ∃ y, Aff (pre s n) nu y) : IsSeed s nu := by
  choose x hx using h
  have h0 : x 0 = nu := by simpa [pre, aff_nil] using hx 0
  refine ⟨x, h0, fun n => ?_⟩
  have h1 := hx (n + 1)
  rw [pre_succ] at h1
  obtain ⟨y, hy, hy'⟩ := aff_split h1
  have hyx : y = x n := aff_unique hy (hx n)
  subst hyx
  exact ⟨aff_singleton_parity hy', aff_singleton.mp hy'⟩

theorem IsSeed.aff {s : ℕ → Bool} {nu : PadicInt 2} (h : IsSeed s nu) :
    ∃ x : ℕ → PadicInt 2, x 0 = nu ∧ ∀ n, Aff (pre s n) nu (x n) ∧
      (2 : PadicInt 2) ∣ x n - ((s n).toNat : PadicInt 2) := by
  obtain ⟨x, h0, hx⟩ := h
  exact ⟨x, h0, fun n => ⟨isSeed_aff h0 (fun n => (hx n).2) n, (hx n).1⟩⟩

theorem dvd_of_three_pow_mul_dvd {k m : ℕ} {z : PadicInt 2}
    (h : (2 : PadicInt 2) ^ m ∣ 3 ^ k * z) : (2 : PadicInt 2) ^ m ∣ z := by
  obtain ⟨c, hc⟩ := h
  obtain ⟨d, hd⟩ := exists_three_pow_mul k c
  have h3 : (3 : PadicInt 2) ^ k ≠ 0 := (isUnit_three_pow _).ne_zero
  refine ⟨d, mul_left_cancel₀ h3 ?_⟩
  calc 3 ^ k * z = 2 ^ m * c := hc
    _ = 2 ^ m * (3 ^ k * d) := by rw [hd]
    _ = 3 ^ k * (2 ^ m * d) := by ring

theorem aff_sub {w : List Bool} {x x' y y' : PadicInt 2} (h : Aff w x y) (h' : Aff w x' y') :
    2 ^ w.length * (y - y') = 3 ^ oddCount w * (x - x') := by
  unfold Aff at h h'
  linear_combination h - h'

theorem not_two_dvd_toNat_sub {b b' : Bool} (h : b ≠ b') :
    ¬ (2 : PadicInt 2) ∣ (b.toNat : PadicInt 2) - (b'.toNat : PadicInt 2) := by
  cases b <;> cases b' <;> simp at h ⊢
  · intro h2
    exact not_two_dvd_one (by simpa using h2)
  · exact not_two_dvd_one

theorem agree_dvd {s s' : ℕ → Bool} {nu nu' : PadicInt 2} (h : IsSeed s nu) (h' : IsSeed s' nu')
    {L : ℕ} (hL : ∀ n, n < L → s n = s' n) : (2 : PadicInt 2) ^ L ∣ nu - nu' := by
  obtain ⟨x, -, hx⟩ := h.aff
  obtain ⟨x', -, hx'⟩ := h'.aff
  have h1 := aff_sub (hx L).1 (by rw [pre_eq_of_agree hL]; exact (hx' L).1)
  rw [length_pre] at h1
  exact dvd_of_three_pow_mul_dvd ⟨x L - x' L, h1.symm⟩

theorem mismatch_not_dvd {s s' : ℕ → Bool} {nu nu' : PadicInt 2} (h : IsSeed s nu)
    (h' : IsSeed s' nu') {t : ℕ} (hL : ∀ n, n < t → s n = s' n) (ht : s t ≠ s' t) :
    ¬ (2 : PadicInt 2) ^ (t + 1) ∣ nu - nu' := by
  obtain ⟨x, -, hx⟩ := h.aff
  obtain ⟨x', -, hx'⟩ := h'.aff
  have h1 := aff_sub (hx t).1 (by rw [pre_eq_of_agree hL]; exact (hx' t).1)
  rw [length_pre, pre_eq_of_agree hL] at h1
  rintro ⟨c, hc⟩
  have h3 : (3 : PadicInt 2) ^ oddCount (pre s' t) ≠ 0 := (isUnit_three_pow _).ne_zero
  have h2 : x t - x' t = 2 * (3 ^ oddCount (pre s' t) * c) := by
    refine pow_cancel (n := t) ?_
    rw [h1, hc]
    ring
  apply not_two_dvd_toNat_sub ht
  have e : ((s t).toNat : PadicInt 2) - ((s' t).toNat : PadicInt 2)
      = -((x t - ((s t).toNat : PadicInt 2)) - (x' t - ((s' t).toNat : PadicInt 2)))
        + (x t - x' t) := by ring
  rw [e]
  refine dvd_add (dvd_neg.mpr (dvd_sub (hx t).2 (hx' t).2)) ⟨_, h2⟩

theorem seed_unique {s : ℕ → Bool} {nu nu' : PadicInt 2} (h : IsSeed s nu) (h' : IsSeed s nu') :
    nu = nu' :=
  sub_eq_zero.mp (eq_zero_of_pow_dvd fun _ => agree_dvd h h' fun _ _ => rfl)

/-! ## Integer orbits as two-adic orbits -/

theorem two_mul_collatzT (m : ℕ) : 2 * Collatz.collatzT m = 3 ^ (m % 2) * m + m % 2 := by
  unfold Collatz.collatzT
  rcases Nat.mod_two_eq_zero_or_one m with h | h <;> simp [h] <;> omega

theorem isSeed_nat {s : ℕ → Bool} {n : ℕ} (h : IsSeed s (n : PadicInt 2)) :
    ∃ x : ℕ → PadicInt 2, x 0 = n ∧ ∀ k, x k = ((Collatz.collatzT^[k] n : ℕ) : PadicInt 2) ∧
      (s k).toNat = Collatz.collatzT^[k] n % 2 := by
  obtain ⟨x, h0, hx⟩ := h
  have step : ∀ k, x k = ((Collatz.collatzT^[k] n : ℕ) : PadicInt 2) →
      (s k).toNat = Collatz.collatzT^[k] n % 2 ∧
        x (k + 1) = ((Collatz.collatzT^[k + 1] n : ℕ) : PadicInt 2) := by
    intro k hk
    generalize hm : Collatz.collatzT^[k] n = m at hk
    have hdiv : (m : PadicInt 2) = 2 * ((m / 2 : ℕ) : PadicInt 2) + ((m % 2 : ℕ) : PadicInt 2) := by
      have hnat : m = 2 * (m / 2) + m % 2 := by omega
      exact_mod_cast hnat
    have hb : (s k).toNat = m % 2 := by
      have hd := (hx k).1
      rw [hk] at hd
      have hd2 : (2 : PadicInt 2) ∣ ((m % 2 : ℕ) : PadicInt 2) - ((s k).toNat : PadicInt 2) := by
        have e : ((m % 2 : ℕ) : PadicInt 2) - ((s k).toNat : PadicInt 2)
            = ((m : PadicInt 2) - ((s k).toNat : PadicInt 2)) - 2 * ((m / 2 : ℕ) : PadicInt 2) := by
          rw [hdiv]; ring
        rw [e]
        exact dvd_sub hd ⟨_, rfl⟩
      rcases Nat.mod_two_eq_zero_or_one m with h2 | h2 <;> cases hs : s k <;>
        rw [hs] at hd2 <;> simp [h2] at hd2 ⊢
      · exact not_two_dvd_one (by simpa using hd2)
      · exact not_two_dvd_one (by simpa using (dvd_neg.mpr hd2))
    refine ⟨hb, ?_⟩
    have hx1 := (hx k).2
    rw [hk, hb] at hx1
    rw [Function.iterate_succ_apply', hm]
    refine mul_left_cancel₀ two_ne_zero' ?_
    rw [hx1]
    exact_mod_cast (two_mul_collatzT m).symm
  have key : ∀ k, x k = ((Collatz.collatzT^[k] n : ℕ) : PadicInt 2) := by
    intro k
    induction k with
    | zero => simpa using h0
    | succ k ih => exact (step k ih).2
  exact ⟨x, h0, fun k => ⟨key k, (step k (key k)).1⟩⟩

/-! ## The seed of `v u^infinity` -/

/-- The word `u^k`. -/
def upow (u : List Bool) (k : ℕ) : List Bool :=
  (List.replicate k u).flatten

theorem pre_add (s : ℕ → Bool) (m j : ℕ) :
    pre s (m + j) = pre s m ++ (List.range j).map (fun i => s (m + i)) := by
  simp [pre, List.range_add, List.map_map, Function.comp_def]

theorem periodicTape_add (v u : List Bool) (k i : ℕ) (hi : i < u.length) :
    periodicTape v u (v.length + k * u.length + i) = u.getD i false := by
  unfold periodicTape
  have h1 : ¬ (v.length + k * u.length + i < v.length) := by omega
  simp only [h1, ite_false]
  have h2 : (v.length + k * u.length + i - v.length) % u.length = i := by
    have : v.length + k * u.length + i - v.length = i + u.length * k := by
      rw [mul_comm]; omega
    rw [this, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hi]
  rw [h2]

theorem pre_periodicTape_length (v u : List Bool) :
    pre (periodicTape v u) v.length = v := by
  apply List.ext_getElem
  · simp [length_pre]
  · intro i h1 h2
    have hi : i < v.length := h2
    simp [pre, periodicTape, hi]

theorem pre_periodicTape (v u : List Bool) (k : ℕ) :
    pre (periodicTape v u) (v.length + k * u.length) = v ++ upow u k := by
  induction k with
  | zero => simpa [upow] using pre_periodicTape_length v u
  | succ k ih =>
    have e : v.length + (k + 1) * u.length = (v.length + k * u.length) + u.length := by ring
    rw [e, pre_add, ih]
    have hmap : (List.range u.length).map
        (fun i => periodicTape v u (v.length + k * u.length + i)) = u := by
      apply List.ext_getElem
      · simp
      · intro i h1 h2
        have hi : i < u.length := by simpa using h1
        simp only [List.getElem_map, List.getElem_range]
        rw [periodicTape_add v u k i hi]
        simp [hi]
    rw [hmap]
    simp [upow, List.replicate_succ', List.flatten_append]

theorem aff_upow {u : List Bool} {y : PadicInt 2} (h : Aff u y y) (k : ℕ) :
    Aff (upow u k) y y := by
  induction k with
  | zero => simp [upow, aff_nil]
  | succ k ih =>
    have : upow u (k + 1) = u ++ upow u k := by simp [upow, List.replicate_succ]
    rw [this]
    exact aff_append h ih

theorem delta_odd (u : List Bool) (hp : 1 ≤ u.length) : Odd (delta u) := by
  unfold delta
  refine Even.sub_odd ?_ (Odd.pow (by decide))
  rw [Int.even_pow]
  exact ⟨by decide, by omega⟩

theorem A0_odd (v u : List Bool) (hp : 1 ≤ u.length) : Odd (A0 v u) :=
  Odd.mul (Odd.pow (by decide)) (delta_odd u hp)

theorem seed_facts (v u : List Bool) (hp : 1 ≤ u.length) :
    (∃ r : PadicInt 2, IsSeed (periodicTape v u) r) ∧
      ∀ r : PadicInt 2, IsSeed (periodicTape v u) r ↔ (A0 v u : PadicInt 2) * r + B0 v u = 0 := by
  have hA : IsUnit (A0 v u : PadicInt 2) := isUnit_int_of_odd (A0_odd v u hp)
  have hD : IsUnit (delta u : PadicInt 2) := isUnit_int_of_odd (delta_odd u hp)
  obtain ⟨r, hr⟩ : ∃ r : PadicInt 2, (A0 v u : PadicInt 2) * r + B0 v u = 0 := by
    obtain ⟨c, hc⟩ := hA
    refine ⟨-(((c⁻¹ : (PadicInt 2)ˣ) : PadicInt 2) * B0 v u), ?_⟩
    rw [← hc]
    calc (c : PadicInt 2) * -(((c⁻¹ : (PadicInt 2)ˣ) : PadicInt 2) * (B0 v u : PadicInt 2))
          + (B0 v u : PadicInt 2)
        = -(((c * c⁻¹ : (PadicInt 2)ˣ) : PadicInt 2) * (B0 v u : PadicInt 2))
          + (B0 v u : PadicInt 2) := by push_cast; ring
      _ = 0 := by rw [mul_inv_cancel]; simp
  have hseed : IsSeed (periodicTape v u) r := by
    obtain ⟨y, hy⟩ : ∃ y : PadicInt 2, (delta u : PadicInt 2) * y = deposit u := by
      obtain ⟨c, hc⟩ := hD
      refine ⟨((c⁻¹ : (PadicInt 2)ˣ) : PadicInt 2) * deposit u, ?_⟩
      rw [← hc, ← mul_assoc]
      have : (c : PadicInt 2) * ((c⁻¹ : (PadicInt 2)ˣ) : PadicInt 2) = 1 := by
        rw [← Units.val_mul, mul_inv_cancel]; rfl
      rw [this, one_mul]
    have hv : Aff v r y := by
      unfold Aff
      refine mul_left_cancel₀ hD.ne_zero ?_
      unfold A0 B0 at hr
      push_cast at hr hy ⊢
      rw [delta] at hy hr ⊢
      push_cast at hy hr ⊢
      linear_combination (2 ^ v.length : PadicInt 2) * hy - hr
    have hu : Aff u y y := by
      unfold Aff
      rw [delta] at hy
      push_cast at hy ⊢
      linear_combination hy
    apply aff_isSeed
    intro n
    have hW : Aff (pre (periodicTape v u) (v.length + n * u.length)) r y := by
      rw [pre_periodicTape v u]
      exact aff_append hv (aff_upow hu n)
    obtain ⟨j, hj⟩ := Nat.exists_eq_add_of_le
      (show n ≤ v.length + n * u.length by nlinarith)
    rw [hj, pre_add] at hW
    obtain ⟨y', hy', -⟩ := aff_split hW
    exact ⟨y', hy'⟩
  refine ⟨⟨r, hseed⟩, fun r' => ⟨fun h => ?_, fun h => ?_⟩⟩
  · rw [seed_unique h hseed]; exact hr
  · have : r' = r := hA.mul_left_cancel (add_right_cancel (h.trans hr.symm))
    rw [this]; exact hseed

/-! ## Divergence and periodic integer orbits -/

theorem natSeed {s : ℕ → Bool} {n : ℕ} (hs : ∀ k, (s k).toNat = Collatz.collatzT^[k] n % 2) :
    IsSeed s (n : PadicInt 2) := by
  refine ⟨fun k => ((Collatz.collatzT^[k] n : ℕ) : PadicInt 2), by simp, fun k => ?_⟩
  generalize hm : Collatz.collatzT^[k] n = m
  have hdiv : (m : PadicInt 2) = 2 * ((m / 2 : ℕ) : PadicInt 2) + ((m % 2 : ℕ) : PadicInt 2) := by
    have hnat : m = 2 * (m / 2) + m % 2 := by omega
    exact_mod_cast hnat
  have hk := hs k
  rw [hm] at hk
  beta_reduce
  rw [hk, Function.iterate_succ_apply', hm]
  refine ⟨⟨((m / 2 : ℕ) : PadicInt 2), ?_⟩, ?_⟩
  · rw [hdiv]; ring
  · exact_mod_cast two_mul_collatzT m

theorem periodicTape_shift (v u : List Bool) (hp : 1 ≤ u.length) (k : ℕ) :
    periodicTape v u (v.length + u.length + k) = periodicTape v u (v.length + k) := by
  unfold periodicTape
  have h1 : ¬ (v.length + u.length + k < v.length) := by omega
  have h2 : ¬ (v.length + k < v.length) := by omega
  simp only [h1, h2, ite_false]
  have : v.length + u.length + k - v.length = k + u.length := by omega
  rw [this, Nat.add_mod_right]
  congr 2
  omega

theorem not_diverges_of_periodic {n a p : ℕ} (hp : 1 ≤ p)
    (h : Collatz.collatzT^[a + p] n = Collatz.collatzT^[a] n) : ¬ Diverges n := by
  have hper : ∀ j, Collatz.collatzT^[a + j * p] n = Collatz.collatzT^[a] n := by
    intro j
    induction j with
    | zero => simp
    | succ j ih =>
      have e : a + (j + 1) * p = p + (a + j * p) := by ring
      rw [e, Function.iterate_add_apply, ih, ← Function.iterate_add_apply, add_comm]
      exact h
  set B := (Finset.range p).sup (fun i => Collatz.collatzT^[i] (Collatz.collatzT^[a] n)) with hB
  have hle : ∀ k, a ≤ k → Collatz.collatzT^[k] n ≤ B := by
    intro k hk
    have e : k = ((k - a) % p) + (a + ((k - a) / p) * p) := by
      have := Nat.div_add_mod (k - a) p
      rw [Nat.mul_comm ((k - a) / p) p]
      omega
    rw [e, Function.iterate_add_apply, hper]
    exact Finset.le_sup (f := fun i => Collatz.collatzT^[i] (Collatz.collatzT^[a] n))
      (Finset.mem_range.mpr (Nat.mod_lt _ (by omega)))
  intro hd
  obtain ⟨K, hK⟩ := Filter.eventually_atTop.mp (Filter.tendsto_atTop.mp hd (B + 1))
  have h1 := hK (a + K) (by omega)
  have h2 := hle (a + K) (by omega)
  omega

/-! ## Sizes -/

theorem deposit_bounds (w : List Bool) :
    0 ≤ deposit w ∧ deposit w ≤ 3 ^ w.length - 2 ^ w.length := by
  induction w with
  | nil => simp [deposit]
  | cons b w ih =>
    obtain ⟨h0, h1⟩ := ih
    have hO : (3 : ℤ) ^ oddCount w ≤ 3 ^ w.length :=
      pow_le_pow_right₀ (by norm_num) (oddCount_le w)
    have hp3 : (0 : ℤ) < 3 ^ oddCount w := by positivity
    have hX : (0 : ℤ) ≤ 3 ^ w.length := by positivity
    simp only [deposit, List.length_cons, pow_succ]
    cases b <;> simp <;> constructor <;> nlinarith

theorem deposit_pos (w : List Bool) (h : 1 ≤ oddCount w) : 0 < deposit w := by
  induction w with
  | nil => simp [oddCount] at h
  | cons b w ih =>
    have h0 := (deposit_bounds w).1
    have hp3 : (0 : ℤ) < 3 ^ oddCount w := by positivity
    cases b
    · have h' : 1 ≤ oddCount w := by simpa [oddCount] using h
      have := ih h'
      simp [deposit]
      omega
    · simp [deposit]
      omega

theorem height_le (v u : List Bool) :
    |A0 v u| + |B0 v u| ≤ 2 * 3 ^ (v.length + u.length) := by
  have hCv := deposit_bounds v
  have hCu := deposit_bounds u
  have hT : (3 : ℤ) ^ oddCount v ≤ 3 ^ v.length :=
    pow_le_pow_right₀ (by norm_num) (oddCount_le v)
  have ho : (3 : ℤ) ^ oddCount u ≤ 3 ^ u.length :=
    pow_le_pow_right₀ (by norm_num) (oddCount_le u)
  have ho1 : (1 : ℤ) ≤ 3 ^ oddCount u := one_le_pow₀ (by norm_num)
  have hQP : (2 : ℤ) ^ u.length ≤ 3 ^ u.length := pow_le_pow_left₀ (by norm_num) (by norm_num) _
  have hQ : (0 : ℤ) < 2 ^ u.length := by positivity
  have hΔ : |delta u| ≤ 3 ^ u.length := by
    unfold delta
    rw [abs_le]
    constructor <;> linarith
  have hTp : (0 : ℤ) < 3 ^ oddCount v := by positivity
  have hY : (0 : ℤ) < 2 ^ v.length := by positivity
  have hA : |A0 v u| ≤ 3 ^ v.length * 3 ^ u.length := by
    unfold A0
    rw [abs_mul, abs_of_pos hTp]
    exact mul_le_mul hT hΔ (abs_nonneg _) (by positivity)
  have hB : |B0 v u| ≤ 3 ^ u.length * (3 ^ v.length - 2 ^ v.length)
      + 2 ^ v.length * (3 ^ u.length - 2 ^ u.length) := by
    unfold B0
    refine (abs_sub _ _).trans (add_le_add ?_ ?_)
    · rw [abs_mul, abs_of_nonneg hCv.1]
      exact mul_le_mul hΔ hCv.2 hCv.1 (by positivity)
    · rw [abs_mul, abs_of_nonneg hCu.1, abs_of_pos hY]
      exact mul_le_mul_of_nonneg_left hCu.2 hY.le
  rw [pow_add]
  nlinarith [mul_pos hY hQ]

/-! ## Assembly -/

theorem gcdAB_mul_A (v u : List Bool) : gcdAB v u * A v u = A0 v u :=
  Int.mul_ediv_cancel' (Int.gcd_dvd_left _ _)

theorem gcdAB_mul_B (v u : List Bool) : gcdAB v u * B v u = B0 v u :=
  Int.mul_ediv_cancel' (Int.gcd_dvd_right _ _)

theorem gcdAB_pos (v u : List Bool) (hp : 1 ≤ u.length) : 0 < gcdAB v u := by
  have h : A0 v u ≠ 0 := by
    have := A0_odd v u hp
    rintro h0
    rw [h0] at this
    exact absurd this (by decide)
  have := Int.gcd_pos_of_ne_zero_left (B0 v u) h
  unfold gcdAB
  exact_mod_cast this

theorem gcdAB_isUnit (v u : List Bool) (hp : 1 ≤ u.length) :
    IsUnit (gcdAB v u : PadicInt 2) := by
  apply isUnit_int_of_odd
  have h := A0_odd v u hp
  rw [← gcdAB_mul_A] at h
  exact (Int.odd_mul.mp h).1

theorem cast_form (v u : List Bool) (nu : PadicInt 2) :
    (A0 v u : PadicInt 2) * nu + B0 v u = gcdAB v u * ((A v u : PadicInt 2) * nu + B v u) := by
  rw [← gcdAB_mul_A, ← gcdAB_mul_B]
  push_cast
  ring

theorem divisibility (v u : List Bool) (hp : 1 ≤ u.length) (k : ℕ) (s : ℕ → Bool)
    (nu : PadicInt 2) (hs : IsSeed s nu)
    (hk : ∀ n : ℕ, n < v.length + k * u.length → s n = periodicTape v u n) :
    (2 : PadicInt 2) ^ (v.length + k * u.length) ∣ (A v u : PadicInt 2) * nu + B v u := by
  obtain ⟨⟨r, hr⟩, hiff⟩ := seed_facts v u hp
  have h1 := agree_dvd hs hr hk
  have h2 : (A0 v u : PadicInt 2) * nu + B0 v u = (A0 v u : PadicInt 2) * (nu - r) := by
    have := (hiff r).mp hr
    linear_combination this
  have h3 : (2 : PadicInt 2) ^ (v.length + k * u.length) ∣
      gcdAB v u * ((A v u : PadicInt 2) * nu + B v u) := by
    rw [← cast_form, h2]
    exact dvd_mul_of_dvd_right h1 _
  exact (gcdAB_isUnit v u hp).dvd_mul_left.mp h3

theorem valuation_eq (v u : List Bool) (hp : 1 ≤ u.length) (s : ℕ → Bool)
    (nu : PadicInt 2) (t : ℕ) (hs : IsSeed s nu)
    (ht : ∀ n : ℕ, n < t → s n = periodicTape v u n) (hne : s t ≠ periodicTape v u t) :
    (2 : PadicInt 2) ^ t ∣ (A v u : PadicInt 2) * nu + B v u ∧
      ¬ (2 : PadicInt 2) ^ (t + 1) ∣ (A v u : PadicInt 2) * nu + B v u := by
  obtain ⟨⟨r, hr⟩, hiff⟩ := seed_facts v u hp
  have h2 : (A0 v u : PadicInt 2) * nu + B0 v u = (A0 v u : PadicInt 2) * (nu - r) := by
    have := (hiff r).mp hr
    linear_combination this
  have hA : IsUnit (A0 v u : PadicInt 2) := isUnit_int_of_odd (A0_odd v u hp)
  have hg := gcdAB_isUnit v u hp
  have key : ∀ m : ℕ, (2 : PadicInt 2) ^ m ∣ (A v u : PadicInt 2) * nu + B v u ↔
      (2 : PadicInt 2) ^ m ∣ nu - r := by
    intro m
    rw [← hg.dvd_mul_left, ← cast_form, h2, hA.dvd_mul_left]
  refine ⟨(key t).mpr (agree_dvd hs hr ht), fun h => ?_⟩
  exact mismatch_not_dvd hs hr ht hne ((key (t + 1)).mp h)

theorem nonzero_divergent (v u : List Bool) (hp : 1 ≤ u.length) (n : ℕ)
    (hd : Diverges n) : A v u * (n : ℤ) + B v u ≠ 0 := by
  intro h
  have h0 : A0 v u * (n : ℤ) + B0 v u = 0 := by
    rw [← gcdAB_mul_A, ← gcdAB_mul_B]
    linear_combination gcdAB v u * h
  have h1 : (A0 v u : PadicInt 2) * (n : PadicInt 2) + B0 v u = 0 := by exact_mod_cast h0
  have hseed : IsSeed (periodicTape v u) (n : PadicInt 2) := ((seed_facts v u hp).2 _).mpr h1
  obtain ⟨x, -, hx⟩ := isSeed_nat hseed
  set a := v.length
  have hs1 : IsSeed (fun k => periodicTape v u (a + k)) ((Collatz.collatzT^[a] n : ℕ) : PadicInt 2) := by
    apply natSeed
    intro k
    rw [← Function.iterate_add_apply, add_comm k a]
    exact (hx (a + k)).2
  have hs2 : IsSeed (fun k => periodicTape v u (a + k))
      ((Collatz.collatzT^[a + u.length] n : ℕ) : PadicInt 2) := by
    have : IsSeed (fun k => periodicTape v u (a + u.length + k))
        ((Collatz.collatzT^[a + u.length] n : ℕ) : PadicInt 2) := by
      apply natSeed
      intro k
      rw [← Function.iterate_add_apply, add_comm k (a + u.length)]
      exact (hx (a + u.length + k)).2
    have e : (fun k => periodicTape v u (a + u.length + k)) = fun k => periodicTape v u (a + k) := by
      funext k
      exact periodicTape_shift v u hp k
    rwa [e] at this
  have h3 := seed_unique hs1 hs2
  have h4 : Collatz.collatzT^[a + u.length] n = Collatz.collatzT^[a] n := by
    exact_mod_cast h3.symm
  exact not_diverges_of_periodic hp h4 hd

theorem neg_root (v u : List Bool) (hp : 1 ≤ u.length) (h : 2 ^ u.length < 3 ^ oddCount u) :
    -(B v u : ℚ) / (A v u : ℚ) < 0 ∧ ∀ n : ℤ, 0 < n → A v u * n + B v u ≠ 0 := by
  have hg := gcdAB_pos v u hp
  have hΔ : delta u < 0 := by unfold delta; linarith
  have ho : 1 ≤ oddCount u := by
    by_contra h0
    have : oddCount u = 0 := by omega
    rw [this] at h
    simp at h
  have hCu := deposit_pos u ho
  have hCv := (deposit_bounds v).1
  have hT : (0 : ℤ) < 3 ^ oddCount v := by positivity
  have hY : (0 : ℤ) < 2 ^ v.length := by positivity
  have hA0 : A0 v u < 0 := by unfold A0; exact mul_neg_of_pos_of_neg hT hΔ
  have hB0 : B0 v u < 0 := by unfold B0; nlinarith [mul_pos hY hCu]
  have hA : A v u < 0 := by
    by_contra h0
    have := mul_nonneg hg.le (not_lt.mp h0)
    rw [gcdAB_mul_A] at this
    omega
  have hB : B v u < 0 := by
    by_contra h0
    have := mul_nonneg hg.le (not_lt.mp h0)
    rw [gcdAB_mul_B] at this
    omega
  refine ⟨?_, fun n hn => ?_⟩
  · have hA' : (A v u : ℚ) < 0 := by exact_mod_cast hA
    have hB' : (B v u : ℚ) < 0 := by exact_mod_cast hB
    exact div_neg_of_pos_of_neg (neg_pos.mpr hB') hA'
  · nlinarith

/-- **L1019.** -/
theorem claim : statement := by
  intro v u hp
  refine ⟨seed_facts v u hp, ⟨gcdAB_pos v u hp, ?_⟩, ?_, ?_, ?_, ?_, height_le v u⟩
  · have h := A0_odd v u hp
    rw [← gcdAB_mul_A] at h
    exact (Int.odd_mul.mp h).1
  · intro k _ s nu hs hk
    exact divisibility v u hp k s nu hs hk
  · intro s nu t hs ht hne
    exact valuation_eq v u hp s nu t hs ht hne
  · intro n _ hd
    exact nonzero_divergent v u hp n hd
  · intro h
    exact neg_root v u hp h

end Collatz.L1019
