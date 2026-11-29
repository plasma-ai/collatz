/-
Collatz/G1Tower/L11697_TernaryGuardedSourceCoset/Proof.lean -- proof of claim
L11697.

Wiki claim: wiki/theory/g1_tower/L11697_ternary_guarded_source_coset (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Unit-head coset (`exists_head`): the rows `m < k <= m + n` of the lattice
  conditions are integer linear forms. Writing `a_j = 2^(mu j) a'_j` and
  scaling row `s` by `2^(rho s)` turns them into the matrix `Nmat = 2^eps 3^kap`
  (`Icoef_mul`, `gcoef_row`, `Dv_row`). The strict convexity of `c`
  (`gz_up`, `gz_down`, `gz_pred`, `gz_diff`) makes `eps` vanish exactly on the
  diagonal and the superdiagonal (`eps_zero`, `eps_pos`); hence `Nmat` is
  upper triangular with unit diagonal modulo 2, so its determinant is odd and
  the system is solvable modulo `2^E` with head one (`exists_solution`). The
  rows `k > m + n` need no condition (`tail_big`).
* Ternary contact: `ell` is the integer functional `a -> sum_j a_j Ucol_j`
  (`ell_eq`, `gcoef_range_n`); a maximizing index `j >= 1` of `H` gives a
  column prime to 3 (`exists_unit_index`, `Ucol_unit`), and adding a multiple
  of `2^E e_j` solves the congruence modulo `3^G` by CRT without leaving
  `Lambda` (`exists_Xi`, `Dv_gcoef_of_dvd`). `G > 0` is `Gex_pos`.
* Full primitive division (`Result_of_Xi`): `Araw` is an explicit integer
  combination, divisible by `3^G` and odd (`Araw_cast`, `Araw_dvd`,
  `Araw_odd`); with `3^(G-1) || Braw` the gcd carries exactly `3^(G-1)`, so
  `3 | A`, `3 does not divide B`, `A u + B != 0` and the size bound follows
  (`bound_cancel`, with `abs_eval_Q`, `abs_eval_P` of L11696). The 2-adic
  bound `v2(A u_0 + B) >= E` is L11696's `theta_dv` at `T = 0` (`good_of_Xi`)
  divided by the odd `g`, and the logarithmic form follows from the size bound.
-/
import Collatz.G1Tower.L11697_TernaryGuardedSourceCoset.Statement
import Collatz.G1Tower.L11696_ModularSourceImage.Proof

open Collatz.L11696 Polynomial

namespace Collatz.L11697

/-! ### Convexity of `c` around `m` -/

/-- `gz m t = c_t - (m - 1 + ⌊√m⌋) t`. -/
def gz (m t : ℕ) : ℤ := (cexp t : ℤ) - ((m : ℤ) - 1 + Nat.sqrt m) * t

theorem gz_up (m i : ℕ) : gz m m + i ≤ gz m (m + i) := by
  induction i with
  | zero => simp
  | succ i ih =>
    have h1 := cexp_succ (m + i)
    have h2 : Nat.sqrt m ≤ Nat.sqrt (m + i + 1) := Nat.sqrt_le_sqrt (by omega)
    have e : m + (i + 1) = m + i + 1 := by omega
    rw [e]
    unfold gz at *
    have h1' : (cexp (m + i + 1) : ℤ) = cexp (m + i) + (m + i) + Nat.sqrt (m + i + 1) := by
      exact_mod_cast h1
    have h2' : (Nat.sqrt m : ℤ) ≤ Nat.sqrt (m + i + 1) := by exact_mod_cast h2
    push_cast at ih ⊢
    rw [h1']
    nlinarith

theorem gz_pred {m : ℕ} (hm : 1 ≤ m) : gz m (m - 1) = gz m m := by
  obtain ⟨p, rfl⟩ : ∃ p, m = p + 1 := ⟨m - 1, by omega⟩
  have h1 := cexp_succ p
  unfold gz
  simp only [Nat.add_sub_cancel]
  have h1' : (cexp (p + 1) : ℤ) = cexp p + p + Nat.sqrt (p + 1) := by exact_mod_cast h1
  push_cast
  rw [h1']
  ring

theorem gz_down {m : ℕ} : ∀ i t : ℕ, t + i + 1 = m → gz m m + i ≤ gz m t := by
  intro i
  induction i with
  | zero =>
    intro t ht
    have : t = m - 1 := by omega
    subst this
    rw [gz_pred (by omega)]
    simp
  | succ i ih =>
    intro t ht
    have h0 := ih (t + 1) (by omega)
    have h1 := cexp_succ t
    have h2 : Nat.sqrt (t + 1) ≤ Nat.sqrt m := Nat.sqrt_le_sqrt (by omega)
    unfold gz at *
    have h1' : (cexp (t + 1) : ℤ) = cexp t + t + Nat.sqrt (t + 1) := by exact_mod_cast h1
    have h2' : (Nat.sqrt (t + 1) : ℤ) ≤ Nat.sqrt m := by exact_mod_cast h2
    have h3 : (t : ℤ) + i + 2 = m := by exact_mod_cast ht
    push_cast at *
    rw [h1'] at h0
    nlinarith

theorem gz_diff {m : ℕ} (hm : 1 ≤ m) {s j : ℕ} (hj : j ≤ m) :
    gz m m ≤ gz m (m + s - j) ∧
    (j < s ∨ s + 2 ≤ j → gz m m + 1 ≤ gz m (m + s - j)) ∧
    (j = s ∨ j = s + 1 → gz m (m + s - j) = gz m m) := by
  rcases lt_trichotomy j s with h | h | h
  · have h1 := gz_up m (s - j)
    rw [show m + s - j = m + (s - j) by omega]
    have h2 : (1 : ℤ) ≤ ((s - j : ℕ) : ℤ) := by exact_mod_cast (by omega)
    exact ⟨by linarith, fun _ => by linarith, fun h' => by omega⟩
  · subst h
    simp
  · by_cases h1 : j = s + 1
    · subst h1
      rw [show m + s - (s + 1) = m - 1 by omega, gz_pred hm]
      exact ⟨le_rfl, fun h' => by omega, fun _ => rfl⟩
    · have h2 := gz_down (m := m) (j - s - 1) (m + s - j) (by omega)
      have h3 : (1 : ℤ) ≤ ((j - s - 1 : ℕ) : ℤ) := by exact_mod_cast (by omega)
      exact ⟨by linarith, fun _ => by linarith, fun h' => by omega⟩

/-- `ρ_s = c_m + (m - 1 + ⌊√m⌋) s`. -/
def rho (m s : ℕ) : ℕ := cexp m + (m - 1 + Nat.sqrt m) * s

/-- `μ = ⌊√m⌋ - 1`. -/
def mu (m : ℕ) : ℕ := Nat.sqrt m - 1

/-- The reduced exponent `ε(s,j)`. -/
def epsN (m s j : ℕ) : ℕ := (m * j + cexp (m + s - j) + mu m * j) - rho m s

theorem eps_cast {m : ℕ} (hm : 1 ≤ m) {s j : ℕ} (hj : j ≤ m) :
    ((m * j + cexp (m + s - j) + mu m * j : ℕ) : ℤ) - (rho m s : ℤ)
      = gz m (m + s - j) - gz m m := by
  have hsq : 1 ≤ Nat.sqrt m := Nat.le_sqrt.2 (by omega)
  have e1 : ((m + s - j : ℕ) : ℤ) = m + s - j := by omega
  have e2 : (mu m : ℤ) = Nat.sqrt m - 1 := by unfold mu; omega
  have e3 : ((m - 1 : ℕ) : ℤ) = (m : ℤ) - 1 := by omega
  unfold gz rho
  push_cast
  rw [e1, e2, e3]
  ring

theorem eps_spec {m : ℕ} (hm : 1 ≤ m) {s j : ℕ} (hj : j ≤ m) :
    rho m s + epsN m s j = m * j + cexp (m + s - j) + mu m * j := by
  have h := eps_cast hm (s := s) hj
  have h0 := (gz_diff hm (s := s) hj).1
  unfold epsN
  omega

theorem eps_zero {m : ℕ} (hm : 1 ≤ m) {s j : ℕ} (hj : j ≤ m) (h : j = s ∨ j = s + 1) :
    epsN m s j = 0 := by
  have h1 := eps_cast hm (s := s) hj
  have h2 := (gz_diff hm (s := s) hj).2.2 h
  have h3 := eps_spec hm (s := s) hj
  omega

theorem eps_pos {m : ℕ} (hm : 1 ≤ m) {s j : ℕ} (hj : j ≤ m) (h : j < s ∨ s + 2 ≤ j) :
    1 ≤ epsN m s j := by
  have h1 := eps_cast hm (s := s) hj
  have h2 := (gz_diff hm (s := s) hj).2.1 h
  have h3 := eps_spec hm (s := s) hj
  omega

/-! ### The integer matrix and its solution modulo `2^E` -/

/-- A common ternary clearing exponent for the rows `m < k <= m + n`. -/
def Dbig (m n : ℕ) : ℕ := (m + n) * (m + n) + cexp (m + n)

/-- `κ(s,j) = D - h_j - c_(m+s-j)`. -/
def kap (m n s j : ℕ) : ℕ := Dbig m n - hh m n j - cexp (m + s - j)

/-- The reduced matrix entry `2^ε 3^κ`. -/
def Nmat (m n s j : ℕ) : ℤ := 2 ^ epsN m s j * 3 ^ kap m n s j

theorem Nmat_zmod (m n s j : ℕ) :
    ((Nmat m n s j : ℤ) : ZMod 2) = if epsN m s j = 0 then 1 else 0 := by
  unfold Nmat
  push_cast
  have h3 : (3 : ZMod 2) = 1 := by decide
  have h2 : (2 : ZMod 2) = 0 := by decide
  rw [h3, one_pow, mul_one, h2]
  by_cases h : epsN m s j = 0
  · simp [h]
  · simp [h, zero_pow h]

theorem exists_solution {m n : ℕ} (hm : 1 ≤ m) (hnm : n ≤ m) (E : ℕ) :
    ∃ a' : ℕ → ℤ, a' 0 = 1 ∧ ∀ s, 1 ≤ s → s ≤ n →
      (2 : ℤ) ^ E ∣ ∑ j ∈ Finset.range (n + 1), Nmat m n s j * a' j := by
  rcases Nat.eq_zero_or_pos n with hn | hn
  · subst hn
    exact ⟨fun _ => 1, rfl, fun s h1 h2 => by omega⟩
  obtain ⟨Nsq, hN⟩ : ∃ Nsq : Matrix (Fin n) (Fin n) ℤ,
      ∀ i j, Nsq i j = Nmat m n (i + 1) (j + 1) := ⟨fun i j => Nmat m n (i + 1) (j + 1), fun _ _ => rfl⟩
  have hent : ∀ i j, ((Int.castRingHom (ZMod 2)).mapMatrix Nsq) i j
      = if epsN m (i + 1) (j + 1) = 0 then 1 else 0 := by
    intro i j
    show ((Nsq i j : ℤ) : ZMod 2) = _
    rw [hN]
    exact Nmat_zmod _ _ _ _
  have hdet2 : ((Nsq.det : ℤ) : ZMod 2) = 1 := by
    have h := RingHom.map_det (Int.castRingHom (ZMod 2)) Nsq
    rw [show ((Nsq.det : ℤ) : ZMod 2) = (Int.castRingHom (ZMod 2)) Nsq.det from rfl, h]
    have htri : ((Int.castRingHom (ZMod 2)).mapMatrix Nsq).BlockTriangular id := by
      intro i j hij
      rw [hent]
      have : 1 ≤ epsN m (i + 1) (j + 1) := by
        apply eps_pos hm (by omega)
        left
        have : (j : ℕ) < i := hij
        omega
      simp [Nat.pos_iff_ne_zero.1 this]
    rw [Matrix.det_of_isUpperTriangular htri]
    apply Finset.prod_eq_one
    intro i _
    rw [hent, eps_zero hm (by omega) (Or.inl rfl)]
    simp
  have hnd : ¬ (2 : ℤ) ∣ Nsq.det := by
    intro h
    have := (ZMod.intCast_zmod_eq_zero_iff_dvd Nsq.det 2).2 (by exact_mod_cast h)
    rw [hdet2] at this
    exact absurd this (by decide)
  have hcop : IsCoprime ((2 : ℤ) ^ E) Nsq.det :=
    ((Int.prime_two.irreducible.coprime_iff_not_dvd).2 hnd).pow_left
  obtain ⟨u, v, huv⟩ := hcop
  obtain ⟨b, hb⟩ : ∃ b : Fin n → ℤ, ∀ i, b i = Nmat m n (i + 1) 0 :=
    ⟨fun i => Nmat m n (i + 1) 0, fun _ => rfl⟩
  obtain ⟨y, hy⟩ : ∃ y : Fin n → ℤ, y = (-v) • (Nsq.adjugate.mulVec b) := ⟨_, rfl⟩
  have hmul : ∀ i, (Nsq.mulVec y) i + b i = 2 ^ E * (u * b i) := by
    intro i
    have h1 : Nsq.mulVec y = (-v * Nsq.det) • b := by
      rw [hy, Matrix.mulVec_smul, Matrix.mulVec_mulVec, Matrix.mul_adjugate]
      simp [mul_smul]
    rw [h1]
    simp only [Pi.smul_apply, smul_eq_mul]
    linear_combination (-(b i)) * huv
  let yh : ℕ → ℤ := fun i => if h : i < n then y ⟨i, h⟩ else 0
  refine ⟨fun j => if j = 0 then 1 else yh (j - 1), by simp, ?_⟩
  intro s hs1 hsn
  rw [Finset.sum_range_succ']
  have hs : s - 1 < n := by omega
  have key := hmul ⟨s - 1, hs⟩
  simp only [Matrix.mulVec, dotProduct, hN, hb] at key
  rw [Nat.sub_add_cancel hs1] at key
  have hsimp : ∀ i : ℕ, (if i + 1 = 0 then (1 : ℤ) else yh (i + 1 - 1)) = yh i := fun i => by simp
  simp only [hsimp]
  have hsum : ∑ i ∈ Finset.range n, Nmat m n s (i + 1) * yh i
      = ∑ i : Fin n, Nmat m n s (i + 1) * y i := by
    rw [← Fin.sum_univ_eq_sum_range (fun i => Nmat m n s (i + 1) * yh i) n]
    apply Finset.sum_congr rfl
    intro i _
    simp [yh]
  rw [hsum]
  exact ⟨u * Nmat m n s 0, by simp only [ite_true]; linear_combination key⟩

/-! ### From the solution to the lattice conditions -/

theorem v2GeQ_iff_Dv (x : ℚ) (e : ℤ) : v2GeQ x e ↔ Dv e x := by
  by_cases hx : x = 0
  · subst hx
    simp [v2GeQ, Dv_zero]
  · unfold v2GeQ Dv
    rw [padicNorm.eq_zpow_of_nonzero hx]
    simp only [hx, false_or, Nat.cast_ofNat]
    rw [zpow_le_zpow_iff_right₀ (by norm_num : (1 : ℚ) < 2)]
    omega

/-- The integer coefficient `2^(mj + c_(m+s-j)) 3^κ`. -/
def Icoef (m n s j : ℕ) : ℤ := 2 ^ (m * j + cexp (m + s - j)) * 3 ^ kap m n s j

theorem kap_spec {m n s j : ℕ} (hj : j ≤ n) (hs : s ≤ n) :
    kap m n s j + hh m n j + cexp (m + s - j) = Dbig m n := by
  have h1 : hh m n j ≤ (m + n) * (m + n) := by
    unfold hh
    exact Nat.mul_le_mul (by omega) (by omega)
  have h2 : cexp (m + s - j) ≤ cexp (m + n) := cexp_mono (by omega)
  unfold kap Dbig at *
  omega

theorem Icoef_mul {m n s j : ℕ} (hm : 1 ≤ m) (hj : j ≤ m) :
    Icoef m n s j * 2 ^ (mu m * j) = 2 ^ (rho m s) * Nmat m n s j := by
  unfold Icoef Nmat
  have h := eps_spec hm (s := s) hj
  have : (2 : ℤ) ^ (m * j + cexp (m + s - j)) * 2 ^ (mu m * j) = 2 ^ (rho m s) * 2 ^ (epsN m s j) := by
    rw [← pow_add, ← pow_add]
    congr 1
    omega
  calc (2 : ℤ) ^ (m * j + cexp (m + s - j)) * 3 ^ kap m n s j * 2 ^ (mu m * j)
      = ((2 : ℤ) ^ (m * j + cexp (m + s - j)) * 2 ^ (mu m * j)) * 3 ^ kap m n s j := by ring
    _ = _ := by rw [this]; ring

theorem coeffQ_prof (m n : ℕ) (a : ℕ → ℤ) :
    ∃ a'' : ℕ → ℤ, (∀ j, n < j → a'' j = 0) ∧
      ∀ j, (coeffQ m n a).coeff j = (2 : ℚ) ^ (m * j) * a'' j / 3 ^ (j * (m + n - j)) := by
  refine ⟨fun j => if j ≤ n then a j else 0, fun j hj => by simp; omega, fun j => ?_⟩
  rw [coeffQ_coeff]
  by_cases hj : j ≤ n <;> simp [hj]

theorem gcoef_row {m n : ℕ} (hnm : n ≤ m) (a : ℕ → ℤ) {s : ℕ} (hs : s ≤ n) :
    (3 : ℚ) ^ Dbig m n * gcoef (coeffQ m n a) (m + s)
      = ∑ j ∈ Finset.range (n + 1), (Icoef m n s j : ℚ) * a j := by
  unfold gcoef
  rw [← Finset.sum_subset (Finset.range_mono (show n + 1 ≤ m + s + 1 by omega))]
  · rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro j hj
    have hjn : j ≤ n := by have := Finset.mem_range.1 hj; omega
    rw [coeffQ_coeff, ifp hjn]
    have hk := kap_spec (m := m) hjn hs
    unfold Icoef fcoef
    have e1 : (3 : ℚ) ^ Dbig m n = 3 ^ kap m n s j * 3 ^ (j * (m + n - j)) * 3 ^ cexp (m + s - j) := by
      rw [← hk, pow_add, pow_add]; rfl
    rw [e1, div_pow]
    push_cast
    field_simp
    rw [pow_add]
    ring
  · intro j _ hj
    have : n < j := by simpa using hj
    rw [coeffQ_coeff, ifn (by omega)]
    simp

theorem Dv_row {m n : ℕ} (hm : 1 ≤ m) (hnm : n ≤ m) (a' : ℕ → ℤ) (E : ℕ)
    (h : ∀ s, 1 ≤ s → s ≤ n →
      (2 : ℤ) ^ E ∣ ∑ j ∈ Finset.range (n + 1), Nmat m n s j * a' j)
    {s : ℕ} (hs1 : 1 ≤ s) (hsn : s ≤ n) :
    Dv (E : ℤ) (gcoef (coeffQ m n (fun j => 2 ^ (mu m * j) * a' j)) (m + s)) := by
  have hrow := gcoef_row hnm (fun j => 2 ^ (mu m * j) * a' j) hsn (m := m)
  have hZ : (2 : ℤ) ^ E ∣ ∑ j ∈ Finset.range (n + 1), Icoef m n s j * (2 ^ (mu m * j) * a' j) := by
    have e : ∑ j ∈ Finset.range (n + 1), Icoef m n s j * (2 ^ (mu m * j) * a' j)
        = 2 ^ (rho m s) * ∑ j ∈ Finset.range (n + 1), Nmat m n s j * a' j := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro j hj
      have := Icoef_mul (n := n) (s := s) hm (j := j) (by have := Finset.mem_range.1 hj; omega)
      calc Icoef m n s j * (2 ^ (mu m * j) * a' j)
          = (Icoef m n s j * 2 ^ (mu m * j)) * a' j := by ring
        _ = _ := by rw [this]; ring
    rw [e]
    exact Dvd.dvd.mul_left (h s hs1 hsn) _
  have hD := Dv_of_dvd hZ
  have hg : gcoef (coeffQ m n (fun j => 2 ^ (mu m * j) * a' j)) (m + s)
      = ((∑ j ∈ Finset.range (n + 1), Icoef m n s j * (2 ^ (mu m * j) * a' j) : ℤ) : ℚ) / 3 ^ Dbig m n := by
    rw [eq_div_iff (by positivity)]
    rw [mul_comm, hrow]
    push_cast
    rfl
  rw [hg]
  exact Dv_div_three_pow hD _

theorem tail_big {m n : ℕ} (hnm : n ≤ m) (a : ℕ → ℤ) {k : ℕ} (hk : m + n + 1 ≤ k) :
    Dv ((Eex m n : ℤ) - ((dd : ℤ) + 2) * k) (gcoef (coeffQ m n a) k) := by
  obtain ⟨a'', ha0, haQ⟩ := coeffQ_prof m n a
  unfold gcoef
  apply Dv_sum
  intro j hj
  by_cases hjn : j ≤ n
  · have h1 := Dv_mul (Dv_coeff haQ j) (Dv_fcoef (k - j))
    refine Dv_mono ?_ h1
    have hineq := big_ineq hnm hjn hk (j := j)
    have : ((Eex m n : ℕ) : ℤ) ≤ ((m * j + cexp (k - j) + (dd + 2) * k : ℕ) : ℤ) := by
      exact_mod_cast hineq
    push_cast at this ⊢
    linarith
  · have : (coeffQ m n a).coeff j = 0 := by rw [haQ j, ha0 j (by omega)]; simp
    rw [this]
    simp only [zero_mul]
    exact Dv_zero _

theorem exists_head {r : ℕ} (hr : 1 ≤ r) : ∃ a : ℕ → ℤ, a 0 = 1 ∧ Lam r a := by
  obtain ⟨a', ha0, hrows⟩ := exists_solution (m := 3 * r) (n := 2 * r) (by omega) (by omega)
    (Eex (3 * r) (2 * r))
  refine ⟨fun j => 2 ^ (mu (3 * r) * j) * a' j, by simp [ha0], ?_⟩
  intro k hk
  rw [v2GeQ_iff_Dv]
  by_cases hkL : 3 * r + 2 * r + 1 ≤ k
  · exact tail_big (by omega) _ hkL
  · have h := Dv_row (m := 3 * r) (n := 2 * r) (by omega) (by omega) a' _ hrows
      (s := k - 3 * r) (by omega) (by omega)
    rw [show 3 * r + (k - 3 * r) = k by omega] at h
    refine Dv_mono ?_ h
    have : (0 : ℤ) ≤ ((dd : ℤ) + 2) * k := by positivity
    linarith

/-! ### The clearing exponent `H`, `G > 0` and a unit column -/

/-- The `j`th term of the maximum defining `H`. -/
def tm (r j : ℕ) : ℕ := hh (3 * r) (2 * r) j + cexp (3 * r - j) + (dd + 1) * (3 * r)

theorem tm_le_Hmax {r j : ℕ} (hj : j ≤ 2 * r) : tm r j ≤ Hmax r :=
  Finset.le_sup (f := fun j => hh (3 * r) (2 * r) j + cexp (3 * r - j) + (dd + 1) * (3 * r))
    (Finset.mem_range.2 (by omega))

theorem Hmax_exists (r : ℕ) : ∃ j, j ≤ 2 * r ∧ tm r j = Hmax r := by
  obtain ⟨j, hj, h⟩ := Finset.exists_mem_eq_sup (Finset.range (2 * r + 1)) ⟨0, by simp⟩
    (fun j => hh (3 * r) (2 * r) j + cexp (3 * r - j) + (dd + 1) * (3 * r))
  exact ⟨j, by have := Finset.mem_range.1 hj; omega, h.symm⟩

theorem tm_one_gt {r : ℕ} (hr : 1 ≤ r) : tm r 0 < tm r 1 := by
  have h1 := cexp_succ (3 * r - 1)
  have h2 : Nat.sqrt (3 * r) < 2 * r := by
    rw [Nat.sqrt_lt]
    nlinarith
  rw [show 3 * r - 1 + 1 = 3 * r by omega] at h1
  unfold tm hh
  rw [show 3 * r - 1 = 3 * r - 1 from rfl]
  simp only [zero_mul, Nat.zero_add, one_mul, Nat.sub_zero]
  omega

theorem exists_unit_index {r : ℕ} (hr : 1 ≤ r) : ∃ j, 1 ≤ j ∧ j ≤ 2 * r ∧ tm r j = Hmax r := by
  obtain ⟨j, hj, h⟩ := Hmax_exists r
  refine ⟨j, ?_, hj, h⟩
  by_contra hj0
  have : j = 0 := by omega
  subst this
  have h1 := tm_le_Hmax (r := r) (j := 1) (by omega)
  have := tm_one_gt hr
  omega

theorem HQ_lt_Hmax {r : ℕ} (hr : 1 ≤ r) : HQ r < Hmax r := by
  have h := tm_le_Hmax (r := r) (j := 2 * r) le_rfl
  unfold tm hh at h
  unfold HQ
  have e : 2 * r * (3 * r + 2 * r - 2 * r) = 2 * r * (3 * r) := by
    rw [show 3 * r + 2 * r - 2 * r = 3 * r by omega]
  rw [e] at h
  have : 2 * r * (3 * r + dd + 1) < 2 * r * (3 * r) + (dd + 1) * (3 * r) + dd := by
    unfold dd; nlinarith
  have hC : 0 < (dd + 1) * (3 * r) := by unfold dd; omega
  generalize 2 * r * (3 * r + dd + 1) = A at *
  generalize 2 * r * (3 * r) = B at *
  generalize (dd + 1) * (3 * r) = C at *
  omega

theorem Gex_pos {r : ℕ} (hr : 1 ≤ r) : 0 < Gex r := by
  have := HQ_lt_Hmax hr
  unfold Gex
  omega

theorem Gex_add {r : ℕ} (hr : 1 ≤ r) : Gex r + HQ r = Hmax r := by
  have := HQ_lt_Hmax hr
  unfold Gex
  omega

theorem HQ_add {r : ℕ} (hr : 1 ≤ r) : HQ r + dd = 2 * r * (3 * r + dd + 1) := by
  unfold HQ
  have : dd ≤ 2 * r * (3 * r + dd + 1) := by
    unfold dd; nlinarith
  omega

/-! ### The integer functional `ell` and its columns -/

/-- The integer column `3^H [X^j-part of P](z)`. -/
def Ucol (r j : ℕ) : ℤ :=
  ∑ k ∈ Finset.range (3 * r + 1),
    if j ≤ k then 2 ^ (3 * r * j + cexp (k - j) + (dd + 2) * k) *
      3 ^ (Hmax r - hh (3 * r) (2 * r) j - cexp (k - j) - (dd + 1) * k) else 0

theorem col_exp_le {r j k : ℕ} (hj : j ≤ 2 * r) (hk : k ≤ 3 * r) :
    hh (3 * r) (2 * r) j + cexp (k - j) + (dd + 1) * k ≤ Hmax r := by
  have h1 := tm_le_Hmax (r := r) hj
  have h2 : cexp (k - j) ≤ cexp (3 * r - j) := cexp_mono (by omega)
  have h3 : (dd + 1) * k ≤ (dd + 1) * (3 * r) := Nat.mul_le_mul_left _ hk
  unfold tm at h1
  omega

theorem gcoef_range_n (m n : ℕ) (a : ℕ → ℤ) (k : ℕ) :
    gcoef (coeffQ m n a) k = ∑ j ∈ Finset.range (n + 1),
      if j ≤ k then (2 : ℚ) ^ (m * j) * a j / 3 ^ (j * (m + n - j)) * fcoef (k - j) else 0 := by
  unfold gcoef
  have h1 : ∑ j ∈ Finset.range (k + 1), (coeffQ m n a).coeff j * fcoef (k - j)
      = ∑ j ∈ (Finset.range (k + 1)).filter (· ≤ n), (coeffQ m n a).coeff j * fcoef (k - j) := by
    symm
    apply Finset.sum_filter_of_ne
    intro j _ hne
    by_contra h
    apply hne
    rw [coeffQ_coeff, ifn h]
    simp
  rw [h1, ← Finset.sum_filter]
  apply Finset.sum_congr
  · ext j
    simp only [Finset.mem_filter, Finset.mem_range]
    omega
  · intro j hj
    have hjn : j ≤ n := by have := Finset.mem_range.1 (Finset.mem_filter.1 hj).1; omega
    rw [coeffQ_coeff, ifp hjn]

theorem ell_eq (r : ℕ) (a : ℕ → ℤ) :
    ell r a = ((∑ j ∈ Finset.range (2 * r + 1), a j * Ucol r j : ℤ) : ℚ) := by
  unfold ell
  rw [eval_truncProd]
  simp only [gcoef_range_n]
  simp only [Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  push_cast
  apply Finset.sum_congr rfl
  intro j hj
  have hjn : j ≤ 2 * r := by have := Finset.mem_range.1 hj; omega
  unfold Ucol
  push_cast
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro k hk
  have hk' : k ≤ 3 * r := by have := Finset.mem_range.1 hk; omega
  by_cases hjk : j ≤ k
  · simp only [hjk, ite_true]
    have hle := col_exp_le (r := r) (j := j) (k := k) hjn hk'
    have e1 : (3 : ℚ) ^ Hmax r = 3 ^ (Hmax r - hh (3 * r) (2 * r) j - cexp (k - j) - (dd + 1) * k)
        * 3 ^ (j * (3 * r + 2 * r - j)) * 3 ^ cexp (k - j) * 3 ^ ((dd + 1) * k) := by
      rw [← pow_add, ← pow_add, ← pow_add]
      congr 1
      unfold hh at *
      omega
    rw [e1]
    unfold fcoef zz
    rw [div_pow, div_pow, ← pow_mul, ← pow_mul]
    field_simp
    rw [pow_add, pow_add]
    ring
  · simp only [hjk, ite_false]
    ring

theorem Ucol_unit {r j : ℕ} (hj : j ≤ 2 * r) (hmax : tm r j = Hmax r) : ¬ (3 : ℤ) ∣ Ucol r j := by
  unfold Ucol
  rw [Finset.sum_range_succ]
  have hjm : j ≤ 3 * r := by omega
  have hlast : (if j ≤ 3 * r then (2 : ℤ) ^ (3 * r * j + cexp (3 * r - j) + (dd + 2) * (3 * r)) *
      3 ^ (Hmax r - hh (3 * r) (2 * r) j - cexp (3 * r - j) - (dd + 1) * (3 * r)) else 0)
      = 2 ^ (3 * r * j + cexp (3 * r - j) + (dd + 2) * (3 * r)) := by
    rw [ifp hjm]
    have : Hmax r - hh (3 * r) (2 * r) j - cexp (3 * r - j) - (dd + 1) * (3 * r) = 0 := by
      unfold tm at hmax
      omega
    rw [this]
    simp
  have hrest : (3 : ℤ) ∣ ∑ k ∈ Finset.range (3 * r), (if j ≤ k then (2 : ℤ) ^ (3 * r * j + cexp (k - j) + (dd + 2) * k) *
      3 ^ (Hmax r - hh (3 * r) (2 * r) j - cexp (k - j) - (dd + 1) * k) else 0) := by
    apply Finset.dvd_sum
    intro k hk
    have hk' : k < 3 * r := Finset.mem_range.1 hk
    by_cases hjk : j ≤ k
    · rw [ifp hjk]
      apply Dvd.dvd.mul_left
      have h2 : cexp (k - j) ≤ cexp (3 * r - j) := cexp_mono (by omega)
      have h3 : (dd + 1) * (k + 1) ≤ (dd + 1) * (3 * r) := Nat.mul_le_mul_left _ (by omega)
      have hpos : 1 ≤ Hmax r - hh (3 * r) (2 * r) j - cexp (k - j) - (dd + 1) * k := by
        unfold tm at hmax
        have h4 : (dd + 1) * (k + 1) = (dd + 1) * k + (dd + 1) := by ring
        omega
      calc (3 : ℤ) = 3 ^ 1 := by norm_num
        _ ∣ _ := pow_dvd_pow 3 hpos
    · rw [ifn hjk]
      exact dvd_zero _
  intro h
  rw [hlast] at h
  have h2 := (dvd_add_right hrest).1 h
  have := Int.Prime.dvd_pow' (p := 3) (by norm_num) h2
  omega

/-! ### The raw pair -/

/-- `Araw = 3^(H+d) Q(z)` as an integer combination of the coefficients. -/
def Araw (r : ℕ) (a : ℕ → ℤ) : ℤ :=
  ∑ j ∈ Finset.range (2 * r + 1), a j *
    (2 ^ ((3 * r + dd + 2) * j) * 3 ^ (Hmax r + dd - hh (3 * r) (2 * r) j - (dd + 1) * j))

theorem eval_coeffQ (m n : ℕ) (a : ℕ → ℤ) :
    (coeffQ m n a).eval zz = ∑ j ∈ Finset.range (n + 1),
      (2 : ℚ) ^ (m * j) * a j / 3 ^ (j * (m + n - j)) * zz ^ j := by
  unfold coeffQ
  simp [eval_finsetSum]

theorem Araw_cast (r : ℕ) (a : ℕ → ℤ) :
    (Araw r a : ℚ) = (3 : ℚ) ^ (Hmax r + dd) * (coeffQ (3 * r) (2 * r) a).eval zz := by
  unfold Araw
  rw [eval_coeffQ, Finset.mul_sum]
  push_cast
  apply Finset.sum_congr rfl
  intro j hj
  have hjn : j ≤ 2 * r := by have := Finset.mem_range.1 hj; omega
  have hle := col_exp_le (r := r) (j := j) (k := j) hjn (by omega)
  simp only [Nat.sub_self, cexp_zero, Nat.add_zero] at hle
  have e1 : (3 : ℚ) ^ (Hmax r + dd) = 3 ^ (Hmax r + dd - hh (3 * r) (2 * r) j - (dd + 1) * j)
      * 3 ^ (j * (3 * r + 2 * r - j)) * 3 ^ ((dd + 1) * j) := by
    rw [← pow_add, ← pow_add]
    congr 1
    unfold hh at *
    omega
  rw [e1]
  unfold zz
  rw [div_pow, ← pow_mul, ← pow_mul]
  field_simp
  rw [show (3 * r + dd + 2) * j = 3 * r * j + (dd + 2) * j by ring, pow_add]
  ring

theorem hh_le {r j : ℕ} (hj : j ≤ 2 * r) :
    hh (3 * r) (2 * r) j + (dd + 1) * j ≤ 2 * r * (3 * r + dd + 1) := by
  unfold hh
  zify
  rw [Nat.cast_sub (by omega)]
  have h0 : (0 : ℤ) ≤ (2 * r - j) * (3 * r + dd + 1 - j) := by
    apply mul_nonneg <;> (zify at hj; omega)
  push_cast
  nlinarith [h0]

theorem Araw_dvd {r : ℕ} (hr : 1 ≤ r) (a : ℕ → ℤ) : (3 : ℤ) ^ Gex r ∣ Araw r a := by
  unfold Araw
  apply Finset.dvd_sum
  intro j hj
  have hjn : j ≤ 2 * r := by have := Finset.mem_range.1 hj; omega
  apply Dvd.dvd.mul_left
  apply Dvd.dvd.mul_left
  apply pow_dvd_pow
  have h1 := hh_le (r := r) hjn
  have h2 := Gex_add hr
  have h3 := HQ_add hr
  omega

theorem Araw_odd {r : ℕ} {a : ℕ → ℤ} (h0 : a 0 = 1) : Odd (Araw r a) := by
  unfold Araw
  rw [Finset.sum_range_succ', h0]
  have : Odd ((1 : ℤ) * (2 ^ ((3 * r + dd + 2) * 0) * 3 ^ (Hmax r + dd - hh (3 * r) (2 * r) 0 - (dd + 1) * 0))) := by
    simp only [Nat.mul_zero, pow_zero, one_mul, Nat.sub_zero]
    exact Odd.pow (by decide)
  refine Even.add_odd ?_ this
  apply Finset.even_sum
  intro i _
  apply Even.mul_left
  apply Even.mul_right
  exact even_iff_two_dvd.2 (dvd_pow_self 2 (Nat.pos_iff_ne_zero.1 (by positivity)))

/-! ### Nonemptiness of `Xi_r` -/

theorem coeffQ_add (m n : ℕ) (a b : ℕ → ℤ) :
    coeffQ m n (fun j => a j + b j) = coeffQ m n a + coeffQ m n b := by
  unfold coeffQ
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro j _
  rw [← add_mul, ← map_add]
  congr 2
  push_cast
  ring

theorem gcoef_add (Q1 Q2 : ℚ[X]) (k : ℕ) : gcoef (Q1 + Q2) k = gcoef Q1 k + gcoef Q2 k := by
  unfold gcoef
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro j _
  rw [coeff_add]
  ring

theorem Dv_gcoef_of_dvd {m n : ℕ} (b : ℕ → ℤ) (E : ℕ) (hb : ∀ j, (2 : ℤ) ^ E ∣ b j) (k : ℕ) :
    Dv (E : ℤ) (gcoef (coeffQ m n b) k) := by
  unfold gcoef
  apply Dv_sum
  intro j _
  rw [coeffQ_coeff]
  by_cases hjn : j ≤ n
  · rw [ifp hjn]
    have h1 : Dv (E : ℤ) ((b j : ℤ) : ℚ) := Dv_of_dvd (hb j)
    have h2 : Dv ((m * j : ℕ) : ℤ) ((2 : ℚ) ^ (m * j)) := by unfold Dv; rw [norm_two_pow]
    have h3 := Dv_div_three_pow (Dv_mul h2 h1) (j * (m + n - j))
    have h4 := Dv_mul h3 (Dv_mono (e := 0) (by positivity) (Dv_fcoef (k - j)))
    rw [mul_div_assoc] at h4 ⊢
    refine Dv_mono ?_ (by simpa [mul_div_assoc] using h4)
    have : (0 : ℤ) ≤ ((m * j : ℕ) : ℤ) := by positivity
    push_cast at this ⊢
    linarith
  · rw [ifn hjn]
    simp only [zero_mul]
    exact Dv_zero _

theorem exists_Xi {r : ℕ} (hr : 1 ≤ r) : ∃ a, Xi r a := by
  obtain ⟨a0, ha00, hlam⟩ := exists_head hr
  obtain ⟨js, hjs1, hjsn, hjsm⟩ := exists_unit_index hr
  set E := Eex (3 * r) (2 * r) with hE
  set G := Gex r with hG
  set eps0 : ℤ := ∑ j ∈ Finset.range (2 * r + 1), a0 j * Ucol r j with heps0
  set U := Ucol r js with hU
  have hU3 : ¬ (3 : ℤ) ∣ U := Ucol_unit hjsn hjsm
  have h3E : ¬ (3 : ℤ) ∣ 2 ^ E * U := by
    intro h
    rcases (Int.prime_three.dvd_or_dvd h) with h' | h'
    · have := Int.Prime.dvd_pow' (p := 3) (by norm_num) h'
      omega
    · exact hU3 h'
  have hcop : IsCoprime ((3 : ℤ) ^ G) (2 ^ E * U) :=
    ((Int.prime_three.irreducible.coprime_iff_not_dvd).2 h3E).pow_left
  obtain ⟨x, y, hxy⟩ := hcop
  set T : ℤ := 3 ^ (G - 1) - eps0 with hT
  set t : ℤ := y * T with ht
  let b : ℕ → ℤ := fun j => if j = js then 2 ^ E * t else 0
  have hb : ∀ j, (2 : ℤ) ^ E ∣ b j := by
    intro j
    by_cases h : j = js
    · simp only [b, h, ite_true]; exact dvd_mul_right _ _
    · simp only [b, h, ite_false]; exact dvd_zero _
  refine ⟨fun j => a0 j + b j, ?_⟩
  refine ⟨?_, ?_, ?_⟩
  · intro k hk
    rw [v2GeQ_iff_Dv, coeffQ_add, gcoef_add]
    have h1 := (v2GeQ_iff_Dv _ _).1 (hlam k hk)
    have h2 := Dv_gcoef_of_dvd (m := 3 * r) (n := 2 * r) b E hb k
    refine Dv_add h1 (Dv_mono ?_ h2)
    have : (0 : ℤ) ≤ ((dd : ℤ) + 2) * k := by positivity
    linarith
  · have : b 0 = 0 := by simp only [b]; rw [ifn (by omega)]
    simp [ha00, this]
  · refine ⟨eps0 + 2 ^ E * t * U, ?_, ?_⟩
    · rw [ell_eq]
      congr 1
      have : ∑ j ∈ Finset.range (2 * r + 1), (a0 j + b j) * Ucol r j
          = eps0 + ∑ j ∈ Finset.range (2 * r + 1), b j * Ucol r j := by
        rw [heps0, ← Finset.sum_add_distrib]
        apply Finset.sum_congr rfl
        intro j _
        ring
      rw [this]
      congr 1
      simp only [b]
      rw [Finset.sum_eq_single js]
      · rw [ifp rfl]
      · intro j _ hj; simp [hj]
      · intro h; exact absurd (Finset.mem_range.2 (by omega)) h
    · rw [Int.modEq_iff_dvd]
      refine ⟨x * T, ?_⟩
      linear_combination (-T) * hxy - hT - (2 ^ E * U) * ht

/-! ### The conclusions for a member of `Xi_r` -/

theorem good_of_Xi {r : ℕ} (hr : 1 ≤ r) {a : ℕ → ℤ} (ha : Xi r a) :
    Good (3 * r) (2 * r) 0 (Wq (2 * r) (coeffQ (3 * r) (2 * r) a) : ℝ) (coeffQ (3 * r) (2 * r) a) := by
  obtain ⟨hlam, ha0, -⟩ := ha
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro h
    have := congrArg (fun p => p.coeff 0) h
    simp only [coeffQ_coeff, Polynomial.coeff_zero] at this
    rw [ifp (by omega)] at this
    simp [ha0] at this
  · obtain ⟨a'', h1, h2⟩ := coeffQ_prof (3 * r) (2 * r) a
    exact ⟨a'', fun j hj => h1 j (by omega), h2⟩
  · intro k hk hk2
    have h := (v2GeQ_iff_Dv _ _).1 (hlam k (by omega))
    simpa using h
  · simp

theorem bound_cancel {Y y g0 : ℤ} {c D : ℚ} (hY : Y = g0 * y) (hg0 : 0 < g0) (hg : c ≤ g0)
    (hc : 0 < c) (hb : |(Y : ℚ)| ≤ c * D) : |(y : ℚ)| ≤ D := by
  have hg0' : (0 : ℚ) < g0 := by exact_mod_cast hg0
  have h1 : |(Y : ℚ)| = g0 * |(y : ℚ)| := by
    rw [hY]; push_cast; rw [abs_mul, abs_of_pos hg0']
  have h2 : c * |(y : ℚ)| ≤ g0 * |(y : ℚ)| := mul_le_mul_of_nonneg_right hg (abs_nonneg _)
  have h3 : c * |(y : ℚ)| ≤ c * D := by linarith
  exact le_of_mul_le_mul_left h3 hc

theorem Result_of_Xi {r : ℕ} (hr : 1 ≤ r) {a : ℕ → ℤ} (ha : Xi r a) : Result r a := by
  have hGood := good_of_Xi hr ha
  obtain ⟨hlam, ha0, t, hell, hmod⟩ := ha
  have hG1 : 1 ≤ Gex r := Gex_pos hr
  set Q := coeffQ (3 * r) (2 * r) a with hQ
  refine ⟨Araw r a, t, Araw_cast r a, ?_, ?_⟩
  · rw [← hell]; rfl
  intro g A B hg hA hB
  -- divisibility facts
  have hAdvd := Araw_dvd hr a
  have hodd := Araw_odd (r := r) ha0
  have hne : Araw r a ≠ 0 := by
    intro h; rw [h] at hodd; exact absurd hodd (by decide)
  have hdiff : (3 : ℤ) ^ Gex r ∣ 3 ^ (Gex r - 1) - t := Int.modEq_iff_dvd.1 hmod
  have h3pow : (3 : ℤ) ^ (Gex r - 1) ∣ 3 ^ Gex r := pow_dvd_pow 3 (by omega)
  have ht1 : (3 : ℤ) ^ (Gex r - 1) ∣ t := by
    have h1 : (3 : ℤ) ^ (Gex r - 1) ∣ 3 ^ (Gex r - 1) - t := h3pow.trans hdiff
    have := (dvd_sub (dvd_refl ((3 : ℤ) ^ (Gex r - 1))) h1)
    simpa using this
  have ht2 : ¬ (3 : ℤ) ^ Gex r ∣ t := by
    intro h
    have h1 := (dvd_sub (dvd_refl ((3 : ℤ) ^ Gex r)) (dvd_sub h hdiff)).trans (dvd_refl _)
    have h2 : (3 : ℤ) ^ Gex r ∣ 3 ^ (Gex r - 1) := by
      have := dvd_sub h hdiff
      have e : t - (3 ^ (Gex r - 1) - t) = 2 * t - 3 ^ (Gex r - 1) := by ring
      have h3 : (3 : ℤ) ^ Gex r ∣ 3 ^ (Gex r - 1) - t + t := dvd_add hdiff h
      simpa using h3
    have h4 := Int.le_of_dvd (by positivity) h2
    have h5 : (3 : ℤ) ^ (Gex r - 1) < 3 ^ Gex r := pow_lt_pow_right₀ (by norm_num) (by omega)
    omega
  set g0 : ℕ := Int.gcd (Araw r a) t with hg0
  have hg0pos : 0 < g0 := Int.gcd_pos_of_ne_zero_left _ hne
  have hgd1 : (g0 : ℤ) ∣ Araw r a := Int.gcd_dvd_left _ _
  have hgd2 : (g0 : ℤ) ∣ t := Int.gcd_dvd_right _ _
  have hg3 : (3 : ℤ) ^ (Gex r - 1) ∣ (g0 : ℤ) :=
    Int.dvd_coe_gcd (h3pow.trans hAdvd) ht1
  have hg3' : ¬ (3 : ℤ) ^ Gex r ∣ (g0 : ℤ) := fun h => ht2 (h.trans hgd2)
  have hgeq : g = (g0 : ℤ) := hg
  subst hgeq
  have hAA : Araw r a = (g0 : ℤ) * A := by rw [hA]; exact (Int.mul_ediv_cancel' hgd1).symm
  have htB : t = (g0 : ℤ) * B := by rw [hB]; exact (Int.mul_ediv_cancel' hgd2).symm
  have hB3 : ¬ (3 : ℤ) ∣ B := by
    intro h
    apply ht2
    rw [htB]
    have : (3 : ℤ) ^ Gex r = 3 ^ (Gex r - 1) * 3 := by
      rw [← pow_succ]; congr 1; omega
    rw [this]
    exact mul_dvd_mul hg3 h
  have hA3 : (3 : ℤ) ∣ A := by
    by_contra h
    have hc : IsCoprime ((3 : ℤ) ^ Gex r) A :=
      ((Int.prime_three.irreducible.coprime_iff_not_dvd).2 h).pow_left
    have : (3 : ℤ) ^ Gex r ∣ (g0 : ℤ) * A := by rw [← hAA]; exact hAdvd
    exact hg3' (hc.dvd_of_dvd_mul_right this)
  have hoddg : Odd (g0 : ℤ) := by
    have : Odd ((g0 : ℤ) * A) := by rw [← hAA]; exact hodd
    exact (Int.odd_mul.1 this).1
  have hnz : ∀ u : ℤ, A * u + B ≠ 0 := by
    intro u h
    apply hB3
    have h1 : (3 : ℤ) ∣ A * u := Dvd.dvd.mul_right hA3 u
    have h2 : (3 : ℤ) ∣ A * u + B := by rw [h]; exact dvd_zero _
    exact (dvd_add_right h1).1 h2
  have hgpos : (0 : ℤ) < (g0 : ℤ) := by exact_mod_cast hg0pos
  refine ⟨hgpos, hoddg, hA3, hB3, hnz, ?_⟩
  -- the size bound
  have hGood0 := hGood
  obtain ⟨-, ⟨a'', ha0'', haQ⟩, -, -⟩ := hGood
  have hdeg : Q.natDegree ≤ 2 * r := by
    have := natDegree_le_of_prof (n := 2 * r) (t := 0) (m := 3 * r) (fun j hj => ha0'' j (by omega)) haQ
    omega
  have hq : ∀ j, 2 * r < j → Q.coeff j = 0 := fun j hj => by
    rw [haQ j, ha0'' j (by omega)]; simp
  have hX : |Q.eval zz| ≤ Wq (2 * r) Q := abs_eval_Q hdeg
  have hP : |(truncProd (3 * r) Q).eval zz| ≤ 2 * Wq (2 * r) Q := abs_eval_P hq (3 * r)
  have hWnn := Wq_nonneg (2 * r) Q
  have hAq : (Araw r a : ℚ) = (3 : ℚ) ^ (Hmax r + dd) * Q.eval zz := Araw_cast r a
  have htq : (t : ℚ) = (3 : ℚ) ^ Hmax r * (truncProd (3 * r) Q).eval zz := by
    rw [← hell]; rfl
  have hAle : |(Araw r a : ℚ)| ≤ 3 ^ (Hmax r + dd) * Wq (2 * r) Q := by
    rw [hAq, abs_mul, abs_of_pos (by positivity)]
    exact mul_le_mul_of_nonneg_left hX (by positivity)
  have htle : |(t : ℚ)| ≤ 3 ^ (Hmax r + dd) * Wq (2 * r) Q := by
    rw [htq, abs_mul, abs_of_pos (by positivity)]
    calc (3 : ℚ) ^ Hmax r * |(truncProd (3 * r) Q).eval zz|
        ≤ 3 ^ Hmax r * (2 * Wq (2 * r) Q) := mul_le_mul_of_nonneg_left hP (by positivity)
      _ ≤ 3 ^ Hmax r * (3 ^ dd * Wq (2 * r) Q) := by
          apply mul_le_mul_of_nonneg_left _ (by positivity)
          apply mul_le_mul_of_nonneg_right _ hWnn
          unfold dd; norm_num
      _ = 3 ^ (Hmax r + dd) * Wq (2 * r) Q := by rw [pow_add]; ring
  have hexp : Hmax r + dd = (Gex r - 1) + (2 * r * (3 * r + dd + 1) + 1) := by
    have h1 := Gex_add hr
    have h2 := HQ_add hr
    omega
  have hc : ((3 : ℚ) ^ (Gex r - 1)) ≤ ((g0 : ℤ) : ℚ) := by
    have h1 := Int.le_of_dvd hgpos hg3
    exact_mod_cast h1
  have hcpos : (0 : ℚ) < 3 ^ (Gex r - 1) := by positivity
  have hAb : |(A : ℚ)| ≤ 3 ^ (2 * r * (3 * r + dd + 1) + 1) * Wq (2 * r) Q := by
    refine bound_cancel (Y := Araw r a) (g0 := (g0 : ℤ)) (c := 3 ^ (Gex r - 1)) hAA hgpos hc hcpos ?_
    rw [← mul_assoc, ← pow_add, ← hexp]
    exact hAle
  have hBb : |(B : ℚ)| ≤ 3 ^ (2 * r * (3 * r + dd + 1) + 1) * Wq (2 * r) Q := by
    refine bound_cancel (Y := t) (g0 := (g0 : ℤ)) (c := 3 ^ (Gex r - 1)) htB hgpos hc hcpos ?_
    rw [← mul_assoc, ← pow_add, ← hexp]
    exact htle
  have hmaxq : (((max |A| |B| : ℤ)) : ℚ) ≤ 3 ^ (2 * r * (3 * r + dd + 1) + 1) * Wq (2 * r) Q := by
    have : (((max |A| |B| : ℤ)) : ℚ) = max |(A : ℚ)| |(B : ℚ)| := by push_cast; rfl
    rw [this]
    exact max_le hAb hBb
  have hmaxr : ((max |A| |B| : ℤ) : ℝ) ≤ (3 : ℝ) ^ (2 * r * (3 * r + dd + 1) + 1) * Wsum r a := by
    have := (Rat.cast_le (K := ℝ)).2 hmaxq
    simp only [Rat.cast_mul, Rat.cast_pow, Rat.cast_ofNat, Rat.cast_intCast] at this
    exact this
  refine ⟨hmaxr, ?_⟩
  intro u0 hu
  have hgq : (g0 : ℚ) ≠ 0 := by exact_mod_cast hg0pos.ne'
  have hv0 : padicValNat 2 g0 = 0 := by
    apply padicValNat.eq_zero_of_not_dvd
    intro h
    obtain ⟨k, hk⟩ := hoddg
    obtain ⟨c, hc⟩ := h
    omega
  have hθ := theta_dv (m := 3 * r) (n := 2 * r) (T := 0) (Q := Q) (by omega) (by omega) hGood0 hu
  rw [Nat.sub_zero] at hθ
  have hAAq : (Araw r a : ℚ) = (g0 : ℚ) * A := by exact_mod_cast hAA
  have htBq : (t : ℚ) = (g0 : ℚ) * B := by exact_mod_cast htB
  have h1 : Dv ((Eex (3 * r) (2 * r) : ℤ) - ((0 : ℕ) : ℤ) * (((3 * r : ℕ) : ℤ) + dd + 2))
      ((g0 : ℚ) * ((A * u0 + B : ℤ) : ℚ)) := by
    have e : (g0 : ℚ) * ((A * u0 + B : ℤ) : ℚ)
        = ((3 : ℚ) ^ dd * Q.eval zz * u0 + (truncProd (3 * r) Q).eval zz) * 3 ^ Hmax r := by
      push_cast
      rw [pow_add] at hAq
      linear_combination (u0 : ℚ) * hAAq.symm + htBq.symm + (u0 : ℚ) * hAq + htq
    rw [e]
    exact Dv_mul_three_pow hθ _
  have h2 := Dv_cancel (norm_nat_two g0 hg0pos.ne') h1
  have h3 : Dv ((Eex (3 * r) (2 * r) : ℤ)) (((A * u0 + B : ℤ)) : ℚ) :=
    Dv_mono (by rw [hv0]; simp) h2
  refine ⟨v2Ge_of_Dv h3, ?_⟩
  -- the logarithmic form
  have hM1 : (1 : ℝ) ≤ ((max |A| |B| : ℤ) : ℝ) := by
    have hB0 : B ≠ 0 := by
      have := hnz 0
      simpa using this
    have : (1 : ℤ) ≤ max |A| |B| := le_trans (Int.one_le_abs hB0) (le_max_right _ _)
    exact_mod_cast this
  have hW0 : 0 < Wsum r a := by
    by_contra hW
    push Not at hW
    have : (3 : ℝ) ^ (2 * r * (3 * r + dd + 1) + 1) * Wsum r a ≤ 0 :=
      mul_nonpos_of_nonneg_of_nonpos (by positivity) hW
    linarith
  have hlog : Real.logb 2 ((max |A| |B| : ℤ) : ℝ)
      ≤ Real.logb 2 ((3 : ℝ) ^ (2 * r * (3 * r + dd + 1) + 1) * Wsum r a) :=
    Real.logb_le_logb_of_le (by norm_num) (by linarith) hmaxr
  rw [Real.logb_mul (by positivity) hW0.ne', Real.logb_pow] at hlog
  unfold alpha
  push_cast at hlog ⊢
  linarith

/-- The claim: `G > 0`, `Xi_r` is nonempty, and every member has the guarded primitive pair. -/
theorem claim : statement := by
  intro r hr
  exact ⟨Gex_pos hr, exists_Xi hr, fun a ha => Result_of_Xi hr ha⟩

end Collatz.L11697
