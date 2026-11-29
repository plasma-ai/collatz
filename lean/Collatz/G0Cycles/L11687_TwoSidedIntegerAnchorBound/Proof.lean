/-
Collatz/G0Cycles/L11687_TwoSidedIntegerAnchorBound/Proof.lean -- proof of
claim L11687.

Wiki claim: wiki/theory/g0_cycles/L11687_two_sided_integer_anchor_bound (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Carry at an arbitrary phase `c` of the periodic word (`carryAt`), the
  period-sum invariance (`sum_period`), the carry step identity
  `2^(u c) * C(c+1) = m * C(c) + D` (`carryAt_step`) and the odd parity
  of `D` and of every carry.
* The difference `z i = D * x_(j+i) - d * C(i)` of the source and the
  anchor satisfies `2^(u i) * z(i+1) = m * z i` wherever the letters
  agree; forward agreement gives `2^f * z(q) = m^q * M`, backward
  agreement `2^e * M = m^p * z(-p)`, and coprimality of 2 and m turns
  these into `2^f * m^p ∣ M`.
* `M = 0` forces the source to coincide with the anchor along the whole
  future (odd parts and 2-adic valuations match), so the words are
  conjugate; hence `M ≠ 0` and `2^f * m^p ≤ |M|`.
* The height estimate: along the orbit, `log x_i` minus the clock
  `i log 3 - P_i log 2` is nondecreasing with total rise `Lambda`, each
  step rising by `log (1 + 1/(3 x_i)) ≤ 1/(3 x_i)`; comparing the
  argument of the minimum with an arbitrary phase gives the maximum
  estimate.
-/
import Collatz.G0Cycles.L11687_TwoSidedIntegerAnchorBound.Statement

namespace Collatz.L11687

/-- The carry `SUM_{i<n} m^{n-1-i} 2^{E_i}` at phase `c` of `u`. -/
def carryAt (m n : ℕ) (u : ℤ → ℕ) (c : ℤ) : ℤ :=
  ∑ i ∈ Finset.range n, (m : ℤ) ^ (n - 1 - i) * 2 ^ (∑ l ∈ Finset.range i, u (c + l))

lemma carryAt_zero (m n : ℕ) (u : ℤ → ℕ) : carryAt m n u 0 = wordCarry m n u := by
  simp [carryAt, wordCarry]

lemma sum_period {n : ℕ} {u : ℤ → ℕ} (hu : ∀ i, u (i + n) = u i) (c : ℤ) :
    ∑ l ∈ Finset.range n, u (c + l) = wordSum n u := by
  have step : ∀ c : ℤ, ∑ l ∈ Finset.range n, u (c + 1 + l) =
      ∑ l ∈ Finset.range n, u (c + l) := by
    intro c
    have h1 := Finset.sum_range_succ (fun l : ℕ => u (c + l)) n
    have h2 := Finset.sum_range_succ' (fun l : ℕ => u (c + l)) n
    have e : ∀ l : ℕ, c + ((l + 1 : ℕ) : ℤ) = c + 1 + l := by
      intro l; push_cast; ring
    simp only [e] at h2
    have e3 := hu c
    simp only [Nat.cast_zero, add_zero] at h2
    omega
  refine Int.induction_on c (by simp [wordSum]) (fun i ih => ?_) (fun i ih => ?_)
  · rw [step, ih]
  · have := step (-(i : ℤ) - 1)
    simp only [sub_add_cancel] at this
    rw [← this]
    exact ih

lemma carry_aux (F : ℕ → ℤ) (m : ℤ) (n : ℕ) :
    ∑ i ∈ Finset.range n, m ^ (n - 1 - i) * F (i + 1) + m ^ n * F 0 =
      m * ∑ i ∈ Finset.range n, m ^ (n - 1 - i) * F i + F n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ (fun i => m ^ (n + 1 - 1 - i) * F i)]
    have h1 : ∑ i ∈ Finset.range n, m ^ (n + 1 - 1 - i) * F (i + 1) =
        m * ∑ i ∈ Finset.range n, m ^ (n - 1 - i) * F (i + 1) := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl (fun i hi => ?_)
      have : n + 1 - 1 - i = (n - 1 - i) + 1 := by
        have := Finset.mem_range.1 hi; omega
      rw [this, pow_succ]; ring
    have h2 : ∑ i ∈ Finset.range n, m ^ (n + 1 - 1 - i) * F i =
        m * ∑ i ∈ Finset.range n, m ^ (n - 1 - i) * F i := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl (fun i hi => ?_)
      have : n + 1 - 1 - i = (n - 1 - i) + 1 := by
        have := Finset.mem_range.1 hi; omega
      rw [this, pow_succ]; ring
    rw [h1, h2]
    simp only [Nat.add_sub_cancel, Nat.sub_self, pow_zero, one_mul, pow_succ]
    linear_combination m * ih

