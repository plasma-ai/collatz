/-
Collatz/G0Cycles/L2494_BalancedClosureStabilization/Proof.lean -- proof of
claim L2494.

Wiki claim: wiki/theory/g0_cycles/L2494_balanced_closure_stabilization (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* The ceilings `T` satisfy `T_0 = 0` and `T_(i+K) = T_i + E`, so `eps` and
  `p` are `K`-periodic (`T_add`, `p_add`).
* Key identity: unrolling `p_i x_(i+1) = (Mx)_i + 3 x_i` around the cycle
  gives `(2^E - 3^K) x_i` as a positive integer combination of the
  entries of `M x` (`unroll`, `D_mul_xs`). Hence `M x >= 0` forces
  `x >= 0`, strictly so for a nonzero `M x` (`nonneg_of_mulVec`,
  `pos_of_mulVec`), `M` is invertible (`det_ne_zero'`), and every entry
  of `M^(-1) f` has denominator dividing `D` (`den_dvd`).
* Dynamics in quotient coordinates `qt g = M^(-1) g`: a legal firing
  subtracts a unit vector (`qt_step`), so the coordinate sum drops by one
  and stays nonnegative: termination, and a stable vector is reachable
  (`no_infinite`, `exists_stable`); a nonnegative vector has no legal
  step exactly when it is stable (`stable_iff`).
* Least action: a stable quotient below the start in the same coset stays
  below every reachable quotient (`least_action`); this gives the unique
  stable terminus and the greatest stable member below `M^(-1) f`
  (`stable_unique`, `quotient_greatest`).
* Eventual orbit: a stable member is at most `M^(-1) p` (`stable_le_b`),
  so for large `t` the stabilization of `2^t f` is the greatest member of
  its whole stable coset (`greatest_large`); two such stabilizations
  agree exactly when the cosets agree (`sigma_eq_iff_int`), i.e. when
  `q` divides `2^m - 1` for the odd common denominator `q`
  (`sigma_eq_iff`, `dvd_iff_orderOf`).
-/
import Collatz.G0Cycles.L2494_BalancedClosureStabilization.Statement

namespace Collatz.L2494

/-! The ceilings `T`, the exponents `eps` and the powers `p` -/

theorem T_zero (K E : ℕ) : T K E 0 = 0 := by simp [T]

theorem T_mono (K E : ℕ) {i j : ℕ} (h : i ≤ j) : T K E i ≤ T K E j := by
  unfold T
  apply Nat.ceil_mono
  gcongr

theorem T_add (K E : ℕ) (hK : 0 < K) (i : ℕ) : T K E (i + K) = T K E i + E := by
  unfold T
  have hK' : (K : ℚ) ≠ 0 := by exact_mod_cast hK.ne'
  have : ((E * (i + K) : ℕ) : ℚ) / K = ((E * i : ℕ) : ℚ) / K + (E : ℕ) := by
    push_cast
    field_simp
  rw [this, Nat.ceil_add_natCast (by positivity)]

theorem T_self (K E : ℕ) (hK : 0 < K) : T K E K = E := by
  have := T_add K E hK 0
  simpa [T_zero] using this

theorem eps_add (K E : ℕ) (hK : 0 < K) (i : ℕ) : eps K E (i + K) = eps K E i := by
  have h1 := T_add K E hK i
  have h2 := T_add K E hK (i + 1)
  unfold eps
  rw [show i + K + 1 = i + 1 + K by omega, h1, h2]
  omega

theorem p_add (K E : ℕ) (hK : 0 < K) (i : ℕ) : p K E (i + K) = p K E i := by
  simp [p, eps_add K E hK]

/-! Indices -/

/-- Cyclic index of a natural number. -/
def idx (K : ℕ) [NeZero K] (i : ℕ) : Fin K :=
  ⟨i % K, Nat.mod_lt _ (NeZero.pos K)⟩

theorem idx_val (K : ℕ) [NeZero K] (i : ℕ) : ((idx K i : Fin K) : ℕ) = i % K := rfl

theorem idx_fin (K : ℕ) [NeZero K] (j : Fin K) : idx K j = j := by
  ext
  simp [idx_val, Nat.mod_eq_of_lt j.2]

theorem idx_add (K : ℕ) [NeZero K] (i : ℕ) : idx K (i + K) = idx K i := by
  ext
  simp [idx_val]

theorem finRotate_val (K : ℕ) [NeZero K] (j : Fin K) :
    ((finRotate K j : Fin K) : ℕ) = ((j : ℕ) + 1) % K := by
  obtain ⟨n, rfl⟩ : ∃ n, K = n + 1 := ⟨K - 1, by have := NeZero.pos K; omega⟩
  rw [finRotate_apply, Fin.val_add]
  simp

theorem finRotate_idx (K : ℕ) [NeZero K] (i : ℕ) :
    finRotate K (idx K i) = idx K (i + 1) := by
  ext
  rw [finRotate_val, idx_val, idx_val]
  simp [Nat.add_mod]


theorem p_mod (K E : ℕ) (hK : 0 < K) (i : ℕ) : p K E (i % K) = p K E i := by
  have key : ∀ n, p K E (i % K + K * n) = p K E (i % K) := by
    intro n
    induction n with
    | zero => simp
    | succ n ih => rw [Nat.mul_succ, ← add_assoc, p_add K E hK, ih]
  conv_rhs => rw [← Nat.mod_add_div i K]
  exact (key (i / K)).symm

theorem T_succ_eq (K E i : ℕ) :
    T K E (i + 1) = T K E i + eps K E i := by
  have := T_mono K E (show i ≤ i + 1 by omega)
  unfold eps
  omega

/-! The key identity: the quotient of a vector through its image -/

section Key

variable {K E : ℕ} [NeZero K]

/-- Periodic extension of a vector to the natural numbers. -/
def xs (x : Fin K → ℚ) (i : ℕ) : ℚ :=
  x (idx K i)

omit [NeZero K] in
theorem mulVec_Mq (x : Fin K → ℚ) (i : Fin K) :
    (Mq K E).mulVec x i = p K E i * x (finRotate K i) - 3 * x i := by
  simp [Mq, Mint, Matrix.mulVec, dotProduct, sub_mul, Finset.sum_sub_distrib, ite_mul]

theorem gs_eq (x : Fin K → ℚ) (i : ℕ) :
    (Mq K E).mulVec x (idx K i) = p K E i * xs x (i + 1) - 3 * xs x i := by
  rw [mulVec_Mq, finRotate_idx, idx_val, p_mod K E (NeZero.pos K)]
  rfl

/-- Accumulator of the recursion `S (m + 1) = 3 S m + c m`. -/
def acc (c : ℕ → ℚ) : ℕ → ℚ
  | 0 => 0
  | m + 1 => 3 * acc c m + c m

theorem acc_nonneg (c : ℕ → ℚ) (m : ℕ) (h : ∀ k < m, 0 ≤ c k) : 0 ≤ acc c m := by
  induction m with
  | zero => simp [acc]
  | succ m ih =>
    have := ih fun k hk => h k (by omega)
    have := h m (by omega)
    simp only [acc]
    positivity

theorem acc_pos (c : ℕ → ℚ) (m : ℕ) (h : ∀ k < m, 0 ≤ c k) (h' : ∃ k < m, 0 < c k) :
    0 < acc c m := by
  induction m with
  | zero => obtain ⟨k, hk, _⟩ := h'; omega
  | succ m ih =>
    obtain ⟨k, hk, hck⟩ := h'
    have h0 := h m (by omega)
    simp only [acc]
    rcases Nat.lt_succ_iff_lt_or_eq.mp hk with hk | hk
    · have := ih (fun k hk => h k (by omega)) ⟨k, hk, hck⟩
      positivity
    · subst hk
      have := acc_nonneg c k fun k hk' => h k (by omega)
      positivity

theorem acc_int (c : ℕ → ℚ) (m : ℕ) (h : ∀ k, ∃ z : ℤ, c k = z) : ∃ z : ℤ, acc c m = z := by
  induction m with
  | zero => exact ⟨0, by simp [acc]⟩
  | succ m ih =>
    obtain ⟨z, hz⟩ := ih
    obtain ⟨w, hw⟩ := h m
    exact ⟨3 * z + w, by simp [acc, hz, hw]⟩

/-- The unrolled recursion around the cycle. -/
theorem unroll (x : Fin K → ℚ) (i m : ℕ) :
    (2 : ℚ) ^ (T K E (i + m) - T K E i) * xs x (i + m) =
      3 ^ m * xs x i + acc (fun k => (2 : ℚ) ^ (T K E (i + k) - T K E i) *
        (Mq K E).mulVec x (idx K (i + k))) m := by
  induction m with
  | zero => simp [acc]
  | succ m ih =>
    have hmono : T K E i ≤ T K E (i + m) := T_mono K E (Nat.le_add_right i m)
    have hs : T K E (i + (m + 1)) - T K E i = (T K E (i + m) - T K E i) + eps K E (i + m) := by
      rw [← add_assoc, T_succ_eq]
      omega
    have hg := gs_eq (E := E) x (i + m)
    simp only [acc]
    rw [hs, pow_add, ← add_assoc, mul_assoc]
    have hp : ((2 : ℚ) ^ eps K E (i + m)) = (p K E (i + m) : ℚ) := by simp [p]
    rw [hp, ← add_assoc] at *
    have : (p K E (i + m) : ℚ) * xs x (i + m + 1) =
        (Mq K E).mulVec x (idx K (i + m)) + 3 * xs x (i + m) := by
      rw [hg]; ring
    rw [this]
    linear_combination (3 : ℚ) * ih


theorem xs_add (x : Fin K → ℚ) (i : ℕ) : xs x (i + K) = xs x i := by
  simp [xs, idx_add]

theorem xs_fin (x : Fin K → ℚ) (i : Fin K) : xs x i = x i := by
  simp [xs, idx_fin]

theorem D_mul_xs (x : Fin K → ℚ) (i : ℕ) :
    ((2 : ℚ) ^ E - 3 ^ K) * xs x i = acc (fun k => (2 : ℚ) ^ (T K E (i + k) - T K E i) *
        (Mq K E).mulVec x (idx K (i + k))) K := by
  have h := unroll (E := E) x i K
  rw [T_add K E (NeZero.pos K), xs_add] at h
  have : T K E i + E - T K E i = E := by omega
  rw [this] at h
  linarith

theorem exists_idx (i : ℕ) (j : Fin K) : ∃ k < K, idx K (i + k) = j := by
  have hr : i % K < K := Nat.mod_lt _ (NeZero.pos K)
  have hq : K * (i / K) + i % K = i := Nat.div_add_mod i K
  have hj := j.2
  by_cases h : i % K ≤ j
  · refine ⟨j - i % K, by omega, ?_⟩
    ext
    rw [idx_val, show i + (j - i % K) = (j : ℕ) + K * (i / K) by omega]
    simp [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hj]
  · refine ⟨j + K - i % K, by omega, ?_⟩
    ext
    rw [idx_val, show i + (j + K - i % K) = (j : ℕ) + K * (i / K + 1) by
      rw [Nat.mul_add]; omega]
    simp [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hj]

theorem nonneg_of_mulVec (hD : 3 ^ K < 2 ^ E) (x : Fin K → ℚ)
    (h : ∀ i, 0 ≤ (Mq K E).mulVec x i) (i : Fin K) : 0 ≤ x i := by
  have hD' : (0 : ℚ) < 2 ^ E - 3 ^ K := by
    have : ((3 ^ K : ℕ) : ℚ) < ((2 ^ E : ℕ) : ℚ) := by exact_mod_cast hD
    push_cast at this
    linarith
  have key := D_mul_xs (E := E) x i
  have hacc : 0 ≤ acc (fun k => (2 : ℚ) ^ (T K E (i + k) - T K E i) *
        (Mq K E).mulVec x (idx K (i + k))) K :=
    acc_nonneg _ _ fun k _ => mul_nonneg (by positivity) (h _)
  rw [← key, xs_fin] at hacc
  exact nonneg_of_mul_nonneg_right hacc hD'

theorem pos_of_mulVec (hD : 3 ^ K < 2 ^ E) (x : Fin K → ℚ)
    (h : ∀ i, 0 ≤ (Mq K E).mulVec x i) (h' : ∃ j, 0 < (Mq K E).mulVec x j) (i : Fin K) :
    0 < x i := by
  have hD' : (0 : ℚ) < 2 ^ E - 3 ^ K := by
    have : ((3 ^ K : ℕ) : ℚ) < ((2 ^ E : ℕ) : ℚ) := by exact_mod_cast hD
    push_cast at this
    linarith
  have key := D_mul_xs (E := E) x i
  obtain ⟨j, hj⟩ := h'
  obtain ⟨k, hk, hkj⟩ := exists_idx (K := K) i j
  have hacc : 0 < acc (fun k => (2 : ℚ) ^ (T K E (i + k) - T K E i) *
        (Mq K E).mulVec x (idx K (i + k))) K :=
    acc_pos _ _ (fun k _ => mul_nonneg (by positivity) (h _))
      ⟨k, hk, by simp only [hkj]; positivity⟩
  rw [← key, xs_fin] at hacc
  exact (pos_iff_pos_of_mul_pos hacc).mp hD'


theorem mulVec_eq_zero (hD : 3 ^ K < 2 ^ E) (x : Fin K → ℚ)
    (h : (Mq K E).mulVec x = 0) : x = 0 := by
  funext i
  have h1 := nonneg_of_mulVec hD x (fun i => by simp [h]) i
  have h2 := nonneg_of_mulVec hD (-x) (fun i => by simp [Matrix.mulVec_neg, h]) i
  simp only [Pi.neg_apply] at h2
  simp only [Pi.zero_apply]
  linarith

theorem det_ne_zero' (hD : 3 ^ K < 2 ^ E) : (Mq K E).det ≠ 0 := by
  intro h
  obtain ⟨v, hv, hMv⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr h
  exact hv (mulVec_eq_zero hD v hMv)

theorem mulVec_inv_mulVec (hD : 3 ^ K < 2 ^ E) (v : Fin K → ℚ) :
    (Mq K E).mulVec ((Mq K E)⁻¹.mulVec v) = v := by
  rw [Matrix.mulVec_mulVec,
    Matrix.mul_nonsing_inv _ (isUnit_iff_ne_zero.mpr (det_ne_zero' hD)), Matrix.one_mulVec]

theorem inv_mulVec_mulVec (hD : 3 ^ K < 2 ^ E) (v : Fin K → ℚ) :
    (Mq K E)⁻¹.mulVec ((Mq K E).mulVec v) = v := by
  rw [Matrix.mulVec_mulVec,
    Matrix.nonsing_inv_mul _ (isUnit_iff_ne_zero.mpr (det_ne_zero' hD)), Matrix.one_mulVec]

end Key

/-! The dynamics in quotient coordinates -/

section Dyn

variable {K E : ℕ} [NeZero K]

/-- The quotient `M^(-1) g` of an integer vector. -/
noncomputable def qt (K E : ℕ) (g : Fin K → ℤ) : Fin K → ℚ :=
  (Mq K E)⁻¹.mulVec fun i => (g i : ℚ)

theorem rot_ne (hK : 2 ≤ K) (i : Fin K) : finRotate K i ≠ i := by
  intro h
  have h1 := congrArg Fin.val h
  rw [finRotate_val] at h1
  have h2 := i.2
  by_cases h3 : (i : ℕ) + 1 < K
  · rw [Nat.mod_eq_of_lt h3] at h1
    omega
  · have h4 : (i : ℕ) + 1 = K := by omega
    rw [h4, Nat.mod_self] at h1
    omega

theorem Mint_col (hK : 2 ≤ K) (i k : Fin K) :
    Mint K E k (finRotate K i) =
      if k = i then (p K E i : ℤ) else if k = finRotate K i then -3 else 0 := by
  have hr := rot_ne hK i
  have e : ∀ a b : Fin K, finRotate K a = finRotate K b ↔ a = b :=
    fun a b => (finRotate K).injective.eq_iff
  unfold Mint
  rw [Matrix.of_apply]
  by_cases h1 : k = i
  · subst h1
    simp only [hr, ↓reduceIte]
    simp
  · by_cases h2 : k = finRotate K i
    · subst h2
      have h3 : ¬ finRotate K i = finRotate K (finRotate K i) :=
        fun h => hr ((e _ _).mp h).symm
      simp only [hr, h3, ↓reduceIte]
      simp
    · have h3 : ¬ finRotate K i = finRotate K k := fun h => h1 ((e _ _).mp h).symm
      have h4 : ¬ finRotate K i = k := fun h => h2 h.symm
      simp only [h1, h2, h3, h4, ↓reduceIte]
      simp

theorem step_decomp (hK : 2 ≤ K) {g g' : Fin K → ℤ} (h : Step K E g g') :
    ∃ i : Fin K, (p K E i : ℤ) ≤ g i ∧ g' = g - fun k => Mint K E k (finRotate K i) := by
  obtain ⟨hg', j, rfl⟩ := h
  obtain ⟨i, rfl⟩ := (finRotate K).surjective j
  refine ⟨i, ?_, rfl⟩
  have := hg' i
  simp only [Pi.sub_apply, Mint_col hK, ↓reduceIte] at this
  linarith

theorem step_of (hK : 2 ≤ K) {g : Fin K → ℤ} (hg : ∀ i, 0 ≤ g i) (i : Fin K)
    (h : (p K E i : ℤ) ≤ g i) :
    Step K E g (g - fun k => Mint K E k (finRotate K i)) := by
  refine ⟨fun k => ?_, finRotate K i, rfl⟩
  simp only [Pi.sub_apply, Mint_col hK]
  by_cases h1 : k = i
  · subst h1
    simp only [↓reduceIte]
    linarith
  · by_cases h2 : k = finRotate K i
    · subst h2
      simp only [rot_ne hK i, ↓reduceIte]
      have := hg (finRotate K i)
      linarith
    · simp only [h1, h2, ↓reduceIte]
      simpa using hg k

omit [NeZero K] in
theorem cast_col (i : Fin K) :
    (fun k => ((Mint K E k (finRotate K i) : ℤ) : ℚ)) =
      (Mq K E).mulVec (Pi.single (finRotate K i) 1) := by
  funext k
  simp [Mq]

theorem qt_step (hD : 3 ^ K < 2 ^ E) (g : Fin K → ℤ) (i : Fin K) :
    qt K E (g - fun k => Mint K E k (finRotate K i)) =
      qt K E g - Pi.single (finRotate K i) 1 := by
  unfold qt
  have : (fun k => (((g - fun k => Mint K E k (finRotate K i)) k : ℤ) : ℚ)) =
      (fun k => (g k : ℚ)) - (Mq K E).mulVec (Pi.single (finRotate K i) 1) := by
    rw [← cast_col i]
    funext k
    simp
  rw [this, Matrix.mulVec_sub, inv_mulVec_mulVec hD]

theorem mulVec_qt (hD : 3 ^ K < 2 ^ E) (g : Fin K → ℤ) :
    (Mq K E).mulVec (qt K E g) = fun i => (g i : ℚ) :=
  mulVec_inv_mulVec hD _

theorem qt_nonneg (hD : 3 ^ K < 2 ^ E) {g : Fin K → ℤ} (hg : ∀ i, 0 ≤ g i) (i : Fin K) :
    0 ≤ qt K E g i :=
  nonneg_of_mulVec hD _ (fun j => by rw [mulVec_qt hD]; show (0 : ℚ) ≤ (g j : ℚ); exact_mod_cast hg j) i

theorem qt_pos (hD : 3 ^ K < 2 ^ E) {g : Fin K → ℤ} (hg : IsForcing g) (i : Fin K) :
    0 < qt K E g i := by
  refine pos_of_mulVec hD _ (fun j => by rw [mulVec_qt hD]; show (0 : ℚ) ≤ (g j : ℚ); exact_mod_cast hg.1 j) ?_ i
  by_contra hcon
  push Not at hcon
  apply hg.2
  funext j
  have h1 := hcon j
  rw [mulVec_qt hD] at h1
  have h2 := hg.1 j
  have : (g j : ℚ) ≤ 0 := h1
  have : g j ≤ 0 := by exact_mod_cast this
  simp only [Pi.zero_apply]
  omega


theorem stable_iff (hK : 2 ≤ K) {g : Fin K → ℤ} (hg : ∀ i, 0 ≤ g i) :
    (¬ ∃ g', Step K E g g') ↔ Stable K E g := by
  constructor
  · intro h i
    refine ⟨hg i, ?_⟩
    by_contra hc
    push Not at hc
    exact h ⟨_, step_of hK hg i hc⟩
  · rintro hs ⟨g', hstep⟩
    obtain ⟨i, hi, _⟩ := step_decomp hK hstep
    have := (hs i).2
    omega

/-- The potential: the coordinate sum of the quotient. -/
noncomputable def Phi (K E : ℕ) (g : Fin K → ℤ) : ℚ :=
  ∑ i, qt K E g i

theorem phi_step (hD : 3 ^ K < 2 ^ E) (hK : 2 ≤ K) {g g' : Fin K → ℤ}
    (h : Step K E g g') : Phi K E g' = Phi K E g - 1 := by
  obtain ⟨i, _, rfl⟩ := step_decomp hK h
  unfold Phi
  rw [qt_step hD]
  simp [Finset.sum_sub_distrib, Pi.single_apply]

theorem phi_nonneg (hD : 3 ^ K < 2 ^ E) {g : Fin K → ℤ} (hg : ∀ i, 0 ≤ g i) :
    0 ≤ Phi K E g :=
  Finset.sum_nonneg fun i _ => qt_nonneg hD hg i

theorem no_infinite (hD : 3 ^ K < 2 ^ E) (hK : 2 ≤ K) {f : Fin K → ℤ} (hf : IsForcing f) :
    ¬ ∃ s : ℕ → Fin K → ℤ, s 0 = f ∧ ∀ n, Step K E (s n) (s (n + 1)) := by
  rintro ⟨s, h0, hs⟩
  have h1 : ∀ n, Phi K E (s n) = Phi K E f - n := by
    intro n
    induction n with
    | zero => simp [h0]
    | succ n ih => rw [phi_step hD hK (hs n), ih]; push_cast; ring
  have h2 : ∀ n, ∀ i, 0 ≤ s n i := by
    intro n
    cases n with
    | zero => rw [h0]; exact hf.1
    | succ n => exact (hs n).1
  obtain ⟨n, hn⟩ := exists_nat_gt (Phi K E f)
  have := phi_nonneg hD (h2 n)
  rw [h1 n] at this
  linarith

theorem exists_stable (hD : 3 ^ K < 2 ^ E) (hK : 2 ≤ K) :
    ∀ g : Fin K → ℤ, (∀ i, 0 ≤ g i) → ∃ s, Stable K E s ∧ Reaches K E g s := by
  have key : ∀ n : ℕ, ∀ g : Fin K → ℤ, (∀ i, 0 ≤ g i) → Phi K E g < n →
      ∃ s, Stable K E s ∧ Reaches K E g s := by
    intro n
    induction n with
    | zero =>
      intro g hg h
      have := phi_nonneg hD hg
      push_cast at h
      linarith
    | succ n ih =>
      intro g hg h
      by_cases hs : Stable K E g
      · exact ⟨g, hs, Relation.ReflTransGen.refl⟩
      · have : ∃ g', Step K E g g' := by
          by_contra hc
          exact hs ((stable_iff hK hg).mp hc)
        obtain ⟨g', hst⟩ := this
        have h3 := phi_step hD hK hst
        obtain ⟨s, hs1, hs2⟩ := ih g' hst.1 (by push_cast at h; linarith)
        exact ⟨s, hs1, Relation.ReflTransGen.head hst hs2⟩
  intro g hg
  obtain ⟨n, hn⟩ := exists_nat_gt (Phi K E g)
  exact key n g hg hn

theorem reach_qt (hD : 3 ^ K < 2 ^ E) (hK : 2 ≤ K) {g g' : Fin K → ℤ}
    (h : Reaches K E g g') : ∀ i, ∃ k : ℕ, qt K E g' i = qt K E g i - k := by
  induction h with
  | refl => exact fun i => ⟨0, by simp⟩
  | @tail b c hab hbc ih =>
    obtain ⟨i0, _, rfl⟩ := step_decomp hK hbc
    intro i
    obtain ⟨k, hk⟩ := ih i
    rw [qt_step hD]
    by_cases hi : i = finRotate K i0
    · subst hi
      rw [Pi.sub_apply, Pi.single_eq_same]
      exact ⟨k + 1, by rw [hk]; push_cast; ring⟩
    · rw [Pi.sub_apply, Pi.single_eq_of_ne hi, sub_zero]
      exact ⟨k, hk⟩

theorem least_action (hD : 3 ^ K < 2 ^ E) (hK : 2 ≤ K) {g g' : Fin K → ℤ}
    (hr : Reaches K E g g') (v : Fin K → ℚ)
    (hv : ∀ i, 0 ≤ (Mq K E).mulVec v i ∧ (Mq K E).mulVec v i < p K E i) :
    (∀ i, ∃ k : ℤ, v i - qt K E g i = k) → (∀ i, v i ≤ qt K E g i) →
    (∀ i, ∃ k : ℤ, v i - qt K E g' i = k) ∧ (∀ i, v i ≤ qt K E g' i) := by
  induction hr with
  | refl => exact fun h1 h2 => ⟨h1, h2⟩
  | @tail b c hab hbc ih =>
    intro h1 h2
    obtain ⟨ih1, ih2⟩ := ih h1 h2
    obtain ⟨i0, hp, rfl⟩ := step_decomp hK hbc
    rw [qt_step hD]
    have hz : v (finRotate K i0) ≤ qt K E b (finRotate K i0) - 1 := by
      obtain ⟨k, hk⟩ := ih1 (finRotate K i0)
      have hle := ih2 (finRotate K i0)
      by_contra hcon
      push Not at hcon
      have hk0 : k = 0 := by
        have h3 : (-1 : ℚ) < k := by linarith
        have h4 : (k : ℚ) ≤ 0 := by linarith
        have h5 : -1 < k := by exact_mod_cast h3
        have h6 : k ≤ 0 := by exact_mod_cast h4
        omega
      have heq : v (finRotate K i0) = qt K E b (finRotate K i0) := by
        rw [hk0] at hk
        push_cast at hk
        linarith
      have hvv := (hv i0).2
      have e1 := mulVec_Mq (E := E) v i0
      have e2 := congrFun (mulVec_qt hD b) i0
      rw [mulVec_Mq] at e2
      have hpb : (p K E i0 : ℚ) ≤ b i0 := by exact_mod_cast hp
      have hp0 : (0 : ℚ) < p K E i0 := by simp [p]
      have h7 := ih2 i0
      rw [heq] at e1
      linarith
    refine ⟨fun i => ?_, fun i => ?_⟩
    · by_cases hi : i = finRotate K i0
      · subst hi
        obtain ⟨k, hk⟩ := ih1 (finRotate K i0)
        rw [Pi.sub_apply, Pi.single_eq_same]
        exact ⟨k + 1, by push_cast; linarith⟩
      · obtain ⟨k, hk⟩ := ih1 i
        rw [Pi.sub_apply, Pi.single_eq_of_ne hi, sub_zero]
        exact ⟨k, hk⟩
    · by_cases hi : i = finRotate K i0
      · subst hi
        rw [Pi.sub_apply, Pi.single_eq_same]
        exact hz
      · rw [Pi.sub_apply, Pi.single_eq_of_ne hi, sub_zero]
        exact ih2 i

theorem stable_cast (hD : 3 ^ K < 2 ^ E) {s : Fin K → ℤ} (hs : Stable K E s) :
    ∀ i, 0 ≤ (Mq K E).mulVec (qt K E s) i ∧ (Mq K E).mulVec (qt K E s) i < p K E i := by
  intro i
  rw [mulVec_qt hD]
  show 0 ≤ (s i : ℚ) ∧ (s i : ℚ) < p K E i
  exact ⟨by exact_mod_cast (hs i).1, by exact_mod_cast (hs i).2⟩

theorem qt_inj (hD : 3 ^ K < 2 ^ E) {s s' : Fin K → ℤ} (h : qt K E s = qt K E s') :
    s = s' := by
  funext i
  have h1 := congrFun (mulVec_qt hD s) i
  have h2 := congrFun (mulVec_qt hD s') i
  rw [h] at h1
  have : (s i : ℚ) = (s' i : ℚ) := by rw [← h1, h2]
  exact_mod_cast this

theorem reach_int (hD : 3 ^ K < 2 ^ E) (hK : 2 ≤ K) {g s : Fin K → ℤ}
    (hr : Reaches K E g s) : ∀ i, ∃ k : ℤ, qt K E s i - qt K E g i = k := by
  intro i
  obtain ⟨k, hk⟩ := reach_qt hD hK hr i
  exact ⟨-k, by push_cast; linarith⟩

theorem stable_unique (hD : 3 ^ K < 2 ^ E) (hK : 2 ≤ K) {g s s' : Fin K → ℤ}
    (hs : Stable K E s) (hr : Reaches K E g s) (hs' : Stable K E s')
    (hr' : Reaches K E g s') : s = s' := by
  have key : ∀ {a b : Fin K → ℤ}, Stable K E a → Reaches K E g a → Reaches K E g b →
      ∀ i, qt K E a i ≤ qt K E b i := by
    intro a b ha hra hrb
    refine fun i => (least_action hD hK hrb (qt K E a) (stable_cast hD ha) ?_ ?_).2 i
    · intro i
      obtain ⟨k, hk⟩ := reach_int hD hK hra i
      exact ⟨k, hk⟩
    · intro i
      obtain ⟨k, hk⟩ := reach_qt hD hK hra i
      have : (0 : ℚ) ≤ k := Nat.cast_nonneg k
      linarith
  exact qt_inj hD (funext fun i => le_antisymm (key hs hr hr' i) (key hs' hr' hr i))

theorem exists_unique_stable (hD : 3 ^ K < 2 ^ E) (hK : 2 ≤ K) {f : Fin K → ℤ}
    (hf : IsForcing f) : ∃! s, Stable K E s ∧ Reaches K E f s := by
  obtain ⟨s, hs1, hs2⟩ := exists_stable hD hK f hf.1
  exact ⟨s, ⟨hs1, hs2⟩, fun s' hs' => (stable_unique hD hK hs'.1 hs'.2 hs1 hs2)⟩

theorem quotient_greatest (hD : 3 ^ K < 2 ^ E) (hK : 2 ≤ K)
    {σ : (Fin K → ℤ) → (Fin K → ℤ)} (hσ : IsStabilization K E σ)
    {f : Fin K → ℤ} (hf : IsForcing f) :
    IsGreatest {x ∈ stableCoset K E (qt K E f) | ∀ i, x i ≤ qt K E f i} (qt K E (σ f)) := by
  obtain ⟨hs, hr⟩ := hσ f hf
  refine ⟨⟨⟨fun i => ?_, stable_cast hD hs⟩, fun i => ?_⟩, ?_⟩
  · obtain ⟨k, hk⟩ := reach_int hD hK hr i
    exact ⟨k, hk⟩
  · obtain ⟨k, hk⟩ := reach_qt hD hK hr i
    have : (0 : ℚ) ≤ k := Nat.cast_nonneg k
    linarith
  · rintro v ⟨⟨hint, hv⟩, hle⟩
    exact fun i => (least_action hD hK hr v hv hint hle).2 i

end Dyn

/-! The eventual orbit -/

section Eventual

variable {K E : ℕ} [NeZero K]

omit [NeZero K] in
theorem qt_smul (n : ℕ) (f : Fin K → ℤ) :
    qt K E (n • f) = fun i => (n : ℚ) * qt K E f i := by
  unfold qt
  have h : (fun i => (((n • f) i : ℤ) : ℚ)) = (n : ℚ) • fun i => (f i : ℚ) := by
    funext i
    simp
  rw [h, Matrix.mulVec_smul]
  funext i
  simp

omit [NeZero K] in
theorem forcing_smul {f : Fin K → ℤ} (hf : IsForcing f) (n : ℕ) (hn : 0 < n) :
    IsForcing (n • f) := by
  refine ⟨fun i => ?_, fun h => hf.2 ?_⟩
  · simp only [Pi.smul_apply, nsmul_eq_mul]
    exact mul_nonneg (by positivity) (hf.1 i)
  · funext i
    have := congrFun h i
    simp only [Pi.smul_apply, nsmul_eq_mul, Pi.zero_apply] at this
    simp only [Pi.zero_apply]
    rcases mul_eq_zero.mp this with h | h
    · omega
    · exact h

theorem stable_le_b (hD : 3 ^ K < 2 ^ E) {v : Fin K → ℚ}
    (hv : ∀ i, (Mq K E).mulVec v i < p K E i) (i : Fin K) :
    v i ≤ qt K E (fun j => (p K E j : ℤ)) i := by
  have := nonneg_of_mulVec hD (qt K E (fun j => (p K E j : ℤ)) - v) (fun j => by
    rw [Matrix.mulVec_sub, Pi.sub_apply, mulVec_qt hD]
    have := hv j
    simp only [sub_nonneg]
    exact this.le) i
  simp only [Pi.sub_apply, sub_nonneg] at this
  exact this

theorem exists_large (hD : 3 ^ K < 2 ^ E) {f : Fin K → ℤ} (hf : IsForcing f) :
    ∃ t1 : ℕ, ∀ t, t1 ≤ t → ∀ i,
      qt K E (fun j => (p K E j : ℤ)) i ≤ (2 : ℚ) ^ t * qt K E f i := by
  have h : ∀ i, ∃ n : ℕ, qt K E (fun j => (p K E j : ℤ)) i / qt K E f i < 2 ^ n :=
    fun i => pow_unbounded_of_one_lt _ one_lt_two
  choose n hn using h
  refine ⟨Finset.univ.sup n, fun t ht i => ?_⟩
  have h1 := hn i
  have h2 : (2 : ℚ) ^ n i ≤ 2 ^ t :=
    pow_le_pow_right₀ (by norm_num) (le_trans (Finset.le_sup (Finset.mem_univ i)) ht)
  have h3 := qt_pos hD hf i
  rw [div_lt_iff₀ h3] at h1
  nlinarith

theorem greatest_large (hD : 3 ^ K < 2 ^ E) (hK : 2 ≤ K)
    {σ : (Fin K → ℤ) → (Fin K → ℤ)} (hσ : IsStabilization K E σ)
    {f : Fin K → ℤ} (hf : IsForcing f) (t : ℕ)
    (ht : ∀ i, qt K E (fun j => (p K E j : ℤ)) i ≤ (2 : ℚ) ^ t * qt K E f i) :
    IsGreatest (stableCoset K E (fun i => (2 : ℚ) ^ t * qt K E f i))
      (qt K E (σ ((2 ^ t) • f))) := by
  have hF := forcing_smul hf (2 ^ t) (by positivity)
  have hq : qt K E ((2 ^ t) • f) = fun i => (2 : ℚ) ^ t * qt K E f i := by
    rw [qt_smul]
    funext i
    simp
  have h := quotient_greatest hD hK hσ hF
  rw [hq] at h
  refine ⟨h.1.1, fun x hx => h.2 ⟨hx, fun i => ?_⟩⟩
  exact le_trans (stable_le_b hD (fun j => (hx.2 j).2) i) (ht i)

theorem sigma_eq_iff_int (hD : 3 ^ K < 2 ^ E) (hK : 2 ≤ K)
    {σ : (Fin K → ℤ) → (Fin K → ℤ)} (hσ : IsStabilization K E σ)
    {f : Fin K → ℤ} (hf : IsForcing f) (t m : ℕ)
    (ht1 : ∀ i, qt K E (fun j => (p K E j : ℤ)) i ≤ (2 : ℚ) ^ t * qt K E f i)
    (ht2 : ∀ i, qt K E (fun j => (p K E j : ℤ)) i ≤ (2 : ℚ) ^ (t + m) * qt K E f i) :
    σ ((2 ^ (t + m)) • f) = σ ((2 ^ t) • f) ↔
      ∀ i, ∃ k : ℤ, (2 : ℚ) ^ t * (2 ^ m - 1) * qt K E f i = k := by
  have g1 := greatest_large hD hK hσ hf (t + m) ht2
  have g2 := greatest_large hD hK hσ hf t ht1
  constructor
  · intro h i
    rw [h] at g1
    obtain ⟨k1, hk1⟩ := g1.1.1 i
    obtain ⟨k2, hk2⟩ := g2.1.1 i
    refine ⟨k2 - k1, ?_⟩
    push_cast
    rw [pow_add] at hk1
    linear_combination hk2 - hk1
  · intro H
    have hset : stableCoset K E (fun i => (2 : ℚ) ^ (t + m) * qt K E f i) =
        stableCoset K E (fun i => (2 : ℚ) ^ t * qt K E f i) := by
      ext x
      constructor
      · rintro ⟨h1, h2⟩
        refine ⟨fun i => ?_, h2⟩
        obtain ⟨k1, hk1⟩ := h1 i
        obtain ⟨k2, hk2⟩ := H i
        refine ⟨k1 + k2, ?_⟩
        push_cast
        rw [pow_add] at hk1
        linear_combination hk1 + hk2
      · rintro ⟨h1, h2⟩
        refine ⟨fun i => ?_, h2⟩
        obtain ⟨k1, hk1⟩ := h1 i
        obtain ⟨k2, hk2⟩ := H i
        refine ⟨k1 - k2, ?_⟩
        push_cast
        rw [pow_add]
        linear_combination hk1 - hk2
    rw [hset] at g1
    exact qt_inj hD (g1.unique g2)


theorem int_iff_den (c : ℕ) (r : ℚ) : (∃ k : ℤ, (c : ℚ) * r = k) ↔ r.den ∣ c := by
  constructor
  · rintro ⟨k, hk⟩
    have hd : (r.den : ℚ) ≠ 0 := by exact_mod_cast r.den_nz
    have h1 : (c : ℤ) * r.num = r.den * k := by
      rw [← Rat.num_div_den r] at hk
      field_simp at hk
      exact_mod_cast hk
    have h2 : (r.den : ℤ) ∣ (c : ℤ) * r.num := ⟨k, h1⟩
    have h3 := Int.natAbs_dvd_natAbs.mpr h2
    rw [Int.natAbs_mul, Int.natAbs_natCast, Int.natAbs_natCast] at h3
    exact Nat.Coprime.dvd_of_dvd_mul_right r.reduced.symm h3
  · rintro ⟨d, hd⟩
    refine ⟨d * r.num, ?_⟩
    have := Rat.mul_den_eq_num r
    rw [hd]
    push_cast
    linear_combination (d : ℚ) * this

theorem den_dvd (hD : 3 ^ K < 2 ^ E) (f : Fin K → ℤ) (i : Fin K) :
    (qt K E f i).den ∣ 2 ^ E - 3 ^ K := by
  have key := D_mul_xs (E := E) (qt K E f) i
  rw [xs_fin] at key
  obtain ⟨z, hz⟩ := acc_int (fun k => (2 : ℚ) ^ (T K E (i + k) - T K E i) *
      (Mq K E).mulVec (qt K E f) (idx K (i + k))) K (fun k => by
    rw [mulVec_qt hD]
    exact ⟨2 ^ (T K E (i + k) - T K E i) * f (idx K (i + k)), by push_cast; rfl⟩)
  rw [hz] at key
  refine (int_iff_den _ _).mp ⟨z, ?_⟩
  rw [Nat.cast_sub hD.le]
  push_cast
  exact key

theorem commonDenom_odd (hD : 3 ^ K < 2 ^ E) (f : Fin K → ℤ) :
    Nat.Coprime (commonDenom (qt K E f)) 2 := by
  have h1 : commonDenom (qt K E f) ∣ 2 ^ E - 3 ^ K :=
    Finset.lcm_dvd_iff.mpr fun i _ => den_dvd hD f i
  have hE : 1 ≤ E := by
    by_contra hE
    have : E = 0 := by omega
    subst this
    have := Nat.one_le_pow K 3 (by norm_num)
    simp at hD
  have h2 : (2 ^ E - 3 ^ K) % 2 = 1 := by
    obtain ⟨E', rfl⟩ : ∃ E', E = E' + 1 := ⟨E - 1, by omega⟩
    have h3 : 3 ^ K % 2 = 1 := by
      rw [Nat.pow_mod]
      simp
    rw [pow_succ] at hD ⊢
    omega
  have h4 : Odd (2 ^ E - 3 ^ K) := Nat.odd_iff.mpr h2
  exact (Odd.of_dvd_nat h4 h1).coprime_two_right

theorem dvd_iff_orderOf (q m : ℕ) : q ∣ 2 ^ m - 1 ↔ orderOf (2 : ZMod q) ∣ m := by
  rw [orderOf_dvd_iff_pow_eq_one, ← ZMod.natCast_eq_zero_iff, Nat.cast_sub Nat.one_le_two_pow,
    sub_eq_zero]
  push_cast
  rfl

theorem sigma_eq_iff (hD : 3 ^ K < 2 ^ E) (hK : 2 ≤ K)
    {σ : (Fin K → ℤ) → (Fin K → ℤ)} (hσ : IsStabilization K E σ)
    {f : Fin K → ℤ} (hf : IsForcing f) (t m : ℕ)
    (ht1 : ∀ i, qt K E (fun j => (p K E j : ℤ)) i ≤ (2 : ℚ) ^ t * qt K E f i)
    (ht2 : ∀ i, qt K E (fun j => (p K E j : ℤ)) i ≤ (2 : ℚ) ^ (t + m) * qt K E f i) :
    σ ((2 ^ (t + m)) • f) = σ ((2 ^ t) • f) ↔ commonDenom (qt K E f) ∣ 2 ^ m - 1 := by
  rw [sigma_eq_iff_int hD hK hσ hf t m ht1 ht2]
  have hc : ((2 ^ t * (2 ^ m - 1) : ℕ) : ℚ) = (2 : ℚ) ^ t * (2 ^ m - 1) := by
    rw [Nat.cast_mul, Nat.cast_pow, Nat.cast_sub Nat.one_le_two_pow]
    push_cast
    rfl
  have h1 : (∀ i, ∃ k : ℤ, (2 : ℚ) ^ t * (2 ^ m - 1) * qt K E f i = k) ↔
      commonDenom (qt K E f) ∣ 2 ^ t * (2 ^ m - 1) := by
    unfold commonDenom
    rw [Finset.lcm_dvd_iff]
    simp only [Finset.mem_univ, true_implies]
    refine forall_congr' fun i => ?_
    rw [← int_iff_den, hc]
  rw [h1]
  constructor
  · exact fun h => Nat.Coprime.dvd_of_dvd_mul_left
      ((commonDenom_odd hD f).pow_right t) h
  · exact fun h => Dvd.dvd.mul_left h _

end Eventual

theorem claim : statement := by
  intro K E hK hE hD
  have hD' : 3 ^ K < 2 ^ E := by
    have : (3 : ℤ) ^ K < 2 ^ E := by linarith
    exact_mod_cast this
  have : NeZero K := ⟨by omega⟩
  refine ⟨det_ne_zero' hD', fun g hg => stable_iff hK hg,
    fun f hf => ⟨no_infinite hD' hK hf, exists_unique_stable hD' hK hf⟩,
    fun σ hσ f hf => ?_⟩
  obtain ⟨t1, ht⟩ := exists_large hD' hf
  refine ⟨quotient_greatest hD' hK hσ hf, ⟨t1, fun t htt m => ?_⟩, fun hq => ⟨t1, fun t htt => ?_⟩⟩
  · exact (dvd_iff_orderOf _ _).symm.trans
      (sigma_eq_iff hD' hK hσ hf t m (ht t htt) (ht (t + m) (le_trans htt (Nat.le_add_right t m)))).symm
  · refine (sigma_eq_iff hD' hK hσ hf t 1 (ht t htt) (ht (t + 1) (le_trans htt (Nat.le_add_right t 1)))).mpr ?_
    have hq' : commonDenom (qt K E f) = 1 := hq
    rw [hq']
    exact one_dvd _

end Collatz.L2494
