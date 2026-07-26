/-
Collatz/G0Cycles/L375_C1Kernel/Proof.lean -- proof of claim L375.

Wiki claim: math/g0_cycles/L375_c1_kernel (see Statement.lean for the
statement transcription; the card's _proof.md page carries the prose
proof this module renders).

Proof route:

* Bilinear concatenation laws for `wordRho`/`wordDenom` and the
  transport identity (`wordRho_append`, `wordDenom_append`,
  `wordRho_transport`).
* Parity and 3-adic legs: for step words (nonempty, positive
  letters), `rho` and `D` are odd and `3 ∤ D`.
* Wronskian rigidity along the Stern-Brocot tree: the pair Wronskian
  is `± 2^(a+1) * 3^b` (`IsSternBrocotPair.wordWronskian_eq`), so any
  common divisor of `rho` and `D` of a tree member divides a
  {2,3}-unit and must be 1 (`IsChristoffel.gcd_eq_one`).
* Rotation transport: the transport identity moves the gcd around the
  necklace (`IsChristoffel.gcd_rotation`, `.gcd_rotate`).
* Floor identities: the mediant split of the mechanical word
  (`floor_split_left/right`, `mech_append`), its calibration
  (`sum_mech`, `length_mech`, `wordDenom_mech`), and the two
  inductions identifying floors of reduced slopes in [1,2] with the
  tree (`isSternBrocotPair_mech`, `isChristoffel_mech`) and back
  (`IsSternBrocotPair.mech_rep`, `isChristoffel_iff_exists_mech`).
* Cycles: the accumulation identity `ExactChain.pow_mul_eq` gives
  `D(w) * x = rho(w)` on a cycle; powers factor through the geometric
  factor `cycleGeom` (positive, hence cancellable), and a rotation of
  a power is a power of a rotation (`flatten_replicate_rotate_mod`),
  so a cycle on any rotation of any power forces
  `|D(w)| = 1` (`cycle_rotate_pow_natAbs_denom`).
* The loophole cells: `|2^p - 3^q| = 1` classification by mod-8 and
  the factorization `(3^r-1)(3^r+1) = 2^p`
  (`two_pow_sub_three_pow_natAbs_eq_one`).
* The claim composes: (i) from `isChristoffel_mech` + `gcd_rotate`;
  (ii) is the cell classification; (iii) reads the unit denominator
  through the bridge back to a reduced slope and its cell; the hosts
  are explicit chain witnesses.
-/
import Collatz.G0Cycles.L375_C1Kernel.Statement
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.LinearCombination

namespace Collatz

/-! Step words: nonempty, positive letters -/

def IsStepWord (w : List ℕ) : Prop :=
  w ≠ [] ∧ ∀ e ∈ w, 1 ≤ e

theorem IsStepWord.append {u v : List ℕ} (hu : IsStepWord u) (hv : IsStepWord v) :
    IsStepWord (u ++ v) := by
  refine ⟨by simp [hu.1], fun e he => ?_⟩
  rcases List.mem_append.mp he with h | h
  exacts [hu.2 e h, hv.2 e h]

theorem IsStepWord.one_le_length {w : List ℕ} (hw : IsStepWord w) : 1 ≤ w.length :=
  List.length_pos_of_ne_nil hw.1

theorem IsStepWord.one_le_sum {w : List ℕ} (hw : IsStepWord w) : 1 ≤ w.sum := by
  obtain ⟨e, t, rfl⟩ := List.exists_cons_of_ne_nil hw.1
  have := hw.2 e (by simp)
  simp only [List.sum_cons]
  omega

theorem IsSternBrocotPair.isStepWord {u v : List ℕ} (h : IsSternBrocotPair u v) :
    IsStepWord u ∧ IsStepWord v := by
  induction h with
  | root =>
    refine ⟨⟨by simp, ?_⟩, ⟨by simp, ?_⟩⟩ <;> · intro e he; simp at he; omega
  | left _ ih => exact ⟨ih.1, ih.1.append ih.2⟩
  | right _ ih => exact ⟨ih.1.append ih.2, ih.2⟩

theorem IsChristoffel.isStepWord {w : List ℕ} (h : IsChristoffel w) : IsStepWord w := by
  rcases h with rfl | rfl | ⟨u, v, hp, rfl⟩
  · exact ⟨by simp, by intro e he; simp at he; omega⟩
  · exact ⟨by simp, by intro e he; simp at he; omega⟩
  · exact hp.isStepWord.1.append hp.isStepWord.2

/-! Bilinear concatenation laws -/

theorem wordRho_append (u v : List ℕ) :
    wordRho (u ++ v) = 3 ^ v.length * wordRho u + 2 ^ u.sum * wordRho v := by
  induction u with
  | nil => simp [wordRho]
  | cons e t ih =>
    simp only [List.cons_append, wordRho, List.length_append, List.sum_cons, ih, pow_add]
    ring

theorem wordDenom_append (u v : List ℕ) :
    wordDenom (u ++ v) = 3 ^ v.length * wordDenom u + 2 ^ u.sum * wordDenom v := by
  simp only [wordDenom, List.sum_append, List.length_append, pow_add]
  ring

theorem wordRho_transport (u v : List ℕ) :
    2 ^ u.sum * wordRho (v ++ u) =
      3 ^ u.length * wordRho (u ++ v) + wordDenom (u ++ v) * wordRho u := by
  simp only [wordRho_append, wordDenom, List.sum_append, List.length_append, pow_add]
  ring

/-! Parity and 3-adic legs -/

theorem wordRho_odd {w : List ℕ} (hw : IsStepWord w) : Odd (wordRho w) := by
  obtain ⟨e, t, rfl⟩ := List.exists_cons_of_ne_nil hw.1
  have he : 1 ≤ e := hw.2 e (by simp)
  obtain ⟨m, hm⟩ : Odd ((3:ℤ) ^ t.length) := Odd.pow ⟨1, by norm_num⟩
  obtain ⟨c, hc⟩ : (2:ℤ) ∣ 2 ^ e * wordRho t :=
    Dvd.dvd.mul_right (dvd_pow_self 2 (by omega)) _
  exact ⟨m + c, by simp only [wordRho]; rw [hm, hc]; ring⟩

theorem wordDenom_odd {w : List ℕ} (hw : IsStepWord w) : Odd (wordDenom w) := by
  obtain ⟨c, hc⟩ : (2:ℤ) ∣ 2 ^ w.sum :=
    dvd_pow_self 2 (by have := hw.one_le_sum; omega)
  obtain ⟨m, hm⟩ : Odd ((3:ℤ) ^ w.length) := Odd.pow ⟨1, by norm_num⟩
  exact ⟨c - m - 1, by simp only [wordDenom]; rw [hc, hm]; ring⟩

theorem wordDenom_not_three_dvd {w : List ℕ} (hw : IsStepWord w) :
    ¬ (3:ℤ) ∣ wordDenom w := by
  intro h
  have h3 : (3:ℤ) ∣ 3 ^ w.length :=
    dvd_pow_self 3 (by have := hw.one_le_length; omega)
  have h2 : (3:ℤ) ∣ 2 ^ w.sum := by
    have := h.add h3
    simpa [wordDenom] using this
  have h2n : (3:ℕ) ∣ 2 ^ w.sum := by
    have := Int.natAbs_dvd_natAbs.mpr h2
    simpa [Int.natAbs_pow] using this
  have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h2n
  omega

