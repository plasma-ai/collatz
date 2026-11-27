/-
Collatz/ModelsComputation/L5362_LocalWindowPotentialObstruction/Proof.lean -- proof of claim
L5362.

Wiki claim: wiki/theory/models_computation/non_well_founded_loop_exclusion/L5362_local_window_potential_obstruction
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Numeric potential: once `L ≥ k`, `H(n)` is `Hn`, read on the windows
  `n / 2^i % 2^k`, the top `n / 2^(L+1-k)` and the bottom
  `n % 2^(k-1)` (`windowPotential_eq_Hn`). Appending a `c`-bit block
  `Z` adds a block weight `Dl y c Z` that depends only on the state `y`,
  the last `k-1` bits (`Hn_concat`); block weights compose (`Dl_add`),
  the constant runs cost `c g(0^k)` and `c g(1^k)` (`Dl_zero_run`,
  `Dl_one_run`), and the state is forgotten after `k-1` bits
  (`Dl_forget`).
* Periodic integer alignment (proof section 1): `rep A U p j = [A u^j]`
  satisfies `rep (3P+q) U' p j = 3 rep P U p j + q` (`rep_three`), so the
  one- and two-step segments of the table (`q = 0, 1, 2`) give
  `H(src_j) = C + j G(u)` and `H(tgt_j) = C' + j G(u')` (`Hn_rep`) and
  weak descent gives `G(u) ≥ G(u')` (`align`). Multiplication by 3
  permutes the residues modulo `2^p - 1` for odd `p`, so `G(u) = G(u')`
  (`orbit_eq`, `G_three`, `G_pow_three`).
* In place of the card's doubling-graph coboundary and Fourier
  telescoping, the module draws from the periodic identity only the two
  facts the length-term and strictness sections use. The pair
  `U₁ = (2^p - 2)/3`, `2 U₁ + 1` (multiplied by 3: `2^p - 2` and `1`)
  differs in one bit, so `(p - k)(g(1^k) - g(0^k))` is bounded and
  `g(1^k) = g(0^k)` (`G_one`, `G_negtwo`, `G_succ_bound`, `F_ones_eq`).
  The orbit of `1` reaches `3^K`, and the cyclic weight of a padded block
  is `H` plus the padding plus terms in its top and bottom `k-1` bits
  (`leading_law`, `G_eq_Hn`), so
  `H(3^K) = L(3^K) g(0^k) + R(bottom, top)` (`Hn_pow_three`).
* The length term (proof section 4, with `c = g(0^k)`): the even segment
  `2^(K+1) → 2^K` gives `g(0^k) ≥ 0` (`F_zero_nonneg`); the exact
  all-odd segment `T^i(2^K - 1) = 3^i 2^(K-i) - 1` (`odd_chain`) with
  `L(3^(2m)) > 3m` gives `g(0^k) ≤ 0` (`Hn_ones_block`, `Hn_pred`,
  `F_zero_nonpos`).
* Strictness: strict even steps give `g(0^k) > 0` (`F_zero_pos`); strict
  odd steps make `Φ(j) = H(3^j 2^c - 1)` (independent of `c` once
  `g(1^k) = 0`) strictly decreasing while it takes finitely many values
  (`odd_contra`). `core` and `claim` assemble the two cases.
-/
import Collatz.ModelsComputation.L5362_LocalWindowPotentialObstruction.Statement

namespace Collatz.L5362

/-! ## Binary length -/

theorem lt_two_pow_binLength (n : ℕ) : n < 2 ^ binLength n :=
  Nat.lt_base_pow_length_digits (by norm_num)

theorem two_pow_binLength_le {n : ℕ} (hn : n ≠ 0) : 2 ^ binLength n ≤ 2 * n :=
  Nat.base_pow_length_digits_le 2 n (by norm_num) hn

theorem binLength_eq {n s : ℕ} (h1 : n < 2 ^ s) (h2 : 2 ^ s ≤ 2 * n) : binLength n = s := by
  have hn : n ≠ 0 := by
    rintro rfl
    have := Nat.one_le_two_pow (n := s)
    omega
  have hA := lt_two_pow_binLength n
  have hB := two_pow_binLength_le hn
  rcases lt_trichotomy (binLength n) s with h | h | h
  · have := Nat.pow_le_pow_right (by norm_num : 2 > 0) (show binLength n + 1 ≤ s by omega)
    rw [pow_succ] at this
    omega
  · exact h
  · have := Nat.pow_le_pow_right (by norm_num : 2 > 0) (show s + 1 ≤ binLength n by omega)
    rw [pow_succ] at this
    omega

theorem lt_binLength {n s : ℕ} (h : 2 ^ s ≤ n) : s < binLength n := by
  have := lt_two_pow_binLength n
  exact (Nat.pow_lt_pow_iff_right (a := 2) (by norm_num)).1 (by omega)

theorem binLength_le {n s : ℕ} (h : n < 2 ^ s) : binLength n ≤ s := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp [binLength]
  · have := two_pow_binLength_le (Nat.pos_iff_ne_zero.1 hn)
    by_contra h'
    have := Nat.pow_le_pow_right (by norm_num : 2 > 0) (show s + 1 ≤ binLength n by omega)
    rw [pow_succ] at this
    omega

theorem shift_lt {Z₁ Z₂ c₁ c₂ : ℕ} (h₁ : Z₁ < 2 ^ c₁) (h₂ : Z₂ < 2 ^ c₂) :
    Z₁ * 2 ^ c₂ + Z₂ < 2 ^ (c₁ + c₂) := by
  have := Nat.mul_le_mul_right (2 ^ c₂) (show Z₁ + 1 ≤ 2 ^ c₁ by omega)
  rw [pow_add]
  rw [add_mul, one_mul] at this
  omega

theorem binLength_concat {Y c Z : ℕ} (hY : 0 < Y) (hZ : Z < 2 ^ c) :
    binLength (Y * 2 ^ c + Z) = binLength Y + c := by
  apply binLength_eq
  · exact shift_lt (lt_two_pow_binLength Y) hZ
  · have := two_pow_binLength_le (Nat.pos_iff_ne_zero.1 hY)
    have := Nat.mul_le_mul_right (2 ^ c) this
    rw [pow_add]
    nlinarith

theorem binLength_div (n m : ℕ) : binLength (n / 2 ^ m) = binLength n - m := by
  rcases Nat.eq_zero_or_pos (n / 2 ^ m) with h | h
  · rw [h]
    have : n < 2 ^ m := by
      rcases Nat.lt_or_ge n (2 ^ m) with h' | h'
      · exact h'
      · have := (Nat.le_div_iff_mul_le (Nat.two_pow_pos m)).2 (show 1 * 2 ^ m ≤ n by omega)
        omega
    have := binLength_le this
    have h0 : binLength 0 = 0 := by simp [binLength]
    omega
  · have hm : m < binLength n := by
      apply lt_binLength
      have := (Nat.le_div_iff_mul_le (Nat.two_pow_pos m)).1 (show 1 ≤ n / 2 ^ m by omega)
      simpa using this
    apply binLength_eq
    · rw [Nat.div_lt_iff_lt_mul (Nat.two_pow_pos m), ← pow_add, Nat.sub_add_cancel hm.le]
      exact lt_two_pow_binLength n
    · have hn : n ≠ 0 := by
        rintro rfl
        simp at h
      have h2 := two_pow_binLength_le hn
      have key : 2 ^ (binLength n - m - 1) ≤ n / 2 ^ m := by
        rw [Nat.le_div_iff_mul_le (Nat.two_pow_pos m), ← pow_add]
        have : binLength n - m - 1 + m + 1 = binLength n := by omega
        rw [← this, pow_succ] at h2
        omega
      have : binLength n - m = binLength n - m - 1 + 1 := by omega
      rw [this, pow_succ]
      omega

/-! ## The numeric potential and its suffix law -/

/-- The numeric form of `H`: windows `n / 2^i % 2^k` for
`i < L + 1 - k`, the top `n / 2^(L+1-k)` and the bottom
`n % 2^(k-1)`. -/
noncomputable def Hn (k : ℕ) (F t b : ℕ → ℝ) (n : ℕ) : ℝ :=
  (∑ i ∈ Finset.range (binLength n + 1 - k), F (n / 2 ^ i % 2 ^ k)) +
    t (n / 2 ^ (binLength n + 1 - k)) + b (n % 2 ^ (k - 1))

/-- The weight of appending the `c`-bit block `Z` after the state
(last `k-1` bits) `y`. -/
noncomputable def Dl (k : ℕ) (F b : ℕ → ℝ) (y c Z : ℕ) : ℝ :=
  (∑ i ∈ Finset.range c, F ((y * 2 ^ c + Z) / 2 ^ i % 2 ^ k)) +
    b ((y * 2 ^ c + Z) % 2 ^ (k - 1)) - b y

theorem win_low {k : ℕ} (hk : 1 ≤ k) (Y Z c i : ℕ) (hi : i < c) :
    (Y * 2 ^ c + Z) / 2 ^ i % 2 ^ k = ((Y % 2 ^ (k - 1)) * 2 ^ c + Z) / 2 ^ i % 2 ^ k := by
  have hY := Nat.div_add_mod Y (2 ^ (k - 1))
  have hpow : 2 ^ (k - 1) * 2 ^ c = 2 ^ i * (2 ^ k * 2 ^ (c - 1 - i)) := by
    rw [← pow_add, ← pow_add, ← pow_add]
    congr 1
    omega
  have : Y * 2 ^ c + Z = ((Y % 2 ^ (k - 1)) * 2 ^ c + Z) +
      2 ^ i * (2 ^ k * (2 ^ (c - 1 - i) * (Y / 2 ^ (k - 1)))) := by
    calc Y * 2 ^ c + Z = (2 ^ (k - 1) * (Y / 2 ^ (k - 1)) + Y % 2 ^ (k - 1)) * 2 ^ c + Z := by
          rw [hY]
      _ = (Y % 2 ^ (k - 1)) * 2 ^ c + Z + (2 ^ (k - 1) * 2 ^ c) * (Y / 2 ^ (k - 1)) := by ring
      _ = _ := by rw [hpow]; ring
  rw [this, Nat.add_mul_div_left _ _ (Nat.two_pow_pos i), Nat.add_mul_mod_self_left]

