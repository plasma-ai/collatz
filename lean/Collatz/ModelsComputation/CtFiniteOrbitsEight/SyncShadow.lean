import Collatz.ModelsComputation.CtFiniteOrbitsEight.Defs

/-!
# The shadow of the positive mask

Part of the eight-generator fragment (`Statement.lean`), in
`namespace Collatz.CtFiniteOrbits`, no claim surface. The combinatorial and
arithmetic core of Section 5 ("Uniform synchronization of the positive mask")
of the source page
`wiki/research/models_computation/ct_finite_orbits/eight_generators`.

Along a sequence of accepted offsets `r t`, the shadow (`syncShadow`) starts at
`0` and inserts a fresh copy of `M` after every shift: `S (t + 1) = M + S t / 2 ^ r t`.
When every set bit of `M` and every offset lie in a set `pres` and no set bit
of `M` is a sum of two or more elements of `pres`, the copies never overlap,
so the shadow's bits are exactly the shifted bits of its copies
(`testBit_syncShadow`); at a position in `pres` only the newest copy can have a
bit (`testBit_syncShadow_pres`, the page's identity (3)).

The error `e = S - A` between the shadow and an actual mask `A` obeys
`e' = 1 + ⌊S / 2 ^ r⌋ - ⌊A / 2 ^ r⌋`; for shifts `r ≥ 2` it contracts into
`{1, 2}` (`syncErr_step`), and with `e ∈ {1, 2}` the subtraction borrows
across bit `r` exactly when `S mod 2 ^ r < e` (`sync_noBorrow`,
`sync_borrow`).
-/

namespace Collatz.CtFiniteOrbits

/-! ### Windows of consecutive offsets -/

/-- The sum `r a + r (a + 1) + ⋯ + r (a + k - 1)` of `k` consecutive offsets. -/
def syncSum (r : ℕ → ℕ) (a : ℕ) : ℕ → ℕ
  | 0 => 0
  | k + 1 => syncSum r a k + r (a + k)

/-- The list `[r a, r (a + 1), …, r (a + k - 1)]` of `k` consecutive offsets. -/
def syncList (r : ℕ → ℕ) (a : ℕ) : ℕ → List ℕ
  | 0 => []
  | k + 1 => syncList r a k ++ [r (a + k)]

lemma syncList_length (r : ℕ → ℕ) (a k : ℕ) : (syncList r a k).length = k := by
  induction k with
  | zero => rfl
  | succ k ih => simp [syncList, ih]

lemma syncList_sum (r : ℕ → ℕ) (a k : ℕ) : (syncList r a k).sum = syncSum r a k := by
  induction k with
  | zero => rfl
  | succ k ih => simp [syncList, syncSum, ih]

lemma mem_syncList {r : ℕ → ℕ} {a k x : ℕ} (hx : x ∈ syncList r a k) : ∃ i, x = r i := by
  induction k with
  | zero => simp [syncList] at hx
  | succ k ih =>
    simp only [syncList, List.mem_append, List.mem_singleton] at hx
    rcases hx with hx | rfl
    · exact ih hx
    · exact ⟨_, rfl⟩

/-- Offsets at least one sum to at least their number. -/
lemma le_syncSum {r : ℕ → ℕ} (hr : ∀ i, 1 ≤ r i) (a k : ℕ) : k ≤ syncSum r a k := by
  induction k with
  | zero => exact le_rfl
  | succ k ih =>
    have := hr (a + k)
    simp only [syncSum]
    omega

/-! ### Bits of a carry-free sum -/

/-- Adding two numbers without common set bits is their bitwise or. -/
lemma testBit_add_of_disjoint (a b : ℕ) (h : ∀ i, a.testBit i = true → b.testBit i = false)
    (i : ℕ) : (a + b).testBit i = (a.testBit i || b.testBit i) := by
  induction i generalizing a b with
  | zero =>
    have h0 := h 0
    simp only [Nat.testBit_zero, decide_eq_true_eq, decide_eq_false_iff_not] at h0 ⊢
    by_cases ha : a % 2 = 1 <;> by_cases hb : b % 2 = 1 <;> simp_all <;> omega
  | succ i ih =>
    have h0 := h 0
    simp only [Nat.testBit_zero, decide_eq_true_eq, decide_eq_false_iff_not] at h0
    have hdiv : (a + b) / 2 = a / 2 + b / 2 := by omega
    rw [Nat.testBit_succ, Nat.testBit_succ, Nat.testBit_succ, hdiv]
    refine ih _ _ fun j hj => ?_
    rw [← Nat.testBit_succ] at hj ⊢
    exact h _ hj

/-! ### The shadow -/

/-- The shadow along the offsets `r`: `0`, then a fresh copy of `M` added after
each shift. -/
def syncShadow (M : ℕ) (r : ℕ → ℕ) : ℕ → ℕ
  | 0 => 0
  | t + 1 => M + syncShadow M r t / 2 ^ r t

section shadow

variable {M : ℕ} {pres : ℕ → Prop} {r : ℕ → ℕ}
  (hMp : ∀ g, M.testBit g = true → pres g)
  (hsep : ∀ g, M.testBit g = true → ∀ rs : List ℕ, 2 ≤ rs.length → (∀ x ∈ rs, pres x) →
    rs.sum ≠ g)
  (hr : ∀ t, pres (r t))

include hsep hr in
/-- No set bit of `M` is a window of two or more offsets. -/
lemma sync_sep_window {g a k : ℕ} (hg : M.testBit g = true) (hk : 2 ≤ k) :
    g ≠ syncSum r a k := by
  intro h
  refine hsep g hg (syncList r a k) (by rw [syncList_length]; exact hk) (fun x hx => ?_) ?_
  · obtain ⟨i, rfl⟩ := mem_syncList hx
    exact hr i
  · rw [syncList_sum, h]

include hsep hr in
/-- No set bit of `M` is an element of `pres` plus a nonempty window of offsets. -/
lemma sync_sep_shift {g x a k : ℕ} (hg : M.testBit g = true) (hx : pres x) (hk : 1 ≤ k) :
    g ≠ x + syncSum r a k := by
  intro h
  refine hsep g hg (x :: syncList r a k) (by simp [syncList_length]; omega)
    (fun y hy => ?_) ?_
  · rcases List.mem_cons.1 hy with rfl | hy
    · exact hx
    · obtain ⟨i, rfl⟩ := mem_syncList hy
      exact hr i
  · rw [List.sum_cons, syncList_sum, h]

include hMp hsep hr in
/-- The shadow is the carry-free union of its copies: the copy of age `k` is
`M` shifted by the last `k` offsets. -/
theorem testBit_syncShadow (t x : ℕ) :
    (syncShadow M r t).testBit x = true ↔
      ∃ k < t, M.testBit (x + syncSum r (t - k) k) = true := by
  induction t generalizing x with
  | zero => simp [syncShadow]
  | succ t ih =>
    have hdisj : ∀ i, M.testBit i = true →
        (syncShadow M r t / 2 ^ r t).testBit i = false := by
      intro i hi
      rw [Nat.testBit_div_two_pow]
      by_contra hne
      rw [Bool.not_eq_false] at hne
      obtain ⟨k, hk, hb⟩ := (ih _).1 hne
      refine sync_sep_shift hsep hr hb (hMp i hi) (a := t - k) (k := k + 1) (by omega) ?_
      rw [syncSum, show t - k + k = t by omega]
      ring
    rw [syncShadow, testBit_add_of_disjoint _ _ hdisj, Bool.or_eq_true,
      Nat.testBit_div_two_pow, ih]
    constructor
    · rintro (h | ⟨k, hk, hb⟩)
      · exact ⟨0, by omega, by simpa [syncSum] using h⟩
      · refine ⟨k + 1, by omega, ?_⟩
        rw [show t + 1 - (k + 1) = t - k by omega, syncSum, show t - k + k = t by omega]
        rwa [show x + (syncSum r (t - k) k + r t) = x + r t + syncSum r (t - k) k by ring]
    · rintro ⟨k, hk, hb⟩
      rcases k with _ | k
      · left
        simpa [syncSum] using hb
      · right
        refine ⟨k, by omega, ?_⟩
        rw [show t + 1 - (k + 1) = t - k by omega, syncSum,
          show t - k + k = t by omega] at hb
        rwa [show x + r t + syncSum r (t - k) k = x + (syncSum r (t - k) k + r t) by ring]

include hMp hsep hr in
/-- After the first insertion, the shadow agrees with `M` at every position in
`pres`: an older copy there would make a set bit of `M` a sum of offsets. -/
lemma testBit_syncShadow_pres {t x : ℕ} (ht : 1 ≤ t) (hx : pres x) :
    (syncShadow M r t).testBit x = M.testBit x := by
  rw [Bool.eq_iff_iff, testBit_syncShadow hMp hsep hr]
  constructor
  · rintro ⟨k, hk, hb⟩
    rcases k with _ | k
    · simpa [syncSum] using hb
    · exact absurd rfl (sync_sep_shift hsep hr hb hx (by omega))
  · intro h
    exact ⟨0, ht, by simpa [syncSum] using h⟩

include hMp hsep hr in
/-- After the first insertion, every set bit of `M` is a set bit of the
shadow. -/
lemma testBit_syncShadow_of_testBit {t g : ℕ} (ht : 1 ≤ t) (hg : M.testBit g = true) :
    (syncShadow M r t).testBit g = true :=
  (testBit_syncShadow hMp hsep hr t g).2 ⟨0, ht, by simpa [syncSum] using hg⟩

end shadow

/-! ### The error between the shadow and the mask -/

/-- One step of the error `e = S - A` with shift `q = 2 ^ r ≥ 4`: from `e ≥ 0`
the next error is positive and at most `max 2 (e - 1)`; from `e < 0` it
increases and stays at most `1`. -/
lemma syncErr_bounds {S A q : ℕ} (hq : 4 ≤ q) :
    (0 ≤ (S : ℤ) - A → 1 ≤ 1 + ((S / q : ℕ) : ℤ) - ((A / q : ℕ) : ℤ) ∧
      (1 + ((S / q : ℕ) : ℤ) - ((A / q : ℕ) : ℤ) ≤ 2 ∨
        1 + ((S / q : ℕ) : ℤ) - ((A / q : ℕ) : ℤ) ≤ (S : ℤ) - A - 1)) ∧
    ((S : ℤ) - A < 0 → (S : ℤ) - A < 1 + ((S / q : ℕ) : ℤ) - ((A / q : ℕ) : ℤ) ∧
      1 + ((S / q : ℕ) : ℤ) - ((A / q : ℕ) : ℤ) ≤ 1) := by
  have hS := Nat.div_add_mod S q
  have hA := Nat.div_add_mod A q
  have hSm := Nat.mod_lt S (by omega : 0 < q)
  have hAm := Nat.mod_lt A (by omega : 0 < q)
  generalize S / q = b at hS ⊢
  generalize A / q = a at hA ⊢
  generalize S % q = l at hS hSm
  generalize A % q = m at hA hAm
  subst hS hA
  have hq' : (4 : ℤ) ≤ q := by exact_mod_cast hq
  push_cast
  -- `q * D` is the error minus the difference of the remainders
  set D : ℤ := (b : ℤ) - a with hD
  have hqD : (q : ℤ) * D = (q * b + l : ℤ) - (q * a + m) - (l - m) := by rw [hD]; ring
  have hl : (l : ℤ) < q := by exact_mod_cast hSm
  have hm : (m : ℤ) < q := by exact_mod_cast hAm
  have hl0 : (0 : ℤ) ≤ l := by positivity
  have hm0 : (0 : ℤ) ≤ m := by positivity
  set e : ℤ := (q * b + l : ℤ) - (q * a + m) with he
  have h1 : 1 + (b : ℤ) - a = 1 + D := by rw [hD]; ring
  rw [h1]
  refine ⟨fun he0 => ?_, fun he0 => ?_⟩
  · have hD0 : 0 ≤ D := by
      by_contra hneg
      have : (q : ℤ) * (D + 1) ≤ 0 :=
        mul_nonpos_of_nonneg_of_nonpos (by positivity) (by omega)
      nlinarith
    refine ⟨by omega, ?_⟩
    by_cases hD1 : D ≤ 1
    · left; omega
    · right
      have : 4 * (D - 1) ≤ (q : ℤ) * (D - 1) :=
        mul_le_mul_of_nonneg_right hq' (by omega)
      nlinarith
  · have hD0 : D ≤ 0 := by
      by_contra hpos
      have : (q : ℤ) ≤ q * D := le_mul_of_one_le_right (by positivity) (by omega)
      nlinarith
    refine ⟨?_, by omega⟩
    by_cases hD1 : 0 ≤ D
    · omega
    · have : (q : ℤ) * (D + 1) ≤ 4 * (D + 1) :=
        mul_le_mul_of_nonpos_right hq' (by omega)
      nlinarith

/-- The error contracts: unless it is already in `{1, 2}`, the next error is
in `{1, 2}` or has smaller absolute value; from `{1, 2}` it stays there. -/
lemma syncErr_step {S A q : ℕ} (hq : 4 ≤ q) :
    ((S : ℤ) - A = 1 ∨ (S : ℤ) - A = 2 →
      1 + ((S / q : ℕ) : ℤ) - ((A / q : ℕ) : ℤ) = 1 ∨
        1 + ((S / q : ℕ) : ℤ) - ((A / q : ℕ) : ℤ) = 2) ∧
    (1 + ((S / q : ℕ) : ℤ) - ((A / q : ℕ) : ℤ) = 1 ∨
      1 + ((S / q : ℕ) : ℤ) - ((A / q : ℕ) : ℤ) = 2 ∨
      (1 + ((S / q : ℕ) : ℤ) - ((A / q : ℕ) : ℤ)).natAbs < ((S : ℤ) - A).natAbs ∨
      (S : ℤ) - A = 1 ∨ (S : ℤ) - A = 2) := by
  obtain ⟨hpos, hneg⟩ := syncErr_bounds (S := S) (A := A) hq
  generalize 1 + ((S / q : ℕ) : ℤ) - ((A / q : ℕ) : ℤ) = e' at hpos hneg ⊢
  generalize (S : ℤ) - A = e at hpos hneg ⊢
  rcases le_or_gt 0 e with he | he
  · obtain ⟨h1, h2⟩ := hpos he
    omega
  · obtain ⟨h1, h2⟩ := hneg he
    omega

/-! ### Borrowing across the accepted bit -/

/-- Without a borrow (`e ≤ S mod q`), subtracting `e` leaves the quotient by
`q` unchanged. -/
lemma sync_noBorrow {S A e q : ℕ} (hq : 0 < q) (hA : A + e = S) (he : e ≤ S % q) :
    A / q = S / q := by
  have hS := Nat.div_add_mod S q
  have hSm := Nat.mod_lt S hq
  have hA' : A = q * (S / q) + (S % q - e) := by omega
  rw [hA', Nat.mul_add_div hq, Nat.div_eq_of_lt (show S % q - e < q by omega), Nat.add_zero]

/-- With a borrow (`S mod q < e < q`), subtracting `e` lowers the quotient by
`q` by one. -/
lemma sync_borrow {S A e q : ℕ} (hA : A + e = S) (he : S % q < e) (heq : e < q) :
    A / q + 1 = S / q := by
  have hq : 0 < q := by omega
  have hS := Nat.div_add_mod S q
  obtain ⟨b, hb⟩ : ∃ b, S / q = b + 1 := by
    rcases h : S / q with _ | b
    · rw [h] at hS; omega
    · exact ⟨b, rfl⟩
  rw [hb] at hS ⊢
  have hA' : A = q * b + (q + S % q - e) := by
    rw [Nat.mul_add, Nat.mul_one] at hS
    omega
  rw [hA', Nat.mul_add_div hq, Nat.div_eq_of_lt (by omega), Nat.add_zero]

/-- Bit `r` of `x` is the parity of `x / 2 ^ r`. -/
lemma testBit_eq_div_two_pow (x r : ℕ) : x.testBit r = decide (x / 2 ^ r % 2 = 1) := by
  rw [← Nat.testBit_zero, Nat.testBit_div_two_pow, Nat.zero_add]

end Collatz.CtFiniteOrbits
