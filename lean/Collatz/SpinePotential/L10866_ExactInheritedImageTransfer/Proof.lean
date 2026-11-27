/-
Collatz/SpinePotential/L10866_ExactInheritedImageTransfer/Proof.lean
-- proof of claim L10866.

Wiki claim: wiki/theory/spine_potential/L10866_exact_inherited_image_transfer
(see Statement.lean for the statement transcription; the card's
_proof.md page carries the prose proof this module renders).

Proof route:

* Front recursion of `oddInputs` and the two-lift law `lift_iterate`:
  adding `c * 2^n` to a source adds `c * 3^o` to its `n`-th image and
  leaves the parity word, hence `o`, unchanged (the slope-`3^o/2^n`
  affine map of the card).
* Endpoint interval: `x < c * 2^n` gives `T^n x < c * 3^o`
  (`iterate_lt`), the integer form of the card's negative-integer
  argument; hence the support clause and `T^n(2^n + a) = 3^o + b`.
* Counting: the sources `[0, 2^(H+1))` split as `a + t * 2^H`
  (`sum_range_double`); the two lifts of a source have opposite
  parities, so the mass satisfies Pascal's rule (`mass_eq`), and
  grouping sources by their state gives the pushforward form of the
  two-lift recurrence (`sum_state`, `f_succ_pushforward`).
* Inverse form: for a source with state `(c, beta)` the two lifts hit
  the target `(o, b)` exactly when `beta` is the residue of the unique
  pre-step value (`two_lift_count`, `red_even`, `red_odd`), giving the
  recurrence for `o >= 1`.
-/
import Collatz.SpinePotential.L10866_ExactInheritedImageTransfer.Statement

namespace Collatz.L10866

open Finset

/-! ## The front recursion and the two-lift law -/