theorem mod_concat (Y Z c m : ℕ) : (Y * 2 ^ c + Z) % m = ((Y % m) * 2 ^ c + Z) % m := by
  have : Y * 2 ^ c + Z = (Y % m) * 2 ^ c + Z + m * (Y / m * 2 ^ c) := by
    conv_lhs => rw [← Nat.mod_add_div Y m]
    ring
  rw [this, Nat.add_mul_mod_self_left]

theorem div_concat {Y Z c : ℕ} (hZ : Z < 2 ^ c) : (Y * 2 ^ c + Z) / 2 ^ c = Y := by
  rw [add_comm, Nat.add_mul_div_right _ _ (Nat.two_pow_pos c), Nat.div_eq_of_lt hZ, zero_add]

section Potential

variable {k : ℕ} {F t b : ℕ → ℝ}

/-- The suffix law: appending a `c`-bit block `Z` to `Y` adds the block
weight from the state `Y % 2^(k-1)`. -/
theorem Hn_concat (hk : 1 ≤ k) {Y c Z : ℕ} (hZ : Z < 2 ^ c) (hLY : k ≤ binLength Y + 1)
    (hL : binLength (Y * 2 ^ c + Z) = binLength Y + c) :
    Hn k F t b (Y * 2 ^ c + Z) = Hn k F t b Y + Dl k F b (Y % 2 ^ (k - 1)) c Z := by
  unfold Hn Dl
  rw [hL]
  have hsplit : binLength Y + c + 1 - k = c + (binLength Y + 1 - k) := by omega
  rw [hsplit, Finset.sum_range_add]
  have hdiv := div_concat (Y := Y) hZ
  have hhigh : ∀ x, (Y * 2 ^ c + Z) / 2 ^ (c + x) = Y / 2 ^ x := by
    intro x
    rw [pow_add, ← Nat.div_div_eq_div_mul, hdiv]
  have hlow : ∑ x ∈ Finset.range c, F ((Y * 2 ^ c + Z) / 2 ^ x % 2 ^ k) =
      ∑ x ∈ Finset.range c, F (((Y % 2 ^ (k - 1)) * 2 ^ c + Z) / 2 ^ x % 2 ^ k) := by
    apply Finset.sum_congr rfl
    intro x hx
    rw [win_low hk Y Z c x (Finset.mem_range.1 hx)]
  simp only [hhigh]
  rw [hlow, mod_concat Y Z c (2 ^ (k - 1))]
  ring

theorem Hn_concat' (hk : 1 ≤ k) {Y c Z : ℕ} (hY : 0 < Y) (hZ : Z < 2 ^ c)
    (hLY : k ≤ binLength Y + 1) :
    Hn k F t b (Y * 2 ^ c + Z) = Hn k F t b Y + Dl k F b (Y % 2 ^ (k - 1)) c Z :=
  Hn_concat hk hZ hLY (binLength_concat hY hZ)

end Potential

/-! ## Block weights -/

theorem state_mod {s x : ℕ} (k : ℕ) (hx : x < 2 ^ (k - 1)) :
    (s * 2 ^ (k - 1) + x) % 2 ^ (k - 1) = x := by
  rw [mul_comm, Nat.mul_add_mod, Nat.mod_eq_of_lt hx]

theorem ones_split (P Q : ℕ) (hP : 1 ≤ P) (hQ : 1 ≤ Q) :
    (P - 1) * Q + (Q - 1) = (P - 1) + P * (Q - 1) := by
  zify [hP, hQ]
  ring

theorem ones_state {k : ℕ} (c : ℕ) :
    ((2 ^ (k - 1) - 1) * 2 ^ c + (2 ^ c - 1)) % 2 ^ (k - 1) = 2 ^ (k - 1) - 1 := by
  rw [ones_split _ _ Nat.one_le_two_pow Nat.one_le_two_pow, Nat.add_mul_mod_self_left,
    Nat.mod_eq_of_lt (by have := Nat.one_le_two_pow (n := k - 1); omega)]

section Potential

variable {k : ℕ} {F t b : ℕ → ℝ}

/-- Block weights compose: reading `Z₁` then `Z₂` from the state `y`. -/
theorem Dl_add (hk : 1 ≤ k) {y c₁ c₂ Z₁ Z₂ : ℕ} (hy : y < 2 ^ (k - 1)) (h₁ : Z₁ < 2 ^ c₁)
    (h₂ : Z₂ < 2 ^ c₂) :
    Dl k F b y (c₁ + c₂) (Z₁ * 2 ^ c₂ + Z₂) =
      Dl k F b y c₁ Z₁ + Dl k F b ((y * 2 ^ c₁ + Z₁) % 2 ^ (k - 1)) c₂ Z₂ := by
  set Y := 2 ^ (k - 1) + y with hYdef
  have hY : 0 < Y := by positivity
  have hYm : Y % 2 ^ (k - 1) = y := by
    rw [hYdef, Nat.add_mod_left, Nat.mod_eq_of_lt hy]
  have hLY : k ≤ binLength Y + 1 := by
    have := lt_binLength (show 2 ^ (k - 1) ≤ Y by omega)
    omega
  have e1 := Hn_concat' (F := F) (t := fun _ => 0) (b := b) hk hY (shift_lt h₁ h₂) hLY
  have hY1 : 0 < Y * 2 ^ c₁ + Z₁ := by positivity
  have hLY1 : k ≤ binLength (Y * 2 ^ c₁ + Z₁) + 1 := by
    rw [binLength_concat hY h₁]
    omega
  have e2 := Hn_concat' (F := F) (t := fun _ => 0) (b := b) hk hY1 h₂ hLY1
  have e3 := Hn_concat' (F := F) (t := fun _ => 0) (b := b) hk hY h₁ hLY
  have hre : (Y * 2 ^ c₁ + Z₁) * 2 ^ c₂ + Z₂ = Y * 2 ^ (c₁ + c₂) + (Z₁ * 2 ^ c₂ + Z₂) := by
    rw [pow_add]
    ring
  rw [hre, e1, mod_concat, hYm] at e2
  rw [hYm] at e1 e3
  linarith

theorem Dl_zero_run (hk : 1 ≤ k) (c : ℕ) : Dl k F b 0 c 0 = c * F 0 := by
  induction c with
  | zero =>
    unfold Dl
    simp
  | succ c ih =>
    have h := Dl_add (F := F) (b := b) hk (y := 0) (c₁ := c) (c₂ := 1) (Z₁ := 0) (Z₂ := 0)
      (by positivity) (by positivity) (by norm_num)
    simp only [zero_mul, add_zero, Nat.zero_mod] at h
    rw [h, ih]
    unfold Dl
    simp
    ring

