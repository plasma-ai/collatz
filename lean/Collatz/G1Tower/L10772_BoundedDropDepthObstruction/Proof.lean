/-
Collatz/G1Tower/L10772_BoundedDropDepthObstruction/Proof.lean -- proof of
claim L10772.

Wiki claim: wiki/theory/g1_tower/L10772_bounded_drop_depth_obstruction (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Run coordinates: `y_i = B m_i + s` with `B = Q - A`, the identity
  `2^(K_i) (y_(i+1) - s) = Q y_i - s A` (`yy_rel`), divisibility
  `A ∣ y_i`, floor letters `A y_(i+1) = Q y_i` (`floor_step`) and drop
  letters `2 y_(i+1) <= Q (y_i / A) + s` (`drop_step`).
* Run sizes: from a position, through its floor letters to the next
  drop, `y_i >= A^r` and `A^r y_(i+r) <= Q^r y_i` (`run_size`); this is
  the integer-lattice size implication of the card.
* The drop-to-drop chain (`chain`, `chain_covers`): R consecutive runs
  from just after a drop cover one full period, by the window count of
  drops (`window_count`); with the two inequalities of `run_size` it
  gives the logarithmic climb bound and the period bound
  `t < M(t) (sum rho^j) / h` (`period_bound`).
* The product identity in positional form: summing the per-letter
  identity over one period, the floor letters contribute nothing and
  `(N - d t theta) ln 2` equals the sum of the drop defects `dlt`
  (`sum_ident`); each drop defect is bounded by `1/(y - (s+1)/2)`
  (`dlt_drop`, `delta_real_bound`).
* The effective measure of L328 at `q = d t` (`rhin`) forces a drop with
  small `y_(i+1)` (`key_drop`), giving the size bounds and `R >= 1`
  (`dropCount_pos`, `part_a`).
* Bounded drops: the period bound is inverted by the exchange inequality
  `tbound` (if `T` satisfies the base and derivative tests then
  `t < T`); with `T = d^(R+2)` and the exponential-versus-polynomial
  comparison `exp_dom` this bounds `d` (`part_b`).
* Certificates: the tuples of the certificate page, checked by kernel
  arithmetic (`CertOK`, `certData_ok`), and the monotone tail
  (`tailQ`, `ratio_le_three`, `cert_exclusion`) exclude every
  `d >= d0` (`table_exclusion`, `two_drop_exclusion`).
-/
import Collatz.G1Tower.L10772_BoundedDropDepthObstruction.Statement
import Collatz.G1Tower.L328_Rhin87EffectiveMeasure.Proof

namespace Collatz.L10772

section Algebra

variable {d h t i : ℕ} {s : ℤ} {m K : ℕ → ℕ}

/-- `B = Q - A`. -/
def Bq (d h : ℕ) : ℤ := 3 ^ d - 2 ^ h

/-- `y_i = B m_i + s`. -/
def yy (d h : ℕ) (s : ℤ) (m : ℕ → ℕ) (i : ℕ) : ℤ := Bq d h * m i + s

/-- `w_i = y_i / A`. -/
def ww (d h : ℕ) (s : ℤ) (m : ℕ → ℕ) (i : ℕ) : ℤ := yy d h s m i / 2 ^ h

lemma Bq_pos (hA : Admissible d h s) : 0 < Bq d h := by
  obtain ⟨_, _, h3, _⟩ := hA
  unfold Bq; linarith

lemma yy_pos (hA : Admissible d h s) (hm : 0 < m i) : 1 ≤ yy d h s m i := by
  obtain ⟨_, _, h3, hs⟩ := hA
  have hm' : (1 : ℤ) ≤ m i := by exact_mod_cast hm
  unfold yy Bq at *
  rcases hs with rfl | ⟨rfl, h2⟩ <;> nlinarith

lemma yy_rel (hcyc : (2 : ℤ) ^ K i * (m (i + 1) : ℤ) = 3 ^ d * (m i : ℤ) + s) :
    (2 : ℤ) ^ K i * (yy d h s m (i + 1) - s) = 3 ^ d * yy d h s m i - s * 2 ^ h := by
  unfold yy Bq
  linear_combination (3 ^ d - 2 ^ h : ℤ) * hcyc

lemma isCoprime_pow (a b : ℕ) : IsCoprime ((2 : ℤ) ^ a) ((3 : ℤ) ^ b) := by
  have : IsCoprime (2 : ℤ) 3 := by
    rw [Int.isCoprime_iff_gcd_eq_one]; norm_num
  exact this.pow

lemma two_pow_dvd_yy (hK : h ≤ K i) (y y' : ℤ)
    (hr : (2 : ℤ) ^ K i * (y' - s) = 3 ^ d * y - s * 2 ^ h) : (2 : ℤ) ^ h ∣ y := by
  have h1 : (2 : ℤ) ^ h ∣ 3 ^ d * y := by
    have : 3 ^ d * y = 2 ^ K i * (y' - s) + s * 2 ^ h := by linarith
    rw [this]
    exact dvd_add (Dvd.dvd.mul_right (pow_dvd_pow _ hK) _) (Dvd.intro_left _ rfl)
  exact (isCoprime_pow h d).dvd_of_dvd_mul_left h1

lemma yy_dvd (hcyc : (2 : ℤ) ^ K i * (m (i + 1) : ℤ) = 3 ^ d * (m i : ℤ) + s)
    (hK : h ≤ K i) : (2 : ℤ) ^ h ∣ yy d h s m i :=
  two_pow_dvd_yy hK _ (yy d h s m (i + 1)) (yy_rel hcyc)

lemma ww_mul (hdv : (2 : ℤ) ^ h ∣ yy d h s m i) : 2 ^ h * ww d h s m i = yy d h s m i :=
  Int.mul_ediv_cancel' hdv

end Algebra

section Algebra

variable {d h t i : ℕ} {s : ℤ} {m K : ℕ → ℕ}

lemma IsCycle.per_m (hC : IsCycle d h t s m K) (i : ℕ) : m (i + t) = m i := hC.2.1 i
lemma IsCycle.per_K (hC : IsCycle d h t s m K) (i : ℕ) : K (i + t) = K i := hC.2.2.1 i
lemma IsCycle.pos_m (hC : IsCycle d h t s m K) (i : ℕ) : 0 < m i := (hC.2.2.2.1 i).1
lemma IsCycle.ge_K (hC : IsCycle d h t s m K) (i : ℕ) : h ≤ K i := hC.2.2.2.2.1 i
lemma IsCycle.eqn (hC : IsCycle d h t s m K) (i : ℕ) :
    (2 : ℤ) ^ K i * (m (i + 1) : ℤ) = 3 ^ d * (m i : ℤ) + s := hC.2.2.2.2.2 i

lemma yy_per (hC : IsCycle d h t s m K) (i : ℕ) : yy d h s m (i + t) = yy d h s m i := by
  unfold yy; rw [hC.per_m]

lemma yy_dvd' (hC : IsCycle d h t s m K) (i : ℕ) : (2 : ℤ) ^ h ∣ yy d h s m i :=
  yy_dvd (hC.eqn i) (hC.ge_K i)

lemma ww_pos (hA : Admissible d h s) (hC : IsCycle d h t s m K) (i : ℕ) :
    1 ≤ ww d h s m i := by
  have h1 := yy_pos hA (hC.pos_m i)
  have h2 := ww_mul (yy_dvd' hC i)
  have : (0 : ℤ) < 2 ^ h := by positivity
  by_contra hcon
  have : ww d h s m i ≤ 0 := by omega
  nlinarith

/-- A floor letter: `2^h y_(i+1) = 3^d y_i`. -/
lemma floor_step (hC : IsCycle d h t s m K) (hf : K i = h) :
    (2 : ℤ) ^ h * yy d h s m (i + 1) = 3 ^ d * yy d h s m i := by
  have := yy_rel (h := h) (s := s) (hC.eqn i)
  rw [hf] at this
  linarith

/-- A drop letter: `2 y_(i+1) <= 3^d w_i + s`. -/
lemma drop_step (hA : Admissible d h s) (hC : IsCycle d h t s m K) (hf : h < K i) :
    2 * yy d h s m (i + 1) ≤ 3 ^ d * ww d h s m i + s := by
  have hr := yy_rel (h := h) (s := s) (hC.eqn i)
  have hw := ww_mul (yy_dvd' hC i)
  have hy' := yy_pos hA (hC.pos_m (i + 1))
  obtain ⟨e, he⟩ : ∃ e, K i = h + (e + 1) := ⟨K i - h - 1, by omega⟩
  rw [he, pow_add, ← hw] at hr
  have h2 : (2 : ℤ) ^ h ≠ 0 := by positivity
  have hr2 : (2 : ℤ) ^ (e + 1) * (yy d h s m (i + 1) - s) = 3 ^ d * ww d h s m i - s := by
    apply mul_left_cancel₀ h2
    linear_combination hr
  have hpos : 0 < yy d h s m (i + 1) - s := by
    unfold yy Bq
    have := Bq_pos hA
    have hm := hC.pos_m (i + 1)
    have hm' : (1 : ℤ) ≤ m (i + 1) := by exact_mod_cast hm
    unfold Bq at this
    nlinarith
  have h4 : (2 : ℤ) ≤ 2 ^ (e + 1) := by
    calc (2 : ℤ) = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ (e + 1) := pow_le_pow_right₀ (by norm_num) (by omega)
  nlinarith

lemma run_floor (hC : IsCycle d h t s m K) (n : ℕ)
    (hf : ∀ j < n, K (i + j) = h) :
    ((2 : ℤ) ^ h) ^ n * yy d h s m (i + n) = ((3 : ℤ) ^ d) ^ n * yy d h s m i := by
  induction n with
  | zero => simp
  | succ n ih =>
    have ih' := ih (fun j hj => hf j (by omega))
    have hs := floor_step (s := s) (m := m) (i := i + n) hC (hf n (by omega))
    rw [← add_assoc]
    linear_combination ((2 : ℤ) ^ h) ^ n * hs + (3 : ℤ) ^ d * ih'

lemma run_size (hA : Admissible d h s) (hC : IsCycle d h t s m K) (k : ℕ)
    (hf : ∀ j < k, K (i + j) = h) (hd : h < K (i + k)) :
    ((2 : ℤ) ^ h) ^ (k + 1) ≤ yy d h s m i ∧
      ((2 : ℤ) ^ h) ^ (k + 1) * yy d h s m (i + k + 1) ≤
        ((3 : ℤ) ^ d) ^ (k + 1) * yy d h s m i := by
  have hrun := run_floor (s := s) (m := m) (i := i) hC k hf
  have hwi := ww_mul (yy_dvd' hC i)
  have hwp := ww_mul (yy_dvd' hC (i + k))
  have hA0 : (0 : ℤ) < 2 ^ h := by positivity
  have hAk : (0 : ℤ) < (2 ^ h) ^ k := by positivity
  have h1 : ((2 : ℤ) ^ h) ^ k * ww d h s m (i + k) = ((3 : ℤ) ^ d) ^ k * ww d h s m i := by
    apply mul_left_cancel₀ hA0.ne'
    rw [← hwi] at hrun
    rw [← hwp] at hrun
    linear_combination hrun
  have hcop : IsCoprime (((2 : ℤ) ^ h) ^ k) (((3 : ℤ) ^ d) ^ k) :=
    (isCoprime_pow h d).pow
  have hdv : ((2 : ℤ) ^ h) ^ k ∣ ww d h s m i := by
    apply hcop.dvd_of_dvd_mul_left
    exact ⟨ww d h s m (i + k), by linear_combination (-1 : ℤ) * h1⟩
  obtain ⟨c, hc⟩ := hdv
  have hwi1 := ww_pos hA hC i
  have hwp1 := ww_pos hA hC (i + k)
  have hc1 : 1 ≤ c := by
    by_contra hcon
    have : c ≤ 0 := by omega
    rw [hc] at hwi1
    nlinarith
  have hwge : ((2 : ℤ) ^ h) ^ k ≤ ww d h s m i := by
    rw [hc]; nlinarith
  refine ⟨?_, ?_⟩
  · rw [pow_succ, mul_comm, ← hwi]
    exact mul_le_mul_of_nonneg_left hwge hA0.le
  · have hds := drop_step hA hC hd
    have hQ : (3 : ℤ) ≤ 3 ^ d := by
      obtain ⟨hd1, _⟩ := hA
      calc (3 : ℤ) = 3 ^ 1 := by norm_num
        _ ≤ 3 ^ d := pow_le_pow_right₀ (by norm_num) hd1
    have hsle : s ≤ 1 := by
      obtain ⟨_, _, _, hs⟩ := hA
      rcases hs with rfl | ⟨rfl, _⟩ <;> norm_num
    have hy : yy d h s m (i + k + 1) ≤ 3 ^ d * ww d h s m (i + k) := by
      have : (1 : ℤ) ≤ 3 ^ d * ww d h s m (i + k) := by nlinarith
      linarith
    calc ((2 : ℤ) ^ h) ^ (k + 1) * yy d h s m (i + k + 1)
        ≤ ((2 : ℤ) ^ h) ^ (k + 1) * (3 ^ d * ww d h s m (i + k)) :=
          mul_le_mul_of_nonneg_left hy (by positivity)
      _ = ((3 : ℤ) ^ d) ^ (k + 1) * yy d h s m i := by
          rw [← hwi]
          have : ((2 : ℤ) ^ h) ^ k * ww d h s m (i + k) = ((3 : ℤ) ^ d) ^ k * ww d h s m i := h1
          calc ((2 : ℤ) ^ h) ^ (k + 1) * (3 ^ d * ww d h s m (i + k))
              = 2 ^ h * 3 ^ d * (((2 : ℤ) ^ h) ^ k * ww d h s m (i + k)) := by ring
            _ = 2 ^ h * 3 ^ d * (((3 : ℤ) ^ d) ^ k * ww d h s m i) := by rw [this]
            _ = _ := by ring

end Algebra

section Chain

variable {d h t i : ℕ} {s : ℤ} {m K : ℕ → ℕ}

lemma K_per_mul (hC : IsCycle d h t s m K) (i n : ℕ) : K (i + t * n) = K i := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.mul_succ, ← add_assoc, hC.per_K, ih]

lemma exists_drop (hC : IsCycle d h t s m K) (hR : 1 ≤ dropCount h t K) (i : ℕ) :
    ∃ k, h < K (i + k) := by
  obtain ⟨p, hp⟩ := Finset.card_pos.mp hR
  rw [Finset.mem_filter, Finset.mem_range] at hp
  have ht := hC.1
  refine ⟨p + t * i - i, ?_⟩
  have : i + (p + t * i - i) = p + t * i := by
    have : i ≤ t * i := Nat.le_mul_of_pos_left i ht
    omega
  rw [this, K_per_mul hC]
  exact hp.2

open Classical in
/-- The number of floor letters from `i` before the next drop. -/
noncomputable def kk (h : ℕ) (K : ℕ → ℕ) (i : ℕ) : ℕ :=
  if hex : ∃ k, h < K (i + k) then Nat.find hex else 0

lemma kk_spec (hC : IsCycle d h t s m K) (hex : ∃ k, h < K (i + k)) :
    (∀ j < kk h K i, K (i + j) = h) ∧ h < K (i + kk h K i) := by
  classical
  have hk : kk h K i = Nat.find hex := by
    unfold kk; simp [hex]
  rw [hk]
  refine ⟨fun j hj => ?_, Nat.find_spec hex⟩
  have := Nat.find_min hex hj
  have h2 := hC.ge_K (i + j)
  omega

/-- The run-start chain from `i0`. -/
noncomputable def chain (h : ℕ) (K : ℕ → ℕ) (i0 : ℕ) : ℕ → ℕ
  | 0 => i0
  | n + 1 => chain h K i0 n + kk h K (chain h K i0 n) + 1

lemma window_count (hC : IsCycle d h t s m K) (a : ℕ) :
    ((Finset.Ico a (a + t)).filter (fun i => h < K i)).card = dropCount h t K := by
  induction a with
  | zero =>
    unfold dropCount
    rw [Finset.range_eq_Ico, zero_add]
  | succ a ih =>
    rw [← ih]
    simp only [Finset.card_filter]
    have h1 := Finset.sum_eq_sum_Ico_succ_bot (show a < a + t by have := hC.1; omega)
      (fun i => if h < K i then 1 else 0)
    have h2 := Finset.sum_Ico_succ_top (show a + 1 ≤ a + t by have := hC.1; omega)
      (fun i => if h < K i then 1 else 0)
    have h3 : (a + 1 + t) = a + t + 1 := by omega
    rw [h3, h2, h1, hC.per_K a, add_comm a t]
    ring_nf

lemma chain_ge_start (i0 n : ℕ) : i0 ≤ chain h K i0 n := by
  induction n with
  | zero => simp [chain]
  | succ n ih => simp only [chain]; omega

lemma chain_count (hC : IsCycle d h t s m K) (hR : 1 ≤ dropCount h t K) (i0 n : ℕ) :
    n ≤ ((Finset.Ico i0 (chain h K i0 n)).filter (fun i => h < K i)).card := by
  induction n with
  | zero => simp
  | succ n ih =>
    set c := chain h K i0 n with hc
    have hex := exists_drop hC hR c
    obtain ⟨_, hd⟩ := kk_spec hC hex
    have hsub : insert (c + kk h K c) ((Finset.Ico i0 c).filter (fun i => h < K i)) ⊆
        (Finset.Ico i0 (chain h K i0 (n + 1))).filter (fun i => h < K i) := by
      intro x hx
      rw [Finset.mem_insert] at hx
      have hc0 := chain_ge_start (h := h) (K := K) i0 n
      simp only [chain, ← hc]
      rcases hx with rfl | hx
      · rw [Finset.mem_filter, Finset.mem_Ico]; refine ⟨⟨by omega, by omega⟩, hd⟩
      · rw [Finset.mem_filter, Finset.mem_Ico] at hx ⊢
        exact ⟨⟨hx.1.1, by omega⟩, hx.2⟩
    have hnot : c + kk h K c ∉ (Finset.Ico i0 c).filter (fun i => h < K i) := by
      simp only [Finset.mem_filter, Finset.mem_Ico]; omega
    have := Finset.card_le_card hsub
    rw [Finset.card_insert_of_notMem hnot] at this
    omega

lemma chain_covers (hC : IsCycle d h t s m K) (hR : 1 ≤ dropCount h t K) (p : ℕ)
    (hp : h < K p) : p + 1 + t ≤ chain h K (p + 1) (dropCount h t K) := by
  by_contra hcon
  push Not at hcon
  have hcnt := chain_count hC hR (p + 1) (dropCount h t K)
  have hsub : insert (p + t) (((Finset.Ico (p + 1) (chain h K (p + 1) (dropCount h t K)))).filter
      (fun i => h < K i)) ⊆ (Finset.Ico (p + 1) (p + 1 + t)).filter (fun i => h < K i) := by
    intro x hx
    rw [Finset.mem_insert] at hx
    rcases hx with rfl | hx
    · rw [Finset.mem_filter, Finset.mem_Ico]
      refine ⟨⟨by have := hC.1; omega, by have := hC.1; omega⟩, ?_⟩
      rw [hC.per_K p]; exact hp
    · rw [Finset.mem_filter, Finset.mem_Ico] at hx ⊢
      exact ⟨⟨hx.1.1, by omega⟩, hx.2⟩
  have hnot : p + t ∉ ((Finset.Ico (p + 1) (chain h K (p + 1) (dropCount h t K)))).filter
      (fun i => h < K i) := by
    simp only [Finset.mem_filter, Finset.mem_Ico]; omega
  have := Finset.card_le_card hsub
  rw [Finset.card_insert_of_notMem hnot, window_count hC] at this
  omega

end Chain

section Period

variable {d h t : ℕ} {s : ℤ} {m K : ℕ → ℕ}

lemma logb_three_pow (d : ℕ) : Real.logb 2 ((3 : ℝ) ^ d) = d * theta := by
  rw [Real.logb_pow]; rfl

lemma logb_two_pow (n : ℕ) : Real.logb 2 ((2 : ℝ) ^ n) = n := by
  rw [Real.logb_pow, Real.logb_self_eq_one (by norm_num), mul_one]

lemma theta_pos : 0 < theta := Real.logb_pos (by norm_num) (by norm_num)

lemma h_lt_dtheta (hA : Admissible d h s) : (h : ℝ) < d * theta := by
  obtain ⟨_, _, h3, _⟩ := hA
  have h4 : ((2 : ℝ)) ^ h < 3 ^ d := by exact_mod_cast h3
  have := Real.logb_lt_logb (b := 2) (by norm_num) (by positivity) h4
  rwa [logb_two_pow, logb_three_pow] at this

lemma step_real (hA : Admissible d h s) (hC : IsCycle d h t s m K) (i : ℕ)
    (hex : ∃ k, h < K (i + k)) :
    (h : ℝ) * ((kk h K i + 1 : ℕ) : ℝ) ≤ Real.logb 2 (yy d h s m i : ℝ) ∧
      Real.logb 2 (yy d h s m (i + kk h K i + 1) : ℝ) ≤
        Real.logb 2 (yy d h s m i : ℝ) + ((kk h K i + 1 : ℕ) : ℝ) * (d * theta - h) := by
  obtain ⟨hf, hd⟩ := kk_spec hC hex
  obtain ⟨ha, hb⟩ := run_size hA hC (kk h K i) hf hd
  have hy := yy_pos hA (hC.pos_m i)
  have hy' := yy_pos hA (hC.pos_m (i + kk h K i + 1))
  have hyR : (0 : ℝ) < (yy d h s m i : ℝ) := by exact_mod_cast hy
  have hyR' : (0 : ℝ) < (yy d h s m (i + kk h K i + 1) : ℝ) := by exact_mod_cast hy'
  have haR : ((2 : ℝ) ^ h) ^ (kk h K i + 1) ≤ (yy d h s m i : ℝ) := by exact_mod_cast ha
  have hbR : ((2 : ℝ) ^ h) ^ (kk h K i + 1) * (yy d h s m (i + kk h K i + 1) : ℝ) ≤
      ((3 : ℝ) ^ d) ^ (kk h K i + 1) * (yy d h s m i : ℝ) := by exact_mod_cast hb
  set r := kk h K i + 1 with hr
  have e1 : Real.logb 2 (((2 : ℝ) ^ h) ^ r) = h * r := by
    rw [← pow_mul, mul_comm, pow_mul, Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one (by norm_num)]
    ring
  have e2 : Real.logb 2 (((3 : ℝ) ^ d) ^ r) = r * (d * theta) := by
    rw [Real.logb_pow, logb_three_pow]
  refine ⟨?_, ?_⟩
  · rw [← e1]
    exact (Real.logb_le_logb (by norm_num) (by positivity) hyR).mpr haR
  · have := (Real.logb_le_logb (b := 2) (by norm_num) (by positivity) (by positivity)).mpr hbR
    rw [Real.logb_mul (by positivity) hyR'.ne', Real.logb_mul (by positivity) hyR.ne', e1, e2] at this
    linarith

lemma chain_sum (h : ℕ) (K : ℕ → ℕ) (i0 n : ℕ) :
    chain h K i0 n = i0 + ∑ j ∈ Finset.range n, (kk h K (chain h K i0 j) + 1) := by
  induction n with
  | zero => simp [chain]
  | succ n ih => rw [Finset.sum_range_succ, ← add_assoc, ← ih]; simp only [chain]; omega

lemma period_bound (hA : Admissible d h s) (hC : IsCycle d h t s m K)
    (hR : 1 ≤ dropCount h t K) (p : ℕ) (hp : h < K p) (Mv : ℝ)
    (hY : Real.logb 2 (yy d h s m (p + 1) : ℝ) < Mv) :
    (t : ℝ) < Mv * (∑ j ∈ Finset.range (dropCount h t K), rho d h ^ j) / h := by
  have hh : (0 : ℝ) < h := by exact_mod_cast hA.2.1
  have hdt := h_lt_dtheta hA
  have hρ : 0 ≤ rho d h := by
    unfold rho; have := theta_pos; positivity
  set c := chain h K (p + 1) with hc
  set R := dropCount h t K with hRdef
  set Y : ℕ → ℝ := fun n => Real.logb 2 (yy d h s m (c n) : ℝ) with hYdef
  set r : ℕ → ℕ := fun n => kk h K (c n) + 1 with hrdef
  have hstep : ∀ n, (h : ℝ) * (r n : ℝ) ≤ Y n ∧
      Y (n + 1) ≤ Y n + (r n : ℝ) * (d * theta - h) := by
    intro n
    have := step_real hA hC (c n) (exists_drop hC hR (c n))
    have hn : c (n + 1) = c n + kk h K (c n) + 1 := rfl
    simp only [hYdef, hrdef, hn]
    exact this
  have hrho : ∀ n, Y (n + 1) ≤ rho d h * Y n := by
    intro n
    obtain ⟨h1, h2⟩ := hstep n
    have h3 : (r n : ℝ) ≤ Y n / h := by rw [le_div_iff₀ hh]; linarith
    have h4 : (r n : ℝ) * (d * theta - h) ≤ Y n / h * (d * theta - h) :=
      mul_le_mul_of_nonneg_right h3 (by linarith)
    have h5 : rho d h * Y n = Y n + Y n / h * (d * theta - h) := by
      unfold rho; field_simp; ring
    linarith
  have hpow : ∀ n, Y n ≤ rho d h ^ n * Y 0 := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      calc Y (n + 1) ≤ rho d h * Y n := hrho n
        _ ≤ rho d h * (rho d h ^ n * Y 0) := mul_le_mul_of_nonneg_left ih hρ
        _ = rho d h ^ (n + 1) * Y 0 := by ring
  have hY0 : Y 0 < Mv := by simpa [hYdef, hc, chain] using hY
  have hcov := chain_covers hC hR p hp
  have hsum : c R = (p + 1) + ∑ j ∈ Finset.range R, (kk h K (c j) + 1) := chain_sum h K (p + 1) R
  have hcov' : p + 1 + t ≤ c R := hcov
  rw [hsum] at hcov'
  have ht : (t : ℝ) ≤ ∑ j ∈ Finset.range R, (r j : ℝ) := by
    have : t ≤ ∑ j ∈ Finset.range R, r j := by simp only [hrdef]; omega
    exact_mod_cast this
  have hne : (Finset.range R).Nonempty := Finset.nonempty_range_iff.mpr (by omega)
  have hrh : ∀ j, (r j : ℝ) ≤ rho d h ^ j * Y 0 / h := by
    intro j
    rw [le_div_iff₀ hh]
    have := (hstep j).1
    have := hpow j
    nlinarith
  calc (t : ℝ) ≤ ∑ j ∈ Finset.range R, (r j : ℝ) := ht
    _ ≤ ∑ j ∈ Finset.range R, rho d h ^ j * Y 0 / h := Finset.sum_le_sum (fun j _ => hrh j)
    _ < ∑ j ∈ Finset.range R, rho d h ^ j * Mv / h := by
        apply Finset.sum_lt_sum_of_nonempty hne
        intro j _
        have : 0 < rho d h ^ j := by
          have : 0 < rho d h := by
            unfold rho
            have : (0 : ℝ) < d * theta := by linarith
            exact div_pos this hh
          positivity
        exact div_lt_div_of_pos_right (mul_lt_mul_of_pos_left hY0 this) hh
    _ = Mv * (∑ j ∈ Finset.range R, rho d h ^ j) / h := by
        rw [← Finset.sum_div, Finset.mul_sum]
        congr 1
        apply Finset.sum_congr rfl; intro j _; ring

end Period

section Delta

lemma delta_real_bound {X y s : ℝ} (hs : s = 1 ∨ s = -1) (hy : 0 < y - s) (hy0 : 0 < y)
    (hX : 2 * y ≤ X + s) :
    |Real.log (X - s) - Real.log X - Real.log (y - s) + Real.log y| ≤
      1 / (y - (s + 1) / 2) := by
  rcases hs with rfl | rfl
  · have hy1 : 1 < y := by linarith
    have hXy : y < X := by linarith
    have hX1 : 0 < X - 1 := by linarith
    have hX0 : 0 < X := by linarith
    have h1 : Real.log (X * (y - 1)) < Real.log ((X - 1) * y) := by
      apply Real.log_lt_log (by nlinarith)
      nlinarith
    rw [Real.log_mul hX0.ne' (by linarith), Real.log_mul hX1.ne' hy0.ne'] at h1
    have h2 : Real.log (X - 1) < Real.log X := Real.log_lt_log hX1 (by linarith)
    have h3 : Real.log (y / (y - 1)) ≤ y / (y - 1) - 1 :=
      Real.log_le_sub_one_of_pos (div_pos hy0 (by linarith))
    rw [Real.log_div hy0.ne' (by linarith)] at h3
    have hne : y - 1 ≠ 0 := by linarith
    have h4 : y / (y - 1) - 1 = 1 / (y - (1 + 1) / 2) := by
      rw [show y - (1 + 1) / 2 = y - 1 by ring]
      field_simp; ring
    rw [abs_le]
    constructor
    · have : 0 ≤ 1 / (y - (1 + 1) / 2) := by
        apply div_nonneg zero_le_one; linarith
      linarith
    · linarith
  · simp only [sub_neg_eq_add] at hy ⊢
    have hy1 : 0 < y + 1 := by linarith
    have hXy : y < X := by linarith
    have hX0 : 0 < X := by linarith
    have h1 : Real.log ((X + 1) * y) < Real.log (X * (y + 1)) := by
      apply Real.log_lt_log (by nlinarith)
      nlinarith
    rw [Real.log_mul hX0.ne' hy1.ne', Real.log_mul (by linarith) hy0.ne'] at h1
    have h2 : Real.log X < Real.log (X + 1) := Real.log_lt_log hX0 (by linarith)
    have h3 : Real.log ((y + 1) / y) ≤ (y + 1) / y - 1 :=
      Real.log_le_sub_one_of_pos (div_pos hy1 hy0)
    rw [Real.log_div hy1.ne' hy0.ne'] at h3
    have h4 : (y + 1) / y - 1 = 1 / (y - (-1 + 1) / 2) := by
      rw [show y - (-1 + 1) / 2 = y by ring]
      field_simp; ring
    rw [abs_le]
    constructor
    · linarith
    · linarith

end Delta

section LogSum

variable {d h t i : ℕ} {s : ℤ} {m K : ℕ → ℕ}

/-- The per-letter logarithmic defect. -/
noncomputable def dlt (d h : ℕ) (s : ℤ) (m : ℕ → ℕ) (i : ℕ) : ℝ :=
  Real.log ((3 : ℝ) ^ d * (yy d h s m i : ℝ) - s * 2 ^ h) -
    Real.log ((3 : ℝ) ^ d * (yy d h s m i : ℝ)) -
    Real.log ((yy d h s m (i + 1) : ℝ) - s) + Real.log (yy d h s m (i + 1) : ℝ)

lemma yy_sub_pos (hA : Admissible d h s) (hC : IsCycle d h t s m K) (i : ℕ) :
    (0 : ℝ) < (yy d h s m i : ℝ) - s := by
  have h1 := Bq_pos hA
  have h2 := hC.pos_m i
  have : (0 : ℤ) < yy d h s m i - s := by
    unfold yy; have : (0 : ℤ) < m i := by exact_mod_cast h2
    nlinarith
  exact_mod_cast this

lemma rel_real (hC : IsCycle d h t s m K) (i : ℕ) :
    (2 : ℝ) ^ K i * ((yy d h s m (i + 1) : ℝ) - s) =
      3 ^ d * (yy d h s m i : ℝ) - s * 2 ^ h := by
  have := yy_rel (h := h) (s := s) (hC.eqn i)
  exact_mod_cast this

lemma dlt_identity (hA : Admissible d h s) (hC : IsCycle d h t s m K) (i : ℕ) :
    (K i : ℝ) * Real.log 2 + Real.log (yy d h s m (i + 1) : ℝ) =
      d * Real.log 3 + Real.log (yy d h s m i : ℝ) + dlt d h s m i := by
  have hy := yy_pos hA (hC.pos_m i)
  have hyR : (0 : ℝ) < (yy d h s m i : ℝ) := by exact_mod_cast hy
  have hp := yy_sub_pos hA hC (i + 1)
  have hr := rel_real hC i
  have e1 : Real.log ((3 : ℝ) ^ d * (yy d h s m i : ℝ) - s * 2 ^ h) =
      K i * Real.log 2 + Real.log ((yy d h s m (i + 1) : ℝ) - s) := by
    rw [← hr, Real.log_mul (by positivity) hp.ne', Real.log_pow]
  have e2 : Real.log ((3 : ℝ) ^ d * (yy d h s m i : ℝ)) =
      d * Real.log 3 + Real.log (yy d h s m i : ℝ) := by
    rw [Real.log_mul (by positivity) hyR.ne', Real.log_pow]
  unfold dlt
  rw [e1, e2]
  ring

lemma dlt_floor (hA : Admissible d h s) (hC : IsCycle d h t s m K) (hf : K i = h) :
    dlt d h s m i = 0 := by
  have hy' := yy_pos hA (hC.pos_m (i + 1))
  have hyR' : (0 : ℝ) < (yy d h s m (i + 1) : ℝ) := by exact_mod_cast hy'
  have hp := yy_sub_pos hA hC (i + 1)
  have hr := rel_real hC i
  rw [hf] at hr
  have hfl : (2 : ℝ) ^ h * (yy d h s m (i + 1) : ℝ) = 3 ^ d * (yy d h s m i : ℝ) := by
    have := floor_step (s := s) (m := m) hC hf
    exact_mod_cast this
  have e1 : (3 : ℝ) ^ d * (yy d h s m i : ℝ) - s * 2 ^ h =
      2 ^ h * ((yy d h s m (i + 1) : ℝ) - s) := by linarith
  unfold dlt
  rw [e1, ← hfl, Real.log_mul (by positivity) hp.ne', Real.log_mul (by positivity) hyR'.ne']
  ring

end LogSum

section LogSum2

variable {d h t i : ℕ} {s : ℤ} {m K : ℕ → ℕ}

lemma s_cases (hA : Admissible d h s) : (s : ℝ) = 1 ∨ (s : ℝ) = -1 := by
  obtain ⟨_, _, _, hs⟩ := hA
  rcases hs with rfl | ⟨rfl, _⟩
  · left; norm_num
  · right; norm_num

lemma dlt_drop (hA : Admissible d h s) (hC : IsCycle d h t s m K) (hf : h < K i) :
    |dlt d h s m i| ≤ 1 / ((yy d h s m (i + 1) : ℝ) - ((s : ℝ) + 1) / 2) := by
  have hy := yy_pos hA (hC.pos_m i)
  have hy' := yy_pos hA (hC.pos_m (i + 1))
  have hyR' : (0 : ℝ) < (yy d h s m (i + 1) : ℝ) := by exact_mod_cast hy'
  have hp := yy_sub_pos hA hC (i + 1)
  have hw := ww_mul (yy_dvd' hC i)
  have hw1 := ww_pos hA hC i
  have hds := drop_step hA hC hf
  have hdsR : 2 * (yy d h s m (i + 1) : ℝ) ≤ (3 : ℝ) ^ d * (ww d h s m i : ℝ) + s := by
    exact_mod_cast hds
  have hwR : (1 : ℝ) ≤ (ww d h s m i : ℝ) := by exact_mod_cast hw1
  have hQ : (3 : ℝ) ≤ 3 ^ d := by
    obtain ⟨hd1, _⟩ := hA
    calc (3 : ℝ) = 3 ^ 1 := by norm_num
      _ ≤ 3 ^ d := pow_le_pow_right₀ (by norm_num) hd1
  have hX3 : (3 : ℝ) ≤ 3 ^ d * (ww d h s m i : ℝ) := by nlinarith
  have hs1 := s_cases hA
  have hsX : (s : ℝ) < 3 ^ d * (ww d h s m i : ℝ) := by rcases hs1 with h1 | h1 <;> rw [h1] <;> linarith
  have hA0 : (0 : ℝ) < 2 ^ h := by positivity
  have hwR2 : (2 : ℝ) ^ h * (ww d h s m i : ℝ) = (yy d h s m i : ℝ) := by exact_mod_cast hw
  have e1 : (3 : ℝ) ^ d * (yy d h s m i : ℝ) - s * 2 ^ h =
      2 ^ h * ((3 ^ d * (ww d h s m i : ℝ)) - s) := by rw [← hwR2]; ring
  have e2 : (3 : ℝ) ^ d * (yy d h s m i : ℝ) = 2 ^ h * (3 ^ d * (ww d h s m i : ℝ)) := by
    rw [← hwR2]; ring
  have := delta_real_bound (X := 3 ^ d * (ww d h s m i : ℝ)) (y := (yy d h s m (i + 1) : ℝ))
    hs1 hp hyR' hdsR
  unfold dlt
  rw [e1, e2, Real.log_mul hA0.ne' (by linarith), Real.log_mul hA0.ne' (by linarith)]
  convert this using 2
  ring

lemma sum_ident (hA : Admissible d h s) (hC : IsCycle d h t s m K) :
    ((∑ i ∈ Finset.range t, (K i : ℝ)) - d * t * theta) * Real.log 2 =
      ∑ i ∈ Finset.range t, dlt d h s m i := by
  have hsum : ∑ i ∈ Finset.range t, ((K i : ℝ) * Real.log 2 +
      Real.log (yy d h s m (i + 1) : ℝ)) =
      ∑ i ∈ Finset.range t, ((d : ℝ) * Real.log 3 + Real.log (yy d h s m i : ℝ) +
        dlt d h s m i) :=
    Finset.sum_congr rfl (fun i _ => dlt_identity hA hC i)
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.sum_mul] at hsum
  have hshift : ∑ i ∈ Finset.range t, Real.log (yy d h s m (i + 1) : ℝ) =
      ∑ i ∈ Finset.range t, Real.log (yy d h s m i : ℝ) := by
    have h1 := Finset.sum_range_succ (fun i => Real.log (yy d h s m i : ℝ)) t
    have h2 := Finset.sum_range_succ' (fun i => Real.log (yy d h s m i : ℝ)) t
    have h3 : Real.log (yy d h s m t : ℝ) = Real.log (yy d h s m 0 : ℝ) := by
      have := yy_per hC 0
      rw [zero_add] at this
      rw [this]
    linarith
  have hlog : Real.log 3 = theta * Real.log 2 := by
    unfold theta Real.logb
    have : Real.log 2 ≠ 0 := (Real.log_pos (by norm_num)).ne'
    field_simp
  simp only [Finset.sum_const, Finset.card_range, nsmul_eq_mul] at hsum
  rw [hlog] at hsum
  rw [sub_mul]
  nlinarith [hsum, hshift]

end LogSum2

section Key

variable {d h t : ℕ} {s : ℤ} {m K : ℕ → ℕ}

lemma rhin (N q : ℕ) (hq : 1 ≤ q) :
    1 / (360 * (q : ℝ) ^ alpha) < |(N : ℝ) - q * theta| := by
  have hm := Collatz.L328.claim.1 (N : ℤ) (q : ℤ) (by exact_mod_cast hq)
  simp only [Int.cast_natCast] at hm
  have hx : (0 : ℝ) < q := by exact_mod_cast hq
  have e : (q : ℝ) ^ (143 / 10 : ℝ) = (q : ℝ) ^ alpha * q := by
    rw [show (143 / 10 : ℝ) = alpha + 1 by unfold alpha; norm_num, Real.rpow_add hx, Real.rpow_one]
  rw [e] at hm
  have hpos : (0 : ℝ) < (q : ℝ) ^ alpha := Real.rpow_pos_of_pos hx _
  have h1 : |(N : ℝ) - q * theta| = q * |Collatz.L328.L3 - (N : ℝ) / q| := by
    rw [← abs_of_pos hx, ← abs_mul, abs_of_pos hx]
    rw [← abs_neg]
    congr 1
    unfold Collatz.L328.L3 theta
    field_simp
    ring
  rw [h1]
  have h2 : 1 / (360 * (q : ℝ) ^ alpha) = q * (1 / (360 * ((q : ℝ) ^ alpha * q))) := by
    field_simp
  rw [h2]
  exact mul_lt_mul_of_pos_left hm hx

lemma abs_N_bound (hA : Admissible d h s) (hC : IsCycle d h t s m K) :
    |((∑ i ∈ Finset.range t, (K i : ℝ)) - d * t * theta)| * Real.log 2 ≤
      ∑ i ∈ (Finset.range t).filter (fun i => h < K i),
        1 / ((yy d h s m (i + 1) : ℝ) - ((s : ℝ) + 1) / 2) := by
  have hl : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have h1 := sum_ident hA hC
  have h2 : ∑ i ∈ Finset.range t, dlt d h s m i =
      ∑ i ∈ (Finset.range t).filter (fun i => h < K i), dlt d h s m i := by
    symm
    apply Finset.sum_filter_of_ne
    intro i _ hne
    by_contra hcon
    exact hne (dlt_floor hA hC (le_antisymm (not_lt.mp hcon) (hC.ge_K i)))
  have h3 : |((∑ i ∈ Finset.range t, (K i : ℝ)) - d * t * theta)| * Real.log 2 =
      |((∑ i ∈ Finset.range t, (K i : ℝ)) - d * t * theta) * Real.log 2| := by
    rw [abs_mul, abs_of_pos hl]
  rw [h3, h1, h2]
  calc |∑ i ∈ (Finset.range t).filter (fun i => h < K i), dlt d h s m i|
      ≤ ∑ i ∈ (Finset.range t).filter (fun i => h < K i), |dlt d h s m i| :=
        Finset.abs_sum_le_sum_abs _ _
    _ ≤ _ := by
        apply Finset.sum_le_sum
        intro i hi
        rw [Finset.mem_filter] at hi
        exact dlt_drop hA hC hi.2

lemma dropCount_pos (hA : Admissible d h s) (hC : IsCycle d h t s m K) :
    1 ≤ dropCount h t K := by
  by_contra hcon
  have h0 : dropCount h t K = 0 := by omega
  unfold dropCount at h0
  rw [Finset.card_eq_zero] at h0
  have hfl : ∀ i, K i = h := by
    intro i
    have ht := hC.1
    have hmod : i % t < t := Nat.mod_lt _ ht
    have hnot : ¬ h < K (i % t) := by
      intro hlt
      have : i % t ∈ (Finset.range t).filter (fun i => h < K i) := by
        rw [Finset.mem_filter, Finset.mem_range]; exact ⟨hmod, hlt⟩
      rw [h0] at this; simp at this
    have h1 : K i = K (i % t) := by
      conv_lhs => rw [← Nat.mod_add_div i t]
      exact K_per_mul hC _ _
    have h2 := hC.ge_K (i % t)
    omega
  have hrun := run_floor (s := s) (m := m) (i := 0) hC t (fun j _ => by rw [zero_add]; exact hfl j)
  have hper := yy_per hC 0
  rw [zero_add] at hper
  rw [zero_add] at hrun
  rw [hper] at hrun
  have hy := yy_pos hA (hC.pos_m 0)
  obtain ⟨_, _, h3, _⟩ := hA
  have ht := hC.1
  have hlt : ((2 : ℤ) ^ h) ^ t < ((3 : ℤ) ^ d) ^ t :=
    pow_lt_pow_left₀ h3 (by positivity) (by omega)
  nlinarith

lemma key_drop (hA : Admissible d h s) (hC : IsCycle d h t s m K) :
    ∃ p, h < K p ∧ (yy d h s m (p + 1) : ℝ) - ((s : ℝ) + 1) / 2 <
      Cc (dropCount h t K) * ((d : ℝ) * t) ^ alpha := by
  have hR := dropCount_pos hA hC
  have hl : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have ht := hC.1
  have hd1 := hA.1
  have hq : 1 ≤ d * t := Nat.mul_pos (by omega) ht
  have hx : (0 : ℝ) < (d : ℝ) * t := by
    have : (0 : ℝ) < ((d * t : ℕ) : ℝ) := by exact_mod_cast hq
    simpa using this
  have hxa : (0 : ℝ) < ((d : ℝ) * t) ^ alpha := Real.rpow_pos_of_pos hx _
  have hRr : (0 : ℝ) < (dropCount h t K : ℝ) := by exact_mod_cast hR
  have hrh := rhin (∑ i ∈ Finset.range t, K i) (d * t) hq
  push_cast at hrh
  have hb := abs_N_bound hA hC
  have hcmp : Real.log 2 / (360 * ((d : ℝ) * t) ^ alpha) <
      ∑ i ∈ (Finset.range t).filter (fun i => h < K i),
        1 / ((yy d h s m (i + 1) : ℝ) - ((s : ℝ) + 1) / 2) := by
    refine lt_of_lt_of_le ?_ hb
    have := mul_lt_mul_of_pos_right hrh hl
    calc Real.log 2 / (360 * ((d : ℝ) * t) ^ alpha)
        = 1 / (360 * ((d : ℝ) * t) ^ alpha) * Real.log 2 := by ring
      _ < _ := by convert this using 3
  have hcard : ((Finset.range t).filter (fun i => h < K i)).card = dropCount h t K := rfl
  have hex : ∃ p ∈ (Finset.range t).filter (fun i => h < K i),
      Real.log 2 / (360 * (dropCount h t K) * ((d : ℝ) * t) ^ alpha) <
        1 / ((yy d h s m (p + 1) : ℝ) - ((s : ℝ) + 1) / 2) := by
    apply Finset.exists_lt_of_sum_lt (f := fun _ => Real.log 2 / (360 * (dropCount h t K) *
      ((d : ℝ) * t) ^ alpha))
    rw [Finset.sum_const, hcard, nsmul_eq_mul]
    convert hcmp using 1
    field_simp
  obtain ⟨p, hp, hlt⟩ := hex
  rw [Finset.mem_filter] at hp
  refine ⟨p, hp.2, ?_⟩
  have hs1 := s_cases hA
  have hz : 0 < (yy d h s m (p + 1) : ℝ) - ((s : ℝ) + 1) / 2 := by
    have h1 := yy_sub_pos hA hC (p + 1)
    have h2 : (0 : ℝ) < (yy d h s m (p + 1) : ℝ) := by exact_mod_cast yy_pos hA (hC.pos_m (p + 1))
    rcases hs1 with h3 | h3 <;> rw [h3] at h1 ⊢ <;> linarith
  have hC0 : 0 < Cc (dropCount h t K) * ((d : ℝ) * t) ^ alpha := by
    unfold Cc; positivity
  have e : 1 / (Cc (dropCount h t K) * ((d : ℝ) * t) ^ alpha) =
      Real.log 2 / (360 * (dropCount h t K) * ((d : ℝ) * t) ^ alpha) := by
    unfold Cc; field_simp
  rw [← e] at hlt
  exact (one_div_lt_one_div hC0 hz).mp hlt

end Key

section PartA

variable {d h t : ℕ} {s : ℤ} {m K : ℕ → ℕ}

theorem part_a (hA : Admissible d h s) (hC : IsCycle d h t s m K) : Bounds d h t s K := by
  have hR := dropCount_pos hA hC
  obtain ⟨p, hp, hz⟩ := key_drop hA hC
  have hs1 := s_cases hA
  have hB := Bq_pos hA
  have hm := hC.pos_m (p + 1)
  have hm1 : (1 : ℝ) ≤ m (p + 1) := by exact_mod_cast hm
  have hBR : (0 : ℝ) < ((3 : ℤ) ^ d - 2 ^ h : ℤ) := by
    have : (0 : ℤ) < (3 : ℤ) ^ d - 2 ^ h := hB
    exact_mod_cast this
  have hy' : (yy d h s m (p + 1) : ℝ) = (((3 : ℤ) ^ d - 2 ^ h : ℤ) : ℝ) * m (p + 1) + s := by
    unfold yy Bq; push_cast; ring
  have hBm : (((3 : ℤ) ^ d - 2 ^ h : ℤ) : ℝ) ≤ (((3 : ℤ) ^ d - 2 ^ h : ℤ) : ℝ) * m (p + 1) := by
    nlinarith
  have hypos : (0 : ℝ) < (yy d h s m (p + 1) : ℝ) := by exact_mod_cast yy_pos hA (hC.pos_m (p + 1))
  refine ⟨hR, ?_, ?_, ?_⟩
  · intro hs
    have hs' : (s : ℝ) = 1 := by rw [hs]; norm_num
    rw [hs'] at hz hy'
    linarith
  · intro hs
    have hs' : (s : ℝ) = -1 := by rw [hs]; norm_num
    rw [hs'] at hz hy'
    linarith
  · have hlt : Real.logb 2 (yy d h s m (p + 1) : ℝ) < Mt (dropCount h t K) d t := by
      unfold Mt
      apply Real.logb_lt_logb (by norm_num) hypos
      rcases hs1 with h3 | h3 <;> rw [h3] at hz <;> linarith
    exact period_bound hA hC hR p hp _ hlt

end PartA

section TBound

lemma tbound {dd C G t T : ℝ} (hdd : 0 < dd) (hC : 0 < C) (hG : 0 < G) (ht : 0 < t) (hT : 0 < T)
    (hper : t < Real.logb 2 (1 + C * (dd * t) ^ alpha) * G)
    (hbase : Real.logb 2 (1 + C * (dd * T) ^ alpha) * G ≤ T)
    (hα : alpha * G ≤ T * Real.log 2) : t < T := by
  by_contra hcon
  have hle : T ≤ t := not_lt.mp hcon
  have hl : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hα0 : 0 < alpha := by unfold alpha; norm_num
  set u := t / T with hu
  have hu1 : 1 ≤ u := by rw [hu, le_div_iff₀ hT]; linarith
  have hu0 : 0 < u := by linarith
  have htu : t = T * u := by rw [hu]; field_simp
  have hua : 1 ≤ u ^ alpha := Real.one_le_rpow hu1 hα0.le
  have hmul : (dd * t) ^ alpha = (dd * T) ^ alpha * u ^ alpha := by
    rw [htu, show dd * (T * u) = dd * T * u by ring, Real.mul_rpow (by positivity) hu0.le]
  have hP : 0 < (dd * T) ^ alpha := Real.rpow_pos_of_pos (by positivity) _
  have h1 : 1 + C * (dd * t) ^ alpha ≤ u ^ alpha * (1 + C * (dd * T) ^ alpha) := by
    rw [hmul]; nlinarith
  have h2 : Real.log (1 + C * (dd * t) ^ alpha) ≤
      alpha * Real.log u + Real.log (1 + C * (dd * T) ^ alpha) := by
    have hpos1 : 0 < 1 + C * (dd * t) ^ alpha := by
      have : 0 < (dd * t) ^ alpha := Real.rpow_pos_of_pos (by positivity) _
      positivity
    have hpos2 : 0 < 1 + C * (dd * T) ^ alpha := by positivity
    calc Real.log (1 + C * (dd * t) ^ alpha)
        ≤ Real.log (u ^ alpha * (1 + C * (dd * T) ^ alpha)) := Real.log_le_log hpos1 h1
      _ = alpha * Real.log u + Real.log (1 + C * (dd * T) ^ alpha) := by
          rw [Real.log_mul (by positivity) hpos2.ne', Real.log_rpow hu0]
  have h3 : Real.log u ≤ u - 1 := Real.log_le_sub_one_of_pos hu0
  have h4 : alpha * G / Real.log 2 ≤ T := by rw [div_le_iff₀ hl]; exact hα
  unfold Real.logb at hper hbase
  rw [div_mul_eq_mul_div, lt_div_iff₀ hl] at hper
  rw [div_mul_eq_mul_div, div_le_iff₀ hl] at hbase
  have h5 : t * Real.log 2 < (alpha * Real.log u + Real.log (1 + C * (dd * T) ^ alpha)) * G := by
    calc t * Real.log 2 < Real.log (1 + C * (dd * t) ^ alpha) * G := hper
      _ ≤ _ := mul_le_mul_of_nonneg_right h2 hG.le
  have h6 : alpha * G * Real.log u ≤ T * Real.log 2 * (u - 1) := by
    have : alpha * G ≤ T * Real.log 2 := hα
    calc alpha * G * Real.log u ≤ T * Real.log 2 * Real.log u :=
          mul_le_mul_of_nonneg_right this (Real.log_nonneg hu1)
      _ ≤ T * Real.log 2 * (u - 1) := mul_le_mul_of_nonneg_left h3 (by positivity)
  have h7 : t * Real.log 2 = T * Real.log 2 * u := by rw [htu]; ring
  have h8 : T * Real.log 2 * (u - 1) = T * Real.log 2 * u - T * Real.log 2 := by ring
  nlinarith

end TBound

section Mono

variable {d h t : ℕ} {s : ℤ} {m K : ℕ → ℕ}

lemma Cc_mono {R R' : ℕ} (h1 : R ≤ R') : Cc R ≤ Cc R' := by
  unfold Cc
  have hl : 0 < Real.log 2 := Real.log_pos (by norm_num)
  apply div_le_div_of_nonneg_right _ hl.le
  have : (R : ℝ) ≤ R' := by exact_mod_cast h1
  linarith

lemma Cc_nonneg (R : ℕ) : 0 ≤ Cc R := by
  unfold Cc
  have hl : 0 < Real.log 2 := Real.log_pos (by norm_num)
  positivity

lemma Mt_nonneg (R d t : ℕ) : 0 ≤ Mt R d t := by
  unfold Mt
  apply Real.logb_nonneg (by norm_num)
  have := Cc_nonneg R
  have : 0 ≤ ((d : ℝ) * t) ^ alpha := Real.rpow_nonneg (by positivity) _
  nlinarith [mul_nonneg (Cc_nonneg R) this]

lemma Mt_mono {R R' : ℕ} (h1 : R ≤ R') (d t : ℕ) : Mt R d t ≤ Mt R' d t := by
  unfold Mt
  have hx : 0 ≤ ((d : ℝ) * t) ^ alpha := Real.rpow_nonneg (by positivity) _
  have := mul_le_mul_of_nonneg_right (Cc_mono h1) hx
  have h0 := mul_nonneg (Cc_nonneg R) hx
  rw [Real.logb_le_logb (by norm_num) (by linarith) (by nlinarith [mul_nonneg (Cc_nonneg R') hx])]
  linarith

lemma rho_nonneg (d h : ℕ) : 0 ≤ rho d h := by
  unfold rho; have := theta_pos; positivity

lemma part_a_mono (hA : Admissible d h s) (hC : IsCycle d h t s m K) {R' : ℕ}
    (hR' : dropCount h t K ≤ R') :
    (s = 1 → (((3 : ℤ) ^ d - 2 ^ h : ℤ) : ℝ) < Cc R' * ((d : ℝ) * t) ^ alpha) ∧
      (((3 : ℤ) ^ d - 2 ^ h : ℤ) : ℝ) - 1 < Cc R' * ((d : ℝ) * t) ^ alpha ∧
      (t : ℝ) < Mt R' d t * (∑ j ∈ Finset.range R', rho d h ^ j) / h := by
  obtain ⟨_, h1, h2, h3⟩ := part_a hA hC
  have hx : 0 ≤ ((d : ℝ) * t) ^ alpha := Real.rpow_nonneg (by positivity) _
  have hCm := mul_le_mul_of_nonneg_right (Cc_mono hR') hx
  have hh : (0 : ℝ) < h := by exact_mod_cast hA.2.1
  refine ⟨fun hs => ?_, ?_, ?_⟩
  · have := h1 hs; linarith
  · obtain ⟨_, _, _, hs⟩ := hA
    rcases hs with rfl | ⟨rfl, _⟩
    · have := h1 rfl; linarith
    · have := h2 rfl; linarith
  · refine lt_of_lt_of_le h3 ?_
    apply div_le_div_of_nonneg_right _ hh.le
    have hS : ∑ j ∈ Finset.range (dropCount h t K), rho d h ^ j ≤
        ∑ j ∈ Finset.range R', rho d h ^ j :=
      Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono hR')
        (fun j _ _ => pow_nonneg (rho_nonneg d h) j)
    have hS0 : 0 ≤ ∑ j ∈ Finset.range (dropCount h t K), rho d h ^ j :=
      Finset.sum_nonneg (fun j _ => pow_nonneg (rho_nonneg d h) j)
    exact mul_le_mul (Mt_mono hR' d t) hS hS0 (Mt_nonneg _ _ _)

end Mono

section Contra

variable {d h t : ℕ} {s : ℤ} {m K : ℕ → ℕ}

lemma tail_contra_gen (hA : Admissible d h s) (hC : IsCycle d h t s m K) {R' : ℕ}
    (hR' : dropCount h t K ≤ R') {T : ℝ} (hT : 0 < T)
    (hbase : Real.logb 2 (1 + Cc R' * ((d : ℝ) * T) ^ alpha) *
      ((∑ j ∈ Finset.range R', rho d h ^ j) / h) ≤ T)
    (hα : alpha * ((∑ j ∈ Finset.range R', rho d h ^ j) / h) ≤ T * Real.log 2)
    {ε : ℝ} (hI : (((3 : ℤ) ^ d - 2 ^ h : ℤ) : ℝ) - ε < Cc R' * ((d : ℝ) * t) ^ alpha)
    (hQ : Cc R' * ((d : ℝ) * T) ^ alpha ≤ (((3 : ℤ) ^ d - 2 ^ h : ℤ) : ℝ) - ε) : False := by
  obtain ⟨_, _, h2⟩ := part_a_mono hA hC hR'
  have hR := dropCount_pos hA hC
  have hh : (0 : ℝ) < h := by exact_mod_cast hA.2.1
  have hd : (0 : ℝ) < d := by exact_mod_cast hA.1
  have ht : (0 : ℝ) < t := by exact_mod_cast hC.1
  have hC0 : 0 < Cc R' := by
    unfold Cc
    have hl : 0 < Real.log 2 := Real.log_pos (by norm_num)
    have : (0 : ℝ) < R' := by exact_mod_cast (lt_of_lt_of_le hR hR')
    positivity
  have hρ1 : 0 < rho d h := by
    unfold rho
    have := h_lt_dtheta hA
    exact div_pos (by linarith) hh
  have hG : 0 < (∑ j ∈ Finset.range R', rho d h ^ j) / h := by
    apply div_pos _ hh
    apply Finset.sum_pos (fun j _ => pow_pos hρ1 j)
    exact Finset.nonempty_range_iff.mpr (by omega)
  have h2' : (t : ℝ) < Real.logb 2 (1 + Cc R' * ((d : ℝ) * t) ^ alpha) *
      ((∑ j ∈ Finset.range R', rho d h ^ j) / h) := by
    unfold Mt at h2; rwa [← mul_div_assoc] at *
  have htT := tbound hd hC0 hG ht hT h2' hbase hα
  have hmono : ((d : ℝ) * t) ^ alpha ≤ ((d : ℝ) * T) ^ alpha :=
    Real.rpow_le_rpow (by positivity) (by nlinarith) (by unfold alpha; norm_num)
  have := mul_le_mul_of_nonneg_left hmono hC0.le
  linarith

lemma tail_contra (hA : Admissible d h s) (hC : IsCycle d h t s m K) {R' : ℕ}
    (hR' : dropCount h t K ≤ R') {T : ℝ} (hT : 0 < T)
    (hbase : Real.logb 2 (1 + Cc R' * ((d : ℝ) * T) ^ alpha) *
      ((∑ j ∈ Finset.range R', rho d h ^ j) / h) ≤ T)
    (hα : alpha * ((∑ j ∈ Finset.range R', rho d h ^ j) / h) ≤ T * Real.log 2)
    (hQ : Cc R' * ((d : ℝ) * T) ^ alpha ≤ (((3 : ℤ) ^ d - 2 ^ h : ℤ) : ℝ) - 1) : False :=
  tail_contra_gen hA hC hR' hT hbase hα (part_a_mono hA hC hR').2.1 hQ

lemma tail_contra_pos (hA : Admissible d h 1) (hC : IsCycle d h t 1 m K) {R' : ℕ}
    (hR' : dropCount h t K ≤ R') {T : ℝ} (hT : 0 < T)
    (hbase : Real.logb 2 (1 + Cc R' * ((d : ℝ) * T) ^ alpha) *
      ((∑ j ∈ Finset.range R', rho d h ^ j) / h) ≤ T)
    (hα : alpha * ((∑ j ∈ Finset.range R', rho d h ^ j) / h) ≤ T * Real.log 2)
    (hQ : Cc R' * ((d : ℝ) * T) ^ alpha ≤ (((3 : ℤ) ^ d - 2 ^ h : ℤ) : ℝ)) : False :=
  tail_contra_gen (ε := 0) hA hC hR' hT hbase hα
    (by have := (part_a_mono hA hC hR').1 rfl; linarith) (by linarith)

end Contra

section Asymp

lemma exp_dom (C : ℝ) (κ h : ℕ) : ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
    C * (n : ℝ) ^ κ + 2 ^ h + 1 < 3 ^ n := by
  have h1 := tendsto_pow_const_div_const_pow_of_one_lt κ (show (1 : ℝ) < 3 by norm_num)
  have h2 := h1.const_mul (|C| + 1)
  rw [mul_zero] at h2
  have e1 := (h2.eventually (gt_mem_nhds (show (0 : ℝ) < 1 / 2 by norm_num)))
  have h3 := tendsto_pow_atTop_atTop_of_one_lt (show (1 : ℝ) < 3 by norm_num)
  have e2 := h3.eventually_gt_atTop (2 * (2 ^ h + 1 : ℝ))
  obtain ⟨N, hN⟩ := (e1.and e2).exists_forall_of_atTop
  refine ⟨N, fun n hn => ?_⟩
  obtain ⟨hn1, hn2⟩ := hN n hn
  have h3n : (0 : ℝ) < 3 ^ n := by positivity
  have hp : (0 : ℝ) ≤ (n : ℝ) ^ κ := by positivity
  have : (|C| + 1) * ((n : ℝ) ^ κ) < 3 ^ n / 2 := by
    rw [← mul_div_assoc, div_lt_iff₀ h3n] at hn1
    linarith
  have hC : C * (n : ℝ) ^ κ ≤ (|C| + 1) * (n : ℝ) ^ κ := by
    nlinarith [le_abs_self C]
  linarith

end Asymp

section PartB

variable {d h : ℕ} {s : ℤ}

lemma theta_lt_two : theta < 2 := by
  have : Real.logb 2 3 < Real.logb 2 ((2 : ℝ) ^ 2) :=
    Real.logb_lt_logb (by norm_num) (by norm_num) (by norm_num)
  rw [logb_two_pow 2] at this
  unfold theta
  push_cast at this
  linarith

lemma rho_bounds (hA : Admissible d h s) : 1 ≤ rho d h ∧ rho d h ≤ 2 * d := by
  have hh : (1 : ℝ) ≤ h := by exact_mod_cast hA.2.1
  have hd : (1 : ℝ) ≤ d := by exact_mod_cast hA.1
  have h1 := h_lt_dtheta hA
  have h2 := theta_lt_two
  have hth := theta_pos
  have hh0 : (0 : ℝ) < h := by linarith
  constructor
  · unfold rho; rw [le_div_iff₀ hh0]; linarith
  · unfold rho; rw [div_le_iff₀ hh0]
    nlinarith

lemma G_le (hA : Admissible d h s) (R1 : ℕ) :
    ∑ j ∈ Finset.range R1, rho d h ^ j ≤ R1 * (2 * (d : ℝ)) ^ R1 := by
  obtain ⟨hr1, hr2⟩ := rho_bounds hA
  calc ∑ j ∈ Finset.range R1, rho d h ^ j ≤ ∑ _j ∈ Finset.range R1, (2 * (d : ℝ)) ^ R1 := by
        apply Finset.sum_le_sum
        intro j hj
        rw [Finset.mem_range] at hj
        calc rho d h ^ j ≤ rho d h ^ R1 := pow_le_pow_right₀ hr1 hj.le
          _ ≤ _ := pow_le_pow_left₀ (by linarith) hr2 _
    _ = R1 * (2 * (d : ℝ)) ^ R1 := by simp

end PartB

section PartB2

lemma rpow_pow_le (d R1 κ : ℕ) (hd : (1 : ℝ) ≤ d)
    (hκ : alpha * ((R1 : ℝ) + 3) ≤ κ) :
    ((d : ℝ) * (d : ℝ) ^ (R1 + 2)) ^ alpha ≤ (d : ℝ) ^ κ := by
  have h0 : (0 : ℝ) ≤ d := by linarith
  have e : (d : ℝ) * (d : ℝ) ^ (R1 + 2) = ((d : ℝ) ^ (R1 + 3 : ℕ) : ℝ) := by ring
  rw [e, ← Real.rpow_natCast, ← Real.rpow_mul h0, ← Real.rpow_natCast]
  apply Real.rpow_le_rpow_of_exponent_le hd
  push_cast
  linarith

lemma logb_le_self (d : ℕ) (hd : 1 ≤ d) : Real.logb 2 (d : ℝ) ≤ d := by
  have h1 : (d : ℝ) < 2 ^ d := by exact_mod_cast Nat.lt_two_pow_self
  have := Real.logb_le_logb (b := 2) (by norm_num) (show (0 : ℝ) < d by exact_mod_cast hd)
    (show (0 : ℝ) < 2 ^ d by positivity)
  rw [logb_two_pow] at this
  exact this.mpr h1.le

theorem part_b (h : ℕ) (hh : 1 ≤ h) (R0 : ℕ) : ∃ D : ℕ, ∀ (d t : ℕ) (s : ℤ) (m K : ℕ → ℕ),
    Admissible d h s → IsCycle d h t s m K → dropCount h t K ≤ R0 → d ≤ D := by
  set R1 := R0 + 1 with hR1
  set C1 := Cc R1 with hC1
  set κ : ℕ := ⌈alpha * ((R1 : ℝ) + 3)⌉₊ with hκ
  set c1 := Real.logb 2 (1 + C1) with hc1
  obtain ⟨N, hN⟩ := exp_dom C1 κ h
  refine ⟨max N (max ⌈(c1 + κ + 1) * R1 * 2 ^ R1⌉₊ ⌈2 * alpha * R1 * 2 ^ R1⌉₊), ?_⟩
  intro d t s m K hA hC hR
  by_contra hcon
  rw [not_le] at hcon
  have hdN : N ≤ d := by have := le_max_left N (max ⌈(c1 + κ + 1) * R1 * 2 ^ R1⌉₊ ⌈2 * alpha * R1 * 2 ^ R1⌉₊); omega
  have hd2 : ⌈(c1 + κ + 1) * R1 * 2 ^ R1⌉₊ ≤ d := by
    have := le_max_left ⌈(c1 + κ + 1) * R1 * 2 ^ R1⌉₊ ⌈2 * alpha * R1 * 2 ^ R1⌉₊
    have := le_max_right N (max ⌈(c1 + κ + 1) * R1 * 2 ^ R1⌉₊ ⌈2 * alpha * R1 * 2 ^ R1⌉₊)
    omega
  have hd3 : ⌈2 * alpha * R1 * 2 ^ R1⌉₊ ≤ d := by
    have := le_max_right ⌈(c1 + κ + 1) * R1 * 2 ^ R1⌉₊ ⌈2 * alpha * R1 * 2 ^ R1⌉₊
    have := le_max_right N (max ⌈(c1 + κ + 1) * R1 * 2 ^ R1⌉₊ ⌈2 * alpha * R1 * 2 ^ R1⌉₊)
    omega
  have he2 : (c1 + κ + 1) * R1 * 2 ^ R1 ≤ (d : ℝ) := (Nat.ceil_le.mp hd2)
  have he3 : 2 * alpha * R1 * 2 ^ R1 ≤ (d : ℝ) := (Nat.ceil_le.mp hd3)
  have hd1 : (1 : ℝ) ≤ d := by exact_mod_cast hA.1
  have hd0 : (0 : ℝ) < d := by linarith
  have hα0 : (0 : ℝ) < alpha := by unfold alpha; norm_num
  have hC10 : 0 ≤ C1 := Cc_nonneg R1
  have hc10 : 0 ≤ c1 := by
    rw [hc1]; apply Real.logb_nonneg (by norm_num); linarith
  have hκ0 : (0 : ℝ) ≤ κ := by positivity
  set T : ℝ := (d : ℝ) ^ (R1 + 2) with hT
  have hTpos : 0 < T := by positivity
  have hpow := rpow_pow_le d R1 κ hd1 (Nat.le_ceil _)
  have hP1 : (1 : ℝ) ≤ (d : ℝ) ^ κ := one_le_pow₀ hd1
  have hdT : ((d : ℝ) * T) ^ alpha ≤ (d : ℝ) ^ κ := hpow
  refine tail_contra hA hC (R' := R1) (hR.trans (Nat.le_succ _)) hTpos ?_ ?_ ?_
  · -- base
    have hG := G_le hA R1
    have hG0 : 0 ≤ ∑ j ∈ Finset.range R1, rho d h ^ j :=
      Finset.sum_nonneg (fun j _ => pow_nonneg (rho_nonneg d h) j)
    have hhr : (1 : ℝ) ≤ h := by exact_mod_cast hh
    have hGh : (∑ j ∈ Finset.range R1, rho d h ^ j) / h ≤ R1 * (2 * (d : ℝ)) ^ R1 := by
      calc _ ≤ ∑ j ∈ Finset.range R1, rho d h ^ j := div_le_self hG0 hhr
        _ ≤ _ := hG
    have hGh0 : 0 ≤ (∑ j ∈ Finset.range R1, rho d h ^ j) / h := by positivity
    have hM : Real.logb 2 (1 + C1 * ((d : ℝ) * T) ^ alpha) ≤ c1 + κ * d := by
      have h1 : 1 + C1 * ((d : ℝ) * T) ^ alpha ≤ (1 + C1) * (d : ℝ) ^ κ := by
        have := mul_le_mul_of_nonneg_left hdT hC10
        nlinarith
      have hp0 : (0 : ℝ) < 1 + C1 * ((d : ℝ) * T) ^ alpha := by
        have : 0 ≤ ((d : ℝ) * T) ^ alpha := Real.rpow_nonneg (by positivity) _
        nlinarith [mul_nonneg hC10 this]
      calc Real.logb 2 (1 + C1 * ((d : ℝ) * T) ^ alpha)
          ≤ Real.logb 2 ((1 + C1) * (d : ℝ) ^ κ) :=
            (Real.logb_le_logb (by norm_num) hp0 (by positivity)).mpr h1
        _ = c1 + κ * Real.logb 2 (d : ℝ) := by
            rw [Real.logb_mul (by positivity) (by positivity), Real.logb_pow]
        _ ≤ c1 + κ * d := by
            have := logb_le_self d hA.1
            nlinarith
    have hM2 : Real.logb 2 (1 + C1 * ((d : ℝ) * T) ^ alpha) ≤ (c1 + κ) * d := by
      nlinarith
    have hM0 : 0 ≤ (c1 + κ) * (d : ℝ) := by positivity
    calc Real.logb 2 (1 + C1 * ((d : ℝ) * T) ^ alpha) *
          ((∑ j ∈ Finset.range R1, rho d h ^ j) / h)
        ≤ ((c1 + κ) * d) * (R1 * (2 * (d : ℝ)) ^ R1) := mul_le_mul hM2 hGh hGh0 hM0
      _ = ((c1 + κ) * R1 * 2 ^ R1) * (d : ℝ) ^ (R1 + 1) := by ring
      _ ≤ (d : ℝ) * (d : ℝ) ^ (R1 + 1) := by
          apply mul_le_mul_of_nonneg_right _ (by positivity)
          nlinarith [show 0 ≤ (R1 : ℝ) * 2 ^ R1 by positivity]
      _ = T := by rw [hT]; ring
  · -- alpha
    have hG := G_le hA R1
    have hG0 : 0 ≤ ∑ j ∈ Finset.range R1, rho d h ^ j :=
      Finset.sum_nonneg (fun j _ => pow_nonneg (rho_nonneg d h) j)
    have hhr : (1 : ℝ) ≤ h := by exact_mod_cast hh
    have hGh : (∑ j ∈ Finset.range R1, rho d h ^ j) / h ≤ R1 * (2 * (d : ℝ)) ^ R1 := by
      calc _ ≤ ∑ j ∈ Finset.range R1, rho d h ^ j := div_le_self hG0 hhr
        _ ≤ _ := hG
    have hl := Real.log_two_gt_d9
    calc alpha * ((∑ j ∈ Finset.range R1, rho d h ^ j) / h)
        ≤ alpha * (R1 * (2 * (d : ℝ)) ^ R1) := mul_le_mul_of_nonneg_left hGh hα0.le
      _ = (alpha * R1 * 2 ^ R1) * (d : ℝ) ^ R1 := by ring
      _ ≤ ((d : ℝ) / 2) * (d : ℝ) ^ R1 := by
          apply mul_le_mul_of_nonneg_right _ (by positivity)
          linarith
      _ = (1 / 2) * (d : ℝ) ^ (R1 + 1) := by ring
      _ ≤ (1 / 2) * T := by
          apply mul_le_mul_of_nonneg_left _ (by norm_num)
          rw [hT]
          exact pow_le_pow_right₀ hd1 (by omega)
      _ ≤ T * Real.log 2 := by nlinarith
  · -- Q
    have := hN d hdN
    have h1 : C1 * ((d : ℝ) * T) ^ alpha ≤ C1 * (d : ℝ) ^ κ :=
      mul_le_mul_of_nonneg_left hdT hC10
    push_cast
    linarith

end PartB2

section Cert

lemma ratio_le_three (d : ℕ) (R : ℕ) (hd : 1 ≤ d) (ha : alpha * ((R : ℝ) + 1) ≤ d) :
    (((((d : ℝ) + 1) / d) ^ (R + 1)) ^ alpha) ≤ 3 := by
  have hd0 : (0 : ℝ) < d := by exact_mod_cast hd
  have h1 : ((d : ℝ) + 1) / d ≤ Real.exp (1 / d) := by
    have := Real.add_one_le_exp (1 / (d : ℝ))
    calc ((d : ℝ) + 1) / d = 1 / d + 1 := by field_simp; ring
      _ ≤ _ := this
  have h2 : (((d : ℝ) + 1) / d) ^ (R + 1) ≤ Real.exp (1 / d) ^ (R + 1) :=
    pow_le_pow_left₀ (by positivity) h1 _
  have h3 : ((((d : ℝ) + 1) / d) ^ (R + 1)) ^ alpha ≤ (Real.exp (1 / d) ^ (R + 1)) ^ alpha :=
    Real.rpow_le_rpow (by positivity) h2 (by unfold alpha; norm_num)
  have h4 : (Real.exp (1 / d) ^ (R + 1)) ^ alpha = Real.exp (((R : ℝ) + 1) / d * alpha) := by
    rw [← Real.exp_nat_mul, ← Real.exp_mul]
    congr 1
    push_cast; ring
  have h5 : ((R : ℝ) + 1) / d * alpha ≤ 1 := by
    rw [div_mul_eq_mul_div, div_le_one hd0]; linarith
  have h6 : Real.exp (((R : ℝ) + 1) / d * alpha) ≤ Real.exp 1 := Real.exp_le_exp.mpr h5
  have h7 := Real.exp_one_lt_d9
  linarith

lemma tailQ (d0 h R : ℕ) (E : ℝ) (hE : 0 ≤ E) (hd0 : 1 ≤ d0)
    (ha : alpha * ((R : ℝ) + 1) ≤ d0)
    (hbase : E < (3 : ℝ) ^ d0 - 2 ^ h) :
    ∀ d : ℕ, d0 ≤ d → E * ((((d : ℝ) / d0) ^ (R + 1)) ^ alpha) < (3 : ℝ) ^ d - 2 ^ h := by
  intro d hd
  induction d, hd using Nat.le_induction with
  | base =>
    have : ((d0 : ℝ) / d0) = 1 := div_self (by exact_mod_cast (by omega : d0 ≠ 0))
    rw [this, one_pow, Real.one_rpow, mul_one]
    exact hbase
  | succ d hd ih =>
    have hd0' : (0 : ℝ) < d0 := by exact_mod_cast hd0
    have hdpos : (0 : ℝ) < d := by exact_mod_cast (by omega : 0 < d)
    have hsplit : (((d + 1 : ℕ) : ℝ) / d0) = ((d : ℝ) / d0) * (((d : ℝ) + 1) / d) := by
      push_cast; field_simp
    have hW : 0 < ((((d : ℝ) / d0) ^ (R + 1)) ^ alpha) :=
      Real.rpow_pos_of_pos (by positivity) _
    have hr := ratio_le_three d R (by omega) (le_trans ha (by exact_mod_cast hd))
    rw [hsplit, mul_pow, Real.mul_rpow (by positivity) (by positivity)]
    have h3 : (3 : ℝ) ^ (d + 1) - 2 ^ h = 3 * (3 ^ d - 2 ^ h) + 2 * 2 ^ h := by ring
    have hh : (0 : ℝ) < 2 ^ h := by positivity
    have hEW : 0 ≤ E * ((((d : ℝ) / d0) ^ (R + 1)) ^ alpha) := by positivity
    calc E * ((((d : ℝ) / d0) ^ (R + 1)) ^ alpha *
          ((((d : ℝ) + 1) / d) ^ (R + 1)) ^ alpha)
        = (E * ((((d : ℝ) / d0) ^ (R + 1)) ^ alpha)) *
          ((((d : ℝ) + 1) / d) ^ (R + 1)) ^ alpha := by ring
      _ ≤ (E * ((((d : ℝ) / d0) ^ (R + 1)) ^ alpha)) * 3 :=
          mul_le_mul_of_nonneg_left hr hEW
      _ < 3 * ((3 : ℝ) ^ d - 2 ^ h) := by linarith
      _ ≤ _ := by rw [h3]; linarith

end Cert

section CertMain

/-- The arithmetic checks of one certificate tuple. -/
def CertOK (h R d0 M0 T0 : ℕ) : Prop :=
  1 ≤ h ∧ 1 ≤ R ∧ 1 ≤ d0 ∧ 1 ≤ T0 ∧ 2 ^ h < 3 ^ d0 ∧
    (360000 * R) ^ 10 * (d0 * T0) ^ 133 < (693 * (2 ^ M0 - 1)) ^ 10 ∧
    ((1 : ℚ) / h * ∑ j ∈ Finset.range R, ((d0 : ℚ) * (317 / 200) / h) ^ j) * M0 < T0 ∧
    (360000 * R) ^ 10 * (d0 * T0) ^ 133 < (693 * (3 ^ d0 - 2 ^ h)) ^ 10 ∧
    133000 * (R + 1) < 6930 * M0 ∧ 133 * (R + 1) < 10 * d0

lemma theta_lt_cert : theta < 317 / 200 := by
  unfold theta
  rw [Real.logb_lt_iff_lt_rpow (by norm_num) (by norm_num)]
  have e : ((2 : ℝ) ^ (317 / 200 : ℝ)) ^ 200 = 2 ^ 317 := by
    rw [← Real.rpow_natCast ((2 : ℝ) ^ (317 / 200 : ℝ)) 200, ← Real.rpow_mul (by norm_num),
      show ((317 / 200 : ℝ) * ((200 : ℕ) : ℝ)) = ((317 : ℕ) : ℝ) by norm_num, Real.rpow_natCast]
  have h1 : (3 : ℝ) ^ 200 < ((2 : ℝ) ^ (317 / 200 : ℝ)) ^ 200 := by
    rw [e]; exact_mod_cast (by decide +kernel : (3 : ℕ) ^ 200 < 2 ^ 317)
  exact lt_of_pow_lt_pow_left₀ 200 (by positivity) h1

lemma ten_root {c X Y : ℝ} (hX : 0 < X) (hY : 0 ≤ Y)
    (hlt : c ^ 10 * X ^ 133 < Y ^ 10) : c * X ^ alpha < Y := by
  have h1 : (X ^ alpha) ^ 10 = X ^ 133 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hX.le]
    have : alpha * ((10 : ℕ) : ℝ) = ((133 : ℕ) : ℝ) := by unfold alpha; norm_num
    rw [this, Real.rpow_natCast]
  have h2 : (c * X ^ alpha) ^ 10 < Y ^ 10 := by rw [mul_pow, h1]; exact hlt
  exact lt_of_pow_lt_pow_left₀ 10 hY h2

lemma nat_ten_root (R X Y : ℕ) (hX : 0 < X)
    (h : (360000 * R) ^ 10 * X ^ 133 < (693 * Y) ^ 10) :
    ((360000 * R / 693 : ℝ)) * (X : ℝ) ^ alpha < Y := by
  apply ten_root (by exact_mod_cast hX) (by positivity)
  have : (((360000 * R) ^ 10 * X ^ 133 : ℕ) : ℝ) < (((693 * Y) ^ 10 : ℕ) : ℝ) := by
    exact_mod_cast h
  push_cast at this
  rw [div_pow]
  rw [mul_pow] at this
  have h693 : (0 : ℝ) < 693 ^ 10 := by positivity
  rw [div_mul_eq_mul_div, div_lt_iff₀ h693]
  linarith

end CertMain

section CertMain2

set_option maxHeartbeats 1600000 in
theorem cert_exclusion {h R d0 M0 T0 : ℕ} (hc : CertOK h R d0 M0 T0) {d t : ℕ}
    {m K : ℕ → ℕ} (hd : d0 ≤ d) (hC : IsCycle d h t 1 m K)
    (hR : dropCount h t K ≤ R) : False := by
  obtain ⟨hh1, hR1, hd01, hT01, hpow, k2, k3, k4, k5, k6⟩ := hc
  have hA : Admissible d h 1 := by
    refine ⟨by omega, hh1, ?_, Or.inl rfl⟩
    have h1 : (2 : ℤ) ^ h < 3 ^ d0 := by exact_mod_cast hpow
    have h2 : (3 : ℤ) ^ d0 ≤ 3 ^ d := pow_le_pow_right₀ (by norm_num) hd
    linarith
  obtain ⟨n, hn⟩ : ∃ n, R = n + 1 := ⟨R - 1, by omega⟩
  have hl := Real.log_two_gt_d9
  have hl0 : 0 < Real.log 2 := by linarith
  have hd0r : (0 : ℝ) < d0 := by exact_mod_cast hd01
  have hT0r : (0 : ℝ) < T0 := by exact_mod_cast hT01
  have hhr : (0 : ℝ) < h := by exact_mod_cast hh1
  have hX0 : 0 < ((d0 : ℝ) * T0) := by positivity
  have hX0n : 0 < d0 * T0 := Nat.mul_pos hd01 hT01
  -- the rational constants
  set c0 : ℝ := 360000 * (R : ℝ) / 693 with hc0
  have hCc : Cc R ≤ c0 := by
    unfold Cc
    rw [hc0]
    have h1 : 360 * (R : ℝ) / Real.log 2 ≤ 360 * R / (693 / 1000) := by
      apply div_le_div_of_nonneg_left (by positivity) (by norm_num) (by linarith)
    refine h1.trans (le_of_eq ?_)
    field_simp
    ring
  have hc00 : 0 ≤ c0 := by rw [hc0]; positivity
  have hk2' : c0 * ((d0 : ℝ) * T0) ^ alpha < 2 ^ M0 - 1 := by
    have := nat_ten_root R (d0 * T0) (2 ^ M0 - 1) hX0n k2
    have e : (((2 ^ M0 - 1 : ℕ)) : ℝ) = 2 ^ M0 - 1 := by
      rw [Nat.cast_sub (Nat.one_le_two_pow)]; push_cast; ring
    rw [e] at this
    push_cast at this
    exact this
  have hk4' : c0 * ((d0 : ℝ) * T0) ^ alpha < 3 ^ d0 - 2 ^ h := by
    have := nat_ten_root R (d0 * T0) (3 ^ d0 - 2 ^ h) hX0n k4
    have e : (((3 ^ d0 - 2 ^ h : ℕ)) : ℝ) = 3 ^ d0 - 2 ^ h := by
      rw [Nat.cast_sub hpow.le]; push_cast; ring
    rw [e] at this
    push_cast at this
    exact this
  have ha : alpha * ((R : ℝ) + 1) ≤ (693 / 1000) * M0 := by
    have : (133000 * ((R : ℝ) + 1)) < 6930 * M0 := by exact_mod_cast k5
    unfold alpha; linarith
  have ha6 : alpha * ((R : ℝ) + 1) ≤ d0 := by
    have : (133 * ((R : ℝ) + 1)) < 10 * d0 := by exact_mod_cast k6
    unfold alpha; linarith
  set G0 : ℝ := 1 / h * ∑ j ∈ Finset.range R, ((d0 : ℝ) * (317 / 200) / h) ^ j with hG0
  have hG00 : 0 ≤ G0 := by rw [hG0]; positivity
  have hk3' : G0 * M0 < T0 := by
    have : ((1 : ℝ) / h * ∑ j ∈ Finset.range R, ((d0 : ℝ) * (317 / 200) / h) ^ j) * M0 < T0 := by
      have := (Rat.cast_lt (K := ℝ)).mpr k3
      push_cast at this
      exact this
    exact this
  -- the variable ratio
  have hd1 : (1 : ℝ) ≤ d := by exact_mod_cast (by omega : 1 ≤ d)
  have hdpos : (0 : ℝ) < d := by linarith
  set v : ℝ := (d : ℝ) / d0 with hv
  have hv1 : 1 ≤ v := by rw [hv, le_div_iff₀ hd0r]; simpa using (show (d0 : ℝ) ≤ d by exact_mod_cast hd)
  have hv0 : 0 < v := by linarith
  have hdv : (d : ℝ) = d0 * v := by rw [hv]; field_simp
  set T : ℝ := T0 * v ^ R with hT
  have hTpos : 0 < T := by positivity
  set W : ℝ := (v ^ (R + 1)) ^ alpha with hW
  have hW1 : 1 ≤ W := Real.one_le_rpow (one_le_pow₀ hv1) (by unfold alpha; norm_num)
  have hdT : ((d : ℝ) * T) ^ alpha = ((d0 : ℝ) * T0) ^ alpha * W := by
    have : (d : ℝ) * T = ((d0 : ℝ) * T0) * v ^ (R + 1) := by rw [hdv, hT]; ring
    rw [this, Real.mul_rpow hX0.le (by positivity)]
  have hlogW : Real.logb 2 W = alpha * ((R : ℝ) + 1) * Real.logb 2 v := by
    rw [hW, Real.logb_rpow_eq_mul_logb_of_pos (by positivity), Real.logb_pow]
    push_cast; ring
  have hlv : 0 ≤ Real.logb 2 v := Real.logb_nonneg (by norm_num) hv1
  have hXa : 0 < ((d0 : ℝ) * T0) ^ alpha := Real.rpow_pos_of_pos hX0 _
  have hρ0 : 0 ≤ (d0 : ℝ) * (317 / 200) / h := by positivity
  have hρle : rho d h ≤ v * ((d0 : ℝ) * (317 / 200) / h) := by
    have e : v * ((d0 : ℝ) * (317 / 200) / h) = d * (317 / 200) / h := by rw [hdv]; ring
    rw [e]
    unfold rho
    apply div_le_div_of_nonneg_right _ hhr.le
    have := theta_lt_cert
    nlinarith
  have hGh : (∑ j ∈ Finset.range R, rho d h ^ j) / h ≤ G0 * v ^ n := by
    have h1 : ∑ j ∈ Finset.range R, rho d h ^ j ≤
        ∑ j ∈ Finset.range R, v ^ n * ((d0 : ℝ) * (317 / 200) / h) ^ j := by
      apply Finset.sum_le_sum
      intro j hj
      rw [Finset.mem_range] at hj
      calc rho d h ^ j ≤ (v * ((d0 : ℝ) * (317 / 200) / h)) ^ j :=
            pow_le_pow_left₀ (rho_nonneg d h) hρle j
        _ = v ^ j * ((d0 : ℝ) * (317 / 200) / h) ^ j := by rw [mul_pow]
        _ ≤ v ^ n * ((d0 : ℝ) * (317 / 200) / h) ^ j := by
            apply mul_le_mul_of_nonneg_right _ (by positivity)
            exact pow_le_pow_right₀ hv1 (by omega)
    rw [div_le_iff₀ hhr]
    calc ∑ j ∈ Finset.range R, rho d h ^ j
        ≤ ∑ j ∈ Finset.range R, v ^ n * ((d0 : ℝ) * (317 / 200) / h) ^ j := h1
      _ = G0 * v ^ n * h := by
          rw [← Finset.mul_sum, hG0]
          have := one_div_mul_cancel hhr.ne'
          linear_combination
            (-(v ^ n * ∑ j ∈ Finset.range R, ((d0 : ℝ) * (317 / 200) / h) ^ j)) * this
  have hGh0 : 0 ≤ (∑ j ∈ Finset.range R, rho d h ^ j) / h :=
    div_nonneg (Finset.sum_nonneg (fun j _ => pow_nonneg (rho_nonneg d h) j)) hhr.le
  have hTn : T = T0 * v ^ n * v := by rw [hT, hn, pow_succ]; ring
  have hLa : alpha * ((R : ℝ) + 1) ≤ Real.log 2 * M0 := by
    have : (0 : ℝ) ≤ M0 := by positivity
    nlinarith
  refine tail_contra_pos hA hC hR (T := T) hTpos ?_ ?_ ?_
  · -- base
    have hlog : Real.logb 2 (1 + Cc R * ((d : ℝ) * T) ^ alpha) ≤
        (M0 : ℝ) + alpha * ((R : ℝ) + 1) * Real.logb 2 v := by
      rw [hdT]
      have h1 : 1 + Cc R * (((d0 : ℝ) * T0) ^ alpha * W) ≤ W * 2 ^ M0 := by
        have h1' := mul_le_mul_of_nonneg_right hCc (show 0 ≤ ((d0 : ℝ) * T0) ^ alpha * W by positivity)
        have h2 := mul_le_mul_of_nonneg_left hk2'.le (show 0 ≤ W by linarith)
        have e : c0 * (((d0 : ℝ) * T0) ^ alpha * W) = W * (c0 * ((d0 : ℝ) * T0) ^ alpha) := by ring
        linarith
      have hp0 : 0 < 1 + Cc R * (((d0 : ℝ) * T0) ^ alpha * W) := by
        have := Cc_nonneg R
        have : 0 ≤ ((d0 : ℝ) * T0) ^ alpha * W := by positivity
        nlinarith [mul_nonneg (Cc_nonneg R) this]
      calc Real.logb 2 (1 + Cc R * (((d0 : ℝ) * T0) ^ alpha * W))
          ≤ Real.logb 2 (W * 2 ^ M0) :=
            (Real.logb_le_logb (by norm_num) hp0 (by positivity)).mpr h1
        _ = alpha * ((R : ℝ) + 1) * Real.logb 2 v + M0 := by
            rw [Real.logb_mul (by positivity) (by positivity), hlogW, logb_two_pow]
        _ = _ := by ring
    have hL : alpha * ((R : ℝ) + 1) * Real.logb 2 v ≤ M0 * (v - 1) := by
      unfold Real.logb
      rw [← mul_div_assoc, div_le_iff₀ hl0]
      have hlv' : Real.log v ≤ v - 1 := Real.log_le_sub_one_of_pos hv0
      have hlv0 : 0 ≤ Real.log v := Real.log_nonneg hv1
      have : (0 : ℝ) ≤ M0 := by positivity
      calc alpha * ((R : ℝ) + 1) * Real.log v ≤ Real.log 2 * M0 * Real.log v :=
            mul_le_mul_of_nonneg_right hLa hlv0
        _ ≤ Real.log 2 * M0 * (v - 1) := mul_le_mul_of_nonneg_left hlv' (by positivity)
        _ = M0 * (v - 1) * Real.log 2 := by ring
    have hM0 : (0 : ℝ) ≤ M0 := by positivity
    have hpowv : 0 ≤ G0 * v ^ n := mul_nonneg hG00 (pow_nonneg hv0.le n)
    calc Real.logb 2 (1 + Cc R * ((d : ℝ) * T) ^ alpha) *
          ((∑ j ∈ Finset.range R, rho d h ^ j) / h)
        ≤ ((M0 : ℝ) + M0 * (v - 1)) * (G0 * v ^ n) := by
          apply mul_le_mul _ hGh hGh0 (by nlinarith)
          linarith
      _ = (G0 * M0) * v ^ n * v := by ring
      _ ≤ T0 * v ^ n * v := by
          apply mul_le_mul_of_nonneg_right _ hv0.le
          exact mul_le_mul_of_nonneg_right hk3'.le (by positivity)
      _ = T := hTn.symm
  · -- alpha
    have hα0 : alpha ≤ alpha * ((R : ℝ) + 1) := by
      have : (0 : ℝ) ≤ R := by positivity
      have : (0 : ℝ) ≤ alpha := by unfold alpha; norm_num
      nlinarith
    have hM0 : (0 : ℝ) ≤ M0 := by positivity
    have hpowv : 0 ≤ v ^ n := by positivity
    calc alpha * ((∑ j ∈ Finset.range R, rho d h ^ j) / h)
        ≤ alpha * (G0 * v ^ n) :=
          mul_le_mul_of_nonneg_left hGh (by unfold alpha; norm_num)
      _ ≤ (Real.log 2 * M0) * (G0 * v ^ n) :=
          mul_le_mul_of_nonneg_right (hα0.trans hLa) (mul_nonneg hG00 (pow_nonneg hv0.le n))
      _ = Real.log 2 * (G0 * M0) * v ^ n := by ring
      _ ≤ Real.log 2 * T0 * v ^ n := by
          apply mul_le_mul_of_nonneg_right _ hpowv
          exact mul_le_mul_of_nonneg_left hk3'.le hl0.le
      _ ≤ Real.log 2 * T0 * v ^ n * v := by nlinarith [mul_nonneg (mul_nonneg hl0.le hT0r.le) hpowv]
      _ = T * Real.log 2 := by rw [hTn]; ring
  · -- Q
    have htail := tailQ d0 h R (c0 * ((d0 : ℝ) * T0) ^ alpha) (by positivity) hd01 ha6 hk4' d hd
    rw [hdT]
    have h1 : Cc R * (((d0 : ℝ) * T0) ^ alpha * W) ≤ c0 * ((d0 : ℝ) * T0) ^ alpha * W := by
      have := mul_le_mul_of_nonneg_right hCc (show 0 ≤ ((d0 : ℝ) * T0) ^ alpha * W by positivity)
      linarith
    push_cast
    have : c0 * ((d0 : ℝ) * T0) ^ alpha * ((v ^ (R + 1)) ^ alpha) < 3 ^ d - 2 ^ h := htail
    rw [hW] at h1
    linarith

end CertMain2

section Table

/-- The certificate tuples `(h, R, d₀, M₀, T₀)` behind `certTable`. -/
def certData : List (ℕ × ℕ × ℕ × ℕ × ℕ) :=
  [(1, 1, 130, 205, 206),
    (1, 2, 213, 337, 114110),
    (1, 3, 300, 475, 107623957),
    (1, 5, 485, 768, 268540975822587),
    (1, 10, 981, 1555, 82659782525064974571563391860646),
    (1, 32, 3441, 5454, 375774135340910990565751022885349503225206566641132203218142190501328181340597889027604423618851527547089456007456800532),
    (2, 1, 119, 189, 95),
    (2, 2, 192, 304, 23281),
    (2, 3, 270, 427, 9821059),
    (2, 5, 435, 689, 4879832908082),
    (2, 10, 883, 1400, 28207128177350876623890186516),
    (2, 32, 3135, 4969, 4443806465147030855271668069319536715208070543808476025559724636340939613724461436104880538091617475507961894),
    (4, 1, 109, 172, 44),
    (4, 2, 171, 271, 4659),
    (4, 3, 239, 378, 856596),
    (4, 5, 384, 608, 82018005251),
    (4, 10, 784, 1242, 8395177331102085628384839),
    (4, 32, 2825, 4478, 36985525081355387693567093961940721359717981570546288683296235011485310618154678849479273742845931),
    (8, 1, 98, 155, 20),
    (8, 2, 150, 237, 911),
    (8, 3, 207, 328, 70684),
    (8, 5, 331, 525, 1232570716),
    (8, 10, 681, 1079, 2013445124994957314315),
    (8, 32, 2509, 3977, 193632527766633717174789759290467455560184289539808464962485286323245799427212461216397)]

lemma certData_ok : ∀ y ∈ certData, CertOK y.1 y.2.1 y.2.2.1 y.2.2.2.1 y.2.2.2.2 := by
  unfold CertOK certData
  decide +kernel

lemma certTable_eq :
    certTable = certData.map (fun y => (y.1, y.2.1, y.2.2.1)) := by
  decide +kernel

lemma table_exclusion : ∀ x ∈ certTable, ∀ d : ℕ, x.2.2 ≤ d → ¬ ∃ (t : ℕ) (m K : ℕ → ℕ),
    IsCycle d x.1 t 1 m K ∧ dropCount x.1 t K ≤ x.2.1 := by
  intro x hx d hd
  rw [certTable_eq, List.mem_map] at hx
  obtain ⟨y, hy, rfl⟩ := hx
  rintro ⟨t, m, K, hC, hR⟩
  exact cert_exclusion (certData_ok y hy) hd hC hR

lemma two_drop_exclusion : ∀ d : ℕ, 213 ≤ d → ¬ ∃ (t : ℕ) (m K : ℕ → ℕ),
    IsCycle d 1 t 1 m K ∧ dropCount 1 t K ≤ 2 := by
  intro d hd
  rintro ⟨t, m, K, hC, hR⟩
  have hok : CertOK 1 2 213 337 114110 := by
    unfold CertOK
    decide +kernel
  exact cert_exclusion hok hd hC hR

end Table

/-- **The claim.** -/
theorem claim : statement :=
  ⟨fun _ _ _ _ _ _ hA hC => part_a hA hC, part_b, two_drop_exclusion, table_exclusion⟩

end Collatz.L10772
