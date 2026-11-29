/-
Collatz/G2Divergence/L1023_DenseP5BoundaryFamily/Proof.lean -- proof of claim
L1023.

Wiki claim: wiki/theory/g2_divergence/L1023_dense_p5_boundary_family (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Cylinders of forward depth words: for every finite depth list there is a
  residue class modulo a power of two whose members have exactly that forward
  depth sequence (`cyl`), built by inverting `f_d` modulo `2^(N+d+1)`
  (`exact_depth`, `fd_spec`); forward anchors grow while the depth is at
  least two (`fd_ge`, `fwd_ge`).
* The explicit family: `Z_a`, `R_a` and the chain `Y_i` are integers for
  `a = 1 mod 5` (`Zseq_spec`, `Yseq_spec`, `Rseq_spec`), with the links
  `27 Y_i + 8 = 16 Y_(i+1)` and `8 Z_a = 9 Y_a + 4` (`Yseq_link`,
  `Yseq_last`).
* Maximal ancestry: mod-3 residues (`Rseq_mod3`, `Yseq_mod3`) leave only
  the depth-three inverse at each `Y_i` and only the depth-two inverse at
  `Z_a`, the depth-two alternative being a multiple of three with no past
  (`invStep_Y`, `invStep_Z`, `chain`, `Zseq_hist`).
* The first-boundary inequality: the dyadic band moves by at most one
  under an admissible inverse (`Kb_mono`, `Kb_succ`), and the explicit
  size bounds on `Z_a` give `s in {0,1}` and `kappa = 0` when `s = 1`
  (`boundary`).
* Dyadic lifting: `729^(2^j) = 1 + 2^(j+3) * odd` (`pow729`) makes
  `t -> 63 * 729^t - 7` surject onto the multiples of eight modulo every
  power of two with period `2^j` (`Fz_surj`, `Fz_period`); the Chinese
  remainder step with `a = 2t = 1 mod 5` gives arbitrarily large `a`
  (`residue`).
* The claim composes: part one from `part_one_basic`, `Zseq_hist`,
  `boundary`; the residue assertion is `residue`; finite words and the
  exit time come from `cyl` at a residue class lifted by `residue`
  (`core`), with the exit word `3^ell 2` followed by terminal depth one.
-/
import Collatz.G2Divergence.L1023_DenseP5BoundaryFamily.Statement

namespace Collatz.L1023

/-! Depths and forward anchors -/

theorem nu_pow_mul_odd (d q : ℕ) (hq : q % 2 = 1) : nu (2 ^ d * q) = d := by
  have hq0 : q ≠ 0 := by rintro rfl; simp at hq
  unfold nu
  rw [padicValNat.mul (by positivity) hq0, padicValNat.prime_pow]
  have : ¬ 2 ∣ q := by omega
  rw [padicValNat.eq_zero_of_not_dvd this]
  simp

theorem fwd_succ_shift (z i : ℕ) : fwd z (i + 1) = fwd (fd (nu z) z) i := by
  induction i with
  | zero => rfl
  | succ i ih =>
    show fd (nu (fwd z (i + 1))) (fwd z (i + 1)) =
      fd (nu (fwd (fd (nu z) z) i)) (fwd (fd (nu z) z) i)
    rw [ih]

/-- Exact depth `d` and the exact division of `f_d`. -/
theorem fd_spec (d z : ℕ) (h : 2 ^ (d + 1) ∣ 3 ^ d * z + 2 ^ d) :
    2 ^ (d + 1) * fd d z = 3 ^ d * z + 2 ^ d := by
  unfold fd
  exact Nat.mul_div_cancel' h

theorem exact_depth (d z : ℕ) (h : 2 ^ (d + 1) ∣ 3 ^ d * z + 2 ^ d) :
    nu z = d := by
  have h1 : 2 ^ d ∣ 3 ^ d * z := by
    have h2 : 2 ^ d ∣ 3 ^ d * z + 2 ^ d := (pow_dvd_pow 2 (Nat.le_succ d)).trans h
    exact (Nat.dvd_add_left (dvd_refl _)).mp h2
  have h3 : 2 ^ d ∣ z :=
    (Nat.Coprime.pow d d (by norm_num : Nat.Coprime 2 3)).dvd_of_dvd_mul_left h1
  obtain ⟨q, rfl⟩ := h3
  have h4 : 2 ^ d * 2 ∣ 2 ^ d * (3 ^ d * q + 1) := by
    have : 3 ^ d * (2 ^ d * q) + 2 ^ d = 2 ^ d * (3 ^ d * q + 1) := by ring
    rw [← this, ← pow_succ]; exact h
  have h5 : 2 ∣ 3 ^ d * q + 1 := Nat.dvd_of_mul_dvd_mul_left (by positivity) h4
  have h6 : 3 ^ d % 2 = 1 := by rw [Nat.pow_mod]; simp
  have hq : q % 2 = 1 := by
    rcases Nat.mod_two_eq_zero_or_one q with h7 | h7
    · exfalso
      have : (3 ^ d * q + 1) % 2 = 1 := by
        rw [Nat.add_mod, Nat.mul_mod, h6, h7]
      omega
    · exact h7
  exact nu_pow_mul_odd d q hq

/-- Cylinders of forward depth words. -/
theorem cyl (L : List ℕ) : ∃ N c, c < 2 ^ N ∧ ∀ z, z % 2 ^ N = c →
    (List.range L.length).map (fun i => nu (fwd z i)) = L := by
  induction L with
  | nil => exact ⟨0, 0, by norm_num, fun z _ => rfl⟩
  | cons d L ih =>
    obtain ⟨N', c', hc', h'⟩ := ih
    set m := 2 ^ (N' + d + 1) with hm
    have hm1 : 1 < m := by
      rw [hm]; exact Nat.one_lt_two_pow (by omega)
    have hdm : 2 ^ d < m := by
      rw [hm]; exact Nat.pow_lt_pow_right (by norm_num) (by omega)
    set t := 2 ^ (d + 1) * c' + (m - 2 ^ d) with ht
    obtain ⟨x, hxm, hx⟩ := Nat.exists_mul_mod_eq_of_coprime t
      (Nat.Coprime.pow d (N' + d + 1) (by norm_num : Nat.Coprime 3 2)) (by omega : m ≠ 0)
    refine ⟨N' + d + 1, x, hxm, fun z hz => ?_⟩
    have hz' : z ≡ x [MOD m] := by
      unfold Nat.ModEq; rw [hz, Nat.mod_eq_of_lt hxm]
    have hE : 3 ^ d * z + 2 ^ d ≡ 2 ^ (d + 1) * c' [MOD m] := by
      have h1 : 3 ^ d * z + 2 ^ d ≡ 3 ^ d * x + 2 ^ d [MOD m] :=
        ((hz'.mul_left _).add_right _)
      have h2 : 3 ^ d * x ≡ t [MOD m] := hx
      have h4 : 3 ^ d * x + 2 ^ d ≡ t + 2 ^ d [MOD m] := h2.add_right _
      have h5 : t + 2 ^ d = 2 ^ (d + 1) * c' + m := by rw [ht]; omega
      have h6 : 2 ^ (d + 1) * c' + m ≡ 2 ^ (d + 1) * c' [MOD m] := by
        simp [Nat.ModEq]
      rw [h5] at h4
      exact h1.trans (h4.trans h6)
    have hmeq : m = 2 ^ (d + 1) * 2 ^ N' := by rw [hm]; ring
    have hdvd : 2 ^ (d + 1) ∣ m := by rw [hmeq]; exact dvd_mul_right _ _
    have hdiv : 2 ^ (d + 1) ∣ 3 ^ d * z + 2 ^ d := by
      have h1 : 3 ^ d * z + 2 ^ d ≡ 2 ^ (d + 1) * c' [MOD 2 ^ (d + 1)] := hE.of_dvd hdvd
      exact (Nat.modEq_zero_iff_dvd.mp (h1.trans (by simp [Nat.ModEq])))
    have hnu : nu z = d := exact_depth d z hdiv
    have hs := fd_spec d z hdiv
    have hcong : fd d z ≡ c' [MOD 2 ^ N'] := by
      have : 2 ^ (d + 1) * fd d z ≡ 2 ^ (d + 1) * c' [MOD 2 ^ (d + 1) * 2 ^ N'] := by
        rw [hs, ← hmeq]; exact hE
      exact Nat.ModEq.mul_left_cancel' (by positivity) this
    have hmod : fd d z % 2 ^ N' = c' := by
      rw [hcong]; exact Nat.mod_eq_of_lt hc'
    have := h' (fd d z) hmod
    simp only [List.length_cons]
    have hf : (fun i => nu (fwd z (i + 1))) = fun i => nu (fwd (fd d z) i) := by
      funext i; rw [fwd_succ_shift, hnu]
    rw [List.range_succ_eq_map, List.map_cons, List.map_map]
    have hg : (fun i => nu (fwd z i)) ∘ Nat.succ = fun i => nu (fwd z (i + 1)) := rfl
    rw [hg, hf, this]
    show nu z :: L = d :: L
    rw [hnu]

/-! The explicit family -/

/-- `Y_i = (28 * 27^i * 16^(a-i) - 8) / 11`. -/
def Yseq (a i : ℕ) : ℕ := (28 * 27 ^ i * 16 ^ (a - i) - 8) / 11

theorem three_pow_mod (a : ℕ) (ha : a % 5 = 1) : 3 ^ (3 * a + 2) ≡ 1 [MOD 22] := by
  have hk : 3 * a + 2 = 5 * (3 * (a / 5) + 1) := by omega
  rw [hk, pow_mul]
  have : (3 : ℕ) ^ 5 ≡ 1 [MOD 22] := by decide
  simpa using this.pow (3 * (a / 5) + 1)

theorem Zseq_spec (a : ℕ) (ha : a % 5 = 1) :
    22 * Zseq a = 7 * (3 ^ (3 * a + 2) - 1) := by
  have h1 : 22 ∣ 3 ^ (3 * a + 2) - 1 :=
    (Nat.modEq_iff_dvd' (Nat.one_le_pow _ _ (by norm_num))).mp (three_pow_mod a ha).symm
  obtain ⟨q, hq⟩ := h1
  unfold Zseq
  rw [hq, show 7 * (22 * q) = 22 * (7 * q) by ring, Nat.mul_div_cancel_left _ (by norm_num)]

theorem five_pow_mod (a : ℕ) (ha : a % 5 = 1) : 28 * 5 ^ a ≡ 8 [MOD 11] := by
  have hk : a = 5 * (a / 5) + 1 := by omega
  rw [hk, pow_succ, pow_mul]
  have : (5 : ℕ) ^ 5 ≡ 1 [MOD 11] := by decide
  have h2 := this.pow (a / 5)
  rw [one_pow] at h2
  have h3 : 28 * ((5 ^ 5) ^ (a / 5) * 5) ≡ 28 * (1 * 5) [MOD 11] :=
    (h2.mul_right 5).mul_left 28
  exact h3.trans (by decide)

theorem Yseq_dvd (a i : ℕ) (ha : a % 5 = 1) (hi : i ≤ a) :
    28 * 27 ^ i * 16 ^ (a - i) ≡ 8 [MOD 11] := by
  have h1 : 27 ^ i ≡ 5 ^ i [MOD 11] := Nat.ModEq.pow _ (by decide)
  have h2 : 16 ^ (a - i) ≡ 5 ^ (a - i) [MOD 11] := Nat.ModEq.pow _ (by decide)
  have h3 : 28 * 27 ^ i * 16 ^ (a - i) ≡ 28 * 5 ^ i * 5 ^ (a - i) [MOD 11] :=
    ((h1.mul_left 28).mul h2)
  have h4 : 28 * 5 ^ i * 5 ^ (a - i) = 28 * 5 ^ a := by
    rw [mul_assoc, ← pow_add, Nat.add_sub_cancel' hi]
  rw [h4] at h3
  exact h3.trans (five_pow_mod a ha)

theorem Yseq_ge (a i : ℕ) (h1 : 1 ≤ a) (hi : i ≤ a) :
    448 ≤ 28 * 27 ^ i * 16 ^ (a - i) := by
  have h2 : 16 ^ i ≤ 27 ^ i := Nat.pow_le_pow_left (by norm_num) i
  have h3 : 16 ^ a = 16 ^ i * 16 ^ (a - i) := by rw [← pow_add, Nat.add_sub_cancel' hi]
  have h4 : 16 ≤ 16 ^ a := by
    calc 16 = 16 ^ 1 := by norm_num
      _ ≤ 16 ^ a := Nat.pow_le_pow_right (by norm_num) h1
  have h5 : 16 ^ i * 16 ^ (a - i) ≤ 27 ^ i * 16 ^ (a - i) := Nat.mul_le_mul_right _ h2
  nlinarith

theorem Yseq_spec (a i : ℕ) (ha : a % 5 = 1) (h1 : 1 ≤ a) (hi : i ≤ a) :
    11 * Yseq a i + 8 = 28 * 27 ^ i * 16 ^ (a - i) := by
  have hd := (Nat.modEq_iff_dvd' (by have := Yseq_ge a i h1 hi; omega)).mp
    (Yseq_dvd a i ha hi).symm
  have hge := Yseq_ge a i h1 hi
  unfold Yseq
  obtain ⟨q, hq⟩ := hd
  rw [hq, Nat.mul_div_cancel_left _ (by norm_num)]
  omega

theorem Yseq_zero (a : ℕ) : Yseq a 0 = Rseq a := by
  simp [Yseq, Rseq]

theorem Rseq_spec (a : ℕ) (ha : a % 5 = 1) (h1 : 1 ≤ a) :
    11 * Rseq a + 8 = 28 * 16 ^ a := by
  have := Yseq_spec a 0 ha h1 (Nat.zero_le _)
  rw [Yseq_zero] at this
  simpa using this

/-- Consecutive links: `27 Y_i + 8 = 16 Y_(i+1)`. -/
theorem Yseq_link (a i : ℕ) (ha : a % 5 = 1) (h1 : 1 ≤ a) (hi : i < a) :
    27 * Yseq a i + 8 = 16 * Yseq a (i + 1) := by
  have e1 := Yseq_spec a i ha h1 hi.le
  have e2 := Yseq_spec a (i + 1) ha h1 hi
  have hs : a - i = (a - (i + 1)) + 1 := by omega
  have p1 : 28 * 27 ^ i * 16 ^ (a - i) = 448 * (27 ^ i * 16 ^ (a - (i + 1))) := by
    rw [hs, pow_succ]; ring
  have p2 : 28 * 27 ^ (i + 1) * 16 ^ (a - (i + 1)) =
      756 * (27 ^ i * 16 ^ (a - (i + 1))) := by
    rw [pow_succ]; ring
  rw [p1] at e1
  rw [p2] at e2
  generalize 27 ^ i * 16 ^ (a - (i + 1)) = A at e1 e2
  omega

theorem Yseq_last (a : ℕ) (ha : a % 5 = 1) (h1 : 1 ≤ a) :
    8 * Zseq a = 9 * Yseq a a + 4 := by
  have e1 := Yseq_spec a a ha h1 le_rfl
  have e2 := Zseq_spec a ha
  have hp : 3 ^ (3 * a + 2) = 9 * 27 ^ a := by
    rw [pow_add, pow_mul]; norm_num; ring
  have hP : 0 < 27 ^ a := by positivity
  rw [hp] at e2
  simp only [Nat.sub_self, pow_zero, mul_one] at e1
  generalize 27 ^ a = P at e1 e2 hP
  omega

/-! Maximal ancestry -/

theorem noInv (z u d : ℕ) (h : z % 3 ≠ 2) : ¬ InvStep z u d := by
  rintro ⟨hd, hu, he⟩
  rcases hd with rfl | rfl <;> norm_num at he <;> omega

theorem hist_noInv (z : ℕ) (hz : ∀ u d, ¬ InvStep z u d) (ds : List ℕ) (r : ℕ)
    (h : Hist z ds r) : ds = [] ∧ r = z := by
  cases ds with
  | nil => exact ⟨rfl, h⟩
  | cons d ds =>
    obtain ⟨u, hu, _⟩ := h
    exact absurd hu (hz u d)

theorem Yseq_mod3 (a i : ℕ) (ha : a % 5 = 1) (h1 : 1 ≤ a) (hi : i ≤ a) (hi1 : 1 ≤ i) :
    Yseq a i % 3 = 2 := by
  have e := Yseq_spec a i ha h1 hi
  obtain ⟨j, rfl⟩ : ∃ j, i = j + 1 := ⟨i - 1, by omega⟩
  have p : 28 * 27 ^ (j + 1) * 16 ^ (a - (j + 1)) =
      756 * (27 ^ j * 16 ^ (a - (j + 1))) := by
    rw [pow_succ]; ring
  rw [p] at e
  generalize 27 ^ j * 16 ^ (a - (j + 1)) = A at e
  omega

theorem Rseq_mod3 (a : ℕ) (ha : a % 5 = 1) (h1 : 1 ≤ a) : Rseq a % 3 = 1 := by
  have e := Rseq_spec a ha h1
  have h16 : 16 ^ a % 3 = 1 := by
    rw [Nat.pow_mod]; norm_num
  generalize 16 ^ a = B at e h16
  omega

theorem invStep_Y (y y' u d : ℕ) (hl : 27 * y + 8 = 16 * y') (h : InvStep y' u d) :
    (d = 3 ∧ u = y) ∨ (d = 2 ∧ u % 3 = 0) := by
  obtain ⟨hd, hu, he⟩ := h
  rcases hd with rfl | rfl <;> norm_num at he <;> omega

theorem invStep_Z (Z Y u d : ℕ) (hl : 8 * Z = 9 * Y + 4) (hY : Y % 3 = 2)
    (h : InvStep Z u d) : d = 2 ∧ u = Y := by
  obtain ⟨hd, hu, he⟩ := h
  rcases hd with rfl | rfl <;> norm_num at he <;> omega

theorem Yseq_ge4 (a i : ℕ) (ha : a % 5 = 1) (h1 : 1 ≤ a) (hi : i ≤ a) :
    4 ≤ Yseq a i := by
  have e := Yseq_spec a i ha h1 hi
  have := Yseq_ge a i h1 hi
  omega

theorem chain (a : ℕ) (ha : a % 5 = 1) (h1 : 1 ≤ a) :
    ∀ i, i ≤ a → IsPast (Yseq a i) (3 * i) ∧
      ∀ ds r, Hist (Yseq a i) ds r → ds.sum = 3 * i →
        ds = List.replicate i 3 ∧ r = Rseq a := by
  intro i
  induction i with
  | zero =>
    intro _
    have hno : ∀ u d, ¬ InvStep (Yseq a 0) u d := by
      intro u d
      apply noInv
      rw [Yseq_zero, Rseq_mod3 a ha h1]; omega
    refine ⟨⟨⟨[], Yseq a 0, rfl, rfl⟩, fun ds r h => ?_⟩, fun ds r h _ => ?_⟩
    · obtain ⟨rfl, _⟩ := hist_noInv _ hno ds r h
      simp
    · obtain ⟨rfl, hr⟩ := hist_noInv _ hno ds r h
      exact ⟨rfl, by rw [hr, Yseq_zero]⟩
  | succ i ih =>
    intro hi
    obtain ⟨⟨⟨ds0, r0, hh0, hs0⟩, hup⟩, huniq⟩ := ih (by omega)
    have hl := Yseq_link a i ha h1 (by omega)
    have hstep : InvStep (Yseq a (i + 1)) (Yseq a i) 3 := by
      refine ⟨Or.inr rfl, Yseq_ge4 a i ha h1 (by omega), ?_⟩
      norm_num
      omega
    have hmod := Yseq_mod3 a (i + 1) ha h1 hi (by omega)
    have hno2 : ∀ u, InvStep (Yseq a (i + 1)) u 2 → ∀ ds r, Hist u ds r → ds = [] := by
      intro u hu ds r h
      rcases invStep_Y _ _ u 2 hl hu with ⟨h3, _⟩ | ⟨_, h3⟩
      · omega
      · exact (hist_noInv u (fun u' d' => noInv u u' d' (by omega)) ds r h).1
    refine ⟨⟨⟨3 :: ds0, r0, ⟨_, hstep, hh0⟩, by simp [hs0]; ring⟩, fun ds r h => ?_⟩,
      fun ds r h hs => ?_⟩
    · cases ds with
      | nil => simp
      | cons d ds =>
        obtain ⟨u, hu, hh⟩ := h
        rcases invStep_Y _ _ u d hl hu with ⟨rfl, rfl⟩ | ⟨rfl, _⟩
        · have := hup ds r hh
          simp; omega
        · have := hno2 u hu ds r hh
          simp [this]; omega
    · cases ds with
      | nil => simp at hs
      | cons d ds =>
        obtain ⟨u, hu, hh⟩ := h
        rcases invStep_Y _ _ u d hl hu with ⟨rfl, rfl⟩ | ⟨rfl, _⟩
        · have hup' := hup ds r hh
          have : ds.sum = 3 * i := by simp at hs; omega
          obtain ⟨hd, hr⟩ := huniq ds r hh this
          refine ⟨?_, hr⟩
          rw [hd]; rfl
        · have := hno2 u hu ds r hh
          simp [this] at hs
          omega

theorem Zseq_hist (a : ℕ) (ha : a % 5 = 1) (h1 : 1 ≤ a) :
    IsPast (Zseq a) (3 * a + 2) ∧ ∀ ds r, Hist (Zseq a) ds r → ds.sum = 3 * a + 2 →
      r = Rseq a ∧ ds = 2 :: List.replicate a 3 := by
  obtain ⟨⟨⟨ds0, r0, hh0, hs0⟩, hup⟩, huniq⟩ := chain a ha h1 a le_rfl
  have hl := Yseq_last a ha h1
  have hmod := Yseq_mod3 a a ha h1 le_rfl h1
  have hstep : InvStep (Zseq a) (Yseq a a) 2 := by
    refine ⟨Or.inl rfl, Yseq_ge4 a a ha h1 le_rfl, ?_⟩
    norm_num
    omega
  refine ⟨⟨⟨2 :: ds0, r0, ⟨_, hstep, hh0⟩, by simp [hs0]; ring⟩, fun ds r h => ?_⟩,
    fun ds r h hs => ?_⟩
  · cases ds with
    | nil => simp
    | cons d ds =>
      obtain ⟨u, hu, hh⟩ := h
      obtain ⟨rfl, rfl⟩ := invStep_Z _ _ u d hl hmod hu
      have := hup ds r hh
      simp; omega
  · cases ds with
    | nil => simp at hs
    | cons d ds =>
      obtain ⟨u, hu, hh⟩ := h
      obtain ⟨rfl, rfl⟩ := invStep_Z _ _ u d hl hmod hu
      have : ds.sum = 3 * a := by simp at hs; omega
      obtain ⟨hd, hr⟩ := huniq ds r hh this
      exact ⟨hr, by rw [hd]⟩

theorem part_one_basic (a : ℕ) (ha : a % 5 = 1) (h1 : 1 ≤ a) :
    22 ∣ 7 * (3 ^ (3 * a + 2) - 1) ∧ 11 ∣ 28 * 16 ^ a - 8 ∧ 0 < Zseq a ∧ 0 < Rseq a := by
  have e1 := Zseq_spec a ha
  have e2 := Rseq_spec a ha h1
  have h3 : 1 < 3 ^ (3 * a + 2) := Nat.one_lt_pow (by omega) (by norm_num)
  have h16 : 16 ≤ 16 ^ a := by
    calc 16 = 16 ^ 1 := by norm_num
      _ ≤ 16 ^ a := Nat.pow_le_pow_right (by norm_num) h1
  refine ⟨⟨_, e1.symm⟩, ⟨Rseq a, by omega⟩, ?_, ?_⟩ <;> omega

/-! The first-boundary inequality -/

theorem Kb_le (z j : ℕ) (h : 2 ^ (Nat.log 2 z + 1) < 3 ^ j) : Kb z ≤ j :=
  Nat.sInf_le h

theorem Kb_mem (z : ℕ) : 2 ^ (Nat.log 2 z + 1) < 3 ^ Kb z := by
  have hne : {k : ℕ | 2 ^ (Nat.log 2 z + 1) < 3 ^ k}.Nonempty :=
    ⟨2 ^ (Nat.log 2 z + 1), Nat.lt_pow_self (by norm_num)⟩
  exact Nat.sInf_mem hne

theorem lt_Kb (z j : ℕ) (h : 3 ^ j ≤ 2 ^ (Nat.log 2 z + 1)) : j < Kb z := by
  by_contra hc
  have h1 : 3 ^ Kb z ≤ 3 ^ j := Nat.pow_le_pow_right (by norm_num) (by omega)
  have := Kb_mem z
  omega

theorem Kb_mono (x y : ℕ) (h : Nat.log 2 x ≤ Nat.log 2 y) : Kb x ≤ Kb y := by
  apply Kb_le
  calc 2 ^ (Nat.log 2 x + 1) ≤ 2 ^ (Nat.log 2 y + 1) :=
        Nat.pow_le_pow_right (by norm_num) (by omega)
    _ < 3 ^ Kb y := Kb_mem y

theorem Kb_succ (x y : ℕ) (h : Nat.log 2 y ≤ Nat.log 2 x + 1) : Kb y ≤ Kb x + 1 := by
  apply Kb_le
  have h1 : 2 ^ (Nat.log 2 y + 1) ≤ 2 * 2 ^ (Nat.log 2 x + 1) := by
    calc 2 ^ (Nat.log 2 y + 1) ≤ 2 ^ (Nat.log 2 x + 1 + 1) :=
          Nat.pow_le_pow_right (by norm_num) (by omega)
      _ = 2 * 2 ^ (Nat.log 2 x + 1) := by ring
  have h2 := Kb_mem x
  have h3 : 3 ^ (Kb x + 1) = 3 * 3 ^ Kb x := by ring
  omega

theorem boundary (a : ℕ) (ha : a % 5 = 1) (h6 : 6 ≤ a) :
    ∃ U, InvStep (Zseq a) U 2 ∧ (sOf a = 0 ∨ sOf a = 1) ∧
      0 ≤ sOf a ∧ sOf a < 2 - kappaOf (Zseq a) U := by
  have h1 : 1 ≤ a := by omega
  have hl := Yseq_last a ha h1
  have hZ := Zseq_spec a ha
  have hp : 3 ^ (3 * a + 2) = 9 * 27 ^ a := by
    rw [pow_add, pow_mul]; norm_num; ring
  have hp0 : 3 ^ (3 * a) = 27 ^ a := by rw [pow_mul]; norm_num
  have hPge : 27 ^ 6 ≤ 27 ^ a := Nat.pow_le_pow_right (by norm_num) h6
  have hstep : InvStep (Zseq a) (Yseq a a) 2 := by
    refine ⟨Or.inl rfl, Yseq_ge4 a a ha h1 le_rfl, ?_⟩
    norm_num
    omega
  refine ⟨Yseq a a, hstep, ?_⟩
  set Z := Zseq a with hZdef
  set U := Yseq a a with hUdef
  set P := 27 ^ a with hPdef
  rw [hp] at hZ
  have hUZ : U < Z := by omega
  have hZU : Z < 2 * U := by omega
  have hlogUZ : Nat.log 2 U ≤ Nat.log 2 Z := Nat.log_mono_right hUZ.le
  have hlogZU : Nat.log 2 Z ≤ Nat.log 2 U + 1 := by
    have : Nat.log 2 Z ≤ Nat.log 2 (U * 2) := Nat.log_mono_right (by omega)
    rwa [Nat.log_mul_base (by norm_num) (by omega)] at this
  have hk1 := Kb_mono U Z hlogUZ
  have hk2 := Kb_succ U Z hlogZU
  have hB1 : 2 ^ Nat.log 2 Z ≤ Z := Nat.pow_log_le_self 2 (by omega)
  have hB2 : Z < 2 ^ (Nat.log 2 Z + 1) := Nat.lt_pow_succ_log_self (by norm_num) Z
  have hB3 : 2 ^ (Nat.log 2 Z + 1) = 2 * 2 ^ Nat.log 2 Z := by ring
  have hlow : 3 * a < Kb Z := by
    apply lt_Kb
    rw [hp0]; omega
  have hup : Kb Z ≤ 3 * a + 2 := by
    apply Kb_le
    rw [hp]; omega
  have hsdef : sOf a = ((3 * a + 2 : ℕ) : ℤ) - (Kb Z : ℤ) := rfl
  have hkap : kappaOf Z U = (Kb Z : ℤ) - (Kb U : ℤ) := rfl
  rcases Nat.lt_or_ge (Kb Z) (3 * a + 2) with hlt | hge
  · -- s = 1
    have hKZ : Kb Z = 3 * a + 1 := by omega
    have hm := Kb_mem Z
    have h3 : 3 ^ (3 * a + 1) = 3 * P := by rw [pow_succ, hp0]; ring
    rw [hKZ, h3] at hm
    have hU2 : 2 ^ Nat.log 2 Z ≤ U := by omega
    have hlog : Nat.log 2 Z ≤ Nat.log 2 U := Nat.le_log_of_pow_le (by norm_num) hU2
    have hk3 := Kb_mono Z U hlog
    have hKU : Kb U = Kb Z := le_antisymm hk1 hk3
    have hs1 : sOf a = 1 := by rw [hsdef, hKZ]; push_cast; ring
    have hk0 : kappaOf Z U = 0 := by rw [hkap, hKU]; ring
    rw [hs1, hk0]
    norm_num
  · have hKZ : Kb Z = 3 * a + 2 := by omega
    have hs1 : sOf a = 0 := by rw [hsdef, hKZ]; ring
    have hk0 : kappaOf Z U = 0 ∨ kappaOf Z U = 1 := by
      rw [hkap]; omega
    rw [hs1]
    omega

/-! Dyadic lifting -/

/-- `729^(2^j) = 1 + 2^(j+3) * o` with `o` odd. -/
theorem pow729 (j : ℕ) : ∃ o : ℤ, o % 2 = 1 ∧ (729 : ℤ) ^ (2 ^ j) = 1 + 2 ^ (j + 3) * o := by
  induction j with
  | zero => exact ⟨91, by norm_num, by norm_num⟩
  | succ j ih =>
    obtain ⟨o, ho, he⟩ := ih
    refine ⟨o + 2 * (2 ^ (j + 1) * o ^ 2), ?_, ?_⟩
    · generalize 2 ^ (j + 1) * o ^ 2 = X
      omega
    · rw [pow_succ, pow_mul, he]
      ring

/-- The affine function `F(t) = 63 * 729^t - 7`, so that `22 Z_(2t) = F t`. -/
def Fz (t : ℕ) : ℤ := 63 * 729 ^ t - 7

theorem Fz_surj (j : ℕ) : ∀ y : ℤ, 8 ∣ y → ∃ t : ℕ, (2 : ℤ) ^ (j + 3) ∣ y - Fz t := by
  induction j with
  | zero =>
    intro y hy
    refine ⟨0, ?_⟩
    simp only [Fz]
    norm_num
    omega
  | succ j ih =>
    intro y hy
    obtain ⟨t, m, hm⟩ := ih y hy
    obtain ⟨o, ho, he⟩ := pow729 j
    rcases Int.emod_two_eq_zero_or_one m with h0 | h1
    · refine ⟨t, ?_⟩
      obtain ⟨m', rfl⟩ : ∃ m', m = 2 * m' := ⟨m / 2, by omega⟩
      exact ⟨m', by rw [hm]; ring⟩
    · refine ⟨t + 2 ^ j, ?_⟩
      have h729 : (729 : ℤ) ^ t % 2 = 1 :=
        Int.odd_iff.mp (Odd.pow (by decide : Odd (729 : ℤ)))
      have hX : (729 : ℤ) ^ t * o % 2 = 1 := by
        rw [Int.mul_emod, h729, ho]; norm_num
      have hF : Fz (t + 2 ^ j) = Fz t + 2 ^ (j + 3) * (63 * (729 ^ t * o)) := by
        simp only [Fz]
        rw [pow_add, he]
        ring
      obtain ⟨m', hm'⟩ : ∃ m', m - 63 * (729 ^ t * o) = 2 * m' := ⟨(m - 63 * (729 ^ t * o)) / 2, by omega⟩
      refine ⟨m', ?_⟩
      have : y - Fz (t + 2 ^ j) = 2 ^ (j + 3) * (m - 63 * (729 ^ t * o)) := by
        rw [hF]
        linear_combination hm
      rw [this, hm']
      ring

theorem Fz_period (j t s : ℕ) :
    (2 : ℤ) ^ (j + 3) ∣ Fz (t + 2 ^ j * s) - Fz t := by
  obtain ⟨o, ho, he⟩ := pow729 j
  have h1 : (729 : ℤ) ^ (2 ^ j) ≡ 1 [ZMOD 2 ^ (j + 3)] := by
    rw [he]
    exact (Int.modEq_iff_dvd.mpr ⟨-o, by ring⟩)
  have h2 : (729 : ℤ) ^ (2 ^ j * s) ≡ 1 [ZMOD 2 ^ (j + 3)] := by
    rw [pow_mul]
    simpa using h1.pow s
  have h3 : Fz (t + 2 ^ j * s) = 63 * 729 ^ t * 729 ^ (2 ^ j * s) - 7 := by
    simp only [Fz]; rw [pow_add]; ring
  have h4 : 63 * (729 : ℤ) ^ t * 729 ^ (2 ^ j * s) ≡ 63 * 729 ^ t * 1 [ZMOD 2 ^ (j + 3)] :=
    h2.mul_left _
  have h5 := Int.modEq_iff_dvd.mp (h4.symm.sub_right 7)
  rw [h3]
  simp only [Fz]
  convert h5 using 1
  ring

theorem Zseq_two_mul (t : ℕ) (ht : t % 5 = 3) : (22 * Zseq (2 * t) : ℤ) = Fz t := by
  have ha : (2 * t) % 5 = 1 := by omega
  have e := Zseq_spec (2 * t) ha
  have hp : 3 ^ (3 * (2 * t) + 2) = 9 * 729 ^ t := by
    rw [show 3 * (2 * t) + 2 = 6 * t + 2 by ring, pow_add, pow_mul]; norm_num; ring
  rw [hp] at e
  have hp0 : 0 < 729 ^ t := by positivity
  have e' : 22 * Zseq (2 * t) = 63 * 729 ^ t - 7 := by omega
  simp only [Fz]
  have : 7 ≤ 63 * 729 ^ t := by omega
  zify [this] at e'
  exact_mod_cast e'

theorem residue (M : ℕ) (hM : 3 ≤ M) (r : ℤ) (hr : 4 ∣ r) (A0 : ℕ) :
    ∃ a, Valid a ∧ A0 ≤ a ∧ (Zseq a : ℤ) ≡ r [ZMOD 2 ^ M] := by
  obtain ⟨j, rfl⟩ : ∃ j, M = j + 2 := ⟨M - 2, by omega⟩
  obtain ⟨t0, ht0⟩ := Fz_surj j (22 * r) (by obtain ⟨r', rfl⟩ := hr; exact ⟨11 * r', by ring⟩)
  have hW : 0 < 2 ^ j := by positivity
  obtain ⟨m, hm5, hm⟩ := Nat.exists_mul_mod_eq_of_coprime (3 + 4 * t0)
    (Nat.Coprime.pow_left j (by norm_num : Nat.Coprime 2 5)) (by norm_num : 5 ≠ 0)
  set W := 2 ^ j with hWdef
  set t := t0 + W * (m + 5 * (A0 + 3)) with htdef
  have ht1 : t = t0 + W * m + 5 * (W * (A0 + 3)) := by rw [htdef]; ring
  have hWK : A0 + 3 ≤ W * (A0 + 3) := Nat.le_mul_of_pos_left _ hW
  have ht5 : t % 5 = 3 := by omega
  have hper := Fz_period j t0 (m + 5 * (A0 + 3))
  rw [← htdef] at hper
  have hZ := Zseq_two_mul t ht5
  refine ⟨2 * t, ⟨by omega, by omega⟩, by omega, ?_⟩
  have hd : (2 : ℤ) ^ (j + 3) ∣ 22 * (r - Zseq (2 * t)) := by
    have : 22 * (r - Zseq (2 * t) : ℤ) = (22 * r - Fz t0) - (Fz t - Fz t0) := by
      rw [← hZ]; ring
    rw [this]
    exact dvd_sub ht0 hper
  have hd2 : (2 : ℤ) ^ (j + 2) ∣ 11 * (r - Zseq (2 * t)) := by
    have : (2 : ℤ) * 2 ^ (j + 2) ∣ 2 * (11 * (r - Zseq (2 * t))) := by
      convert hd using 1 <;> ring
    exact Int.dvd_of_mul_dvd_mul_left (by norm_num) this
  have hcop : IsCoprime ((2 : ℤ) ^ (j + 2)) 11 :=
    IsCoprime.pow_left (Int.isCoprime_iff_gcd_eq_one.mpr (by norm_num))
  exact Int.modEq_iff_dvd.mpr (hcop.dvd_of_dvd_mul_left hd2)

/-! Growth and the forward cylinders in the family -/

theorem dvd_of_nu (z d : ℕ) (hz : z ≠ 0) (h : nu z = d) : 2 ^ (d + 1) ∣ 3 ^ d * z + 2 ^ d := by
  obtain ⟨k, q, hq, rfl⟩ := Nat.exists_eq_two_pow_mul_odd hz
  have hq1 : q % 2 = 1 := Nat.odd_iff.mp hq
  have hk : k = d := by
    have := nu_pow_mul_odd k q hq1
    omega
  subst hk
  have h6 : 3 ^ k % 2 = 1 := by rw [Nat.pow_mod]; simp
  have h7 : (3 ^ k * q + 1) % 2 = 0 := by
    rw [Nat.add_mod, Nat.mul_mod, h6, hq1]
  obtain ⟨c, hc⟩ : 2 ∣ 3 ^ k * q + 1 := Nat.dvd_of_mod_eq_zero h7
  refine ⟨c, ?_⟩
  have : 3 ^ k * (2 ^ k * q) + 2 ^ k = 2 ^ k * (3 ^ k * q + 1) := by ring
  rw [this, hc]; ring

theorem two_pow_le_three_pow (d : ℕ) (hd : 2 ≤ d) : 2 ^ (d + 1) ≤ 3 ^ d := by
  induction d, hd using Nat.le_induction with
  | base => norm_num
  | succ d hd ih =>
    calc 2 ^ (d + 1 + 1) = 2 * 2 ^ (d + 1) := by ring
      _ ≤ 3 * 3 ^ d := by omega
      _ = 3 ^ (d + 1) := by ring

theorem fd_ge (z : ℕ) (hz : z ≠ 0) (hd : 2 ≤ nu z) : z ≤ fd (nu z) z := by
  have hdiv := dvd_of_nu z (nu z) hz rfl
  have hs := fd_spec (nu z) z hdiv
  have h1 := two_pow_le_three_pow (nu z) hd
  have h2 : 2 ^ (nu z + 1) * z ≤ 2 ^ (nu z + 1) * fd (nu z) z := by
    rw [hs]
    calc 2 ^ (nu z + 1) * z ≤ 3 ^ nu z * z := Nat.mul_le_mul_right _ h1
      _ ≤ 3 ^ nu z * z + 2 ^ nu z := Nat.le_add_right _ _
  exact Nat.le_of_mul_le_mul_left h2 (by positivity)

theorem fwd_ge (z n : ℕ) (hz : 1 ≤ z) (hd : ∀ i, i < n → 2 ≤ nu (fwd z i)) :
    ∀ i, i ≤ n → z ≤ fwd z i := by
  intro i
  induction i with
  | zero => intro _; exact le_rfl
  | succ i ih =>
    intro hi
    have h1 := ih (by omega)
    have h2 := fd_ge (fwd z i) (by omega) (hd i (by omega))
    exact h1.trans h2

theorem Zseq_ge_pow (a : ℕ) (ha : a % 5 = 1) : 27 ^ a ≤ Zseq a := by
  have e := Zseq_spec a ha
  have hp : 3 ^ (3 * a + 2) = 9 * 27 ^ a := by
    rw [pow_add, pow_mul]; norm_num; ring
  have hP : 0 < 27 ^ a := by positivity
  rw [hp] at e
  generalize 27 ^ a = P at e hP ⊢
  omega

theorem log_Zseq (a : ℕ) (ha : a % 5 = 1) : a ≤ Nat.log 2 (Zseq a) := by
  apply Nat.le_log_of_pow_le (by norm_num)
  have h1 : 2 ^ a ≤ 27 ^ a := Nat.pow_le_pow_left (by norm_num) a
  exact h1.trans (Zseq_ge_pow a ha)

theorem head_of_map (f : ℕ → ℕ) (n : ℕ) (d : ℕ) (L : List ℕ)
    (h : (List.range n).map f = d :: L) : f 0 = d := by
  cases n with
  | zero => simp at h
  | succ n =>
    rw [List.range_succ_eq_map, List.map_cons] at h
    exact (List.cons.inj h).1

theorem core (w : List ℕ) (e : ℕ) (hw : ∀ d ∈ w, d = 2 ∨ d = 3) (he : e ≤ 3)
    (hhead : w = [] → 2 ≤ e) (A0 : ℕ) :
    ∃ a, Valid a ∧ A0 ≤ Nat.log 2 (Zseq a) ∧ 4 ≤ Zseq a ∧
      (∀ i, i ≤ w.length → 4 ≤ fwd (Zseq a) i) ∧
      (List.range w.length).map (fun i => nu (fwd (Zseq a) i)) = w ∧
      nu (fwd (Zseq a) w.length) = e := by
  obtain ⟨N, c, hc, h⟩ := cyl (w ++ [e])
  have hlen : (w ++ [e]).length = w.length + 1 := by simp
  have hcmap := h c (Nat.mod_eq_of_lt hc)
  rw [hlen] at hcmap
  have hnuc : 2 ≤ nu c := by
    cases w with
    | nil =>
      have := head_of_map _ _ _ _ hcmap
      have h0 := hhead rfl
      simp only [fwd] at this
      omega
    | cons d w' =>
      have := head_of_map _ _ _ _ hcmap
      have h0 := hw d (by simp)
      simp only [fwd] at this
      omega
  have hc4 : (4 : ℤ) ∣ (c : ℤ) := by
    have h1 : 2 ^ nu c ∣ c := pow_padicValNat_dvd
    have h2 : 4 ∣ 2 ^ nu c := by
      obtain ⟨k, hk⟩ : ∃ k, nu c = k + 2 := ⟨nu c - 2, by omega⟩
      rw [hk, pow_add]; exact dvd_mul_left _ _
    exact_mod_cast h2.trans h1
  obtain ⟨a, hv, hA, hmod⟩ := residue (N + 3) (by omega) (c : ℤ) hc4 A0
  have hmod2 : Zseq a ≡ c [MOD 2 ^ N] := by
    have h1 : (Zseq a : ℤ) ≡ (c : ℤ) [ZMOD 2 ^ N] :=
      Int.ModEq.of_dvd (pow_dvd_pow 2 (by omega)) hmod
    have h2 : ((Zseq a : ℕ) : ℤ) ≡ ((c : ℕ) : ℤ) [ZMOD ((2 ^ N : ℕ) : ℤ)] := by
      push_cast; exact h1
    exact Int.natCast_modEq_iff.mp h2
  have hZc : Zseq a % 2 ^ N = c := by
    rw [hmod2]; exact Nat.mod_eq_of_lt hc
  have hmap := h (Zseq a) hZc
  rw [hlen, List.range_succ, List.map_append] at hmap
  obtain ⟨hmap1, hmap2⟩ := List.append_inj' hmap (by simp)
  have hmap2' : nu (fwd (Zseq a) w.length) = e := by simpa using hmap2
  have hmem : ∀ i, i < w.length → nu (fwd (Zseq a) i) = 2 ∨ nu (fwd (Zseq a) i) = 3 := by
    intro i hi
    apply hw
    rw [← hmap1]
    exact List.mem_map.mpr ⟨i, List.mem_range.mpr hi, rfl⟩
  have hZ4 : 27 ^ 6 ≤ Zseq a := by
    exact (Nat.pow_le_pow_right (by norm_num) hv.1).trans (Zseq_ge_pow a hv.2)
  have hgrow := fwd_ge (Zseq a) w.length (by omega) (fun i hi => by have := hmem i hi; omega)
  refine ⟨a, hv, hA.trans (log_Zseq a hv.2), by omega, fun i hi => ?_, hmap1, hmap2'⟩
  have := hgrow i hi
  omega

/-! The claim -/

theorem claim : statement := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro a hv
    have h1 : 1 ≤ a := by have := hv.1; omega
    obtain ⟨d1, d2, d3, d4⟩ := part_one_basic a hv.2 h1
    refine ⟨d1, d2, d3, d4, fun _ => ?_⟩
    obtain ⟨hp, hu⟩ := Zseq_hist a hv.2 h1
    refine ⟨⟨hp, fun ds r h hs => ?_⟩, boundary a hv.2 hv.1⟩
    obtain ⟨hr, hds⟩ := hu ds r h hs
    subst hds
    refine ⟨hr, ?_, ?_⟩
    · simp [List.reverse_cons, List.reverse_replicate]
    · simp [List.map_replicate, List.sum_replicate]
      ring
  · intro M hM r hr A0
    exact residue M hM r hr A0
  · intro w e hw he A0
    obtain ⟨a, hv, hA, h4, hge, hmap, hnu⟩ :=
      core w e hw (by omega) (fun _ => by omega) A0
    have hD : ∀ i, i ≤ w.length → InD (fwd (Zseq a) i) := by
      intro i hi
      refine ⟨hge i hi, ?_⟩
      rcases Nat.lt_or_ge i w.length with hlt | hge'
      · have hm : nu (fwd (Zseq a) i) ∈ w := by
          rw [← hmap]
          exact List.mem_map.mpr ⟨i, List.mem_range.mpr hlt, rfl⟩
        exact hw _ hm
      · have : i = w.length := by omega
        rw [this, hnu]; exact he
    exact ⟨a, hv, hA, hD 0 (Nat.zero_le _), hD, hmap, hnu⟩
  · intro ell A0
    obtain ⟨a, hv, hA, h4, hge, hmap, hnu⟩ :=
      core (List.replicate ell 3 ++ [2]) 1
        (by intro d hd; simp at hd; rcases hd with ⟨_, rfl⟩ | rfl <;> simp) (by norm_num)
        (by intro h; simp at h) A0
    have hlen : (List.replicate ell 3 ++ [2]).length = ell + 1 := by simp
    rw [hlen] at hge hmap hnu
    have hmem : ∀ i, i < ell + 1 → nu (fwd (Zseq a) i) = 2 ∨ nu (fwd (Zseq a) i) = 3 := by
      intro i hi
      have hm : nu (fwd (Zseq a) i) ∈ List.replicate ell 3 ++ [2] := by
        rw [← hmap]
        exact List.mem_map.mpr ⟨i, List.mem_range.mpr hi, rfl⟩
      simp at hm
      rcases hm with ⟨_, h⟩ | h <;> omega
    have hD : ∀ i, i ≤ ell → InD (fwd (Zseq a) i) :=
      fun i hi => ⟨hge i (by omega), hmem i (by omega)⟩
    refine ⟨a, hv, hA, hD 0 (Nat.zero_le _), ell, hD, ?_, ?_⟩
    · rintro ⟨_, h⟩
      rw [hnu] at h
      omega
    · rw [List.range_succ, List.map_append] at hmap
      obtain ⟨hmap1, _⟩ := List.append_inj' hmap (by simp)
      have : (List.range ell).map (fun i => nu (fwd (Zseq a) i) + 1) =
          List.replicate ell 4 := by
        have h := congrArg (List.map (· + 1)) hmap1
        simpa [List.map_map, List.map_replicate, Function.comp_def] using h
      rw [this]
      simp [List.sum_replicate]
      ring