lemma carryAt_step {m n : ℕ} {u : ℤ → ℕ} (hu : ∀ i, u (i + n) = u i) (c : ℤ) :
    (2 : ℤ) ^ u c * carryAt m n u (c + 1) =
      (m : ℤ) * carryAt m n u c + wordDenom m n u := by
  set F : ℕ → ℤ := fun i => 2 ^ (∑ l ∈ Finset.range i, u (c + l)) with hF
  have key := carry_aux F (m : ℤ) n
  have hsucc : ∀ i : ℕ, F (i + 1) = 2 ^ u c * 2 ^ (∑ l ∈ Finset.range i, u (c + 1 + l)) := by
    intro i
    simp only [hF]
    rw [← pow_add, Finset.sum_range_succ']
    congr 1
    have e : ∀ l : ℕ, c + ((l + 1 : ℕ) : ℤ) = c + 1 + l := by
      intro l; push_cast; ring
    simp only [e, Nat.cast_zero, add_zero]
    ring
  have hFn : F n = 2 ^ wordSum n u := by
    simp only [hF]; rw [sum_period hu c]
  have hF0 : F 0 = 1 := by simp [hF]
  have e1 : carryAt m n u (c + 1) = ∑ i ∈ Finset.range n,
      (m : ℤ) ^ (n - 1 - i) * 2 ^ (∑ l ∈ Finset.range i, u (c + 1 + l)) := rfl
  rw [e1, Finset.mul_sum]
  unfold wordDenom
  have : ∑ i ∈ Finset.range n, (2 : ℤ) ^ u c *
      ((m : ℤ) ^ (n - 1 - i) * 2 ^ (∑ l ∈ Finset.range i, u (c + 1 + l))) =
      ∑ i ∈ Finset.range n, (m : ℤ) ^ (n - 1 - i) * F (i + 1) := by
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [hsucc]; ring
  rw [this]
  rw [hF0, hFn] at key
  have hc : ∑ i ∈ Finset.range n, (m : ℤ) ^ (n - 1 - i) * F i =
      carryAt m n u c := by
    simp [carryAt, hF]
  rw [hc] at key
  linarith

lemma val_unique {a b : ℕ} {A B : ℤ} (hA : Odd A) (hB : Odd B)
    (h : (2 : ℤ) ^ a * A = 2 ^ b * B) : a = b ∧ A = B := by
  have key : ∀ a b : ℕ, ∀ A B : ℤ, Odd B → (2 : ℤ) ^ a * A = 2 ^ b * B → a ≤ b := by
    intro a b A B hB h
    by_contra hlt
    rw [not_le] at hlt
    obtain ⟨c, rfl⟩ : ∃ c, a = b + c + 1 := ⟨a - b - 1, by omega⟩
    have h2 : (2 : ℤ) ^ b * (2 ^ (c + 1) * A) = 2 ^ b * B := by
      rw [← h]; ring
    have h3 := mul_left_cancel₀ (pow_ne_zero b (by norm_num : (2 : ℤ) ≠ 0)) h2
    rw [pow_succ] at h3
    have hev : Even B := ⟨2 ^ c * A, by rw [← h3]; ring⟩
    exact (Int.not_even_iff_odd.2 hB) hev
  have hab : a = b := le_antisymm (key a b A B hB h) (key b a B A hA h.symm)
  subst hab
  exact ⟨rfl, mul_left_cancel₀ (pow_ne_zero a (by norm_num : (2 : ℤ) ≠ 0)) h⟩

lemma carryAt_odd {m n : ℕ} {u : ℤ → ℕ} (hm : Odd m) (hn : 0 < n)
    (hpos : ∀ i, 1 ≤ u i) (c : ℤ) : Odd (carryAt m n u c) := by
  obtain ⟨n', rfl⟩ : ∃ n', n = n' + 1 := ⟨n - 1, by omega⟩
  unfold carryAt
  rw [Finset.sum_range_succ']
  have hm' : Odd (m : ℤ) := by exact_mod_cast hm
  refine Even.add_odd ?_ ?_
  · refine even_iff_two_dvd.2 (Finset.dvd_sum fun i _ => ?_)
    refine even_iff_two_dvd.1 (Even.mul_left (Even.pow_of_ne_zero even_two ?_) _)
    have : u (c + ((0 : ℕ) : ℤ)) ≤ ∑ l ∈ Finset.range (i + 1), u (c + l) :=
      Finset.single_le_sum (f := fun l : ℕ => u (c + l)) (fun _ _ => Nat.zero_le _)
        (Finset.mem_range.2 (Nat.succ_pos i))
    have := hpos (c + ((0 : ℕ) : ℤ))
    omega
  · simpa using hm'.pow

lemma wordDenom_odd {m n : ℕ} {u : ℤ → ℕ} (hm : Odd m) (hn : 0 < n)
    (hpos : ∀ i, 1 ≤ u i) : Odd (wordDenom m n u) := by
  unfold wordDenom
  have hm' : Odd (m : ℤ) := by exact_mod_cast hm
  refine Even.sub_odd ?_ hm'.pow
  refine Even.pow_of_ne_zero even_two ?_
  unfold wordSum
  obtain ⟨n', rfl⟩ : ∃ n', n = n' + 1 := ⟨n - 1, by omega⟩
  have : u ((0 : ℕ) : ℤ) ≤ ∑ l ∈ Finset.range (n' + 1), u l :=
    Finset.single_le_sum (f := fun l : ℕ => u l) (fun _ _ => Nat.zero_le _)
      (Finset.mem_range.2 (Nat.succ_pos n'))
  have := hpos ((0 : ℕ) : ℤ)
  omega

/-- `M = 0` forces the source to follow the anchor along the whole future. -/
lemma follow_anchor {m : ℕ} {d : ℤ} {K : ℕ} {a : ℤ → ℕ} {x : ℤ → ℤ} {n : ℕ} {u : ℤ → ℕ}
    (hm : Odd m) (hd : Odd d) (hx : IsClosedOddOrbit m d K a x)
    (hn : 0 < n) (hpos : ∀ i, 1 ≤ u i) (hper : ∀ i, u (i + n) = u i) (j : ℤ)
    (h0 : wordDenom m n u * x j = d * carryAt m n u 0) :
    ∀ k : ℕ, a (j + k) = u k := by
  have step : ∀ k : ℕ, wordDenom m n u * x (j + k) = d * carryAt m n u k →
      a (j + k) = u k ∧
        wordDenom m n u * x (j + ((k + 1 : ℕ) : ℤ)) =
          d * carryAt m n u ((k + 1 : ℕ) : ℤ) := by
    intro k hkx
    have hrec := (hx (j + k)).2.2
    have hcar := carryAt_step (m := m) hper (k : ℤ)
    have e : j + ((k + 1 : ℕ) : ℤ) = j + k + 1 := by push_cast; ring
    have e' : (((k + 1 : ℕ) : ℤ)) = (k : ℤ) + 1 := by push_cast; ring
    have hodd1 : Odd (wordDenom m n u * x (j + k + 1)) :=
      (wordDenom_odd hm hn hpos).mul (hx (j + k + 1)).1
    have hodd2 : Odd (d * carryAt m n u ((k : ℤ) + 1)) :=
      hd.mul (carryAt_odd hm hn hpos _)
    have hmain : (2 : ℤ) ^ a (j + k) * (wordDenom m n u * x (j + k + 1)) =
        2 ^ u k * (d * carryAt m n u ((k : ℤ) + 1)) := by
      linear_combination wordDenom m n u * hrec + (m : ℤ) * hkx - d * hcar
    obtain ⟨h1, h2⟩ := val_unique hodd1 hodd2 hmain
    rw [e, e']
    exact ⟨h1, h2⟩
  have hP : ∀ k : ℕ, wordDenom m n u * x (j + k) = d * carryAt m n u k := by
    intro k
    induction k with
    | zero => simpa using h0
    | succ k ih => exact (step k ih).2
  exact fun k => (step k (hP k)).1

theorem local_claim : localBound := by
  intro m d K a x hm hd hd0 hx hw n u hu hconj j p q hq hp
  obtain ⟨hn, hpos, hper, -⟩ := hu
  have hm_odd : Odd m := by rcases hm with rfl | rfl <;> decide
  have hm2 : IsCoprime (2 : ℤ) (m : ℤ) := by
    rcases hm with rfl | rfl <;> (rw [Int.isCoprime_iff_gcd_eq_one]; rfl)
  set Dn := wordDenom m n u with hDn
  set z : ℤ → ℤ := fun i => Dn * x (j + i) - d * carryAt m n u i with hz
  have hz0 : z 0 = Dn * x j - d * wordCarry m n u := by
    simp [hz, carryAt_zero]
  have hrecz : ∀ i : ℤ, a (j + i) = u i → (2 : ℤ) ^ u i * z (i + 1) = (m : ℤ) * z i := by
    intro i hi
    have hx1 := (hx (j + i)).2.2
    rw [hi] at hx1
    have hcar := carryAt_step (m := m) hper i
    have e : j + (i + 1) = j + i + 1 := by ring
    simp only [hz, e]
    linear_combination Dn * hx1 - d * hcar
  have hf : (2 : ℤ) ^ (∑ i ∈ Finset.range q, a (j + i)) * z q = (m : ℤ) ^ q * z 0 := by
    have : ∀ t : ℕ, t ≤ q → (2 : ℤ) ^ (∑ i ∈ Finset.range t, u i) * z t =
        (m : ℤ) ^ t * z 0 := by
      intro t
      induction t with
      | zero => intro _; simp
      | succ t ih =>
        intro ht
        have ih' := ih (by omega)
        have h1 := hrecz t (hq t (by omega))
        rw [Finset.sum_range_succ, pow_add, mul_assoc]
        have e : z ((t + 1 : ℕ) : ℤ) = z ((t : ℤ) + 1) := by push_cast; rfl
        rw [e, h1, pow_succ]
        linear_combination (m : ℤ) * ih'
    rw [Finset.sum_congr rfl (fun i hi => hq i (Finset.mem_range.1 hi))]
    exact this q le_rfl
  have hb : ∀ t : ℕ, t ≤ p → (2 : ℤ) ^ (∑ i ∈ Finset.range t, u (-1 - i)) * z 0 =
      (m : ℤ) ^ t * z (-(t : ℤ)) := by
    intro t
    induction t with
    | zero => intro _; simp
    | succ t ih =>
      intro ht
      have ih' := ih (by omega)
      have h0 : a (j + (-1 - (t : ℤ))) = u (-1 - (t : ℤ)) := by
        have := hp t (by omega)
        rwa [show j + (-1 - (t : ℤ)) = j - 1 - t by ring]
      have h1 := hrecz _ h0
      rw [show (-1 - (t : ℤ)) + 1 = -(t : ℤ) by ring] at h1
      rw [Finset.sum_range_succ, pow_add, pow_succ,
        show -(((t + 1 : ℕ)) : ℤ) = -1 - (t : ℤ) by push_cast; ring]
      linear_combination (2 : ℤ) ^ u (-1 - (t : ℤ)) * ih' + (m : ℤ) ^ t * h1
  have hdvdf : (2 : ℤ) ^ (∑ i ∈ Finset.range q, a (j + i)) ∣ z 0 := by
    have h1 : (2 : ℤ) ^ (∑ i ∈ Finset.range q, a (j + i)) ∣ (m : ℤ) ^ q * z 0 :=
      ⟨z q, by rw [← hf]⟩
    exact (hm2.pow (m := ∑ i ∈ Finset.range q, a (j + i)) (n := q)).dvd_of_dvd_mul_left h1
  have hdvdp : (m : ℤ) ^ p ∣ z 0 := by
    have h1 : (m : ℤ) ^ p ∣ z 0 * 2 ^ (∑ i ∈ Finset.range p, u (-1 - i)) :=
      ⟨z (-(p : ℤ)), by rw [mul_comm, hb p le_rfl]⟩
    exact (hm2.pow (m := ∑ i ∈ Finset.range p, u (-1 - i)) (n := p)).symm.dvd_of_dvd_mul_right h1
  have hdvd : (2 : ℤ) ^ (∑ i ∈ Finset.range q, a (j + i)) * (m : ℤ) ^ p ∣ z 0 :=
    (hm2.pow).mul_dvd hdvdf hdvdp
  have hne : z 0 ≠ 0 := by
    intro hz0'
    apply hconj
    have h0 : Dn * x j = d * carryAt m n u 0 := by
      have : Dn * x (j + ((0 : ℕ) : ℤ)) - d * carryAt m n u (0 : ℤ) = 0 := hz0'
      simp only [Nat.cast_zero, add_zero] at this
      linarith
    have hfollow := follow_anchor hm_odd hd hx hn hpos hper j h0
    obtain ⟨hK, -, haper, -⟩ := hw
    refine ⟨j, fun i => ?_⟩
    have hu' : Function.Periodic u (n : ℤ) := hper
    have ha' : Function.Periodic a (K : ℤ) := haper
    have h1 := hu'.nat_mul (K * i.natAbs) i
    have h2 := ha'.nat_mul (n * i.natAbs) (j + i)
    have hnn : 0 ≤ i + ((K * i.natAbs : ℕ) : ℤ) * (n : ℤ) := by
      have hK' : (1 : ℤ) ≤ K := by exact_mod_cast hK
      have hn' : (1 : ℤ) ≤ n := by exact_mod_cast hn
      have habs : (i.natAbs : ℤ) = |i| := Int.natCast_natAbs i
      push_cast
      have : |i| ≤ (K : ℤ) * |i| * n := by
        have h0 : (0 : ℤ) ≤ |i| := abs_nonneg i
        have h3 : (1 : ℤ) ≤ (K : ℤ) * n := by nlinarith
        nlinarith [mul_le_mul_of_nonneg_left h3 h0]
      have h5 : -i ≤ |i| := neg_le_abs i
      linarith
    have hk := hfollow (i + ((K * i.natAbs : ℕ) : ℤ) * (n : ℤ)).toNat
    rw [Int.toNat_of_nonneg hnn] at hk
    have e : j + (i + ((K * i.natAbs : ℕ) : ℤ) * (n : ℤ)) =
        j + i + ((n * i.natAbs : ℕ) : ℤ) * (K : ℤ) := by push_cast; ring
    rw [e, h2, h1] at hk
    rw [← hk, add_comm]
  refine ⟨?_, ?_, ?_⟩
  · rwa [hz0] at hne
  · rwa [hz0] at hdvd
  · rw [hz0] at hne hdvd
    have hle := Int.le_of_dvd (abs_pos.2 hne) ((dvd_abs _ _).2 hdvd)
    refine hle.trans ?_
    calc |Dn * x j - d * wordCarry m n u| ≤ |Dn * x j| + |d * wordCarry m n u| := abs_sub _ _
      _ = |Dn| * |x j| + |d * wordCarry m n u| := by rw [abs_mul]

theorem height_claim : heightBound := by
  intro K a x hx hw hxpos i
  obtain ⟨hK, -, haper, -⟩ := hw
  -- real-valued orbit, indexed by ℕ
  set X : ℕ → ℝ := fun k => (x (k : ℤ) : ℝ) with hX
  have hXpos : ∀ k : ℕ, 0 < X k := fun k => by
    simp only [hX]; exact_mod_cast hxpos k
  have hrecR : ∀ k : ℕ, (2 : ℝ) ^ a k * X (k + 1) = 3 * X k + 1 := by
    intro k
    have h := (hx (k : ℤ)).2.2
    simp only [hX]
    have h' : (2 : ℤ) ^ a (k : ℤ) * x ((k + 1 : ℕ) : ℤ) = 3 * x (k : ℤ) + 1 := by
      push_cast; simpa using h
    exact_mod_cast h'
  set r : ℕ → ℝ := fun k => 1 + 1 / (3 * X k) with hr
  have hrpos : ∀ k, 1 < r k := fun k => by
    simp only [hr]
    have := hXpos k
    have : 0 < 1 / (3 * X k) := by positivity
    linarith
  set P : ℕ → ℝ := fun k => ∑ l ∈ Finset.range k, (a (l : ℤ) : ℝ) with hP
  set φ : ℕ → ℝ := fun k => Real.log (X k) - ((k : ℝ) * Real.log 3 - P k * Real.log 2) with hφ
  have hφstep : ∀ k, φ (k + 1) - φ k = Real.log (r k) := by
    intro k
    have h1 := hrecR k
    have hXk := hXpos k
    have hXk1 := hXpos (k + 1)
    have h2 : X (k + 1) = 3 * X k * r k / 2 ^ a k := by
      have : (2 : ℝ) ^ a k ≠ 0 := by positivity
      simp only [hr]
      field_simp
      linarith
    have h3 : Real.log (X (k + 1)) =
        Real.log 3 + Real.log (X k) + Real.log (r k) - (a k : ℝ) * Real.log 2 := by
      have hrp : 0 < r k := by linarith [hrpos k]
      rw [h2, Real.log_div (by positivity) (by positivity), Real.log_mul (by positivity)
        (by positivity), Real.log_mul (by positivity) (by positivity), Real.log_pow]
    simp only [hφ, hP, Finset.sum_range_succ]
    push_cast
    linarith
  have hlogr : ∀ k, 0 < Real.log (r k) := fun k => Real.log_pos (hrpos k)
  have hmono : Monotone φ := monotone_nat_of_le_succ (fun k => by
    have := hφstep k; have := hlogr k; linarith)
  -- total rise over one period
  set Λ : ℝ := clockExcess K a with hΛ
  have hφK : φ K = φ 0 + Λ := by
    have hXK : X K = X 0 := by
      have := (hx 0).2.1
      simp only [hX]; simpa using this
    have hPK : P K = ∑ l ∈ Finset.range K, (a (l : ℤ) : ℝ) := rfl
    simp only [hφ, hXK, hΛ, clockExcess, hPK]
    simp [hP]
    ring
  have hΛsum : Λ = ∑ l ∈ Finset.range K, Real.log (r l) := by
    have := Finset.sum_range_sub φ K
    rw [hφK] at this
    rw [← Finset.sum_congr rfl (fun l _ => hφstep l), this]; ring
  have hΛpos : 0 < Λ := by
    rw [hΛsum]
    exact Finset.sum_pos (fun l _ => hlogr l) ⟨0, Finset.mem_range.2 hK⟩
  -- the minimum over a period
  obtain ⟨i0, hi0, hmin⟩ := Finset.exists_min_image (Finset.range K)
    (fun l : ℕ => x (l : ℤ)) ⟨0, Finset.mem_range.2 hK⟩
  have hmin' : ∀ l, l < K → X i0 ≤ X l := fun l hl => by
    simp only [hX]; exact_mod_cast hmin l (Finset.mem_range.2 hl)
  have hXi0 := hXpos i0
  have hΛle : Λ ≤ (K : ℝ) / (3 * X i0) := by
    rw [hΛsum]
    calc ∑ l ∈ Finset.range K, Real.log (r l) ≤ ∑ l ∈ Finset.range K, 1 / (3 * X i0) := by
          refine Finset.sum_le_sum (fun l hl => ?_)
          have hl' := Finset.mem_range.1 hl
          have h1 : Real.log (r l) ≤ r l - 1 := Real.log_le_sub_one_of_pos (by linarith [hrpos l])
          have h2 : r l - 1 = 1 / (3 * X l) := by simp [hr]
          have h3 : 1 / (3 * X l) ≤ 1 / (3 * X i0) :=
            one_div_le_one_div_of_le (by positivity) (by linarith [hmin' l hl'])
          linarith
      _ = (K : ℝ) / (3 * X i0) := by simp [div_eq_mul_inv]
  have hXi0le : X i0 ≤ (K : ℝ) / (3 * Λ) := by
    rw [le_div_iff₀ (by positivity)]
    rw [le_div_iff₀ (by positivity)] at hΛle
    linarith
  -- any phase of the period
  have hphase : ∀ l, l < K → X l ≤ (K : ℝ) * (2 : ℝ) ^ heightRange K a * Real.exp Λ / (3 * Λ) := by
    intro l hl
    have hφl : φ l - φ i0 ≤ Λ := by
      have h1 : φ l ≤ φ K := hmono hl.le
      have h2 : φ 0 ≤ φ i0 := hmono (Nat.zero_le _)
      linarith
    have hhl : prefixHeight a l - prefixHeight a i0 ≤ heightRange K a := by
      have h1 : prefixHeight a l ≤ ⨆ j : Fin K, prefixHeight a j :=
        le_ciSup (f := fun j : Fin K => prefixHeight a j) (Set.finite_range _).bddAbove ⟨l, hl⟩
      have h2 : ⨅ j : Fin K, prefixHeight a j ≤ prefixHeight a i0 :=
        ciInf_le (f := fun j : Fin K => prefixHeight a j) (Set.finite_range _).bddBelow
          ⟨i0, Finset.mem_range.1 hi0⟩
      unfold heightRange
      linarith
    have hg : ∀ k : ℕ, (k : ℝ) * Real.log 3 - P k * Real.log 2 =
        Real.log 2 * prefixHeight a k := by
      intro k
      have h2 : Real.log 2 ≠ 0 := (Real.log_pos (by norm_num)).ne'
      simp only [prefixHeight, hP, Real.logb]
      field_simp
    have hlog : Real.log (X l) ≤ Real.log (X i0) + Λ + Real.log 2 * heightRange K a := by
      have h1 : Real.log (X l) - Real.log (X i0) = (φ l - φ i0) +
          Real.log 2 * (prefixHeight a l - prefixHeight a i0) := by
        simp only [hφ]
        rw [hg, hg]; ring
      have h2 : Real.log 2 * (prefixHeight a l - prefixHeight a i0) ≤
          Real.log 2 * heightRange K a :=
        mul_le_mul_of_nonneg_left hhl (Real.log_pos (by norm_num)).le
      linarith
    have hXl : X l ≤ X i0 * Real.exp Λ * (2 : ℝ) ^ heightRange K a := by
      rw [Real.rpow_def_of_pos (by norm_num)]
      have h3 : X l = Real.exp (Real.log (X l)) := (Real.exp_log (hXpos l)).symm
      have h4 : X i0 = Real.exp (Real.log (X i0)) := (Real.exp_log hXi0).symm
      calc X l = Real.exp (Real.log (X l)) := h3
        _ ≤ Real.exp (Real.log (X i0) + Λ + Real.log 2 * heightRange K a) :=
            Real.exp_le_exp.2 hlog
        _ = X i0 * Real.exp Λ * Real.exp (Real.log 2 * heightRange K a) := by
            rw [Real.exp_add, Real.exp_add, ← h4]
    calc X l ≤ X i0 * Real.exp Λ * (2 : ℝ) ^ heightRange K a := hXl
      _ ≤ (K : ℝ) / (3 * Λ) * Real.exp Λ * (2 : ℝ) ^ heightRange K a := by
          gcongr
      _ = (K : ℝ) * (2 : ℝ) ^ heightRange K a * Real.exp Λ / (3 * Λ) := by ring
  -- reduce an arbitrary phase to one of the period
  have hKz : (K : ℤ) ≠ 0 := by exact_mod_cast hK.ne'
  have hxper : Function.Periodic x (K : ℤ) := fun i => (hx i).2.1
  have hmodnn : 0 ≤ i % (K : ℤ) := Int.emod_nonneg _ hKz
  have hmodlt : i % (K : ℤ) < K := Int.emod_lt_of_pos _ (by exact_mod_cast hK)
  have hxi : x i = x ((i % (K : ℤ)).toNat : ℤ) := by
    rw [Int.toNat_of_nonneg hmodnn]
    have := hxper.int_mul (i / K) (i % K)
    have e : i % (K : ℤ) + (i / K) * K = i := by
      rw [mul_comm]; exact Int.emod_add_mul_ediv i K
    simp only [Int.cast_id] at this
    rw [e] at this
    exact this
  have := hphase (i % (K : ℤ)).toNat (by omega)
  rw [hxi]
  exact this

/-- The claim: the local integer anchor bound and the maximum estimate. -/
theorem claim : statement := ⟨local_claim, height_claim⟩

end Collatz.L11687
