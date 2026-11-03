/-
Collatz/G2Divergence/L811_CofinalComplexitySurplus/Proof.lean -- proof of
claim L811.

Wiki claim: wiki/theory/g2_divergence/L811_cofinal_complexity_surplus (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Elementary jump facts: recurrences restrict to shorter prefixes and pad
  to higher orders (`HasRec.mono`, `HasRec.pad`), so `Lg` is monotone and
  `Lg m ≤ m`. The cross argument of a failing order-`l` connection
  against an order-`h` recurrence on all `n` terms gives
  `n ≤ L(n) + L(n-1)` at a jump (`jump_bound`), hence
  `L(n) ≥ ceil(n/2)` (`jump_lower`) and complexity at least `r` on every
  prefix of length `2r` or more at an eligible `r` (`eligible_lower`).
* Unbounded jumps: a bounded complexity gives one order-`l` recurrence
  valid on every prefix (finitely many coefficient vectors), the window
  pigeonhole makes the differences eventually periodic (`sq_periodic`),
  and summing `p` periods lifts this to the signs, which are distinct
  modulo `p` (`periodic_of_sq`, `Lg_unbounded`); `exists_rise` then
  supplies the first jump after any length.
* Fullness and nontrapping: a row relation of `M_r` with a constant
  right-hand side, differenced along adjacent columns and normalized at
  its last nonzero coefficient, is a recurrence of order below `r` on
  `2r` or more differences (`rows_zero`); this gives both ranks
  (`rank_Mr`, `rank_MrOnes`).
* The surplus subsequence: if `L(3r-1) < 6r/5 - 1`, the first jump `n`
  after `3r - 1` has `L(n) ≥ n - L(3r-1)`, so `t = ceil(n/2)` carries
  the surplus (`surplus_step`, `surplus_cofinal`).
* Principal spaces: a principal `S0 = G Q[X]_(<r)` gives the shifted
  relations `[GF]_j = 0`, `r + 2 ≤ j ≤ 3r`, and `G(1) = 0`
  (`principal_data`); clearing denominators and the content gives an
  integer vector not divisible by `p` (`int_vec`); Abel summation against
  the partial sums strips `X^u (1 - X)` and leaves a recurrence of order
  `r - u` on `3r - 1 - u` differences (`vec_rec`). Order below `r`
  contradicts the jump, `u = r` makes `a_2 = ... = a_(2r)` and the score
  at least `14r - 17` (`score_flat`), so `u = 0` and `L(3r-1) = r`
  (`principal_eq`).
* The claim composes: the cofinal surplus levels; the ranks; under
  eventual low score a surplus level `r ≥ 6` cannot be principal; and the
  transition from a principal low-score `r ≥ 3` through the next jump.
-/
import Collatz.G2Divergence.L811_CofinalComplexitySurplus.Statement

open Polynomial Finset

namespace Collatz.L811

variable {p : ℕ} {a : ℕ → ℤ}

/-! Difference terms and recurrences -/

/-- The zero-based difference term `s_k = g_{k+2}` over `F_p`. -/
def sq (p : ℕ) (a : ℕ → ℤ) (k : ℕ) : ZMod p := ((g a (k + 2) : ℤ) : ZMod p)

lemma sq_eq (k : ℕ) : sq p a k = (a (k + 2) : ZMod p) - (a (k + 1) : ZMod p) := by
  simp [sq, g]

lemma hasRec_iff (m h : ℕ) : HasRec p a m h ↔ ∃ e : ℕ → ZMod p, e 0 = 1 ∧
    ∀ k, h ≤ k → k < m → ∑ i ∈ range (h + 1), e i * sq p a (k - i) = 0 :=
  Iff.rfl

lemma hasRec_self (m : ℕ) : HasRec p a m m :=
  ⟨fun _ => 1, rfl, fun k hk hkm => absurd hkm (by omega)⟩

lemma hasRec_Lg (m : ℕ) : HasRec p a m (Lg p a m) := by
  have : sInf {h | HasRec p a m h} ∈ {h | HasRec p a m h} := Nat.sInf_mem ⟨m, hasRec_self m⟩
  exact this

lemma Lg_le {m h : ℕ} (hr : HasRec p a m h) : Lg p a m ≤ h :=
  Nat.sInf_le hr

lemma HasRec.mono {m m' h : ℕ} (hr : HasRec p a m h) (hm : m' ≤ m) : HasRec p a m' h := by
  obtain ⟨e, he0, he⟩ := hr
  exact ⟨e, he0, fun k hk hkm => he k hk (by omega)⟩

lemma HasRec.pad {m h h' : ℕ} (hr : HasRec p a m h) (hh : h ≤ h') : HasRec p a m h' := by
  obtain ⟨e, he0, he⟩ := (hasRec_iff _ _).mp hr
  refine (hasRec_iff _ _).mpr ⟨fun i => if i ≤ h then e i else 0, by simp [he0], fun k hk hkm => ?_⟩
  calc ∑ i ∈ range (h' + 1), (if i ≤ h then e i else 0) * sq p a (k - i)
      = ∑ i ∈ range (h + 1), (if i ≤ h then e i else 0) * sq p a (k - i) := by
        symm
        apply sum_subset
        · intro i hi
          simp only [mem_range] at hi ⊢
          omega
        · intro i _ hi
          simp only [mem_range] at hi
          rw [if_neg (by omega), zero_mul]
    _ = ∑ i ∈ range (h + 1), e i * sq p a (k - i) := by
        refine sum_congr rfl fun i hi => ?_
        simp only [mem_range] at hi
        rw [if_pos (by omega)]
    _ = 0 := he k (by omega) hkm

lemma Lg_mono {m m' : ℕ} (hm : m ≤ m') : Lg p a m ≤ Lg p a m' :=
  Lg_le ((hasRec_Lg m').mono hm)

/-! Elementary jump facts -/

/-- The cross bound `h ≥ n - l` at a jump from `l` to `h`. -/
lemma jump_bound {n : ℕ} (hn : IsJump p a n) : n ≤ Lg p a n + Lg p a (n - 1) := by
  obtain ⟨hn1, hlt⟩ := hn
  obtain ⟨c, hc0, hc⟩ := (hasRec_iff _ _).mp (hasRec_Lg (p := p) (a := a) (n - 1))
  obtain ⟨E, hE0, hE⟩ := (hasRec_iff _ _).mp (hasRec_Lg (p := p) (a := a) n)
  set l := Lg p a (n - 1) with hl
  set h := Lg p a n with hh
  by_contra hcon
  push Not at hcon
  have hd : ∑ i ∈ range (l + 1), c i * sq p a (n - 1 - i) = 0 := by
    have key : ∑ q ∈ range (h + 1), E q * ∑ i ∈ range (l + 1), c i * sq p a (n - 1 - q - i)
        = ∑ i ∈ range (l + 1), c i * ∑ q ∈ range (h + 1), E q * sq p a (n - 1 - i - q) := by
      simp only [mul_sum]
      rw [sum_comm]
      refine sum_congr rfl fun i _ => sum_congr rfl fun q _ => ?_
      rw [show n - 1 - q - i = n - 1 - i - q by omega]
      ring
    have hR : ∑ i ∈ range (l + 1), c i * ∑ q ∈ range (h + 1), E q * sq p a (n - 1 - i - q)
        = 0 := by
      refine sum_eq_zero fun i hi => ?_
      simp only [mem_range] at hi
      rw [hE (n - 1 - i) (by omega) (by omega), mul_zero]
    have h0 : ∑ q ∈ range h, E (q + 1) *
        ∑ i ∈ range (l + 1), c i * sq p a (n - 1 - (q + 1) - i) = 0 := by
      refine sum_eq_zero fun q hq => ?_
      simp only [mem_range] at hq
      rw [hc (n - 1 - (q + 1)) (by omega) (by omega), mul_zero]
    have hL : ∑ q ∈ range (h + 1), E q * ∑ i ∈ range (l + 1), c i * sq p a (n - 1 - q - i)
        = ∑ i ∈ range (l + 1), c i * sq p a (n - 1 - i) := by
      rw [sum_range_succ', h0, zero_add, hE0, one_mul]
      simp only [Nat.sub_zero]
    rw [← hL, key, hR]
  have hrec : HasRec p a n l := (hasRec_iff _ _).mpr ⟨c, hc0, fun k hk hkn => by
    rcases Nat.lt_or_ge k (n - 1) with h1 | h1
    · exact hc k hk h1
    · rw [show k = n - 1 by omega]
      exact hd⟩
  have := Lg_le hrec
  omega

lemma jump_lower {n : ℕ} (hn : IsJump p a n) : (n + 1) / 2 ≤ Lg p a n := by
  have := jump_bound hn
  have := hn.2
  omega

lemma ceil_half (n : ℕ) : ⌈(n : ℚ) / 2⌉₊ = (n + 1) / 2 := by
  obtain ⟨k, rfl | rfl⟩ := Nat.even_or_odd' n
  · rw [show (2 * k + 1) / 2 = k by omega]
    push_cast
    rw [show (2 * (k : ℚ)) / 2 = k by ring, Nat.ceil_natCast]
  · rw [show (2 * k + 1 + 1) / 2 = k + 1 by omega, Nat.ceil_eq_iff (by omega)]
    simp only [Nat.add_sub_cancel]
    push_cast
    constructor <;> linarith

lemma eligible_lower {r : ℕ} (hr : IsEligible p a r) :
    1 ≤ r ∧ ∀ m, 2 * r ≤ m → r ≤ Lg p a m := by
  obtain ⟨n, hn, rfl⟩ := hr
  rw [ceil_half]
  refine ⟨by have := hn.1; omega, fun m hm => (jump_lower hn).trans (Lg_mono (by omega))⟩

/-! Unbounded jumps -/

/-- Signs that agree modulo an odd prime are equal. -/
lemma sign_eq_of_cast (hp2 : 2 < p) {x y : ℤ} (hx : x = 1 ∨ x = -1) (hy : y = 1 ∨ y = -1)
    (h : (x : ZMod p) = (y : ZMod p)) : x = y := by
  rw [ZMod.intCast_eq_intCast_iff_dvd_sub] at h
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl
  · rfl
  · norm_num at h
    have := Int.le_of_dvd (by norm_num) h
    omega
  · norm_num at h
    have := Int.le_of_dvd (by norm_num) h
    omega
  · rfl

lemma sq_periodic [NeZero p] {l : ℕ} (e : ℕ → ZMod p) (he0 : e 0 = 1)
    (he : ∀ k, l ≤ k → ∑ i ∈ range (l + 1), e i * sq p a (k - i) = 0) :
    ∃ A P : ℕ, 1 ≤ P ∧ ∀ j, A ≤ j → sq p a (j + P) = sq p a j := by
  have hrec : ∀ k, l ≤ k → sq p a k = -∑ i ∈ range l, e (i + 1) * sq p a (k - (i + 1)) := by
    intro k hk
    have := he k hk
    rw [sum_range_succ', he0, one_mul, Nat.sub_zero] at this
    linear_combination this
  have main : ∀ A P : ℕ, (∀ i, i < l → sq p a (A + i) = sq p a (A + P + i)) →
      ∀ j, A ≤ j → sq p a (j + P) = sq p a j := by
    intro A P hw j
    induction j using Nat.strong_induction_on with
    | _ j ih =>
      intro hj
      rcases Nat.lt_or_ge j (A + l) with h1 | h1
      · obtain ⟨i, rfl⟩ : ∃ i, j = A + i := ⟨j - A, by omega⟩
        rw [show A + i + P = A + P + i by ring]
        exact (hw i (by omega)).symm
      · rw [hrec j (by omega), hrec (j + P) (by omega)]
        congr 1
        refine sum_congr rfl fun i hi => ?_
        simp only [mem_range] at hi
        rw [show j + P - (i + 1) = (j - (i + 1)) + P by omega,
          ih (j - (i + 1)) (by omega) (by omega)]
  obtain ⟨q1, q2, hne, hq⟩ := Fintype.exists_ne_map_eq_of_card_lt
    (fun q : Fin (Fintype.card (Fin l → ZMod p) + 1) => fun i : Fin l => sq p a (q + i))
    (by simp)
  have hne' : (q1 : ℕ) ≠ q2 := fun h => hne (Fin.ext h)
  rcases Nat.lt_or_gt_of_ne hne' with h | h
  · refine ⟨q1, q2 - q1, by omega, main q1 (q2 - q1) fun i hi => ?_⟩
    have := congrFun hq ⟨i, hi⟩
    simp only at this
    rw [show (q1 : ℕ) + (q2 - q1) + i = q2 + i by omega]
    exact this
  · refine ⟨q2, q1 - q2, by omega, main q2 (q1 - q2) fun i hi => ?_⟩
    have := congrFun hq ⟨i, hi⟩
    simp only at this
    rw [show (q2 : ℕ) + (q1 - q2) + i = q1 + i by omega]
    exact this.symm

lemma periodic_of_sq (hp2 : 2 < p) (hsign : ∀ j, a j = 1 ∨ a j = -1) {A P : ℕ} (hP : 1 ≤ P)
    (hs : ∀ j, A ≤ j → sq p a (j + P) = sq p a j) : EventuallyPeriodic a := by
  have hstep : ∀ m, (a (m + 2) : ZMod p) - (a (m + 1) : ZMod p) = sq p a m := fun m =>
    (sq_eq m).symm
  set C : ZMod p := (a (A + 1 + P) : ZMod p) - (a (A + 1) : ZMod p) with hC
  have hconst : ∀ n, A + 1 ≤ n → (a (n + P) : ZMod p) - (a n : ZMod p) = C := by
    intro n hn
    induction n, hn using Nat.le_induction with
    | base => rfl
    | succ n hn ih =>
      obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
      have h1 := hstep (m + P)
      have h2 := hstep m
      have h3 := hs m (by omega)
      rw [show m + P + 2 = m + 1 + 1 + P by ring, show m + P + 1 = m + 1 + P by ring] at h1
      rw [show m + 2 = m + 1 + 1 by ring] at h2
      linear_combination ih + h1 - h2 + h3
  have hmul : ∀ k n, A + 1 ≤ n → (a (n + k * P) : ZMod p) = (a n : ZMod p) + k * C := by
    intro k
    induction k with
    | zero => intro n _; simp
    | succ k ih =>
      intro n hn
      have := hconst (n + k * P) (by omega)
      rw [show n + (k + 1) * P = n + k * P + P by ring]
      push_cast
      linear_combination this + ih n hn
  refine ⟨A + 1, p * P, Nat.one_le_iff_ne_zero.mpr (Nat.mul_ne_zero (by omega) (by omega)),
    fun n hn => sign_eq_of_cast hp2 (hsign _) (hsign _) ?_⟩
  rw [show n + p * P = n + p * P from rfl, hmul p n hn, ZMod.natCast_self, zero_mul, add_zero]

lemma Lg_unbounded (hp : p.Prime) (hp2 : 2 < p) (hsign : ∀ j, a j = 1 ∨ a j = -1)
    (hper : ¬ EventuallyPeriodic a) (l : ℕ) : ∃ m, l < Lg p a m := by
  have : NeZero p := ⟨hp.ne_zero⟩
  by_contra hcon
  push Not at hcon
  have hall : ∀ m, HasRec p a m l := fun m => (hasRec_Lg m).pad (hcon m)
  have key : ∃ c : Fin (l + 1) → ZMod p, ∀ m, c 0 = 1 ∧ ∀ k, l ≤ k → k < m →
      ∑ i : Fin (l + 1), c i * sq p a (k - i) = 0 := by
    by_contra hno
    simp only [not_exists, not_forall] at hno
    choose M hM using hno
    obtain ⟨e, he0, he⟩ := (hasRec_iff _ _).mp (hall (univ.sup M))
    apply hM (fun i => e i)
    refine ⟨he0, fun k hk hkm => ?_⟩
    exact (Fin.sum_univ_eq_sum_range (fun i => e i * sq p a (k - i)) (l + 1)).trans
      (he k hk (lt_of_lt_of_le hkm (le_sup (mem_univ _))))
  obtain ⟨c, hc⟩ := key
  set e : ℕ → ZMod p := fun i => if h : i < l + 1 then c ⟨i, h⟩ else 0 with he
  have he0 : e 0 = 1 := by
    simp only [e, dif_pos (show 0 < l + 1 by omega)]
    exact (hc 0).1
  have hrec : ∀ k, l ≤ k → ∑ i ∈ range (l + 1), e i * sq p a (k - i) = 0 := by
    intro k hk
    calc ∑ i ∈ range (l + 1), e i * sq p a (k - i)
        = ∑ i : Fin (l + 1), e i * sq p a (k - i) :=
          (Fin.sum_univ_eq_sum_range (fun i => e i * sq p a (k - i)) (l + 1)).symm
      _ = ∑ i : Fin (l + 1), c i * sq p a (k - i) :=
          sum_congr rfl fun i _ => by simp only [e, dif_pos i.isLt, Fin.eta]
      _ = 0 := (hc (k + 1)).2 k hk (by omega)
  obtain ⟨A, P, hP, hs⟩ := sq_periodic e he0 hrec
  exact hper (periodic_of_sq hp2 hsign hP hs)

lemma exists_rise (hunb : ∀ l, ∃ m, l < Lg p a m) (m0 : ℕ) :
    ∃ n, m0 < n ∧ IsJump p a n ∧ Lg p a (n - 1) = Lg p a m0 ∧
      ∀ m, m0 ≤ m → m < n → Lg p a m = Lg p a m0 := by
  classical
  have hex : ∃ n, Lg p a m0 < Lg p a n := hunb _
  have hspec : Lg p a m0 < Lg p a (Nat.find hex) := Nat.find_spec hex
  have hmin : ∀ m, m < Nat.find hex → Lg p a m ≤ Lg p a m0 := fun m hm =>
    not_lt.mp (Nat.find_min hex hm)
  have hlt : m0 < Nat.find hex := by
    by_contra h
    push Not at h
    exact (not_le.mpr hspec) (Lg_mono h)
  have hflat : ∀ m, m0 ≤ m → m < Nat.find hex → Lg p a m = Lg p a m0 := fun m h1 h2 =>
    le_antisymm (hmin m h2) (Lg_mono h1)
  refine ⟨Nat.find hex, hlt, ⟨by omega, ?_⟩, hflat _ (by omega) (by omega), hflat⟩
  rw [hflat _ (by omega) (by omega)]
  exact hspec

/-! The surplus subsequence -/

lemma surplus_step (hunb : ∀ l, ∃ m, l < Lg p a m) {r : ℕ} (hr : IsEligible p a r) :
    ∃ t, r ≤ t ∧ IsEligible p a t ∧ (6 * (t : ℝ) / 5 - 1) ≤ (Lg p a (3 * t - 1) : ℝ) := by
  by_cases hs : (6 * (r : ℝ) / 5 - 1) ≤ (Lg p a (3 * r - 1) : ℝ)
  · exact ⟨r, le_rfl, hr, hs⟩
  push Not at hs
  obtain ⟨hr1, -⟩ := eligible_lower hr
  obtain ⟨n, hn, hjump, hprev, -⟩ := exists_rise hunb (3 * r - 1)
  have hb := jump_bound hjump
  rw [hprev] at hb
  have hmono : Lg p a n ≤ Lg p a (3 * ((n + 1) / 2) - 1) := Lg_mono (by omega)
  refine ⟨(n + 1) / 2, by omega, ⟨n, hjump, (ceil_half n).symm⟩, ?_⟩
  have h1 : 3 * (r : ℝ) ≤ n := by exact_mod_cast (show 3 * r ≤ n by omega)
  have h2 : 2 * (((n + 1) / 2 : ℕ) : ℝ) ≤ n + 1 := by
    exact_mod_cast (show 2 * ((n + 1) / 2) ≤ n + 1 by omega)
  have h3 : (n : ℝ) ≤ Lg p a n + Lg p a (3 * r - 1) := by exact_mod_cast hb
  have h4 : (Lg p a n : ℝ) ≤ Lg p a (3 * ((n + 1) / 2) - 1) := by exact_mod_cast hmono
  linarith

lemma surplus_cofinal (hunb : ∀ l, ∃ m, l < Lg p a m) : surplusCofinal p a := by
  intro R
  obtain ⟨n, hn, hjump, -, -⟩ := exists_rise hunb (2 * R)
  obtain ⟨t, ht, htE, htS⟩ := surplus_step hunb (r := (n + 1) / 2) ⟨n, hjump, (ceil_half n).symm⟩
  exact ⟨t, by omega, htE, htS⟩

/-! Fullness and nontrapping -/

/-- A row relation of `M_r` with constant right-hand side `-ν` vanishes. -/
lemma rows_zero [Fact p.Prime] {r : ℕ} (hr : IsEligible p a r) (μ : ℕ → ZMod p) (ν : ZMod p)
    (h : ∀ k, k ≤ 2 * r → ∑ i ∈ range r, μ i * (a (2 * r + 1 + i - k) : ZMod p) + ν = 0) :
    ∀ i, i < r → μ i = 0 := by
  classical
  obtain ⟨hr1, hlow⟩ := eligible_lower hr
  by_contra hcon
  push Not at hcon
  obtain ⟨i0, hi0, hμi0⟩ := hcon
  set w := Nat.findGreatest (fun i => μ i ≠ 0) (r - 1) with hw
  have hwP : μ w ≠ 0 :=
    Nat.findGreatest_spec (P := fun i => μ i ≠ 0) (show i0 ≤ r - 1 by omega) hμi0
  have hwle : w ≤ r - 1 := Nat.findGreatest_le _
  have hwgt : ∀ i, w < i → i < r → μ i = 0 := fun i h1 h2 => by
    by_contra h
    exact Nat.findGreatest_is_greatest h1 (by omega) h
  have hdiff : ∀ k, w ≤ k → k < 2 * r + w →
      ∑ i ∈ range (w + 1), μ i * sq p a (i + k - w) = 0 := by
    intro k hk1 hk2
    have e1 := h (2 * r + w - 1 - k) (by omega)
    have e2 := h (2 * r + w - k) (by omega)
    have hfull : ∑ i ∈ range r, μ i * sq p a (i + k - w) = 0 := by
      have : ∑ i ∈ range r, μ i * sq p a (i + k - w) =
          (∑ i ∈ range r, μ i * (a (2 * r + 1 + i - (2 * r + w - 1 - k)) : ZMod p) + ν) -
          (∑ i ∈ range r, μ i * (a (2 * r + 1 + i - (2 * r + w - k)) : ZMod p) + ν) := by
        rw [add_sub_add_right_eq_sub, ← sum_sub_distrib]
        refine sum_congr rfl fun i _ => ?_
        rw [show 2 * r + 1 + i - (2 * r + w - 1 - k) = i + k - w + 2 by omega,
          show 2 * r + 1 + i - (2 * r + w - k) = i + k - w + 1 by omega, sq_eq, mul_sub]
      rw [this, e1, e2, sub_zero]
    rw [← hfull]
    apply sum_subset
    · intro i
      simp only [mem_range]
      omega
    · intro i hi hi'
      simp only [mem_range] at hi hi'
      rw [hwgt i (by omega) hi, zero_mul]
  have hrec : HasRec p a (2 * r + w) w := by
    refine (hasRec_iff _ _).mpr ⟨fun i => μ (w - i) * (μ w)⁻¹, by simp [hwP], fun k hk1 hk2 => ?_⟩
    have := hdiff k hk1 hk2
    rw [← sum_range_reflect] at this
    calc ∑ i ∈ range (w + 1), μ (w - i) * (μ w)⁻¹ * sq p a (k - i)
        = (μ w)⁻¹ * ∑ i ∈ range (w + 1), μ (w + 1 - 1 - i) * sq p a (w + 1 - 1 - i + k - w) := by
          rw [mul_sum]
          refine sum_congr rfl fun i hi => ?_
          simp only [mem_range] at hi
          rw [show w + 1 - 1 - i = w - i by omega, show w - i + k - w = k - i by omega]
          ring
      _ = 0 := by rw [this, mul_zero]
  have := Lg_le hrec
  have := hlow (2 * r + w) (by omega)
  omega

lemma sum_fin_ext {r : ℕ} (c : Fin r → ZMod p) (F : ℕ → ZMod p) :
    ∑ n ∈ range r, (if h : n < r then c ⟨n, h⟩ else 0) * F n = ∑ i : Fin r, c i * F i :=
  (Fin.sum_univ_eq_sum_range (fun n => (if h : n < r then c ⟨n, h⟩ else 0) * F n) r).symm.trans
    (sum_congr rfl fun i _ => by simp)

lemma rank_Mr [Fact p.Prime] {r : ℕ} (hr : IsEligible p a r) :
    ((Mr a r).map (Int.cast : ℤ → ZMod p)).rank = r := by
  have hli : LinearIndependent (ZMod p) ((Mr a r).map (Int.cast : ℤ → ZMod p)).row := by
    rw [Fintype.linearIndependent_iff]
    intro c hc
    have hz := rows_zero hr (fun n => if h : n < r then c ⟨n, h⟩ else 0) 0 (fun k hk => by
      have := congrFun hc ⟨k, by omega⟩
      simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Matrix.row, Matrix.map_apply,
        Mr, Matrix.of_apply, Pi.zero_apply] at this
      rw [add_zero, sum_fin_ext]
      exact this)
    intro i
    have := hz i i.isLt
    simpa using this
  rw [hli.rank_matrix, Fintype.card_fin]

lemma rank_MrOnes [Fact p.Prime] {r : ℕ} (hr : IsEligible p a r) : (MrOnes p a r).rank = r + 1 := by
  have hli : LinearIndependent (ZMod p) (MrOnes p a r).row := by
    rw [Fintype.linearIndependent_iff]
    intro c hc
    have hcol : ∀ k, k ≤ 2 * r →
        ∑ i : Fin r, c (Sum.inl i) * (a (2 * r + 1 + i - k) : ZMod p) + c (Sum.inr ()) = 0 := by
      intro k hk
      have := congrFun hc ⟨k, by omega⟩
      simpa [Finset.sum_apply, Fintype.sum_sum_type, Matrix.row, MrOnes, Mr] using this
    have hz := rows_zero hr (fun n => if h : n < r then c (Sum.inl ⟨n, h⟩) else 0)
      (c (Sum.inr ())) (fun k hk => by rw [sum_fin_ext (fun i => c (Sum.inl i))]; exact hcol k hk)
    have hl : ∀ i : Fin r, c (Sum.inl i) = 0 := fun i => by
      have := hz i i.isLt
      simpa using this
    have hu : c (Sum.inr ()) = 0 := by
      have := hcol 0 (by omega)
      simpa [hl] using this
    rintro (i | u)
    · exact hl i
    · exact hu
  rw [hli.rank_matrix]
  simp

/-! Principal spaces -/

lemma sum_shift (N m : ℕ) (u f : ℕ → ℚ) (hm : m ≤ N) :
    ∑ k ∈ range N, u k * (if m ≤ k then f (k - m) else 0) =
      ∑ e ∈ range (N - m), u (m + e) * f e := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hm
  rw [sum_range_add, Nat.add_sub_cancel_left]
  have hz : ∑ k ∈ range m, u k * (if m ≤ k then f (k - m) else 0) = 0 :=
    sum_eq_zero fun k hk => by
      simp only [mem_range] at hk
      rw [if_neg (by omega), mul_zero]
  rw [hz, zero_add]
  refine sum_congr rfl fun e _ => ?_
  rw [if_pos (by omega), Nat.add_sub_cancel_left]

lemma row_rel {r m i : ℕ} {G : ℚ[X]} (hG : G.natDegree ≤ r + 1) (hm : m < r) (hi : i < r)
    (hQ : G * X ^ m ∈ S0 a r) :
    ∑ e ∈ range (r + 2), G.coeff e * (a (2 * r + 1 + i - m - e) : ℚ) = 0 := by
  have := congrFun hQ.2.1 ⟨i, hi⟩
  simp only [Matrix.mulVec, dotProduct, Matrix.map_apply, Mr, Matrix.of_apply,
    Pi.zero_apply] at this
  have h1 := (Fin.sum_univ_eq_sum_range
    (fun k => (a (2 * r + 1 + i - k) : ℚ) * (G * X ^ m).coeff k) (2 * r + 1)).symm.trans this
  simp only [coeff_mul_X_pow'] at h1
  rw [sum_shift _ _ _ _ (by omega)] at h1
  rw [← h1]
  symm
  calc ∑ e ∈ range (2 * r + 1 - m), (a (2 * r + 1 + i - (m + e)) : ℚ) * G.coeff e
      = ∑ e ∈ range (r + 2), (a (2 * r + 1 + i - (m + e)) : ℚ) * G.coeff e := by
        symm
        apply sum_subset
        · intro e
          simp only [mem_range]
          omega
        · intro e _ he
          simp only [mem_range] at he
          rw [coeff_eq_zero_of_natDegree_lt (by omega), mul_zero]
    _ = ∑ e ∈ range (r + 2), G.coeff e * (a (2 * r + 1 + i - m - e) : ℚ) := by
        refine sum_congr rfl fun e _ => ?_
        rw [Nat.sub_add_eq, mul_comm]

lemma principal_data {r : ℕ} (hr : 1 ≤ r) (h : IsPrincipal a r) :
    ∃ q : ℕ → ℚ, (∃ e, e < r + 2 ∧ q e ≠ 0) ∧ ∑ e ∈ range (r + 2), q e = 0 ∧
      ∀ j, r + 2 ≤ j → j ≤ 3 * r → ∑ e ∈ range (r + 2), q e * (a (j - e) : ℚ) = 0 := by
  obtain ⟨G, hG0, hS⟩ := h
  have hmem : ∀ m, m < r → G * X ^ m ∈ S0 a r := fun m hm => by
    rw [hS]
    exact ⟨X ^ m, by rw [degree_X_pow]; exact_mod_cast hm, rfl⟩
  have hdeg : G.natDegree ≤ r + 1 := by
    have h1 := natDegree_le_of_degree_le (hmem (r - 1) (by omega)).1
    rw [natDegree_mul_X_pow (r - 1) hG0] at h1
    omega
  refine ⟨G.coeff, ⟨G.natDegree, by omega, leadingCoeff_ne_zero.mpr hG0⟩, ?_, ?_⟩
  · have := (hmem 0 hr).2.2
    rw [pow_zero, mul_one, eval_eq_sum_range' (show G.natDegree < r + 2 by omega)] at this
    simpa using this
  · intro j hj1 hj2
    rcases le_or_gt j (2 * r + 1) with hj | hj
    · have := row_rel (i := j - r - 2) hdeg (show r - 1 < r by omega) (by omega)
        (hmem (r - 1) (by omega))
      rw [show 2 * r + 1 + (j - r - 2) - (r - 1) = j by omega] at this
      exact this
    · have := row_rel (i := r - 1) hdeg (show 3 * r - j < r by omega) (by omega)
        (hmem (3 * r - j) (by omega))
      rw [show 2 * r + 1 + (r - 1) - (3 * r - j) = j by omega] at this
      exact this

lemma int_vec (hp : p.Prime) (n : ℕ) (q : ℕ → ℚ) (hq : ∃ e, e < n ∧ q e ≠ 0) :
    ∃ (z : ℕ → ℤ) (c : ℚ), c ≠ 0 ∧ (∀ e, e < n → (z e : ℚ) = c * q e) ∧
      ∃ e, e < n ∧ ¬ (p : ℤ) ∣ z e := by
  obtain ⟨e0, he0n, he0⟩ := hq
  set D : ℕ := ∏ e ∈ range n, (q e).den with hD
  have hDne : (D : ℚ) ≠ 0 := by
    have : D ≠ 0 := prod_ne_zero_iff.mpr fun e _ => (q e).den_nz
    exact_mod_cast this
  set z0 : ℕ → ℤ := fun e => (q e).num * ((D / (q e).den : ℕ) : ℤ) with hz0
  have hz0q : ∀ e, e < n → (z0 e : ℚ) = D * q e := by
    intro e he
    have hdvd : (q e).den ∣ D := dvd_prod_of_mem _ (mem_range.mpr he)
    have hden : ((q e).den : ℚ) ≠ 0 := by exact_mod_cast (q e).den_nz
    simp only [z0, Int.cast_mul, Int.cast_natCast]
    rw [Nat.cast_div hdvd hden, ← Rat.mul_den_eq_num (q e)]
    field_simp
  have hs : (range n).Nonempty := ⟨e0, mem_range.mpr he0n⟩
  obtain ⟨z, hz, hg⟩ := Finset.extract_gcd z0 hs
  have hd : (range n).gcd z0 ≠ 0 := by
    intro h0
    rw [Finset.gcd_eq_zero_iff] at h0
    have h1 := hz0q e0 he0n
    rw [h0 e0 (mem_range.mpr he0n)] at h1
    push_cast at h1
    exact he0 ((mul_eq_zero.mp h1.symm).resolve_left hDne)
  refine ⟨z, D / (((range n).gcd z0 : ℤ) : ℚ), div_ne_zero hDne (by exact_mod_cast hd),
    fun e he => ?_, ?_⟩
  · have h1 := hz e (mem_range.mpr he)
    have h2 := hz0q e he
    rw [h1] at h2
    push_cast at h2
    have hdq : (((range n).gcd z0 : ℤ) : ℚ) ≠ 0 := by exact_mod_cast hd
    field_simp
    linear_combination h2
  · by_contra hall
    push Not at hall
    have h1 : (p : ℤ) ∣ (range n).gcd z := Finset.dvd_gcd fun e he => hall e (mem_range.mp he)
    rw [hg] at h1
    have h2 := Int.eq_one_of_dvd_one (by positivity) h1
    exact hp.one_lt.ne' (by exact_mod_cast h2)

lemma vec_rec [Fact p.Prime] {r : ℕ} (B : ℕ → ZMod p) (hS : ∑ e ∈ range (r + 2), B e = 0)
    (hR : ∀ j, r + 2 ≤ j → j ≤ 3 * r → ∑ e ∈ range (r + 2), B e * (a (j - e) : ZMod p) = 0)
    (hN : ∃ e, e < r + 2 ∧ B e ≠ 0) :
    ∃ u, u ≤ r ∧ HasRec p a (3 * r - 1 - u) (r - u) := by
  classical
  set P : ℕ → ZMod p := fun k => ∑ e ∈ range (k + 1), B e with hP
  have hPs : ∀ k, P (k + 1) = P k + B (k + 1) := fun k => sum_range_succ _ _
  have abel : ∀ j n : ℕ, ∑ e ∈ range (n + 1), B e * (a (j - e) : ZMod p) =
      ∑ e ∈ range n, P e * ((a (j - e) : ZMod p) - (a (j - (e + 1)) : ZMod p)) +
        P n * (a (j - n) : ZMod p) := by
    intro j n
    induction n with
    | zero => simp [P]
    | succ n ih =>
      rw [sum_range_succ, ih, sum_range_succ, hPs n]
      ring
  have hPr : P (r + 1) = 0 := hS
  have hex' : ∃ k, k ≤ r + 1 ∧ P k ≠ 0 := by
    obtain ⟨e, he, hBe⟩ := hN
    by_cases hPe : P e = 0
    · cases e with
      | zero => exact absurd (by simpa [P] using hPe) hBe
      | succ e =>
        refine ⟨e, by omega, fun h => hBe ?_⟩
        have := hPs e
        rw [hPe, h, zero_add] at this
        exact this.symm
    · exact ⟨e, by omega, hPe⟩
  have hex : ∃ k, P k ≠ 0 := let ⟨k, _, hk⟩ := hex'; ⟨k, hk⟩
  have hu : P (Nat.find hex) ≠ 0 := Nat.find_spec hex
  have hbelow : ∀ k, k < Nat.find hex → P k = 0 := fun k hk => not_not.mp (Nat.find_min hex hk)
  have hur : Nat.find hex ≤ r := by
    obtain ⟨k, hk, hPk⟩ := hex'
    have := Nat.find_min' hex hPk
    have hne : Nat.find hex ≠ r + 1 := fun h => hu (h ▸ hPr)
    omega
  set u := Nat.find hex with hudef
  have hrel : ∀ j, r + 2 ≤ j → j ≤ 3 * r →
      ∑ e ∈ range (r + 1), P e * sq p a (j - 2 - e) = 0 := by
    intro j hj1 hj2
    have h1 := hR j hj1 hj2
    have h2 := abel j (r + 1)
    rw [show r + 1 + 1 = r + 2 from rfl, hPr, zero_mul, add_zero] at h2
    rw [h2] at h1
    rw [← h1]
    refine sum_congr rfl fun e he => ?_
    simp only [mem_range] at he
    rw [sq_eq, show j - 2 - e + 2 = j - e by omega, show j - 2 - e + 1 = j - (e + 1) by omega]
  refine ⟨u, hur, (hasRec_iff _ _).mpr
    ⟨fun q => P (u + q) * (P u)⁻¹, by simp [hu], fun k hk1 hk2 => ?_⟩⟩
  have h1 := hrel (k + 2 + u) (by omega) (by omega)
  rw [show r + 1 = u + (r - u + 1) by omega, sum_range_add] at h1
  have hz : ∑ e ∈ range u, P e * sq p a (k + 2 + u - 2 - e) = 0 :=
    sum_eq_zero fun e he => by rw [hbelow e (mem_range.mp he), zero_mul]
  rw [hz, zero_add] at h1
  calc ∑ i ∈ range (r - u + 1), P (u + i) * (P u)⁻¹ * sq p a (k - i)
      = (P u)⁻¹ * ∑ i ∈ range (r - u + 1), P (u + i) * sq p a (k + 2 + u - 2 - (u + i)) := by
        rw [mul_sum]
        refine sum_congr rfl fun i hi => ?_
        rw [show k + 2 + u - 2 - (u + i) = k - i by omega]
        ring
    _ = 0 := by rw [h1, mul_zero]

lemma beta_pos : 0 < beta :=
  Real.logb_pos (by norm_num) (by norm_num)

lemma beta_lt_one : beta < 1 := by
  unfold beta
  rw [Real.logb_lt_iff_lt_rpow (by norm_num) (by norm_num)]
  norm_num

lemma scoreSet_bdd (r : ℕ) : BddAbove (scoreSet a r) := by
  refine ⟨21 * r, ?_⟩
  rintro x ⟨i, k, t, hi, hk, ht, hikt, σ, -, -, rfl⟩
  have h1 : (t : ℝ) ≤ 3 * r := by exact_mod_cast (show t ≤ 3 * r by omega)
  have h2 : (0 : ℝ) ≤ beta * (i + k) := mul_nonneg beta_pos.le (by positivity)
  linarith

/-- Equal signs `a_2 = ... = a_(2r)` force the score past `r/10`. -/
lemma score_flat {r : ℕ} (hr2 : 2 ≤ r) (hflat : ∀ k, k < 2 * r - 1 → a (k + 2) = a (k + 1)) :
    (r : ℝ) / 10 ≤ score a r := by
  have hmem : 7 * ((2 * r - 2 : ℕ) : ℝ) - beta * ((2 : ℕ) + (1 : ℕ) : ℝ) ∈ scoreSet a r := by
    refine ⟨2, 1, 2 * r - 2, by norm_num, le_rfl, by omega, by omega, 1, Or.inl rfl,
      fun j hj => ?_, rfl⟩
    rw [one_mul, show 2 + 1 + j = j + 1 + 2 by ring, show 2 + j = j + 1 + 1 by ring]
    exact (hflat (j + 1) (by omega)).symm
  have h1 := le_csSup (scoreSet_bdd r) hmem
  have h2 : ((2 * r - 2 : ℕ) : ℝ) = 2 * r - 2 := by
    rw [Nat.cast_sub (by omega)]
    push_cast
    ring
  rw [h2] at h1
  have h3 := beta_lt_one
  have h4 : (2 : ℝ) ≤ r := by exact_mod_cast hr2
  simp only [score]
  push_cast at h1
  linarith

/-- A principal low-score eligible level `r ≥ 2` has `L_p(3r-1) = r`. -/
lemma principal_eq (hp : p.Prime) (hp2 : 2 < p) (hsign : ∀ j, a j = 1 ∨ a j = -1) {r : ℕ}
    (hr : IsEligible p a r) (hr2 : 2 ≤ r) (hlow : score a r < (r : ℝ) / 10)
    (hpr : IsPrincipal a r) : Lg p a (3 * r - 1) = r := by
  have := Fact.mk hp
  obtain ⟨hr1, hlowL⟩ := eligible_lower hr
  obtain ⟨q, hqN, hqS, hqR⟩ := principal_data hr1 hpr
  obtain ⟨z, c, hc, hzq, hzN⟩ := int_vec hp (r + 2) q hqN
  have hzS : ∑ e ∈ range (r + 2), z e = 0 := by
    have : ((∑ e ∈ range (r + 2), z e : ℤ) : ℚ) = c * ∑ e ∈ range (r + 2), q e := by
      push_cast
      rw [mul_sum]
      exact sum_congr rfl fun e he => hzq e (mem_range.mp he)
    rw [hqS, mul_zero] at this
    exact_mod_cast this
  have hzR : ∀ j, r + 2 ≤ j → j ≤ 3 * r → ∑ e ∈ range (r + 2), z e * a (j - e) = 0 := by
    intro j hj1 hj2
    have : ((∑ e ∈ range (r + 2), z e * a (j - e) : ℤ) : ℚ) =
        c * ∑ e ∈ range (r + 2), q e * (a (j - e) : ℚ) := by
      push_cast
      rw [mul_sum]
      refine sum_congr rfl fun e he => ?_
      rw [hzq e (mem_range.mp he)]
      ring
    rw [hqR j hj1 hj2, mul_zero] at this
    exact_mod_cast this
  obtain ⟨u, hur, hrec⟩ := vec_rec (p := p) (a := a) (r := r) (fun e => (z e : ZMod p))
    (by have := congrArg (Int.cast : ℤ → ZMod p) hzS; push_cast at this; exact this)
    (fun j hj1 hj2 => by
      have := congrArg (Int.cast : ℤ → ZMod p) (hzR j hj1 hj2)
      push_cast at this
      exact this)
    (let ⟨e, he, hz⟩ := hzN
     ⟨e, he, fun h => hz ((ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp h)⟩)
  have hL := Lg_le hrec
  rcases Nat.eq_zero_or_pos u with h0 | hu
  · subst h0
    have := hlowL (3 * r - 1) (by omega)
    simp only [Nat.sub_zero] at hL
    omega
  · rcases Nat.lt_or_ge u r with hu' | hu'
    · have := hlowL (3 * r - 1 - u) (by omega)
      omega
    · exfalso
      have heq : u = r := by omega
      have hrec' : HasRec p a (2 * r - 1) 0 := by
        rw [heq, Nat.sub_self, show 3 * r - 1 - r = 2 * r - 1 by omega] at hrec
        exact hrec
      have hflat : ∀ k, k < 2 * r - 1 → a (k + 2) = a (k + 1) := by
        obtain ⟨e, he0, he⟩ := (hasRec_iff _ _).mp hrec'
        intro k hk
        have := he k (by omega) hk
        rw [sum_range_one, he0, one_mul, Nat.sub_zero, sq_eq, sub_eq_zero] at this
        exact sign_eq_of_cast hp2 (hsign _) (hsign _) this
      have := score_flat hr2 hflat
      linarith

/-! The claim -/

lemma nonprincipal (hp : p.Prime) (hp2 : 2 < p) (hsign : ∀ j, a j = 1 ∨ a j = -1)
    (hunb : ∀ l, ∃ m, l < Lg p a m) : nonprincipalCofinal p a := by
  rintro ⟨R₀, hR₀⟩ R
  obtain ⟨t, ht, htE, htS⟩ := surplus_cofinal hunb (max R (max R₀ 6))
  refine ⟨t, by omega, htE, htS, fun hpr => ?_⟩
  have h := principal_eq hp hp2 hsign htE (by omega) (hR₀ t (by omega)) hpr
  rw [h] at htS
  have : (6 : ℝ) ≤ t := by exact_mod_cast (show 6 ≤ t by omega)
  linarith

lemma transition (hp : p.Prime) (hp2 : 2 < p) (hsign : ∀ j, a j = 1 ∨ a j = -1)
    (hunb : ∀ l, ∃ m, l < Lg p a m) : principalTransition p a := by
  intro r hr3 hr hlow hpr
  have hL := principal_eq hp hp2 hsign hr (by omega) hlow hpr
  obtain ⟨hr1, hlowL⟩ := eligible_lower hr
  obtain ⟨n, hn, hjump, hprev, hflat⟩ := exists_rise hunb (3 * r - 1)
  have hb := jump_bound hjump
  rw [hprev, hL] at hb
  have hmono := Lg_mono (p := p) (a := a) (show n ≤ 3 * ((n + 1) / 2) - 1 by omega)
  have h3r : ⌈(3 * r : ℚ) / 2⌉₊ = (3 * r + 1) / 2 := by
    have := ceil_half (3 * r)
    push_cast at this
    exact this
  refine ⟨hL, n, ?_⟩
  rw [ceil_half n, h3r]
  refine ⟨by omega, hjump, fun m hm hjm => ?_, ⟨n, hjump, (ceil_half n).symm⟩,
    by omega, by omega, fun hlow' hpr' => ?_⟩
  · by_contra hm2
    push Not at hm2
    obtain ⟨hm1, hlt⟩ := hjm
    rcases Nat.lt_or_ge m (3 * r) with h | h
    · have := hlowL (m - 1) (by omega)
      have := Lg_mono (p := p) (a := a) (show m ≤ 3 * r - 1 by omega)
      omega
    · have := hflat m (by omega) hm
      have := hflat (m - 1) (by omega) (by omega)
      omega
  · have h' := principal_eq hp hp2 hsign ⟨n, hjump, (ceil_half n).symm⟩ (by omega) hlow' hpr'
    omega

theorem claim : statement := by
  intro p a hp hsign hper
  have hpp : p.Prime := by rcases hp with rfl | rfl <;> norm_num
  have hp2 : 2 < p := by rcases hp with rfl | rfl <;> norm_num
  have := Fact.mk hpp
  have hunb := Lg_unbounded hpp hp2 hsign hper
  exact ⟨surplus_cofinal hunb, fun r hr => ⟨rank_Mr hr, rank_MrOnes hr⟩,
    nonprincipal hpp hp2 hsign hunb, transition hpp hp2 hsign hunb⟩

end Collatz.L811
