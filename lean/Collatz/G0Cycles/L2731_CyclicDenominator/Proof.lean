/-
Collatz/G0Cycles/L2731_CyclicDenominator/Proof.lean -- proof of claim L2731.

Wiki claim: wiki/theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* The word is read as a `K`-periodic sequence on `ℕ` (`Setting`); the sums
  `C_i` and `T_i` are the weighted sums `Fsum`, and the telescoping identity
  `Fsum_rec` gives `2^(e_i) C_(i+1) = 3 C_i + D` and
  `2^(e_i) T_(i+1) = 3 T_i + D t_i`. A cyclic linear recurrence has only the
  zero solution (`uniq`, since `2^E ≠ 3^K`).
* Direct substitution: `C_i + D = 2 M T_i` (`Setting.CT`), by showing
  `2 M T_i - C_i - D` solves the homogeneous recurrence.
* `D` is prime to six, so `gcd(D, C_i)` and `gcd(D, T_i)` are phase-independent
  (`gcd_step`); `gcd_i t_i = 1` from `gcd(2^a - 1, 2^b - 1) = 2^gcd(a,b) - 1`
  (`univ_gcd_t`) gives `tau = gcd(D, T_0) = gcd_i T_i` (`Setting.tau_eq_gcd`),
  `gcd_i U_i = 1`, `gcd(d, U_i) = 1` and the recurrence for `U_i`.
* Reducing `x_i = (2 M U_i - d)/d`: from `n_i D = C_i q` and the coprimality of
  `n_i` and `q`, `q ∣ d`, `d = q r`, `r ∣ M`, and `r = gcd(M, d)`; then
  `n_i + q = 2 (M/r) U_i` (`Setting.reduced_core`), so `G = 2 M / gcd(M, d)`.
* The Fin-indexed statement is matched to the periodic setting by
  `mkSetting` and the `mk_*` identifications; existence of the reduced
  denominator (`part_exists`) divides by `gcd(D, C_i)`.
* Failure and counterexample: `d < M` forces `C_i > D` (`all_gt_one`), the
  product of the rows `2^(e_i) < 4 x_i / x_(i+1)` gives `2^E < 4^K`
  (`E_lt_two_mul`), `H = 1` gives `M = 1 ≤ d`, and `3^K < 2^E` gives the
  lower bound (`logb_lt`).
-/
import Collatz.G0Cycles.L2731_CyclicDenominator.Statement

namespace Collatz.L2731

/-- Prefix sum of the periodic letter sequence `a` from phase `i`. -/
def pS (a : ℕ → ℕ) (i j : ℕ) : ℕ := ∑ m ∈ Finset.range j, a (i + m)

/-- The affine numerator with weights `f`, from phase `i`. -/
def Fsum (K : ℕ) (a : ℕ → ℕ) (f : ℕ → ℕ) (i : ℕ) : ℕ :=
  ∑ j ∈ Finset.range K, 3 ^ (K - 1 - j) * 2 ^ pS a i j * f (i + j)

