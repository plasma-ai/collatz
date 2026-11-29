/-
Collatz/G1Tower/L3597_PositiveGroupClockSpan/Proof.lean -- proof of claim
L3597.

Wiki claim: wiki/theory/g1_tower/L3597_positive_group_clock_span (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Valuation calculus: `out` is completely multiplicative on positive
  integers (`out_mul`); a sum with a unique term of least `q`-adic order
  has that order (`val_sum_eq`), so a group sum has `v3` equal to the
  `p` of its last index (`v3_G`), the toll groups have `v2` equal to the
  `b` of their first index, and the source group has `v2 = b_j` for the
  first omitted toll `j` (`Omit.v2_src`, `Omit.v2_G`).
* Common prime powers: `v2 g = b_j` and `v3 g = p_m` (`Omit.v2_g`,
  `v3_g`), which give the exact primitive cost identity
  `H/W = 2^(N-b_j) (g*)^R / prod out(G)` (`Omit.HW_nat`, `Omit.HW_real`).
* Group clock spans: every group sum has `out(G) >= 2^(w)` with `w` the
  clock width of its interval, the source interval starting at the first
  omitted toll (`Omit.out_ge`).
* Covering the clock gaps: the uncovered mesh gaps inject into the groups
  other than the source group and the group of `j`, so there are at most
  `R-2` of them (`Omit.card_uncov`); `sum_le_D` bounds their total by
  `D_(R-2)` through the descending sorted list (`sorted_take_sum`), which
  gives `Omit.span_bound` and the general bound (`Phi_le_general`).
* Singleton source: `j = 1`, `out(G_0) = C_0`, `g* <= C_0`
  (`Single.prod_ge`, `Phi_le_single`).
* Exact source phase price: `G_0/g = 3^(p_s-p_m) out(G_0/g)`
  (`Omit.src_nat`), giving `Omit.exact_phase` and `Omit.phase_le`.
* Source group with the last toll: `Omit.chain1` (the identity with
  `out(G_0) >= t_0/(2^(b_j) 3^(p_m))`), `Omit.chain2` (`I^(R-1) <=` the
  product, `g* | I`), `Omit.chain3` (`g* | out(B)` and `g* | I`).
* Asymptotics: `N - b_m + D_k <= (k+1) h_N` (`span_h`) turns the bounds
  into the requirement on `log2 g*` (`asymp_gstar`) and the
  impossibility for a bounded singleton `C_0` (`asymp_single`), the
  latter through `1/N <= h_N/N -> 0`.
* `claim` assembles the seven parts; the `R = 2` part is the general
  bound with `D 0 = 0`.
-/
import Collatz.G1Tower.L3597_PositiveGroupClockSpan.Statement

namespace Collatz.L3597

open Finset

lemma val_eq_of_dvd {q x k : ℕ} (hq : q.Prime) (hx : x ≠ 0) (h1 : q ^ k ∣ x)
    (h2 : ¬ q ^ (k + 1) ∣ x) : padicValNat q x = k := by
  have : Fact q.Prime := ⟨hq⟩
  have h1' := (padicValNat_dvd_iff_le hx).1 h1
  have h2' : ¬ (k + 1 ≤ padicValNat q x) := fun h =>
    h2 ((padicValNat_dvd_iff_le hx).2 h)
  omega

lemma val_add_eq {q a s k : ℕ} (hq : q.Prime) (ha : a ≠ 0) (hv : padicValNat q a = k)
    (hs : q ^ (k + 1) ∣ s) : padicValNat q (a + s) = k := by
  have : Fact q.Prime := ⟨hq⟩
  have hdvd : q ^ k ∣ a := hv ▸ pow_padicValNat_dvd
  have h1 : q ^ k ∣ a + s := dvd_add hdvd ((pow_dvd_pow q (Nat.le_succ k)).trans hs)
  have h2 : ¬ q ^ (k + 1) ∣ a + s := by
    intro h
    have h3 : q ^ (k + 1) ∣ a := (Nat.dvd_add_left hs).1 h
    have := (padicValNat_dvd_iff_le ha).1 h3
    omega
  exact val_eq_of_dvd hq (by omega) h1 h2

lemma core_dvd {z : ℕ} : 2 ^ padicValNat 2 z * 3 ^ padicValNat 3 z ∣ z := by
  have h2 : 2 ^ padicValNat 2 z ∣ z := pow_padicValNat_dvd
  have h3 : 3 ^ padicValNat 3 z ∣ z := pow_padicValNat_dvd
  exact Nat.Coprime.mul_dvd_of_dvd_of_dvd
    (Nat.Coprime.pow _ _ (by norm_num)) h2 h3

lemma core_mul_out (z : ℕ) :
    (2 ^ padicValNat 2 z * 3 ^ padicValNat 3 z) * out z = z :=
  Nat.mul_div_cancel' core_dvd

lemma out_pos {z : ℕ} (hz : 0 < z) : 0 < out z := by
  unfold out
  exact Nat.div_pos (Nat.le_of_dvd hz core_dvd) (by positivity)

lemma out_mul {a b : ℕ} (ha : 0 < a) (hb : 0 < b) : out (a * b) = out a * out b := by
  have hv2 : padicValNat 2 (a * b) = padicValNat 2 a + padicValNat 2 b :=
    padicValNat.mul ha.ne' hb.ne'
  have hv3 : padicValNat 3 (a * b) = padicValNat 3 a + padicValNat 3 b :=
    padicValNat.mul ha.ne' hb.ne'
  have h1 := core_mul_out a
  have h2 := core_mul_out b
  show a * b / (2 ^ padicValNat 2 (a * b) * 3 ^ padicValNat 3 (a * b)) = _
  rw [hv2, hv3]
  apply Nat.div_eq_of_eq_mul_left (by positivity)
  calc a * b = ((2 ^ padicValNat 2 a * 3 ^ padicValNat 3 a) * out a) *
        ((2 ^ padicValNat 2 b * 3 ^ padicValNat 3 b) * out b) := by rw [h1, h2]
    _ = _ := by ring

lemma out_two_pow (a : ℕ) : out (2 ^ a) = 1 := by
  unfold out
  have h3 : padicValNat 3 (2 ^ a) = 0 :=
    padicValNat.eq_zero_of_not_dvd (fun h => by
      have := (Nat.Prime.dvd_of_dvd_pow Nat.prime_three h)
      omega)
  rw [padicValNat.prime_pow, h3]
  simp

lemma out_three_pow (a : ℕ) : out (3 ^ a) = 1 := by
  unfold out
  have h2 : padicValNat 2 (3 ^ a) = 0 :=
    padicValNat.eq_zero_of_not_dvd (fun h => by
      have := (Nat.Prime.dvd_of_dvd_pow Nat.prime_two h)
      omega)
  rw [padicValNat.prime_pow, h2]
  simp

lemma out_coprime {C : ℕ} (_hC0 : 0 < C) (hC : Nat.Coprime C 6) : out C = C := by
  have h2 : ¬ 2 ∣ C := fun h => by
    have := Nat.dvd_gcd h (by norm_num : 2 ∣ 6)
    rw [hC.gcd_eq_one] at this
    omega
  have h3 : ¬ 3 ∣ C := fun h => by
    have := Nat.dvd_gcd h (by norm_num : 3 ∣ 6)
    rw [hC.gcd_eq_one] at this
    omega
  unfold out
  rw [padicValNat.eq_zero_of_not_dvd h2, padicValNat.eq_zero_of_not_dvd h3]
  simp

lemma out_three_mul {C : ℕ} (a : ℕ) (hC0 : 0 < C) (hC : Nat.Coprime C 6) :
    out (3 ^ a * C) = C := by
  rw [out_mul (by positivity) hC0, out_three_pow, out_coprime hC0 hC, one_mul]

lemma out_term {C : ℕ} (a c : ℕ) (hC0 : 0 < C) (hC : Nat.Coprime C 6) :
    out (2 ^ a * 3 ^ c * C) = C := by
  rw [out_mul (by positivity) hC0, out_mul (by positivity) (by positivity),
    out_two_pow, out_three_pow, out_coprime hC0 hC]
  simp

end Collatz.L3597

namespace Collatz.L3597

open Finset

lemma take_succ_sum_le (a : ℕ) : ∀ (l : List ℕ) (k : ℕ), (∀ x ∈ l, x ≤ a) →
    (l.take (k + 1)).sum ≤ a + (l.take k).sum
  | [], k, _ => by simp
  | x :: l, 0, h => by simpa using h x (by simp)
  | x :: l, k + 1, h => by
    simp only [List.take_succ_cons, List.sum_cons]
    have := take_succ_sum_le a l k (fun y hy => h y (by simp [hy]))
    omega

lemma sorted_take_sum : ∀ (l : List ℕ), l.Pairwise (· ≥ ·) → ∀ (M : Multiset ℕ) (k : ℕ),
    M ≤ (l : Multiset ℕ) → Multiset.card M ≤ k → M.sum ≤ (l.take k).sum
  | [], _, M, k, hM, _ => by
    have : M = 0 := by simpa using hM
    simp [this]
  | a :: l, hl, M, k, hM, hk => by
    rw [List.pairwise_cons] at hl
    by_cases ha : a ∈ M
    · obtain ⟨M', rfl⟩ := Multiset.exists_cons_of_mem ha
      have hM' : M' ≤ (l : Multiset ℕ) := by
        have h2 : a ::ₘ M' ≤ a ::ₘ (l : Multiset ℕ) := by simpa using hM
        exact (Multiset.cons_le_cons_iff a).1 h2
      cases k with
      | zero => simp at hk
      | succ k =>
        have := sorted_take_sum l hl.2 M' k hM' (by simpa using hk)
        simp only [List.take_succ_cons, List.sum_cons, Multiset.sum_cons]
        omega
    · have hM' : M ≤ (l : Multiset ℕ) := (Multiset.le_cons_of_notMem ha).1 (by simpa using hM)
      have h1 := sorted_take_sum l hl.2 M k hM' hk
      cases k with
      | zero => simpa using h1
      | succ k =>
        have h3 := take_succ_sum_le a l k (fun x hx => hl.1 x hx)
        simp only [List.take_succ_cons, List.sum_cons]
        omega

lemma sum_le_D {R : ℕ} (X : Data R) (T : Finset ℕ) (hT : T ⊆ Ico 1 X.m) (k : ℕ)
    (hk : T.card ≤ k) : ∑ i ∈ T, (X.b (i + 1) - X.b i) ≤ X.D k := by
  unfold Data.D
  set s : Multiset ℕ := Multiset.map (fun i => X.b (i + 1) - X.b i) (Ico 1 X.m).val with hs
  have hpw : (s.sort (· ≥ ·)).Pairwise (· ≥ ·) := Multiset.pairwise_sort s _
  have hM : Multiset.map (fun i => X.b (i + 1) - X.b i) T.val ≤ ((s.sort (· ≥ ·)) : Multiset ℕ) := by
    rw [Multiset.sort_eq]
    exact Multiset.map_le_map (Finset.val_le_iff.2 hT)
  have := sorted_take_sum _ hpw _ k hM (by simpa using hk)
  exact this

end Collatz.L3597

namespace Collatz.L3597

open Finset

/-- A sum with a unique term of least `q`-adic valuation has that valuation. -/
lemma val_sum_eq {q : ℕ} (hq : q.Prime) (f v : ℕ → ℕ) (S : Finset ℕ) (k : ℕ) (hk : k ∈ S)
    (hf : ∀ i ∈ S, f i ≠ 0) (hv : ∀ i ∈ S, padicValNat q (f i) = v i)
    (hlt : ∀ i ∈ S, i ≠ k → v k < v i) : padicValNat q (∑ i ∈ S, f i) = v k := by
  have : Fact q.Prime := ⟨hq⟩
  rw [← Finset.add_sum_erase S f hk]
  apply val_add_eq hq (hf k hk) (hv k hk)
  apply Finset.dvd_sum
  intro i hi
  have hi' := Finset.mem_erase.1 hi
  have h1 : q ^ (v k + 1) ∣ q ^ (v i) := pow_dvd_pow q (hlt i hi'.2 hi'.1)
  have h2 : q ^ (v i) ∣ f i := by
    have := (pow_padicValNat_dvd (p := q) (n := f i))
    rwa [hv i hi'.2] at this
  exact h1.trans h2

variable {R : ℕ} (X : Data R)

/-- The clock `b_i`, with `b_0 = 0`. -/
def bb (i : ℕ) : ℕ := if i = 0 then 0 else X.b i

lemma term_eq (i : ℕ) : X.term i = 2 ^ bb X i * 3 ^ X.p i * X.C i := by
  unfold Data.term termOf bb
  split_ifs with h
  · subst h; simp
  · rfl

lemma term_pos {i : ℕ} (hi : i ≤ X.m) : 0 < X.term i := by
  rw [term_eq]
  have := (X.hC i hi).1
  positivity

lemma bb_mono {i i' : ℕ} (h : i ≤ i') (h' : i' ≤ X.m) : bb X i ≤ bb X i' := by
  unfold bb
  by_cases h0 : i = 0
  · simp [h0]
  · have h0' : i' ≠ 0 := by omega
    simp only [h0, h0', ite_false]
    rcases Nat.eq_or_lt_of_le h with rfl | hlt
    · exact le_rfl
    · exact (X.hb i i' (by omega) hlt h').le

lemma bb_lt {i i' : ℕ} (h1 : 1 ≤ i) (h : i < i') (h' : i' ≤ X.m) : bb X i < bb X i' := by
  unfold bb
  simp only [show i ≠ 0 by omega, show i' ≠ 0 by omega, ite_false]
  exact X.hb i i' h1 h h'

lemma bb_pos_eq {i : ℕ} (h : 1 ≤ i) : bb X i = X.b i := by
  unfold bb
  simp [show i ≠ 0 by omega]

lemma v2_term {i : ℕ} (hi : i ≤ X.m) : padicValNat 2 (X.term i) = bb X i := by
  have hC := X.hC i hi
  have h2 : ¬ 2 ∣ X.C i := fun h => by
    have := Nat.dvd_gcd h (by norm_num : 2 ∣ 6)
    rw [hC.2.gcd_eq_one] at this
    omega
  rw [term_eq, padicValNat.mul (by have := hC.1; positivity) hC.1.ne',
    padicValNat.mul (by positivity) (by positivity), padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd h2]
  have : padicValNat 2 (3 ^ X.p i) = 0 :=
    padicValNat.eq_zero_of_not_dvd (fun h => by
      have := (Nat.Prime.dvd_of_dvd_pow Nat.prime_two h)
      omega)
  rw [this]
  simp

lemma v3_term {i : ℕ} (hi : i ≤ X.m) : padicValNat 3 (X.term i) = X.p i := by
  have hC := X.hC i hi
  have h3 : ¬ 3 ∣ X.C i := fun h => by
    have := Nat.dvd_gcd h (by norm_num : 3 ∣ 6)
    rw [hC.2.gcd_eq_one] at this
    omega
  rw [term_eq, padicValNat.mul (by have := hC.1; positivity) hC.1.ne',
    padicValNat.mul (by positivity) (by positivity), padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd h3]
  have : padicValNat 3 (2 ^ bb X i) = 0 :=
    padicValNat.eq_zero_of_not_dvd (fun h => by
      have := (Nat.Prime.dvd_of_dvd_pow Nat.prime_three h)
      omega)
  rw [this]
  simp

/-- The group of the index `i` (junk beyond `m`). -/
def grp (i : ℕ) : Fin R := if h : i < X.m + 1 then X.f ⟨i, h⟩ else X.f 0

/-- The index set of group `r`. -/
def S (r : Fin R) : Finset ℕ := (range (X.m + 1)).filter (fun i => grp X i = r)

lemma mem_S {r : Fin R} {i : ℕ} : i ∈ S X r ↔ i ≤ X.m ∧ grp X i = r := by
  unfold S
  simp

lemma grp_zero : grp X 0 = X.f 0 := by
  unfold grp
  simp

lemma grp_fin (i : Fin (X.m + 1)) : grp X i.val = X.f i := by
  unfold grp
  simp [i.2]

lemma S_ne (r : Fin R) : (S X r).Nonempty := by
  obtain ⟨i, hi⟩ := X.hf r
  exact ⟨i.val, (mem_S X).2 ⟨Nat.lt_succ_iff.1 i.2, by rw [grp_fin]; exact hi⟩⟩

lemma G_eq (r : Fin R) : X.G r = ∑ i ∈ S X r, X.term i := by
  unfold Data.G S
  rw [Finset.sum_filter, Finset.sum_filter]
  rw [← Fin.sum_univ_eq_sum_range (fun i => if grp X i = r then X.term i else 0) (X.m + 1)]
  apply Finset.sum_congr rfl
  intro i _
  rw [grp_fin]

lemma Z_eq : X.Z = ∑ r, X.G r := by
  unfold Data.Z Data.G
  rw [Finset.sum_fiberwise]
  exact (Fin.sum_univ_eq_sum_range (fun i => X.term i) (X.m + 1)).symm

lemma G_pos (r : Fin R) : 0 < X.G r := by
  rw [G_eq]
  obtain ⟨i, hi⟩ := S_ne X r
  exact Finset.sum_pos (fun i hi => term_pos X ((mem_S X).1 hi).1) ⟨i, hi⟩

lemma G_le_Z (r : Fin R) : X.G r ≤ X.Z := by
  rw [Z_eq]
  exact Finset.single_le_sum (f := X.G) (fun _ _ => Nat.zero_le _) (Finset.mem_univ r)

lemma v3_G (r : Fin R) : padicValNat 3 (X.G r) = X.p ((S X r).max' (S_ne X r)) := by
  rw [G_eq]
  apply val_sum_eq Nat.prime_three (X.term) X.p (S X r) _ ((S X r).max'_mem _)
  · intro i hi
    exact (term_pos X ((mem_S X).1 hi).1).ne'
  · intro i hi
    exact v3_term X ((mem_S X).1 hi).1
  · intro i hi hne
    have hle := (S X r).le_max' i hi
    exact X.hp i _ (lt_of_le_of_ne hle hne) (((mem_S X).1 ((S X r).max'_mem _)).1)

end Collatz.L3597

namespace Collatz.L3597

open Finset

variable {R : ℕ} (X : Data R)

/-- `j` is the first toll index omitted from the source group. -/
structure Omit (j : ℕ) : Prop where
  h1 : 1 ≤ j
  hm : j ≤ X.m
  hne : grp X j ≠ X.f 0
  hlt : ∀ i, i < j → grp X i = X.f 0

lemma exists_omit (hR : 2 ≤ R) : ∃ j, Omit X j := by
  classical
  have : Nontrivial (Fin R) := Fin.nontrivial_iff_two_le.2 hR
  obtain ⟨r, hr⟩ := exists_ne (X.f 0)
  obtain ⟨i, hi⟩ := X.hf r
  have hex : ∃ j, j ≤ X.m ∧ grp X j ≠ X.f 0 :=
    ⟨i.val, Nat.lt_succ_iff.1 i.2, by rw [grp_fin, hi]; exact hr⟩
  refine ⟨Nat.find hex, ?_, (Nat.find_spec hex).1, (Nat.find_spec hex).2, ?_⟩
  · by_contra h
    have h0 : Nat.find hex = 0 := by omega
    have := (Nat.find_spec hex).2
    rw [h0, grp_zero] at this
    exact this rfl
  · intro i hi
    by_contra h
    exact Nat.find_min hex hi ⟨by have := (Nat.find_spec hex).1; omega, h⟩

variable {X}

lemma Omit.range_sub {j : ℕ} (hO : Omit X j) : range j ⊆ S X (X.f 0) := by
  intro i hi
  have hij := mem_range.1 hi
  exact (mem_S X).2 ⟨by have := hO.hm; omega, hO.hlt i hij⟩

lemma Omit.toll_ge {j : ℕ} (hO : Omit X j) {r : Fin R} (hr : r ≠ X.f 0) {i : ℕ}
    (hi : i ∈ S X r) : j ≤ i := by
  by_contra h
  have := hO.hlt i (by omega)
  exact hr (((mem_S X).1 hi).2.symm.trans this)

lemma Omit.src_gt {j : ℕ} (hO : Omit X j) {i : ℕ} (hi : i ∈ S X (X.f 0)) (hij : ¬ i < j) :
    j < i := by
  rcases Nat.eq_or_lt_of_le (not_lt.1 hij) with h | h
  · subst h
    exact absurd ((mem_S X).1 hi).2 hO.hne
  · exact h

lemma Omit.v2_src {j : ℕ} (hO : Omit X j) : padicValNat 2 (X.G (X.f 0)) = X.b j := by
  rw [G_eq, ← Finset.sum_sdiff hO.range_sub, add_comm]
  have hjm := hO.hm
  have hpos : ∀ i ∈ range j, X.term i ≠ 0 := fun i hi =>
    (term_pos X (by have := mem_range.1 hi; omega)).ne'
  have hne : ∑ i ∈ range j, X.term i ≠ 0 :=
    (Finset.sum_pos (fun i hi => Nat.pos_of_ne_zero (hpos i hi))
      ⟨0, mem_range.2 (by have := hO.h1; omega)⟩).ne'
  apply val_add_eq Nat.prime_two hne (X.hv2 j hO.h1 hO.hm)
  apply Finset.dvd_sum
  intro i hi
  rw [Finset.mem_sdiff, mem_range] at hi
  have hgt := hO.src_gt ((mem_S X).2 ⟨((mem_S X).1 hi.1).1, ((mem_S X).1 hi.1).2⟩) hi.2
  have him := ((mem_S X).1 hi.1).1
  have hlt := bb_lt X hO.h1 hgt him
  rw [bb_pos_eq X hO.h1, bb_pos_eq X (by omega)] at hlt
  have h2 : 2 ^ (X.b j + 1) ∣ 2 ^ (bb X i) := by
    rw [bb_pos_eq X (by omega)]
    exact pow_dvd_pow 2 hlt
  exact h2.trans ⟨3 ^ X.p i * X.C i, by rw [term_eq]; ring⟩

variable (X)

/-- The least index of a group, or `j` for the source group. -/
def lo (j : ℕ) (r : Fin R) : ℕ :=
  if r = X.f 0 then j else (S X r).min' (S_ne X r)

/-- The greatest index of a group. -/
def hi (r : Fin R) : ℕ := (S X r).max' (S_ne X r)

/-- The clock width `bb (hi r) - bb (lo r)` of a group. -/
def w (j : ℕ) (r : Fin R) : ℕ := bb X (hi X r) - bb X (lo X j r)

lemma hi_mem (r : Fin R) : hi X r ∈ S X r := (S X r).max'_mem _

lemma hi_le (r : Fin R) : hi X r ≤ X.m := ((mem_S X).1 (hi_mem X r)).1

lemma le_hi {r : Fin R} {i : ℕ} (hi' : i ∈ S X r) : i ≤ hi X r := (S X r).le_max' i hi'

lemma min_mem (r : Fin R) : (S X r).min' (S_ne X r) ∈ S X r := (S X r).min'_mem _

variable {X}

lemma Omit.lo_ge {j : ℕ} (hO : Omit X j) (r : Fin R) : j ≤ lo X j r := by
  unfold lo
  split_ifs with h
  · exact le_rfl
  · exact hO.toll_ge h (min_mem X r)

lemma Omit.lo_le {j : ℕ} (hO : Omit X j) (r : Fin R) : lo X j r ≤ X.m := by
  unfold lo
  split_ifs with h
  · exact hO.hm
  · exact ((mem_S X).1 (min_mem X r)).1

lemma Omit.v2_G {j : ℕ} (hO : Omit X j) (r : Fin R) :
    padicValNat 2 (X.G r) = bb X (lo X j r) := by
  by_cases h : r = X.f 0
  · subst h
    have e : lo X j (X.f 0) = j := by simp [lo]
    rw [e, hO.v2_src, bb_pos_eq X hO.h1]
  · have e : lo X j r = (S X r).min' (S_ne X r) := by simp [lo, h]
    rw [e, G_eq]
    have hmin := min_mem X r
    apply val_sum_eq Nat.prime_two (X.term) (bb X) (S X r) _ hmin
    · intro i hi
      exact (term_pos X ((mem_S X).1 hi).1).ne'
    · intro i hi
      exact v2_term X ((mem_S X).1 hi).1
    · intro i hi hne
      have hle := (S X r).min'_le i hi
      have h1 := hO.toll_ge h hmin
      exact bb_lt X (by have := hO.h1; omega) (lt_of_le_of_ne hle (Ne.symm hne))
        ((mem_S X).1 hi).1

lemma Omit.out_ge {j : ℕ} (hO : Omit X j) (r : Fin R) : 2 ^ w X j r ≤ out (X.G r) := by
  have hGpos := G_pos X r
  have hd : 2 ^ bb X (lo X j r) * 3 ^ X.p (hi X r) ∣ X.G r := by
    have := core_dvd (z := X.G r)
    rwa [hO.v2_G r, v3_G] at this
  have hout : out (X.G r) = X.G r / (2 ^ bb X (lo X j r) * 3 ^ X.p (hi X r)) := by
    unfold out
    rw [hO.v2_G r, v3_G]
    rfl
  rw [hout, Nat.le_div_iff_mul_le (by positivity)]
  by_cases hc : bb X (lo X j r) ≤ bb X (hi X r)
  · have hw : w X j r + bb X (lo X j r) = bb X (hi X r) := by unfold w; omega
    have h1 : 2 ^ w X j r * (2 ^ bb X (lo X j r) * 3 ^ X.p (hi X r)) =
        2 ^ bb X (hi X r) * 3 ^ X.p (hi X r) := by
      rw [← hw, pow_add]; ring
    rw [h1]
    have h2 : 2 ^ bb X (hi X r) * 3 ^ X.p (hi X r) ≤ X.term (hi X r) := by
      rw [term_eq]
      exact Nat.le_mul_of_pos_right _ (X.hC _ (hi_le X r)).1
    have h3 : X.term (hi X r) ≤ X.G r := by
      rw [G_eq]
      exact Finset.single_le_sum (f := X.term) (fun _ _ => Nat.zero_le _) (hi_mem X r)
    omega
  · have hw : w X j r = 0 := by unfold w; omega
    rw [hw, pow_zero, one_mul]
    exact Nat.le_of_dvd hGpos hd

end Collatz.L3597

namespace Collatz.L3597

open Finset

variable {R : ℕ} (X : Data R)

lemma tele_b {a c : ℕ} (ha : 1 ≤ a) (hac : a ≤ c) (hc : c ≤ X.m) :
    ∑ i ∈ Ico a c, (X.b (i + 1) - X.b i) = X.b c - X.b a := by
  induction c, hac using Nat.le_induction with
  | base => simp
  | succ c hac ih =>
    rw [Finset.sum_Ico_succ_top hac, ih (by omega)]
    have h1 : X.b a ≤ X.b c := by
      have := bb_mono X hac (by omega)
      rwa [bb_pos_eq X ha, bb_pos_eq X (by omega)] at this
    have h2 : X.b c < X.b (c + 1) := X.hb c (c + 1) (by omega) (by omega) hc
    omega

variable {X}

lemma Omit.w_eq_sum {j : ℕ} (hO : Omit X j) (r : Fin R) :
    w X j r = ∑ i ∈ Ico (lo X j r) (hi X r), (X.b (i + 1) - X.b i) := by
  have hlo1 : 1 ≤ lo X j r := le_trans hO.h1 (hO.lo_ge r)
  by_cases hle : lo X j r ≤ hi X r
  · rw [tele_b X hlo1 hle (hi_le X r)]
    unfold w
    rw [bb_pos_eq X hlo1, bb_pos_eq X (by omega)]
  · rw [Finset.Ico_eq_empty_of_le (by omega)]
    have := bb_mono X (show hi X r ≤ lo X j r by omega) (hO.lo_le r)
    unfold w
    simp only [sum_empty]
    omega

variable (X)

/-- The mesh gaps not covered by the interval of any group. -/
def uncov (j : ℕ) : Finset ℕ :=
  (Ico j X.m).filter (fun i => ∀ r : Fin R, ¬ (lo X j r ≤ i ∧ i < hi X r))

variable {X}

lemma Omit.uncov_facts {j : ℕ} (hO : Omit X j) {i : ℕ} (hu : i ∈ uncov X j) :
    j ≤ i ∧ i < X.m ∧ grp X (i + 1) ≠ X.f 0 ∧ grp X (i + 1) ≠ grp X j := by
  unfold uncov at hu
  rw [Finset.mem_filter, Finset.mem_Ico] at hu
  obtain ⟨⟨h1, h2⟩, hU⟩ := hu
  have hmem : i + 1 ∈ S X (grp X (i + 1)) := (mem_S X).2 ⟨by omega, rfl⟩
  have hhi := le_hi X hmem
  refine ⟨h1, h2, ?_, ?_⟩
  · intro h
    rw [h] at hmem hhi
    refine hU (X.f 0) ⟨?_, by omega⟩
    simp [lo]
    exact h1
  · intro h
    have hne : grp X (i + 1) ≠ X.f 0 := by
      intro h'
      rw [h'] at hmem hhi
      refine hU (X.f 0) ⟨?_, by omega⟩
      simp [lo]
      exact h1
    have hj : j ∈ S X (grp X (i + 1)) := (mem_S X).2 ⟨hO.hm, h.symm⟩
    refine hU (grp X (i + 1)) ⟨?_, by omega⟩
    simp only [lo, hne, ↓reduceIte]
    exact le_trans ((S X _).min'_le j hj) h1

lemma Omit.card_uncov {j : ℕ} (hO : Omit X j) (hR : 2 ≤ R) : (uncov X j).card ≤ R - 2 := by
  have hcard : (((univ : Finset (Fin R)).erase (X.f 0)).erase (grp X j)).card = R - 2 := by
    rw [Finset.card_erase_of_mem (by simp [hO.hne]), Finset.card_erase_of_mem (by simp),
      Finset.card_univ, Fintype.card_fin]
    omega
  rw [← hcard]
  apply Finset.card_le_card_of_injOn (fun i => grp X (i + 1))
  · intro i hu
    have := hO.uncov_facts hu
    simp [this.2.2.1, this.2.2.2]
  · have aux : ∀ i i', i ∈ uncov X j → i' ∈ uncov X j → i < i' →
        grp X (i + 1) = grp X (i' + 1) → False := by
      intro i i' hu hu' hlt heq
      have hf := hO.uncov_facts hu
      have hf' := hO.uncov_facts hu'
      unfold uncov at hu'
      rw [Finset.mem_filter] at hu'
      have hm1 : i + 1 ∈ S X (grp X (i + 1)) := (mem_S X).2 ⟨by omega, rfl⟩
      have hm2 : i' + 1 ∈ S X (grp X (i + 1)) := (mem_S X).2 ⟨by omega, heq.symm⟩
      refine hu'.2 (grp X (i + 1)) ⟨?_, ?_⟩
      · simp only [lo, hf.2.2.1, ↓reduceIte]
        exact le_trans ((S X _).min'_le _ hm1) (by omega)
      · have := le_hi X hm2
        unfold hi at *
        omega
    intro i hu i' hu' h
    simp only at h
    rcases lt_trichotomy i i' with hlt | heq | hgt
    · exact (aux i i' hu hu' hlt h).elim
    · exact heq
    · exact (aux i' i hu' hu hgt h.symm).elim

lemma Omit.span_bound {j : ℕ} (hO : Omit X j) (hR : 2 ≤ R) :
    X.b X.m - X.b j ≤ X.D (R - 2) + ∑ r, w X j r := by
  have hsum := tele_b X hO.h1 hO.hm le_rfl
  rw [← hsum, ← Finset.sum_filter_add_sum_filter_not (Ico j X.m)
    (fun i => ∀ r : Fin R, ¬ (lo X j r ≤ i ∧ i < hi X r))]
  have h1 : ∑ i ∈ (Ico j X.m).filter (fun i => ∀ r : Fin R, ¬ (lo X j r ≤ i ∧ i < hi X r)),
      (X.b (i + 1) - X.b i) ≤ X.D (R - 2) := by
    apply sum_le_D X _ _ _ (hO.card_uncov hR)
    intro i hv
    have := (Finset.mem_filter.1 hv)
    rw [Finset.mem_Ico] at this ⊢
    have := this.1
    have := hO.h1
    omega
  have h2 : ∑ i ∈ (Ico j X.m).filter (fun i => ¬ ∀ r : Fin R, ¬ (lo X j r ≤ i ∧ i < hi X r)),
      (X.b (i + 1) - X.b i) ≤ ∑ r, w X j r := by
    calc _ ≤ ∑ i ∈ (Ico j X.m).filter (fun i => ¬ ∀ r : Fin R, ¬ (lo X j r ≤ i ∧ i < hi X r)),
          ∑ r, (if i ∈ Ico (lo X j r) (hi X r) then (X.b (i + 1) - X.b i) else 0) := by
          apply Finset.sum_le_sum
          intro i hv
          have := (Finset.mem_filter.1 hv).2
          simp only [not_forall, not_not] at this
          obtain ⟨r, hr1, hr2⟩ := this
          have := Finset.single_le_sum (f := fun r => if i ∈ Ico (lo X j r) (hi X r)
            then (X.b (i + 1) - X.b i) else 0) (fun _ _ => Nat.zero_le _) (Finset.mem_univ r)
          simpa [Finset.mem_Ico, hr1, hr2] using this
      _ ≤ ∑ i ∈ Ico j X.m, ∑ r, (if i ∈ Ico (lo X j r) (hi X r) then (X.b (i + 1) - X.b i) else 0) :=
          Finset.sum_le_sum_of_subset (Finset.filter_subset _ _)
      _ = ∑ r, ∑ i ∈ Ico j X.m, (if i ∈ Ico (lo X j r) (hi X r) then (X.b (i + 1) - X.b i) else 0) :=
          Finset.sum_comm
      _ = ∑ r, w X j r := by
          apply Finset.sum_congr rfl
          intro r _
          rw [Finset.sum_ite_mem, hO.w_eq_sum r]
          congr 1
          apply Finset.inter_eq_right.2
          intro i hv
          rw [Finset.mem_Ico] at hv ⊢
          have := hO.lo_ge r
          have := hi_le X r
          omega
  omega

end Collatz.L3597

namespace Collatz.L3597

open Finset

variable {R : ℕ} (X : Data R)

lemma p_anti {i i' : ℕ} (h : i ≤ i') (h' : i' ≤ X.m) : X.p i' ≤ X.p i := by
  rcases Nat.eq_or_lt_of_le h with rfl | hlt
  · exact le_rfl
  · exact (X.hp i i' hlt h').le

lemma g_dvd_G (r : Fin R) : X.g ∣ X.G r := Finset.gcd_dvd (Finset.mem_univ r)

lemma g_pos : 0 < X.g := by
  apply Nat.pos_of_ne_zero
  intro h
  have := g_dvd_G X (X.f 0)
  rw [h] at this
  exact (G_pos X (X.f 0)).ne' (Nat.eq_zero_of_zero_dvd this)

lemma g_dvd_Z : X.g ∣ X.Z := by
  rw [Z_eq]
  exact Finset.dvd_sum (fun r _ => g_dvd_G X r)

lemma Z_pos : 0 < X.Z := by
  rw [Z_eq]
  exact Finset.sum_pos (fun r _ => G_pos X r) ⟨X.f 0, Finset.mem_univ _⟩

lemma v3_Z : padicValNat 3 X.Z = X.p X.m := by
  unfold Data.Z
  apply val_sum_eq Nat.prime_three (X.term) X.p (range (X.m + 1)) X.m (by simp)
  · intro i hi
    exact (term_pos X (by have := mem_range.1 hi; omega)).ne'
  · intro i hi
    exact v3_term X (by have := mem_range.1 hi; omega)
  · intro i hi hne
    exact X.hp i X.m (by have := mem_range.1 hi; omega) le_rfl

lemma v2_Z : padicValNat 2 X.Z = X.N := X.hZ

lemma Z_eq_core : X.Z = 2 ^ X.N * 3 ^ X.p X.m * out X.Z := by
  have := core_mul_out X.Z
  rw [v2_Z, v3_Z] at this
  exact this.symm

variable {X}

lemma Omit.lo_grp_j {j : ℕ} (hO : Omit X j) : lo X j (grp X j) = j := by
  have e : lo X j (grp X j) = (S X (grp X j)).min' (S_ne X _) := by simp [lo, hO.hne]
  rw [e]
  apply le_antisymm
  · exact (S X _).min'_le j ((mem_S X).2 ⟨hO.hm, rfl⟩)
  · exact hO.toll_ge hO.hne (min_mem X _)

lemma Omit.v2_g {j : ℕ} (hO : Omit X j) : padicValNat 2 X.g = X.b j := by
  apply val_eq_of_dvd Nat.prime_two (g_pos X).ne'
  · unfold Data.g
    rw [Finset.dvd_gcd_iff]
    intro r _
    have h1 : 2 ^ padicValNat 2 (X.G r) ∣ X.G r := pow_padicValNat_dvd
    rw [hO.v2_G r] at h1
    refine (pow_dvd_pow 2 ?_).trans h1
    have := bb_mono X (hO.lo_ge r) (hO.lo_le r)
    rwa [bb_pos_eq X hO.h1] at this
  · intro h
    have h2 : 2 ^ (X.b j + 1) ∣ X.G (grp X j) := h.trans (g_dvd_G X _)
    have := (padicValNat_dvd_iff_le (G_pos X _).ne').1 h2
    rw [hO.v2_G, hO.lo_grp_j, bb_pos_eq X hO.h1] at this
    omega

lemma hi_grp_m : hi X (grp X X.m) = X.m := by
  apply le_antisymm (hi_le X _)
  exact le_hi X ((mem_S X).2 ⟨le_rfl, rfl⟩)

lemma v3_g : padicValNat 3 X.g = X.p X.m := by
  apply val_eq_of_dvd Nat.prime_three (g_pos X).ne'
  · unfold Data.g
    rw [Finset.dvd_gcd_iff]
    intro r _
    have h1 : 3 ^ padicValNat 3 (X.G r) ∣ X.G r := pow_padicValNat_dvd
    rw [v3_G] at h1
    exact (pow_dvd_pow 3 (p_anti X (hi_le X r) le_rfl)).trans h1
  · intro h
    have h2 : 3 ^ (X.p X.m + 1) ∣ X.G (grp X X.m) := h.trans (g_dvd_G X _)
    have := (padicValNat_dvd_iff_le (G_pos X _).ne').1 h2
    rw [v3_G] at this
    have e : (S X (grp X X.m)).max' (S_ne X _) = X.m := hi_grp_m
    rw [e] at this
    omega

end Collatz.L3597

namespace Collatz.L3597

open Finset

variable {R : ℕ} (X : Data R)

lemma out_div {a g : ℕ} (ha : 0 < a) (hg : 0 < g) (hd : g ∣ a) :
    out a = out g * out (a / g) := by
  obtain ⟨c, hc⟩ := hd
  have hc0 : 0 < c := by
    rcases Nat.eq_zero_or_pos c with h | h
    · rw [h] at hc; omega
    · exact h
  have : a / g = c := by rw [hc]; exact Nat.mul_div_cancel_left c hg
  rw [this, hc]
  exact out_mul hg hc0

lemma div_pos' {a g : ℕ} (ha : 0 < a) (hg : 0 < g) (hd : g ∣ a) : 0 < a / g :=
  Nat.div_pos (Nat.le_of_dvd ha hd) hg

lemma H_pos : 0 < X.H := div_pos' (Z_pos X) (g_pos X) (g_dvd_Z X)

lemma gstar_pos : 0 < X.gstar := out_pos (g_pos X)

lemma G_div_pos (r : Fin R) : 0 < X.G r / X.g := div_pos' (G_pos X r) (g_pos X) (g_dvd_G X r)

lemma W_pos : 0 < X.W :=
  Nat.mul_pos (out_pos (H_pos X))
    (Finset.prod_pos (fun r _ => out_pos (G_div_pos X r)))

lemma P_pos : 0 < ∏ r, out (X.G r) :=
  Finset.prod_pos (fun r _ => out_pos (G_pos X r))

lemma out_G_eq (r : Fin R) : out (X.G r) = X.gstar * out (X.G r / X.g) :=
  out_div (G_pos X r) (g_pos X) (g_dvd_G X r)

lemma out_Z_eq : out X.Z = X.gstar * out (X.Z / X.g) :=
  out_div (Z_pos X) (g_pos X) (g_dvd_Z X)

lemma prod_out_G : ∏ r, out (X.G r) = X.gstar ^ R * ∏ r, out (X.G r / X.g) := by
  rw [Finset.prod_congr rfl (fun r _ => out_G_eq X r), Finset.prod_mul_distrib,
    Finset.prod_const, Finset.card_univ, Fintype.card_fin]

variable {X}

lemma Omit.g_eq {j : ℕ} (hO : Omit X j) : X.g = 2 ^ X.b j * 3 ^ X.p X.m * X.gstar := by
  have := core_mul_out X.g
  rw [hO.v2_g, v3_g] at this
  exact this.symm

lemma Omit.H_core {j : ℕ} (hO : Omit X j) :
    X.H * 2 ^ X.b j * X.gstar = 2 ^ X.N * out X.Z := by
  have hHg : X.H * X.g = X.Z := Nat.div_mul_cancel (g_dvd_Z X)
  apply Nat.eq_of_mul_eq_mul_left (show 0 < 3 ^ X.p X.m by positivity)
  calc 3 ^ X.p X.m * (X.H * 2 ^ X.b j * X.gstar)
      = X.H * (2 ^ X.b j * 3 ^ X.p X.m * X.gstar) := by ring
    _ = X.H * X.g := by rw [← hO.g_eq]
    _ = X.Z := hHg
    _ = 2 ^ X.N * 3 ^ X.p X.m * out X.Z := Z_eq_core X
    _ = 3 ^ X.p X.m * (2 ^ X.N * out X.Z) := by ring

lemma Omit.HW_nat {j : ℕ} (hO : Omit X j) :
    X.H * ∏ r, out (X.G r) = 2 ^ (X.N - X.b j) * X.gstar ^ R * X.W := by
  have hbj : X.b j < X.N := lt_of_le_of_lt
    (by
      rcases Nat.eq_or_lt_of_le hO.hm with h | h
      · rw [h]
      · exact (X.hb j X.m hO.h1 h le_rfl).le) X.hbN
  have hpos : 0 < 2 ^ X.b j * X.gstar := Nat.mul_pos (by positivity) (gstar_pos X)
  apply Nat.eq_of_mul_eq_mul_right hpos
  have h2N : 2 ^ X.N = 2 ^ (X.N - X.b j) * 2 ^ X.b j := by
    rw [← pow_add]; congr 1; omega
  have hcore := hO.H_core
  rw [out_Z_eq X, h2N] at hcore
  unfold Data.W
  rw [prod_out_G X]
  calc X.H * (X.gstar ^ R * ∏ r, out (X.G r / X.g)) * (2 ^ X.b j * X.gstar)
      = (X.H * 2 ^ X.b j * X.gstar) * (X.gstar ^ R * ∏ r, out (X.G r / X.g)) := by ring
    _ = (2 ^ (X.N - X.b j) * 2 ^ X.b j * (X.gstar * out (X.Z / X.g))) *
          (X.gstar ^ R * ∏ r, out (X.G r / X.g)) := by rw [hcore]
    _ = _ := by ring

lemma Omit.HW_real {j : ℕ} (hO : Omit X j) :
    (X.H : ℝ) / X.W = (2 : ℝ) ^ (X.N - X.b j) * (X.gstar : ℝ) ^ R /
      ((∏ r, out (X.G r) : ℕ) : ℝ) := by
  have h1 : (0 : ℝ) < X.W := by exact_mod_cast W_pos X
  have h2 : (0 : ℝ) < ((∏ r, out (X.G r) : ℕ) : ℝ) := by exact_mod_cast P_pos X
  rw [div_eq_div_iff h1.ne' h2.ne']
  have := hO.HW_nat
  have h3 : (X.H : ℝ) * ((∏ r, out (X.G r) : ℕ) : ℝ) =
      (2 : ℝ) ^ (X.N - X.b j) * (X.gstar : ℝ) ^ R * X.W := by exact_mod_cast this
  rw [h3]

end Collatz.L3597

namespace Collatz.L3597

open Finset

variable {R : ℕ} (X : Data R)

lemma logb_two_pow_mul_pow (e k c : ℕ) (hc : 0 < c) :
    Real.logb 2 ((2 : ℝ) ^ e * (c : ℝ) ^ k) = e + k * Real.logb 2 c := by
  have hc' : (0 : ℝ) < c := by exact_mod_cast hc
  rw [Real.logb_mul (by positivity) (by positivity), Real.logb_pow, Real.logb_pow,
    Real.logb_self_eq_one (by norm_num)]
  ring

lemma b_le_bm {j : ℕ} (hj1 : 1 ≤ j) (hjm : j ≤ X.m) : X.b j ≤ X.b X.m := by
  rcases Nat.eq_or_lt_of_le hjm with h | h
  · rw [h]
  · exact (X.hb j X.m hj1 h le_rfl).le

variable {X}

lemma Omit.prod_ge {j : ℕ} (hO : Omit X j) (hR : 2 ≤ R) :
    2 ^ (X.b X.m - X.b j) ≤ 2 ^ X.D (R - 2) * ∏ r, out (X.G r) := by
  have h1 : 2 ^ (∑ r, w X j r) ≤ ∏ r, out (X.G r) := by
    rw [← Finset.prod_pow_eq_pow_sum]
    exact Finset.prod_le_prod (fun r _ => hO.out_ge r)
  calc 2 ^ (X.b X.m - X.b j) ≤ 2 ^ (X.D (R - 2) + ∑ r, w X j r) :=
        Nat.pow_le_pow_right (by norm_num) (hO.span_bound hR)
    _ = 2 ^ X.D (R - 2) * 2 ^ (∑ r, w X j r) := pow_add _ _ _
    _ ≤ _ := Nat.mul_le_mul_left _ h1

lemma Omit.HW_le {j : ℕ} (hO : Omit X j) (hR : 2 ≤ R) :
    (X.H : ℝ) / X.W ≤ (2 : ℝ) ^ ((X.N - X.b X.m) + X.D (R - 2)) * (X.gstar : ℝ) ^ R := by
  rw [hO.HW_real]
  have hP : (0 : ℝ) < ((∏ r, out (X.G r) : ℕ) : ℝ) := by exact_mod_cast P_pos X
  rw [div_le_iff₀ hP]
  have hprod : (2 : ℝ) ^ (X.b X.m - X.b j) ≤
      (2 : ℝ) ^ X.D (R - 2) * ((∏ r, out (X.G r) : ℕ) : ℝ) := by exact_mod_cast hO.prod_ge hR
  have hjm := b_le_bm X hO.h1 hO.hm
  have hN := X.hbN
  have e : X.N - X.b j = (X.N - X.b X.m) + (X.b X.m - X.b j) := by omega
  have hg : (0 : ℝ) ≤ (X.gstar : ℝ) ^ R := by positivity
  calc (2 : ℝ) ^ (X.N - X.b j) * (X.gstar : ℝ) ^ R
      = (2 : ℝ) ^ (X.N - X.b X.m) * (2 : ℝ) ^ (X.b X.m - X.b j) * (X.gstar : ℝ) ^ R := by
        rw [e, pow_add]
    _ ≤ (2 : ℝ) ^ (X.N - X.b X.m) *
          ((2 : ℝ) ^ X.D (R - 2) * ((∏ r, out (X.G r) : ℕ) : ℝ)) * (X.gstar : ℝ) ^ R := by
        gcongr
    _ = _ := by rw [pow_add]; ring

theorem Phi_le_general (hR : 2 ≤ R) :
    X.Phi ≤ (X.N : ℝ) - X.b X.m + X.D (R - 2) + R * Real.logb 2 X.gstar := by
  obtain ⟨j, hO⟩ := exists_omit X hR
  have h1 := hO.HW_le hR
  have hW : (0 : ℝ) < X.W := by exact_mod_cast W_pos X
  have hH : (0 : ℝ) < X.H := by exact_mod_cast H_pos X
  have hlog := Real.logb_le_logb_of_le (b := 2) (by norm_num) (div_pos hH hW) h1
  unfold Data.Phi
  have := logb_two_pow_mul_pow ((X.N - X.b X.m) + X.D (R - 2)) R X.gstar (gstar_pos X)
  have hNb : ((X.N - X.b X.m : ℕ) : ℝ) = (X.N : ℝ) - X.b X.m :=
    Nat.cast_sub X.hbN.le
  push_cast at this
  rw [hNb] at this
  linarith

end Collatz.L3597

namespace Collatz.L3597

open Finset

variable {R : ℕ} {X : Data R}

/-- `t_0` is a singleton group. -/
def Single (X : Data R) : Prop := ∀ i : Fin (X.m + 1), i ≠ 0 → X.f i ≠ X.f 0

lemma Single.S_eq (hS : Single X) : S X (X.f 0) = {0} := by
  ext i
  rw [mem_S, Finset.mem_singleton]
  constructor
  · rintro ⟨him, hg⟩
    by_contra h
    have h1 := hS ⟨i, by omega⟩ (fun h' => h (by simpa using congrArg Fin.val h'))
    rw [← grp_fin X ⟨i, by omega⟩] at h1
    exact h1 hg
  · rintro rfl
    exact ⟨Nat.zero_le _, grp_zero X⟩

lemma Single.j_eq {j : ℕ} (hS : Single X) (hO : Omit X j) : j = 1 := by
  by_contra h
  have h1 : 1 < j := by have := hO.h1; omega
  have hm := hO.hm
  have := hO.hlt 1 h1
  have h2 : 1 ∈ S X (X.f 0) := (mem_S X).2 ⟨by omega, this⟩
  rw [hS.S_eq] at h2
  simp at h2

lemma Single.G0_eq (hS : Single X) : X.G (X.f 0) = 3 ^ X.p 0 * X.C 0 := by
  rw [G_eq, hS.S_eq]
  simp [Data.term, termOf]

lemma Single.out_G (hS : Single X) : out (X.G (X.f 0)) = X.C 0 := by
  rw [hS.G0_eq]
  exact out_three_mul _ (X.hC 0 (Nat.zero_le _)).1 (X.hC 0 (Nat.zero_le _)).2

lemma Single.w_eq {j : ℕ} (hS : Single X) : w X j (X.f 0) = 0 := by
  have : hi X (X.f 0) = 0 := by
    unfold hi
    simp only [hS.S_eq]
    simp
  unfold w
  rw [this]
  simp [bb]

lemma Single.gstar_le (hS : Single X) : X.gstar ≤ X.C 0 := by
  have h := out_G_eq X (X.f 0)
  rw [hS.out_G] at h
  exact Nat.le_of_dvd (X.hC 0 (Nat.zero_le _)).1 ⟨_, h⟩

lemma Single.prod_ge {j : ℕ} (hS : Single X) (hO : Omit X j) (hR : 2 ≤ R) :
    X.C 0 * 2 ^ X.b X.m ≤ 2 ^ X.D (R - 2) * ∏ r, out (X.G r) := by
  have hj := hS.j_eq hO
  have hb0 : X.b j = 0 := by rw [hj]; exact X.hb1
  have h1 : 2 ^ (∑ r ∈ (univ : Finset (Fin R)).erase (X.f 0), w X j r) ≤
      ∏ r ∈ (univ : Finset (Fin R)).erase (X.f 0), out (X.G r) := by
    rw [← Finset.prod_pow_eq_pow_sum]
    exact Finset.prod_le_prod (fun r _ => hO.out_ge r)
  have hsum : ∑ r, w X j r = ∑ r ∈ (univ : Finset (Fin R)).erase (X.f 0), w X j r := by
    rw [← Finset.add_sum_erase _ _ (Finset.mem_univ (X.f 0)), hS.w_eq, zero_add]
  have hprod : ∏ r, out (X.G r) =
      out (X.G (X.f 0)) * ∏ r ∈ (univ : Finset (Fin R)).erase (X.f 0), out (X.G r) :=
    (Finset.mul_prod_erase _ _ (Finset.mem_univ (X.f 0))).symm
  have hsp := hO.span_bound hR
  rw [hb0, Nat.sub_zero, hsum] at hsp
  rw [hprod, hS.out_G]
  calc X.C 0 * 2 ^ X.b X.m ≤ X.C 0 * 2 ^ (X.D (R - 2) +
        ∑ r ∈ (univ : Finset (Fin R)).erase (X.f 0), w X j r) :=
        Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by norm_num) hsp)
    _ = 2 ^ X.D (R - 2) * (X.C 0 * 2 ^ (∑ r ∈ (univ : Finset (Fin R)).erase (X.f 0), w X j r)) := by
        rw [pow_add]; ring
    _ ≤ _ := Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ h1)

theorem Phi_le_single {r : ℕ} (hR : 2 ≤ R) (hr : r + 1 = R) (hS : Single X) :
    X.Phi ≤ (X.N : ℝ) - X.b X.m + X.D (r - 1) + r * Real.logb 2 (X.C 0) := by
  obtain ⟨j, hO⟩ := exists_omit X hR
  have hj := hS.j_eq hO
  have hb0 : X.b j = 0 := by rw [hj]; exact X.hb1
  have hC0 := (X.hC 0 (Nat.zero_le _)).1
  have hP : (0 : ℝ) < ((∏ r, out (X.G r) : ℕ) : ℝ) := by exact_mod_cast P_pos X
  have hC0' : (0 : ℝ) < X.C 0 := by exact_mod_cast hC0
  have hprod : (X.C 0 : ℝ) * 2 ^ X.b X.m ≤
      (2 : ℝ) ^ X.D (R - 2) * ((∏ r, out (X.G r) : ℕ) : ℝ) := by
    exact_mod_cast hS.prod_ge hO hR
  have hg : (X.gstar : ℝ) ^ R ≤ (X.C 0 : ℝ) ^ R := by
    gcongr
    exact_mod_cast hS.gstar_le
  have hR1 : R - 2 = r - 1 := by omega
  have hbound : (X.H : ℝ) / X.W ≤ (2 : ℝ) ^ ((X.N - X.b X.m) + X.D (r - 1)) * (X.C 0 : ℝ) ^ r := by
    rw [hO.HW_real, div_le_iff₀ hP, hb0, Nat.sub_zero]
    have hbN := X.hbN
    have e : X.N = (X.N - X.b X.m) + X.b X.m := by omega
    rw [hR1] at hprod
    have hCR : (X.C 0 : ℝ) ^ R = (X.C 0 : ℝ) * (X.C 0 : ℝ) ^ r := by
      have := congrArg (fun n => (X.C 0 : ℝ) ^ n) hr.symm
      rw [this, pow_succ]; ring
    calc (2 : ℝ) ^ X.N * (X.gstar : ℝ) ^ R
        ≤ (2 : ℝ) ^ X.N * ((X.C 0 : ℝ) * (X.C 0 : ℝ) ^ r) := by
          rw [← hCR]; gcongr
      _ = (2 : ℝ) ^ (X.N - X.b X.m) * (X.C 0 : ℝ) ^ r * ((X.C 0 : ℝ) * 2 ^ X.b X.m) := by
          conv_lhs => rw [e, pow_add]
          ring
      _ ≤ (2 : ℝ) ^ (X.N - X.b X.m) * (X.C 0 : ℝ) ^ r *
            ((2 : ℝ) ^ X.D (r - 1) * ((∏ r, out (X.G r) : ℕ) : ℝ)) := by
          gcongr
      _ = _ := by rw [pow_add]; ring
  have hW : (0 : ℝ) < X.W := by exact_mod_cast W_pos X
  have hH : (0 : ℝ) < X.H := by exact_mod_cast H_pos X
  have hlog := Real.logb_le_logb_of_le (b := 2) (by norm_num) (div_pos hH hW) hbound
  unfold Data.Phi
  have := logb_two_pow_mul_pow ((X.N - X.b X.m) + X.D (r - 1)) r (X.C 0) hC0
  have hNb : ((X.N - X.b X.m : ℕ) : ℝ) = (X.N : ℝ) - X.b X.m :=
    Nat.cast_sub X.hbN.le
  push_cast at this
  rw [hNb] at this
  linarith

end Collatz.L3597

namespace Collatz.L3597

open Finset

variable {R : ℕ} (X : Data R)

lemma ps_ge (r : Fin R) : X.p X.m ≤ padicValNat 3 (X.G r) := by
  rw [v3_G]
  exact p_anti X (hi_le X r) le_rfl

lemma term_zero_le_G0 : X.term 0 ≤ X.G (X.f 0) := by
  rw [G_eq]
  exact Finset.single_le_sum (f := X.term) (fun _ _ => Nat.zero_le _)
    ((mem_S X).2 ⟨Nat.zero_le _, grp_zero X⟩)

variable {X}

lemma Omit.src_nat {j : ℕ} (hO : Omit X j) :
    X.G (X.f 0) / X.g =
      3 ^ (padicValNat 3 (X.G (X.f 0)) - X.p X.m) * out (X.G (X.f 0) / X.g) := by
  have hdvd := g_dvd_G X (X.f 0)
  obtain ⟨q, hq⟩ := hdvd
  have hqd : X.G (X.f 0) / X.g = q := by rw [hq]; exact Nat.mul_div_cancel_left q (g_pos X)
  set G0 := X.G (X.f 0) with hG0
  have hcore := core_mul_out G0
  rw [hO.v2_src] at hcore
  have hout : out G0 = X.gstar * out q := by
    have := out_div (G_pos X (X.f 0)) (g_pos X) ⟨q, hq⟩
    rwa [hqd] at this
  have hps := ps_ge X (X.f 0)
  set ps := padicValNat 3 G0 with hps_def
  have hps' : ps = X.p X.m + (ps - X.p X.m) := by omega
  set e := ps - X.p X.m with he
  rw [hqd]
  apply Nat.eq_of_mul_eq_mul_left (show 0 < 2 ^ X.b j * 3 ^ X.p X.m * X.gstar by
    have := gstar_pos X; positivity)
  calc 2 ^ X.b j * 3 ^ X.p X.m * X.gstar * q
      = X.g * q := by rw [hO.g_eq]
    _ = G0 := hq.symm
    _ = 2 ^ X.b j * 3 ^ ps * out G0 := hcore.symm
    _ = 2 ^ X.b j * 3 ^ X.p X.m * X.gstar * (3 ^ e * out q) := by
        rw [hout, hps']
        rw [pow_add]
        ring

lemma Omit.exact_phase {j : ℕ} (hO : Omit X j) :
    (X.H : ℝ) / X.W =
      ((X.Z : ℝ) / X.G (X.f 0)) *
        (3 : ℝ) ^ ((padicValNat 3 (X.G (X.f 0)) : ℤ) - X.p X.m) /
        (out (X.Z / X.g) *
          ∏ r ∈ univ.filter (fun r => r ≠ X.f 0), out (X.G r / X.g)) := by
  have hps := ps_ge X (X.f 0)
  have hzp : (3 : ℝ) ^ ((padicValNat 3 (X.G (X.f 0)) : ℤ) - X.p X.m) =
      (3 : ℝ) ^ (padicValNat 3 (X.G (X.f 0)) - X.p X.m) := by
    rw [← zpow_natCast]
    congr 1
    omega
  rw [hzp]
  have hfil : (univ : Finset (Fin R)).filter (fun r => r ≠ X.f 0) = univ.erase (X.f 0) := by
    ext r; simp
  rw [hfil]
  have hHg : X.H * X.g = X.Z := Nat.div_mul_cancel (g_dvd_Z X)
  have hG0 : X.G (X.f 0) = X.g * (X.G (X.f 0) / X.g) := (Nat.mul_div_cancel' (g_dvd_G X _)).symm
  have hq := hO.src_nat
  have hW : X.W = out (X.Z / X.g) * (out (X.G (X.f 0) / X.g) *
      ∏ r ∈ univ.erase (X.f 0), out (X.G r / X.g)) := by
    unfold Data.W
    rw [← Finset.mul_prod_erase _ _ (Finset.mem_univ (X.f 0))]
  have hQ : 0 < ∏ r ∈ univ.erase (X.f 0), out (X.G r / X.g) :=
    Finset.prod_pos (fun r _ => out_pos (G_div_pos X r))
  have hoZ : 0 < out (X.Z / X.g) := out_pos (H_pos X)
  have hG0pos := G_pos X (X.f 0)
  set e := padicValNat 3 (X.G (X.f 0)) - X.p X.m
  set q := X.G (X.f 0) / X.g with hqdef
  set Q := ∏ r ∈ univ.erase (X.f 0), out (X.G r / X.g)
  set oZ := out (X.Z / X.g)
  have hWpos : (0 : ℝ) < X.W := by exact_mod_cast W_pos X
  have hqpos : 0 < q := div_pos' hG0pos (g_pos X) (g_dvd_G X _)
  rw [div_eq_div_iff hWpos.ne' (by positivity)]
  have hnat : X.H * X.G (X.f 0) * (oZ * Q) = X.Z * 3 ^ e * X.W := by
    rw [hW]
    calc X.H * X.G (X.f 0) * (oZ * Q) = X.H * X.g * q * (oZ * Q) := by
          conv_lhs => rw [hG0]
          ring
      _ = X.Z * (3 ^ e * out q) * (oZ * Q) := by rw [hHg, ← hq]
      _ = _ := by ring
  have hreal : (X.H : ℝ) * X.G (X.f 0) * (oZ * Q) = X.Z * 3 ^ e * X.W := by
    exact_mod_cast hnat
  have hGr : (0 : ℝ) < X.G (X.f 0) := by exact_mod_cast hG0pos
  field_simp
  linarith

lemma Omit.phase_le {j : ℕ} (_hO : Omit X j) :
    ((X.Z : ℝ) / X.G (X.f 0)) *
        (3 : ℝ) ^ ((padicValNat 3 (X.G (X.f 0)) : ℤ) - X.p X.m) /
        (out (X.Z / X.g) *
          ∏ r ∈ univ.filter (fun r => r ≠ X.f 0), out (X.G r / X.g)) ≤
      ((X.Z : ℝ) / X.term 0) *
        (3 : ℝ) ^ ((padicValNat 3 (X.G (X.f 0)) : ℤ) - X.p X.m) := by
  have hZ : (0 : ℝ) < X.Z := by exact_mod_cast Z_pos X
  have ht0 : (0 : ℝ) < X.term 0 := by exact_mod_cast term_pos X (Nat.zero_le _)
  have hden : (1 : ℝ) ≤ (out (X.Z / X.g) : ℝ) *
          ((∏ r ∈ univ.filter (fun r => r ≠ X.f 0), out (X.G r / X.g) : ℕ) : ℝ) := by
    have : 1 ≤ out (X.Z / X.g) *
          ∏ r ∈ univ.filter (fun r => r ≠ X.f 0), out (X.G r / X.g) :=
      Nat.mul_pos (out_pos (H_pos X))
        (Finset.prod_pos (fun r _ => out_pos (G_div_pos X r)))
    have h2 := (Nat.cast_le (α := ℝ)).2 this
    push_cast at h2 ⊢
    exact h2
  have hle : (X.Z : ℝ) / X.G (X.f 0) ≤ (X.Z : ℝ) / X.term 0 :=
    div_le_div_of_nonneg_left hZ.le ht0 (by exact_mod_cast term_zero_le_G0 X)
  have h3 : (0 : ℝ) < (3 : ℝ) ^ ((padicValNat 3 (X.G (X.f 0)) : ℤ) - X.p X.m) := by positivity
  have hGpos : (0 : ℝ) < X.G (X.f 0) := by exact_mod_cast G_pos X (X.f 0)
  have hden0 : (0 : ℝ) < (out (X.Z / X.g) : ℝ) *
          ((∏ r ∈ univ.filter (fun r => r ≠ X.f 0), out (X.G r / X.g) : ℕ) : ℝ) := by linarith
  have h1 : ((X.Z : ℝ) / X.G (X.f 0)) *
        (3 : ℝ) ^ ((padicValNat 3 (X.G (X.f 0)) : ℤ) - X.p X.m) /
        ((out (X.Z / X.g) : ℝ) *
          ((∏ r ∈ univ.filter (fun r => r ≠ X.f 0), out (X.G r / X.g) : ℕ) : ℝ)) ≤
      ((X.Z : ℝ) / X.G (X.f 0)) *
        (3 : ℝ) ^ ((padicValNat 3 (X.G (X.f 0)) : ℤ) - X.p X.m) := by
    rw [div_le_iff₀ hden0]
    exact le_mul_of_one_le_right (by positivity) hden
  exact h1.trans (mul_le_mul_of_nonneg_right hle h3.le)

end Collatz.L3597

namespace Collatz.L3597

open Finset

variable {R : ℕ} (X : Data R)

lemma two_pow_N_dvd : 2 ^ X.N ∣ X.Z :=
  ⟨3 ^ X.p X.m * out X.Z, by have := Z_eq_core X; rw [mul_assoc] at this; exact this⟩

lemma outB_eq : out (X.Z / 2 ^ X.N) = out X.Z := by
  have hd := two_pow_N_dvd X
  have hB : 0 < X.Z / 2 ^ X.N := div_pos' (Z_pos X) (by positivity) hd
  have h := out_mul (a := 2 ^ X.N) (b := X.Z / 2 ^ X.N) (by positivity) hB
  rw [Nat.mul_div_cancel' hd, out_two_pow, one_mul] at h
  exact h.symm

lemma arith_pow (g I Q n : ℕ) (hgI : g ≤ I) (hQ : I ^ (n + 1) ≤ Q) :
    g ^ (n + 2) * I ≤ g ^ 2 * Q := by
  calc g ^ (n + 2) * I = g ^ n * g ^ 2 * I := by ring
    _ ≤ I ^ n * g ^ 2 * I := by gcongr
    _ = g ^ 2 * I ^ (n + 1) := by ring
    _ ≤ g ^ 2 * Q := Nat.mul_le_mul_left _ hQ

variable {X}

/-- The source group contains the final toll. -/
lemma last_mem (hlast : X.f 0 = X.f (Fin.last X.m)) : X.m ∈ S X (X.f 0) :=
  (mem_S X).2 ⟨le_rfl, by
    have := grp_fin X (Fin.last X.m)
    simp only [Fin.val_last] at this
    rw [this, hlast]⟩

lemma Omit.G0_core {j : ℕ} (hO : Omit X j) (hlast : X.f 0 = X.f (Fin.last X.m)) :
    X.G (X.f 0) = 2 ^ X.b j * 3 ^ X.p X.m * out (X.G (X.f 0)) := by
  have hhi : hi X (X.f 0) = X.m :=
    le_antisymm (hi_le X _) (le_hi X (last_mem hlast))
  have := core_mul_out (X.G (X.f 0))
  rw [hO.v2_src, v3_G] at this
  have e : (S X (X.f 0)).max' (S_ne X _) = X.m := hhi
  rw [e] at this
  exact this.symm

lemma Omit.chain1 {j : ℕ} (hO : Omit X j) (hlast : X.f 0 = X.f (Fin.last X.m)) :
    (X.H : ℝ) / X.W ≤
        ((X.Z : ℝ) / X.term 0) * (X.gstar : ℝ) ^ R /
          (out (X.Z / 2 ^ X.N) *
            ∏ r ∈ univ.filter (fun r => r ≠ X.f 0), out (X.G r)) := by
  have hfil : (univ : Finset (Fin R)).filter (fun r => r ≠ X.f 0) = univ.erase (X.f 0) := by
    ext r; simp
  rw [hfil, hO.HW_real, outB_eq]
  have hprod : ∏ r, out (X.G r) = out (X.G (X.f 0)) * ∏ r ∈ univ.erase (X.f 0), out (X.G r) :=
    (Finset.mul_prod_erase _ _ (Finset.mem_univ (X.f 0))).symm
  rw [hprod]
  have hQ : 0 < ∏ r ∈ univ.erase (X.f 0), out (X.G r) :=
    Finset.prod_pos (fun r _ => out_pos (G_pos X r))
  have hG0 := out_pos (G_pos X (X.f 0))
  have hoZ := out_pos (Z_pos X)
  have ht0 : (0 : ℝ) < X.term 0 := by exact_mod_cast term_pos X (Nat.zero_le _)
  have hjm := b_le_bm X hO.h1 hO.hm
  have hN := X.hbN
  have e : X.N = (X.N - X.b j) + X.b j := by omega
  have hZ' : (X.Z : ℝ) = (2 : ℝ) ^ (X.N - X.b j) * 2 ^ X.b j * 3 ^ X.p X.m * out X.Z := by
    have h := Z_eq_core X
    have h2 : (X.Z : ℝ) = (2 : ℝ) ^ X.N * 3 ^ X.p X.m * (out X.Z : ℝ) := by exact_mod_cast h
    rw [h2]
    conv_lhs => rw [e, pow_add]
  have ht : (X.term 0 : ℝ) ≤ 2 ^ X.b j * 3 ^ X.p X.m * (out (X.G (X.f 0)) : ℝ) := by
    have : X.term 0 ≤ 2 ^ X.b j * 3 ^ X.p X.m * out (X.G (X.f 0)) :=
      (term_zero_le_G0 X).trans (hO.G0_core hlast).le
    exact_mod_cast this
  have hA : (0 : ℝ) < (2 : ℝ) ^ (X.N - X.b j) := by positivity
  have key : (2 : ℝ) ^ (X.N - X.b j) * (out X.Z : ℝ) ≤
      ((X.Z : ℝ) / X.term 0) * (out (X.G (X.f 0)) : ℝ) := by
    rw [div_mul_eq_mul_div, le_div_iff₀ ht0]
    calc (2 : ℝ) ^ (X.N - X.b j) * (out X.Z : ℝ) * X.term 0
        ≤ (2 : ℝ) ^ (X.N - X.b j) * (out X.Z : ℝ) *
          (2 ^ X.b j * 3 ^ X.p X.m * (out (X.G (X.f 0)) : ℝ)) := by gcongr
      _ = X.Z * (out (X.G (X.f 0)) : ℝ) := by rw [hZ']; ring
  have hQ' : (0 : ℝ) < ((∏ r ∈ univ.erase (X.f 0), out (X.G r) : ℕ) : ℝ) := by
    exact_mod_cast hQ
  have hG0' : (0 : ℝ) < (out (X.G (X.f 0)) : ℝ) := by exact_mod_cast hG0
  have hoZ' : (0 : ℝ) < (out X.Z : ℝ) := by exact_mod_cast hoZ
  push_cast
  have hQr : (0 : ℝ) < ∏ r ∈ univ.erase (X.f 0), (out (X.G r) : ℝ) :=
    Finset.prod_pos (fun r _ => by exact_mod_cast out_pos (G_pos X r))
  rw [div_le_div_iff₀ (mul_pos hG0' hQr) (mul_pos hoZ' hQr)]
  have hg : (0 : ℝ) ≤ (X.gstar : ℝ) ^ R := by positivity
  have hQq : (0 : ℝ) ≤ ∏ r ∈ univ.erase (X.f 0), (out (X.G r) : ℝ) := hQr.le
  calc (2 : ℝ) ^ (X.N - X.b j) * (X.gstar : ℝ) ^ R *
        ((out X.Z : ℝ) * ∏ r ∈ univ.erase (X.f 0), (out (X.G r) : ℝ))
      = ((2 : ℝ) ^ (X.N - X.b j) * (out X.Z : ℝ)) *
        ((X.gstar : ℝ) ^ R * ∏ r ∈ univ.erase (X.f 0), (out (X.G r) : ℝ)) := by ring
    _ ≤ (((X.Z : ℝ) / X.term 0) * (out (X.G (X.f 0)) : ℝ)) *
        ((X.gstar : ℝ) ^ R * ∏ r ∈ univ.erase (X.f 0), (out (X.G r) : ℝ)) :=
        mul_le_mul_of_nonneg_right key (mul_nonneg hg hQq)
    _ = _ := by ring

end Collatz.L3597

namespace Collatz.L3597

open Finset

variable {R : ℕ} {X : Data R}

lemma chain_alg (Zt gR g2 oB Q I : ℝ) (hZt : 0 ≤ Zt) (hoB : 0 < oB) (hQ : 0 < Q) (hI : 0 < I)
    (h : gR * I ≤ g2 * Q) : Zt * gR / (oB * Q) ≤ Zt * g2 / (oB * I) := by
  rw [div_le_div_iff₀ (mul_pos hoB hQ) (mul_pos hoB hI)]
  calc Zt * gR * (oB * I) = (Zt * oB) * (gR * I) := by ring
    _ ≤ (Zt * oB) * (g2 * Q) := mul_le_mul_of_nonneg_left h (mul_nonneg hZt hoB.le)
    _ = Zt * g2 * (oB * Q) := by ring

lemma chain_alg2 (Zt g2 oB I : ℝ) (hZt : 0 ≤ Zt) (hoB : 0 < oB) (hI : 0 < I)
    (h : g2 ≤ oB * I) : Zt * g2 / (oB * I) ≤ Zt := by
  rw [div_le_iff₀ (mul_pos hoB hI)]
  calc Zt * g2 ≤ Zt * (oB * I) := mul_le_mul_of_nonneg_left h hZt
    _ = Zt * (oB * I) := rfl

lemma I_facts {j : ℕ} (hO : Omit X j) :
    0 < (univ.filter (fun r => r ≠ X.f 0)).gcd (fun r => out (X.G r)) ∧
    X.gstar ∣ (univ.filter (fun r => r ≠ X.f 0)).gcd (fun r => out (X.G r)) ∧
    ((univ.filter (fun r => r ≠ X.f 0)).gcd (fun r => out (X.G r))) ^ (R - 1) ≤
      ∏ r ∈ univ.filter (fun r => r ≠ X.f 0), out (X.G r) := by
  set I := (univ.filter (fun r => r ≠ X.f 0)).gcd (fun r => out (X.G r)) with hI
  have hmem : grp X j ∈ univ.filter (fun r => r ≠ X.f 0) := by simp [hO.hne]
  have hdvd : ∀ r ∈ univ.filter (fun r => r ≠ X.f 0), I ∣ out (X.G r) :=
    fun r hr => Finset.gcd_dvd hr
  have hpos : 0 < I := by
    apply Nat.pos_of_ne_zero
    intro h0
    have := hdvd _ hmem
    rw [h0] at this
    exact (out_pos (G_pos X _)).ne' (Nat.eq_zero_of_zero_dvd this)
  refine ⟨hpos, ?_, ?_⟩
  · apply Finset.dvd_gcd
    intro r _
    exact ⟨out (X.G r / X.g), out_G_eq X r⟩
  · have hcard : (univ.filter (fun r => r ≠ X.f 0)).card = R - 1 := by
      have : (univ : Finset (Fin R)).filter (fun r => r ≠ X.f 0) = univ.erase (X.f 0) := by
        ext r; simp
      rw [this, Finset.card_erase_of_mem (Finset.mem_univ _), Finset.card_univ,
        Fintype.card_fin]
    calc I ^ (R - 1) = ∏ r ∈ univ.filter (fun r => r ≠ X.f 0), I := by
          rw [Finset.prod_const, hcard]
      _ ≤ _ := Finset.prod_le_prod (fun r hr => Nat.le_of_dvd (out_pos (G_pos X r)) (hdvd r hr))

lemma Omit.chain2 {j : ℕ} (hO : Omit X j) (hR : 2 ≤ R) :
    ((X.Z : ℝ) / X.term 0) * (X.gstar : ℝ) ^ R /
          (out (X.Z / 2 ^ X.N) *
            ∏ r ∈ univ.filter (fun r => r ≠ X.f 0), out (X.G r)) ≤
      ((X.Z : ℝ) / X.term 0) * (X.gstar : ℝ) ^ 2 /
          (out (X.Z / 2 ^ X.N) *
            (univ.filter (fun r => r ≠ X.f 0)).gcd (fun r => out (X.G r))) := by
  obtain ⟨hIpos, hgI, hQ⟩ := I_facts hO
  set I := (univ.filter (fun r => r ≠ X.f 0)).gcd (fun r => out (X.G r)) with hI
  set Q := ∏ r ∈ univ.filter (fun r => r ≠ X.f 0), out (X.G r) with hQdef
  have hgIle : X.gstar ≤ I := Nat.le_of_dvd hIpos hgI
  have hQpos : 0 < Q := Finset.prod_pos (fun r _ => out_pos (G_pos X r))
  have hnat : X.gstar ^ R * I ≤ X.gstar ^ 2 * Q := by
    have := arith_pow X.gstar I Q (R - 2) hgIle (by rwa [show R - 2 + 1 = R - 1 by omega])
    rwa [show R - 2 + 2 = R by omega] at this
  have hZt : (0 : ℝ) ≤ (X.Z : ℝ) / X.term 0 := by positivity
  have hoB : (0 : ℝ) < (out (X.Z / 2 ^ X.N) : ℝ) := by
    exact_mod_cast out_pos (div_pos' (Z_pos X) (by positivity) (two_pow_N_dvd X))
  have h := chain_alg ((X.Z : ℝ) / X.term 0) ((X.gstar : ℝ) ^ R) ((X.gstar : ℝ) ^ 2)
    (out (X.Z / 2 ^ X.N) : ℝ) (Q : ℝ) (I : ℝ) hZt hoB (by exact_mod_cast hQpos)
    (by exact_mod_cast hIpos) (by exact_mod_cast hnat)
  exact_mod_cast h

lemma Omit.chain3 {j : ℕ} (hO : Omit X j) :
    ((X.Z : ℝ) / X.term 0) * (X.gstar : ℝ) ^ 2 /
          (out (X.Z / 2 ^ X.N) *
            (univ.filter (fun r => r ≠ X.f 0)).gcd (fun r => out (X.G r))) ≤
      (X.Z : ℝ) / X.term 0 := by
  obtain ⟨hIpos, hgI, hQ⟩ := I_facts hO
  set I := (univ.filter (fun r => r ≠ X.f 0)).gcd (fun r => out (X.G r)) with hI
  have hZt : (0 : ℝ) ≤ (X.Z : ℝ) / X.term 0 := by positivity
  have hBpos : 0 < out (X.Z / 2 ^ X.N) :=
    out_pos (div_pos' (Z_pos X) (by positivity) (two_pow_N_dvd X))
  have hB : X.gstar ∣ out (X.Z / 2 ^ X.N) := by
    rw [outB_eq, out_Z_eq X]
    exact ⟨_, rfl⟩
  have hnat : X.gstar ^ 2 ≤ out (X.Z / 2 ^ X.N) * I := by
    obtain ⟨u, hu⟩ := hB
    obtain ⟨v, hv⟩ := hgI
    have hgs := gstar_pos X
    have hu0 : 0 < u := by
      rcases Nat.eq_zero_or_pos u with h | h
      · rw [h] at hu; omega
      · exact h
    have hv0 : 0 < v := by
      rcases Nat.eq_zero_or_pos v with h | h
      · rw [h] at hv; omega
      · exact h
    rw [hu, hv]
    calc X.gstar ^ 2 = X.gstar * X.gstar * (1 * 1) := by ring
      _ ≤ X.gstar * X.gstar * (u * v) := Nat.mul_le_mul_left _ (Nat.mul_le_mul hu0 hv0)
      _ = _ := by ring
  have h := chain_alg2 ((X.Z : ℝ) / X.term 0) ((X.gstar : ℝ) ^ 2)
    (out (X.Z / 2 ^ X.N) : ℝ) (I : ℝ) hZt (by exact_mod_cast hBpos) (by exact_mod_cast hIpos)
    (by exact_mod_cast hnat)
  exact_mod_cast h

end Collatz.L3597

namespace Collatz.L3597

open Finset Filter

variable {R : ℕ} (X : Data R)

lemma D_le_hmax (k : ℕ) : X.D k ≤ k * X.hmax := by
  unfold Data.D
  set s : Multiset ℕ := Multiset.map (fun i => X.b (i + 1) - X.b i) (Ico 1 X.m).val with hs
  have hall : ∀ x ∈ (s.sort (· ≥ ·)).take k, x ≤ X.hmax := by
    intro x hx
    have hx' := List.mem_of_mem_take hx
    rw [Multiset.mem_sort, hs, Multiset.mem_map] at hx'
    obtain ⟨i, hi, rfl⟩ := hx'
    exact le_trans (Finset.le_sup (f := fun i => X.b (i + 1) - X.b i) hi) (le_max_right _ _)
  have h1 := List.sum_le_length_nsmul _ _ hall
  rw [smul_eq_mul] at h1
  have h2 : ((s.sort (· ≥ ·)).take k).length ≤ k := by simp
  exact h1.trans (Nat.mul_le_mul_right _ h2)

lemma span_h (k : ℕ) : (X.N - X.b X.m) + X.D k ≤ (k + 1) * X.hmax := by
  have h1 : X.N - X.b X.m ≤ X.hmax := le_max_left _ _
  have h2 := D_le_hmax X k
  nlinarith

lemma hmax_pos : 1 ≤ X.hmax := by
  have h1 : X.N - X.b X.m ≤ X.hmax := le_max_left _ _
  have := X.hbN
  omega

lemma Phi_le_h (hR : 2 ≤ R) :
    X.Phi ≤ ((R : ℝ) - 1) * X.hmax + R * Real.logb 2 X.gstar := by
  have h1 := Phi_le_general (X := X) hR
  have h2 : (X.N - X.b X.m) + X.D (R - 2) ≤ (R - 1) * X.hmax := by
    have := span_h X (R - 2)
    rwa [show R - 2 + 1 = R - 1 by omega] at this
  have h3 : (((X.N - X.b X.m) + X.D (R - 2) : ℕ) : ℝ) ≤ ((R - 1 : ℕ) : ℝ) * X.hmax := by
    exact_mod_cast h2
  have hNb : ((X.N - X.b X.m : ℕ) : ℝ) = (X.N : ℝ) - X.b X.m := Nat.cast_sub X.hbN.le
  rw [Nat.cast_add, hNb, Nat.cast_sub (by omega : 1 ≤ R), Nat.cast_one] at h3
  linarith

lemma Phi_le_single_h {r : ℕ} (hR : 2 ≤ R) (hr : r + 1 = R) (hS : Single X) :
    X.Phi ≤ (r : ℝ) * X.hmax + r * Real.logb 2 (X.C 0) := by
  have h1 := Phi_le_single hR hr hS
  have h2 : (X.N - X.b X.m) + X.D (r - 1) ≤ r * X.hmax := by
    have := span_h X (r - 1)
    rwa [show r - 1 + 1 = r by omega] at this
  have h3 : (((X.N - X.b X.m) + X.D (r - 1) : ℕ) : ℝ) ≤ (r : ℝ) * X.hmax := by
    exact_mod_cast h2
  have hNb : ((X.N - X.b X.m : ℕ) : ℝ) = (X.N : ℝ) - X.b X.m := Nat.cast_sub X.hbN.le
  rw [Nat.cast_add, hNb] at h3
  linarith

end Collatz.L3597

namespace Collatz.L3597

open Finset Filter

lemma N_pos {R : ℕ} (X : Data R) : 0 < X.N := lt_of_le_of_lt (Nat.zero_le _) X.hbN

lemma asymp_gstar {R : ℕ} (X : ℕ → Data R) (δ : ℝ) (hR : 2 ≤ R)
    (hc : ∃ c : ℝ, ∀ᶠ n in atTop, δ * (X n).N - c ≤ (X n).Phi) :
    ∃ c' : ℝ, ∀ᶠ n in atTop,
      δ * (X n).N / R - (1 - 1 / (R : ℝ)) * (X n).hmax - c' ≤
        Real.logb 2 (X n).gstar := by
  obtain ⟨c, hc⟩ := hc
  refine ⟨c / R, ?_⟩
  filter_upwards [hc] with n hn
  have h := Phi_le_h (X n) hR
  have hRpos : (0 : ℝ) < R := by
    have : (2 : ℝ) ≤ R := by exact_mod_cast hR
    linarith
  have e : (R : ℝ) * (δ * (X n).N / R - (1 - 1 / (R : ℝ)) * (X n).hmax - c / R) =
      δ * (X n).N - ((R : ℝ) - 1) * (X n).hmax - c := by
    field_simp
  have h2 : (R : ℝ) * (δ * (X n).N / R - (1 - 1 / (R : ℝ)) * (X n).hmax - c / R) ≤
      R * Real.logb 2 (X n).gstar := by
    rw [e]; linarith
  exact le_of_mul_le_mul_left h2 hRpos

lemma asymp_single {R : ℕ} (X : ℕ → Data R) (δ : ℝ) (hR : 2 ≤ R) (hδ : 0 < δ)
    (hS : ∀ n, Single (X n)) (hK : ∃ K : ℕ, ∀ n, (X n).C 0 ≤ K)
    (hh : Tendsto (fun n => ((X n).hmax : ℝ) / (X n).N) atTop (nhds 0)) :
    ¬ ∃ c : ℝ, ∀ᶠ n in atTop, δ * (X n).N - c ≤ (X n).Phi := by
  rintro ⟨c, hc⟩
  obtain ⟨K, hK⟩ := hK
  obtain ⟨r, hr⟩ : ∃ r, r + 1 = R := ⟨R - 1, by omega⟩
  set L := Real.logb 2 (K : ℝ) with hL
  have hNpos : ∀ n, (0 : ℝ) < (X n).N := fun n => by exact_mod_cast N_pos (X n)
  have hPhi : ∀ n, (X n).Phi ≤ (r : ℝ) * (X n).hmax + r * L := by
    intro n
    have h1 := Phi_le_single_h (X n) hR hr (hS n)
    have hC0 := (X n).hC 0 (Nat.zero_le _)
    have hC0' : (0 : ℝ) < (X n).C 0 := by exact_mod_cast hC0.1
    have h2 : Real.logb 2 ((X n).C 0 : ℝ) ≤ L :=
      Real.logb_le_logb_of_le (by norm_num) hC0' (by exact_mod_cast hK n)
    have hr0 : (0 : ℝ) ≤ r := Nat.cast_nonneg r
    nlinarith
  have h1N : Tendsto (fun n => 1 / ((X n).N : ℝ)) atTop (nhds 0) := by
    apply squeeze_zero (fun n => by have := hNpos n; positivity) _ hh
    intro n
    have : (1 : ℝ) ≤ (X n).hmax := by exact_mod_cast hmax_pos (X n)
    exact div_le_div_of_nonneg_right this (hNpos n).le
  have hf : Tendsto (fun n => (r : ℝ) * (((X n).hmax : ℝ) / (X n).N) +
      ((r : ℝ) * L + c) * (1 / ((X n).N : ℝ))) atTop
      (nhds ((r : ℝ) * 0 + ((r : ℝ) * L + c) * 0)) :=
    (tendsto_const_nhds.mul hh).add (tendsto_const_nhds.mul h1N)
  have hev : ∀ᶠ n in atTop, δ ≤ (r : ℝ) * (((X n).hmax : ℝ) / (X n).N) +
      ((r : ℝ) * L + c) * (1 / ((X n).N : ℝ)) := by
    filter_upwards [hc] with n hn
    have hN := hNpos n
    have e : (r : ℝ) * (((X n).hmax : ℝ) / (X n).N) +
        ((r : ℝ) * L + c) * (1 / ((X n).N : ℝ)) =
        ((r : ℝ) * (X n).hmax + ((r : ℝ) * L + c)) / (X n).N := by
      field_simp
    rw [e, le_div_iff₀ hN]
    have := hPhi n
    linarith
  have := ge_of_tendsto hf hev
  simp at this
  linarith

theorem claim : statement := by
  unfold statement
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro R hR X
    exact Phi_le_general hR
  · intro R r hR hr X hS
    exact Phi_le_single hR hr hS
  · intro R hR X
    obtain ⟨j, hO⟩ := exists_omit X hR
    exact ⟨hO.exact_phase, hO.phase_le⟩
  · intro R hR X hlast
    obtain ⟨j, hO⟩ := exists_omit X hR
    exact ⟨hO.chain1 hlast, hO.chain2 hR, hO.chain3⟩
  · intro R X δ hR _ _ hc
    exact asymp_gstar X δ hR hc
  · intro R X δ hR hδ hS hK hh
    exact asymp_single X δ hR hδ hS hK hh
  · intro X
    have h := Phi_le_general (X := X) (le_refl 2)
    have h0 : X.D (2 - 2) = 0 := by
      unfold Data.D
      simp
    rw [h0] at h
    simpa using h

end Collatz.L3597