/-! Wronskian rigidity along the tree -/

def wordWronskian (u v : List ℕ) : ℤ :=
  wordRho u * wordDenom v - wordRho v * wordDenom u

theorem IsSternBrocotPair.wordWronskian_eq {u v : List ℕ} (h : IsSternBrocotPair u v) :
    ∃ a b : ℕ, wordWronskian u v = 2 ^ (a + 1) * 3 ^ b := by
  induction h with
  | root => exact ⟨0, 0, by norm_num [wordWronskian, wordRho, wordDenom]⟩
  | @left u v _ ih =>
    obtain ⟨a, b, hab⟩ := ih
    refine ⟨a + u.sum, b, ?_⟩
    have key : wordWronskian u (u ++ v) = 2 ^ u.sum * wordWronskian u v := by
      simp only [wordWronskian, wordRho_append, wordDenom_append]
      ring
    rw [key, hab]; ring
  | @right u v _ ih =>
    obtain ⟨a, b, hab⟩ := ih
    refine ⟨a, b + v.length, ?_⟩
    have key : wordWronskian (u ++ v) v = 3 ^ v.length * wordWronskian u v := by
      simp only [wordWronskian, wordRho_append, wordDenom_append]
      ring
    rw [key, hab]; ring

/-! gcd(rho, D) = 1 for tree members -/

theorem int_gcd_eq_one_of_odd_notdvd {r D : ℤ} (a b : ℕ) (hodd : Odd r)
    (h3 : ¬ (3:ℤ) ∣ D) (hX : (Int.gcd r D : ℤ) ∣ 2 ^ (a + 1) * 3 ^ b) :
    Int.gcd r D = 1 := by
  by_contra hg
  obtain ⟨P, hP, hPg⟩ := Nat.exists_prime_and_dvd hg
  have hPr : (P:ℤ) ∣ r :=
    dvd_trans (Int.natCast_dvd_natCast.mpr hPg) (Int.gcd_dvd_left _ _)
  have hPD : (P:ℤ) ∣ D :=
    dvd_trans (Int.natCast_dvd_natCast.mpr hPg) (Int.gcd_dvd_right _ _)
  have hPX : (P:ℤ) ∣ 2 ^ (a + 1) * 3 ^ b :=
    dvd_trans (Int.natCast_dvd_natCast.mpr hPg) hX
  have hPX' : P ∣ 2 ^ (a + 1) * 3 ^ b := by
    have := Int.natAbs_dvd_natAbs.mpr hPX
    simpa [Int.natAbs_mul, Int.natAbs_pow] using this
  have h23 : P = 2 ∨ P = 3 := by
    rcases (Nat.Prime.dvd_mul hP).mp hPX' with h | h
    · exact Or.inl ((Nat.prime_dvd_prime_iff_eq hP Nat.prime_two).mp (hP.dvd_of_dvd_pow h))
    · exact Or.inr ((Nat.prime_dvd_prime_iff_eq hP Nat.prime_three).mp (hP.dvd_of_dvd_pow h))
  rcases h23 with rfl | rfl
  · have hPr' : (2:ℤ) ∣ r := by exact_mod_cast hPr
    obtain ⟨m, hm⟩ := hodd
    obtain ⟨c, hc⟩ := hPr'
    omega
  · exact h3 (by exact_mod_cast hPD)

theorem IsSternBrocotPair.gcd_fst {u v : List ℕ} (h : IsSternBrocotPair u v) :
    Int.gcd (wordRho u) (wordDenom u) = 1 := by
  obtain ⟨a, b, hab⟩ := h.wordWronskian_eq
  refine int_gcd_eq_one_of_odd_notdvd a b (wordRho_odd h.isStepWord.1)
    (wordDenom_not_three_dvd h.isStepWord.1) ?_
  rw [← hab]
  exact dvd_sub (Dvd.dvd.mul_right (Int.gcd_dvd_left _ _) _)
    (Dvd.dvd.mul_left (Int.gcd_dvd_right _ _) _)

theorem IsSternBrocotPair.gcd_snd {u v : List ℕ} (h : IsSternBrocotPair u v) :
    Int.gcd (wordRho v) (wordDenom v) = 1 := by
  obtain ⟨a, b, hab⟩ := h.wordWronskian_eq
  refine int_gcd_eq_one_of_odd_notdvd a b (wordRho_odd h.isStepWord.2)
    (wordDenom_not_three_dvd h.isStepWord.2) ?_
  rw [← hab]
  exact dvd_sub (Dvd.dvd.mul_left (Int.gcd_dvd_right _ _) _)
    (Dvd.dvd.mul_right (Int.gcd_dvd_left _ _) _)

theorem IsChristoffel.gcd_eq_one {w : List ℕ} (h : IsChristoffel w) :
    Int.gcd (wordRho w) (wordDenom w) = 1 := by
  rcases h with rfl | rfl | ⟨u, v, hp, rfl⟩
  · norm_num [wordRho, wordDenom, Int.gcd]
  · norm_num [wordRho, wordDenom, Int.gcd]
  · exact (IsSternBrocotPair.left hp).gcd_snd

/-! Rotation transport: gcd for the whole necklace -/