theorem oddInputs_succ_front (a n : ℕ) :
    oddInputs a (n + 1) = a % 2 + oddInputs (collatzT a) n := by
  unfold oddInputs
  rw [Finset.sum_range_succ', add_comm]
  simp [Function.iterate_succ_apply]

theorem oddInputs_succ_back (a n : ℕ) :
    oddInputs a (n + 1) = oddInputs a n + (collatzT^[n] a) % 2 := by
  unfold oddInputs
  rw [Finset.sum_range_succ]

theorem oddInputs_zero (a : ℕ) : oddInputs a 0 = 0 := by
  simp [oddInputs]

theorem collatzT_add_even {x q : ℕ} (h : x % 2 = 0) :
    collatzT (x + 2 * q) = collatzT x + q := by
  have h2 : (x + 2 * q) % 2 = 0 := by omega
  rw [collatzT_of_even h2, collatzT_of_even h]
  omega

theorem collatzT_add_odd {x q : ℕ} (h : x % 2 = 1) :
    collatzT (x + 2 * q) = collatzT x + 3 * q := by
  have h2 : (x + 2 * q) % 2 = 1 := by omega
  rw [collatzT_of_odd h2, collatzT_of_odd h]
  omega

/-- The two-lift law: shifting a source by `c * 2^n` keeps the parity
word of its first `n` steps and shifts the `n`-th image by `c * 3^o`. -/
theorem lift_iterate (n : ℕ) :
    ∀ x c : ℕ, oddInputs (x + c * 2 ^ n) n = oddInputs x n ∧
      collatzT^[n] (x + c * 2 ^ n) = collatzT^[n] x + c * 3 ^ oddInputs x n := by
  induction n with
  | zero => intro x c; simp [oddInputs_zero]
  | succ n ih =>
    intro x c
    have hq : x + c * 2 ^ (n + 1) = x + 2 * (c * 2 ^ n) := by ring
    have hpar : (x + c * 2 ^ (n + 1)) % 2 = x % 2 := by
      rw [hq]; omega
    have hT : collatzT (x + c * 2 ^ (n + 1)) = collatzT x + (c * 3 ^ (x % 2)) * 2 ^ n := by
      rw [hq]
      rcases Nat.mod_two_eq_zero_or_one x with h | h
      · rw [collatzT_add_even h, h]; ring
      · rw [collatzT_add_odd h, h]; ring
    obtain ⟨ih1, ih2⟩ := ih (collatzT x) (c * 3 ^ (x % 2))
    rw [oddInputs_succ_front, oddInputs_succ_front, hpar, hT, ih1,
      Function.iterate_succ_apply, Function.iterate_succ_apply, hT, ih2]
    refine ⟨rfl, ?_⟩
    rw [pow_add]; ring

theorem iterate_lt (n : ℕ) :
    ∀ x c : ℕ, x < c * 2 ^ n → collatzT^[n] x < c * 3 ^ oddInputs x n := by
  induction n with
  | zero => intro x c h; simpa [oddInputs_zero] using h
  | succ n ih =>
    intro x c h
    have hq : c * 2 ^ (n + 1) = 2 * (c * 2 ^ n) := by ring
    rw [oddInputs_succ_front, Function.iterate_succ_apply]
    rcases Nat.mod_two_eq_zero_or_one x with hx | hx
    · have h1 : collatzT x < c * 2 ^ n := by
        rw [collatzT_of_even hx]; omega
      have := ih (collatzT x) c h1
      rw [hx, zero_add]; exact this
    · have h1 : collatzT x < (3 * c) * 2 ^ n := by
        rw [collatzT_of_odd hx]
        have : 3 * c * 2 ^ n = 3 * (c * 2 ^ n) := by ring
        omega
      have := ih (collatzT x) (3 * c) h1
      rw [hx, pow_add, pow_one]
      calc _ < 3 * c * 3 ^ oddInputs (collatzT x) n := this
        _ = _ := by ring

theorem oddInputs_le (n : ℕ) : ∀ a : ℕ, oddInputs a n ≤ n := by
  induction n with
  | zero => intro a; simp [oddInputs_zero]
  | succ n ih =>
    intro a
    rw [oddInputs_succ_front]
    have := ih (collatzT a)
    have := Nat.mod_lt a (show 0 < 2 by norm_num)
    omega

/-- Both lifts of a source: parity count and image after one more step. -/
theorem ext_data (H a t : ℕ) :
    oddInputs (a + t * 2 ^ H) (H + 1) =
      oddInputs a H + (collatzT^[H] a + t * 3 ^ oddInputs a H) % 2 ∧
    collatzT^[H + 1] (a + t * 2 ^ H) =
      collatzT (collatzT^[H] a + t * 3 ^ oddInputs a H) := by
  obtain ⟨h1, h2⟩ := lift_iterate H a t
  refine ⟨?_, ?_⟩
  · rw [oddInputs_succ_back, h1, h2]
  · rw [Function.iterate_succ_apply', h2]

theorem f_eq_sum (H o b : ℕ) :
    f H o b = ∑ a ∈ range (2 ^ H),
      if oddInputs a H = o ∧ collatzT^[H] a = b then 1 else 0 := by
  unfold f
  rw [Finset.card_filter]

theorem sum_range_double (H : ℕ) (g : ℕ → ℕ) :
    ∑ x ∈ range (2 ^ (H + 1)), g x =
      ∑ a ∈ range (2 ^ H), (g a + g (a + 2 ^ H)) := by
  rw [pow_succ, mul_two, Finset.sum_range_add, Finset.sum_add_distrib]
  simp [add_comm]

/-! ## Support, endpoint and mass -/

theorem lt_of_oddInputs (H a : ℕ) (ha : a < 2 ^ H) :
    collatzT^[H] a < 3 ^ oddInputs a H := by
  have := iterate_lt H a 1 (by simpa using ha)
  simpa using this

theorem f_support (H o b : ℕ) (h : 0 < f H o b) : b < 3 ^ o := by
  unfold f at h
  obtain ⟨a, ha⟩ := Finset.card_pos.mp h
  rw [Finset.mem_filter, Finset.mem_range] at ha
  obtain ⟨ha1, ha2, ha3⟩ := ha
  rw [← ha2, ← ha3]
  exact lt_of_oddInputs H a ha1

theorem sum_fiber (H o : ℕ) :
    ∑ b ∈ range (3 ^ o), f H o b =
      ∑ a ∈ range (2 ^ H), if oddInputs a H = o then 1 else 0 := by
  simp_rw [f_eq_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun a ha => ?_
  by_cases h : oddInputs a H = o
  · simp only [h, true_and, ↓reduceIte]
    have hm : collatzT^[H] a ∈ range (3 ^ o) := by
      subst h
      exact Finset.mem_range.mpr (lt_of_oddInputs H a (Finset.mem_range.mp ha))
    rw [Finset.sum_ite_eq]
    simp [hm]
  · simp [h]

theorem three_pow_odd (o : ℕ) : (3 ^ o) % 2 = 1 := by
  rw [Nat.pow_mod]; norm_num

theorem parity_pair (H a : ℕ) :
    (collatzT^[H] a + 0 * 3 ^ oddInputs a H) % 2 +
      (collatzT^[H] a + 1 * 3 ^ oddInputs a H) % 2 = 1 := by
  have := three_pow_odd (oddInputs a H)
  omega

theorem mass_step (H o : ℕ) :
    (∑ a ∈ range (2 ^ (H + 1)), if oddInputs a (H + 1) = o then 1 else 0) =
      (∑ a ∈ range (2 ^ H), if oddInputs a H = o then 1 else 0) +
      (if o = 0 then 0 else ∑ a ∈ range (2 ^ H), if oddInputs a H = o - 1 then 1 else 0) := by
  rw [sum_range_double]
  have key : ∀ a ∈ range (2 ^ H),
      ((if oddInputs a (H + 1) = o then 1 else 0) +
        (if oddInputs (a + 2 ^ H) (H + 1) = o then 1 else 0)) =
      (if oddInputs a H = o then 1 else 0) +
        (if oddInputs a H + 1 = o then 1 else 0) := by
    intro a _
    have e0 := (ext_data H a 0).1
    have e1 := (ext_data H a 1).1
    simp only [zero_mul, add_zero, one_mul] at e0 e1
    have hp := parity_pair H a
    simp only [zero_mul, add_zero, one_mul] at hp
    rw [e0, e1]
    split_ifs <;> omega
  rw [Finset.sum_congr rfl key, Finset.sum_add_distrib]
  congr 1
  rcases o with _ | o
  · simp
  · simp

theorem mass_eq (H o : ℕ) :
    (∑ a ∈ range (2 ^ H), if oddInputs a H = o then 1 else 0) = Nat.choose H o := by
  induction H generalizing o with
  | zero => rcases o with _ | o <;> simp [oddInputs_zero]
  | succ H ih =>
    rw [mass_step]
    rcases o with _ | o
    · simp [ih]
    · simp [ih, Nat.choose_succ_succ, add_comm]

theorem f_zero_zero_zero : f 0 0 0 = 1 := by
  decide

theorem bij_lifts (H a' : ℕ) (h : a' < 2 ^ (H + 1)) :
    ∃! p : ℕ × ℕ, p.1 < 2 ^ H ∧ p.2 < 2 ∧ a' = p.1 + p.2 * 2 ^ H := by
  have hpos : 0 < 2 ^ H := pow_pos (by norm_num) H
  refine ⟨(a' % 2 ^ H, a' / 2 ^ H), ⟨Nat.mod_lt _ hpos, ?_, ?_⟩, ?_⟩
  · rw [Nat.div_lt_iff_lt_mul hpos]
    simpa [pow_succ, mul_comm] using h
  · have := Nat.mod_add_div a' (2 ^ H)
    rw [mul_comm] at this
    exact this.symm
  · rintro ⟨a, t⟩ ⟨h1, h2, h3⟩
    simp only at h1 h2 h3
    have hm : a' % 2 ^ H = a := by
      rw [h3, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt h1]
    have hd : a' / 2 ^ H = t := by
      rw [h3, Nat.add_mul_div_right _ _ hpos, Nat.div_eq_of_lt h1, zero_add]
    rw [hm, hd]

/-! ## The two-lift recurrence -/

theorem f_succ (H o' b' : ℕ) :
    f (H + 1) o' b' = ∑ a ∈ range (2 ^ H), ∑ t ∈ range 2,
      if oddInputs a H + (collatzT^[H] a + t * 3 ^ oddInputs a H) % 2 = o' ∧
          collatzT (collatzT^[H] a + t * 3 ^ oddInputs a H) = b'
      then 1 else 0 := by
  rw [f_eq_sum, sum_range_double]
  refine Finset.sum_congr rfl fun a _ => ?_
  have e0 := ext_data H a 0
  have e1 := ext_data H a 1
  simp only [zero_mul, add_zero, one_mul] at e0 e1
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, zero_add, zero_mul, add_zero,
    one_mul]
  rw [e0.1, e0.2, e1.1, e1.2]

theorem sum_state (H : ℕ) (G : ℕ → ℕ → ℕ) :
    ∑ a ∈ range (2 ^ H), G (oddInputs a H) (collatzT^[H] a) =
      ∑ o ∈ range (H + 1), ∑ b ∈ range (3 ^ o), f H o b * G o b := by
  simp_rw [f_eq_sum, Finset.sum_mul]
  have : ∀ o ∈ range (H + 1), ∑ b ∈ range (3 ^ o), ∑ a ∈ range (2 ^ H),
      (if oddInputs a H = o ∧ collatzT^[H] a = b then 1 else 0) * G o b =
      ∑ a ∈ range (2 ^ H), ∑ b ∈ range (3 ^ o),
      (if oddInputs a H = o ∧ collatzT^[H] a = b then 1 else 0) * G o b :=
    fun o _ => Finset.sum_comm
  rw [Finset.sum_congr rfl this, Finset.sum_comm]
  refine Finset.sum_congr rfl fun a ha => ?_
  have hc : oddInputs a H < H + 1 := Nat.lt_succ_of_le (oddInputs_le H a)
  have hb : collatzT^[H] a < 3 ^ oddInputs a H := lt_of_oddInputs H a (Finset.mem_range.mp ha)
  rw [Finset.sum_eq_single (oddInputs a H)]
  · rw [Finset.sum_eq_single (collatzT^[H] a)]
    · simp
    · intro b _ hne
      simp [Ne.symm hne]
    · intro h; exact absurd (Finset.mem_range.mpr hb) h
  · intro o _ hne
    apply Finset.sum_eq_zero
    intro b _
    simp [Ne.symm hne]
  · intro h; exact absurd (Finset.mem_range.mpr hc) h

theorem f_succ_pushforward (H o' b' : ℕ) :
    f (H + 1) o' b' =
      ∑ o ∈ range (H + 1), ∑ b ∈ range (3 ^ o), ∑ t ∈ range 2,
        if o + (b + t * 3 ^ o) % 2 = o' ∧ collatzT (b + t * 3 ^ o) = b'
        then f H o b else 0 := by
  rw [f_succ]
  rw [sum_state H (fun o b => ∑ t ∈ range 2,
    if o + (b + t * 3 ^ o) % 2 = o' ∧ collatzT (b + t * 3 ^ o) = b' then 1 else 0)]
  refine Finset.sum_congr rfl fun o _ => Finset.sum_congr rfl fun b _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun t _ => ?_
  split_ifs <;> simp

/-! ## The inverse form of the recurrence -/

theorem two_lift_count (N β k : ℕ) (hβ : β < N) (hk : k < 2 * N) :
    ((if β = k then 1 else 0) + (if β + N = k then 1 else 0) : ℕ) =
      if β = k % N then 1 else 0 := by
  have hN : 0 < N := by omega
  rcases lt_or_ge k N with h | h
  · rw [Nat.mod_eq_of_lt h]
    split_ifs <;> omega
  · have hm : k % N = k - N := by
      rw [Nat.mod_eq_sub_mod h, Nat.mod_eq_of_lt (by omega)]
    rw [hm]
    split_ifs <;> omega

theorem lift_term_eq (c β o b t : ℕ) :
    (if c + (β + t * 3 ^ c) % 2 = o ∧ collatzT (β + t * 3 ^ c) = b then 1 else 0 : ℕ) =
      (if c = o ∧ β + t * 3 ^ c = 2 * b then 1 else 0) +
      (if c + 1 = o ∧ b % 3 = 2 ∧ β + t * 3 ^ c = (2 * b - 1) / 3 then 1 else 0) := by
  generalize β + t * 3 ^ c = y
  rcases Nat.mod_two_eq_zero_or_one y with hy | hy
  · rw [collatzT_of_even hy]
    split_ifs <;> omega
  · rw [collatzT_of_odd hy]
    split_ifs <;> omega

theorem lift_sum_eq (c β o b : ℕ) (hβ : β < 3 ^ c) (ho : 1 ≤ o) (hb : b < 3 ^ o) :
    (∑ t ∈ range 2, if c + (β + t * 3 ^ c) % 2 = o ∧ collatzT (β + t * 3 ^ c) = b
      then 1 else 0 : ℕ) =
      (if c = o ∧ β = 2 * b % 3 ^ o then 1 else 0) +
      (if b % 3 = 2 then (if c + 1 = o ∧ β = ((2 * b - 1) / 3) % 3 ^ (o - 1) then 1 else 0)
        else 0) := by
  simp only [lift_term_eq, Finset.sum_add_distrib]
  congr 1
  · by_cases h : c = o
    · subst h
      simp only [Finset.sum_range_succ, Finset.sum_range_zero, zero_add, zero_mul, add_zero,
        one_mul, true_and]
      exact two_lift_count (3 ^ c) β (2 * b) hβ (by omega)
    · simp [h]
  · by_cases h : c + 1 = o
    · subst h
      by_cases h3 : b % 3 = 2
      · simp only [Finset.sum_range_succ, Finset.sum_range_zero, zero_add, zero_mul, add_zero,
          one_mul, true_and, h3, ↓reduceIte, Nat.add_sub_cancel]
        refine two_lift_count (3 ^ c) β _ hβ ?_
        rw [pow_succ] at hb
        omega
      · simp [h3]
    · simp [h]

theorem f_rec (H o b : ℕ) (ho : 1 ≤ o) (hb : b < 3 ^ o) :
    f (H + 1) o b = f H o (2 * b % 3 ^ o) +
      (if b % 3 = 2 then f H (o - 1) (((2 * b - 1) / 3) % 3 ^ (o - 1)) else 0) := by
  rw [f_succ]
  have key : ∀ a ∈ range (2 ^ H),
      (∑ t ∈ range 2, if oddInputs a H + (collatzT^[H] a + t * 3 ^ oddInputs a H) % 2 = o ∧
          collatzT (collatzT^[H] a + t * 3 ^ oddInputs a H) = b then 1 else 0 : ℕ) =
      (if oddInputs a H = o ∧ collatzT^[H] a = 2 * b % 3 ^ o then 1 else 0) +
      (if b % 3 = 2 then
        (if oddInputs a H = o - 1 ∧ collatzT^[H] a = ((2 * b - 1) / 3) % 3 ^ (o - 1)
          then 1 else 0) else 0) := by
    intro a ha
    rw [lift_sum_eq _ _ o b (lt_of_oddInputs H a (Finset.mem_range.mp ha)) ho hb]
    have : ∀ c : ℕ, (c + 1 = o) ↔ (c = o - 1) := fun c => by omega
    simp only [this]
  rw [Finset.sum_congr rfl key, Finset.sum_add_distrib, f_eq_sum, f_eq_sum]
  congr 1
  by_cases h3 : b % 3 = 2
  · simp [h3]
  · simp [h3]

/-! ## The claim -/

theorem claim : statement := by
  refine ⟨f_support, fun H o => ?_, ?_, f_zero_zero_zero, fun H a _ t _ => ext_data H a t,
    bij_lifts, f_rec, f_succ_pushforward⟩
  · rw [sum_fiber, mass_eq]
  · intro H o a _ ha
    have := (lift_iterate H a 1).2
    simp only [one_mul] at this
    subst ha
    rw [add_comm (2 ^ H) a, this, add_comm]

end Collatz.L10866
