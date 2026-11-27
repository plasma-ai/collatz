/-
Collatz/ModelsComputation/L7706_FixedWindowCoboundaryRigidity/Proof.lean
-- proof of claim L7706.

Wiki claim: wiki/theory/models_computation/L7706_fixed_window_coboundary_rigidity
(see Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof, of which this module follows the multiplication-graph
route with an operator-theoretic replacement of the Fourier step).

Proof route:

* Integer bookkeeping: window sums in index form (`Wi`), the append law
  `Wi_append` (a fixed block of digits changes the window sum by a bounded
  amount), the bridge `windowSum_eq` from the statement's digit windows.
* Reduction of the descent hypothesis to one-sided bounds on multiplication:
  `hK_three` (ternary words, even edge `2n -> n`) and `hK_two` (binary words,
  odd edge `2n+1 -> 3n+2`), both through a tail block that absorbs the offset.
* Multiplication graph: the arc weight `gl`, the tail sums `tau`, and the
  potential `Vp` (infimum of the tail sums of a state), bounded below by
  `tau_lower`; `Vp_rec` and the zero total weight give the exact arc equation
  `Vp_eq` (no positive cycle plus zero total weight forces equality, with no
  circulation decomposition).
* Averaging over the fibres of `x -> a x` (`avg_eq`, `sum_reindex` uses the
  coprimality of `a` and `b`) turns the arc equation into
  `(id - A) g = coboundary` on functions of the first `k` digits; the
  averaging operator `Aop` preserves local coboundaries (`Aop_Csub`), its fixed
  points are constants (`fixed_const`, maximum principle plus irreducibility),
  and injective-implies-surjective on the finite-dimensional space of local
  coboundaries (`core`) gives a constant plus a local coboundary.
* Telescoping: `Wi_cobound` gives `F(n) = mu * len(n) + O(1)` on `U`.
* Literal chains: `chain_even` (`2^r -> 1`) forces `mu >= 0`, `chain_odd`
  (`2^r - 1 -> 3^r - 1`, `r` odd) with the length growth `len_odd` forces
  `mu <= 0` (`mu_zero`); then `F` is bounded and both strict-payment clauses
  fail (`conclusions`).
* Words versus codes: `codeW` and `wordOf_code` identify words of length `k`
  with integers `< b^k`, so the index-form coboundary is the statement's `u`.
-/
import Collatz.ModelsComputation.L7706_FixedWindowCoboundaryRigidity.Statement

namespace Collatz.L7706

/-- The window sum of an integer-indexed weight `g` over the length-`k` windows of the
canonical base-`b` word of `n`, windows indexed by their least significant position `p`
(the window value is `n / b ^ p % b ^ k`). -/
noncomputable def Wi (b k : ℕ) (g : ℕ → ℝ) (n : ℕ) : ℝ :=
  ∑ p ∈ Finset.range (Nat.log b n + 2 - k), g (n / b ^ p % b ^ k)

theorem abs_sum_range_le (f : ℕ → ℝ) (n : ℕ) (M : ℝ) (h : ∀ x, |f x| ≤ M) :
    |∑ x ∈ Finset.range n, f x| ≤ n * M := by
  calc |∑ x ∈ Finset.range n, f x| ≤ ∑ x ∈ Finset.range n, |f x| :=
        Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ _x ∈ Finset.range n, M := Finset.sum_le_sum (fun x _ => h x)
    _ = n * M := by simp

theorem log_append (b : ℕ) (hb : 2 ≤ b) (X Y H : ℕ) (hX : 1 ≤ X) (hY : Y < b ^ H) :
    Nat.log b (X * b ^ H + Y) = Nat.log b X + H := by
  rw [Nat.log_eq_iff (Or.inr ⟨hb, by positivity⟩)]
  constructor
  · calc b ^ (Nat.log b X + H) = b ^ Nat.log b X * b ^ H := pow_add _ _ _
      _ ≤ X * b ^ H := Nat.mul_le_mul_right _ (Nat.pow_log_le_self b (by omega))
      _ ≤ X * b ^ H + Y := Nat.le_add_right _ _
  · have h1 : X < b ^ (Nat.log b X + 1) := Nat.lt_pow_succ_log_self (by omega) X
    calc X * b ^ H + Y < X * b ^ H + b ^ H := by omega
      _ = (X + 1) * b ^ H := by ring
      _ ≤ b ^ (Nat.log b X + 1) * b ^ H := Nat.mul_le_mul_right _ h1
      _ = b ^ (Nat.log b X + H + 1) := by ring

theorem div_append (b X Y H : ℕ) (hY : Y < b ^ H) : (X * b ^ H + Y) / b ^ H = X := by
  apply Nat.div_eq_of_lt_le
  · exact Nat.le_add_right _ _
  · calc X * b ^ H + Y < X * b ^ H + b ^ H := by omega
      _ = (X + 1) * b ^ H := by ring

theorem Wi_append (b k : ℕ) (hb : 2 ≤ b) (g : ℕ → ℝ) (Mg : ℝ)
    (hM : ∀ c, c < b ^ k → |g c| ≤ Mg) (X Y H : ℕ) (hX : 1 ≤ X) (hY : Y < b ^ H) :
    |Wi b k g (X * b ^ H + Y) - Wi b k g X| ≤ H * Mg := by
  have hMg : 0 ≤ Mg := le_trans (abs_nonneg _) (hM 0 (by positivity))
  have hlog := log_append b hb X Y H hX hY
  have hterm : ∀ x, |g ((X * b ^ H + Y) / b ^ x % b ^ k)| ≤ Mg :=
    fun x => hM _ (Nat.mod_lt _ (by positivity))
  unfold Wi
  rw [hlog]
  by_cases hk : k ≤ Nat.log b X + 2
  · have h1 : Nat.log b X + H + 2 - k = H + (Nat.log b X + 2 - k) := by omega
    rw [h1, Finset.sum_range_add]
    have h2 : ∀ q, (X * b ^ H + Y) / b ^ (H + q) = X / b ^ q := by
      intro q
      rw [pow_add, ← Nat.div_div_eq_div_mul, div_append b X Y H hY]
    simp only [h2]
    have := abs_sum_range_le (fun x => g ((X * b ^ H + Y) / b ^ x % b ^ k)) H Mg hterm
    simpa using this
  · have h1 : Nat.log b X + 2 - k = 0 := by omega
    rw [h1]
    simp only [Finset.range_zero, Finset.sum_empty, sub_zero]
    have := abs_sum_range_le (fun x => g ((X * b ^ H + Y) / b ^ x % b ^ k))
      (Nat.log b X + H + 2 - k) Mg hterm
    refine le_trans this ?_
    have : ((Nat.log b X + H + 2 - k : ℕ) : ℝ) ≤ H := by
      have : Nat.log b X + H + 2 - k ≤ H := by omega
      exact_mod_cast this
    nlinarith


noncomputable def gd (a b k : ℕ) (g : ℕ → ℝ) (m p : ℕ) : ℝ :=
  g (a * m / b ^ p % b ^ k) - g (m / b ^ p % b ^ k)

noncomputable def tau (a b k : ℕ) (g : ℕ → ℝ) (m j : ℕ) : ℝ :=
  ∑ p ∈ Finset.range j, gd a b k g m p

theorem div_mod_add (b : ℕ) (hb : 2 ≤ b) (x z p k e : ℕ) (h : p + k ≤ e) :
    (x + b ^ e * z) / b ^ p % b ^ k = x / b ^ p % b ^ k := by
  have hp : 0 < b ^ p := by positivity
  have h1 : b ^ e * z = b ^ p * (b ^ k * (b ^ (e - p - k) * z)) := by
    rw [← mul_assoc, ← mul_assoc, ← pow_add, ← pow_add]
    congr 2; omega
  rw [h1, Nat.add_mul_div_left _ _ hp, Nat.add_mul_mod_self_left]

theorem gd_add (a b k : ℕ) (hb : 2 ≤ b) (g : ℕ → ℝ) (m q p e : ℕ) (h : p + k ≤ e) :
    gd a b k g (m + b ^ e * q) p = gd a b k g m p := by
  unfold gd
  have h1 : a * (m + b ^ e * q) = a * m + b ^ e * (a * q) := by ring
  rw [h1, div_mod_add b hb _ _ _ _ _ h, div_mod_add b hb _ _ _ _ _ h]

