/-
Collatz/G0Cycles/L2830_ComplementaryPathLattice/Proof.lean -- proof of
claim L2830.

Wiki claim: wiki/theory/g0_cycles/L2830_complementary_path_lattice (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* `rho` satisfies the front recursion `rho (b :: v) = 3 ^ |v| + 2 ^ b * rho v`
  (`rho_cons`); for positive nonempty words it is positive and odd.
* Exact itinerary residues: by induction on the word, `OrdPath d w x X`
  holds iff `x > 0`, `2 ^ E X = 3 ^ n x + d rho` and
  `2 ^ (E + 1) ∣ 3 ^ n x + d rho - 2 ^ E` (`ordPath_iff`); with `3` a unit
  modulo `2 ^ (E + 1)` the congruence is the class of `r` (`residue_iff`),
  and `r` is odd and below `L` (`Setup.r_odd`, `Setup.r_lt`).
* Complementary paths: `2 ^ h ∣ S - r` (`Setup.two_h_dvd`), so each
  lattice point gives `y`, `X = 2 c + 1`, `Y = S - 2 ^ h X`, and the
  identity `D S = d F` yields the second path's equations and the parity of
  `Y` (`Setup.pair_of_k`, `Setup.Y_odd`); conversely a pair has its start in
  the class of `r` with the stated bounds (`Setup.k_of_pair`).
* Reversal interval: `2 ^ a (2 ^ h X - Y) = A (2 x - S) + d G`
  (`Setup.prod_iff`), the product is `4 A (x - b0)(x - b1)` over `Q`
  (`Setup.Q_iff`), and the count of lattice points in `(lo, hi)` is the
  integer-interval cardinality `ceil - floor - 1` (`Setup.count_eq`).
* Prefix recursion: `recRes_inv` carries the invariants of the recursive
  residues (modulus `2 ^ (E + 1)`, odd least positive residue, the defining
  congruence) through a letter; the digit `j` exists and is unique
  (`pickJ_spec`, `j_unique`); the least residue is unique (`res_unique`), and
  at `d = 1` the unreduced residue lies in `(0, 2 ^ b L_v)`
  (`unit_bound`).
-/
import Collatz.G0Cycles.L2830_ComplementaryPathLattice.Statement

namespace Collatz.L2830

lemma rho_nil : rho [] = 0 := by simp [rho]

lemma rho_cons (b : ℕ) (v : List ℕ) : rho (b :: v) = 3 ^ v.length + 2 ^ b * rho v := by
  unfold rho
  rw [List.length_cons, Finset.sum_range_succ', Finset.mul_sum]
  simp only [List.take_succ_cons, List.sum_cons, List.take_zero, List.sum_nil, pow_zero,
    mul_one, Nat.add_sub_cancel]
  rw [add_comm]
  congr 1
  refine Finset.sum_congr rfl fun j hj => ?_
  have : v.length - (j + 1) = v.length - 1 - j := by omega
  rw [this, pow_add]; ring

lemma rho_nonneg (v : List ℕ) : 0 ≤ rho v := by
  induction v with
  | nil => simp [rho_nil]
  | cons b v ih => rw [rho_cons]; positivity

lemma rho_odd (v : List ℕ) (hv : ∀ i ∈ v, 1 ≤ i) (hne : v ≠ []) : Odd (rho v) := by
  cases v with
  | nil => exact absurd rfl hne
  | cons b v =>
    rw [rho_cons]
    have hb : 1 ≤ b := hv b (by simp)
    have h3 : Odd ((3 : ℤ) ^ v.length) := Odd.pow (by decide)
    have h2 : Even ((2 : ℤ) ^ b * rho v) := by
      apply Even.mul_right
      exact even_two.pow_of_ne_zero (by omega)
    exact h3.add_even h2

lemma rho_pos (v : List ℕ) (hv : ∀ i ∈ v, 1 ≤ i) (hne : v ≠ []) : 0 < rho v := by
  have h1 := rho_nonneg v
  have h2 := rho_odd v hv hne
  rcases h1.lt_or_eq with h | h
  · exact h
  · rw [← h] at h2; exact absurd h2 (by decide)

lemma coprime_two_three (m n : ℕ) : IsCoprime ((2 : ℤ) ^ m) (3 ^ n) :=
  IsCoprime.pow (⟨-1, 1, by norm_num⟩ : IsCoprime (2 : ℤ) 3)

/-- Exact integer description of an ordinary path along a positive word. -/
lemma ordPath_iff (d : ℤ) (hd : Odd d) (hdp : 0 < d) :
    ∀ (w : List ℕ), (∀ i ∈ w, 1 ≤ i) → ∀ x X : ℤ,
      OrdPath d w x X ↔ (0 < x ∧ 2 ^ w.sum * X = 3 ^ w.length * x + d * rho w ∧
        (2 : ℤ) ^ (w.sum + 1) ∣ 3 ^ w.length * x + d * rho w - 2 ^ w.sum) := by
  intro w
  induction w with
  | nil =>
    intro _ x X
    simp only [OrdPath, List.sum_nil, List.length_nil, rho_nil, pow_zero, one_mul, mul_zero,
      add_zero, zero_add]
    constructor
    · rintro ⟨hx, ⟨m, hm⟩, rfl⟩
      exact ⟨hx, rfl, ⟨m, by omega⟩⟩
    · rintro ⟨hx, rfl, ⟨m, hm⟩⟩
      exact ⟨hx, ⟨m, by omega⟩, rfl⟩
  | cons b v ih =>
    intro hw x X
    have hb : 1 ≤ b := hw b (by simp)
    have hv : ∀ i ∈ v, 1 ≤ i := fun i hi => hw i (by simp [hi])
    simp only [OrdPath, List.sum_cons, List.length_cons, rho_cons]
    constructor
    · rintro ⟨hx, -, x', hx', hp⟩
      obtain ⟨-, hE, m, hm⟩ := (ih hv x' X).1 hp
      refine ⟨hx, ?_, ?_⟩
      · linear_combination (2 : ℤ) ^ b * hE + 3 ^ v.length * hx'
      · exact ⟨m, by linear_combination (2 : ℤ) ^ b * hm - 3 ^ v.length * hx'⟩
    · rintro ⟨hx, hE, hdiv⟩
      have h2b : (2 : ℤ) ^ b ∣ 3 ^ v.length * (3 * x + d) := by
        have h1 : (2 : ℤ) ^ b ∣ 3 ^ (v.length + 1) * x + d * (3 ^ v.length + 2 ^ b * rho v)
            - 2 ^ (b + v.sum) :=
          dvd_trans (pow_dvd_pow 2 (by omega)) hdiv
        have h2 : (2 : ℤ) ^ b ∣ 2 ^ (b + v.sum) := pow_dvd_pow 2 (by omega)
        have h3 := dvd_add h1 h2
        have h4 : (2 : ℤ) ^ b ∣ d * (2 ^ b * rho v) := Dvd.dvd.mul_left (dvd_mul_right _ _) _
        have h5 := dvd_sub h3 h4
        convert h5 using 1
        ring
      obtain ⟨x', hx'⟩ := ((coprime_two_three b v.length).dvd_of_dvd_mul_left h2b)
      have hx'p : 0 < x' := by
        have : 0 < (2 : ℤ) ^ b * x' := by rw [← hx']; omega
        exact pos_of_mul_pos_right this (by positivity)
      have hne : (2 : ℤ) ^ b ≠ 0 := pow_ne_zero b two_ne_zero
      refine ⟨hx, ?_, x', hx'.symm, (ih hv x' X).2 ⟨hx'p, ?_, ?_⟩⟩
      · by_contra hxo
        have hxe : Even x := Int.not_odd_iff_even.1 hxo
        obtain ⟨c, hc⟩ := hxe
        obtain ⟨g, hg⟩ := hd
        have hq : 3 * x + d = 2 * (2 ^ (b - 1) * x') := by
          rw [hx', ← mul_assoc, ← pow_succ']
          congr 2
          omega
        omega
      · exact mul_left_cancel₀ hne (by linear_combination hE + 3 ^ v.length * hx')
      · obtain ⟨m, hm⟩ := hdiv
        exact ⟨m, mul_left_cancel₀ hne (by linear_combination hm - 3 ^ v.length * hx')⟩

/-- The hypotheses of the claim, bundled. -/
structure Setup (t a h : ℕ) (e f : List ℕ) (d r S : ℤ) : Prop where
  ht : 0 < t
  ha : 0 < a
  he_len : e.length = t
  hf_len : f.length = t
  he_pos : ∀ i ∈ e, 1 ≤ i
  hf_pos : ∀ i ∈ f, 1 ≤ i
  he_sum : e.sum = a + h
  hf_sum : f.sum + h = a
  hD : 0 < (2 : ℤ) ^ a - 3 ^ t
  hd : 0 < d
  hdo : Odd d
  hdiv : (2 : ℤ) ^ a - 3 ^ t ∣ d * (rho e + 2 ^ h * rho f)
  hS : S = d * (rho e + 2 ^ h * rho f) / ((2 : ℤ) ^ a - 3 ^ t)
  hr : 0 < r ∧ r ≤ 2 ^ (a + h + 1) ∧
    (2 : ℤ) ^ (a + h + 1) ∣ 3 ^ t * r - (2 ^ (a + h) - d * rho e)

namespace Setup

variable {t a h : ℕ} {e f : List ℕ} {d r S : ℤ}

lemma e_ne (H : Setup t a h e f d r S) : e ≠ [] := by
  intro hn; have := H.he_len; have := H.ht; simp_all

lemma f_ne (H : Setup t a h e f d r S) : f ≠ [] := by
  intro hn; have := H.hf_len; have := H.ht; simp_all

lemma B_odd (H : Setup t a h e f d r S) : Odd (rho e) := rho_odd e H.he_pos H.e_ne

lemma Cf_odd (H : Setup t a h e f d r S) : Odd (rho f) := rho_odd f H.hf_pos H.f_ne

lemma Cf_pos (H : Setup t a h e f d r S) : 0 < rho f := rho_pos f H.hf_pos H.f_ne

lemma hDS (H : Setup t a h e f d r S) :
    ((2 : ℤ) ^ a - 3 ^ t) * S = d * (rho e + 2 ^ h * rho f) := by
  rw [H.hS]; exact Int.mul_ediv_cancel' H.hdiv

lemma two_a (H : Setup t a h e f d r S) : (2 : ℤ) ^ a = 2 ^ f.sum * 2 ^ h := by
  rw [← pow_add, H.hf_sum]

lemma r_odd (H : Setup t a h e f d r S) : Odd r := by
  obtain ⟨-, -, m, hm⟩ := H.hr
  have hdB : Odd (d * rho e) := H.hdo.mul H.B_odd
  obtain ⟨c, hc⟩ := hdB
  have h1 : (2 : ℤ) ^ (a + h + 1) = 2 * 2 ^ (a + h) := by ring
  have hE : (2 : ℤ) ^ (a + h) = 2 * 2 ^ (a + h - 1) := by
    rw [← pow_succ']; congr 1; have := H.ha; omega
  by_contra hr
  obtain ⟨u, hu⟩ := Int.not_odd_iff_even.1 hr
  have h3 : (3 : ℤ) ^ t * r = 2 * (3 ^ t * u) := by rw [hu]; ring
  rw [h3, h1, hE] at hm
  generalize (3 : ℤ) ^ t * u = P at hm
  generalize (2 : ℤ) ^ (a + h - 1) = Q at hm
  generalize d * rho e = N at hm hc
  have h4 : 2 * (2 * Q) * m = 4 * (Q * m) := by ring
  rw [h4] at hm
  generalize Q * m = W at hm
  omega

lemma r_lt (H : Setup t a h e f d r S) : r < 2 ^ (a + h + 1) := by
  obtain ⟨-, hle, -⟩ := H.hr
  refine lt_of_le_of_ne hle ?_
  intro heq
  have h1 : Even ((2 : ℤ) ^ (a + h + 1)) := even_two.pow_of_ne_zero (by omega)
  rw [← heq] at h1
  exact (Int.not_even_iff_odd.2 H.r_odd) h1

lemma two_h_dvd (H : Setup t a h e f d r S) : (2 : ℤ) ^ h ∣ S - r := by
  obtain ⟨-, -, m, hm⟩ := H.hr
  have h2a := H.two_a
  have hDS := H.hDS
  have key : (3 : ℤ) ^ t * (S - r) = 2 ^ h * (2 ^ f.sum * S - d * rho f - 2 ^ a
      - 2 ^ (a + 1) * m) := by
    have e1 : (2 : ℤ) ^ (a + h) = 2 ^ h * 2 ^ a := by ring
    have e2 : (2 : ℤ) ^ (a + h + 1) = 2 ^ h * 2 ^ (a + 1) := by ring
    rw [e1, e2] at hm
    linear_combination (-1 : ℤ) * hDS - hm + S * h2a
  have : (2 : ℤ) ^ h ∣ 3 ^ t * (S - r) := ⟨_, key⟩
  exact (coprime_two_three h t).dvd_of_dvd_mul_left this

lemma e_iff (H : Setup t a h e f d r S) (x X : ℤ) :
    OrdPath d e x X ↔ (0 < x ∧ 2 ^ (a + h) * X = 3 ^ t * x + d * rho e ∧
      (2 : ℤ) ^ (a + h + 1) ∣ 3 ^ t * x + d * rho e - 2 ^ (a + h)) := by
  rw [ordPath_iff d H.hdo H.hd e H.he_pos, H.he_sum, H.he_len]

lemma f_iff (H : Setup t a h e f d r S) (y Y : ℤ) :
    OrdPath d f y Y ↔ (0 < y ∧ 2 ^ f.sum * Y = 3 ^ t * y + d * rho f ∧
      (2 : ℤ) ^ (f.sum + 1) ∣ 3 ^ t * y + d * rho f - 2 ^ f.sum) := by
  rw [ordPath_iff d H.hdo H.hd f H.hf_pos, H.hf_len]

lemma hr_dvd (H : Setup t a h e f d r S) :
    (2 : ℤ) ^ (a + h + 1) ∣ 3 ^ t * r + d * rho e - 2 ^ (a + h) := by
  obtain ⟨-, -, hm⟩ := H.hr
  convert hm using 1; ring

/-- Starts of the first path are exactly the residue class of `r`. -/
lemma residue_iff (H : Setup t a h e f d r S) (x : ℤ) :
    (2 : ℤ) ^ (a + h + 1) ∣ 3 ^ t * x + d * rho e - 2 ^ (a + h) ↔
      ∃ k : ℤ, x = r + 2 ^ (a + h + 1) * k := by
  have hr := H.hr_dvd
  have e1 : 3 ^ t * x + d * rho e - 2 ^ (a + h) =
      (3 ^ t * r + d * rho e - 2 ^ (a + h)) + 3 ^ t * (x - r) := by ring
  rw [e1]
  constructor
  · intro hx
    have h1 : (2 : ℤ) ^ (a + h + 1) ∣ 3 ^ t * (x - r) := (dvd_add_right hr).1 hx
    obtain ⟨k, hk⟩ := (coprime_two_three (a + h + 1) t).dvd_of_dvd_mul_left h1
    exact ⟨k, by linarith⟩
  · rintro ⟨k, hk⟩
    refine dvd_add hr ?_
    have : x - r = 2 ^ (a + h + 1) * k := by linarith
    rw [this]
    exact Dvd.dvd.mul_left (dvd_mul_right _ _) _

lemma ordPath_odd_end (d : ℤ) : ∀ (w : List ℕ) (x X : ℤ), OrdPath d w x X → Odd X := by
  intro w
  induction w with
  | nil => rintro x X ⟨-, hx, rfl⟩; exact hx
  | cons b v ih =>
    rintro x X ⟨-, -, x', -, hp⟩
    exact ih x' X hp

lemma Y_odd (H : Setup t a h e f d r S) (X : ℤ) (hX : Odd X) : Odd (S - 2 ^ h * X) := by
  have hDodd : Odd ((2 : ℤ) ^ a - 3 ^ t) :=
    Even.sub_odd (even_two.pow_of_ne_zero (by have := H.ha; omega)) (Odd.pow (by decide))
  have hDS := H.hDS
  rcases Nat.eq_zero_or_pos h with h0 | hpos
  · subst h0
    have hF : Even (rho e + 2 ^ 0 * rho f) := by
      rw [pow_zero, one_mul]; exact H.B_odd.add_odd H.Cf_odd
    have h1 : Even (((2 : ℤ) ^ a - 3 ^ t) * S) := by
      rw [hDS]; exact hF.mul_left d
    have h2 : Even S := (Int.even_mul.1 h1).resolve_left (Int.not_even_iff_odd.2 hDodd)
    rw [pow_zero, one_mul]
    exact h2.sub_odd hX
  · have hF : Odd (rho e + 2 ^ h * rho f) :=
      H.B_odd.add_even (Even.mul_right (even_two.pow_of_ne_zero (by omega)) _)
    have h1 : Odd (((2 : ℤ) ^ a - 3 ^ t) * S) := by
      rw [hDS]; exact H.hdo.mul hF
    have h2 : Odd S := (Int.odd_mul.1 h1).2
    exact h2.sub_even (Even.mul_right (even_two.pow_of_ne_zero (by omega)) _)

lemma L_pos (_H : Setup t a h e f d r S) : (0 : ℤ) < 2 ^ (a + h + 1) := by positivity

lemma L_eq (_H : Setup t a h e f d r S) :
    (2 : ℤ) ^ (a + h + 1) = 2 ^ h * 2 ^ (a + 1) := by ring

/-- Every pair of paths comes from a lattice point. -/
lemma k_of_pair (H : Setup t a h e f d r S) {x y X Y : ℤ}
    (hp : IsPair d e f h S x y X Y) :
    ∃ k : ℤ, 0 ≤ k ∧ k ≤ (S - 1 - r) / 2 ^ (a + h + 1) ∧
      x = r + 2 ^ (a + h + 1) * k ∧ y = (S - r) / 2 ^ h - 2 ^ (a + 1) * k := by
  obtain ⟨he, hf, hs1, hs2⟩ := hp
  obtain ⟨hx, -, hxd⟩ := (H.e_iff x X).1 he
  obtain ⟨hy, -, -⟩ := (H.f_iff y Y).1 hf
  obtain ⟨k, hk⟩ := (H.residue_iff x).1 hxd
  have hL := H.L_pos
  have hrL := H.r_lt
  have hr0 := H.hr.1
  have h2h : (0 : ℤ) < 2 ^ h := by positivity
  have hk0 : 0 ≤ k := by
    by_contra hneg
    rw [not_le] at hneg
    nlinarith
  have hxS : x < S := by nlinarith
  refine ⟨k, hk0, ?_, hk, ?_⟩
  · rw [Int.le_ediv_iff_mul_le hL]
    nlinarith
  · have hq : S - r = 2 ^ h * (y + 2 ^ (a + 1) * k) := by
      have := H.L_eq
      rw [this] at hk
      linear_combination (-1 : ℤ) * hs1 + hk
    rw [hq, Int.mul_ediv_cancel_left _ h2h.ne']
    ring

/-- Every lattice point carries a pair of paths. -/
lemma pair_of_k (H : Setup t a h e f d r S) {k : ℤ} (hk0 : 0 ≤ k)
    (hkK : k ≤ (S - 1 - r) / 2 ^ (a + h + 1)) :
    ∃ X Y : ℤ, IsPair d e f h S (r + 2 ^ (a + h + 1) * k)
      ((S - r) / 2 ^ h - 2 ^ (a + 1) * k) X Y := by
  have hL := H.L_pos
  have hr0 := H.hr.1
  have h2h : (0 : ℤ) < 2 ^ h := by positivity
  obtain ⟨q, hq⟩ := H.two_h_dvd
  have hqd : (S - r) / 2 ^ h = q := by
    rw [hq, Int.mul_ediv_cancel_left _ h2h.ne']
  rw [hqd]
  have hLk := Int.le_ediv_iff_mul_le hL |>.1 hkK
  have hxpos : 0 < r + 2 ^ (a + h + 1) * k := by nlinarith
  have hy2 : 2 ^ h * (q - 2 ^ (a + 1) * k) = S - (r + 2 ^ (a + h + 1) * k) := by
    have := H.L_eq
    rw [this]; linear_combination (-1 : ℤ) * hq
  have hxS : r + 2 ^ (a + h + 1) * k < S := by nlinarith
  have hypos : 0 < q - 2 ^ (a + 1) * k := by
    have : 0 < 2 ^ h * (q - 2 ^ (a + 1) * k) := by rw [hy2]; linarith
    exact pos_of_mul_pos_right this h2h.le
  have hdvdx := (H.residue_iff (r + 2 ^ (a + h + 1) * k)).2 ⟨k, rfl⟩
  obtain ⟨c, hc⟩ := hdvdx
  have hX : 2 ^ (a + h) * (2 * c + 1) = 3 ^ t * (r + 2 ^ (a + h + 1) * k) + d * rho e := by
    have : (2 : ℤ) ^ (a + h + 1) = 2 * 2 ^ (a + h) := by ring
    rw [this] at hc
    linear_combination (-1 : ℤ) * hc
  have hOe : OrdPath d e (r + 2 ^ (a + h + 1) * k) (2 * c + 1) :=
    (H.e_iff _ _).2 ⟨hxpos, hX, ⟨c, hc⟩⟩
  have hXodd : Odd (2 * c + 1) := ordPath_odd_end d e _ _ hOe
  obtain ⟨g, hg⟩ := H.Y_odd _ hXodd
  have h2a := H.two_a
  have hDS := H.hDS
  have hne : (2 : ℤ) ^ h ≠ 0 := h2h.ne'
  have eqf : 2 ^ f.sum * (S - 2 ^ h * (2 * c + 1)) =
      3 ^ t * (q - 2 ^ (a + 1) * k) + d * rho f := by
    refine mul_left_cancel₀ hne ?_
    linear_combination (-(3 : ℤ) ^ t) * hy2 + hDS - S * h2a + 2 ^ h * (2 * c + 1) * h2a - hX
  refine ⟨2 * c + 1, S - 2 ^ h * (2 * c + 1), hOe, ?_, by linear_combination hy2, by ring⟩
  · refine (H.f_iff _ _).2 ⟨hypos, eqf, ⟨g, ?_⟩⟩
    linear_combination (-1 : ℤ) * eqf + 2 ^ f.sum * hg

/-- The reversal sign in terms of the start `x`. -/
lemma prod_iff (H : Setup t a h e f d r S) {x y X Y : ℤ}
    (hp : IsPair d e f h S x y X Y) :
    (x - 2 ^ h * y) * (2 ^ h * X - Y) < 0 ↔
      (2 * x - S) * (3 ^ t * (2 * x - S) + d * (rho e - 2 ^ h * rho f)) < 0 := by
  obtain ⟨he, -, hs1, hs2⟩ := hp
  obtain ⟨-, hE, -⟩ := (H.e_iff x X).1 he
  have hDS := H.hDS
  have hU : 2 ^ a * (2 ^ h * X - Y) = 3 ^ t * (2 * x - S) + d * (rho e - 2 ^ h * rho f) := by
    linear_combination (2 : ℤ) * hE - (2 : ℤ) ^ a * hs2 - hDS
  have hxy : x - 2 ^ h * y = 2 * x - S := by linear_combination (-1 : ℤ) * hs1
  have h2a : (0 : ℤ) < 2 ^ a := by positivity
  rw [hxy, ← hU]
  have : (2 * x - S) * (2 ^ a * (2 ^ h * X - Y)) = 2 ^ a * ((2 * x - S) * (2 ^ h * X - Y)) := by
    ring
  rw [this]
  constructor
  · intro hlt
    exact mul_neg_of_pos_of_neg h2a hlt
  · intro hlt
    by_contra hge
    rw [not_lt] at hge
    exact absurd hlt (not_lt.2 (mul_nonneg h2a.le hge))

lemma neg_prod_iff_minmax {x b0 b1 : ℚ} :
    (x - b0) * (x - b1) < 0 ↔ min b0 b1 < x ∧ x < max b0 b1 := by
  rcases le_total b0 b1 with h | h
  · rw [min_eq_left h, max_eq_right h]
    constructor
    · intro hlt
      rcases mul_neg_iff.1 hlt with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> constructor <;> linarith
    · rintro ⟨h1, h2⟩
      exact mul_neg_of_pos_of_neg (by linarith) (by linarith)
  · rw [min_eq_right h, max_eq_left h]
    constructor
    · intro hlt
      rcases mul_neg_iff.1 hlt with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> constructor <;> linarith
    · rintro ⟨h1, h2⟩
      exact mul_neg_of_neg_of_pos (by linarith) (by linarith)

lemma Q_iff (_H : Setup t a h e f d r S) {b0 b1 : ℚ} (hb0 : b0 = (S : ℚ) / 2)
    (hb1 : b1 = (3 ^ t * (S : ℚ) - d * (rho e - 2 ^ h * rho f)) / (2 * 3 ^ t)) (x : ℤ) :
    (2 * x - S) * (3 ^ t * (2 * x - S) + d * (rho e - 2 ^ h * rho f)) < 0 ↔
      min b0 b1 < (x : ℚ) ∧ (x : ℚ) < max b0 b1 := by
  have hA : (0 : ℚ) < 3 ^ t := by positivity
  have hq : (((2 * x - S) * (3 ^ t * (2 * x - S) + d * (rho e - 2 ^ h * rho f)) : ℤ) : ℚ) =
      4 * 3 ^ t * ((x - b0) * (x - b1)) := by
    rw [hb0, hb1]
    push_cast
    field_simp
    ring
  rw [← neg_prod_iff_minmax]
  have h1 : ((2 * x - S) * (3 ^ t * (2 * x - S) + d * (rho e - 2 ^ h * rho f)) < 0) ↔
      (((2 * x - S) * (3 ^ t * (2 * x - S) + d * (rho e - 2 ^ h * rho f)) : ℤ) : ℚ) < 0 := by
    exact_mod_cast Iff.rfl
  rw [h1, hq]
  constructor
  · intro hlt
    by_contra hge
    rw [not_lt] at hge
    exact absurd hlt (not_lt.2 (mul_nonneg (by positivity) hge))
  · intro hlt
    exact mul_neg_of_pos_of_neg (by positivity) hlt

lemma count_eq (H : Setup t a h e f d r S) (b0 b1 lo hi : ℚ) (hb0 : b0 = (S : ℚ) / 2)
    (hb1 : b1 = (3 ^ t * (S : ℚ) - d * (rho e - 2 ^ h * rho f)) / (2 * 3 ^ t))
    (hlo : lo = max 0 (min b0 b1)) (hhi : hi = min (S : ℚ) (max b0 b1)) :
    ((Set.ncard {p : ℤ × ℤ | ∃ X Y : ℤ, IsPair d e f h S p.1 p.2 X Y ∧
        (p.1 - 2 ^ h * p.2) * (2 ^ h * X - Y) < 0} : ℕ) : ℤ) =
      if lo ≥ hi then 0
      else max 0 (⌈(hi - r) / (2 ^ (a + h + 1) : ℚ)⌉ -
        ⌊(lo - r) / (2 ^ (a + h + 1) : ℚ)⌋ - 1) := by
  have hL := H.L_pos
  have hLq : (0 : ℚ) < 2 ^ (a + h + 1) := by positivity
  have hr0 := H.hr.1
  have hrL := H.r_lt
  -- the set of admissible `k`
  obtain ⟨Ks, hKs⟩ : ∃ Ks : Set ℤ, ∀ k : ℤ, k ∈ Ks ↔ (lo < ((r + 2 ^ (a + h + 1) * k : ℤ) : ℚ) ∧
      ((r + 2 ^ (a + h + 1) * k : ℤ) : ℚ) < hi) :=
    ⟨{k : ℤ | lo < ((r + 2 ^ (a + h + 1) * k : ℤ) : ℚ) ∧
      ((r + 2 ^ (a + h + 1) * k : ℤ) : ℚ) < hi}, fun k => Iff.rfl⟩
  have hT : {p : ℤ × ℤ | ∃ X Y : ℤ, IsPair d e f h S p.1 p.2 X Y ∧
        (p.1 - 2 ^ h * p.2) * (2 ^ h * X - Y) < 0} =
      (fun k : ℤ => (r + 2 ^ (a + h + 1) * k, (S - r) / 2 ^ h - 2 ^ (a + 1) * k)) '' Ks := by
    ext ⟨x, y⟩
    simp only [Set.mem_ofPred_eq, Set.mem_image]
    constructor
    · rintro ⟨X, Y, hp, hlt⟩
      obtain ⟨k, hk0, hkK, hx, hy⟩ := H.k_of_pair hp
      refine ⟨k, ?_, by rw [← hx, ← hy]⟩
      have hLk := (Int.le_ediv_iff_mul_le hL).1 hkK
      have hxpos : 0 < x := by rw [hx]; nlinarith
      have hxS : x + 1 ≤ S := by rw [hx]; nlinarith
      have hQ := (Q_iff H hb0 hb1 x).1 ((H.prod_iff hp).1 hlt)
      rw [hKs, ← hx, hlo, hhi, max_lt_iff, lt_min_iff]
      refine ⟨⟨?_, hQ.1⟩, ?_, hQ.2⟩
      · exact_mod_cast hxpos
      · exact_mod_cast hxS
    · rintro ⟨k, hk, hxy⟩
      have hxy1 := congrArg Prod.fst hxy
      have hxy2 := congrArg Prod.snd hxy
      simp only at hxy1 hxy2
      rw [hKs, hlo, hhi, max_lt_iff, lt_min_iff] at hk
      obtain ⟨⟨hk1, hk2⟩, hk3, hk4⟩ := hk
      have hxpos : 0 < r + 2 ^ (a + h + 1) * k := by exact_mod_cast hk1
      have hxS : r + 2 ^ (a + h + 1) * k < S := by exact_mod_cast hk3
      have hk0 : 0 ≤ k := by
        by_contra hneg
        rw [not_le] at hneg
        nlinarith
      have hkK : k ≤ (S - 1 - r) / 2 ^ (a + h + 1) := by
        rw [Int.le_ediv_iff_mul_le hL]
        nlinarith
      obtain ⟨X, Y, hp⟩ := H.pair_of_k hk0 hkK
      refine ⟨X, Y, ?_, ?_⟩
      · rw [← hxy1, ← hxy2]; exact hp
      · rw [← hxy1, ← hxy2]
        refine (H.prod_iff hp).2 ((Q_iff H hb0 hb1 _).2 ⟨hk2, hk4⟩)
  rw [hT, Set.ncard_image_of_injective]
  swap
  · intro k1 k2 hk
    have := congrArg Prod.fst hk
    simp only at this
    have : 2 ^ (a + h + 1) * k1 = 2 ^ (a + h + 1) * k2 := by linarith
    exact mul_left_cancel₀ hL.ne' this
  split_ifs with hle
  · have : Ks = ∅ := by
      ext k
      rw [hKs]
      simp only [Set.mem_empty_iff_false, iff_false, not_and, not_lt]
      intro h1
      linarith
    rw [this]; simp
  · have hKs' : Ks = Set.Ioo ⌊(lo - r) / (2 ^ (a + h + 1) : ℚ)⌋ ⌈(hi - r) / (2 ^ (a + h + 1) : ℚ)⌉ := by
      ext k
      rw [hKs]
      simp only [Set.mem_Ioo, Int.floor_lt, Int.lt_ceil]
      push_cast
      rw [div_lt_iff₀ hLq, lt_div_iff₀ hLq]
      constructor <;> rintro ⟨h1, h2⟩ <;> constructor <;> linarith
    rw [hKs', ← Finset.coe_Ioo, Set.ncard_coe_finset, Int.card_Ioo]
    rw [Int.toNat_eq_max, max_comm]

end Setup

/-! ### The recursive residue construction -/

lemma three_not_dvd_two_pow (b : ℕ) : ¬ (3 : ℤ) ∣ 2 ^ b := by
  intro h
  have := Int.prime_three.dvd_of_dvd_pow h
  omega

lemma three_exists (c m rr d : ℤ) (hc : ¬ (3 : ℤ) ∣ c) (hm : ¬ (3 : ℤ) ∣ m) :
    (3 : ℤ) ∣ c * rr - d ∨ (3 : ℤ) ∣ c * (rr + m) - d ∨ (3 : ℤ) ∣ c * (rr + m * 2) - d := by
  have key : ∀ c m rr dd : ZMod 3, c ≠ 0 → m ≠ 0 →
      c * rr - dd = 0 ∨ c * (rr + m) - dd = 0 ∨ c * (rr + m * 2) - dd = 0 := by decide
  have hc' : (c : ZMod 3) ≠ 0 := fun h =>
    hc ((ZMod.intCast_zmod_eq_zero_iff_dvd c 3).1 h)
  have hm' : (m : ZMod 3) ≠ 0 := fun h =>
    hm ((ZMod.intCast_zmod_eq_zero_iff_dvd m 3).1 h)
  have := key c m rr d hc' hm'
  have h3 : ∀ z : ℤ, ((z : ZMod 3) = 0) ↔ (3 : ℤ) ∣ z := fun z =>
    ZMod.intCast_zmod_eq_zero_iff_dvd z 3
  rw [← h3, ← h3, ← h3]
  push_cast
  exact this

lemma j_unique (b : ℕ) (d rv Lv j1 j2 : ℤ) (hL : ¬ (3 : ℤ) ∣ Lv)
    (h1 : 0 ≤ j1 ∧ j1 < 3 ∧ (3 : ℤ) ∣ 2 ^ b * (rv + Lv * j1) - d)
    (h2 : 0 ≤ j2 ∧ j2 < 3 ∧ (3 : ℤ) ∣ 2 ^ b * (rv + Lv * j2) - d) : j1 = j2 := by
  obtain ⟨a1, b1, c1⟩ := h1
  obtain ⟨a2, b2, c2⟩ := h2
  have h3 : (3 : ℤ) ∣ 2 ^ b * Lv * (j1 - j2) := by
    have := dvd_sub c1 c2
    convert this using 1; ring
  rcases Int.prime_three.dvd_or_dvd h3 with h | h
  · rcases Int.prime_three.dvd_or_dvd h with h | h
    · exact absurd h (three_not_dvd_two_pow b)
    · exact absurd h hL
  · omega

lemma pickJ_spec (d : ℤ) (b : ℕ) (rv Lv : ℤ) (hL : ¬ (3 : ℤ) ∣ Lv) :
    0 ≤ pickJ d b rv Lv ∧ pickJ d b rv Lv < 3 ∧
      (3 : ℤ) ∣ 2 ^ b * (rv + Lv * pickJ d b rv Lv) - d := by
  unfold pickJ
  split_ifs with h1 h2
  · exact ⟨le_rfl, by norm_num, by simpa using h1⟩
  · exact ⟨by norm_num, by norm_num, by simpa using h2⟩
  · refine ⟨by norm_num, by norm_num, ?_⟩
    rcases three_exists (2 ^ b) Lv rv d (three_not_dvd_two_pow b) hL with h | h | h
    · exact absurd h h1
    · exact absurd h h2
    · convert h using 3

lemma recRes_cons (d : ℤ) (b : ℕ) (v : List ℕ) :
    recRes d (b :: v) =
      (leastPosRes (unreduced d b (recRes d v).1 (recRes d v).2) (2 ^ b * (recRes d v).2),
        2 ^ b * (recRes d v).2) := rfl

lemma three_not_dvd_L (E : ℕ) : ¬ (3 : ℤ) ∣ 2 ^ E := three_not_dvd_two_pow E

/-- Invariants of the recursive residues of a positive word. -/
lemma recRes_inv (d : ℤ) (hd : Odd d) :
    ∀ v : List ℕ, (∀ i ∈ v, 1 ≤ i) →
      (recRes d v).2 = 2 ^ (v.sum + 1) ∧ 0 < (recRes d v).1 ∧
        (recRes d v).1 ≤ (recRes d v).2 ∧ Odd (recRes d v).1 ∧
        (recRes d v).2 ∣ 3 ^ v.length * (recRes d v).1 - (2 ^ v.sum - d * rho v) := by
  intro v
  induction v with
  | nil =>
    intro _
    refine ⟨by simp [recRes], by simp [recRes], by simp [recRes], by simp [recRes], ?_⟩
    simp [recRes, rho_nil]
  | cons b v ih =>
    intro hw
    have hb : 1 ≤ b := hw b (by simp)
    have hv : ∀ i ∈ v, 1 ≤ i := fun i hi => hw i (by simp [hi])
    obtain ⟨hL, hr0, hrle, hrodd, w, hw'⟩ := ih hv
    rw [recRes_cons]
    generalize (recRes d v).1 = rv at *
    generalize (recRes d v).2 = Lv at *
    subst hL
    have hspec := pickJ_spec d b rv (2 ^ (v.sum + 1)) (three_not_dvd_two_pow _)
    obtain ⟨hj0, hj3, hj⟩ := hspec
    have hn : 3 * unreduced d b rv (2 ^ (v.sum + 1)) =
        2 ^ b * (rv + 2 ^ (v.sum + 1) * pickJ d b rv (2 ^ (v.sum + 1))) - d :=
      Int.mul_ediv_cancel' hj
    generalize unreduced d b rv (2 ^ (v.sum + 1)) = n at hn
    generalize pickJ d b rv (2 ^ (v.sum + 1)) = j at hn hj0 hj3 hj
    have hM : (0 : ℤ) < 2 ^ b * 2 ^ (v.sum + 1) := by positivity
    have hMe : (2 : ℤ) ^ b * 2 ^ (v.sum + 1) = 2 ^ ((b :: v).sum + 1) := by
      rw [List.sum_cons]; ring
    have hlpr : leastPosRes n (2 ^ b * 2 ^ (v.sum + 1)) =
        n - 2 ^ b * 2 ^ (v.sum + 1) * ((n - 1) / (2 ^ b * 2 ^ (v.sum + 1))) := by
      unfold leastPosRes
      rw [Int.emod_def]; ring
    refine ⟨hMe, ?_, ?_, ?_, ?_⟩
    · unfold leastPosRes
      have := Int.emod_nonneg (n - 1) hM.ne'
      simp only
      omega
    · unfold leastPosRes
      have := Int.emod_lt_of_pos (n - 1) hM
      simp only
      omega
    · have hnodd : Odd n := by
        by_contra hno
        obtain ⟨m, hm⟩ := Int.not_odd_iff_even.1 hno
        obtain ⟨g, hg⟩ := hd
        have h2 : (2 : ℤ) ^ b * (rv + 2 ^ (v.sum + 1) * j) =
            2 * (2 ^ (b - 1) * (rv + 2 ^ (v.sum + 1) * j)) := by
          rw [← mul_assoc, ← pow_succ']; congr 2; omega
        generalize 2 ^ (b - 1) * (rv + 2 ^ (v.sum + 1) * j) = P at h2
        rw [h2] at hn
        omega
      have hMev : Even ((2 : ℤ) ^ b * 2 ^ (v.sum + 1)) := by
        rw [hMe]; exact even_two.pow_of_ne_zero (by omega)
      unfold leastPosRes at hlpr ⊢
      simp only
      rw [hlpr]
      exact hnodd.sub_even (Even.mul_right hMev _)
    · rw [List.length_cons, rho_cons, List.sum_cons]
      unfold leastPosRes at hlpr ⊢
      simp only
      rw [hlpr]
      generalize (n - 1) / (2 ^ b * 2 ^ (v.sum + 1)) = q
      refine ⟨3 ^ (v.length + 1) * (-q) + w + 3 ^ v.length * j, ?_⟩
      linear_combination (3 : ℤ) ^ v.length * hn + 2 ^ b * hw'

lemma res_unique (t E : ℕ) (c r1 r2 : ℤ) (h1 : 0 < r1) (h1' : r1 ≤ 2 ^ (E + 1))
    (h2 : 0 < r2) (h2' : r2 ≤ 2 ^ (E + 1))
    (d1 : (2 : ℤ) ^ (E + 1) ∣ 3 ^ t * r1 - c) (d2 : (2 : ℤ) ^ (E + 1) ∣ 3 ^ t * r2 - c) :
    r1 = r2 := by
  have h3 : (2 : ℤ) ^ (E + 1) ∣ 3 ^ t * (r1 - r2) := by
    have := dvd_sub d1 d2
    convert this using 1; ring
  have h4 := (coprime_two_three (E + 1) t).dvd_of_dvd_mul_left h3
  have : r1 - r2 = 0 :=
    Int.eq_zero_of_abs_lt_dvd h4 (by rw [abs_lt]; constructor <;> linarith)
  linarith

/-- The unit prefix bound. -/
lemma unit_bound (b : ℕ) (v : List ℕ) (hb : 1 ≤ b) (hv : ∀ i ∈ v, 1 ≤ i) :
    0 < unreduced 1 b (recRes 1 v).1 (recRes 1 v).2 ∧
      unreduced 1 b (recRes 1 v).1 (recRes 1 v).2 < 2 ^ b * (recRes 1 v).2 := by
  obtain ⟨hL, hr0, hrle, hrodd, -⟩ := recRes_inv 1 odd_one v hv
  have hn3 : ¬ (3 : ℤ) ∣ (recRes 1 v).2 := by rw [hL]; exact three_not_dvd_two_pow _
  have hrlt : (recRes 1 v).1 < (recRes 1 v).2 := by
    refine lt_of_le_of_ne hrle ?_
    intro heq
    have h1 : Even (recRes 1 v).2 := by
      rw [hL]; exact even_two.pow_of_ne_zero (by omega)
    rw [← heq] at h1
    exact (Int.not_even_iff_odd.2 hrodd) h1
  obtain ⟨hj0, hj3, hj⟩ := pickJ_spec 1 b (recRes 1 v).1 (recRes 1 v).2 hn3
  have hn : 3 * unreduced 1 b (recRes 1 v).1 (recRes 1 v).2 =
      2 ^ b * ((recRes 1 v).1 + (recRes 1 v).2 * pickJ 1 b (recRes 1 v).1 (recRes 1 v).2) - 1 :=
    Int.mul_ediv_cancel' hj
  generalize unreduced 1 b (recRes 1 v).1 (recRes 1 v).2 = n at hn ⊢
  generalize pickJ 1 b (recRes 1 v).1 (recRes 1 v).2 = j at hn hj0 hj3 hj
  generalize (recRes 1 v).1 = rv at *
  generalize (recRes 1 v).2 = Lv at *
  have h2b : (2 : ℤ) ≤ 2 ^ b := by
    calc (2 : ℤ) = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ b := pow_le_pow_right₀ (by norm_num) hb
  have hLpos : 0 < Lv := by linarith
  have hu1 : 1 ≤ rv + Lv * j := by nlinarith
  have hu2 : rv + Lv * j < 3 * Lv := by nlinarith
  constructor
  · nlinarith
  · nlinarith

theorem claim : statement := by
  intro t a h e f d r S ht ha hel hfl hep hfp hes hfs hD hd hdo hdiv hS hr
  have H : Setup t a h e f d r S :=
    ⟨ht, ha, hel, hfl, hep, hfp, hes, hfs, hD, hd, hdo, hdiv, hS, hr⟩
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro x y
    constructor
    · rintro ⟨X, Y, hp⟩
      exact H.k_of_pair hp
    · rintro ⟨k, hk0, hkK, rfl, rfl⟩
      exact H.pair_of_k hk0 hkK
  · intro b0 b1 lo hi hb0 hb1 hlo hhi
    exact H.count_eq b0 b1 lo hi hb0 hb1 hlo hhi
  · refine ⟨?_, ?_⟩
    · obtain ⟨hL, hr0, hrle, -, hdv⟩ := recRes_inv d hdo e hep
      rw [hes] at hL
      rw [hes, hel, hL] at hdv
      rw [hL] at hrle
      have := res_unique t (a + h) (2 ^ (a + h) - d * rho e) _ r hr0 hrle hr.1 hr.2.1 hdv hr.2.2
      exact Prod.ext this hL
    · intro rf hrf
      obtain ⟨hL, hr0, hrle, -, hdv⟩ := recRes_inv d hdo f hfp
      rw [hfl] at hdv
      rw [hL] at hrle hdv
      have := res_unique t f.sum (2 ^ f.sum - d * rho f) _ rf hr0 hrle hrf.1 hrf.2.1 hdv hrf.2.2
      exact Prod.ext this hL
  · intro b v hv
    obtain ⟨hL, -⟩ := recRes_inv d hdo v hv
    have hn3 : ¬ (3 : ℤ) ∣ (recRes d v).2 := by rw [hL]; exact three_not_dvd_two_pow _
    exact ⟨pickJ d b _ _, pickJ_spec d b _ _ hn3, fun j hj =>
      j_unique b d _ _ j _ hn3 hj (pickJ_spec d b _ _ hn3)⟩
  · rintro rfl b v hb hv
    exact unit_bound b v hb hv

end Collatz.L2830