theorem pS_succ_left (a : ℕ → ℕ) (i j : ℕ) : pS a i (j + 1) = a i + pS a (i + 1) j := by
  unfold pS
  rw [Finset.sum_range_succ', add_comm]
  congr 1
  · exact Finset.sum_congr rfl (fun m _ => by rw [show i + (m + 1) = i + 1 + m by ring])

theorem pS_full {K : ℕ} {a : ℕ → ℕ} (ha : ∀ n, a (n + K) = a n) (i : ℕ) :
    pS a i K = pS a 0 K := by
  induction i with
  | zero => rfl
  | succ i ih =>
    have h1 := pS_succ_left a i K
    have h2 : pS a i (K + 1) = pS a i K + a (i + K) := by
      unfold pS; rw [Finset.sum_range_succ]
    rw [ha i] at h2
    omega

theorem Fsum_rec {K : ℕ} {a : ℕ → ℕ} (ha : ∀ n, a (n + K) = a n) {f : ℕ → ℕ}
    (hf : ∀ n, f (n + K) = f n) (i : ℕ) :
    2 ^ a i * Fsum K a f (i + 1) + 3 ^ K * f i =
      3 * Fsum K a f i + 2 ^ pS a 0 K * f i := by
  set g : ℕ → ℕ := fun j => 3 ^ (K - j) * 2 ^ pS a i j * f (i + j) with hg
  have h1 : 2 ^ a i * Fsum K a f (i + 1) = ∑ j ∈ Finset.range K, g (j + 1) := by
    rw [Fsum, Finset.mul_sum]
    refine Finset.sum_congr rfl (fun j hj => ?_)
    have hj' : K - 1 - j = K - (j + 1) := by omega
    simp only [hg]
    rw [pS_succ_left, hj', pow_add, show i + (j + 1) = i + 1 + j by ring]
    ring
  have h2 : 3 * Fsum K a f i = ∑ j ∈ Finset.range K, g j := by
    rw [Fsum, Finset.mul_sum]
    refine Finset.sum_congr rfl (fun j hj => ?_)
    have hj' : K - j = (K - 1 - j) + 1 := by
      have := Finset.mem_range.mp hj; omega
    simp only [hg]
    rw [hj', pow_succ]
    ring
  have h3 := Finset.sum_range_succ' g K
  have h4 := Finset.sum_range_succ g K
  have h5 : g 0 = 3 ^ K * f i := by simp [hg, pS]
  have h6 : g K = 2 ^ pS a 0 K * f i := by
    simp only [hg]
    rw [Nat.sub_self, pow_zero, one_mul, pS_full ha i, hf i]
  omega

theorem Fsum_periodic {K : ℕ} {a : ℕ → ℕ} (ha : ∀ n, a (n + K) = a n) {f : ℕ → ℕ}
    (hf : ∀ n, f (n + K) = f n) (i : ℕ) : Fsum K a f (i + K) = Fsum K a f i := by
  unfold Fsum
  refine Finset.sum_congr rfl (fun j _ => ?_)
  have h1 : pS a (i + K) j = pS a i j := by
    unfold pS
    refine Finset.sum_congr rfl (fun m _ => ?_)
    rw [show i + K + m = (i + m) + K by ring, ha]
  rw [h1, show i + K + j = (i + j) + K by ring, hf]

theorem uniq {K : ℕ} {a : ℕ → ℕ} (ha : ∀ n, a (n + K) = a n) (δ : ℕ → ℤ)
    (hδ : ∀ n, δ (n + K) = δ n) (hrec : ∀ i, (2 : ℤ) ^ a i * δ (i + 1) = 3 * δ i)
    (hD : (2 : ℤ) ^ pS a 0 K ≠ 3 ^ K) (i : ℕ) : δ i = 0 := by
  have key : ∀ n, (2 : ℤ) ^ pS a i n * δ (i + n) = 3 ^ n * δ i := by
    intro n
    induction n with
    | zero => simp [pS]
    | succ n ih =>
      have h1 : pS a i (n + 1) = pS a i n + a (i + n) := by
        unfold pS; rw [Finset.sum_range_succ]
      rw [h1, pow_add]
      have := hrec (i + n)
      rw [show i + (n + 1) = i + n + 1 by ring]
      calc (2 : ℤ) ^ pS a i n * 2 ^ a (i + n) * δ (i + n + 1)
          = 2 ^ pS a i n * (2 ^ a (i + n) * δ (i + n + 1)) := by ring
        _ = 2 ^ pS a i n * (3 * δ (i + n)) := by rw [this]
        _ = 3 * (2 ^ pS a i n * δ (i + n)) := by ring
        _ = 3 ^ (n + 1) * δ i := by rw [ih]; ring
  have h := key K
  rw [pS_full ha i, hδ i] at h
  have : ((2 : ℤ) ^ pS a 0 K - 3 ^ K) * δ i = 0 := by linarith
  rcases mul_eq_zero.mp this with h | h
  · exact absurd (sub_eq_zero.mp h) hD
  · exact h

theorem gcd_step {D F F' f e : ℕ} (h2 : Nat.Coprime D 2) (h3 : Nat.Coprime D 3)
    (h : 2 ^ e * F' = 3 * F + D * f) : Nat.gcd D F' = Nat.gcd D F := by
  have c2 : Nat.Coprime (2 ^ e) D := Nat.Coprime.pow_left e h2.symm
  have c3 : Nat.Coprime 3 D := h3.symm
  rw [← Nat.Coprime.gcd_mul_left_cancel_right F' c2, h, Nat.gcd_add_mul_left_right,
    Nat.Coprime.gcd_mul_left_cancel_right F c3]

/-- The data of a cyclic word, indexed by `ℕ` with period `K`. -/
structure Setting where
  K : ℕ
  hK : 0 < K
  a : ℕ → ℕ
  per : ∀ n, a (n + K) = a n
  pos : ∀ n, 0 < a n
  M : ℕ
  hM : 0 < M
  t : ℕ → ℕ
  tper : ∀ n, t (n + K) = t n
  ht : ∀ n, M * t n + 1 = 2 ^ (a n - 1)
  tgcd : (Finset.range K).gcd t = 1
  hD : 3 ^ K < 2 ^ pS a 0 K

namespace Setting

variable (s : Setting)

def E : ℕ := pS s.a 0 s.K

def D : ℕ := 2 ^ s.E - 3 ^ s.K

def Cn (i : ℕ) : ℕ := Fsum s.K s.a (fun _ => 1) i

def Tn (i : ℕ) : ℕ := Fsum s.K s.a s.t i

theorem hDE : 3 ^ s.K < 2 ^ s.E := s.hD

theorem D_add : s.D + 3 ^ s.K = 2 ^ s.E := by
  have := s.hDE; unfold D; omega

theorem D_pos : 0 < s.D := by
  have := s.hDE; unfold D; omega

theorem E_pos : 0 < s.E := by
  rcases Nat.eq_zero_or_pos s.E with h | h
  · exfalso
    have h1 := s.hDE
    rw [h] at h1
    have := Nat.one_le_pow s.K 3 (by norm_num)
    omega
  · exact h

theorem D_odd : Odd s.D := by
  have h2 : Even (2 ^ s.E) := (Nat.even_pow' s.E_pos.ne').mpr even_two
  have h3 : Odd (3 ^ s.K) := Odd.pow (by decide)
  have h4 := s.D_add
  rcases Nat.even_or_odd s.D with h | h
  · exfalso
    have h5 : Odd (s.D + 3 ^ s.K) := h.add_odd h3
    rw [h4] at h5
    exact (Nat.not_even_iff_odd.mpr h5) h2
  · exact h

theorem cop2 : Nat.Coprime s.D 2 := s.D_odd.coprime_two_right

theorem cop3 : Nat.Coprime s.D 3 := by
  refine Nat.Coprime.symm ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr ?_)
  intro h
  have h1 : 3 ∣ 2 ^ s.E := by
    rw [← s.D_add]; exact dvd_add h (dvd_pow_self 3 s.hK.ne')
  have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h1
  omega

theorem rec_gen {f : ℕ → ℕ} (hf : ∀ n, f (n + s.K) = f n) (i : ℕ) :
    2 ^ s.a i * Fsum s.K s.a f (i + 1) = 3 * Fsum s.K s.a f i + s.D * f i := by
  have h := Fsum_rec s.per hf i
  have h' : s.D + 3 ^ s.K = 2 ^ pS s.a 0 s.K := s.D_add
  have : 2 ^ pS s.a 0 s.K * f i = s.D * f i + 3 ^ s.K * f i := by rw [← h']; ring
  omega

theorem recC (i : ℕ) : 2 ^ s.a i * s.Cn (i + 1) = 3 * s.Cn i + s.D := by
  have := s.rec_gen (f := fun _ => 1) (fun _ => rfl) i
  rw [mul_one] at this
  exact this

theorem recT (i : ℕ) : 2 ^ s.a i * s.Tn (i + 1) = 3 * s.Tn i + s.D * s.t i :=
  s.rec_gen s.tper i

theorem Cn_periodic : Function.Periodic s.Cn s.K := fun i =>
  Fsum_periodic s.per (fun _ => rfl) i

theorem Tn_periodic : Function.Periodic s.Tn s.K := fun i =>
  Fsum_periodic s.per s.tper i

theorem CT (i : ℕ) : s.Cn i + s.D = 2 * s.M * s.Tn i := by
  have hper : ∀ n, (fun i => (2 * (s.M : ℤ) * s.Tn i) - s.Cn i - s.D) (n + s.K) =
      (fun i => (2 * (s.M : ℤ) * s.Tn i) - s.Cn i - s.D) n := by
    intro n
    simp only
    rw [s.Tn_periodic n, s.Cn_periodic n]
  have hrec : ∀ i, (2 : ℤ) ^ s.a i *
      (fun i => (2 * (s.M : ℤ) * s.Tn i) - s.Cn i - s.D) (i + 1) =
      3 * (fun i => (2 * (s.M : ℤ) * s.Tn i) - s.Cn i - s.D) i := by
    intro i
    simp only
    have hC : (2 : ℤ) ^ s.a i * s.Cn (i + 1) = 3 * s.Cn i + s.D := by exact_mod_cast s.recC i
    have hT : (2 : ℤ) ^ s.a i * s.Tn (i + 1) = 3 * s.Tn i + s.D * s.t i := by
      exact_mod_cast s.recT i
    have h2a : (2 : ℤ) ^ s.a i = 2 * 2 ^ (s.a i - 1) := by
      rw [← pow_succ']; congr 1; have := s.pos i; omega
    have hMt : (s.M : ℤ) * s.t i + 1 = 2 ^ (s.a i - 1) := by exact_mod_cast s.ht i
    linear_combination (2 * (s.M : ℤ)) * hT - hC + (2 * (s.D : ℤ)) * hMt - (s.D : ℤ) * h2a
  have hne : (2 : ℤ) ^ pS s.a 0 s.K ≠ 3 ^ s.K := by
    have := s.hD
    exact_mod_cast this.ne'
  have h := uniq s.per (fun i => (2 * (s.M : ℤ) * s.Tn i) - s.Cn i - s.D) hper hrec hne i
  have h' : (2 * (s.M : ℤ) * s.Tn i) = s.Cn i + s.D := by linarith
  exact_mod_cast h'.symm

theorem Cn_pos (i : ℕ) : 0 < s.Cn i := by
  unfold Cn Fsum
  exact Finset.sum_pos (fun j _ => by positivity) (Finset.nonempty_range_iff.mpr s.hK.ne')

theorem Tn_pos (i : ℕ) : 0 < s.Tn i := by
  have h1 := s.CT i
  have h2 := s.Cn_pos i
  rcases Nat.eq_zero_or_pos (s.Tn i) with h | h
  · rw [h] at h1; have := s.D_pos; omega
  · exact h

theorem Cn_odd (i : ℕ) : Odd (s.Cn i) := by
  have h1 := s.recC i
  obtain ⟨k, hk⟩ : ∃ k, s.a i = k + 1 := ⟨s.a i - 1, by have := s.pos i; omega⟩
  rw [hk, pow_succ] at h1
  obtain ⟨r, hr⟩ := s.D_odd
  rw [Nat.odd_iff]
  have : 2 ^ k * 2 * s.Cn (i + 1) = 2 * (2 ^ k * s.Cn (i + 1)) := by ring
  omega

theorem gcd_Cn (i : ℕ) : Nat.gcd s.D (s.Cn i) = Nat.gcd s.D (s.Cn 0) := by
  induction i with
  | zero => rfl
  | succ i ih =>
    rw [← ih]
    exact gcd_step s.cop2 s.cop3 (f := 1) (by rw [mul_one]; exact s.recC i)

theorem gcd_Tn (i : ℕ) : Nat.gcd s.D (s.Tn i) = Nat.gcd s.D (s.Tn 0) := by
  induction i with
  | zero => rfl
  | succ i ih =>
    rw [← ih]
    exact gcd_step s.cop2 s.cop3 (s.recT i)

def tau : ℕ := Nat.gcd s.D (s.Tn 0)

def dd : ℕ := s.D / s.tau

def Un (i : ℕ) : ℕ := s.Tn i / s.tau

theorem tau_pos : 0 < s.tau := Nat.gcd_pos_of_pos_left _ s.D_pos

theorem tau_dvd_D : s.tau ∣ s.D := Nat.gcd_dvd_left _ _

theorem tau_dvd_Tn (i : ℕ) : s.tau ∣ s.Tn i := by
  have : s.tau = Nat.gcd s.D (s.Tn i) := (s.gcd_Tn i).symm
  rw [this]; exact Nat.gcd_dvd_right _ _

theorem D_eq : s.D = s.tau * s.dd := (Nat.mul_div_cancel' s.tau_dvd_D).symm

theorem Tn_eq (i : ℕ) : s.Tn i = s.tau * s.Un i := (Nat.mul_div_cancel' (s.tau_dvd_Tn i)).symm

theorem tau_eq_gcd : s.tau = (Finset.range s.K).gcd s.Tn := by
  apply Nat.dvd_antisymm
  · exact Finset.dvd_gcd_iff.mpr (fun i _ => s.tau_dvd_Tn i)
  · set c := (Finset.range s.K).gcd s.Tn with hc
    have hcT : ∀ n, c ∣ s.Tn n := by
      intro n
      rw [← s.Tn_periodic.map_mod_nat n]
      exact Finset.gcd_dvd (Finset.mem_range.mpr (Nat.mod_lt _ s.hK))
    have hcDt : ∀ i, c ∣ s.D * s.t i := by
      intro i
      have h1 : c ∣ 2 ^ s.a i * s.Tn (i + 1) := Dvd.dvd.mul_left (hcT _) _
      rw [s.recT i] at h1
      exact (Nat.dvd_add_right (Dvd.dvd.mul_left (hcT i) 3)).mp h1
    have hcD : c ∣ s.D := by
      have : c ∣ (Finset.range s.K).gcd (fun i => s.D * s.t i) :=
        Finset.dvd_gcd_iff.mpr (fun i _ => hcDt i)
      rw [Finset.gcd_mul_left, s.tgcd] at this
      simpa using this
    exact Nat.dvd_gcd hcD (hcT 0)

theorem Un_rec (i : ℕ) : 2 ^ s.a i * s.Un (i + 1) = 3 * s.Un i + s.dd * s.t i := by
  have h := s.recT i
  rw [s.Tn_eq (i + 1), s.Tn_eq i, s.D_eq] at h
  apply Nat.eq_of_mul_eq_mul_left s.tau_pos
  calc s.tau * (2 ^ s.a i * s.Un (i + 1)) = 2 ^ s.a i * (s.tau * s.Un (i + 1)) := by ring
    _ = 3 * (s.tau * s.Un i) + s.tau * s.dd * s.t i := h
    _ = s.tau * (3 * s.Un i + s.dd * s.t i) := by ring

theorem gcd_Un : (Finset.range s.K).gcd s.Un = 1 := by
  have h := s.tau_eq_gcd
  have h' : (Finset.range s.K).gcd s.Tn = s.tau * (Finset.range s.K).gcd s.Un := by
    have h2 : (Finset.range s.K).gcd s.Tn = (Finset.range s.K).gcd (fun i => s.tau * s.Un i) :=
      Finset.gcd_congr rfl (fun i _ => s.Tn_eq i)
    rw [h2, Finset.gcd_mul_left]
    simp
  rw [h'] at h
  exact Nat.eq_of_mul_eq_mul_left s.tau_pos (by rw [mul_one]; exact h.symm)

theorem cop_dd_Un (i : ℕ) : Nat.Coprime s.dd (s.Un i) := by
  have h : Nat.gcd s.D (s.Tn i) = s.tau := by rw [s.gcd_Tn i]; rfl
  rw [s.D_eq, s.Tn_eq i, Nat.gcd_mul_left] at h
  have : s.tau * Nat.gcd s.dd (s.Un i) = s.tau * 1 := by rw [h, mul_one]
  exact Nat.eq_of_mul_eq_mul_left s.tau_pos this

theorem Un_pos (i : ℕ) : 0 < s.Un i := by
  have h := s.Tn_pos i
  rw [s.Tn_eq i] at h
  exact Nat.pos_of_mul_pos_left h |> fun h => by simpa using h

theorem dd_pos : 0 < s.dd :=
  Nat.div_pos (Nat.le_of_dvd s.D_pos s.tau_dvd_D) s.tau_pos

theorem reduced_core (q : ℕ) (n : ℕ → ℕ) (hq : 0 < q)
    (hcop : ∀ i, Nat.Coprime (n i) q) (hx : ∀ i, n i * s.D = s.Cn i * q) :
    ∃ M2, s.dd = q * Nat.gcd s.M s.dd ∧ s.M = Nat.gcd s.M s.dd * M2 ∧
      ∀ i, n i + q = 2 * M2 * s.Un i := by
  have eq1 : ∀ i, (n i + q) * s.dd = 2 * s.M * s.Un i * q := by
    intro i
    apply Nat.eq_of_mul_eq_mul_left s.tau_pos
    calc s.tau * ((n i + q) * s.dd) = (n i + q) * s.D := by rw [s.D_eq]; ring
      _ = n i * s.D + q * s.D := by ring
      _ = s.Cn i * q + s.D * q := by rw [hx i]; ring
      _ = (s.Cn i + s.D) * q := by ring
      _ = 2 * s.M * s.Tn i * q := by rw [s.CT i]
      _ = s.tau * (2 * s.M * s.Un i * q) := by rw [s.Tn_eq i]; ring
  have hqd : q ∣ s.dd := by
    have h1 : q ∣ (n 0 + q) * s.dd := by
      rw [eq1 0]; exact Dvd.intro_left _ rfl
    have h2 : (n 0 + q) * s.dd = n 0 * s.dd + q * s.dd := by ring
    rw [h2] at h1
    have h3 : q ∣ n 0 * s.dd := (Nat.dvd_add_left (dvd_mul_right q s.dd)).mp h1
    exact (hcop 0).symm.dvd_of_dvd_mul_left h3
  obtain ⟨r, hr⟩ := hqd
  have hr_pos : 0 < r := by
    rcases Nat.eq_zero_or_pos r with h | h
    · have := s.dd_pos; rw [hr, h] at this; omega
    · exact h
  have eq2 : ∀ i, (n i + q) * r = 2 * s.M * s.Un i := by
    intro i
    apply Nat.eq_of_mul_eq_mul_left hq
    have := eq1 i
    rw [hr] at this
    calc q * ((n i + q) * r) = (n i + q) * (q * r) := by ring
      _ = 2 * s.M * s.Un i * q := this
      _ = q * (2 * s.M * s.Un i) := by ring
  have hrdd : r ∣ s.dd := Dvd.intro_left q hr.symm
  have hrM : r ∣ s.M := by
    have h1 : r ∣ 2 * s.M * s.Un 0 := by rw [← eq2 0]; exact dvd_mul_left _ _
    have hcU : Nat.Coprime r (s.Un 0) := Nat.Coprime.coprime_dvd_left hrdd (s.cop_dd_Un 0)
    have h2 : r ∣ 2 * s.M := hcU.dvd_of_dvd_mul_right h1
    have hrD : r ∣ s.D := by rw [s.D_eq]; exact Dvd.dvd.mul_left hrdd _
    have hc2 : Nat.Coprime r 2 := Nat.Coprime.coprime_dvd_left hrD s.cop2
    exact hc2.dvd_of_dvd_mul_left h2
  obtain ⟨M2, hM2⟩ := hrM
  have e3 : ∀ i, n i + q = 2 * M2 * s.Un i := by
    intro i
    apply Nat.eq_of_mul_eq_mul_left hr_pos
    have := eq2 i
    rw [hM2] at this
    calc r * (n i + q) = (n i + q) * r := by ring
      _ = 2 * (r * M2) * s.Un i := this
      _ = r * (2 * M2 * s.Un i) := by ring
  have hg : Nat.gcd s.M s.dd = r := by
    have h1 : Nat.gcd s.M s.dd = r * Nat.gcd M2 q := by
      rw [hM2, hr, mul_comm q r, Nat.gcd_mul_left]
    have h2 : Nat.gcd M2 q = 1 := by
      have d1 : Nat.gcd M2 q ∣ n 0 + q := by
        rw [e3 0]
        exact Dvd.dvd.mul_right (Dvd.dvd.mul_left (Nat.gcd_dvd_left _ _) 2) _
      have d2 : Nat.gcd M2 q ∣ q := Nat.gcd_dvd_right _ _
      have d3 : Nat.gcd M2 q ∣ n 0 := (Nat.dvd_add_left d2).mp d1
      exact Nat.dvd_one.mp (Nat.Coprime.gcd_eq_one (hcop 0) ▸ Nat.dvd_gcd d3 d2)
    rw [h1, h2, mul_one]
  exact ⟨M2, by rw [hg]; exact hr, by rw [hg]; exact hM2, e3⟩

end Setting

section Bridge

variable {K : ℕ} [NeZero K]

/-- A word read as a `K`-periodic sequence on `ℕ`. -/
def aN (e : Fin K → ℕ) (n : ℕ) : ℕ := e (Fin.ofNat K n)

/-- `t` read as a `K`-periodic sequence on `ℕ`. -/
def tN (e : Fin K → ℕ) (n : ℕ) : ℕ := t e (Fin.ofNat K n)

theorem fin_add_ofNat (i x : Fin K) : i + x = Fin.ofNat K (i.val + x.val) := by
  apply Fin.ext
  simp [Fin.val_add]

theorem ofNat_val (i : Fin K) : Fin.ofNat K i.val = i := by
  apply Fin.ext
  simp

theorem ofNat_period (n : ℕ) : Fin.ofNat K (n + K) = Fin.ofNat K n := by
  apply Fin.ext
  simp

theorem fin_succ_val (i : Fin K) : ((i + 1 : Fin K) : ℕ) = (i.val + 1) % K := by
  rw [Fin.val_add]
  simp [Nat.add_mod]

omit [NeZero K] in
theorem sum_filter_lt (g : ℕ → ℕ) (j : Fin K) :
    ∑ x ∈ Finset.univ.filter (· < j), g x.val = ∑ m ∈ Finset.range j.val, g m := by
  rw [Finset.sum_filter]
  simp only [Fin.lt_def]
  rw [Fin.sum_univ_eq_sum_range (fun m => if m < j.val then g m else 0) K]
  rw [← Finset.sum_filter]
  congr 1
  ext m
  simp only [Finset.mem_filter, Finset.mem_range]
  have := j.isLt
  omega

theorem partialSum_rotate (e : Fin K → ℕ) (i j : Fin K) :
    partialSum (rotate e i) j = pS (aN e) i.val j.val := by
  unfold partialSum rotate pS
  have : ∀ x : Fin K, e (i + x) = aN e (i.val + x.val) := by
    intro x; rw [fin_add_ofNat]; rfl
  simp only [this]
  exact sum_filter_lt (fun m => aN e (i.val + m)) j

theorem C_eq (e : Fin K → ℕ) (i : Fin K) :
    C e i = Fsum K (aN e) (fun _ => 1) i.val := by
  unfold C affineNumerator Fsum
  simp only [partialSum_rotate, mul_one]
  exact Fin.sum_univ_eq_sum_range (fun j => 3 ^ (K - 1 - j) * 2 ^ pS (aN e) i.val j) K

theorem T_eq (e : Fin K → ℕ) (i : Fin K) :
    T e i = Fsum K (aN e) (tN e) i.val := by
  unfold T shiftedNumerator Fsum
  have : ∀ x : Fin K, rotate (t e) i x = tN e (i.val + x.val) := by
    intro x; unfold rotate tN; rw [fin_add_ofNat]
  simp only [partialSum_rotate, this]
  exact Fin.sum_univ_eq_sum_range
    (fun j => 3 ^ (K - 1 - j) * 2 ^ pS (aN e) i.val j * tN e (i.val + j)) K

theorem E_eq (e : Fin K → ℕ) : E e = pS (aN e) 0 K := by
  unfold E pS
  have := Fin.sum_univ_eq_sum_range (fun m => aN e (0 + m)) K
  rw [← this]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  simp [aN]

omit [NeZero K] in
theorem univ_gcd_eq_range (f : ℕ → ℕ) :
    (Finset.univ : Finset (Fin K)).gcd (fun i => f i.val) = (Finset.range K).gcd f := by
  apply Nat.dvd_antisymm
  · refine Finset.dvd_gcd_iff.mpr (fun m hm => ?_)
    exact Finset.gcd_dvd (f := fun i : Fin K => f i.val)
      (Finset.mem_univ ⟨m, Finset.mem_range.mp hm⟩)
  · exact Finset.dvd_gcd_iff.mpr (fun i _ => Finset.gcd_dvd (Finset.mem_range.mpr i.isLt))

theorem gcd_pow_sub_one {ι : Type} (Q : ℕ) (m : ι → ℕ) (s : Finset ι) :
    s.gcd (fun i => Q ^ m i - 1) = Q ^ s.gcd m - 1 := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    rw [Finset.gcd_insert, Finset.gcd_insert, ih]
    exact Nat.pow_sub_one_gcd_pow_sub_one _ _ _

theorem M_pos (e : Fin K → ℕ) (hH : 0 < H e) : 0 < M e := by
  unfold M
  have := Nat.one_lt_two_pow hH.ne'
  omega

theorem M_dvd (e : Fin K → ℕ) (i : Fin K) : M e ∣ 2 ^ (e i - 1) - 1 :=
  Nat.pow_sub_one_dvd_pow_sub_one 2 (Finset.gcd_dvd (Finset.mem_univ i))

theorem t_spec (e : Fin K → ℕ) (i : Fin K) : M e * t e i + 1 = 2 ^ (e i - 1) := by
  have h1 : M e * t e i = 2 ^ (e i - 1) - 1 := Nat.mul_div_cancel' (M_dvd e i)
  have := Nat.one_le_two_pow (n := e i - 1)
  omega

theorem univ_gcd_t (e : Fin K → ℕ) (hH : 0 < H e) :
    (Finset.univ : Finset (Fin K)).gcd (t e) = 1 := by
  have hdvd : ∀ i, H e ∣ e i - 1 := fun i => Finset.gcd_dvd (Finset.mem_univ i)
  obtain ⟨m, hmm⟩ : ∃ m : Fin K → ℕ, ∀ i, e i - 1 = H e * m i :=
    ⟨fun i => (e i - 1) / H e, fun i => (Nat.mul_div_cancel' (hdvd i)).symm⟩
  have h1 : Finset.univ.gcd m = 1 := by
    have h2 : H e = H e * Finset.univ.gcd m := by
      calc H e = Finset.univ.gcd (fun i => e i - 1) := rfl
        _ = Finset.univ.gcd (fun i => H e * m i) := Finset.gcd_congr rfl (fun i _ => hmm i)
        _ = H e * Finset.univ.gcd m := by rw [Finset.gcd_mul_left]; simp
    exact Nat.eq_of_mul_eq_mul_left hH (by rw [mul_one]; exact h2.symm)
  have h3 : Finset.univ.gcd (fun i => 2 ^ (e i - 1) - 1) = M e := by
    have : ∀ i, 2 ^ (e i - 1) - 1 = (2 ^ H e) ^ m i - 1 := by
      intro i; rw [← pow_mul, ← hmm i]
    rw [Finset.gcd_congr rfl (fun i _ => this i), gcd_pow_sub_one, h1]
    simp [M]
  have h4 : M e * Finset.univ.gcd (t e) = M e := by
    calc M e * Finset.univ.gcd (t e) = Finset.univ.gcd (fun i => M e * t e i) := by
          rw [Finset.gcd_mul_left]; simp
      _ = Finset.univ.gcd (fun i => 2 ^ (e i - 1) - 1) :=
          Finset.gcd_congr rfl (fun i _ => Nat.mul_div_cancel' (M_dvd e i))
      _ = M e := h3
  exact Nat.eq_of_mul_eq_mul_left (M_pos e hH) (by rw [mul_one]; exact h4)

/-- The periodic-sequence setting of a word satisfying the hypotheses. -/
def mkSetting (e : Fin K → ℕ) (hpos : ∀ i, 0 < e i) (hD : 0 < D e) (hH : 0 < H e) :
    Setting where
  K := K
  hK := Nat.pos_of_ne_zero (NeZero.ne K)
  a := aN e
  per := fun n => by simp only [aN, ofNat_period]
  pos := fun n => hpos _
  M := M e
  hM := M_pos e hH
  t := tN e
  tper := fun n => by simp only [tN, ofNat_period]
  ht := fun n => t_spec e _
  tgcd := by
    have := univ_gcd_t e hH
    rw [← this, ← univ_gcd_eq_range]
    exact Finset.gcd_congr rfl (fun i _ => by simp [tN])
  hD := by
    rw [← E_eq]
    unfold D at hD
    omega

end Bridge

section Identify

variable {K : ℕ} [NeZero K] (e : Fin K → ℕ) (hpos : ∀ i, 0 < e i) (hD : 0 < D e)
  (hH : 0 < H e)

theorem mk_D : (mkSetting e hpos hD hH).D = D e := by
  unfold Setting.D Setting.E D
  rw [E_eq]
  rfl

theorem mk_Cn (i : Fin K) : (mkSetting e hpos hD hH).Cn i.val = C e i :=
  (C_eq e i).symm

theorem mk_Tn (i : Fin K) : (mkSetting e hpos hD hH).Tn i.val = T e i :=
  (T_eq e i).symm

theorem mk_tau : (mkSetting e hpos hD hH).tau = tau e := by
  unfold Setting.tau tau
  rw [mk_D, ← mk_Tn e hpos hD hH 0]
  simp

theorem mk_dd : (mkSetting e hpos hD hH).dd = dd e := by
  unfold Setting.dd dd
  rw [mk_D, mk_tau]

theorem mk_Un (i : Fin K) : (mkSetting e hpos hD hH).Un i.val = U e i := by
  unfold Setting.Un U
  rw [mk_Tn, mk_tau]

theorem mk_t (i : Fin K) : (mkSetting e hpos hD hH).t i.val = t e i := by
  simp [mkSetting, tN]

theorem mk_a (i : Fin K) : (mkSetting e hpos hD hH).a i.val = e i := by
  simp [mkSetting, aN]

theorem mk_Cn_per : Function.Periodic (mkSetting e hpos hD hH).Cn K :=
  (mkSetting e hpos hD hH).Cn_periodic

theorem mk_Un_per : Function.Periodic (mkSetting e hpos hD hH).Un K := by
  intro n
  have h : (mkSetting e hpos hD hH).Tn (n + K) = (mkSetting e hpos hD hH).Tn n :=
    (mkSetting e hpos hD hH).Tn_periodic n
  unfold Setting.Un
  rw [h]

theorem mk_Cn_ofNat (m : ℕ) :
    (mkSetting e hpos hD hH).Cn m = C e (Fin.ofNat K m) := by
  rw [← (mk_Cn_per e hpos hD hH).map_mod_nat m, ← mk_Cn e hpos hD hH]
  simp

theorem mk_Cn_succ (i : Fin K) :
    (mkSetting e hpos hD hH).Cn (i.val + 1) = C e (i + 1) := by
  rw [← mk_Cn e hpos hD hH, fin_succ_val, (mk_Cn_per e hpos hD hH).map_mod_nat]

theorem mk_Un_succ (i : Fin K) :
    (mkSetting e hpos hD hH).Un (i.val + 1) = U e (i + 1) := by
  rw [← mk_Un e hpos hD hH, fin_succ_val, (mk_Un_per e hpos hD hH).map_mod_nat]

end Identify

section Main

variable {K : ℕ} [NeZero K] (e : Fin K → ℕ) (hpos : ∀ i, 0 < e i) (hD : 0 < D e)
  (hH : 0 < H e)

include hpos hD hH

theorem part_cycle (i : Fin K) :
    0 < cycleValue e i ∧
      (2 : ℚ) ^ e i * cycleValue e (i + 1) = 3 * cycleValue e i + 1 := by
  have hDq : (0 : ℚ) < D e := by exact_mod_cast hD
  have hCpos : 0 < C e i := by
    rw [← mk_Cn e hpos hD hH i]; exact (mkSetting e hpos hD hH).Cn_pos _
  have hrec : 2 ^ e i * C e (i + 1) = 3 * C e i + D e := by
    have := (mkSetting e hpos hD hH).recC i.val
    rw [mk_a, mk_Cn_succ, mk_Cn, mk_D] at this
    exact this
  have hq : (2 : ℚ) ^ e i * C e (i + 1) = 3 * C e i + D e := by exact_mod_cast hrec
  refine ⟨div_pos (by exact_mod_cast hCpos) hDq, ?_⟩
  unfold cycleValue
  field_simp
  linarith

theorem part_exists : ∃ (q : ℕ) (n : Fin K → ℕ), Reduced e q n := by
  have hg : ∀ i : Fin K, Nat.gcd (D e) (C e i) = Nat.gcd (D e) (C e 0) := by
    intro i
    have h1 := (mkSetting e hpos hD hH).gcd_Cn i.val
    rw [mk_D, mk_Cn] at h1
    have h0 : (mkSetting e hpos hD hH).Cn 0 = C e 0 := by
      simpa using mk_Cn e hpos hD hH 0
    rw [h0] at h1
    exact h1
  have hgpos : 0 < Nat.gcd (D e) (C e 0) := Nat.gcd_pos_of_pos_left _ hD
  have hgD : Nat.gcd (D e) (C e 0) ∣ D e := Nat.gcd_dvd_left _ _
  have hgC : ∀ i, Nat.gcd (D e) (C e 0) ∣ C e i := fun i => by
    rw [← hg i]; exact Nat.gcd_dvd_right _ _
  have hDodd : Odd (D e) := by
    have := (mkSetting e hpos hD hH).D_odd; rwa [mk_D] at this
  have hCodd : ∀ i, Odd (C e i) := fun i => by
    have := (mkSetting e hpos hD hH).Cn_odd i.val; rwa [mk_Cn] at this
  have hCpos : ∀ i, 0 < C e i := fun i => by
    have := (mkSetting e hpos hD hH).Cn_pos i.val; rwa [mk_Cn] at this
  have hg0 : ((Nat.gcd (D e) (C e 0) : ℕ) : ℚ) ≠ 0 := by exact_mod_cast hgpos.ne'
  have hD0 : ((D e : ℕ) : ℚ) ≠ 0 := by exact_mod_cast hD.ne'
  refine ⟨D e / Nat.gcd (D e) (C e 0), fun i => C e i / Nat.gcd (D e) (C e 0), ?_⟩
  refine ⟨Nat.div_pos (Nat.le_of_dvd hD hgD) hgpos,
    Odd.of_dvd_nat hDodd (Nat.div_dvd_of_dvd hgD), fun i => ⟨?_, ?_, ?_, ?_⟩⟩
  · exact Nat.div_pos (Nat.le_of_dvd (hCpos i) (hgC i)) hgpos
  · exact Odd.of_dvd_nat (hCodd i) (Nat.div_dvd_of_dvd (hgC i))
  · unfold cycleValue
    rw [Nat.cast_div (hgC i) hg0, Nat.cast_div hgD hg0]
    field_simp
  · have := Nat.coprime_div_gcd_div_gcd (m := D e) (n := C e i)
      (by rw [hg i]; exact hgpos)
    rw [hg i] at this
    exact this.symm

theorem part_core (q : ℕ) (n : Fin K → ℕ) (hr : Reduced e q n) :
    ∃ M2 : ℕ, dd e = q * Nat.gcd (M e) (dd e) ∧ M e = Nat.gcd (M e) (dd e) * M2 ∧
      ∀ i, n i + q = 2 * M2 * U e i := by
  obtain ⟨hq, -, hni⟩ := hr
  have hq0 : (q : ℚ) ≠ 0 := by exact_mod_cast hq.ne'
  have hD0 : ((D e : ℕ) : ℚ) ≠ 0 := by exact_mod_cast hD.ne'
  have hx : ∀ m : ℕ, n (Fin.ofNat K m) * (mkSetting e hpos hD hH).D =
      (mkSetting e hpos hD hH).Cn m * q := by
    intro m
    have h := (hni (Fin.ofNat K m)).2.2.1
    unfold cycleValue at h
    rw [div_eq_div_iff hq0 hD0] at h
    rw [mk_Cn_ofNat, mk_D]
    exact_mod_cast h
  obtain ⟨M2, h1, h2, h3⟩ := (mkSetting e hpos hD hH).reduced_core q
    (fun m => n (Fin.ofNat K m)) hq (fun m => (hni _).2.2.2) hx
  refine ⟨M2, ?_, ?_, ?_⟩
  · rw [← mk_dd e hpos hD hH]; exact h1
  · have h2' := h2
    rw [mk_dd] at h2'
    exact h2'
  · intro i
    have := h3 i.val
    simp only [ofNat_val] at this
    rw [mk_Un] at this
    exact this

theorem univ_gcd_U : (Finset.univ : Finset (Fin K)).gcd (U e) = 1 := by
  have h := (mkSetting e hpos hD hH).gcd_Un
  rw [← univ_gcd_eq_range] at h
  rw [← h]
  exact Finset.gcd_congr rfl (fun i _ => (mk_Un e hpos hD hH i).symm)

theorem gcd_eq_of_spec (q : ℕ) (n : Fin K → ℕ) (M2 : ℕ)
    (h : ∀ i, n i + q = 2 * M2 * U e i) :
    (Finset.univ : Finset (Fin K)).gcd (fun i => n i + q) = 2 * M2 := by
  calc (Finset.univ : Finset (Fin K)).gcd (fun i => n i + q)
      = Finset.univ.gcd (fun i => 2 * M2 * U e i) := Finset.gcd_congr rfl (fun i _ => h i)
    _ = 2 * M2 * Finset.univ.gcd (U e) := by rw [Finset.gcd_mul_left]; simp
    _ = 2 * M2 := by rw [univ_gcd_U e hpos hD hH, mul_one]

theorem all_gt_one (hlt : dd e < M e) (i : Fin K) : 1 < cycleValue e i := by
  have h1 : C e i + D e = 2 * M e * T e i := by
    have := (mkSetting e hpos hD hH).CT i.val
    rw [mk_Cn, mk_D, mk_Tn] at this
    exact this
  have h2 := (mkSetting e hpos hD hH).Tn_eq i.val
  rw [mk_Tn, mk_tau, mk_Un] at h2
  have h3 := (mkSetting e hpos hD hH).D_eq
  rw [mk_D, mk_tau, mk_dd] at h3
  have hU : 0 < U e i := by
    have := (mkSetting e hpos hD hH).Un_pos i.val; rwa [mk_Un] at this
  have hτ : 0 < tau e := by
    have := (mkSetting e hpos hD hH).tau_pos; rwa [mk_tau] at this
  have hMU : dd e < M e * U e i := lt_of_lt_of_le hlt (Nat.le_mul_of_pos_right _ hU)
  have h4 : tau e * dd e < tau e * (M e * U e i) := Nat.mul_lt_mul_of_pos_left hMU hτ
  have h5 : C e i + D e = 2 * (tau e * (M e * U e i)) := by
    have : (2 : ℕ) * M e * T e i = 2 * (tau e * (M e * U e i)) := by rw [h2]; ring
    omega
  have h6 : D e < C e i := by omega
  have hDq : (0 : ℚ) < D e := by exact_mod_cast hD
  unfold cycleValue
  rw [one_lt_div hDq]
  exact_mod_cast h6

theorem E_lt_two_mul (hx : ∀ i, 1 < cycleValue e i) : E e < 2 * K := by
  have hxpos : ∀ i, 0 < cycleValue e i := fun i => lt_trans zero_lt_one (hx i)
  have hrec : ∀ i, (2 : ℚ) ^ (e i) * cycleValue e (i + 1) = 3 * cycleValue e i + 1 :=
    fun i => (part_cycle e hpos hD hH i).2
  have h1 : ∀ i ∈ (Finset.univ : Finset (Fin K)),
      (2 : ℚ) ^ (e i) < 4 * cycleValue e i / cycleValue e (i + 1) := by
    intro i _
    rw [lt_div_iff₀ (hxpos _)]
    have := hrec i
    have := hx i
    linarith
  have h2 := Finset.prod_lt_prod_of_nonempty₀ (fun i _ => by positivity) h1
    Finset.univ_nonempty
  have h3 : ∏ i : Fin K, (4 * cycleValue e i / cycleValue e (i + 1)) = 4 ^ K := by
    rw [Finset.prod_div_distrib, Finset.prod_mul_distrib, Finset.prod_const,
      Finset.card_univ, Fintype.card_fin]
    have : ∏ i : Fin K, cycleValue e (i + 1) = ∏ i : Fin K, cycleValue e i :=
      Fintype.prod_equiv (Equiv.addRight 1) _ _ (fun i => rfl)
    rw [this]
    have hne : ∏ i : Fin K, cycleValue e i ≠ 0 :=
      Finset.prod_ne_zero_iff.mpr (fun i _ => (hxpos i).ne')
    field_simp
  rw [Finset.prod_pow_eq_pow_sum, h3] at h2
  have h4 : (2 : ℚ) ^ (E e) < (2 : ℚ) ^ (2 * K) := by
    rw [pow_mul]; norm_num; exact h2
  exact_mod_cast (pow_lt_pow_iff_right₀ (by norm_num)).mp h4

omit hpos hH in
theorem logb_lt : Real.logb 2 3 < (E e : ℝ) / K := by
  have hK : (0 : ℝ) < K := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne K)
  rw [lt_div_iff₀ hK]
  have h3 : (3 : ℝ) ^ K < 2 ^ (E e) := by
    unfold D at hD
    have : 3 ^ K < 2 ^ E e := by omega
    exact_mod_cast this
  calc Real.logb 2 3 * K = Real.logb 2 (3 ^ K) := by rw [Real.logb_pow]; ring
    _ < Real.logb 2 (2 ^ E e) := Real.logb_lt_logb (by norm_num) (by positivity) h3
    _ = E e := by rw [Real.logb_pow, Real.logb_self_eq_one (by norm_num)]; ring

theorem part_main (q : ℕ) (n : Fin K → ℕ) (hr : Reduced e q n) :
    tau e = Finset.univ.gcd (T e) ∧
      (∀ i, 0 < U e i) ∧
      ((Finset.univ.gcd (fun i => n i + q) : ℕ) : ℚ) / (2 * (q : ℚ)) =
        (M e : ℚ) / (dd e : ℚ) ∧
      Finset.univ.gcd (U e) = 1 ∧
      (∀ i, 2 ^ e i * U e (i + 1) = 3 * U e i + dd e * t e i) ∧
      q = dd e / Nat.gcd (M e) (dd e) ∧
      ((Finset.univ.gcd (fun i => n i + q) : ℕ) : ℚ) / 2 =
        (M e : ℚ) / (Nat.gcd (M e) (dd e) : ℚ) ∧
      (dd e < M e → ∀ i, 1 < cycleValue e i) ∧
      (2 * q < Finset.univ.gcd (fun i => n i + q) →
        2 ≤ H e ∧ Real.logb 2 3 < (E e : ℝ) / K ∧ (E e : ℝ) / K < 2) := by
  have hq : 0 < q := hr.1
  obtain ⟨M2, hdd, hM, hn⟩ := part_core e hpos hD hH q n hr
  have hG := gcd_eq_of_spec e hpos hD hH q n M2 hn
  have hMpos : 0 < M e := M_pos e hH
  have hddpos : 0 < dd e := by
    have := (mkSetting e hpos hD hH).dd_pos; rwa [mk_dd] at this
  have hhpos : 0 < Nat.gcd (M e) (dd e) := Nat.gcd_pos_of_pos_left _ hMpos
  have hq0 : (q : ℚ) ≠ 0 := by exact_mod_cast hq.ne'
  have hh0 : ((Nat.gcd (M e) (dd e) : ℕ) : ℚ) ≠ 0 := by exact_mod_cast hhpos.ne'
  have hd0 : ((dd e : ℕ) : ℚ) ≠ 0 := by exact_mod_cast hddpos.ne'
  have hddq : (dd e : ℚ) = q * (Nat.gcd (M e) (dd e) : ℕ) := by exact_mod_cast hdd
  have hMq : (M e : ℚ) = (Nat.gcd (M e) (dd e) : ℕ) * M2 := by exact_mod_cast hM
  generalize Nat.gcd (M e) (dd e) = h at hdd hM hhpos hh0 hddq hMq ⊢
  refine ⟨?_, ?_, ?_, univ_gcd_U e hpos hD hH, ?_, ?_, ?_, all_gt_one e hpos hD hH, ?_⟩
  · have h := (mkSetting e hpos hD hH).tau_eq_gcd
    rw [mk_tau] at h
    rw [h, ← univ_gcd_eq_range]
    exact Finset.gcd_congr rfl (fun i _ => mk_Tn e hpos hD hH i)
  · intro i
    have := (mkSetting e hpos hD hH).Un_pos i.val
    rwa [mk_Un] at this
  · rw [hG, hddq, hMq]
    push_cast
    field_simp
  · intro i
    have := (mkSetting e hpos hD hH).Un_rec i.val
    rw [mk_a, mk_Un_succ, mk_Un, mk_dd, mk_t] at this
    exact this
  · exact (Nat.div_eq_of_eq_mul_left hhpos hdd).symm
  · rw [hG, hMq]
    push_cast
    field_simp
  · intro hlt
    rw [hG] at hlt
    have hq2 : q < M2 := by omega
    have hdM : dd e < M e := by
      rw [hdd, hM]
      calc q * h < M2 * h := Nat.mul_lt_mul_of_pos_right hq2 hhpos
        _ = h * M2 := by ring
    have hx := all_gt_one e hpos hD hH hdM
    refine ⟨?_, logb_lt e hD, ?_⟩
    · by_contra hlt2
      have h1 : H e = 1 := by omega
      have : M e = 1 := by unfold M; rw [h1]; norm_num
      omega
    · have hK : (0 : ℝ) < K := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne K)
      rw [div_lt_iff₀ hK]
      exact_mod_cast E_lt_two_mul e hpos hD hH hx

end Main

/-- Claim L2731: the exact cyclic denominator of the shifted gcd. -/
theorem claim : statement := by
  intro K _ e hpos hD hH
  exact ⟨part_cycle e hpos hD hH, part_exists e hpos hD hH, part_main e hpos hD hH⟩

end Collatz.L2731