theorem tau_lower (a b k' : ℕ) (ha : 2 ≤ a) (hb : 2 ≤ b) (g : ℕ → ℝ) (K Mg : ℝ)
    (hM : ∀ c, c < b ^ (k' + 1) → |g c| ≤ Mg)
    (hK : ∀ n, 1 ≤ n → Wi b (k' + 1) g n - K ≤ Wi b (k' + 1) g (a * n))
    (j m : ℕ) (hm : m < b ^ (j + k')) :
    -(K + a * Mg + 2 * Mg) ≤ tau a b (k' + 1) g m j := by
  have hMg : 0 ≤ Mg := le_trans (abs_nonneg _) (hM 0 (by positivity))
  set N0 := b ^ (j + k') + m with hN0
  have hN0pos : 1 ≤ N0 := by have : 0 < b ^ (j + k') := by positivity
                             omega
  have hlog : Nat.log b N0 = j + k' := by
    have := log_append b hb 1 m (j + k') le_rfl hm
    simpa [hN0, one_mul, add_comm] using this
  -- length of a * N0
  have hlo : j + k' ≤ Nat.log b (a * N0) := by
    rw [← hlog]; exact Nat.log_mono_right (Nat.le_mul_of_pos_left _ (by omega))
  have hN0lt : N0 < b ^ (j + k' + 1) := by
    have := Nat.lt_pow_succ_log_self (b := b) (by omega) N0
    rwa [hlog] at this
  have hhi : Nat.log b (a * N0) ≤ j + k' + a := by
    have h1 : a < b ^ a := Nat.lt_pow_self (by omega)
    have h2 : a * N0 < b ^ (j + k' + 1 + a) := by
      calc a * N0 < a * b ^ (j + k' + 1) := Nat.mul_lt_mul_of_pos_left hN0lt (by omega)
        _ ≤ b ^ a * b ^ (j + k' + 1) := Nat.mul_le_mul_right _ h1.le
        _ = b ^ (j + k' + 1 + a) := by ring
    have hpos : a * N0 ≠ 0 := by positivity
    have := Nat.log_lt_of_lt_pow hpos h2
    omega
  obtain ⟨e, he, hlog2⟩ : ∃ e, e ≤ a ∧ Nat.log b (a * N0) = j + k' + e :=
    ⟨Nat.log b (a * N0) - (j + k'), by omega, by omega⟩
  have hK0 := hK N0 hN0pos
  have hW1 : Wi b (k' + 1) g N0 = ∑ p ∈ Finset.range (j + 1), g (N0 / b ^ p % b ^ (k' + 1)) := by
    unfold Wi
    rw [hlog]
    have : j + k' + 2 - (k' + 1) = j + 1 := by omega
    rw [this]
  have hW2 : Wi b (k' + 1) g (a * N0) =
      ∑ p ∈ Finset.range (j + 1), g (a * N0 / b ^ p % b ^ (k' + 1)) +
      ∑ q ∈ Finset.range e, g (a * N0 / b ^ (j + 1 + q) % b ^ (k' + 1)) := by
    unfold Wi
    rw [hlog2]
    have : j + k' + e + 2 - (k' + 1) = (j + 1) + e := by omega
    rw [this, Finset.sum_range_add]
  have hE := abs_sum_range_le (fun q => g (a * N0 / b ^ (j + 1 + q) % b ^ (k' + 1))) e Mg
    (fun x => hM _ (Nat.mod_lt _ (by positivity)))
  have heMg : (e : ℝ) * Mg ≤ a * Mg :=
    mul_le_mul_of_nonneg_right (by exact_mod_cast he) hMg
  have hsum : ∑ p ∈ Finset.range (j + 1), gd a b (k' + 1) g N0 p =
      ∑ p ∈ Finset.range (j + 1), g (a * N0 / b ^ p % b ^ (k' + 1)) - Wi b (k' + 1) g N0 := by
    rw [hW1, ← Finset.sum_sub_distrib]
    rfl
  have hN : N0 = m + b ^ (j + k') * 1 := by rw [hN0]; ring
  have hsplit : ∑ p ∈ Finset.range (j + 1), gd a b (k' + 1) g N0 p =
      tau a b (k' + 1) g m j + gd a b (k' + 1) g N0 j := by
    rw [Finset.sum_range_succ]
    congr 1
    unfold tau
    apply Finset.sum_congr rfl
    intro p hp
    rw [hN]
    exact gd_add a b (k' + 1) hb g m 1 p (j + k') (by have := Finset.mem_range.mp hp; omega)
  have hgd : |gd a b (k' + 1) g N0 j| ≤ 2 * Mg := by
    unfold gd
    have h1 := hM (a * N0 / b ^ j % b ^ (k' + 1)) (Nat.mod_lt _ (by positivity))
    have h2 := hM (N0 / b ^ j % b ^ (k' + 1)) (Nat.mod_lt _ (by positivity))
    calc _ ≤ |g (a * N0 / b ^ j % b ^ (k' + 1))| + |g (N0 / b ^ j % b ^ (k' + 1))| := abs_sub _ _
      _ ≤ 2 * Mg := by linarith
  rw [abs_le] at hE hgd
  linarith [hE.1, hE.2, hgd.1, hgd.2]

/-- The tail sums `tau m j` of the tails whose first state is `sigma`. -/
def Sset (a b k' : ℕ) (g : ℕ → ℝ) (σ : ℕ) : Set ℝ :=
  {t | ∃ m j, m < b ^ (j + k') ∧ a * m / b ^ j = σ ∧ t = tau a b (k' + 1) g m j}

/-- The potential: the infimum of the tail sums of a state. -/
noncomputable def Vp (a b k' : ℕ) (g : ℕ → ℝ) (σ : ℕ) : ℝ := sInf (Sset a b k' g σ)

/-- The arc weight. -/
noncomputable def gl (a b k' : ℕ) (g : ℕ → ℝ) (ℓ : ℕ) : ℝ :=
  g (ℓ % b ^ (k' + 1)) - g (ℓ / a)

theorem Sset_nonempty (a b k' : ℕ) (ha : 2 ≤ a) (hb : 2 ≤ b) (g : ℕ → ℝ) (σ : ℕ)
    (hσ : σ < a * b ^ k') : (Sset a b k' g σ).Nonempty := by
  have hX : a < b ^ a := Nat.lt_pow_self (by omega)
  set X := b ^ a with hXdef
  set y := σ * X + (a - 1) with hy
  set m := y / a with hm
  have h1 : a * m + y % a = y := Nat.div_add_mod y a
  have h2 : y % a < a := Nat.mod_lt _ (by omega)
  have h3 : σ * X ≤ a * m := by
    have : y = σ * X + (a - 1) := hy
    omega
  have h4 : a * m ≤ σ * X + (a - 1) := by
    have : y = σ * X + (a - 1) := hy
    omega
  have h5 : σ * X + (a - 1) < (σ + 1) * X := by
    rw [add_mul, one_mul]; exact Nat.add_lt_add_left (by omega) _
  have hσ1 : (σ + 1) * X ≤ (a * b ^ k') * X := Nat.mul_le_mul_right _ hσ
  refine ⟨_, m, a, ?_, ?_, rfl⟩
  · have : a * m < a * (b ^ (a + k')) := by
      rw [pow_add]
      calc a * m ≤ σ * X + (a - 1) := h4
        _ < (σ + 1) * X := h5
        _ ≤ (a * b ^ k') * X := hσ1
        _ = a * (X * b ^ k') := by ring
    exact Nat.lt_of_mul_lt_mul_left this
  · apply Nat.div_eq_of_lt_le h3
    exact lt_of_le_of_lt h4 h5

theorem Vp_ge (a b k' : ℕ) (ha : 2 ≤ a) (hb : 2 ≤ b) (g : ℕ → ℝ) (K1 : ℝ)
    (hlow : ∀ j m, m < b ^ (j + k') → -K1 ≤ tau a b (k' + 1) g m j)
    (σ : ℕ) (hσ : σ < a * b ^ k') : -K1 ≤ Vp a b k' g σ := by
  apply le_csInf (Sset_nonempty a b k' ha hb g σ hσ)
  rintro t ⟨m, j, hm, -, rfl⟩
  exact hlow j m hm

theorem Vp_le (a b k' : ℕ) (g : ℕ → ℝ) (K1 : ℝ)
    (hlow : ∀ j m, m < b ^ (j + k') → -K1 ≤ tau a b (k' + 1) g m j)
    (σ m j : ℕ) (hm : m < b ^ (j + k')) (hσ : a * m / b ^ j = σ) :
    Vp a b k' g σ ≤ tau a b (k' + 1) g m j := by
  apply csInf_le
  · refine ⟨-K1, ?_⟩
    rintro t ⟨m', j', hm', -, rfl⟩
    exact hlow j' m' hm'
  · exact ⟨m, j, hm, hσ, rfl⟩

theorem Vp_rec (a b k' : ℕ) (ha : 2 ≤ a) (hb : 2 ≤ b) (g : ℕ → ℝ) (K1 : ℝ)
    (hlow : ∀ j m, m < b ^ (j + k') → -K1 ≤ tau a b (k' + 1) g m j)
    (ℓ : ℕ) (hℓ : ℓ < b * (a * b ^ k')) :
    Vp a b k' g (ℓ / b) ≤ gl a b k' g ℓ + Vp a b k' g (ℓ % (a * b ^ k')) := by
  set N := a * b ^ k' with hN
  have hNpos : 0 < N := by positivity
  have hσ' : ℓ % N < N := Nat.mod_lt _ hNpos
  have key : Vp a b k' g (ℓ / b) - gl a b k' g ℓ ≤ Vp a b k' g (ℓ % N) := by
    apply le_csInf (Sset_nonempty a b k' ha hb g _ hσ')
    rintro t ⟨m', j, hm', hσm', rfl⟩
    set t0 := ℓ / N with ht0
    have ht0b : t0 < b := Nat.div_lt_of_lt_mul (by rw [mul_comm]; exact hℓ)
    set m := m' + b ^ (j + k') * t0 with hm
    have hB : 0 < b ^ (j + k') := by positivity
    have hmlt : m < b ^ (j + 1 + k') := by
      have : b ^ (j + 1 + k') = b ^ (j + k') * b := by ring
      rw [this]
      calc m = m' + b ^ (j + k') * t0 := rfl
        _ < b ^ (j + k') + b ^ (j + k') * t0 := by omega
        _ = b ^ (j + k') * (t0 + 1) := by ring
        _ ≤ b ^ (j + k') * b := Nat.mul_le_mul_left _ ht0b
    have hamj : a * m / b ^ j = ℓ := by
      have h1 : a * m = a * m' + b ^ j * (N * t0) := by
        rw [hm, hN, pow_add]; ring
      have hbj : 0 < b ^ j := by positivity
      rw [h1, Nat.add_mul_div_left _ _ hbj, hσm']
      have := Nat.mod_add_div ℓ N
      omega
    have hstate : a * m / b ^ (j + 1) = ℓ / b := by
      rw [pow_succ, ← Nat.div_div_eq_div_mul, hamj]
    have hmdiv : m / b ^ j = ℓ / a := by
      rw [← hamj, Nat.div_div_eq_div_mul, mul_comm a m, Nat.mul_div_mul_right _ _ (by omega : 0 < a)]
    have hQ : ℓ / a < b ^ (k' + 1) := by
      apply Nat.div_lt_of_lt_mul
      calc ℓ < b * (a * b ^ k') := hℓ
        _ = b ^ (k' + 1) * a := by ring
        _ = a * b ^ (k' + 1) := by ring
    have htau : tau a b (k' + 1) g m (j + 1) = tau a b (k' + 1) g m' j + gl a b k' g ℓ := by
      unfold tau
      rw [Finset.sum_range_succ]
      congr 1
      · apply Finset.sum_congr rfl
        intro p hp
        exact gd_add a b (k' + 1) hb g m' t0 p (j + k') (by have := Finset.mem_range.mp hp; omega)
      · unfold gd gl
        rw [hamj, hmdiv, Nat.mod_eq_of_lt hQ]
    have := Vp_le a b k' g K1 hlow (ℓ / b) m (j + 1) hmlt hstate
    rw [htau] at this
    linarith
  linarith

theorem sum_mod_eq (h : ℕ → ℝ) (n m : ℕ) :
    ∑ ℓ ∈ Finset.range (n * m), h (ℓ % m) = n * ∑ x ∈ Finset.range m, h x := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.succ_mul, Finset.sum_range_add, ih]
    have : ∀ x ∈ Finset.range m, h ((n * m + x) % m) = h x := by
      intro x hx
      rw [Nat.mul_comm, Nat.mul_add_mod, Nat.mod_eq_of_lt (Finset.mem_range.mp hx)]
    rw [Finset.sum_congr rfl this]
    push_cast; ring

theorem sum_div_eq (h : ℕ → ℝ) (n m : ℕ) (hm : 0 < m) :
    ∑ ℓ ∈ Finset.range (n * m), h (ℓ / m) = m * ∑ x ∈ Finset.range n, h x := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.succ_mul, Finset.sum_range_add, ih, Finset.sum_range_succ]
    have : ∀ x ∈ Finset.range m, h ((n * m + x) / m) = h n := by
      intro x hx
      rw [Nat.mul_comm, Nat.mul_add_div hm, Nat.div_eq_of_lt (Finset.mem_range.mp hx), add_zero]
    rw [Finset.sum_congr rfl this]
    simp
    ring

theorem Vp_eq (a b k' : ℕ) (ha : 2 ≤ a) (hb : 2 ≤ b) (g : ℕ → ℝ) (K1 : ℝ)
    (hlow : ∀ j m, m < b ^ (j + k') → -K1 ≤ tau a b (k' + 1) g m j)
    (ℓ : ℕ) (hℓ : ℓ < b * (a * b ^ k')) :
    gl a b k' g ℓ = Vp a b k' g (ℓ / b) - Vp a b k' g (ℓ % (a * b ^ k')) := by
  set N := a * b ^ k' with hN
  set Q := b ^ (k' + 1) with hQ
  have hNpos : 0 < N := by positivity
  have hQpos : 0 < Q := by positivity
  have hbN : b * N = a * Q := by rw [hN, hQ]; ring
  have hbN' : b * N = Q * a := by rw [hbN]; ring
  have hbN'' : b * N = N * b := by ring
  have hterm : ∀ ℓ' ∈ Finset.range (b * N),
      0 ≤ gl a b k' g ℓ' - Vp a b k' g (ℓ' / b) + Vp a b k' g (ℓ' % N) := by
    intro ℓ' hℓ'
    have := Vp_rec a b k' ha hb g K1 hlow ℓ' (Finset.mem_range.mp hℓ')
    linarith
  have hsum : ∑ ℓ' ∈ Finset.range (b * N),
      (gl a b k' g ℓ' - Vp a b k' g (ℓ' / b) + Vp a b k' g (ℓ' % N)) = 0 := by
    rw [Finset.sum_add_distrib, Finset.sum_sub_distrib]
    have e1 : ∑ ℓ' ∈ Finset.range (b * N), gl a b k' g ℓ' = 0 := by
      unfold gl
      rw [Finset.sum_sub_distrib]
      have s1 : ∑ ℓ' ∈ Finset.range (b * N), g (ℓ' % Q) = a * ∑ x ∈ Finset.range Q, g x := by
        rw [hbN]; exact sum_mod_eq g a Q
      have s2 : ∑ ℓ' ∈ Finset.range (b * N), g (ℓ' / a) = a * ∑ x ∈ Finset.range Q, g x := by
        rw [hbN']; exact sum_div_eq g Q a (by omega)
      rw [s1, s2]; ring
    have e2 : ∑ ℓ' ∈ Finset.range (b * N), Vp a b k' g (ℓ' / b) =
        b * ∑ x ∈ Finset.range N, Vp a b k' g x := by
      rw [hbN'']; exact sum_div_eq _ N b (by omega)
    have e3 : ∑ ℓ' ∈ Finset.range (b * N), Vp a b k' g (ℓ' % N) =
        b * ∑ x ∈ Finset.range N, Vp a b k' g x := sum_mod_eq _ b N
    rw [e1, e2, e3]; ring
  have := (Finset.sum_eq_zero_iff_of_nonneg hterm).mp hsum ℓ (Finset.mem_range.mpr hℓ)
  linarith

theorem mod_decomp (a b P c t : ℕ) (ha : 0 < a) (hP : 0 < P) :
    (c + P * b * t) % (a * P) = c % P + P * ((c / P + b * t) % a) := by
  have h1 : c + P * b * t = (c % P + P * ((c / P + b * t) % a)) + (a * P) * ((c / P + b * t) / a) := by
    have e1 := Nat.mod_add_div c P
    have e2 := Nat.mod_add_div (c / P + b * t) a
    calc c + P * b * t = c % P + P * (c / P) + P * b * t := by rw [e1]
      _ = c % P + P * (c / P + b * t) := by ring
      _ = c % P + P * ((c / P + b * t) % a + a * ((c / P + b * t) / a)) := by rw [e2]
      _ = _ := by ring
  rw [h1, Nat.add_mul_mod_self_left]
  apply Nat.mod_eq_of_lt
  have h2 : c % P < P := Nat.mod_lt _ hP
  have h3 : (c / P + b * t) % a < a := Nat.mod_lt _ ha
  calc c % P + P * ((c / P + b * t) % a) < P + P * ((c / P + b * t) % a) := by omega
    _ = P * ((c / P + b * t) % a + 1) := by ring
    _ ≤ P * a := Nat.mul_le_mul_left _ h3
    _ = a * P := by ring

theorem sum_reindex (a b P : ℕ) (ha : 0 < a) (hP : 0 < P) (hab : Nat.Coprime a b) (G : ℕ → ℝ)
    (c : ℕ) :
    ∑ t ∈ Finset.range a, G ((c + P * b * t) % (a * P)) =
      ∑ s ∈ Finset.range a, G (c % P + P * s) := by
  simp only [mod_decomp a b P c _ ha hP]
  set e := c / P
  set ι : ℕ → ℕ := fun t => (e + b * t) % a with hι
  have hinj : Set.InjOn ι (Finset.range a : Set ℕ) := by
    intro t1 h1 t2 h2 h
    have h1' : t1 < a := Finset.mem_range.mp h1
    have h2' : t2 < a := Finset.mem_range.mp h2
    have hm : e + b * t1 ≡ e + b * t2 [MOD a] := h
    have hm2 : b * t1 ≡ b * t2 [MOD a] := Nat.ModEq.add_left_cancel' e hm
    have hm3 : t1 ≡ t2 [MOD a] := Nat.ModEq.cancel_left_of_coprime (by simpa [Nat.gcd_comm] using hab) hm2
    have := hm3
    unfold Nat.ModEq at this
    rwa [Nat.mod_eq_of_lt h1', Nat.mod_eq_of_lt h2'] at this
  have himg : (Finset.range a).image ι = Finset.range a := by
    apply Finset.eq_of_subset_of_card_le
    · intro x hx
      obtain ⟨t, -, rfl⟩ := Finset.mem_image.mp hx
      exact Finset.mem_range.mpr (Nat.mod_lt _ ha)
    · rw [Finset.card_image_of_injOn hinj]
  have := Finset.sum_image (f := fun s => G (c % P + P * s)) hinj
  rw [himg] at this
  exact this.symm

/-- The averaged potential on the `k'`-digit states. -/
noncomputable def Dp (a b k' : ℕ) (g : ℕ → ℝ) (c' : ℕ) : ℝ :=
  (1 / (a : ℝ)) * ∑ t ∈ Finset.range a, Vp a b k' g (c' + b ^ k' * t)

theorem avg_eq (a b k' : ℕ) (ha : 2 ≤ a) (hb : 2 ≤ b) (hab : Nat.Coprime a b) (g : ℕ → ℝ)
    (K1 : ℝ) (hlow : ∀ j m, m < b ^ (j + k') → -K1 ≤ tau a b (k' + 1) g m j)
    (c : ℕ) (hc : c < b ^ k' * b) :
    g c - (1 / (a : ℝ)) * ∑ t ∈ Finset.range a, g ((c + b ^ k' * b * t) / a) =
      Dp a b k' g (c / b) - Dp a b k' g (c % b ^ k') := by
  have hP : 0 < b ^ k' := by positivity
  have ha0 : (a : ℝ) ≠ 0 := by positivity
  have hbpos : 0 < b := by omega
  have hl : ∀ t ∈ Finset.range a, gl a b k' g (c + b ^ k' * b * t) =
      Vp a b k' g ((c + b ^ k' * b * t) / b) - Vp a b k' g ((c + b ^ k' * b * t) % (a * b ^ k')) := by
    intro t ht
    have ht' := Finset.mem_range.mp ht
    apply Vp_eq a b k' ha hb g K1 hlow
    calc c + b ^ k' * b * t < b ^ k' * b + b ^ k' * b * t := by omega
      _ = b ^ k' * b * (t + 1) := by ring
      _ ≤ b ^ k' * b * a := Nat.mul_le_mul_left _ ht'
      _ = b * (a * b ^ k') := by ring
  have h1 : ∑ t ∈ Finset.range a, gl a b k' g (c + b ^ k' * b * t) =
      a * g c - ∑ t ∈ Finset.range a, g ((c + b ^ k' * b * t) / a) := by
    unfold gl
    rw [Finset.sum_sub_distrib]
    have : ∀ t ∈ Finset.range a, g ((c + b ^ k' * b * t) % b ^ (k' + 1)) = g c := by
      intro t _
      rw [pow_succ, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hc]
    rw [Finset.sum_congr rfl this]
    simp
  have h2 : ∑ t ∈ Finset.range a, Vp a b k' g ((c + b ^ k' * b * t) / b) =
      a * Dp a b k' g (c / b) := by
    unfold Dp
    rw [← mul_assoc, mul_one_div_cancel ha0, one_mul]
    apply Finset.sum_congr rfl
    intro t _
    have : c + b ^ k' * b * t = c + b * (b ^ k' * t) := by ring
    rw [this, Nat.add_mul_div_left _ _ hbpos]
  have h3 : ∑ t ∈ Finset.range a, Vp a b k' g ((c + b ^ k' * b * t) % (a * b ^ k')) =
      a * Dp a b k' g (c % b ^ k') := by
    unfold Dp
    rw [← mul_assoc, mul_one_div_cancel ha0, one_mul]
    exact sum_reindex a b (b ^ k') (by omega) hP hab (Vp a b k' g) c
  have h4 := Finset.sum_congr rfl hl
  rw [Finset.sum_sub_distrib, h1, h2, h3] at h4
  have h5 : (a : ℝ) * (g c - (1 / (a : ℝ)) * ∑ t ∈ Finset.range a, g ((c + b ^ k' * b * t) / a)) =
      a * (Dp a b k' g (c / b) - Dp a b k' g (c % b ^ k')) := by
    rw [mul_sub, ← mul_assoc, mul_one_div_cancel ha0, one_mul]
    linarith
  exact mul_left_cancel₀ ha0 h5

/-- The averaging (transfer) operator of the map `x ↦ a x` on functions of
the first `k` digits, indexed by `c < Q`. -/
noncomputable def Aop (a Q : ℕ) : (ℕ → ℝ) →ₗ[ℝ] (ℕ → ℝ) where
  toFun f := fun c => if c < Q then (1 / (a : ℝ)) * ∑ t ∈ Finset.range a, f ((c + Q * t) / a) else 0
  map_add' f g := by
    funext c
    by_cases hc : c < Q
    · simp [hc, Finset.sum_add_distrib, mul_add]
    · simp [hc]
  map_smul' r f := by
    funext c
    by_cases hc : c < Q
    · simp [hc, ← Finset.mul_sum]; ring
    · simp [hc]

theorem succ_lt (a Q c t : ℕ) (hc : c < Q) (ht : t < a) : (c + Q * t) / a < Q := by
  apply Nat.div_lt_of_lt_mul
  calc c + Q * t < Q + Q * t := by omega
    _ = Q * (t + 1) := by ring
    _ ≤ Q * a := Nat.mul_le_mul_left _ ht
    _ = a * Q := by ring

theorem iter_div (a Q c u n : ℕ) (ha : 0 < a) :
    (c + Q * u) / a ^ (n + 1) = ((c + Q * (u % a)) / a + Q * (u / a)) / a ^ n := by
  have hu : u = u % a + a * (u / a) := (Nat.mod_add_div u a).symm
  have h1 : (c + Q * (u % a)) / a + Q * (u / a) = (c + Q * u) / a := by
    have : c + Q * u = (c + Q * (u % a)) + a * (Q * (u / a)) := by
      conv_lhs => rw [hu]
      ring
    rw [this, Nat.add_mul_div_left _ _ ha]
  rw [h1, Nat.div_div_eq_div_mul, pow_succ']

theorem cover (a Q c e n : ℕ) (hc : c < Q) (he : e < Q) (hn : Q ≤ a ^ n) :
    ∃ u, u < a ^ n ∧ (c + Q * u) / a ^ n = e := by
  set A := a ^ n with hA
  have hQ : 0 < Q := by omega
  set z := e * A + (Q - 1) - c with hz
  set u := z / Q with hu
  have h1 : Q * u + z % Q = z := Nat.div_add_mod z Q
  have h2 : z % Q < Q := Nat.mod_lt _ hQ
  have h3 : e * A ≤ (Q - 1) * A := Nat.mul_le_mul_right _ (by omega)
  have h4 : (Q - 1) * A + A = Q * A := by
    have : Q = (Q - 1) + 1 := by omega
    conv_rhs => rw [this]
    ring
  have h5 : Q * u ≤ z := by omega
  have h6 : z < Q * u + Q := by omega
  refine ⟨u, ?_, ?_⟩
  · have : Q * u < Q * A := by omega
    exact Nat.lt_of_mul_lt_mul_left this
  · apply Nat.div_eq_of_lt_le
    · omega
    · have : (e + 1) * A = e * A + A := by ring
      omega

theorem fixed_const (a Q : ℕ) (ha : 2 ≤ a) (hQ : 0 < Q) (f : ℕ → ℝ)
    (hf : ∀ c, c < Q → f c = (1 / (a : ℝ)) * ∑ t ∈ Finset.range a, f ((c + Q * t) / a)) :
    ∀ c, c < Q → f c = f 0 := by
  have ha0 : (a : ℝ) ≠ 0 := by positivity
  obtain ⟨cs, hcs, hmax⟩ := Finset.exists_max_image (Finset.range Q) f
    ⟨0, Finset.mem_range.mpr hQ⟩
  have hcs' : cs < Q := Finset.mem_range.mp hcs
  have hmax' : ∀ c, c < Q → f c ≤ f cs := fun c hc => hmax c (Finset.mem_range.mpr hc)
  -- closure of the maximum set under the successors
  have hclos : ∀ c, c < Q → f c = f cs → ∀ t, t < a → f ((c + Q * t) / a) = f cs := by
    intro c hc hfc t ht
    have hsum : ∑ t ∈ Finset.range a, f ((c + Q * t) / a) = ∑ _t ∈ Finset.range a, f cs := by
      have := hf c hc
      rw [hfc] at this
      simp only [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
      field_simp at this
      linarith
    have := (Finset.sum_eq_sum_iff_of_le (fun t ht => hmax' _
      (succ_lt a Q c t hc (Finset.mem_range.mp ht)))).mp hsum t (Finset.mem_range.mpr ht)
    exact this
  have hiter : ∀ n u c, u < a ^ n → c < Q → f c = f cs → f ((c + Q * u) / a ^ n) = f cs ∧
      (c + Q * u) / a ^ n < Q := by
    intro n
    induction n with
    | zero =>
      intro u c hu hc hfc
      have : u = 0 := by simpa using hu
      subst this
      simpa using ⟨hfc, hc⟩
    | succ n ih =>
      intro u c hu hc hfc
      have hua : u % a < a := Nat.mod_lt _ (by omega)
      have hlt : u / a < a ^ n := by
        apply Nat.div_lt_of_lt_mul
        rw [← pow_succ']; exact hu
      have hc1 := succ_lt a Q c (u % a) hc hua
      have hf1 := hclos c hc hfc (u % a) hua
      have := ih (u / a) _ hlt hc1 hf1
      rw [iter_div a Q c u n (by omega)]
      exact this
  intro c hc
  have hall : ∀ e, e < Q → f e = f cs := by
    intro e he
    obtain ⟨u, hu, hue⟩ := cover a Q cs e Q hcs' he (le_of_lt (Nat.lt_pow_self (by omega)))
    have := (hiter Q u cs hu hcs' rfl).1
    rwa [hue] at this
  rw [hall c hc, hall 0 hQ]

theorem Aop_apply (a Q : ℕ) (f : ℕ → ℝ) (c : ℕ) :
    Aop a Q f c =
      if c < Q then (1 / (a : ℝ)) * ∑ t ∈ Finset.range a, f ((c + Q * t) / a) else 0 := rfl

/-- `id - A`. -/
noncomputable def Bop (a Q : ℕ) : (ℕ → ℝ) →ₗ[ℝ] (ℕ → ℝ) := LinearMap.id - Aop a Q

theorem Bop_apply (a Q : ℕ) (f : ℕ → ℝ) (c : ℕ) : Bop a Q f c = f c - Aop a Q f c := rfl

/-- The local coboundaries `c ↦ u (c / b) - u (c % P)` on `c < Q`. -/
def Csub (b P Q : ℕ) : Submodule ℝ (ℕ → ℝ) where
  carrier := {f | ∃ u : ℕ → ℝ, ∀ c, f c = if c < Q then u (c / b) - u (c % P) else 0}
  add_mem' := by
    rintro f g ⟨u, hu⟩ ⟨v, hv⟩
    refine ⟨u + v, fun c => ?_⟩
    simp only [Pi.add_apply, hu, hv]
    by_cases hc : c < Q
    · simp [hc]; ring
    · simp [hc]
  zero_mem' := ⟨0, fun c => by simp⟩
  smul_mem' := by
    rintro r f ⟨u, hu⟩
    refine ⟨r • u, fun c => ?_⟩
    simp only [Pi.smul_apply, hu, smul_eq_mul]
    by_cases hc : c < Q
    · simp [hc]; ring
    · simp [hc]

/-- Functions supported on `c < Q`. -/
def Xsub (Q : ℕ) : Submodule ℝ (ℕ → ℝ) where
  carrier := {f | ∀ n, Q ≤ n → f n = 0}
  add_mem' := by
    intro f g hf hg n hn
    simp [hf n hn, hg n hn]
  zero_mem' := fun n _ => rfl
  smul_mem' := by
    intro r f hf n hn
    simp [hf n hn]

theorem Csub_le_Xsub (b P Q : ℕ) : Csub b P Q ≤ Xsub Q := by
  rintro f ⟨u, hu⟩ n hn
  have : ¬ n < Q := by omega
  simp [hu, this]

theorem Xsub_finite (Q : ℕ) : FiniteDimensional ℝ (Xsub Q) := by
  have hinj : Function.Injective
      ((LinearMap.funLeft ℝ ℝ (Fin.val : Fin Q → ℕ)).comp (Xsub Q).subtype) := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro f hf
    apply Subtype.ext
    funext n
    by_cases hn : n < Q
    · have := congrFun hf ⟨n, hn⟩
      simpa using this
    · exact f.2 n (by omega)
  exact Module.Finite.of_injective _ hinj

theorem Aop_Csub (a b P : ℕ) (ha : 0 < a) (hb : 0 < b) (hP : 0 < P) (hab : Nat.Coprime a b)
    (f : ℕ → ℝ) (hf : f ∈ Csub b P (P * b)) : Aop a (P * b) f ∈ Csub b P (P * b) := by
  obtain ⟨u, hu⟩ := hf
  refine ⟨fun c' => (1 / (a : ℝ)) * ∑ t ∈ Finset.range a, u ((c' + P * t) / a), fun c => ?_⟩
  rw [Aop_apply]
  by_cases hc : c < P * b
  · simp only [hc, ite_true]
    have h1 : ∀ t ∈ Finset.range a, f ((c + P * b * t) / a) =
        u ((c + P * b * t) / a / b) - u ((c + P * b * t) / a % P) := by
      intro t ht
      have := succ_lt a (P * b) c t hc (Finset.mem_range.mp ht)
      simp [hu, this]
    rw [Finset.sum_congr rfl h1, Finset.sum_sub_distrib, mul_sub]
    have e1 : ∑ t ∈ Finset.range a, u ((c + P * b * t) / a / b) =
        ∑ t ∈ Finset.range a, u ((c / b + P * t) / a) := by
      apply Finset.sum_congr rfl
      intro t _
      have : c + P * b * t = c + b * (P * t) := by ring
      rw [Nat.div_div_eq_div_mul, mul_comm a b, ← Nat.div_div_eq_div_mul, this,
        Nat.add_mul_div_left _ _ hb]
    have e2 : ∑ t ∈ Finset.range a, u ((c + P * b * t) / a % P) =
        ∑ t ∈ Finset.range a, u ((c % P + P * t) / a) := by
      have h2 : ∀ t ∈ Finset.range a, u ((c + P * b * t) / a % P) =
          (fun y => u (y / a)) ((c + P * b * t) % (a * P)) := by
        intro t _
        simp only [Nat.mod_mul_right_div_self]
      rw [Finset.sum_congr rfl h2, sum_reindex a b P ha hP hab (fun y => u (y / a)) c]
    rw [e1, e2]
  · simp [hc]

theorem Bop_inj (a b k' : ℕ) (ha : 2 ≤ a) (hb : 2 ≤ b) (f : ℕ → ℝ)
    (hfC : f ∈ Csub b (b ^ k') (b ^ k' * b))
    (hfix : Bop a (b ^ k' * b) f = 0) : f = 0 := by
  have hP : 0 < b ^ k' := by positivity
  have hQ : 0 < b ^ k' * b := by positivity
  have hfix' : ∀ c, c < b ^ k' * b → f c = (1 / (a : ℝ)) * ∑ t ∈ Finset.range a,
      f ((c + b ^ k' * b * t) / a) := by
    intro c hc
    have := congrFun hfix c
    rw [Bop_apply, Aop_apply] at this
    simp only [hc, ite_true, Pi.zero_apply] at this
    linarith
  have hconst := fixed_const a (b ^ k' * b) ha hQ f hfix'
  obtain ⟨u, hu⟩ := hfC
  have hsum : ∑ c ∈ Finset.range (b ^ k' * b), f c = 0 := by
    have : ∀ c ∈ Finset.range (b ^ k' * b), f c = u (c / b) - u (c % b ^ k') := by
      intro c hc
      simp [hu, Finset.mem_range.mp hc]
    rw [Finset.sum_congr rfl this, Finset.sum_sub_distrib]
    have e1 := sum_div_eq u (b ^ k') b (by omega)
    have e2 := sum_mod_eq u b (b ^ k')
    rw [mul_comm b (b ^ k')] at e2
    rw [e1, e2]; ring
  have h0 : f 0 = 0 := by
    have : ∑ c ∈ Finset.range (b ^ k' * b), f c = ((b ^ k' * b : ℕ) : ℝ) * f 0 := by
      rw [Finset.sum_congr rfl (fun c hc => hconst c (Finset.mem_range.mp hc))]
      simp
    rw [this] at hsum
    have hne : ((b ^ k' * b : ℕ) : ℝ) ≠ 0 := by positivity
    exact (mul_eq_zero.mp hsum).resolve_left hne
  funext c
  by_cases hc : c < b ^ k' * b
  · rw [hconst c hc, h0]; rfl
  · have : ¬ c < b ^ k' * b := hc
    simp [hu, this]

theorem Bop_zero_fix (a Q : ℕ) (f : ℕ → ℝ) (hfix : Bop a Q f = 0) :
    ∀ c, c < Q → f c = (1 / (a : ℝ)) * ∑ t ∈ Finset.range a, f ((c + Q * t) / a) := by
  intro c hc
  have := congrFun hfix c
  rw [Bop_apply, Aop_apply] at this
  simp only [hc, ite_true, Pi.zero_apply] at this
  linarith

/-- The cohomological core: a weight whose multiplication-by-`a` window sums are
bounded below by the plain window sums is a constant plus a local coboundary. -/
theorem core (a b k' : ℕ) (ha : 2 ≤ a) (hb : 2 ≤ b) (hab : Nat.Coprime a b) (g : ℕ → ℝ) (K : ℝ)
    (hK : ∀ n, 1 ≤ n → Wi b (k' + 1) g n - K ≤ Wi b (k' + 1) g (a * n)) :
    ∃ μ : ℝ, ∃ u : ℕ → ℝ, ∀ c, c < b ^ (k' + 1) → g c = μ + u (c / b) - u (c % b ^ k') := by
  have hP : 0 < b ^ k' := by positivity
  have hQeq : b ^ (k' + 1) = b ^ k' * b := pow_succ _ _
  have hQ : 0 < b ^ k' * b := by positivity
  set Mg : ℝ := ∑ c ∈ Finset.range (b ^ (k' + 1)), |g c| with hMg
  have hM : ∀ c, c < b ^ (k' + 1) → |g c| ≤ Mg := fun c hc =>
    Finset.single_le_sum (f := fun c => |g c|) (fun _ _ => abs_nonneg _) (Finset.mem_range.mpr hc)
  have hlow := tau_lower a b k' ha hb g K Mg hM hK
  set g0 : ℕ → ℝ := fun c => if c < b ^ k' * b then g c else 0 with hg0
  have hρ : Bop a (b ^ k' * b) g0 ∈ Csub b (b ^ k') (b ^ k' * b) := by
    refine ⟨Dp a b k' g, fun c => ?_⟩
    rw [Bop_apply, Aop_apply]
    by_cases hc : c < b ^ k' * b
    · simp only [hc, ite_true]
      have h1 : ∀ t ∈ Finset.range a, g0 ((c + b ^ k' * b * t) / a) =
          g ((c + b ^ k' * b * t) / a) := by
        intro t ht
        have := succ_lt a (b ^ k' * b) c t hc (Finset.mem_range.mp ht)
        simp [hg0, this]
      rw [Finset.sum_congr rfl h1]
      have h2 : g0 c = g c := by simp [hg0, hc]
      rw [h2]
      exact avg_eq a b k' ha hb hab g _ hlow c hc
    · simp [hg0, hc]
  have : FiniteDimensional ℝ (Xsub (b ^ k' * b)) := Xsub_finite _
  have : FiniteDimensional ℝ (Csub b (b ^ k') (b ^ k' * b)) :=
    Submodule.finiteDimensional_of_le (Csub_le_Xsub _ _ _)
  have hmaps : ∀ f ∈ Csub b (b ^ k') (b ^ k' * b), Bop a (b ^ k' * b) f ∈ Csub b (b ^ k') (b ^ k' * b) := by
    intro f hf
    have h1 := Aop_Csub a b (b ^ k') (by omega) (by omega) hP hab f hf
    have : Bop a (b ^ k' * b) f = f - Aop a (b ^ k' * b) f := rfl
    rw [this]
    exact Submodule.sub_mem _ hf h1
  have hinj : Function.Injective ((Bop a (b ^ k' * b)).restrict hmaps) := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro f hf
    apply Subtype.ext
    apply Bop_inj a b k' ha hb f.1 f.2
    exact congrArg Subtype.val hf
  have hsurj := LinearMap.injective_iff_surjective.mp hinj
  obtain ⟨f1, hf1⟩ := hsurj ⟨_, hρ⟩
  have hf1' : Bop a (b ^ k' * b) f1.1 = Bop a (b ^ k' * b) g0 := congrArg Subtype.val hf1
  have hdiff : Bop a (b ^ k' * b) (g0 - f1.1) = 0 := by rw [map_sub, hf1', sub_self]
  have hconst := fixed_const a (b ^ k' * b) ha hQ _ (Bop_zero_fix a _ _ hdiff)
  obtain ⟨u1, hu1⟩ := f1.2
  refine ⟨(g0 - f1.1) 0, u1, fun c hc => ?_⟩
  rw [hQeq] at hc
  have h1 := hconst c hc
  have h2 : g0 c = g c := by simp [hg0, hc]
  have h3 := hu1 c
  have h4 : (g0 - f1.1) 0 = g0 0 - f1.1 0 := rfl
  simp only [hc, ite_true] at h3
  simp only [Pi.sub_apply] at h1
  linarith

/-- The word of the `k` base-`b` digits of `c`, most significant first. -/
def wordOf (b k c : ℕ) : Fin k → ZMod b := fun j => ((c / b ^ (k - 1 - j.1) : ℕ) : ZMod b)

theorem window_eq (b k n : ℕ) (hb : 2 ≤ b) (hn : 1 ≤ n) (i : ℕ)
    (hi : i + k ≤ Nat.log b n + 1) :
    window b k n i = wordOf b k (n / b ^ (Nat.log b n + 1 - k - i) % b ^ k) := by
  funext j
  have hj := j.2
  have hlen : (Nat.digits b n).length = Nat.log b n + 1 := Nat.length_digits b n (by omega) (by omega)
  unfold window wordOf
  have h1 : (Nat.digits b n).reverse.getD (i + j) 0 = n / b ^ (Nat.log b n + 1 - 1 - (i + j)) % b := by
    have := congrFun (List.getD_reverse (l := Nat.digits b n) (i + j) (by omega)) 0
    rw [this, hlen, Nat.getD_digits n _ hb]
  rw [h1, ZMod.natCast_mod, ZMod.natCast_eq_natCast_iff' _ _ b]
  have hs : k - 1 - j.1 < k := by omega
  have h2 : b ^ k = b ^ (k - 1 - j.1) * b ^ (k - (k - 1 - j.1)) := by
    rw [← pow_add]; congr 1; omega
  rw [h2, Nat.mod_mul_right_div_self, Nat.div_div_eq_div_mul, ← pow_add]
  have h3 : Nat.log b n + 1 - k - i + (k - 1 - j.1) = Nat.log b n + 1 - 1 - (i + j.1) := by omega
  rw [h3]
  symm
  apply Nat.mod_mod_of_dvd
  exact dvd_pow_self b (by omega)

theorem windowSum_eq (b k : ℕ) (hb : 2 ≤ b) (phi : (Fin k → ZMod b) → ℝ) (n : ℕ) (hn : 1 ≤ n) :
    windowSum b k phi n = Wi b k (fun c => phi (wordOf b k c)) n := by
  unfold windowSum Wi
  rw [Nat.length_digits b n (by omega) (by omega)]
  have hm : Nat.log b n + 1 + 1 - k = Nat.log b n + 2 - k := by omega
  rw [hm, ← Finset.sum_range_reflect (fun p => phi (wordOf b k (n / b ^ p % b ^ k)))]
  apply Finset.sum_congr rfl
  intro i hi
  have hi' := Finset.mem_range.mp hi
  have := window_eq b k n hb hn i (by omega)
  rw [this]
  have h5 : Nat.log b n + 2 - k - 1 - i = Nat.log b n + 1 - k - i := by omega
  show _ = phi (wordOf b k (n / b ^ (Nat.log b n + 2 - k - 1 - i) % b ^ k))
  rw [h5]

theorem hK_three (k : ℕ) (g : ℕ → ℝ) (Mg : ℝ) (hM : ∀ c, c < 3 ^ k → |g c| ≤ Mg)
    (F B : ℕ → ℝ) (C : ℝ)
    (hF : ∀ n ∈ units, F n = Wi 3 k g n + B n) (hB : ∀ n ∈ units, |B n| ≤ C)
    (hdesc : ∀ n ∈ units, 1 < n → F (collatzT n) ≤ F n) (N0 : ℕ) (hN0 : 1 ≤ N0) :
    Wi 3 k g N0 - (2 * C + 2 * Mg) ≤ Wi 3 k g (2 * N0) := by
  have h1 := Wi_append 3 k (by norm_num) g Mg hM N0 1 1 hN0 (by norm_num)
  have h2 := Wi_append 3 k (by norm_num) g Mg hM (2 * N0) 2 1 (by omega) (by norm_num)
  simp only [pow_one, Nat.cast_one, one_mul] at h1 h2
  have hn : N0 * 3 + 1 ∈ units := ⟨by omega, by omega⟩
  have h2n : 2 * (N0 * 3 + 1) ∈ units := ⟨by omega, by omega⟩
  have hT : collatzT (2 * (N0 * 3 + 1)) = N0 * 3 + 1 := by
    unfold collatzT
    have : 2 * (N0 * 3 + 1) % 2 = 0 := by omega
    simp [this]
  have hd := hdesc _ h2n (by omega)
  rw [hT, hF _ hn, hF _ h2n] at hd
  have hb1 := abs_le.mp (hB _ hn)
  have hb2 := abs_le.mp (hB _ h2n)
  have e2 : 2 * (N0 * 3 + 1) = 2 * N0 * 3 + 2 := by ring
  rw [e2] at hd hb2
  rw [abs_le] at h1 h2
  linarith [h1.1, h1.2, h2.1, h2.2, hb1.1, hb1.2, hb2.1, hb2.2]

theorem hK_two (k : ℕ) (g : ℕ → ℝ) (Mg : ℝ) (hM : ∀ c, c < 2 ^ k → |g c| ≤ Mg)
    (F B : ℕ → ℝ) (C : ℝ)
    (hF : ∀ n ∈ units, F n = Wi 2 k g n + B n) (hB : ∀ n ∈ units, |B n| ≤ C)
    (hdesc : ∀ n ∈ units, 1 < n → F (collatzT n) ≤ F n) (N0 : ℕ) (hN0 : 1 ≤ N0) :
    Wi 2 k g (3 * N0) ≤ Wi 2 k g N0 + (2 * C + 9 * Mg) := by
  set e := (3 - N0 % 3) % 3 with he
  have he3 : e < 3 := Nat.mod_lt _ (by norm_num)
  have hn3 : (N0 * 2 ^ 4 + e) % 3 = 0 := by omega
  set n := N0 * 2 ^ 4 + e with hn
  have hnpos : 16 ≤ n := by omega
  have h1 := Wi_append 2 k (by norm_num) g Mg hM N0 e 4 hN0 (by omega)
  have h2 := Wi_append 2 k (by norm_num) g Mg hM n 1 1 (by omega) (by norm_num)
  have h3 := Wi_append 2 k (by norm_num) g Mg hM (3 * N0) (3 * e + 2) 4 (by omega) (by omega)
  simp only [pow_one, Nat.cast_one, one_mul] at h2
  have hx : 2 * n + 1 ∈ units := ⟨by omega, by omega⟩
  have hy : 3 * n + 2 ∈ units := ⟨by omega, by omega⟩
  have hT : collatzT (2 * n + 1) = 3 * n + 2 := by
    unfold collatzT
    have : (2 * n + 1) % 2 ≠ 0 := by omega
    simp only [this, ite_false]
    omega
  have hd := hdesc _ hx (by omega)
  rw [hT, hF _ hy, hF _ hx] at hd
  have hb1 := abs_le.mp (hB _ hx)
  have hb2 := abs_le.mp (hB _ hy)
  have e1 : n * 2 + 1 = 2 * n + 1 := by ring
  rw [← hn] at h1
  have e3 : 3 * N0 * 2 ^ 4 + (3 * e + 2) = 3 * n + 2 := by rw [hn]; ring
  rw [e1] at h2
  rw [e3] at h3
  rw [abs_le] at h1 h2 h3
  push_cast at h1 h2 h3
  linarith [h1.1, h1.2, h2.1, h2.2, h3.1, h3.2, hb1.1, hb1.2, hb2.1, hb2.2]

theorem Wi_cobound (b k' : ℕ) (hb : 2 ≤ b) (g u : ℕ → ℝ) (μ : ℝ)
    (hg : ∀ c, c < b ^ (k' + 1) → g c = μ + u (c / b) - u (c % b ^ k')) (n : ℕ) :
    |Wi b (k' + 1) g n - μ * ((Nat.log b n : ℝ) + 1)| ≤
      |μ| * k' + 2 * ∑ x ∈ Finset.range (b ^ k'), |u x| := by
  have hP : 0 < b ^ k' := by positivity
  have hQ : b ^ (k' + 1) = b * b ^ k' := pow_succ' _ _
  set f : ℕ → ℝ := fun q => u (n / b ^ q % b ^ k') with hf
  have hterm : ∀ p, g (n / b ^ p % b ^ (k' + 1)) = μ + (f (p + 1) - f p) := by
    intro p
    rw [hg _ (Nat.mod_lt _ (by positivity))]
    have h1 : n / b ^ p % b ^ (k' + 1) / b = n / b ^ (p + 1) % b ^ k' := by
      rw [hQ, Nat.mod_mul_right_div_self, Nat.div_div_eq_div_mul, ← pow_succ]
    have h2 : n / b ^ p % b ^ (k' + 1) % b ^ k' = n / b ^ p % b ^ k' := by
      rw [hQ]; exact Nat.mod_mod_of_dvd _ (Dvd.intro_left b rfl)
    rw [h1, h2]
    simp only [hf]
    ring
  set T := Nat.log b n + 2 - (k' + 1) with hT
  have hsum : Wi b (k' + 1) g n = T * μ + (f T - f 0) := by
    unfold Wi
    rw [← hT, Finset.sum_congr rfl (fun p _ => hterm p), Finset.sum_add_distrib,
      Finset.sum_range_sub f T]
    simp
  set Mu : ℝ := ∑ x ∈ Finset.range (b ^ k'), |u x| with hMu
  have hu : ∀ q, |f q| ≤ Mu := fun q =>
    Finset.single_le_sum (f := fun x => |u x|) (fun _ _ => abs_nonneg _)
      (Finset.mem_range.mpr (Nat.mod_lt _ hP))
  have hT1 : (T : ℝ) ≤ (Nat.log b n : ℝ) + 1 := by
    have : T ≤ Nat.log b n + 1 := by omega
    exact_mod_cast this
  have hT2 : (Nat.log b n : ℝ) + 1 - k' ≤ T := by
    have : Nat.log b n + 1 ≤ T + k' := by omega
    have h : ((Nat.log b n + 1 : ℕ) : ℝ) ≤ (T : ℝ) + k' := by exact_mod_cast this
    push_cast at h
    linarith
  rw [hsum]
  have e1 : (T : ℝ) * μ + (f T - f 0) - μ * ((Nat.log b n : ℝ) + 1) =
      -(((Nat.log b n : ℝ) + 1 - T) * μ) + (f T - f 0) := by ring
  rw [e1]
  have h3 : |((Nat.log b n : ℝ) + 1 - T) * μ| ≤ k' * |μ| := by
    rw [abs_mul]
    apply mul_le_mul_of_nonneg_right _ (abs_nonneg _)
    rw [abs_of_nonneg (by linarith)]
    linarith
  have h4 := hu T
  have h5 := hu 0
  calc |-(((Nat.log b n : ℝ) + 1 - T) * μ) + (f T - f 0)|
      ≤ |-(((Nat.log b n : ℝ) + 1 - T) * μ)| + |f T - f 0| := abs_add_le _ _
    _ ≤ k' * |μ| + (|f T| + |f 0|) := by
        rw [abs_neg]; exact add_le_add h3 (abs_sub _ _)
    _ ≤ |μ| * k' + 2 * Mu := by nlinarith [abs_nonneg μ]

theorem two_pow_mem_units (r : ℕ) : 2 ^ r ∈ units := by
  refine ⟨Nat.one_le_two_pow, fun h => ?_⟩
  have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h
  omega

theorem chain_even (F : ℕ → ℝ) (δ : ℝ)
    (hδ : ∀ n ∈ units, 1 < n → n % 2 = 0 → F (collatzT n) + δ ≤ F n) (r : ℕ) :
    F 1 + r * δ ≤ F (2 ^ r) := by
  induction r with
  | zero => simp
  | succ r ih =>
    have hpos : 1 ≤ 2 ^ r := Nat.one_le_two_pow
    have hn : 2 ^ (r + 1) = 2 * 2 ^ r := by ring
    have h1 := hδ (2 ^ (r + 1)) (two_pow_mem_units _) (by omega) (by omega)
    have hT : collatzT (2 ^ (r + 1)) = 2 ^ r := by
      unfold collatzT
      have : 2 ^ (r + 1) % 2 = 0 := by omega
      simp only [this, ite_true]
      omega
    rw [hT] at h1
    push_cast
    linarith

theorem unit_of_mod (B : ℕ) (h : B % 3 = 0 ∨ B % 3 = 1) (hB : 1 ≤ B) : 2 * B - 1 ∈ units :=
  ⟨by omega, by omega⟩

theorem pow_two_mod_three (m : ℕ) : 4 ^ m % 3 = 1 := by
  rw [Nat.pow_mod]; norm_num

theorem chain_odd (F : ℕ → ℝ) (δ : ℝ)
    (hδ : ∀ n ∈ units, 1 < n → n % 2 = 1 → F (collatzT n) + δ ≤ F n) (r : ℕ)
    (hr3 : 3 ≤ r) (hrodd : r % 2 = 1) :
    F (3 ^ r - 1) + r * δ ≤ F (2 ^ r - 1) := by
  have key : ∀ i, i ≤ r → F (2 ^ (r - i) * 3 ^ i - 1) + i * δ ≤ F (2 ^ r - 1) := by
    intro i
    induction i with
    | zero => intro _; simp
    | succ i ih =>
      intro hi
      have ih' := ih (by omega)
      obtain ⟨s, hs⟩ : ∃ s, r - i = s + 1 := ⟨r - i - 1, by omega⟩
      have hs' : r - (i + 1) = s := by omega
      set B := 2 ^ s * 3 ^ i with hB
      have hBpos : 1 ≤ B := Nat.one_le_iff_ne_zero.mpr (by positivity)
      have e1 : 2 ^ (r - i) * 3 ^ i = 2 * B := by rw [hs, hB]; ring
      have e2 : 2 ^ (r - (i + 1)) * 3 ^ (i + 1) = 3 * B := by rw [hs', hB]; ring
      rw [e1] at ih'
      rw [e2]
      have hmod : B % 3 = 0 ∨ B % 3 = 1 := by
        rcases Nat.eq_zero_or_pos i with h0 | h0
        · right
          subst h0
          have hs0 : s = r - 1 := by omega
          obtain ⟨m, hm⟩ : ∃ m, s = 2 * m := ⟨s / 2, by omega⟩
          rw [hB, hm, pow_zero, mul_one, pow_mul]
          exact pow_two_mod_three m
        · left
          rw [hB]
          exact Nat.mod_eq_zero_of_dvd ((dvd_pow_self 3 (by omega)).mul_left _)
      have hB2 : 2 ≤ B := by
        rcases Nat.eq_zero_or_pos i with h0 | h0
        · subst h0
          have : 2 ≤ 2 ^ s := by
            calc 2 = 2 ^ 1 := by norm_num
              _ ≤ 2 ^ s := Nat.pow_le_pow_right (by norm_num) (by omega)
          simpa [hB] using this
        · have h3 : 3 ≤ 3 ^ i := by
            calc 3 = 3 ^ 1 := by norm_num
              _ ≤ 3 ^ i := Nat.pow_le_pow_right (by norm_num) h0
          have h2 : 1 ≤ 2 ^ s := Nat.one_le_two_pow
          calc 2 ≤ 3 := by norm_num
            _ ≤ 1 * 3 ^ i := by omega
            _ ≤ 2 ^ s * 3 ^ i := Nat.mul_le_mul_right _ h2
      have hunit := unit_of_mod B hmod hBpos
      have h1 := hδ (2 * B - 1) hunit (by omega) (by omega)
      have hT : collatzT (2 * B - 1) = 3 * B - 1 := by
        unfold collatzT
        have : (2 * B - 1) % 2 ≠ 0 := by omega
        simp only [this, ite_false]
        omega
      rw [hT] at h1
      push_cast
      linarith
  have := key r le_rfl
  simpa using this

theorem two_mul_three_pow (r : ℕ) : (r + 2) * 2 ^ r ≤ 2 * 3 ^ r := by
  induction r with
  | zero => norm_num
  | succ r ih =>
    have h1 : 2 * (r + 3) ≤ 3 * (r + 2) := by omega
    calc (r + 1 + 2) * 2 ^ (r + 1) = (2 * (r + 3)) * 2 ^ r := by ring
      _ ≤ (3 * (r + 2)) * 2 ^ r := Nat.mul_le_mul_right _ h1
      _ = 3 * ((r + 2) * 2 ^ r) := by ring
      _ ≤ 3 * (2 * 3 ^ r) := Nat.mul_le_mul_left _ ih
      _ = 2 * 3 ^ (r + 1) := by ring

theorem len_odd (b : ℕ) (hb : 2 ≤ b) (Δ : ℕ) :
    ∃ r, 3 ≤ r ∧ r % 2 = 1 ∧ Nat.log b (2 ^ r - 1) + Δ ≤ Nat.log b (3 ^ r - 1) := by
  set B := b ^ Δ with hB
  refine ⟨2 * B + 3, by omega, by omega, ?_⟩
  set r := 2 * B + 3 with hr
  have h1 := two_mul_three_pow r
  have h2 : (B + 1) * 2 ^ r ≤ 3 ^ r := by
    have : (2 * B + 2) * 2 ^ r ≤ (r + 2) * 2 ^ r := Nat.mul_le_mul_right _ (by omega)
    nlinarith
  have h3 : 1 ≤ 2 ^ r := Nat.one_le_two_pow
  have h4 : 2 ^ r - 1 ≠ 0 := by
    have : 2 ≤ 2 ^ r := by
      calc 2 = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ r := Nat.pow_le_pow_right (by norm_num) (by omega)
    omega
  apply Nat.le_log_of_pow_le (by omega)
  calc b ^ (Nat.log b (2 ^ r - 1) + Δ) = b ^ Nat.log b (2 ^ r - 1) * B := by rw [pow_add]
    _ ≤ (2 ^ r - 1) * B := Nat.mul_le_mul_right _ (Nat.pow_log_le_self b h4)
    _ ≤ 2 ^ r * B := Nat.mul_le_mul_right _ (by omega)
    _ ≤ 3 ^ r - 1 := by
        have h5 : 2 ^ r * B + 1 ≤ 3 ^ r := by
          have : (B + 1) * 2 ^ r = 2 ^ r * B + 2 ^ r := by ring
          omega
        exact Nat.le_sub_of_add_le h5

theorem len_even (b : ℕ) (hb : 2 ≤ b) (hb3 : b ≤ 3) (R : ℕ) : R ≤ Nat.log b (2 ^ (2 * R)) := by
  apply Nat.le_log_of_pow_le (by omega)
  calc b ^ R ≤ 4 ^ R := Nat.pow_le_pow_left (by omega) R
    _ = 2 ^ (2 * R) := by rw [pow_mul]; norm_num

theorem three_pow_units (r : ℕ) (hr : 1 ≤ r) : 3 ^ r - 1 ∈ units := by
  have h1 : 3 ∣ 3 ^ r := dvd_pow_self 3 (by omega)
  have h2 : 3 ≤ 3 ^ r := by
    calc 3 = 3 ^ 1 := by norm_num
      _ ≤ 3 ^ r := Nat.pow_le_pow_right (by norm_num) hr
  refine ⟨by omega, fun h => ?_⟩
  omega

theorem two_pow_sub_units (r : ℕ) (hrodd : r % 2 = 1) : 2 ^ r - 1 ∈ units := by
  obtain ⟨m, hm⟩ : ∃ m, r = 2 * m + 1 := ⟨r / 2, by omega⟩
  have h1 : 2 ^ r = 2 * 4 ^ m := by rw [hm, pow_succ, pow_mul]; norm_num; ring
  have h2 := pow_two_mod_three m
  have h3 : 1 ≤ 4 ^ m := Nat.one_le_pow _ _ (by norm_num)
  rw [h1]
  exact unit_of_mod _ (Or.inr h2) h3

theorem mu_zero (b : ℕ) (hb : b = 2 ∨ b = 3) (μ E : ℝ) (F : ℕ → ℝ)
    (hest : ∀ n ∈ units, |F n - μ * ((Nat.log b n : ℝ) + 1)| ≤ E)
    (hdesc : ∀ n ∈ units, 1 < n → F (collatzT n) ≤ F n) : μ = 0 := by
  have hb2 : 2 ≤ b := by omega
  have hb3 : b ≤ 3 := by omega
  apply le_antisymm
  · by_contra hμ
    replace hμ := not_le.mp hμ
    obtain ⟨Δ, hΔ⟩ := exists_nat_gt (2 * E / μ)
    obtain ⟨r, hr3, hrodd, hlen⟩ := len_odd b hb2 Δ
    have hch := chain_odd F 0 (fun n hn h1 _ => by simpa using hdesc n hn h1) r hr3 hrodd
    have e1 := hest _ (three_pow_units r (by omega))
    have e2 := hest _ (two_pow_sub_units r hrodd)
    have hlen' : ((Nat.log b (2 ^ r - 1) : ℝ) + Δ) ≤ (Nat.log b (3 ^ r - 1) : ℝ) := by
      exact_mod_cast hlen
    rw [abs_le] at e1 e2
    simp only [mul_zero, add_zero] at hch
    have : μ * Δ ≤ 2 * E := by nlinarith [e1.1, e1.2, e2.1, e2.2]
    rw [div_lt_iff₀ hμ] at hΔ
    linarith
  · by_contra hμ
    replace hμ := not_le.mp hμ
    obtain ⟨R, hR⟩ := exists_nat_gt (2 * E / (-μ))
    have hch := chain_even F 0 (fun n hn h1 _ => by simpa using hdesc n hn h1) (2 * R)
    have e1 := hest _ (two_pow_mem_units (2 * R))
    have e2 := hest 1 ⟨le_rfl, by omega⟩
    have hlen : (R : ℝ) ≤ (Nat.log b (2 ^ (2 * R)) : ℝ) := by
      exact_mod_cast len_even b hb2 hb3 R
    rw [abs_le] at e1 e2
    simp only [mul_zero, add_zero] at hch
    simp only [Nat.log_one_right, Nat.cast_zero, zero_add, mul_one] at e2
    have : -μ * R ≤ 2 * E := by nlinarith [e1.1, e1.2, e2.1, e2.2]
    rw [div_lt_iff₀ (by linarith)] at hR
    linarith

theorem conclusions (E : ℝ) (F : ℕ → ℝ)
    (hbd : ∀ n ∈ units, |F n| ≤ E) :
    (¬ ∃ δ : ℝ, 0 < δ ∧ ∀ n ∈ units, 1 < n → n % 2 = 1 → F (collatzT n) + δ ≤ F n) ∧
    (¬ ∃ δ : ℝ, 0 < δ ∧ ∀ n ∈ units, 1 < n → n % 2 = 0 → F (collatzT n) + δ ≤ F n) := by
  constructor
  · rintro ⟨δ, hδ, h⟩
    obtain ⟨m, hm⟩ := exists_nat_gt (2 * E / δ)
    have hch := chain_odd F δ h (2 * m + 3) (by omega) (by omega)
    have e1 := hbd _ (three_pow_units (2 * m + 3) (by omega))
    have e2 := hbd _ (two_pow_sub_units (2 * m + 3) (by omega))
    rw [abs_le] at e1 e2
    rw [div_lt_iff₀ hδ] at hm
    push_cast at hch
    nlinarith [e1.1, e1.2, e2.1, e2.2]
  · rintro ⟨δ, hδ, h⟩
    obtain ⟨m, hm⟩ := exists_nat_gt (2 * E / δ)
    have hch := chain_even F δ h m
    have e1 := hbd _ (two_pow_mem_units m)
    have e2 := hbd 1 ⟨le_rfl, by omega⟩
    rw [abs_le] at e1 e2
    rw [div_lt_iff₀ hδ] at hm
    nlinarith [e1.1, e1.2, e2.1, e2.2]

/-- The base-`b` value of a word, most significant letter first. -/
def codeW (b n : ℕ) (w : Fin n → ZMod b) : ℕ := ∑ j : Fin n, (w j).val * b ^ (n - 1 - j.1)

theorem code_init (b n : ℕ) (w : Fin (n + 1) → ZMod b) :
    codeW b (n + 1) w = b * codeW b n (Fin.init w) + (w (Fin.last n)).val := by
  unfold codeW
  rw [Fin.sum_univ_castSucc, Finset.mul_sum]
  congr 1
  · apply Finset.sum_congr rfl
    intro j _
    have : n + 1 - 1 - j.1 = (n - 1 - j.1) + 1 := by have := j.2; omega
    simp only [Fin.init, Fin.val_castSucc, this, pow_succ]
    ring
  · simp

theorem code_bound (b : ℕ) (hb : 2 ≤ b) : ∀ (n : ℕ) (w : Fin n → ZMod b), codeW b n w < b ^ n := by
  have : NeZero b := ⟨by omega⟩
  intro n
  induction n with
  | zero => intro w; simp [codeW]
  | succ n ih =>
    intro w
    have h1 := code_init b n w
    have h2 := ih (Fin.init w)
    have h3 : (w (Fin.last n)).val < b := ZMod.val_lt _
    rw [h1, pow_succ]
    nlinarith

theorem code_tail (b : ℕ) (n : ℕ) (w : Fin (n + 1) → ZMod b) :
    codeW b (n + 1) w = (w 0).val * b ^ n + codeW b n (fun i => w i.succ) := by
  unfold codeW
  rw [Fin.sum_univ_succ]
  congr 1
  apply Finset.sum_congr rfl
  intro j _
  simp only [Fin.val_succ]
  congr 2
  omega

theorem wordOf_code (b : ℕ) (hb : 2 ≤ b) : ∀ (n : ℕ) (d : Fin n → ZMod b),
    wordOf b n (codeW b n d) = d := by
  have : NeZero b := ⟨by omega⟩
  intro n
  induction n with
  | zero => intro d; funext j; exact j.elim0
  | succ n ih =>
    intro d
    funext j
    have hc := code_init b n d
    have hbpos : 0 < b := by omega
    have hdiv : codeW b (n + 1) d / b = codeW b n (Fin.init d) := by
      rw [hc, Nat.mul_add_div hbpos, Nat.div_eq_of_lt (ZMod.val_lt _), add_zero]
    refine Fin.lastCases ?_ (fun i => ?_) j
    · unfold wordOf
      simp only [Fin.val_last]
      simp only [show n + 1 - 1 - n = 0 by omega, pow_zero, Nat.div_one]
      rw [hc]
      push_cast
      simp
    · have := ih (Fin.init d)
      have h1 := congrFun this i
      unfold wordOf at h1 ⊢
      simp only [Fin.val_castSucc] at h1 ⊢
      have e : n + 1 - 1 - i.1 = (n - 1 - i.1) + 1 := by have := i.2; omega
      rw [e, pow_succ', ← Nat.div_div_eq_div_mul, hdiv]
      exact h1

theorem Wi_neg (b k : ℕ) (g : ℕ → ℝ) (n : ℕ) :
    Wi b k (fun c => - g c) n = - Wi b k g n := by
  unfold Wi
  simp [Finset.sum_neg_distrib]

theorem code_div (b : ℕ) (hb : 2 ≤ b) (n : ℕ) (d : Fin (n + 1) → ZMod b) :
    codeW b (n + 1) d / b = codeW b n (Fin.init d) := by
  have : NeZero b := ⟨by omega⟩
  rw [code_init b n d, Nat.mul_add_div (by omega), Nat.div_eq_of_lt (ZMod.val_lt _), add_zero]

theorem code_mod (b : ℕ) (hb : 2 ≤ b) (n : ℕ) (d : Fin (n + 1) → ZMod b) :
    codeW b (n + 1) d % b ^ n = codeW b n (fun i => d i.succ) := by
  rw [code_tail b n d, add_comm, Nat.add_mul_mod_self_right,
    Nat.mod_eq_of_lt (code_bound b hb n _)]

/-- Claim L7706. -/
theorem claim : statement := by
  intro b hb k hk phi F B hF hBd hdesc
  obtain ⟨C, hC⟩ := hBd
  obtain ⟨k', rfl⟩ : ∃ k', k = k' + 1 := ⟨k - 1, by omega⟩
  have hb2 : 2 ≤ b := by omega
  set g : ℕ → ℝ := fun c => phi (wordOf b (k' + 1) c) with hg
  have hF' : ∀ n ∈ units, F n = Wi b (k' + 1) g n + B n := by
    intro n hn
    rw [hF n hn, windowSum_eq b (k' + 1) hb2 phi n hn.1]
  set Mg : ℝ := ∑ c ∈ Finset.range (b ^ (k' + 1)), |g c| with hMg
  have hM : ∀ c, c < b ^ (k' + 1) → |g c| ≤ Mg := fun c hc =>
    Finset.single_le_sum (f := fun c => |g c|) (fun _ _ => abs_nonneg _) (Finset.mem_range.mpr hc)
  obtain ⟨μ, u, hgu⟩ : ∃ (μ : ℝ) (u : ℕ → ℝ), ∀ c, c < b ^ (k' + 1) →
      g c = μ + u (c / b) - u (c % b ^ k') := by
    rcases hb with rfl | rfl
    · obtain ⟨μ', u', h'⟩ := core 3 2 k' (by norm_num) le_rfl (by norm_num) (fun c => - g c)
        (2 * C + 9 * Mg) (by
          intro n hn
          rw [Wi_neg, Wi_neg]
          have := hK_two (k' + 1) g Mg hM F B C hF' hC hdesc n hn
          linarith)
      exact ⟨-μ', fun x => - u' x, fun c hc => by have := h' c hc; linarith⟩
    · exact core 2 3 k' le_rfl (by norm_num) (by norm_num) g (2 * C + 2 * Mg)
        (fun n hn => hK_three (k' + 1) g Mg hM F B C hF' hC hdesc n hn)
  set Mu : ℝ := ∑ x ∈ Finset.range (b ^ k'), |u x| with hMu
  have hest : ∀ n ∈ units,
      |F n - μ * ((Nat.log b n : ℝ) + 1)| ≤ (|μ| * k' + 2 * Mu) + C := by
    intro n hn
    have h1 := Wi_cobound b k' hb2 g u μ hgu n
    have h2 := hC n hn
    rw [hF' n hn]
    calc |Wi b (k' + 1) g n + B n - μ * ((Nat.log b n : ℝ) + 1)|
        = |(Wi b (k' + 1) g n - μ * ((Nat.log b n : ℝ) + 1)) + B n| := by ring_nf
      _ ≤ _ := (abs_add_le _ _).trans (add_le_add h1 h2)
  have hμ : μ = 0 := mu_zero b hb μ _ F hest hdesc
  subst hμ
  have hbd : ∀ n ∈ units, |F n| ≤ (|(0 : ℝ)| * k' + 2 * Mu) + C := by
    intro n hn
    simpa using hest n hn
  refine ⟨⟨fun w => u (codeW b k' w), fun d => ?_⟩, ⟨_, hbd⟩,
    (conclusions _ F hbd).1, (conclusions _ F hbd).2⟩
  have h1 := hgu _ (code_bound b hb2 (k' + 1) d)
  have e0 : g (codeW b (k' + 1) d) = phi d := by
    simp only [hg]
    rw [wordOf_code b hb2]
  rw [e0, code_div b hb2, code_mod b hb2] at h1
  rw [zero_add] at h1
  exact h1

end Collatz.L7706