theorem IsChristoffel.gcd_rotation {u v : List ℕ} (h : IsChristoffel (u ++ v)) :
    Int.gcd (wordRho (v ++ u)) (wordDenom (u ++ v)) = 1 := by
  by_contra hg
  obtain ⟨P, hP, hPg⟩ := Nat.exists_prime_and_dvd hg
  have h1 : (P:ℤ) ∣ wordRho (v ++ u) :=
    dvd_trans (Int.natCast_dvd_natCast.mpr hPg) (Int.gcd_dvd_left _ _)
  have h2 : (P:ℤ) ∣ wordDenom (u ++ v) :=
    dvd_trans (Int.natCast_dvd_natCast.mpr hPg) (Int.gcd_dvd_right _ _)
  have hstep : IsStepWord (u ++ v) := h.isStepWord
  have hkey : (P:ℤ) ∣ 3 ^ u.length * wordRho (u ++ v) := by
    have hd := dvd_sub (Dvd.dvd.mul_left h1 (2 ^ u.sum)) (Dvd.dvd.mul_right h2 (wordRho u))
    rwa [show 2 ^ u.sum * wordRho (v ++ u) - wordDenom (u ++ v) * wordRho u
        = 3 ^ u.length * wordRho (u ++ v) from by rw [wordRho_transport]; ring] at hd
  have hP3 : ¬ P = 3 := fun h3 =>
    wordDenom_not_three_dvd hstep (by subst h3; exact_mod_cast h2)
  have hrho : (P:ℤ) ∣ wordRho (u ++ v) := by
    have hnat : P ∣ 3 ^ u.length * (wordRho (u ++ v)).natAbs := by
      have := Int.natAbs_dvd_natAbs.mpr hkey
      simpa [Int.natAbs_mul, Int.natAbs_pow] using this
    rcases (Nat.Prime.dvd_mul hP).mp hnat with h' | h'
    · exact absurd ((Nat.prime_dvd_prime_iff_eq hP Nat.prime_three).mp
        (hP.dvd_of_dvd_pow h')) hP3
    · exact Int.dvd_natAbs.mp (Int.natCast_dvd_natCast.mpr h')
  have hone : P ∣ 1 := by
    have hg1 := Int.dvd_gcd hrho h2
    rw [h.gcd_eq_one] at hg1
    exact_mod_cast hg1
  exact hP.ne_one (Nat.dvd_one.mp hone)

theorem IsChristoffel.gcd_rotate {w : List ℕ} (h : IsChristoffel w) (j : ℕ) :
    Int.gcd (wordRho (w.rotate j)) (wordDenom w) = 1 := by
  have hlen : 0 < w.length := h.isStepWord.one_le_length
  have hj : j % w.length ≤ w.length := (Nat.mod_lt _ hlen).le
  rw [← List.rotate_mod, List.rotate_eq_drop_append_take hj]
  have hsplit : w.take (j % w.length) ++ w.drop (j % w.length) = w :=
    List.take_append_drop _ _
  have hrot := IsChristoffel.gcd_rotation
    (u := w.take (j % w.length)) (v := w.drop (j % w.length)) (by rwa [hsplit])
  rwa [hsplit] at hrot

/-! Floor identities and the standard factorization (mediant split) -/

theorem floor_split_left {p₁ q₁ p₂ q₂ i : ℕ} (hq₁ : 1 ≤ q₁) (hq₂ : 1 ≤ q₂)
    (hdet : p₂ * q₁ = p₁ * q₂ + 1) (hi : i ≤ q₁) :
    i * (p₁ + p₂) / (q₁ + q₂) = i * p₁ / q₁ := by
  have hq₁0 : 0 < q₁ := hq₁
  have hmod := Nat.div_add_mod (i * p₁) q₁
  have hr : i * p₁ % q₁ < q₁ := Nat.mod_lt _ hq₁0
  set f := i * p₁ / q₁ with hf
  set r := i * p₁ % q₁ with hrdef
  have hkey : i * (p₁ + p₂) * q₁ = (q₁ + q₂) * q₁ * f + r * (q₁ + q₂) + i := by
    zify at hmod hdet ⊢
    linear_combination (i : ℤ) * hdet - ((q₁ : ℤ) + (q₂ : ℤ)) * hmod
  have hlo : f * (q₁ + q₂) ≤ i * (p₁ + p₂) := by
    have h : f * (q₁ + q₂) * q₁ ≤ i * (p₁ + p₂) * q₁ := by nlinarith [hkey]
    exact Nat.le_of_mul_le_mul_right h hq₁0
  have hhi : i * (p₁ + p₂) < (f + 1) * (q₁ + q₂) := by
    have hstep : (r + 1) * (q₁ + q₂) ≤ q₁ * (q₁ + q₂) :=
      mul_le_mul_right' (Nat.succ_le_of_lt hr) _
    have h : i * (p₁ + p₂) * q₁ < (f + 1) * (q₁ + q₂) * q₁ := by
      nlinarith [hkey, hstep, hi, hq₂]
    exact lt_of_mul_lt_mul_right h (Nat.zero_le q₁)
  exact Nat.div_eq_of_lt_le hlo hhi

theorem floor_split_right {p₁ q₁ p₂ q₂ j : ℕ} (hq₁ : 1 ≤ q₁) (hq₂ : 1 ≤ q₂)
    (hdet : p₂ * q₁ = p₁ * q₂ + 1) (hj : j ≤ q₂) :
    (q₁ + j) * (p₁ + p₂) / (q₁ + q₂) = p₁ + j * p₂ / q₂ := by
  have hq₂0 : 0 < q₂ := hq₂
  have hmod := Nat.div_add_mod (j * p₂) q₂
  have hs : j * p₂ % q₂ < q₂ := Nat.mod_lt _ hq₂0
  set g := j * p₂ / q₂ with hg
  set s := j * p₂ % q₂ with hsdef
  have hkey : (q₁ + j) * (p₁ + p₂) * q₂ + q₁ + j
      = (q₁ + q₂) * q₂ * (p₁ + g) + s * (q₁ + q₂) + (q₁ + q₂) := by
    zify at hmod hdet ⊢
    linear_combination ((q₂ : ℤ) - (j : ℤ)) * hdet - ((q₁ : ℤ) + (q₂ : ℤ)) * hmod
  have hlo : (p₁ + g) * (q₁ + q₂) ≤ (q₁ + j) * (p₁ + p₂) := by
    have h : (p₁ + g) * (q₁ + q₂) * q₂ ≤ (q₁ + j) * (p₁ + p₂) * q₂ := by
      nlinarith [hkey, hj, hs]
    exact Nat.le_of_mul_le_mul_right h hq₂0
  have hhi : (q₁ + j) * (p₁ + p₂) < (p₁ + g + 1) * (q₁ + q₂) := by
    have hstep : (s + 1) * (q₁ + q₂) ≤ q₂ * (q₁ + q₂) :=
      mul_le_mul_right' (Nat.succ_le_of_lt hs) _
    have h : (q₁ + j) * (p₁ + p₂) * q₂ < (p₁ + g + 1) * (q₁ + q₂) * q₂ := by
      nlinarith [hkey, hstep, hq₁]
    exact lt_of_mul_lt_mul_right h (Nat.zero_le q₂)
  exact Nat.div_eq_of_lt_le hlo hhi

theorem length_mech (p q : ℕ) : (mech p q).length = q := by
  simp [mech]

theorem sum_map_sub_of_monotone {f : ℕ → ℕ} (hf : Monotone f) (n : ℕ) :
    (((List.range n).map fun i => f (i + 1) - f i).sum) = f n - f 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [List.range_succ, List.map_append, List.sum_append]
    have h1 : f 0 ≤ f n := hf (Nat.zero_le n)
    have h2 : f n ≤ f (n + 1) := hf (Nat.le_succ n)
    simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, add_zero, ih]
    omega

theorem sum_mech (p : ℕ) {q : ℕ} (hq : 1 ≤ q) : (mech p q).sum = p := by
  have hmono : Monotone fun i : ℕ => i * p / q :=
    fun a b hab => Nat.div_le_div_right (mul_le_mul_right' hab p)
  have h := sum_map_sub_of_monotone hmono q
  simpa [mech, Nat.mul_div_cancel_left _ (show 0 < q by omega)] using h

theorem wordDenom_mech (p : ℕ) {q : ℕ} (hq : 1 ≤ q) :
    wordDenom (mech p q) = 2 ^ p - 3 ^ q := by
  rw [wordDenom, sum_mech p hq, length_mech]

theorem mech_append {p₁ q₁ p₂ q₂ : ℕ} (hq₁ : 1 ≤ q₁) (hq₂ : 1 ≤ q₂)
    (hdet : p₂ * q₁ = p₁ * q₂ + 1) :
    mech (p₁ + p₂) (q₁ + q₂) = mech p₁ q₁ ++ mech p₂ q₂ := by
  unfold mech
  rw [List.range_add, List.map_append, List.map_map]
  congr 1
  · refine List.map_congr_left fun i hi => ?_
    have hi' : i < q₁ := List.mem_range.mp hi
    rw [floor_split_left hq₁ hq₂ hdet (show i + 1 ≤ q₁ by omega),
      floor_split_left hq₁ hq₂ hdet (show i ≤ q₁ by omega)]
  · refine List.map_congr_left fun j hj => ?_
    have hj' : j < q₂ := List.mem_range.mp hj
    simp only [Function.comp_apply]
    rw [Nat.add_assoc q₁ j 1,
      floor_split_right hq₁ hq₂ hdet (show j + 1 ≤ q₂ by omega),
      floor_split_right hq₁ hq₂ hdet (show j ≤ q₂ by omega)]
    omega

theorem mech_one_one : mech 1 1 = [1] := by decide

theorem mech_two_one : mech 2 1 = [2] := by decide

theorem mech_three_two : mech 3 2 = [1, 2] := by decide

/-! Reduced-adjacent slopes carry Stern-Brocot pairs -/

private theorem isSternBrocotPair_mech_aux :
    ∀ n a b c d : ℕ, b + d ≤ n → 1 ≤ b → 1 ≤ d → b ≤ a → a ≤ 2 * b →
      d ≤ c → c ≤ 2 * d → c * b = a * d + 1 →
      IsSternBrocotPair (mech a b) (mech c d) := by
  intro n
  induction n with
  | zero => intro a b c d hn hb hd _ _ _ _ _; omega
  | succ n ih =>
    intro a b c d hn hb hd hba ha2 hdc hc2 hdet
    rcases Nat.lt_trichotomy b d with hlt | heq | hgt
    · -- b < d : left step with parents (a, b) and (c - a, d - b)
      have hac : a < c := by
        by_contra hle
        push_neg at hle
        have h1 : c * b ≤ a * b := mul_le_mul_right' hle b
        have h2 : a * (b + 1) ≤ a * d := mul_le_mul_left' (by omega) a
        nlinarith [hdet, h1, h2]
      obtain ⟨e, rfl⟩ : ∃ e, c = a + e := ⟨c - a, by omega⟩
      obtain ⟨f, rfl⟩ : ∃ f, d = b + f := ⟨d - b, by omega⟩
      have he : 1 ≤ e := by omega
      have hf : 1 ≤ f := by omega
      have hdet' : e * b = a * f + 1 := by nlinarith [hdet]
      have hdet'' : e * (b + f) = (a + e) * f + 1 := by nlinarith [hdet']
      have hfe : f ≤ e := by
        by_contra hlt'
        push_neg at hlt'
        have h1 : (b + f) * f ≤ (a + e) * f := mul_le_mul_right' hdc f
        have h2 : (e + 1) * (b + f) ≤ f * (b + f) :=
          mul_le_mul_right' (by omega) (b + f)
        nlinarith [hdet'', h1, h2]
      have he2 : e ≤ 2 * f := by
        by_contra hgt'
        push_neg at hgt'
        have h1 : (a + e) * f ≤ 2 * (b + f) * f := mul_le_mul_right' hc2 f
        have h2 : (2 * f + 1) * (b + f) ≤ e * (b + f) :=
          mul_le_mul_right' (by omega) (b + f)
        nlinarith [hdet'', h1, h2]
      have hpair : IsSternBrocotPair (mech a b) (mech e f) :=
        ih a b e f (by omega) hb hf hba ha2 hfe he2 hdet'
      rw [mech_append hb hf hdet']
      exact IsSternBrocotPair.left hpair
    · -- b = d : the root
      subst heq
      have hac : a < c := by
        by_contra hle
        push_neg at hle
        have h1 : c * b ≤ a * b := mul_le_mul_right' hle b
        nlinarith [hdet, h1]
      obtain ⟨e, rfl⟩ : ∃ e, c = a + e := ⟨c - a, by omega⟩
      have he : 1 ≤ e := by omega
      have h1 : e * b = 1 := by nlinarith [hdet]
      have hble : b ≤ 1 :=
        le_trans (Nat.le_mul_of_pos_left b (show 0 < e by omega)) h1.le
      have hb1 : b = 1 := le_antisymm hble hb
      subst hb1
      rw [mul_one] at h1
      subst h1
      have ha1 : a = 1 := by omega
      subst ha1
      rw [show (1 + 1 : ℕ) = 2 from rfl, mech_one_one, mech_two_one]
      exact IsSternBrocotPair.root
    · -- d < b : right step with parents (a - c, b - d) and (c, d)
      have hca : c < a := by
        by_contra hle
        push_neg at hle
        have h1 : a * b ≤ c * b := mul_le_mul_right' hle b
        have h2 : a * (d + 1) ≤ a * b := mul_le_mul_left' (by omega) a
        nlinarith [hdet, h1, h2]
      obtain ⟨e, rfl⟩ : ∃ e, a = c + e := ⟨a - c, by omega⟩
      obtain ⟨f, rfl⟩ : ∃ f, b = d + f := ⟨b - d, by omega⟩
      have he : 1 ≤ e := by omega
      have hf : 1 ≤ f := by omega
      have hdet' : c * f = e * d + 1 := by nlinarith [hdet]
      have hdet'' : (c + e) * f = e * (d + f) + 1 := by nlinarith [hdet']
      have hfe : f ≤ e := by
        by_contra hlt'
        push_neg at hlt'
        have h1 : (d + f) * f ≤ (c + e) * f := mul_le_mul_right' hba f
        have h2 : (e + 1) * (d + f) ≤ f * (d + f) :=
          mul_le_mul_right' (by omega) (d + f)
        nlinarith [hdet'', h1, h2]
      have he2 : e ≤ 2 * f := by
        by_contra hgt'
        push_neg at hgt'
        have h1 : (c + e) * f ≤ 2 * (d + f) * f := mul_le_mul_right' ha2 f
        have h2 : (2 * f + 1) * (d + f) ≤ e * (d + f) :=
          mul_le_mul_right' (by omega) (d + f)
        nlinarith [hdet'', h1, h2]
      have hpair : IsSternBrocotPair (mech e f) (mech c d) :=
        ih e f c d (by omega) hf hd hfe he2 hdc hc2 hdet'
      rw [show c + e = e + c from by omega, show d + f = f + d from by omega,
        mech_append hf hd hdet']
      exact IsSternBrocotPair.right hpair

theorem isSternBrocotPair_mech {a b c d : ℕ} (hb : 1 ≤ b) (hd : 1 ≤ d)
    (hba : b ≤ a) (ha2 : a ≤ 2 * b) (hdc : d ≤ c) (hc2 : c ≤ 2 * d)
    (hdet : c * b = a * d + 1) :
    IsSternBrocotPair (mech a b) (mech c d) :=
  isSternBrocotPair_mech_aux (b + d) a b c d le_rfl hb hd hba ha2 hdc hc2 hdet

/-! Every reduced slope in [1,2] floors to a Christoffel word -/

theorem isChristoffel_mech {p q : ℕ} (hq : 1 ≤ q) (hqp : q ≤ p) (hp2 : p ≤ 2 * q)
    (hcop : Nat.gcd p q = 1) : IsChristoffel (mech p q) := by
  rcases eq_or_lt_of_le hq with hq1 | hq2
  · -- q = 1 : the base words
    have hq1' : q = 1 := hq1.symm
    subst hq1'
    have hp : p = 1 ∨ p = 2 := by omega
    rcases hp with rfl | rfl
    · exact Or.inl mech_one_one
    · exact Or.inr (Or.inl mech_two_one)
  · -- 1 < q : interior slope, Farey parents exist
    have hpq : q < p := by
      rcases eq_or_lt_of_le hqp with h | h
      · exfalso; subst h; rw [Nat.gcd_self] at hcop; omega
      · exact h
    have hp2' : p < 2 * q := by
      rcases eq_or_lt_of_le hp2 with h | h
      · exfalso
        have hdq : q ∣ Nat.gcd p q := Nat.dvd_gcd ⟨2, by omega⟩ dvd_rfl
        rw [hcop] at hdq
        have := Nat.le_of_dvd one_pos hdq
        omega
      · exact h
    have hbez : (1 : ℤ) = p * Nat.gcdA p q + q * Nat.gcdB p q := by
      have h := Nat.gcd_eq_gcd_ab p q
      rw [hcop] at h
      exact_mod_cast h
    have hqz : (q : ℤ) ≠ 0 := by exact_mod_cast (by omega : q ≠ 0)
    obtain ⟨t, ht0, htq, hdvd⟩ :
        ∃ t : ℤ, 0 ≤ t ∧ t < q ∧ (q : ℤ) ∣ (p : ℤ) * t + 1 := by
      refine ⟨(-(Nat.gcdA p q)) % q, Int.emod_nonneg _ hqz,
        Int.emod_lt_of_pos _ (by exact_mod_cast (by omega : 0 < q)), ?_⟩
      refine ⟨Nat.gcdB p q - p * ((-(Nat.gcdA p q)) / q), ?_⟩
      rw [Int.emod_def]
      linear_combination hbez
    have htne : t ≠ 0 := by
      intro h0
      rw [h0, mul_zero, zero_add] at hdvd
      have h1 : (q : ℤ) ≤ 1 := Int.le_of_dvd one_pos hdvd
      have h2 : q ≤ 1 := by exact_mod_cast h1
      omega
    obtain ⟨q₂, htnat⟩ : ∃ q₂ : ℕ, (q₂ : ℤ) = t := ⟨t.toNat, Int.toNat_of_nonneg ht0⟩
    have hq₂1 : 1 ≤ q₂ := by
      rcases Nat.eq_zero_or_pos q₂ with h0 | h1
      · exfalso; apply htne; rw [← htnat, h0]; simp
      · exact h1
    have hq₂q : q₂ < q := by
      have h : (q₂ : ℤ) < (q : ℤ) := by rw [htnat]; exact htq
      exact_mod_cast h
    have hdvdn : q ∣ p * q₂ + 1 := by
      have h2 : (q : ℤ) ∣ ((p * q₂ + 1 : ℕ) : ℤ) := by
        push_cast
        rw [htnat]
        exact hdvd
      exact_mod_cast h2
    obtain ⟨p₂, hp₂q⟩ : ∃ p₂, p₂ * q = p * q₂ + 1 :=
      ⟨(p * q₂ + 1) / q, Nat.div_mul_cancel hdvdn⟩
    have hp₂p : p₂ < p := by
      by_contra hle
      push_neg at hle
      have h1 : p * q ≤ p₂ * q := mul_le_mul_right' hle q
      have h2 : p * (q₂ + 1) ≤ p * q := mul_le_mul_left' (by omega) p
      nlinarith [hp₂q, h1, h2]
    obtain ⟨q₁, rfl⟩ : ∃ q₁, q = q₁ + q₂ := ⟨q - q₂, by omega⟩
    obtain ⟨p₁, rfl⟩ : ∃ p₁, p = p₁ + p₂ := ⟨p - p₂, by omega⟩
    have hq₁1 : 1 ≤ q₁ := by omega
    have hdetp : p₂ * q₁ = p₁ * q₂ + 1 := by nlinarith [hp₂q]
    have hdetq : (p₁ + p₂) * q₁ = p₁ * (q₁ + q₂) + 1 := by nlinarith [hdetp]
    have hq₁p₁ : q₁ ≤ p₁ := by
      by_contra hlt'
      push_neg at hlt'
      have h1 : (q₁ + q₂ + 1) * q₁ ≤ (p₁ + p₂) * q₁ :=
        mul_le_mul_right' (by omega) q₁
      have h2 : (p₁ + 1) * (q₁ + q₂) ≤ q₁ * (q₁ + q₂) :=
        mul_le_mul_right' (by omega) (q₁ + q₂)
      nlinarith [hdetq, h1, h2]
    have hp₁2 : p₁ ≤ 2 * q₁ := by
      by_contra hgt'
      push_neg at hgt'
      have h1 : (2 * q₁ + 1) * (q₁ + q₂) ≤ p₁ * (q₁ + q₂) :=
        mul_le_mul_right' (by omega) (q₁ + q₂)
      have h2 : (p₁ + p₂ + 1) * q₁ ≤ 2 * (q₁ + q₂) * q₁ :=
        mul_le_mul_right' (by omega) q₁
      nlinarith [hdetq, h1, h2]
    have hq₂p₂ : q₂ ≤ p₂ := by
      by_contra hlt'
      push_neg at hlt'
      have h1 : (q₁ + q₂ + 1) * q₂ ≤ (p₁ + p₂) * q₂ :=
        mul_le_mul_right' (by omega) q₂
      have h2 : (p₂ + 1) * (q₁ + q₂) ≤ q₂ * (q₁ + q₂) :=
        mul_le_mul_right' (by omega) (q₁ + q₂)
      nlinarith [hp₂q, h1, h2]
    have hp₂2 : p₂ ≤ 2 * q₂ := by
      by_contra hgt'
      push_neg at hgt'
      have h1 : (2 * q₂ + 1) * (q₁ + q₂) ≤ p₂ * (q₁ + q₂) :=
        mul_le_mul_right' (by omega) (q₁ + q₂)
      have h2 : (p₁ + p₂ + 1) * q₂ ≤ 2 * (q₁ + q₂) * q₂ :=
        mul_le_mul_right' (by omega) q₂
      nlinarith [hp₂q, h1, h2]
    have hpair : IsSternBrocotPair (mech p₁ q₁) (mech p₂ q₂) :=
      isSternBrocotPair_mech hq₁1 hq₂1 hq₁p₁ hp₁2 hq₂p₂ hp₂2 hdetp
    exact Or.inr (Or.inr ⟨mech p₁ q₁, mech p₂ q₂, hpair, mech_append hq₁1 hq₂1 hdetp⟩)

/-! Cycles: the accumulation identity -/

theorem ExactChain.pow_mul_eq {w : List ℕ} : ∀ {x y : ℤ}, ExactChain w x y →
    2 ^ w.sum * y = 3 ^ w.length * x + wordRho w := by
  induction w with
  | nil =>
    intro x y h
    have h' : y = x := h
    simp [wordRho, h']
  | cons e t ih =>
    intro x y h
    obtain ⟨x₁, hx₁, hchain⟩ := h
    have ht := ih hchain
    simp only [List.sum_cons, List.length_cons, wordRho]
    linear_combination (2:ℤ) ^ e * ht + (3:ℤ) ^ t.length * hx₁

theorem ExactChain.denom_mul_eq {w : List ℕ} {x : ℤ} (h : ExactChain w x x) :
    wordDenom w * x = wordRho w := by
  have hkey := h.pow_mul_eq
  simp only [wordDenom]
  linear_combination hkey

/-! Powers reduce to the base word via the geometric factor -/

def cycleGeom (s k : ℕ) : ℕ → ℤ
  | 0 => 0
  | d + 1 => 3 ^ (d * k) + 2 ^ s * cycleGeom s k d

theorem cycleGeom_nonneg (s k : ℕ) : ∀ d, 0 ≤ cycleGeom s k d
  | 0 => le_refl 0
  | d + 1 => by
    have h1 : (0:ℤ) < 3 ^ (d * k) := by positivity
    have h2 : (0:ℤ) ≤ 2 ^ s * cycleGeom s k d :=
      mul_nonneg (by positivity) (cycleGeom_nonneg s k d)
    simp only [cycleGeom]
    linarith

theorem cycleGeom_pos (s k : ℕ) (d : ℕ) : 0 < cycleGeom s k (d + 1) := by
  have h1 : (0:ℤ) < 3 ^ (d * k) := by positivity
  have h2 : (0:ℤ) ≤ 2 ^ s * cycleGeom s k d :=
    mul_nonneg (by positivity) (cycleGeom_nonneg s k d)
  simp only [cycleGeom]
  linarith

theorem sum_flatten_replicate (w : List ℕ) : ∀ d,
    ((List.replicate d w).flatten).sum = d * w.sum
  | 0 => by simp
  | d + 1 => by
    rw [List.replicate_succ, List.flatten_cons, List.sum_append,
      sum_flatten_replicate w d]
    ring

theorem length_flatten_replicate (w : List ℕ) : ∀ d,
    ((List.replicate d w).flatten).length = d * w.length
  | 0 => by simp
  | d + 1 => by
    rw [List.replicate_succ, List.flatten_cons, List.length_append,
      length_flatten_replicate w d]
    ring

theorem wordRho_flatten_replicate (w : List ℕ) : ∀ d,
    wordRho ((List.replicate d w).flatten) = wordRho w * cycleGeom w.sum w.length d
  | 0 => by simp [wordRho, cycleGeom]
  | d + 1 => by
    rw [List.replicate_succ, List.flatten_cons, wordRho_append,
      wordRho_flatten_replicate w d, length_flatten_replicate w d]
    simp only [cycleGeom]
    ring

theorem wordDenom_flatten_replicate (w : List ℕ) : ∀ d,
    wordDenom ((List.replicate d w).flatten) = wordDenom w * cycleGeom w.sum w.length d
  | 0 => by simp [wordDenom, cycleGeom]
  | d + 1 => by
    rw [List.replicate_succ, List.flatten_cons, wordDenom_append,
      wordDenom_flatten_replicate w d, length_flatten_replicate w d]
    simp only [cycleGeom]
    ring

/-! The loophole cells: |2^p - 3^q| = 1 classification -/

theorem three_pow_mod_eight : ∀ q : ℕ,
    (q % 2 = 0 ∧ 3 ^ q % 8 = 1) ∨ (q % 2 = 1 ∧ 3 ^ q % 8 = 3)
  | 0 => Or.inl ⟨rfl, rfl⟩
  | 1 => Or.inr ⟨rfl, rfl⟩
  | (q + 2) => by
    have ih := three_pow_mod_eight q
    have hpow : (3:ℕ) ^ (q + 2) = 3 ^ q * 9 := by ring
    rcases ih with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · exact Or.inl ⟨by omega, by simp [hpow, Nat.mul_mod, h2]⟩
    · exact Or.inr ⟨by omega, by simp [hpow, Nat.mul_mod, h2]⟩

theorem two_pow_sub_three_pow_natAbs_eq_one {p q : ℕ} (hp : 1 ≤ p) (hq : 1 ≤ q) :
    ((2:ℤ) ^ p - 3 ^ q).natAbs = 1 ↔
      (p = 1 ∧ q = 1) ∨ (p = 2 ∧ q = 1) ∨ (p = 3 ∧ q = 2) := by
  constructor
  · intro h
    rcases Int.natAbs_eq_iff.mp h with h' | h'
    · -- 2^p = 3^q + 1 over ℕ
      have h2 : (2:ℕ) ^ p = 3 ^ q + 1 := by
        have : (2:ℤ) ^ p = 3 ^ q + 1 := by linear_combination h'
        exact_mod_cast this
      have h3q : (3:ℕ) ≤ 3 ^ q := by
        calc (3:ℕ) = 3 ^ 1 := (pow_one 3).symm
        _ ≤ 3 ^ q := Nat.pow_le_pow_right (by norm_num) hq
      have hple : p ≤ 2 := by
        by_contra hp3
        push_neg at hp3
        obtain ⟨r, rfl⟩ : ∃ r, p = r + 3 := ⟨p - 3, by omega⟩
        have hl : (2:ℕ) ^ (r + 3) % 8 = 0 := by
          have he : (2:ℕ) ^ (r + 3) = 2 ^ r * 8 := by ring
          rw [he, Nat.mul_mod_left]
        rcases three_pow_mod_eight q with ⟨_, h8⟩ | ⟨_, h8⟩ <;>
          rw [h2, Nat.add_mod, h8] at hl <;> omega
      interval_cases p
      · exfalso
        norm_num at h2
        linarith
      · norm_num at h2
        have hq1 : q = 1 :=
          Nat.pow_right_injective (by norm_num)
            (show (3:ℕ) ^ q = 3 ^ 1 by rw [pow_one]; linarith)
        exact Or.inr (Or.inl ⟨rfl, hq1⟩)
    · -- 3^q = 2^p + 1 over ℕ
      have h2 : (3:ℕ) ^ q = 2 ^ p + 1 := by
        have : (3:ℤ) ^ q = 2 ^ p + 1 := by linear_combination -h'
        exact_mod_cast this
      rcases Nat.lt_or_ge p 3 with hp3 | hp3
      · -- p ∈ {1, 2}
        interval_cases p
        · norm_num at h2
          have hq1 : q = 1 :=
            Nat.pow_right_injective (by norm_num)
              (show (3:ℕ) ^ q = 3 ^ 1 by rw [pow_one]; linarith)
          exact Or.inl ⟨rfl, hq1⟩
        · exfalso
          norm_num at h2
          rcases Nat.lt_or_ge q 2 with hq2 | hq2
          · have hq1 : q = 1 := by omega
            subst hq1
            norm_num at h2
          · have h9 : (9:ℕ) ≤ 3 ^ q := by
              calc (9:ℕ) = 3 ^ 2 := by norm_num
              _ ≤ 3 ^ q := Nat.pow_le_pow_right (by norm_num) hq2
            linarith
      · -- p ≥ 3: q is even, factor 2^p = (3^r - 1)(3^r + 1)
        have hqeven : q % 2 = 0 := by
          obtain ⟨r, rfl⟩ : ∃ r, p = r + 3 := ⟨p - 3, by omega⟩
          have hl : (2:ℕ) ^ (r + 3) % 8 = 0 := by
            have he : (2:ℕ) ^ (r + 3) = 2 ^ r * 8 := by ring
            rw [he, Nat.mul_mod_left]
          rcases three_pow_mod_eight q with ⟨he', _⟩ | ⟨_, h8⟩
          · exact he'
          · exfalso
            rw [h2, Nat.add_mod, hl] at h8
            omega
        obtain ⟨r, rfl⟩ : ∃ r, q = 2 * r := ⟨q / 2, by omega⟩
        have hr1 : 1 ≤ r := by omega
        have h3r : 1 ≤ (3:ℕ) ^ r := Nat.one_le_pow _ _ (by norm_num)
        have h3r' : (3:ℕ) ≤ 3 ^ r := by
          calc (3:ℕ) = 3 ^ 1 := (pow_one 3).symm
          _ ≤ 3 ^ r := Nat.pow_le_pow_right (by norm_num) hr1
        have hfact : ((3:ℕ) ^ r - 1) * (3 ^ r + 1) = 2 ^ p := by
          zify [h3r]
          have h2' : ((3:ℤ)) ^ (2 * r) = 2 ^ p + 1 := by exact_mod_cast h2
          linear_combination h2'
        obtain ⟨i, hip, hia⟩ :=
          (Nat.dvd_prime_pow Nat.prime_two).mp ⟨3 ^ r + 1, hfact.symm⟩
        obtain ⟨j, hjp, hjb⟩ :=
          (Nat.dvd_prime_pow Nat.prime_two).mp ⟨3 ^ r - 1, by rw [mul_comm]; exact hfact.symm⟩
        rw [Nat.sub_eq_iff_eq_add h3r] at hia
        have hij : (2:ℕ) ^ j = 2 ^ i + 2 := by linarith [hia, hjb]
        have h2i : 1 ≤ (2:ℕ) ^ i := Nat.one_le_pow _ _ (by norm_num)
        have hi1 : 1 ≤ i := by
          by_contra hi0
          push_neg at hi0
          have : i = 0 := by omega
          subst this
          norm_num at hia
          linarith
        have hieq : i = 1 := by
          by_contra hne
          obtain ⟨i', rfl⟩ : ∃ i', i = i' + 2 := ⟨i - 2, by omega⟩
          have e1 : (2:ℕ) ^ (i' + 2) = 4 * 2 ^ i' := by ring
          have h2i' : 1 ≤ (2:ℕ) ^ i' := Nat.one_le_pow _ _ (by norm_num)
          rcases Nat.lt_or_ge j 2 with hj2 | hj2
          · have hjle : (2:ℕ) ^ j ≤ 2 ^ 1 := Nat.pow_le_pow_right (by norm_num) (by omega)
            rw [e1] at hij
            norm_num at hjle
            omega
          · obtain ⟨j', rfl⟩ : ∃ j', j = j' + 2 := ⟨j - 2, by omega⟩
            have e2 : (2:ℕ) ^ (j' + 2) = 4 * 2 ^ j' := by ring
            rw [e1, e2] at hij
            generalize (2:ℕ) ^ j' = A at hij
            generalize (2:ℕ) ^ i' = B at hij
            omega
        subst hieq
        have hjeq : j = 2 :=
          Nat.pow_right_injective (by norm_num)
            (show (2:ℕ) ^ j = 2 ^ 2 by rw [hij]; norm_num)
        have hr3 : (3:ℕ) ^ r = 3 ^ 1 := by rw [pow_one]; norm_num at hia; omega
        have hreq : r = 1 := Nat.pow_right_injective (by norm_num) hr3
        subst hreq
        have hp3' : p = 3 := by
          have h8 : (2:ℕ) ^ p = 2 ^ 3 := by
            rw [← hfact]
            norm_num
          exact Nat.pow_right_injective (by norm_num) h8
        exact Or.inr (Or.inr ⟨hp3', by norm_num⟩)
  · intro h
    rcases h with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> norm_num

/-! Rotating a power is a power of the rotation -/

private theorem flatten_replicate_append_take {w : List ℕ} {j : ℕ} (hj : j ≤ w.length) :
    ∀ d, (List.replicate d w).flatten ++ w.take j
      = w.take j ++ (List.replicate d (w.rotate j)).flatten
  | 0 => by simp
  | d + 1 => by
    have hcomm : w ++ w.take j = w.take j ++ w.rotate j := by
      rw [List.rotate_eq_drop_append_take hj, ← List.append_assoc,
        List.take_append_drop]
    rw [List.replicate_succ, List.flatten_cons, List.replicate_succ, List.flatten_cons]
    calc w ++ (List.replicate d w).flatten ++ w.take j
        = w ++ ((List.replicate d w).flatten ++ w.take j) := by
          rw [List.append_assoc]
      _ = w ++ (w.take j ++ (List.replicate d (w.rotate j)).flatten) := by
          rw [flatten_replicate_append_take hj d]
      _ = (w ++ w.take j) ++ (List.replicate d (w.rotate j)).flatten := by
          rw [List.append_assoc]
      _ = (w.take j ++ w.rotate j) ++ (List.replicate d (w.rotate j)).flatten := by
          rw [hcomm]
      _ = w.take j ++ (w.rotate j ++ (List.replicate d (w.rotate j)).flatten) := by
          rw [List.append_assoc]

theorem flatten_replicate_rotate {w : List ℕ} {j : ℕ} (hj : j ≤ w.length) (d : ℕ) :
    ((List.replicate d w).flatten).rotate j
      = (List.replicate d (w.rotate j)).flatten := by
  rcases Nat.eq_zero_or_pos d with rfl | hd
  · simp
  · obtain ⟨d', rfl⟩ : ∃ d', d = d' + 1 := ⟨d - 1, by omega⟩
    have hjlen : j ≤ ((List.replicate (d' + 1) w).flatten).length := by
      rw [length_flatten_replicate]
      calc j ≤ w.length := hj
      _ ≤ (d' + 1) * w.length := Nat.le_mul_of_pos_left _ (by omega)
    have htake : ((List.replicate (d' + 1) w).flatten).take j = w.take j := by
      rw [List.replicate_succ, List.flatten_cons, List.take_append_of_le_length hj]
    have hkey := flatten_replicate_append_take hj (d' + 1)
    rw [List.rotate_eq_drop_append_take hjlen]
    have h2 : ((List.replicate (d' + 1) w).flatten).take j ++
        (((List.replicate (d' + 1) w).flatten).drop j ++
          ((List.replicate (d' + 1) w).flatten).take j)
        = ((List.replicate (d' + 1) w).flatten).take j ++
          (List.replicate (d' + 1) (w.rotate j)).flatten := by
      rw [← List.append_assoc, List.take_append_drop, htake]
      exact hkey
    exact List.append_cancel_left h2

theorem flatten_replicate_rotate_mul {w : List ℕ} (d : ℕ) : ∀ m,
    ((List.replicate d w).flatten).rotate (m * w.length) = (List.replicate d w).flatten
  | 0 => by simp
  | m + 1 => by
    rw [show (m + 1) * w.length = w.length + m * w.length from by ring,
      ← List.rotate_rotate, flatten_replicate_rotate (le_refl w.length) d,
      List.rotate_length, flatten_replicate_rotate_mul d m]

theorem flatten_replicate_rotate_mod (w : List ℕ) (d j : ℕ) :
    ((List.replicate d w).flatten).rotate j
      = (List.replicate d (w.rotate (j % w.length))).flatten := by
  rcases Nat.eq_zero_or_pos w.length with h0 | hpos
  · have hw : w = [] := List.eq_nil_of_length_eq_zero h0
    subst hw
    have hflat : (List.replicate d ([] : List ℕ)).flatten = [] := by
      induction d with
      | zero => simp
      | succ d ih => simp [List.replicate_succ, ih]
    simp [hflat]
  · conv_lhs =>
      rw [show j = w.length * (j / w.length) + j % w.length from
        (Nat.div_add_mod j w.length).symm]
    rw [Nat.mul_comm w.length (j / w.length), ← List.rotate_rotate,
      flatten_replicate_rotate_mul d (j / w.length),
      flatten_replicate_rotate (Nat.mod_lt j hpos).le d]

/-! Rotation invariance of the denominator -/

theorem wordDenom_rotate (w : List ℕ) (j : ℕ) :
    wordDenom (w.rotate j) = wordDenom w := by
  rw [wordDenom, wordDenom, (w.rotate_perm j).sum_eq, List.length_rotate]

/-! A cycle on any rotation of any power forces a unit denominator -/

theorem cycle_rotate_pow_natAbs_denom {w : List ℕ} (hw : IsChristoffel w)
    {d : ℕ} (hd : 1 ≤ d) (j : ℕ) {x : ℤ}
    (hcyc : ExactChain (((List.replicate d w).flatten).rotate j) x x) :
    (wordDenom w).natAbs = 1 := by
  have hlen : 0 < w.length := hw.isStepWord.one_le_length
  rw [flatten_replicate_rotate_mod] at hcyc
  obtain ⟨d', rfl⟩ : ∃ d', d = d' + 1 := ⟨d - 1, by omega⟩
  have hkey := hcyc.denom_mul_eq
  rw [wordDenom_flatten_replicate, wordRho_flatten_replicate] at hkey
  have hG : 0 < cycleGeom (w.rotate (j % w.length)).sum
      (w.rotate (j % w.length)).length (d' + 1) := cycleGeom_pos _ _ _
  have hcancel : wordDenom (w.rotate (j % w.length)) * x
      = wordRho (w.rotate (j % w.length)) :=
    mul_right_cancel₀ (ne_of_gt hG) (by linear_combination hkey)
  have hdvd : wordDenom w ∣ wordRho (w.rotate (j % w.length)) := by
    rw [← wordDenom_rotate w (j % w.length)]
    exact ⟨x, hcancel.symm⟩
  have h1 : (wordDenom w).natAbs
      ∣ Int.gcd (wordRho (w.rotate (j % w.length))) (wordDenom w) :=
    Nat.dvd_gcd (Int.natAbs_dvd_natAbs.mpr hdvd) dvd_rfl
  rw [hw.gcd_rotate (j % w.length)] at h1
  exact Nat.dvd_one.mp h1

/-! Tree words are exactly the floors of reduced slopes in [1,2] -/

theorem IsSternBrocotPair.mech_rep {u v : List ℕ} (h : IsSternBrocotPair u v) :
    u = mech u.sum u.length ∧ v = mech v.sum v.length ∧
      v.sum * u.length = u.sum * v.length + 1 ∧
      u.length ≤ u.sum ∧ u.sum ≤ 2 * u.length ∧
      v.length ≤ v.sum ∧ v.sum ≤ 2 * v.length := by
  induction h with
  | root =>
    exact ⟨by decide, by decide, by decide, by decide, by decide, by decide,
      by decide⟩
  | @left u v h ih =>
    obtain ⟨hu, hv, hdet, hu1, hu2, hv1, hv2⟩ := ih
    have hul : 1 ≤ u.length := h.isStepWord.1.one_le_length
    have hvl : 1 ≤ v.length := h.isStepWord.2.one_le_length
    refine ⟨hu, ?_, ?_, hu1, hu2, ?_, ?_⟩
    · rw [List.sum_append, List.length_append, mech_append hul hvl hdet,
        ← hu, ← hv]
    · rw [List.sum_append, List.length_append]
      calc (u.sum + v.sum) * u.length
          = u.sum * u.length + v.sum * u.length := by ring
        _ = u.sum * u.length + (u.sum * v.length + 1) := by rw [hdet]
        _ = u.sum * (u.length + v.length) + 1 := by ring
    · rw [List.sum_append, List.length_append]; omega
    · rw [List.sum_append, List.length_append]; omega
  | @right u v h ih =>
    obtain ⟨hu, hv, hdet, hu1, hu2, hv1, hv2⟩ := ih
    have hul : 1 ≤ u.length := h.isStepWord.1.one_le_length
    have hvl : 1 ≤ v.length := h.isStepWord.2.one_le_length
    refine ⟨?_, hv, ?_, ?_, ?_, hv1, hv2⟩
    · rw [List.sum_append, List.length_append, mech_append hul hvl hdet,
        ← hu, ← hv]
    · rw [List.sum_append, List.length_append]
      calc v.sum * (u.length + v.length)
          = v.sum * u.length + v.sum * v.length := by ring
        _ = (u.sum * v.length + 1) + v.sum * v.length := by rw [hdet]
        _ = (u.sum + v.sum) * v.length + 1 := by ring
    · rw [List.sum_append, List.length_append]; omega
    · rw [List.sum_append, List.length_append]; omega

theorem isChristoffel_iff_exists_mech (w : List ℕ) :
    IsChristoffel w ↔ ∃ p q : ℕ, 0 < q ∧ q ≤ p ∧ p ≤ 2 * q ∧
      Nat.gcd p q = 1 ∧ w = mech p q := by
  constructor
  · rintro (rfl | rfl | ⟨u, v, hp, rfl⟩)
    · exact ⟨1, 1, by omega, le_rfl, by omega, by decide, mech_one_one.symm⟩
    · exact ⟨2, 1, by omega, by omega, by omega, by decide, mech_two_one.symm⟩
    · obtain ⟨hu, hv, hdet, hu1, hu2, hv1, hv2⟩ := hp.mech_rep
      have hul : 1 ≤ u.length := hp.isStepWord.1.one_le_length
      have hvl : 1 ≤ v.length := hp.isStepWord.2.one_le_length
      refine ⟨u.sum + v.sum, u.length + v.length, by omega, by omega, by omega,
        ?_, ?_⟩
      · have hkey : (u.sum + v.sum) * u.length
            = u.sum * (u.length + v.length) + 1 := by
          calc (u.sum + v.sum) * u.length
              = u.sum * u.length + v.sum * u.length := by ring
            _ = u.sum * u.length + (u.sum * v.length + 1) := by rw [hdet]
            _ = u.sum * (u.length + v.length) + 1 := by ring
        have hd1 : Nat.gcd (u.sum + v.sum) (u.length + v.length)
            ∣ (u.sum + v.sum) * u.length :=
          Dvd.dvd.mul_right (Nat.gcd_dvd_left _ _) _
        have hd2 : Nat.gcd (u.sum + v.sum) (u.length + v.length)
            ∣ u.sum * (u.length + v.length) :=
          Dvd.dvd.mul_left (Nat.gcd_dvd_right _ _) _
        have hsub := Nat.dvd_sub hd1 hd2
        rw [hkey, Nat.add_sub_cancel_left] at hsub
        exact Nat.dvd_one.mp hsub
      · rw [mech_append hul hvl hdet, ← hu, ← hv]
  · rintro ⟨p, q, hq, hqp, hp2, hcop, rfl⟩
    exact isChristoffel_mech hq hqp hp2 hcop

end Collatz

namespace Collatz.L375

theorem claim : L375.statement := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro p q hq hqp hp2 hcop j
    have h := (isChristoffel_mech hq hqp hp2 hcop).gcd_rotate j
    rwa [wordDenom_mech p hq] at h
  · intro p q hp hq
    exact two_pow_sub_three_pow_natAbs_eq_one hp hq
  · intro w hw d hd j x hx hcyc
    have hunit := cycle_rotate_pow_natAbs_denom hw hd j hcyc
    obtain ⟨p, q, hq, hqp, hp2, hcop, rfl⟩ :=
      (isChristoffel_iff_exists_mech _).mp hw
    rw [wordDenom_mech p hq] at hunit
    rcases (two_pow_sub_three_pow_natAbs_eq_one (by omega) hq).mp hunit with
      ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · exact Or.inl mech_one_one
    · exact Or.inr (Or.inl mech_two_one)
    · exact Or.inr (Or.inr mech_three_two)
  · exact ⟨1, by norm_num, rfl⟩
  · exact ⟨-1, by norm_num, rfl⟩
  · exact ⟨-7, by norm_num, -5, by norm_num, rfl⟩

end Collatz.L375