theorem Dl_one_run (hk : 1 ≤ k) (c : ℕ) :
    Dl k F b (2 ^ (k - 1) - 1) c (2 ^ c - 1) = c * F (2 ^ k - 1) := by
  have hP := Nat.one_le_two_pow (n := k - 1)
  have hk2 : 2 ^ k = 2 * 2 ^ (k - 1) := by
    rw [← pow_succ']
    congr 1
    omega
  induction c with
  | zero =>
    unfold Dl
    simp [Nat.mod_eq_of_lt (show 2 ^ (k - 1) - 1 < 2 ^ (k - 1) by omega)]
  | succ c ih =>
    have hQ := Nat.one_le_two_pow (n := c)
    have h := Dl_add (F := F) (b := b) hk (y := 2 ^ (k - 1) - 1) (c₁ := c) (c₂ := 1)
      (Z₁ := 2 ^ c - 1) (Z₂ := 1) (by omega) (by omega) (by norm_num)
    have hre : (2 ^ c - 1) * 2 ^ 1 + 1 = 2 ^ (c + 1) - 1 := by
      rw [pow_succ]
      omega
    rw [hre, ones_state, ih] at h
    rw [h]
    unfold Dl
    have e1 : (2 ^ (k - 1) - 1) * 2 ^ 1 + 1 = 2 ^ k - 1 := by omega
    have e2 : (2 ^ k - 1) % 2 ^ (k - 1) = 2 ^ (k - 1) - 1 := by
      rw [show 2 ^ k - 1 = (2 ^ (k - 1) - 1) + 2 ^ (k - 1) * 1 by omega,
        Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (by omega)]
    simp only [e1, e2, Finset.sum_range_one, pow_zero, Nat.div_one,
      Nat.mod_eq_of_lt (show 2 ^ k - 1 < 2 ^ k by omega)]
    push_cast
    ring

theorem Dl_zeros (hk : 1 ≤ k) {y c : ℕ} (hy : y < 2 ^ (k - 1)) (hc : k - 1 ≤ c) :
    Dl k F b y c 0 = Dl k F b y (k - 1) 0 + ((c - (k - 1) : ℕ) : ℝ) * F 0 := by
  obtain ⟨d, rfl⟩ : ∃ d, c = k - 1 + d := ⟨c - (k - 1), by omega⟩
  have h := Dl_add (F := F) (b := b) hk hy (c₁ := k - 1) (c₂ := d) (Z₁ := 0) (Z₂ := 0)
    (by positivity) (by positivity)
  simp only [zero_mul, add_zero, Nat.mul_mod_left] at h
  rw [h, Dl_zero_run hk, Nat.add_sub_cancel_left]

theorem Dl_ones (hk : 1 ≤ k) {y c : ℕ} (hy : y < 2 ^ (k - 1)) (hc : k - 1 ≤ c) :
    Dl k F b y c (2 ^ c - 1) =
      Dl k F b y (k - 1) (2 ^ (k - 1) - 1) + ((c - (k - 1) : ℕ) : ℝ) * F (2 ^ k - 1) := by
  obtain ⟨d, rfl⟩ : ∃ d, c = k - 1 + d := ⟨c - (k - 1), by omega⟩
  have hP := Nat.one_le_two_pow (n := k - 1)
  have hQ := Nat.one_le_two_pow (n := d)
  have h := Dl_add (F := F) (b := b) hk hy (c₁ := k - 1) (c₂ := d) (Z₁ := 2 ^ (k - 1) - 1)
    (Z₂ := 2 ^ d - 1) (by omega) (by omega)
  have hre : (2 ^ (k - 1) - 1) * 2 ^ d + (2 ^ d - 1) = 2 ^ (k - 1 + d) - 1 := by
    rw [pow_add]
    zify [hP, hQ, Nat.one_le_two_pow (n := k - 1 + d), Nat.mul_le_mul hP hQ]
    ring
  rw [hre, state_mod k (by omega), Dl_one_run hk] at h
  rw [h, Nat.add_sub_cancel_left]

/-- After `k-1` bits the state is forgotten. -/
theorem Dl_forget (hk : 1 ≤ k) {s c Z : ℕ} (hs : s < 2 ^ (k - 1)) (hc : k - 1 ≤ c)
    (hZ : Z < 2 ^ c) :
    Dl k F b s c Z = Dl k F b s (k - 1) (Z / 2 ^ (c - (k - 1))) +
      Dl k F b (Z / 2 ^ (c - (k - 1))) (c - (k - 1)) (Z % 2 ^ (c - (k - 1))) := by
  obtain ⟨d, rfl⟩ : ∃ d, c = k - 1 + d := ⟨c - (k - 1), by omega⟩
  rw [Nat.add_sub_cancel_left]
  have hZt : Z / 2 ^ d < 2 ^ (k - 1) := by
    rw [Nat.div_lt_iff_lt_mul (Nat.two_pow_pos d), ← pow_add]
    exact hZ
  have h := Dl_add (F := F) (b := b) hk hs (c₁ := k - 1) (c₂ := d) hZt
    (Nat.mod_lt Z (Nat.two_pow_pos d))
  rw [Nat.div_add_mod', state_mod k hZt] at h
  exact h

end Potential

/-! ## Periodic integer alignment -/

/-- `rep A U p j = [A u^j]`: the prefix `A` followed by `j` copies of
the `p`-bit block `U`. -/
def rep (A U p : ℕ) : ℕ → ℕ
  | 0 => A
  | j + 1 => rep A U p j * 2 ^ p + U

/-- The cyclic block weight `G(u)`: the weight of the `p`-bit block `U`
read from its own last `k-1` bits. -/
noncomputable def G (k : ℕ) (F b : ℕ → ℝ) (p U : ℕ) : ℝ :=
  Dl k F b (U % 2 ^ (k - 1)) p U

/-- The geometric-series identity `3[P u^j] + q = [(3P+q) (u')^j]`. -/
theorem rep_three {A U U' p q : ℕ} (h : 3 * U + q = q * 2 ^ p + U') (j : ℕ) :
    rep (3 * A + q) U' p j = 3 * rep A U p j + q := by
  induction j with
  | zero => rfl
  | succ j ih =>
    simp only [rep]
    rw [ih]
    linarith

theorem rep_ge {A U p : ℕ} (hA : 1 ≤ A) (hp : 1 ≤ p) (j : ℕ) : j + 1 ≤ rep A U p j := by
  induction j with
  | zero => exact hA
  | succ j ih =>
    simp only [rep]
    have : 2 ≤ 2 ^ p := by
      calc 2 = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ p := Nat.pow_le_pow_right (by norm_num) hp
    nlinarith

theorem rep_mod {A U p m : ℕ} (hp : m ≤ p) (j : ℕ) : rep A U p (j + 1) % 2 ^ m = U % 2 ^ m := by
  simp only [rep]
  rw [Nat.add_mod, Nat.mod_eq_zero_of_dvd (Dvd.dvd.mul_left (pow_dvd_pow 2 hp) _), zero_add,
    Nat.mod_mod]

theorem slope_le {x y Cs Ct : ℝ} {J : ℕ} (h : ∀ j : ℕ, J ≤ j → Ct + j * y ≤ Cs + j * x) :
    y ≤ x := by
  by_contra hxy
  rw [not_le] at hxy
  obtain ⟨j, hj⟩ := exists_nat_gt (max (J : ℝ) ((Cs - Ct) / (y - x)))
  have h1 := h j (by exact_mod_cast (le_of_lt (lt_of_le_of_lt (le_max_left _ _) hj)))
  have h2 : (Cs - Ct) / (y - x) < j := lt_of_le_of_lt (le_max_right _ _) hj
  rw [div_lt_iff₀ (by linarith)] at h2
  nlinarith

theorem three_mod_two_pow {p : ℕ} (hp : Odd p) : (2 ^ p - 1) % 3 = 1 := by
  obtain ⟨m, rfl⟩ := hp
  have h2 : 2 ^ (2 * m + 1) % 3 = 2 := by
    rw [pow_succ, pow_mul, Nat.mul_mod, Nat.pow_mod]
    norm_num
  have h1 := Nat.one_le_two_pow (n := 2 * m + 1)
  generalize 2 ^ (2 * m + 1) = X at h1 h2 ⊢
  omega

/-- Multiplication by 3 permutes the residues modulo `2^p - 1` for odd
`p`, so a weakly decreasing function along it is invariant. -/
theorem orbit_eq {p : ℕ} (hp : Odd p) (f : ℕ → ℝ)
    (h : ∀ U, U < 2 ^ p - 1 → f (3 * U % (2 ^ p - 1)) ≤ f U) :
    ∀ U, U < 2 ^ p - 1 → f (3 * U % (2 ^ p - 1)) = f U := by
  set M := 2 ^ p - 1 with hMdef
  have hM3 : M % 3 = 1 := three_mod_two_pow hp
  have hMpos : 0 < M := by omega
  have hcop : Nat.gcd M 3 = 1 := by
    rw [Nat.gcd_comm, Nat.gcd_rec, hM3]
    norm_num
  have hinj : Set.InjOn (fun U => 3 * U % M) (Finset.range M) := by
    intro U hU V hV hUV
    simp only [Finset.coe_range, Set.mem_Iio] at hU hV
    have h3 : 3 * U ≡ 3 * V [MOD M] := hUV
    have h4 := Nat.ModEq.cancel_left_of_coprime hcop h3
    unfold Nat.ModEq at h4
    rwa [Nat.mod_eq_of_lt hU, Nat.mod_eq_of_lt hV] at h4
  have himg : (Finset.range M).image (fun U => 3 * U % M) = Finset.range M := by
    apply Finset.eq_of_subset_of_card_le
    · intro x hx
      simp only [Finset.mem_image, Finset.mem_range] at hx ⊢
      obtain ⟨a, _, rfl⟩ := hx
      exact Nat.mod_lt _ hMpos
    · rw [Finset.card_image_of_injOn hinj]
  have hsum : ∑ U ∈ Finset.range M, (f U - f (3 * U % M)) = 0 := by
    rw [Finset.sum_sub_distrib, ← Finset.sum_image hinj (f := f), himg, sub_self]
  intro U hU
  have := (Finset.sum_eq_zero_iff_of_nonneg
    (fun i hi => sub_nonneg.2 (h i (Finset.mem_range.1 hi)))).1 hsum U (Finset.mem_range.2 hU)
  linarith

section Potential

variable {k : ℕ} {F t b : ℕ → ℝ}

theorem Hn_rep (hk : 1 ≤ k) {A U p c B : ℕ} (hA : 1 ≤ A) (hp : k ≤ p) (hU : U < 2 ^ p)
    (hB : B < 2 ^ c) (j : ℕ) :
    Hn k F t b (rep A U p (j + 1) * 2 ^ c + B) =
      Hn k F t b (rep A U p 1 * 2 ^ c + B) + j * G k F b p U := by
  have hp1 : 1 ≤ p := by omega
  have hpos : ∀ j, 0 < rep A U p j := fun j => by have := rep_ge (U := U) hA hp1 j; omega
  have hL : ∀ j, k ≤ binLength (rep A U p (j + 1)) + 1 := by
    intro j
    have h1 : 2 ^ (k - 1) ≤ rep A U p (j + 1) := by
      simp only [rep]
      have := hpos j
      have : 2 ^ (k - 1) ≤ 2 ^ p := Nat.pow_le_pow_right (by norm_num) (by omega)
      nlinarith
    have := lt_binLength h1
    omega
  have hcore : ∀ j, Hn k F t b (rep A U p (j + 1)) =
      Hn k F t b (rep A U p 1) + j * G k F b p U := by
    intro j
    induction j with
    | zero => simp
    | succ j ih =>
      show Hn k F t b (rep A U p (j + 1) * 2 ^ p + U) = _
      rw [Hn_concat' hk (hpos _) hU (hL j), rep_mod (by omega), ih]
      unfold G
      push_cast
      ring
  rw [Hn_concat' hk (hpos _) hB (hL j), Hn_concat' hk (hpos _) hB (hL 0), rep_mod (by omega),
    rep_mod (by omega), hcore j]
  ring

/-- The alignment inequality `G(u) ≥ G(u')`, `u' = 3u mod (2^p - 1)`,
from weak descent along the one- and two-step segments
`[P u^j Q 0 1] → ... → [(3P+q) (u')^j s]`. -/
theorem align (hk : 1 ≤ k) {N : ℕ}
    (hw : ∀ n, N ≤ n → Hn k F t b (collatzT n) ≤ Hn k F t b n)
    {p U : ℕ} (hp : k ≤ p) (hU : U < 2 ^ p - 1) :
    G k F b p (3 * U % (2 ^ p - 1)) ≤ G k F b p U := by
  have hp1 : 1 ≤ p := by omega
  have hM1 := Nat.one_le_two_pow (n := p)
  obtain ⟨q, U', hrel, hq, hU', hU'def⟩ : ∃ q U' : ℕ, 3 * U + q = q * 2 ^ p + U' ∧ q ≤ 2 ∧
      U' < 2 ^ p ∧ U' = 3 * U % (2 ^ p - 1) := by
    refine ⟨3 * U / (2 ^ p - 1), 3 * U % (2 ^ p - 1), ?_, ?_, ?_, rfl⟩
    · have hdm := Nat.div_add_mod (3 * U) (2 ^ p - 1)
      generalize 3 * U / (2 ^ p - 1) = q at hdm ⊢
      generalize 3 * U % (2 ^ p - 1) = r at hdm ⊢
      generalize hM : 2 ^ p - 1 = M at hdm
      have : 2 ^ p = M + 1 := by omega
      rw [this]
      linarith
    · have : 3 * U / (2 ^ p - 1) < 3 := by
        rw [Nat.div_lt_iff_lt_mul (by omega)]
        omega
      omega
    · have := Nat.mod_lt (3 * U) (show 0 < 2 ^ p - 1 by omega)
      omega
  rw [← hU'def]
  have hU2 : U < 2 ^ p := by omega
  have hr' := rep_three (A := 1) hrel
  have hge := rep_ge (A := 1) (U := U) le_rfl hp1
  interval_cases q
  · -- q = 0: [P u^j 0 0 1] → [.. 1 0] → [(3P) (u')^j 1]
    refine slope_le (J := N) (Cs := Hn k F t b (rep 1 U p 1 * 2 ^ 3 + 1))
      (Ct := Hn k F t b (rep (3 * 1 + 0) U' p 1 * 2 ^ 1 + 1)) (fun j hj => ?_)
    rw [← Hn_rep hk le_rfl hp hU2 (by norm_num), ← Hn_rep hk (by norm_num) hp hU' (by norm_num)]
    set r := rep 1 U p (j + 1)
    have hrr := hr' (j + 1)
    have hrj := hge (j + 1)
    have e1 : collatzT (r * 2 ^ 3 + 1) = 12 * r + 2 := by
      rw [collatzT_of_odd (by omega)]
      omega
    have e2 : collatzT (12 * r + 2) = rep (3 * 1 + 0) U' p (j + 1) * 2 ^ 1 + 1 := by
      rw [collatzT_of_even (by omega)]
      omega
    have h1 := hw (r * 2 ^ 3 + 1) (by omega)
    have h2 := hw (12 * r + 2) (by omega)
    rw [e1] at h1
    rw [e2] at h2
    linarith
  · -- q = 1: [P u^j 0 1] → [(3P+1) (u')^j 0]
    refine slope_le (J := N) (Cs := Hn k F t b (rep 1 U p 1 * 2 ^ 2 + 1))
      (Ct := Hn k F t b (rep (3 * 1 + 1) U' p 1 * 2 ^ 1 + 0)) (fun j hj => ?_)
    rw [← Hn_rep hk le_rfl hp hU2 (by norm_num), ← Hn_rep hk (by norm_num) hp hU' (by norm_num)]
    set r := rep 1 U p (j + 1)
    have hrr := hr' (j + 1)
    have hrj := hge (j + 1)
    have e1 : collatzT (r * 2 ^ 2 + 1) = rep (3 * 1 + 1) U' p (j + 1) * 2 ^ 1 + 0 := by
      rw [collatzT_of_odd (by omega)]
      omega
    have h1 := hw (r * 2 ^ 2 + 1) (by omega)
    rw [e1] at h1
    exact h1
  · -- q = 2: [P u^j 1 0 1] → [.. 0 0] → [(3P+2) (u')^j 0]
    refine slope_le (J := N) (Cs := Hn k F t b (rep 1 U p 1 * 2 ^ 3 + 5))
      (Ct := Hn k F t b (rep (3 * 1 + 2) U' p 1 * 2 ^ 1 + 0)) (fun j hj => ?_)
    rw [← Hn_rep hk le_rfl hp hU2 (by norm_num), ← Hn_rep hk (by norm_num) hp hU' (by norm_num)]
    set r := rep 1 U p (j + 1)
    have hrr := hr' (j + 1)
    have hrj := hge (j + 1)
    have e1 : collatzT (r * 2 ^ 3 + 5) = 12 * r + 8 := by
      rw [collatzT_of_odd (by omega)]
      omega
    have e2 : collatzT (12 * r + 8) = rep (3 * 1 + 2) U' p (j + 1) * 2 ^ 1 + 0 := by
      rw [collatzT_of_even (by omega)]
      omega
    have h1 := hw (r * 2 ^ 3 + 5) (by omega)
    have h2 := hw (12 * r + 8) (by omega)
    rw [e1] at h1
    rw [e2] at h2
    linarith

/-- The periodic identity `G(u) = G(u')` for odd `p ≥ k`. -/
theorem G_three (hk : 1 ≤ k) {N : ℕ}
    (hw : ∀ n, N ≤ n → Hn k F t b (collatzT n) ≤ Hn k F t b n)
    {p : ℕ} (hp : Odd p) (hkp : k ≤ p) :
    ∀ U, U < 2 ^ p - 1 → G k F b p (3 * U % (2 ^ p - 1)) = G k F b p U :=
  orbit_eq hp _ (fun _ hU => align hk hw hkp hU)

theorem G_pow_three (hk : 1 ≤ k) {N : ℕ}
    (hw : ∀ n, N ≤ n → Hn k F t b (collatzT n) ≤ Hn k F t b n)
    {p : ℕ} (hp : Odd p) (hkp : k ≤ p) (K : ℕ) :
    G k F b p (3 ^ K % (2 ^ p - 1)) = G k F b p (1 % (2 ^ p - 1)) := by
  have hM : 0 < 2 ^ p - 1 := by
    have : 2 ^ 1 ≤ 2 ^ p := Nat.pow_le_pow_right (by norm_num) (by omega)
    omega
  induction K with
  | zero => simp
  | succ K ih =>
    rw [pow_succ', ← Nat.mul_mod_mod, G_three hk hw hp hkp _ (Nat.mod_lt _ hM), ih]

end Potential

/-! ## Explicit block weights and the equality of the constant runs -/

theorem bdd2 (f : ℕ → ℕ → ℝ) (n : ℕ) : ∃ B : ℝ, ∀ x < n, ∀ y < n, |f x y| ≤ B := by
  refine ⟨∑ x ∈ Finset.range n, ∑ y ∈ Finset.range n, |f x y|, fun x hx y hy => ?_⟩
  calc |f x y| ≤ ∑ y ∈ Finset.range n, |f x y| :=
        Finset.single_le_sum (f := fun y => |f x y|) (fun _ _ => abs_nonneg _)
          (Finset.mem_range.2 hy)
    _ ≤ ∑ x ∈ Finset.range n, ∑ y ∈ Finset.range n, |f x y| :=
        Finset.single_le_sum (f := fun x => ∑ y ∈ Finset.range n, |f x y|)
          (fun _ _ => Finset.sum_nonneg (fun _ _ => abs_nonneg _)) (Finset.mem_range.2 hx)

theorem nonpos_of_mul_le {a C : ℝ} {m₀ : ℕ} (h : ∀ m : ℕ, m₀ ≤ m → (m : ℝ) * a ≤ C) : a ≤ 0 := by
  by_contra ha
  rw [not_le] at ha
  obtain ⟨m, hm⟩ := exists_nat_gt (max (m₀ : ℝ) (C / a))
  have h1 := h m (by exact_mod_cast (le_of_lt (lt_of_le_of_lt (le_max_left _ _) hm)))
  have h2 : C / a < m := lt_of_le_of_lt (le_max_right _ _) hm
  rw [div_lt_iff₀ ha] at h2
  linarith

section Potential

variable {k : ℕ} {F t b : ℕ → ℝ}

theorem G_one (hk : 1 ≤ k) {p : ℕ} (hp : k ≤ p) :
    G k F b p 1 = Dl k F b (1 % 2 ^ (k - 1)) (k - 1) 0 + ((p - k : ℕ) : ℝ) * F 0 +
      Dl k F b 0 1 1 := by
  unfold G
  obtain ⟨p', rfl⟩ : ∃ p', p = p' + 1 := ⟨p - 1, by omega⟩
  have hy : 1 % 2 ^ (k - 1) < 2 ^ (k - 1) := Nat.mod_lt _ (Nat.two_pow_pos _)
  have h := Dl_add (F := F) (b := b) hk hy (c₁ := p') (c₂ := 1) (Z₁ := 0) (Z₂ := 1)
    (by positivity) (by norm_num)
  have hst : (1 % 2 ^ (k - 1) * 2 ^ p' + 0) % 2 ^ (k - 1) = 0 :=
    Nat.mod_eq_zero_of_dvd (by
      rw [add_zero]
      exact Dvd.dvd.mul_left (pow_dvd_pow 2 (by omega)) _)
  rw [hst, Dl_zeros hk hy (by omega)] at h
  simp only [zero_mul, zero_add] at h
  rw [h, show p' - (k - 1) = p' + 1 - k by omega]

theorem G_negtwo (hk : 1 ≤ k) {p : ℕ} (hp : k ≤ p) :
    G k F b p (2 ^ p - 2) = Dl k F b ((2 ^ p - 2) % 2 ^ (k - 1)) (k - 1) (2 ^ (k - 1) - 1) +
      ((p - k : ℕ) : ℝ) * F (2 ^ k - 1) + Dl k F b (2 ^ (k - 1) - 1) 1 0 := by
  unfold G
  obtain ⟨p', rfl⟩ : ∃ p', p = p' + 1 := ⟨p - 1, by omega⟩
  have hy : (2 ^ (p' + 1) - 2) % 2 ^ (k - 1) < 2 ^ (k - 1) := Nat.mod_lt _ (Nat.two_pow_pos _)
  have hQ := Nat.one_le_two_pow (n := p')
  have h := Dl_add (F := F) (b := b) hk hy (c₁ := p') (c₂ := 1) (Z₁ := 2 ^ p' - 1) (Z₂ := 0)
    (by omega) (by norm_num)
  have hre : (2 ^ p' - 1) * 2 ^ 1 + 0 = 2 ^ (p' + 1) - 2 := by
    rw [pow_succ]
    omega
  obtain ⟨d, hd⟩ : ∃ d, p' = k - 1 + d := ⟨p' - (k - 1), by omega⟩
  have hst : ((2 ^ (p' + 1) - 2) % 2 ^ (k - 1) * 2 ^ p' + (2 ^ p' - 1)) % 2 ^ (k - 1) =
      2 ^ (k - 1) - 1 := by
    set y := (2 ^ (p' + 1) - 2) % 2 ^ (k - 1)
    have hP := Nat.one_le_two_pow (n := k - 1)
    have hD := Nat.one_le_two_pow (n := d)
    have : y * 2 ^ p' + (2 ^ p' - 1) =
        2 ^ (k - 1) * (y * 2 ^ d + (2 ^ d - 1)) + (2 ^ (k - 1) - 1) := by
      rw [hd, pow_add]
      zify [hP, hD, Nat.mul_le_mul hP hD]
      ring
    rw [this, Nat.mul_add_mod, Nat.mod_eq_of_lt (by omega)]
  rw [hre, hst, Dl_ones hk hy (by omega)] at h
  rw [h, show p' - (k - 1) = p' + 1 - k by omega]

/-- Changing the last bit of a cyclic block changes its weight by a
bounded amount. -/
theorem G_succ_bound (hk : 1 ≤ k) {B₁ B₂ : ℝ}
    (hB₁ : ∀ x < 2 ^ k, ∀ y < 2 ^ k, |Dl k F b x (k - 1) y| ≤ B₁)
    (hB₂ : ∀ x < 2 ^ k, ∀ y < 2 ^ k, |Dl k F b x 1 y| ≤ B₂)
    {p U : ℕ} (hp : k ≤ p) (hU : U < 2 ^ (p - 1)) :
    |G k F b p (2 * U + 1) - G k F b p U| ≤ 2 * B₁ + 2 * B₂ := by
  unfold G
  obtain ⟨p', rfl⟩ : ∃ p', p = p' + 1 := ⟨p - 1, by omega⟩
  rw [Nat.add_sub_cancel] at hU
  have hPk : 2 ^ (k - 1) ≤ 2 ^ k := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hk1 : 1 < 2 ^ k := by
    have : 2 ^ 1 ≤ 2 ^ k := Nat.pow_le_pow_right (by norm_num) hk
    omega
  have hP := Nat.two_pow_pos (k - 1)
  have hs1 : U % 2 ^ (k - 1) < 2 ^ (k - 1) := Nat.mod_lt _ hP
  have hs2 : (2 * U + 1) % 2 ^ (k - 1) < 2 ^ (k - 1) := Nat.mod_lt _ hP
  have h2 := Dl_add (F := F) (b := b) hk hs2 (c₁ := p') (c₂ := 1) (Z₁ := U) (Z₂ := 1) hU
    (by norm_num)
  rw [show U * 2 ^ 1 + 1 = 2 * U + 1 by ring] at h2
  have h1 := Dl_add (F := F) (b := b) hk hs1 (c₁ := 1) (c₂ := p') (Z₁ := 0) (Z₂ := U)
    (by norm_num) hU
  rw [zero_mul, zero_add, add_comm 1 p'] at h1
  have hst1 : (U % 2 ^ (k - 1) * 2 ^ 1 + 0) % 2 ^ (k - 1) < 2 ^ (k - 1) := Nat.mod_lt _ hP
  have hst2 : ((2 * U + 1) % 2 ^ (k - 1) * 2 ^ p' + U) % 2 ^ (k - 1) < 2 ^ (k - 1) :=
    Nat.mod_lt _ hP
  rw [Dl_forget hk hs2 (by omega) hU] at h2
  rw [Dl_forget hk hst1 (by omega) hU] at h1
  have hZt : U / 2 ^ (p' - (k - 1)) < 2 ^ (k - 1) := by
    rw [Nat.div_lt_iff_lt_mul (Nat.two_pow_pos _), ← pow_add,
      show k - 1 + (p' - (k - 1)) = p' by omega]
    exact hU
  have a1 := abs_le.1 (hB₁ ((2 * U + 1) % 2 ^ (k - 1)) (by omega) (U / 2 ^ (p' - (k - 1)))
    (by omega))
  have a2 := abs_le.1 (hB₁ ((U % 2 ^ (k - 1) * 2 ^ 1 + 0) % 2 ^ (k - 1)) (by omega)
    (U / 2 ^ (p' - (k - 1))) (by omega))
  have a3 := abs_le.1 (hB₂ (((2 * U + 1) % 2 ^ (k - 1) * 2 ^ p' + U) % 2 ^ (k - 1))
    (by omega) 1 hk1)
  have a4 := abs_le.1 (hB₂ (U % 2 ^ (k - 1)) (by omega) 0 (by omega))
  rw [h1, h2, abs_le]
  constructor <;> linarith [a1.1, a1.2, a2.1, a2.2, a3.1, a3.2, a4.1, a4.2]

/-- The all-zero and all-one runs carry the same weight:
`g(1^k) = g(0^k)`. -/
theorem F_ones_eq (hk : 1 ≤ k) {N : ℕ}
    (hw : ∀ n, N ≤ n → Hn k F t b (collatzT n) ≤ Hn k F t b n) :
    F (2 ^ k - 1) = F 0 := by
  obtain ⟨B₁, hB₁⟩ := bdd2 (fun x y => Dl k F b x (k - 1) y) (2 ^ k)
  obtain ⟨B₂, hB₂⟩ := bdd2 (fun x y => Dl k F b x 1 y) (2 ^ k)
  have hPk : 2 ^ (k - 1) ≤ 2 ^ k := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hk1 : 1 < 2 ^ k := by
    have : 2 ^ 1 ≤ 2 ^ k := Nat.pow_le_pow_right (by norm_num) hk
    omega
  have key : ∀ m : ℕ, ((2 * (k + m) + 1 - k : ℕ) : ℝ) * (F (2 ^ k - 1) - F 0) ≤
      4 * B₁ + 4 * B₂ ∧
      -(4 * B₁ + 4 * B₂) ≤ ((2 * (k + m) + 1 - k : ℕ) : ℝ) * (F (2 ^ k - 1) - F 0) := by
    intro m
    set p := 2 * (k + m) + 1 with hpdef
    have hpo : Odd p := ⟨k + m, rfl⟩
    have hkp : k ≤ p := by omega
    have hp2 : 2 ^ 2 ≤ 2 ^ p := Nat.pow_le_pow_right (by norm_num) (by omega)
    have hp1 : 2 ^ p = 2 * 2 ^ (p - 1) := by
      rw [← pow_succ', Nat.sub_add_cancel (by omega)]
    have hM3 := three_mod_two_pow hpo
    set U₁ := (2 ^ p - 2) / 3 with hU₁def
    have h3U₁ : 3 * U₁ = 2 ^ p - 2 := by
      rw [hU₁def]
      have : (2 ^ p - 2) % 3 = 0 := by omega
      omega
    have hU₁ : U₁ < 2 ^ (p - 1) := by omega
    have hA : G k F b p (3 * U₁ % (2 ^ p - 1)) = G k F b p U₁ :=
      G_three hk hw hpo hkp U₁ (by omega)
    have hB : G k F b p (3 * (2 * U₁ + 1) % (2 ^ p - 1)) = G k F b p (2 * U₁ + 1) :=
      G_three hk hw hpo hkp _ (by omega)
    rw [h3U₁, Nat.mod_eq_of_lt (by omega)] at hA
    rw [show 3 * (2 * U₁ + 1) = 1 + (2 ^ p - 1) * 2 by omega, Nat.add_mul_mod_self_left,
      Nat.mod_eq_of_lt (by omega)] at hB
    rw [G_negtwo hk hkp] at hA
    rw [G_one hk hkp] at hB
    have hS := abs_le.1 (G_succ_bound hk hB₁ hB₂ hkp hU₁)
    have c1 := abs_le.1 (hB₁ ((2 ^ p - 2) % 2 ^ (k - 1))
      (by have := Nat.mod_lt (2 ^ p - 2) (Nat.two_pow_pos (k - 1)); omega)
      (2 ^ (k - 1) - 1) (by omega))
    have c2 := abs_le.1 (hB₁ (1 % 2 ^ (k - 1))
      (by have := Nat.mod_lt 1 (Nat.two_pow_pos (k - 1)); omega) 0 (by omega))
    have c3 := abs_le.1 (hB₂ (2 ^ (k - 1) - 1) (by omega) 0 (by omega))
    have c4 := abs_le.1 (hB₂ 0 (by omega) 1 hk1)
    constructor
    · nlinarith [c1.1, c1.2, c2.1, c2.2, c3.1, c3.2, c4.1, c4.2, hS.1, hS.2]
    · nlinarith [c1.1, c1.2, c2.1, c2.2, c3.1, c3.2, c4.1, c4.2, hS.1, hS.2]
  have hle : ∀ m : ℕ, (m : ℝ) ≤ ((2 * (k + m) + 1 - k : ℕ) : ℝ) := by
    intro m
    exact_mod_cast (show m ≤ 2 * (k + m) + 1 - k by omega)
  have u1 : F (2 ^ k - 1) - F 0 ≤ 0 := by
    apply nonpos_of_mul_le (m₀ := 0) (C := 4 * B₁ + 4 * B₂)
    intro m _
    by_cases hd : F (2 ^ k - 1) - F 0 ≤ 0
    · have := (key m).1
      have h0 : (0 : ℝ) ≤ 4 * B₁ + 4 * B₂ := by
        have := abs_nonneg (Dl k F b 0 (k - 1) 0)
        have := hB₁ 0 (by omega) 0 (by omega)
        have := abs_nonneg (Dl k F b 0 1 0)
        have := hB₂ 0 (by omega) 0 (by omega)
        linarith
      nlinarith [(Nat.cast_nonneg m : (0 : ℝ) ≤ m)]
    · rw [not_le] at hd
      nlinarith [(key m).1, hle m]
  have u2 : -(F (2 ^ k - 1) - F 0) ≤ 0 := by
    apply nonpos_of_mul_le (m₀ := 0) (C := 4 * B₁ + 4 * B₂)
    intro m _
    by_cases hd : F (2 ^ k - 1) - F 0 ≥ 0
    · have h0 : (0 : ℝ) ≤ 4 * B₁ + 4 * B₂ := by
        have := abs_nonneg (Dl k F b 0 (k - 1) 0)
        have := hB₁ 0 (by omega) 0 (by omega)
        have := abs_nonneg (Dl k F b 0 1 0)
        have := hB₂ 0 (by omega) 0 (by omega)
        linarith
      nlinarith [(Nat.cast_nonneg m : (0 : ℝ) ≤ m)]
    · rw [not_le] at hd
      nlinarith [(key m).2, hle m]
  linarith

end Potential

/-! ## Cyclic weights of padded blocks and the powers of three -/

section Potential

variable {k : ℕ} {F t b : ℕ → ℝ}

/-- Prepending `1 0^(k-1)` to `U` changes `H` by an amount depending
only on the top `k-1` bits of `U`. -/
theorem leading_law (hk : 1 ≤ k) {U : ℕ} (hL : k ≤ binLength U + 1) :
    Hn k F t b (2 ^ (k - 1) * 2 ^ binLength U + U) =
      Hn k F t b U + Hn k F t b (2 ^ (k - 1) * 2 ^ (k - 1) + U / 2 ^ (binLength U + 1 - k)) -
        Hn k F t b (U / 2 ^ (binLength U + 1 - k)) := by
  set ℓ := binLength U with hℓ
  set m := ℓ + 1 - k with hm
  have hUt : U / 2 ^ m < 2 ^ (k - 1) := by
    rw [Nat.div_lt_iff_lt_mul (Nat.two_pow_pos _), ← pow_add,
      show k - 1 + m = ℓ by omega]
    exact lt_two_pow_binLength U
  have hLt : binLength (U / 2 ^ m) = k - 1 := by
    rw [binLength_div]
    omega
  have hUr : U % 2 ^ m < 2 ^ m := Nat.mod_lt _ (Nat.two_pow_pos _)
  have e1 := Hn_concat (F := F) (t := t) (b := b) hk (Y := U / 2 ^ m) hUr (by omega)
    (by rw [Nat.div_add_mod', hLt]; omega)
  rw [Nat.div_add_mod', Nat.mod_eq_of_lt hUt] at e1
  have hY : 0 < 2 ^ (k - 1) * 2 ^ (k - 1) + U / 2 ^ m := by positivity
  have hLY : k ≤ binLength (2 ^ (k - 1) * 2 ^ (k - 1) + U / 2 ^ m) + 1 := by
    have := lt_binLength (show 2 ^ (k - 1) ≤ 2 ^ (k - 1) * 2 ^ (k - 1) + U / 2 ^ m from
      le_trans (Nat.le_mul_of_pos_right _ (Nat.two_pow_pos _)) (Nat.le_add_right _ _))
    omega
  have e2 := Hn_concat' (F := F) (t := t) (b := b) hk hY hUr hLY
  rw [Nat.mul_add_mod, Nat.mod_eq_of_lt hUt] at e2
  have hre : (2 ^ (k - 1) * 2 ^ (k - 1) + U / 2 ^ m) * 2 ^ m + U % 2 ^ m =
      2 ^ (k - 1) * 2 ^ ℓ + U := by
    have h1 : 2 ^ ℓ = 2 ^ (k - 1) * 2 ^ m := by
      rw [← pow_add]
      congr 1
      omega
    have h2 := Nat.div_add_mod' U (2 ^ m)
    rw [h1]
    nlinarith
  rw [hre] at e2
  linarith

/-- The cyclic weight of a zero-padded block in terms of `H`. -/
theorem G_eq_Hn (hk : 1 ≤ k) {p U : ℕ} (hL : k ≤ binLength U + 1)
    (hp : binLength U + (k - 1) ≤ p) :
    G k F b p U = Hn k F t b U + ((p - binLength U - (k - 1) : ℕ) : ℝ) * F 0 +
      Dl k F b (U % 2 ^ (k - 1)) (k - 1) 0 +
      Hn k F t b (2 ^ (k - 1) * 2 ^ (k - 1) + U / 2 ^ (binLength U + 1 - k)) -
      Hn k F t b (U / 2 ^ (binLength U + 1 - k)) - Hn k F t b (2 ^ (k - 1)) := by
  unfold G
  set ℓ := binLength U with hℓ
  have hy : U % 2 ^ (k - 1) < 2 ^ (k - 1) := Nat.mod_lt _ (Nat.two_pow_pos _)
  have h := Dl_add (F := F) (b := b) hk hy (c₁ := p - ℓ) (c₂ := ℓ) (Z₁ := 0) (Z₂ := U)
    (by positivity) (lt_two_pow_binLength U)
  have hst : (U % 2 ^ (k - 1) * 2 ^ (p - ℓ) + 0) % 2 ^ (k - 1) = 0 :=
    Nat.mod_eq_zero_of_dvd (by
      rw [add_zero]
      exact Dvd.dvd.mul_left (pow_dvd_pow 2 (by omega)) _)
  rw [hst, zero_mul, zero_add, Nat.sub_add_cancel (by omega), Dl_zeros hk hy (by omega)] at h
  have hP : 0 < 2 ^ (k - 1) := Nat.two_pow_pos _
  have hLP : k ≤ binLength (2 ^ (k - 1)) + 1 := by
    have := lt_binLength (le_refl (2 ^ (k - 1)))
    omega
  have e := Hn_concat' (F := F) (t := t) (b := b) hk hP (lt_two_pow_binLength U) hLP
  rw [Nat.mod_self, leading_law hk hL] at e
  rw [h, show p - ℓ - (k - 1) = p - binLength U - (k - 1) by rfl]
  linarith

/-- `H(3^K) = L(3^K) g(0^k) + R(...)` with `R` depending only on the
bottom and top `k-1` bits of `3^K`. -/
theorem Hn_pow_three (hk : 1 ≤ k) {N : ℕ}
    (hw : ∀ n, N ≤ n → Hn k F t b (collatzT n) ≤ Hn k F t b n) :
    ∃ R : ℕ → ℕ → ℝ, ∀ K : ℕ, k - 1 ≤ K →
      Hn k F t b (3 ^ K) = binLength (3 ^ K) * F 0 +
        R (3 ^ K % 2 ^ (k - 1)) (3 ^ K / 2 ^ (binLength (3 ^ K) + 1 - k)) := by
  refine ⟨fun s u => -F 0 + Dl k F b (1 % 2 ^ (k - 1)) (k - 1) 0 + Dl k F b 0 1 1 -
    Dl k F b s (k - 1) 0 - Hn k F t b (2 ^ (k - 1) * 2 ^ (k - 1) + u) + Hn k F t b u +
    Hn k F t b (2 ^ (k - 1)), fun K hK => ?_⟩
  set ℓ := binLength (3 ^ K) with hℓ
  have h3 : 2 ^ (k - 1) ≤ 3 ^ K :=
    le_trans (Nat.pow_le_pow_right (by norm_num) hK) (Nat.pow_le_pow_left (by norm_num) K)
  have hL : k ≤ ℓ + 1 := by
    have := lt_binLength h3
    omega
  have hℓ1 : 1 ≤ ℓ := by
    have := lt_binLength (show 2 ^ 0 ≤ 3 ^ K from Nat.one_le_pow _ _ (by norm_num))
    omega
  set p := 2 * (ℓ + k) + 1 with hpdef
  have hpo : Odd p := ⟨ℓ + k, rfl⟩
  have hkp : k ≤ p := by omega
  have hp4 : 2 ^ 2 ≤ 2 ^ p := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hlt : 3 ^ K < 2 ^ p - 1 := by
    have h1 := lt_two_pow_binLength (3 ^ K)
    rw [← hℓ] at h1
    have h2 : 2 ^ ℓ * 2 ≤ 2 ^ p := by
      rw [← pow_succ]
      exact Nat.pow_le_pow_right (by norm_num) (by omega)
    generalize 2 ^ p = X at h2 hp4 ⊢
    omega
  have hG := G_pow_three hk hw hpo hkp K
  rw [Nat.mod_eq_of_lt hlt, Nat.mod_eq_of_lt (show 1 < 2 ^ p - 1 by
      generalize 2 ^ p = X at hp4 ⊢
      omega),
    G_eq_Hn (t := t) hk hL (by omega), G_one hk hkp] at hG
  have hcast : ((p - k : ℕ) : ℝ) - ((p - ℓ - (k - 1) : ℕ) : ℝ) = (ℓ : ℝ) - 1 := by
    rw [Nat.cast_sub (by omega), Nat.cast_sub (by omega), Nat.cast_sub (by omega),
      Nat.cast_sub (by omega)]
    push_cast
    ring
  have : Hn k F t b (3 ^ K) = (((p - k : ℕ) : ℝ) - ((p - ℓ - (k - 1) : ℕ) : ℝ)) * F 0 +
      (Dl k F b (1 % 2 ^ (k - 1)) (k - 1) 0 + Dl k F b 0 1 1 -
        Dl k F b (3 ^ K % 2 ^ (k - 1)) (k - 1) 0 -
        Hn k F t b (2 ^ (k - 1) * 2 ^ (k - 1) + 3 ^ K / 2 ^ (ℓ + 1 - k)) +
        Hn k F t b (3 ^ K / 2 ^ (ℓ + 1 - k)) + Hn k F t b (2 ^ (k - 1))) := by
    linarith
  rw [this, hcast]
  ring

end Potential

/-! ## The length term and strictness -/

section Potential

variable {k : ℕ} {F t b : ℕ → ℝ}

theorem Hn_double (hk : 1 ≤ k) {K : ℕ} (hK : k - 1 ≤ K) :
    Hn k F t b (2 ^ (K + 1)) = Hn k F t b (2 ^ K) + F 0 := by
  have hL : k ≤ binLength (2 ^ K) + 1 := by
    have := lt_binLength (le_refl (2 ^ K))
    omega
  have e := Hn_concat' (F := F) (t := t) (b := b) hk (Nat.two_pow_pos K)
    (show 0 < 2 ^ 1 by norm_num) hL
  rw [Nat.mod_eq_zero_of_dvd (pow_dvd_pow 2 hK), Dl_zero_run hk 1] at e
  rw [show 2 ^ (K + 1) = 2 ^ K * 2 ^ 1 + 0 by ring, e]
  push_cast
  ring

theorem collatzT_two_pow (K : ℕ) : collatzT (2 ^ (K + 1)) = 2 ^ K := by
  rw [collatzT_of_even (by rw [pow_succ]; omega), pow_succ, Nat.mul_div_cancel _ (by norm_num)]

/-- Weak descent along `2^(K+1) → 2^K` gives `g(0^k) ≥ 0`. -/
theorem F_zero_nonneg (hk : 1 ≤ k) {N : ℕ}
    (hw : ∀ n, N ≤ n → Hn k F t b (collatzT n) ≤ Hn k F t b n) : 0 ≤ F 0 := by
  have hN : N ≤ 2 ^ (N + k + 1) :=
    le_trans (Nat.lt_two_pow_self).le (Nat.pow_le_pow_right (by norm_num) (by omega))
  have h := hw _ hN
  rw [collatzT_two_pow, Hn_double hk (by omega)] at h
  linarith

/-- Strict descent on every large even step gives `g(0^k) > 0`. -/
theorem F_zero_pos (hk : 1 ≤ k) {N : ℕ}
    (hs : ∀ n, N ≤ n → Even n → Hn k F t b (collatzT n) < Hn k F t b n) : 0 < F 0 := by
  have hN : N ≤ 2 ^ (N + k + 1) :=
    le_trans (Nat.lt_two_pow_self).le (Nat.pow_le_pow_right (by norm_num) (by omega))
  have h := hs _ hN ⟨2 ^ (N + k), by rw [pow_succ]; ring⟩
  rw [collatzT_two_pow, Hn_double hk (by omega)] at h
  linarith

/-- The exact all-odd segment `T^i(2^K - 1) = 3^i 2^(K-i) - 1` weakly
descends. -/
theorem odd_chain {N : ℕ} (hw : ∀ n, N ≤ n → Hn k F t b (collatzT n) ≤ Hn k F t b n)
    {K : ℕ} (hK : N + 1 ≤ 2 ^ K) :
    ∀ i, i ≤ K → Hn k F t b (3 ^ i * 2 ^ (K - i) - 1) ≤ Hn k F t b (2 ^ K - 1) := by
  intro i
  induction i with
  | zero =>
    intro _
    simp
  | succ i ih =>
    intro hi
    have h0 := ih (by omega)
    have hA : 3 ^ i * 2 ^ (K - i) = 2 * (3 ^ i * 2 ^ (K - i - 1)) := by
      obtain ⟨d, hd⟩ : ∃ d, K - i = d + 1 := ⟨K - i - 1, by omega⟩
      rw [hd, Nat.add_sub_cancel, pow_succ]
      ring
    have hA1 : 3 ^ (i + 1) * 2 ^ (K - (i + 1)) = 3 * (3 ^ i * 2 ^ (K - i - 1)) := by
      rw [pow_succ, show K - (i + 1) = K - i - 1 by omega]
      ring
    have hge : 2 ^ K ≤ 3 ^ i * 2 ^ (K - i) := by
      calc 2 ^ K = 2 ^ i * 2 ^ (K - i) := by rw [← pow_add]; congr 1; omega
        _ ≤ 3 ^ i * 2 ^ (K - i) := Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (by norm_num) i)
    have hT : collatzT (3 ^ i * 2 ^ (K - i) - 1) = 3 ^ (i + 1) * 2 ^ (K - (i + 1)) - 1 := by
      rw [hA1]
      rw [hA] at hge ⊢
      rw [collatzT_of_odd (by omega)]
      omega
    have h1 := hw (3 ^ i * 2 ^ (K - i) - 1) (by omega)
    rw [hT] at h1
    linarith

theorem Hn_ones_block (hk : 1 ≤ k) {K : ℕ} (hK : k ≤ K) :
    Hn k F t b (2 ^ K - 1) = Hn k F t b (2 ^ k - 1) + ((K - k : ℕ) : ℝ) * F (2 ^ k - 1) := by
  have hk2 : 2 ^ k = 2 * 2 ^ (k - 1) := by
    rw [← pow_succ', Nat.sub_add_cancel hk]
  have hP := Nat.one_le_two_pow (n := k - 1)
  have hD := Nat.one_le_two_pow (n := K - k)
  have hL : k ≤ binLength (2 ^ k - 1) + 1 := by
    have := lt_binLength (show 2 ^ (k - 1) ≤ 2 ^ k - 1 by omega)
    omega
  have e := Hn_concat' (F := F) (t := t) (b := b) hk (show 0 < 2 ^ k - 1 by omega)
    (show 2 ^ (K - k) - 1 < 2 ^ (K - k) by omega) hL
  have hm : (2 ^ k - 1) % 2 ^ (k - 1) = 2 ^ (k - 1) - 1 := by
    rw [show 2 ^ k - 1 = (2 ^ (k - 1) - 1) + 2 ^ (k - 1) * 1 by omega,
      Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (by omega)]
  rw [hm, Dl_one_run hk] at e
  have hre : (2 ^ k - 1) * 2 ^ (K - k) + (2 ^ (K - k) - 1) = 2 ^ K - 1 := by
    have h3 : 2 ^ K = 2 ^ k * 2 ^ (K - k) := by rw [← pow_add]; congr 1; omega
    rw [h3]
    have : 1 ≤ 2 ^ k := Nat.one_le_two_pow
    zify [this, hD, Nat.mul_le_mul this hD]
    ring
  rw [hre] at e
  exact e

theorem Hn_pred (hk : 1 ≤ k) {n : ℕ} (hn : 2 ^ k ≤ n) (hodd : n % 2 = 1) :
    Hn k F t b (n - 1) = Hn k F t b n - Dl k F b (n / 2 % 2 ^ (k - 1)) 1 1 +
      Dl k F b (n / 2 % 2 ^ (k - 1)) 1 0 := by
  have hk2 : 2 ^ k = 2 * 2 ^ (k - 1) := by
    rw [← pow_succ', Nat.sub_add_cancel hk]
  have hP := Nat.one_le_two_pow (n := k - 1)
  have hL : k ≤ binLength (n / 2) + 1 := by
    have := lt_binLength (show 2 ^ (k - 1) ≤ n / 2 by omega)
    omega
  have e1 := Hn_concat' (F := F) (t := t) (b := b) hk (show 0 < n / 2 by omega)
    (show 1 < 2 ^ 1 by norm_num) hL
  have e0 := Hn_concat' (F := F) (t := t) (b := b) hk (show 0 < n / 2 by omega)
    (show 0 < 2 ^ 1 by norm_num) hL
  rw [show n / 2 * 2 ^ 1 + 1 = n by omega] at e1
  rw [show n / 2 * 2 ^ 1 + 0 = n - 1 by omega] at e0
  rw [e0, e1]
  ring

/-- `g(0^k) ≤ 0`: the all-odd segment from `2^K - 1` to `3^K - 1` grows
the binary length by `K (log_2 3 - 1) + O(1)` at bounded cost. -/
theorem F_zero_nonpos (hk : 1 ≤ k) {N : ℕ}
    (hw : ∀ n, N ≤ n → Hn k F t b (collatzT n) ≤ Hn k F t b n) : F 0 ≤ 0 := by
  have g1 := F_ones_eq hk hw
  have h0 := F_zero_nonneg hk hw
  obtain ⟨R, hR⟩ := Hn_pow_three hk hw
  obtain ⟨BR, hBR⟩ := bdd2 R (2 ^ k)
  obtain ⟨B₂, hB₂⟩ := bdd2 (fun x y => Dl k F b x 1 y) (2 ^ k)
  have hPk : 2 ^ (k - 1) ≤ 2 ^ k := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hk1 : 1 < 2 ^ k := by
    have : 2 ^ 1 ≤ 2 ^ k := Nat.pow_le_pow_right (by norm_num) hk
    omega
  apply nonpos_of_mul_le (m₀ := N + k + 1) (C := Hn k F t b (2 ^ k - 1) + BR + 2 * B₂)
  intro m hm
  set K := 2 * m with hKdef
  have hKN : N + 1 ≤ 2 ^ K := by
    have := Nat.lt_two_pow_self (n := K)
    omega
  have hch := odd_chain hw hKN K le_rfl
  rw [Nat.sub_self, pow_zero, mul_one] at hch
  have h3K : 2 ^ k ≤ 3 ^ K :=
    le_trans (Nat.pow_le_pow_right (by norm_num) (by omega)) (Nat.pow_le_pow_left (by norm_num) K)
  have hodd : 3 ^ K % 2 = 1 := by
    rw [Nat.pow_mod]
    norm_num
  rw [Hn_pred hk h3K hodd, hR K (by omega), Hn_ones_block hk (by omega), g1] at hch
  set ℓ := binLength (3 ^ K) with hℓ
  have hℓm : 3 * m < ℓ := by
    apply lt_binLength
    rw [hKdef, pow_mul, pow_mul]
    exact Nat.pow_le_pow_left (by norm_num) m
  have hL : k ≤ ℓ + 1 := by
    have := lt_binLength (le_trans (Nat.pow_le_pow_right (by norm_num) (by omega : k - 1 ≤ k)) h3K)
    omega
  have hu : 3 ^ K / 2 ^ (ℓ + 1 - k) < 2 ^ k := by
    rw [Nat.div_lt_iff_lt_mul (Nat.two_pow_pos _), ← pow_add]
    calc 3 ^ K < 2 ^ ℓ := by rw [hℓ]; exact lt_two_pow_binLength _
      _ ≤ 2 ^ (k + (ℓ + 1 - k)) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have r1 := abs_le.1 (hBR (3 ^ K % 2 ^ (k - 1))
    (by have := Nat.mod_lt (3 ^ K) (Nat.two_pow_pos (k - 1)); omega) _ hu)
  have r2 := abs_le.1 (hB₂ (3 ^ K / 2 % 2 ^ (k - 1))
    (by have := Nat.mod_lt (3 ^ K / 2) (Nat.two_pow_pos (k - 1)); omega) 1 hk1)
  have r3 := abs_le.1 (hB₂ (3 ^ K / 2 % 2 ^ (k - 1))
    (by have := Nat.mod_lt (3 ^ K / 2) (Nat.two_pow_pos (k - 1)); omega) 0 (by omega))
  have c1 : ((3 * m + 1 : ℕ) : ℝ) ≤ ℓ := by exact_mod_cast hℓm
  have c2 : ((K - k : ℕ) : ℝ) ≤ 2 * m := by
    have : K - k ≤ 2 * m := by omega
    exact_mod_cast this
  push_cast at c1
  nlinarith [r1.1, r1.2, r2.1, r2.2, r3.1, r3.2]

/-- With `g(0^k) = g(1^k) = 0`, strict descent on every large odd step
fails: `H(3^j 2^c - 1)` is a strictly decreasing function of `j` with
finitely many values. -/
theorem odd_contra (hk : 1 ≤ k) {N : ℕ}
    (hw : ∀ n, N ≤ n → Hn k F t b (collatzT n) ≤ Hn k F t b n)
    (hs : ∀ n, N ≤ n → Odd n → Hn k F t b (collatzT n) < Hn k F t b n) : False := by
  have g0 : F 0 = 0 := le_antisymm (F_zero_nonpos hk hw) (F_zero_nonneg hk hw)
  have g1 : F (2 ^ k - 1) = 0 := by rw [F_ones_eq hk hw, g0]
  obtain ⟨R, hR⟩ := Hn_pow_three hk hw
  have hk2 : 2 ^ k = 2 * 2 ^ (k - 1) := by
    rw [← pow_succ', Nat.sub_add_cancel hk]
  have hP := Nat.one_le_two_pow (n := k - 1)
  set Φ : ℕ → ℝ := fun j => Hn k F t b (3 ^ j - 1) +
    Dl k F b ((3 ^ j - 1) % 2 ^ (k - 1)) (k - 1) (2 ^ (k - 1) - 1) with hΦdef
  have h3j : ∀ j, k ≤ j → 2 ^ k ≤ 3 ^ j := fun j hj =>
    le_trans (Nat.pow_le_pow_right (by norm_num) hj) (Nat.pow_le_pow_left (by norm_num) j)
  have hΦ : ∀ j, k ≤ j → ∀ c, k - 1 ≤ c → Hn k F t b (3 ^ j * 2 ^ c - 1) = Φ j := by
    intro j hj c hc
    have h3 := h3j j hj
    have hL : k ≤ binLength (3 ^ j - 1) + 1 := by
      have := lt_binLength (show 2 ^ (k - 1) ≤ 3 ^ j - 1 by omega)
      omega
    have hD := Nat.one_le_two_pow (n := c)
    have e := Hn_concat' (F := F) (t := t) (b := b) hk (show 0 < 3 ^ j - 1 by omega)
      (show 2 ^ c - 1 < 2 ^ c by omega) hL
    rw [Dl_ones hk (Nat.mod_lt _ (Nat.two_pow_pos _)) hc, g1, mul_zero, add_zero] at e
    have hre : (3 ^ j - 1) * 2 ^ c + (2 ^ c - 1) = 3 ^ j * 2 ^ c - 1 := by
      have : 1 ≤ 3 ^ j := by omega
      zify [this, hD, Nat.mul_le_mul this hD]
      ring
    rw [hre] at e
    rw [e]
  have hstep : ∀ j, k ≤ j → Φ (j + 1) < Φ j := by
    intro j hj
    set c := N + k with hc
    have hA : 3 ^ j * 2 ^ (c + 1) = 2 * (3 ^ j * 2 ^ c) := by rw [pow_succ]; ring
    have hA1 : 3 ^ (j + 1) * 2 ^ c = 3 * (3 ^ j * 2 ^ c) := by rw [pow_succ]; ring
    have hge : N + 1 ≤ 3 ^ j * 2 ^ c := by
      have := Nat.lt_two_pow_self (n := c)
      have : 1 ≤ 3 ^ j := Nat.one_le_pow _ _ (by norm_num)
      nlinarith
    have hT : collatzT (3 ^ j * 2 ^ (c + 1) - 1) = 3 ^ (j + 1) * 2 ^ c - 1 := by
      rw [hA, hA1, collatzT_of_odd (by omega)]
      omega
    have h1 := hs (3 ^ j * 2 ^ (c + 1) - 1) (by omega)
      ⟨3 ^ j * 2 ^ c - 1, by omega⟩
    rw [hT, hΦ (j + 1) (by omega) c (by omega), hΦ j hj (c + 1) (by omega)] at h1
    exact h1
  set P := 2 ^ (k - 1) with hPdef
  set Q : ℕ × ℕ × ℕ × ℕ → ℝ := fun x => R x.1 x.2.1 - Dl k F b x.2.2.1 1 1 +
    Dl k F b x.2.2.1 1 0 + Dl k F b x.2.2.2 (k - 1) (2 ^ (k - 1) - 1) with hQdef
  have hval : ∀ j, k ≤ j → Φ j ∈ (Finset.range P ×ˢ Finset.range P ×ˢ Finset.range P ×ˢ
      Finset.range P).image Q := by
    intro j hj
    have h3 := h3j j hj
    have hodd : 3 ^ j % 2 = 1 := by
      rw [Nat.pow_mod]
      norm_num
    rw [Finset.mem_image]
    set ℓ := binLength (3 ^ j) with hℓ
    have hL : k ≤ ℓ + 1 := by
      have := lt_binLength (le_trans (Nat.pow_le_pow_right (by norm_num) (by omega : k - 1 ≤ k)) h3)
      omega
    refine ⟨(3 ^ j % P, 3 ^ j / 2 ^ (ℓ + 1 - k), 3 ^ j / 2 % P, (3 ^ j - 1) % P), ?_, ?_⟩
    · simp only [Finset.mem_product, Finset.mem_range]
      refine ⟨Nat.mod_lt _ (by omega), ?_, Nat.mod_lt _ (by omega), Nat.mod_lt _ (by omega)⟩
      rw [Nat.div_lt_iff_lt_mul (Nat.two_pow_pos _), hPdef, ← pow_add,
        show k - 1 + (ℓ + 1 - k) = ℓ by omega, hℓ]
      exact lt_two_pow_binLength _
    · simp only [hQdef, hΦdef]
      rw [Hn_pred hk h3 hodd, hR j (by omega), g0, mul_zero, zero_add]
  set S := (Finset.range P ×ˢ Finset.range P ×ˢ Finset.range P ×ˢ Finset.range P).image Q
  have hanti : StrictAnti (fun i => Φ (k + i)) :=
    strictAnti_nat_of_succ_lt (fun i => by
      show Φ (k + (i + 1)) < Φ (k + i)
      rw [← add_assoc]
      exact hstep (k + i) (by omega))
  obtain ⟨x, -, y, -, hxy, hf⟩ := Finset.exists_ne_map_eq_of_card_lt_of_maps_to
    (s := Finset.range (S.card + 1)) (t := S) (f := fun i => Φ (k + i))
    (by simp) (fun i _ => hval (k + i) (by omega))
  rcases lt_or_gt_of_ne hxy with h | h
  · exact absurd hf (ne_of_gt (hanti h))
  · exact absurd hf (ne_of_lt (hanti h))

/-- The numeric obstruction. -/
theorem core (hk : 1 ≤ k) {N : ℕ}
    (hw : ∀ n, N ≤ n → Hn k F t b (collatzT n) ≤ Hn k F t b n)
    (hs : (∀ n, N ≤ n → Even n → Hn k F t b (collatzT n) < Hn k F t b n) ∨
      (∀ n, N ≤ n → Odd n → Hn k F t b (collatzT n) < Hn k F t b n)) : False := by
  rcases hs with he | ho
  · have h1 := F_zero_pos hk he
    have h2 := F_zero_nonpos hk hw
    linarith
  · exact odd_contra hk hw ho

end Potential

/-! ## The word-level potential and the claim -/

/-- `H(n)` is the numeric potential `Hn` of the reversed-bit readings of
`g`, `b_top` and `b_bottom`, once `L ≥ k`. -/
theorem windowPotential_eq_Hn (k : ℕ) (g : (Fin k → Bool) → ℝ)
    (bTop bBottom : (Fin (k - 1) → Bool) → ℝ) {n : ℕ} (hL : k ≤ binLength n) :
    windowPotential k g bTop bBottom n =
      Hn k (fun v => g (fun j => v.testBit (k - 1 - j)))
        (fun v => bTop (fun j => v.testBit (k - 2 - j)))
        (fun v => bBottom (fun j => v.testBit (k - 2 - j))) n := by
  unfold windowPotential Hn
  rw [show binLength n - k + 1 = binLength n + 1 - k by omega]
  have hsum : ∑ i ∈ Finset.Icc 1 (binLength n + 1 - k), g (fun j => binDigit n (i + j)) =
      ∑ i ∈ Finset.range (binLength n + 1 - k),
        g (fun j => (n / 2 ^ i % 2 ^ k).testBit (k - 1 - j)) := by
    apply Finset.sum_nbij' (fun i => binLength n + 1 - k - i) (fun i => binLength n + 1 - k - i)
    · intro a ha
      simp only [Finset.mem_Icc, Finset.mem_range] at ha ⊢
      omega
    · intro a ha
      simp only [Finset.mem_Icc, Finset.mem_range] at ha ⊢
      omega
    · intro a ha
      simp only [Finset.mem_Icc] at ha
      omega
    · intro a ha
      simp only [Finset.mem_range] at ha
      omega
    · intro a ha
      simp only [Finset.mem_Icc] at ha
      congr 1
      funext j
      have hj := j.isLt
      unfold binDigit
      rw [Nat.testBit_mod_two_pow, Nat.testBit_div_two_pow,
        decide_eq_true (show k - 1 - (j : ℕ) < k by omega), Bool.true_and]
      congr 1
      omega
  have htop : bTop (fun j => binDigit n (1 + j)) =
      bTop (fun j => (n / 2 ^ (binLength n + 1 - k)).testBit (k - 2 - j)) := by
    congr 1
    funext j
    have hj := j.isLt
    unfold binDigit
    rw [Nat.testBit_div_two_pow]
    congr 1
    omega
  have hbot : bBottom (fun j => binDigit n (binLength n - k + 2 + j)) =
      bBottom (fun j => (n % 2 ^ (k - 1)).testBit (k - 2 - j)) := by
    congr 1
    funext j
    have hj := j.isLt
    unfold binDigit
    rw [Nat.testBit_mod_two_pow, decide_eq_true (show k - 2 - (j : ℕ) < k - 1 by omega),
      Bool.true_and]
    congr 1
    omega
  rw [hsum, htop, hbot]

theorem collatzT_ge (n : ℕ) : n / 2 ≤ collatzT n := by
  unfold collatzT
  split_ifs <;> omega

theorem claim : statement := by
  intro k hk g bTop bBottom ⟨N, hN, hw, hs⟩
  have hL : ∀ n, N ≤ n → k ≤ binLength n ∧ k ≤ binLength (collatzT n) := by
    intro n hn
    have h2 : 2 ^ (k + 1) = 2 * 2 ^ k := by rw [pow_succ]; ring
    constructor
    · have := lt_binLength (show 2 ^ (k + 1) ≤ n by omega)
      omega
    · have := collatzT_ge n
      have := lt_binLength (show 2 ^ k ≤ collatzT n by omega)
      omega
  apply core hk (N := N)
    (F := fun v => g (fun j => v.testBit (k - 1 - j)))
    (t := fun v => bTop (fun j => v.testBit (k - 2 - j)))
    (b := fun v => bBottom (fun j => v.testBit (k - 2 - j)))
  · intro n hn
    rw [← windowPotential_eq_Hn k g bTop bBottom (hL n hn).1,
      ← windowPotential_eq_Hn k g bTop bBottom (hL n hn).2]
    exact hw n hn
  · rcases hs with he | ho
    · left
      intro n hn hev
      rw [← windowPotential_eq_Hn k g bTop bBottom (hL n hn).1,
        ← windowPotential_eq_Hn k g bTop bBottom (hL n hn).2]
      exact he n hn hev
    · right
      intro n hn hod
      rw [← windowPotential_eq_Hn k g bTop bBottom (hL n hn).1,
        ← windowPotential_eq_Hn k g bTop bBottom (hL n hn).2]
      exact ho n hn hod

end Collatz.L5362
