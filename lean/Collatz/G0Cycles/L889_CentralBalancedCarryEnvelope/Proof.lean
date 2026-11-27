/-
Collatz/G0Cycles/L889_CentralBalancedCarryEnvelope/Proof.lean -- proof of
claim L889.

Wiki claim: wiki/theory/g0_cycles/L889_central_balanced_carry_envelope (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Word calculus: the one-step laws for weight and carry under `Fin.cons`
  and `Fin.snoc` (`wt_cons`, `S_cons`, `S_snoc`, `S_rot`), the carry
  bound and injectivity of `(wt, S)` (`S_bound`, `S_inj`), and the
  concatenation laws `wt_append`, `S_append`, `S_cat`.
* Rotation cover: iterated rotation as an index shift (`rot_iter`,
  `rot_iter_self`), the sliding half-window weight changes by at most one
  per rotation step, and a discrete intermediate-value argument
  (`ivt`) gives an iterate of every weight-`K` word whose first half has
  weight `j = K / 2` (`orbit_meets`); the family bounds
  `|C| <= (a + 1) * |C ∩ fiber|` follow by orbit counting
  (`iter_mem`, `family_bound`), and `a + 1 <= a + a`.
* Counting: `card_wt` and `card_fiber` give `N`, `Nu * Nv` and the
  central-fiber size, `family_bound` on all weight-`K` words gives
  `p >= 1/(a+1)`, and divisibility of `S` by `D` is rotation-compatible
  (`dvd_S_rot`), which yields `p * Qc <= Q <= A * p * Qc` including
  repetitions (`part14`).
* Coarse envelope: the fibers of `Z`, `X0`, `Y0` over the pair space are
  bounded (`Z_fiber`, `X0_fiber`, `Y0_fiber`, `image_fst_le`,
  `image_snd_le`), the central binomial lower bounds (`maxterm`,
  `entropy`, `K1`), and the `l^q` upper and lower bounds from fiber
  counts (`lp_upper`, `lp_lower`, `renyi`).
* Strip arithmetic: `strip_facts` extracts the exponent inequalities from
  `4/7 < K/A < log_3(2)` and `A >= 32` (with `log_succ_le`, `log_53`),
  and `S_lt` gives the no-wrap bounds `S(uv) < 2^M`.
* Assembly: `part14` proves the first four conjuncts and `part5` the
  strip conjunct (norm sandwich, Renyi entropy and no-wrap grid
  bounds); `claim` composes them.
-/
import Collatz.G0Cycles.L889_CentralBalancedCarryEnvelope.Statement

namespace Collatz.L889

open Finset

lemma wt_cons {n : ℕ} (b : Bool) (w : Word n) :
    wt (Fin.cons b w : Word (n+1)) = (if b = true then 1 else 0) + wt w := by
  simp only [wt, Fin.sum_univ_succ, Fin.cons_zero, Fin.cons_succ]

lemma S_cons {n : ℕ} (b : Bool) (w : Word n) :
    S (Fin.cons b w : Word (n+1)) = (if b = true then 3 ^ wt w else 0) + 2 * S w := by
  simp only [S, wt, Fin.sum_univ_succ, Fin.cons_zero, Fin.cons_succ, Fin.val_zero, Fin.val_succ,
    pow_zero, one_mul, lt_irrefl, false_and, if_false, zero_add, Fin.succ_pos, true_and,
    Fin.succ_lt_succ_iff, Fin.not_lt_zero]
  congr 1
  rw [Finset.mul_sum]
  refine sum_congr rfl ?_
  intro x _
  split_ifs <;> ring

lemma S_snoc {n : ℕ} (b : Bool) (w : Word n) :
    S (Fin.snoc w b : Word (n+1)) =
      3 ^ (if b = true then 1 else 0) * S w + (if b = true then 2 ^ n else 0) := by
  simp only [S, Fin.sum_univ_castSucc, Fin.snoc_castSucc, Fin.snoc_last, Fin.val_last,
    Fin.coe_castSucc, Fin.castSucc_lt_castSucc_iff, Fin.castSucc_lt_last, true_and]
  have h0 : ∀ x : Fin (n+1), ¬ (Fin.last n < x) := fun x => not_lt.2 (Fin.le_last x)
  simp only [h0, false_and, if_false, sum_const_zero, add_zero, pow_zero, mul_one, Finset.mul_sum]
  congr 1
  refine sum_congr rfl ?_
  intro x _
  split_ifs <;> simp [pow_add] <;> ring

lemma rot_cons {n : ℕ} (b : Bool) (w : Word n) :
    rot (Fin.cons b w : Word (n+1)) = Fin.snoc w b :=
  (Fin.snoc_eq_cons_rotate w b).symm


lemma S_rot {n : ℕ} (w : Word (n+1)) :
    (w 0 = true → 2 * S (rot w) + 3 ^ wt w = 3 * S w + 2 ^ (n+1)) ∧
    (w 0 = false → S w = 2 * S (rot w)) := by
  obtain ⟨b, v, rfl⟩ : ∃ b v, w = Fin.cons b v := ⟨w 0, Fin.tail w, (Fin.cons_self_tail w).symm⟩
  rw [rot_cons, S_snoc, S_cons, wt_cons]
  cases b <;> simp [pow_succ] <;> ring

lemma wt_rot {L : ℕ} (w : Word L) : wt (rot w) = wt w := by
  unfold wt rot
  exact Equiv.sum_comp (finRotate L) (fun i => if w i = true then 1 else 0)

lemma wt_le {n : ℕ} (w : Word n) : wt w ≤ n := by
  unfold wt
  calc _ ≤ ∑ _i : Fin n, 1 := sum_le_sum (fun i _ => by split_ifs <;> simp)
    _ = n := by simp

lemma S_bound : ∀ (n : ℕ) (w : Word n), 2 ^ wt w * (S w + 2 ^ n) ≤ 2 ^ n * 3 ^ wt w
  | 0, w => by simp [S, wt]
  | n+1, w => by
    obtain ⟨b, v, rfl⟩ : ∃ b v, w = Fin.cons b v :=
      ⟨w 0, Fin.tail w, (Fin.cons_self_tail w).symm⟩
    have ih := S_bound n v
    have hle : 2 ^ wt v ≤ 2 ^ n := Nat.pow_le_pow_right (by norm_num) (wt_le v)
    have h3 := Nat.mul_le_mul_right (3 ^ wt v) hle
    rw [S_cons, wt_cons]
    cases b
    · simp only [Bool.false_eq_true, if_false, zero_add, pow_succ]
      nlinarith
    · simp only [if_true, pow_succ, pow_add, pow_one]
      nlinarith

lemma S_inj : ∀ (n : ℕ) (w1 w2 : Word n), wt w1 = wt w2 → S w1 = S w2 → w1 = w2
  | 0, w1, w2, _, _ => funext (fun i => i.elim0)
  | n+1, w1, w2, hw, hS => by
    obtain ⟨b1, v1, rfl⟩ : ∃ b v, w1 = Fin.cons b v :=
      ⟨w1 0, Fin.tail w1, (Fin.cons_self_tail w1).symm⟩
    obtain ⟨b2, v2, rfl⟩ : ∃ b v, w2 = Fin.cons b v :=
      ⟨w2 0, Fin.tail w2, (Fin.cons_self_tail w2).symm⟩
    rw [wt_cons, wt_cons] at hw
    rw [S_cons, S_cons] at hS
    obtain ⟨r1, hr1⟩ : Odd (3 ^ wt v1) := Odd.pow (by decide)
    obtain ⟨r2, hr2⟩ : Odd (3 ^ wt v2) := Odd.pow (by decide)
    cases b1 <;> cases b2 <;> simp at hw hS
    · rw [S_inj n v1 v2 hw hS]
    · omega
    · omega
    · rw [S_inj n v1 v2 hw (by rw [hw] at hS; omega)]

lemma castAdd_lt_castAdd {m n : ℕ} (i h : Fin m) :
    (Fin.castAdd n i < Fin.castAdd n h) ↔ i < h := by
  rw [Fin.lt_iff_val_lt_val, Fin.lt_iff_val_lt_val, Fin.coe_castAdd, Fin.coe_castAdd]

lemma castAdd_lt_natAdd {m n : ℕ} (i : Fin m) (h : Fin n) :
    (Fin.castAdd n i < Fin.natAdd m h) := by
  simp [Fin.lt_iff_val_lt_val]; omega

lemma not_natAdd_lt_castAdd {m n : ℕ} (i : Fin n) (h : Fin m) :
    ¬ (Fin.natAdd m i < Fin.castAdd n h) := by
  simp [Fin.lt_iff_val_lt_val]; omega

lemma natAdd_lt_natAdd {m n : ℕ} (i h : Fin n) :
    (Fin.natAdd m i < Fin.natAdd m h) ↔ i < h := by
  rw [Fin.lt_iff_val_lt_val, Fin.lt_iff_val_lt_val, Fin.coe_natAdd, Fin.coe_natAdd]; omega

lemma wt_append {m n : ℕ} (u : Word m) (v : Word n) :
    wt (Fin.append u v : Word (m+n)) = wt u + wt v := by
  unfold wt
  rw [Fin.sum_univ_add]
  simp only [Fin.append_left, Fin.append_right]

lemma S_append {m n : ℕ} (u : Word m) (v : Word n) :
    S (Fin.append u v : Word (m+n)) = 3 ^ wt v * S u + 2 ^ m * S v := by
  unfold S wt
  rw [Fin.sum_univ_add]
  have e1 : ∀ x : Fin m, (∑ h : Fin (m+n),
      if Fin.castAdd n x < h ∧ (Fin.append u v : Word (m+n)) h = true then 1 else 0) =
      (∑ h : Fin m, if x < h ∧ u h = true then 1 else 0) +
      ∑ h : Fin n, if v h = true then 1 else 0 := by
    intro x
    rw [Fin.sum_univ_add]
    simp only [Fin.append_left, Fin.append_right, castAdd_lt_castAdd, castAdd_lt_natAdd, true_and]
  have e2 : ∀ x : Fin n, (∑ h : Fin (m+n),
      if Fin.natAdd m x < h ∧ (Fin.append u v : Word (m+n)) h = true then 1 else 0) =
      ∑ h : Fin n, if x < h ∧ v h = true then 1 else 0 := by
    intro x
    rw [Fin.sum_univ_add]
    simp only [Fin.append_left, Fin.append_right, natAdd_lt_natAdd, not_natAdd_lt_castAdd,
      false_and, if_false, sum_const_zero, zero_add]
  simp only [e1, e2, Fin.append_left, Fin.append_right, Fin.coe_castAdd, Fin.coe_natAdd,
    Finset.mul_sum]
  congr 1
  · refine sum_congr rfl ?_
    intro x _
    split_ifs <;> ring
  · refine sum_congr rfl ?_
    intro x _
    split_ifs <;> ring


lemma val_finRotate {L : ℕ} (i : Fin L) : (finRotate L i).val = (i.val + 1) % L := by
  cases L with
  | zero => exact i.elim0
  | succ n =>
    rw [coe_finRotate]
    split_ifs with h
    · subst h; simp
    · have : (i : ℕ) < n := Fin.val_lt_last h
      rw [Nat.mod_eq_of_lt (by omega)]

lemma rot_iter {L : ℕ} : ∀ (k : ℕ) (w : Word L) (i : Fin L),
    (rot^[k] w) i = w ⟨(i.val + k) % L, Nat.mod_lt _ i.pos⟩
  | 0, w, i => by simp [Nat.mod_eq_of_lt i.2]
  | k+1, w, i => by
    rw [Function.iterate_succ_apply', rot, Function.comp_apply, rot_iter k w]
    congr 2
    rw [val_finRotate, Nat.mod_add_mod]
    ring_nf

lemma rot_iter_self {L : ℕ} (w : Word L) : rot^[L] w = w := by
  funext i
  rw [rot_iter]
  congr 1
  ext
  simp [Nat.mod_eq_of_lt i.2]

lemma wt_rot_iter {L : ℕ} : ∀ (k : ℕ) (w : Word L), wt (rot^[k] w) = wt w
  | 0, w => rfl
  | k+1, w => by rw [Function.iterate_succ_apply', wt_rot, wt_rot_iter k]

/-- Window weights. -/
def V {a : ℕ} (ha : 0 < a + a) (w : Word (a + a)) (n : ℕ) : ℕ :=
  if w ⟨n % (a + a), Nat.mod_lt _ ha⟩ = true then 1 else 0

lemma V_le {a : ℕ} (ha : 0 < a + a) (w : Word (a + a)) (n : ℕ) : V ha w n ≤ 1 := by
  unfold V; split_ifs <;> simp

lemma window_eq {a : ℕ} (ha : 0 < a + a) (w : Word (a + a)) (k : ℕ) :
    wt (lft (rot^[k] w)) = ∑ i ∈ range a, V ha w (i + k) := by
  unfold wt lft
  simp only [rot_iter]
  exact Fin.sum_univ_eq_sum_range (fun i => V ha w (i + k)) a

lemma wt_eq_V {a : ℕ} (ha : 0 < a + a) (w : Word (a + a)) :
    wt w = ∑ i ∈ range (a + a), V ha w i := by
  rw [← Fin.sum_univ_eq_sum_range (fun i => V ha w i) (a + a)]
  unfold wt V
  refine sum_congr rfl ?_
  intro i _
  have : (⟨i.val % (a + a), Nat.mod_lt _ ha⟩ : Fin (a + a)) = i := by
    ext; simp [Nat.mod_eq_of_lt i.2]
  rw [this]

lemma ivt (f : ℕ → ℕ) (n j : ℕ) (hstep : ∀ k, f (k+1) ≤ f k + 1 ∧ f k ≤ f (k+1) + 1)
    (h : (f 0 ≤ j ∧ j ≤ f n) ∨ (f n ≤ j ∧ j ≤ f 0)) : ∃ k ≤ n, f k = j := by
  classical
  rcases h with ⟨h0, hn⟩ | ⟨hn, h0⟩
  · have hex : ∃ k, j ≤ f k := ⟨n, hn⟩
    refine ⟨Nat.find hex, Nat.find_min' hex hn, ?_⟩
    have hs := Nat.find_spec hex
    rcases hk : Nat.find hex with _ | k
    · rw [hk] at hs; omega
    · have hm := Nat.find_min hex (show k < Nat.find hex by omega)
      rw [hk] at hs
      have := (hstep k).1
      omega
  · have hex : ∃ k, f k ≤ j := ⟨n, hn⟩
    refine ⟨Nat.find hex, Nat.find_min' hex hn, ?_⟩
    have hs := Nat.find_spec hex
    rcases hk : Nat.find hex with _ | k
    · rw [hk] at hs; omega
    · have hm := Nat.find_min hex (show k < Nat.find hex by omega)
      rw [hk] at hs
      have := (hstep k).2
      omega

lemma orbit_meets {a : ℕ} (ha : 0 < a) (w : Word (a + a)) :
    ∃ k ≤ a, wt (lft (rot^[k] w)) = wt w / 2 := by
  have ha' : 0 < a + a := by omega
  apply ivt (fun k => wt (lft (rot^[k] w))) a (wt w / 2)
  · intro k
    simp only [window_eq ha']
    have e1 := Finset.sum_range_succ' (fun i => V ha' w (i + k)) a
    have e2 := Finset.sum_range_succ (fun i => V ha' w (i + k)) a
    have h1 : ∑ i ∈ range a, V ha' w (i + 1 + k) = ∑ i ∈ range a, V ha' w (i + (k + 1)) :=
      sum_congr rfl (fun i _ => by ring_nf)
    have := V_le ha' w (0 + k)
    have := V_le ha' w (a + k)
    omega
  · have hsum : wt (lft (rot^[0] w)) + wt (lft (rot^[a] w)) = wt w := by
      rw [window_eq ha', window_eq ha', wt_eq_V ha', Finset.sum_range_add]
      congr 1
      exact sum_congr rfl (fun i _ => by ring_nf)
    omega

lemma iter_mem {L : ℕ} (C : Finset (Word L)) (hC : ∀ w ∈ C, rot w ∈ C) :
    ∀ (k : ℕ), ∀ w ∈ C, rot^[k] w ∈ C
  | 0, w, hw => hw
  | k+1, w, hw => by rw [Function.iterate_succ_apply']; exact hC _ (iter_mem C hC k w hw)

lemma family_bound {a : ℕ} (ha : 0 < a) (K : ℕ) (C : Finset (Word (a + a)))
    (hK : ∀ w ∈ C, wt w = K) (hC : ∀ w ∈ C, rot w ∈ C) :
    C.card ≤ (a + 1) * (C.filter fun w => wt (lft w) = K / 2).card := by
  classical
  have hsub : C ⊆ ((C.filter fun w => wt (lft w) = K / 2) ×ˢ range (a + 1)).image
      (fun p => rot^[a + p.2] p.1) := by
    intro w hw
    obtain ⟨k, hk, hkw⟩ := orbit_meets ha w
    rw [Finset.mem_image]
    refine ⟨(rot^[k] w, a - k), ?_, ?_⟩
    · rw [Finset.mem_product, Finset.mem_filter, Finset.mem_range]
      refine ⟨⟨iter_mem C hC k w hw, ?_⟩, by omega⟩
      rw [hkw, hK w hw]
    · simp only
      rw [← Function.iterate_add_apply, show a + (a - k) + k = a + a by omega, rot_iter_self]
  calc C.card ≤ _ := card_le_card hsub
    _ ≤ _ := card_image_le
    _ = _ := by rw [card_product, card_range, mul_comm]


lemma wt_eq_card {L : ℕ} (w : Word L) : wt w = (univ.filter fun i => w i = true).card := by
  unfold wt; rw [card_filter]

lemma card_wt (L k : ℕ) : (univ.filter fun w : Word L => wt w = k).card = L.choose k := by
  classical
  have : (univ.filter fun w : Word L => wt w = k).card =
      (powersetCard k (univ : Finset (Fin L))).card := by
    refine card_nbij' (fun w => univ.filter fun i => w i = true) (fun s i => decide (i ∈ s))
      ?_ ?_ ?_ ?_
    · intro w hw
      simp only [coe_filter, mem_univ, true_and, Set.mem_setOf_eq, mem_coe] at hw ⊢
      rw [mem_powersetCard]
      exact ⟨subset_univ _, by rw [← wt_eq_card, hw]⟩
    · intro s hs
      simp only [mem_coe, mem_powersetCard] at hs
      simp only [coe_filter, mem_univ, true_and, Set.mem_setOf_eq]
      rw [wt_eq_card]
      convert hs.2 using 2
      ext i; simp
    · intro w _; funext i; simp
    · intro s _; ext i; simp
  rw [this, card_powersetCard, card_univ, Fintype.card_fin]

lemma card_half (a k : ℕ) : (half a k).card = a.choose k := card_wt a k

def rgt {a : ℕ} (w : Word (a + a)) : Word a := fun i => w (Fin.natAdd a i)

lemma cat_lft_rgt {a : ℕ} (w : Word (a + a)) : cat (lft w) (rgt w) = w :=
  Fin.append_castAdd_natAdd

lemma lft_cat {a : ℕ} (u v : Word a) : lft (cat u v) = u :=
  funext fun i => Fin.append_left u v i

lemma rgt_cat {a : ℕ} (u v : Word a) : rgt (cat u v) = v :=
  funext fun i => Fin.append_right u v i

lemma wt_cat {a : ℕ} (u v : Word a) : wt (cat u v) = wt u + wt v := wt_append u v

lemma S_cat {a : ℕ} (u v : Word a) : S (cat u v) = 3 ^ wt v * S u + 2 ^ a * S v := S_append u v

lemma wt_split {a : ℕ} (w : Word (a + a)) : wt w = wt (lft w) + wt (rgt w) := by
  conv_lhs => rw [← cat_lft_rgt w]
  exact wt_cat _ _

lemma card_fiber (a K j : ℕ) (hj : j ≤ K) :
    (univ.filter fun w : Word (a + a) => wt w = K ∧ wt (lft w) = j).card =
      a.choose j * a.choose (K - j) := by
  rw [← card_half, ← card_half, ← card_product]
  refine card_nbij' (fun w => (lft w, rgt w)) (fun p => cat p.1 p.2) ?_ ?_ ?_ ?_
  · intro w hw
    simp only [coe_filter, mem_univ, true_and, Set.mem_setOf_eq] at hw
    simp only [coe_product, Set.mem_prod, mem_coe, half, mem_filter, mem_univ, true_and]
    have := wt_split w
    omega
  · intro p hp
    simp only [coe_product, Set.mem_prod, mem_coe, half, mem_filter, mem_univ, true_and] at hp
    simp only [coe_filter, mem_univ, true_and, Set.mem_setOf_eq, wt_cat, lft_cat]
    omega
  · intro w _; exact cat_lft_rgt w
  · intro p _; simp [lft_cat, rgt_cat]

lemma dvd_S_rot {L K : ℕ} (hL : 0 < L) (hK : 1 ≤ K) (hD : 3 ^ K < 2 ^ L) (w : Word L)
    (hw : wt w = K) : (2 ^ L - 3 ^ K) ∣ S (rot w) ↔ (2 ^ L - 3 ^ K) ∣ S w := by
  obtain ⟨n, rfl⟩ : ∃ n, L = n + 1 := ⟨L - 1, by omega⟩
  obtain ⟨r, hr⟩ : Odd (3 ^ K) := Odd.pow (by decide)
  have h2L : 2 ^ (n + 1) = 2 * 2 ^ n := by ring
  have c2 : Nat.Coprime (2 ^ (n + 1) - 3 ^ K) 2 := by
    apply Nat.Coprime.symm
    rw [Nat.Prime.coprime_iff_not_dvd Nat.prime_two]
    omega
  have c3 : Nat.Coprime (2 ^ (n + 1) - 3 ^ K) 3 := by
    apply Nat.Coprime.symm
    rw [Nat.Prime.coprime_iff_not_dvd Nat.prime_three]
    intro h
    have h3K : 3 ∣ 3 ^ K := dvd_pow_self 3 (by omega)
    have : 3 ∣ 2 ^ (n + 1) := by
      have := Nat.dvd_add h h3K
      rwa [Nat.sub_add_cancel hD.le] at this
    have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three this
    omega
  have hrot := S_rot w
  rw [hw] at hrot
  cases hb : w 0
  · rw [hrot.2 hb, c2.dvd_mul_left]
  · have e := hrot.1 hb
    have e2 : 2 * S (rot w) = 3 * S w + (2 ^ (n + 1) - 3 ^ K) := by omega
    rw [← c2.dvd_mul_left, e2, Nat.dvd_add_self_right, c3.dvd_mul_left]


theorem part14 (a K : ℕ) (ha : 1 ≤ a) (hK : 1 ≤ K) (hKa : K ≤ a + a) :
    let j := K / 2
    let Nu := a.choose j
    let Nv := a.choose (K - j)
    let N := (a + a).choose K
    let p : ℝ := ((Nu : ℝ) * Nv) / N
    (∀ w : Word (a + a), wt w = K → ∃ k : ℕ, wt (lft (rot^[k] w)) = j) ∧
    (∀ C : Finset (Word (a + a)), (∀ w ∈ C, wt w = K) → (∀ w, rot w ∈ C ↔ w ∈ C) →
      (C.filter fun w => wt (lft w) = j).card ≤ C.card ∧
      C.card ≤ (a + a) * (C.filter fun w => wt (lft w) = j).card) ∧
    1 / ((a : ℝ) + 1) ≤ p ∧
    (3 ^ K < 2 ^ (a + a) →
      let D := 2 ^ (a + a) - 3 ^ K
      let H := (Finset.univ.filter fun w : Word (a + a) => wt w = K ∧ D ∣ S w).card
      let Hc := (Finset.univ.filter fun w : Word (a + a) =>
        wt w = K ∧ wt (lft w) = j ∧ D ∣ S w).card
      let Q : ℝ := (D : ℝ) * H / N
      let Qc : ℝ := (D : ℝ) * Hc / ((Nu : ℝ) * Nv)
      p * Qc ≤ Q ∧ Q ≤ ((a + a : ℕ) : ℝ) * p * Qc) := by
  intro j Nu Nv N p
  have ha0 : 0 < a := ha
  have hj : j ≤ K := Nat.div_le_self K 2
  have hNu : 0 < Nu := Nat.choose_pos (by omega)
  have hNv : 0 < Nv := Nat.choose_pos (by omega)
  have hN : 0 < N := Nat.choose_pos hKa
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro w hw
    obtain ⟨k, _, hk⟩ := orbit_meets ha0 w
    exact ⟨k, by rw [hk, hw]⟩
  · intro C hCK hC
    refine ⟨card_filter_le _ _, ?_⟩
    calc C.card ≤ (a + 1) * (C.filter fun w => wt (lft w) = j).card :=
          family_bound ha0 K C hCK (fun w hw => (hC w).2 hw)
      _ ≤ _ := Nat.mul_le_mul_right _ (by omega)
  · have hb := family_bound ha0 K (univ.filter fun w : Word (a + a) => wt w = K)
      (fun w hw => (mem_filter.1 hw).2)
      (fun w hw => by
        simp only [mem_filter, mem_univ, true_and] at hw ⊢
        rw [wt_rot, hw])
    rw [filter_filter, card_wt, card_fiber a K (K / 2) hj] at hb
    show 1 / ((a : ℝ) + 1) ≤ ((Nu : ℝ) * Nv) / N
    rw [div_le_div_iff₀ (by positivity) (by exact_mod_cast hN)]
    have : (N : ℝ) ≤ ((a : ℝ) + 1) * (Nu * Nv) := by exact_mod_cast hb
    linarith
  · intro hD D H Hc Q Qc
    have hb := family_bound ha0 K
      (univ.filter fun w : Word (a + a) => wt w = K ∧ D ∣ S w)
      (fun w hw => (mem_filter.1 hw).2.1)
      (fun w hw => by
        simp only [mem_filter, mem_univ, true_and] at hw ⊢
        refine ⟨by rw [wt_rot, hw.1], ?_⟩
        exact (dvd_S_rot (by omega) hK hD w hw.1).2 hw.2)
    rw [filter_filter] at hb
    have hHc : (univ.filter fun w : Word (a + a) => (wt w = K ∧ D ∣ S w) ∧ wt (lft w) = K / 2) =
        (univ.filter fun w : Word (a + a) => wt w = K ∧ wt (lft w) = j ∧ D ∣ S w) := by
      ext w; simp only [mem_filter, mem_univ, true_and]; tauto
    rw [hHc] at hb
    have hle : Hc ≤ H := by
      apply card_le_card
      intro w; simp only [mem_filter, mem_univ, true_and]; tauto
    have hb' : (H : ℝ) ≤ ((a : ℝ) + 1) * Hc := by exact_mod_cast hb
    have hle' : (Hc : ℝ) ≤ H := by exact_mod_cast hle
    have hNuv : ((Nu : ℝ) * Nv) ≠ 0 := by positivity
    have hpQ : p * Qc = (D : ℝ) * Hc / N := by
      show ((Nu : ℝ) * Nv) / N * ((D : ℝ) * Hc / ((Nu : ℝ) * Nv)) = _
      field_simp
    have hNr : (0 : ℝ) < N := by exact_mod_cast hN
    have hD0 : (0 : ℝ) ≤ D := by positivity
    constructor
    · rw [hpQ]
      show (D : ℝ) * Hc / N ≤ (D : ℝ) * H / N
      gcongr
    · rw [mul_assoc, hpQ]
      show (D : ℝ) * H / N ≤ ((a + a : ℕ) : ℝ) * ((D : ℝ) * Hc / N)
      rw [← mul_div_assoc]
      apply div_le_div_of_nonneg_right _ hNr.le
      push_cast
      have : (a : ℝ) + 1 ≤ a + a := by
        have : (1 : ℝ) ≤ a := by exact_mod_cast ha
        linarith
      nlinarith [mul_le_mul_of_nonneg_right this (show (0:ℝ) ≤ Hc by positivity)]


lemma maxterm (n k : ℕ) (hk : k ≤ n) :
    n ^ n ≤ (n + 1) * (n.choose k * k ^ k * (n - k) ^ (n - k)) := by
  set T : ℕ → ℕ := fun m => n.choose m * k ^ m * (n - k) ^ (n - m) with hT
  have key : ∀ m, m < n → T (m+1) * ((m+1) * (n-k)) = T m * ((n - m) * k) := by
    intro m hm
    have h1 := Nat.choose_succ_right_eq n m
    have e1 : n - m = (n - (m + 1)) + 1 := by omega
    simp only [hT]
    rw [e1, pow_succ, pow_succ]
    rw [e1] at h1
    calc n.choose (m + 1) * (k ^ m * k) * (n - k) ^ (n - (m + 1)) * ((m + 1) * (n - k))
        = (n.choose (m + 1) * (m + 1)) * k ^ m * k * (n - k) ^ (n - (m + 1)) * (n - k) := by ring
      _ = (n.choose m * (n - (m + 1) + 1)) * k ^ m * k * (n - k) ^ (n - (m + 1)) * (n - k) := by
          rw [h1]
      _ = _ := by ring
  have up : ∀ m, m < k → T m ≤ T (m+1) := by
    intro m hm
    have h := key m (by omega)
    have hle : (m + 1) * (n - k) ≤ (n - m) * k := by
      rw [mul_comm (n - m)]; exact Nat.mul_le_mul (by omega) (by omega)
    have hpos : 0 < (n - m) * k := Nat.mul_pos (by omega) (by omega)
    apply Nat.le_of_mul_le_mul_right _ hpos
    rw [← h]
    exact Nat.mul_le_mul_left _ hle
  have down : ∀ m, k ≤ m → m < n → T (m+1) ≤ T m := by
    intro m hm hmn
    have h := key m hmn
    have hle : (n - m) * k ≤ (m + 1) * (n - k) := by
      rw [mul_comm (m + 1)]; exact Nat.mul_le_mul (by omega) (by omega)
    have hpos : 0 < (m + 1) * (n - k) := Nat.mul_pos (by omega) (by omega)
    apply Nat.le_of_mul_le_mul_right _ hpos
    rw [h]
    exact Nat.mul_le_mul_left _ hle
  have hdown : ∀ d, k + d ≤ n → T (k + d) ≤ T k := by
    intro d
    induction d with
    | zero => intro _; rfl
    | succ d ih =>
      intro hd
      calc T (k + (d + 1)) = T (k + d + 1) := rfl
        _ ≤ T (k + d) := down (k + d) (by omega) (by omega)
        _ ≤ T k := ih (by omega)
  have hup : ∀ d, d ≤ k → T (k - d) ≤ T k := by
    intro d
    induction d with
    | zero => intro _; simp
    | succ d ih =>
      intro hd
      calc T (k - (d + 1)) ≤ T (k - (d + 1) + 1) := up _ (by omega)
        _ = T (k - d) := by congr 1; omega
        _ ≤ T k := ih (by omega)
  have hall : ∀ m ≤ n, T m ≤ T k := by
    intro m hm
    rcases le_or_gt k m with h | h
    · have := hdown (m - k) (by omega)
      rwa [show k + (m - k) = m by omega] at this
    · have := hup (k - m) (by omega)
      rwa [show k - (k - m) = m by omega] at this
  have hsum : n ^ n = ∑ m ∈ range (n + 1), T m := by
    have := add_pow k (n - k) n
    rw [show k + (n - k) = n by omega] at this
    rw [this]
    refine sum_congr rfl ?_
    intro m _
    simp only [hT, Nat.cast_id]; ring
  rw [hsum]
  calc ∑ m ∈ range (n + 1), T m ≤ ∑ _m ∈ range (n + 1), T k :=
        sum_le_sum (fun m hm => hall m (by rw [mem_range] at hm; omega))
    _ = (n + 1) * T k := by rw [sum_const, card_range, smul_eq_mul]

lemma entropy (a i : ℕ) (ha : 1 ≤ a) (h1 : a ≤ 2 * i) (h2 : 3 * i ≤ 2 * a) :
    (a : ℝ) * Real.log 3 - 2 * a / 3 * Real.log 2 ≤ Real.log (((a : ℝ) + 1) * a.choose i) := by
  have hm := maxterm a i (by omega)
  have hi : 0 < i := by omega
  have hai : i < a := by omega
  have hmR : ((a : ℝ)) ^ a ≤
      ((a : ℝ) + 1) * (a.choose i * (i : ℝ) ^ i * ((a - i : ℕ) : ℝ) ^ (a - i)) := by
    exact_mod_cast hm
  have hC : 0 < (a.choose i : ℝ) := by exact_mod_cast Nat.choose_pos (by omega)
  have hx : ((a - i : ℕ) : ℝ) = (a : ℝ) - i := by rw [Nat.cast_sub hai.le]
  rw [hx] at hmR
  have haR : (1 : ℝ) ≤ a := by exact_mod_cast ha
  have hiR : (0 : ℝ) < i := by exact_mod_cast hi
  have haiR : (i : ℝ) < a := by exact_mod_cast hai
  have h1R : (a : ℝ) ≤ 2 * i := by exact_mod_cast h1
  have h2R : 3 * (i : ℝ) ≤ 2 * a := by exact_mod_cast h2
  have hlog := Real.log_le_log (by positivity) hmR
  have hxpos : (0 : ℝ) < a - i := by linarith
  rw [Real.log_pow, Real.log_mul (by positivity) (by positivity),
    Real.log_mul (by positivity) (by positivity), Real.log_mul (by positivity) (by positivity),
    Real.log_pow, Real.log_pow, hx] at hlog
  have cv := Real.convexOn_mul_log
  set θ : ℝ := 4 - 6 * i / a with hθ
  have hθ0 : 0 ≤ θ := by
    rw [hθ, sub_nonneg, div_le_iff₀ (by linarith)]; linarith
  have hθ1 : 0 ≤ 1 - θ := by
    rw [hθ]
    have : 3 ≤ 6 * (i : ℝ) / a := by rw [le_div_iff₀ (by linarith)]; linarith
    linarith
  have mem : ∀ y : ℝ, 0 ≤ y → y ∈ Set.Ici (0 : ℝ) := fun y hy => hy
  have f1 := cv.2 (mem (a / 2) (by positivity)) (mem (2 * a / 3) (by positivity)) hθ0 hθ1
    (by ring)
  have f2 := cv.2 (mem (a / 2) (by positivity)) (mem (a / 3) (by positivity)) hθ0 hθ1
    (by ring)
  simp only [smul_eq_mul] at f1 f2
  have ha0 : (a : ℝ) ≠ 0 := by positivity
  have p1 : θ * (a / 2) + (1 - θ) * (2 * a / 3) = i := by rw [hθ]; field_simp; ring
  have p2 : θ * (a / 2) + (1 - θ) * (a / 3) = a - i := by rw [hθ]; field_simp; ring
  have c1 : θ * (a / 2) = 2 * a - 3 * i := by rw [hθ]; field_simp; ring
  have c2 : (1 - θ) * (2 * a / 3) = 4 * i - 2 * a := by rw [hθ]; field_simp; ring
  have c3 : (1 - θ) * (a / 3) = 2 * i - a := by rw [hθ]; field_simp; ring
  rw [p1, ← mul_assoc, c1, ← mul_assoc, c2] at f1
  rw [p2, ← mul_assoc, c1, ← mul_assoc, c3] at f2
  have l1 : Real.log ((a : ℝ) / 2) = Real.log a - Real.log 2 := Real.log_div ha0 (by norm_num)
  have l2 : Real.log (2 * (a : ℝ) / 3) = Real.log 2 + Real.log a - Real.log 3 := by
    rw [Real.log_div (by positivity) (by norm_num), Real.log_mul (by norm_num) ha0]
  have l3 : Real.log ((a : ℝ) / 3) = Real.log a - Real.log 3 := Real.log_div ha0 (by norm_num)
  rw [l1, l2] at f1
  rw [l1, l3] at f2
  have h35 : 3 * Real.log 3 ≤ 5 * Real.log 2 := by
    rw [← Real.log_rpow (by norm_num), ← Real.log_rpow (by norm_num)]
    apply Real.log_le_log (by positivity)
    norm_num
  have hprod := mul_nonneg (show (0 : ℝ) ≤ 2 * a - 3 * i by linarith)
    (show (0 : ℝ) ≤ 5 * Real.log 2 - 3 * Real.log 3 by linarith)
  rw [Real.log_mul (by positivity) (by positivity)]
  linarith


lemma law_nonneg {β : Type*} (s : Finset β) (f : β → ℕ) (x : ℕ) : 0 ≤ law s f x := by
  unfold law; positivity

lemma sum_law {β : Type*} (s : Finset β) (hs : s.Nonempty) (f : β → ℕ) :
    ∑ x ∈ s.image f, law s f x = 1 := by
  unfold law
  rw [← Finset.sum_div, ← Nat.cast_sum, ← card_eq_sum_card_image]
  exact div_self (by exact_mod_cast hs.card_pos.ne')

lemma exp_eq (q : ℝ) (hq : 1 < q) : 1 / (q / (q - 1)) = (q - 1) * (1 / q) := by
  have : q - 1 ≠ 0 := by linarith
  have : q ≠ 0 := by linarith
  field_simp

lemma lp_upper {β : Type*} (s : Finset β) (hs : s.Nonempty) (f : β → ℕ) (c : ℝ)
    (hc : ∀ x, ((s.filter fun b => f b = x).card : ℝ) ≤ c) (q : ℝ) (hq : 1 < q) :
    lpNorm s f q ≤ (c / s.card) ^ (1 / (q / (q - 1))) := by
  have hsc : (0 : ℝ) < s.card := by exact_mod_cast hs.card_pos
  have hc0 : 0 ≤ c := le_trans (Nat.cast_nonneg _) (hc 0)
  have hlawc : ∀ x, law s f x ≤ c / s.card := fun x => by
    unfold law; exact div_le_div_of_nonneg_right (hc x) hsc.le
  have hsum : ∑ x ∈ s.image f, law s f x ^ q ≤ (c / s.card) ^ (q - 1) := by
    calc ∑ x ∈ s.image f, law s f x ^ q
        = ∑ x ∈ s.image f, law s f x * law s f x ^ (q - 1) := by
          refine sum_congr rfl (fun x _ => ?_)
          rw [← Real.rpow_one_add' (law_nonneg s f x) (by linarith)]; congr 1; ring
      _ ≤ ∑ x ∈ s.image f, law s f x * (c / s.card) ^ (q - 1) := by
          refine sum_le_sum (fun x _ => ?_)
          exact mul_le_mul_of_nonneg_left
            (Real.rpow_le_rpow (law_nonneg s f x) (hlawc x) (by linarith)) (law_nonneg s f x)
      _ = (c / s.card) ^ (q - 1) := by rw [← sum_mul, sum_law s hs f, one_mul]
  unfold lpNorm
  calc (∑ x ∈ s.image f, law s f x ^ q) ^ (1 / q) ≤ ((c / s.card) ^ (q - 1)) ^ (1 / q) :=
        Real.rpow_le_rpow (sum_nonneg (fun x _ => Real.rpow_nonneg (law_nonneg s f x) _)) hsum
          (by have : 0 < q := by linarith
              positivity)
    _ = _ := by rw [← Real.rpow_mul (by positivity), exp_eq q hq]

lemma lp_lower {β : Type*} (s : Finset β) (hs : s.Nonempty) (f : β → ℕ) (n : ℝ)
    (hn : ((s.image f).card : ℝ) ≤ n) (q : ℝ) (hq : 1 < q) :
    (1 / n) ^ (1 / (q / (q - 1))) ≤ lpNorm s f q := by
  set I := s.image f with hIdef
  have hI : (0 : ℝ) < I.card := by exact_mod_cast (hs.image f).card_pos
  have hn0 : 0 < n := lt_of_lt_of_le hI hn
  have hm := Real.rpow_arith_mean_le_arith_mean_rpow I (fun _ => 1 / (I.card : ℝ)) (law s f)
    (fun _ _ => by positivity) (by rw [sum_const, nsmul_eq_mul]; field_simp)
    (fun x _ => law_nonneg s f x) hq.le
  rw [← mul_sum, ← mul_sum, hIdef, sum_law s hs f, mul_one, ← hIdef] at hm
  have hq0 : 0 < q := by linarith
  have h2 : (1 / (I.card : ℝ)) ^ (q - 1) ≤ ∑ x ∈ I, law s f x ^ q := by
    have e : (1 / (I.card : ℝ)) ^ q = (1 / (I.card : ℝ)) * (1 / (I.card : ℝ)) ^ (q - 1) := by
      rw [← Real.rpow_one_add' (by positivity) (by linarith)]; congr 1; ring
    rw [e] at hm
    exact le_of_mul_le_mul_left hm (by positivity)
  unfold lpNorm
  rw [← hIdef]
  have he : 0 ≤ 1 / (q / (q - 1)) := by
    have : 0 < q - 1 := by linarith
    positivity
  calc (1 / n) ^ (1 / (q / (q - 1))) ≤ (1 / (I.card : ℝ)) ^ (1 / (q / (q - 1))) :=
        Real.rpow_le_rpow (by positivity) (one_div_le_one_div_of_le hI hn) he
    _ = ((1 / (I.card : ℝ)) ^ (q - 1)) ^ (1 / q) := by
        rw [← Real.rpow_mul (by positivity), exp_eq q hq]
    _ ≤ _ := Real.rpow_le_rpow (by positivity) h2 (by positivity)

lemma renyi {β : Type*} (s : Finset β) (hs : s.Nonempty) (f : β → ℕ) (c : ℝ) (hc0 : 0 < c)
    (hc : ∀ x, ((s.filter fun b => f b = x).card : ℝ) ≤ c) (q : ℝ) (hq : 1 < q) (y : ℝ)
    (hy : (2 : ℝ) ^ y ≤ s.card / c) :
    y ≤ Real.logb 2 (lpNorm s f q ^ (-(q / (q - 1)))) := by
  have hsc : (0 : ℝ) < s.card := by exact_mod_cast hs.card_pos
  have hpos : 0 < lpNorm s f q := by
    have := lp_lower s hs f ((s.image f).card) le_rfl q hq
    have hI : (0 : ℝ) < (s.image f).card := by exact_mod_cast (hs.image f).card_pos
    exact lt_of_lt_of_le (by positivity) this
  have hU := lp_upper s hs f c hc q hq
  have hq' : 0 < q / (q - 1) := by
    have : 0 < q - 1 := by linarith
    have : 0 < q := by linarith
    positivity
  have h1 : ((c / s.card) ^ (1 / (q / (q - 1)))) ^ (-(q / (q - 1))) ≤
      lpNorm s f q ^ (-(q / (q - 1))) :=
    Real.rpow_le_rpow_of_nonpos hpos hU (by linarith)
  have hq1 : q - 1 ≠ 0 := by linarith
  rw [← Real.rpow_mul (by positivity), show 1 / (q / (q - 1)) * -(q / (q - 1)) = -1 by
    field_simp, Real.rpow_neg_one, inv_div] at h1
  rw [Real.le_logb_iff_rpow_le (by norm_num) (by positivity)]
  linarith



lemma two_rpow_le {y X : ℝ} (hX : 0 < X) (h : y * Real.log 2 ≤ Real.log X) :
    (2 : ℝ) ^ y ≤ X := by
  rw [Real.rpow_def_of_pos (by norm_num), ← Real.exp_log hX]
  exact Real.exp_le_exp.2 (by linarith [mul_comm y (Real.log 2)])

lemma log_succ_le (a : ℕ) :
    Real.log ((a : ℝ) + 1) ≤ 4 * Real.log 2 + ((a : ℝ) + 1) / 16 - 1 := by
  have h := Real.log_le_sub_one_of_pos (show (0 : ℝ) < ((a : ℝ) + 1) / 16 by positivity)
  rw [Real.log_div (by positivity) (by norm_num), show (16 : ℝ) = 2 ^ 4 by norm_num,
    Real.log_pow] at h
  push_cast at h
  linarith

lemma log_53 : 84 * Real.log 2 < 53 * Real.log 3 := by
  have := Real.log_lt_log (by positivity) (show (2 : ℝ) ^ 84 < 3 ^ 53 by norm_num)
  rw [Real.log_pow, Real.log_pow] at this
  push_cast at this
  linarith

lemma strip_facts (a K : ℕ) (ha : 16 ≤ a)
    (h1 : (4 : ℝ) / 7 < (K : ℝ) / ((a + a : ℕ) : ℝ))
    (h2 : (K : ℝ) / ((a + a : ℕ) : ℝ) < Real.logb 3 2) :
    8 * a < 7 * K ∧ 3 ^ K < 2 ^ (a + a) ∧ 11 * K < 14 * a := by
  have hA : (0 : ℝ) < ((a + a : ℕ) : ℝ) := by exact_mod_cast (show 0 < a + a by omega)
  rw [lt_div_iff₀ hA] at h1
  rw [div_lt_iff₀ hA, Real.logb] at h2
  have hl3 : 0 < Real.log 3 := Real.log_pos (by norm_num)
  have h2' : (K : ℝ) * Real.log 3 < ((a + a : ℕ) : ℝ) * Real.log 2 := by
    rw [div_mul_eq_mul_div, lt_div_iff₀ hl3] at h2; linarith
  have hD : 3 ^ K < 2 ^ (a + a) := by
    have : Real.log ((3 : ℝ) ^ K) < Real.log ((2 : ℝ) ^ (a + a)) := by
      rw [Real.log_pow, Real.log_pow]; exact_mod_cast h2'
    have := (Real.log_lt_log_iff (by positivity) (by positivity)).1 this
    exact_mod_cast this
  refine ⟨?_, hD, ?_⟩
  · have : (8 * a : ℝ) < 7 * K := by push_cast at h1; linarith
    exact_mod_cast this
  · have e1 : (3 ^ K) ^ 11 < (2 ^ (a + a)) ^ 11 := Nat.pow_lt_pow_left hD (by norm_num)
    have e2 : (2 ^ (a + a)) ^ 11 = (4 ^ 11) ^ a := by
      rw [← pow_mul, ← pow_mul, show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul]; ring_nf
    have e3 : (4 ^ 11) ^ a < (3 ^ 14) ^ a := Nat.pow_lt_pow_left (by norm_num) (by omega)
    have e4 : 3 ^ (K * 11) < 3 ^ (14 * a) := by
      rw [pow_mul, pow_mul]
      calc (3 ^ K) ^ 11 < (2 ^ (a + a)) ^ 11 := e1
        _ = (4 ^ 11) ^ a := e2
        _ < (3 ^ 14) ^ a := e3
    have := (pow_lt_pow_iff_right₀ (by norm_num : 1 < 3)).1 e4
    omega

lemma S_lt {a K Mx : ℕ} (w : Word (a + a)) (hw : wt w = K) (hD : 3 ^ K < 2 ^ (a + a))
    (hM : 22 * a ≤ 8 * Mx) : S w < 2 ^ Mx := by
  have hb := S_bound (a + a) w
  rw [hw] at hb
  have key : 3 ^ K * 2 ^ (a + a) < 2 ^ (K + Mx) := by
    have hl2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
    have hDr : (K : ℝ) * Real.log 3 < ((a + a : ℕ) : ℝ) * Real.log 2 := by
      have := Real.log_lt_log (by positivity)
        (show ((3 : ℝ) ^ K) < (2 : ℝ) ^ (a + a) by exact_mod_cast hD)
      rwa [Real.log_pow, Real.log_pow] at this
    have h35 : 5 * Real.log 3 ≤ 8 * Real.log 2 := by
      have := Real.log_le_log (by positivity) (show ((3 : ℝ) ^ 5) ≤ (2 : ℝ) ^ 8 by norm_num)
      rw [Real.log_pow, Real.log_pow] at this; push_cast at this; linarith
    have hMr : (22 * a : ℝ) ≤ 8 * Mx := by exact_mod_cast hM
    have hK0 : (0 : ℝ) ≤ K := Nat.cast_nonneg K
    have p1 := mul_le_mul_of_nonneg_left h35 hK0
    have p2 := mul_le_mul_of_nonneg_right hMr hl2.le
    have : Real.log ((3 : ℝ) ^ K * 2 ^ (a + a)) < Real.log ((2 : ℝ) ^ (K + Mx)) := by
      rw [Real.log_mul (by positivity) (by positivity), Real.log_pow, Real.log_pow,
        Real.log_pow]
      push_cast at hDr ⊢
      nlinarith
    have := (Real.log_lt_log_iff (by positivity) (by positivity)).1 this
    exact_mod_cast this
  have h2 : 2 ^ K * (S w + 2 ^ (a + a)) < 2 ^ K * 2 ^ Mx := by
    calc _ ≤ 2 ^ (a + a) * 3 ^ K := hb
      _ = 3 ^ K * 2 ^ (a + a) := mul_comm _ _
      _ < 2 ^ (K + Mx) := key
      _ = _ := pow_add _ _ _
  exact lt_of_le_of_lt (Nat.le_add_right _ _) (Nat.lt_of_mul_lt_mul_left h2)

lemma mem_P {a j K : ℕ} {uv : Word a × Word a} :
    uv ∈ half a j ×ˢ half a (K - j) ↔ wt uv.1 = j ∧ wt uv.2 = K - j := by
  simp [half, mem_product, mem_filter]

lemma Z_fiber (a j K r : ℕ) (hj : j ≤ K) (x : ℕ) :
    ((half a j ×ˢ half a (K - j)).filter fun uv => S (cat uv.1 uv.2) / 2 ^ r = x).card
      ≤ 2 ^ r := by
  have h := card_le_card_of_injOn (fun uv : Word a × Word a => S (cat uv.1 uv.2))
    (s := (half a j ×ˢ half a (K - j)).filter fun uv => S (cat uv.1 uv.2) / 2 ^ r = x)
    (t := Ico (x * 2 ^ r) (x * 2 ^ r + 2 ^ r)) ?_ ?_
  · rwa [Nat.card_Ico, Nat.add_sub_cancel_left] at h
  · intro uv huv
    dsimp only
    rw [mem_coe, mem_filter] at huv
    rw [mem_coe, mem_Ico]
    have h1 := Nat.div_add_mod (S (cat uv.1 uv.2)) (2 ^ r)
    have h2 := Nat.mod_lt (S (cat uv.1 uv.2)) (show 0 < 2 ^ r by positivity)
    rw [huv.2, mul_comm (2 ^ r) x] at h1
    constructor <;> omega
  · intro p hp p' hp' hpp
    rw [mem_coe, mem_filter, mem_P] at hp hp'
    have hw : wt (cat p.1 p.2) = wt (cat p'.1 p'.2) := by rw [wt_cat, wt_cat]; omega
    have := S_inj _ _ _ hw hpp
    have e1 := congrArg lft this
    have e2 := congrArg rgt this
    rw [lft_cat, lft_cat] at e1
    rw [rgt_cat, rgt_cat] at e2
    exact Prod.ext e1 e2

lemma X0_fiber (a j K α : ℕ) (hα : 0 < α) (x : ℕ) :
    ((half a j ×ˢ half a (K - j)).filter fun uv => α * S uv.1 / 2 ^ a = x).card ≤
      (2 ^ a / α + 2) * a.choose (K - j) := by
  have hsub : ((half a j ×ˢ half a (K - j)).filter fun uv => α * S uv.1 / 2 ^ a = x) ⊆
      ((half a j).filter fun u => α * S u / 2 ^ a = x) ×ˢ half a (K - j) := by
    intro uv huv
    rw [mem_filter, mem_product] at huv
    rw [mem_product, mem_filter]
    exact ⟨⟨huv.1.1, huv.2⟩, huv.1.2⟩
  have hU : ((half a j).filter fun u => α * S u / 2 ^ a = x).card ≤ 2 ^ a / α + 2 := by
    have h := card_le_card_of_injOn (fun u : Word a => S u)
      (s := (half a j).filter fun u => α * S u / 2 ^ a = x)
      (t := Ico (x * 2 ^ a / α) (x * 2 ^ a / α + 2 ^ a / α + 2)) ?_ ?_
    · rwa [Nat.card_Ico, add_assoc, Nat.add_sub_cancel_left] at h
    · intro u hu
      dsimp only
      rw [mem_coe, mem_filter] at hu
      rw [mem_coe, mem_Ico]
      have h1 := Nat.div_add_mod (α * S u) (2 ^ a)
      have h2 := Nat.mod_lt (α * S u) (show 0 < 2 ^ a by positivity)
      rw [hu.2, mul_comm (2 ^ a) x] at h1
      have h3 := Nat.div_add_mod (x * 2 ^ a) α
      have h4 := Nat.mod_lt (x * 2 ^ a) hα
      have h5 := Nat.div_add_mod (2 ^ a) α
      have h6 := Nat.mod_lt (2 ^ a) hα
      constructor
      · apply Nat.div_le_of_le_mul; omega
      · by_contra hcon
        push Not at hcon
        have := Nat.mul_le_mul_left α hcon
        rw [mul_add, mul_add] at this
        omega
    · intro u hu u' hu' huu
      rw [mem_coe, mem_filter, half, mem_filter] at hu hu'
      exact S_inj _ _ _ (by rw [hu.1.2, hu'.1.2]) huu
  calc _ ≤ _ := card_le_card hsub
    _ = _ := card_product _ _
    _ ≤ _ := by rw [card_half]; exact Nat.mul_le_mul_right _ hU

lemma Y0_fiber (a j K x : ℕ) :
    ((half a j ×ˢ half a (K - j)).filter fun uv => S uv.2 = x).card ≤ a.choose j := by
  have hsub : ((half a j ×ˢ half a (K - j)).filter fun uv => S uv.2 = x) ⊆
      half a j ×ˢ ((half a (K - j)).filter fun v => S v = x) := by
    intro uv huv
    rw [mem_filter, mem_product] at huv
    rw [mem_product, mem_filter]
    exact ⟨huv.1.1, huv.1.2, huv.2⟩
  have hV : ((half a (K - j)).filter fun v => S v = x).card ≤ 1 := by
    rw [card_le_one]
    intro v hv v' hv'
    rw [mem_filter, half, mem_filter] at hv hv'
    exact S_inj _ _ _ (by rw [hv.1.2, hv'.1.2]) (by rw [hv.2, hv'.2])
  calc _ ≤ _ := card_le_card hsub
    _ = _ := card_product _ _
    _ ≤ _ := by rw [card_half]; simpa using Nat.mul_le_mul_left (a.choose j) hV

lemma image_fst_le {a j K : ℕ} (g : Word a → ℕ) :
    ((half a j ×ˢ half a (K - j)).image fun uv => g uv.1).card ≤ a.choose j := by
  rw [← card_half]
  calc _ ≤ ((half a j).image g).card := card_le_card (by
        intro y hy
        rw [mem_image] at hy ⊢
        obtain ⟨uv, huv, rfl⟩ := hy
        exact ⟨uv.1, (mem_product.1 huv).1, rfl⟩)
    _ ≤ _ := card_image_le

lemma image_snd_le {a j K : ℕ} (g : Word a → ℕ) :
    ((half a j ×ˢ half a (K - j)).image fun uv => g uv.2).card ≤ a.choose (K - j) := by
  rw [← card_half]
  calc _ ≤ ((half a (K - j)).image g).card := card_le_card (by
        intro y hy
        rw [mem_image] at hy ⊢
        obtain ⟨uv, huv, rfl⟩ := hy
        exact ⟨uv.2, (mem_product.1 huv).2, rfl⟩)
    _ ≤ _ := card_image_le

lemma K1 (a t i : ℕ) (ha : 1 ≤ a) (ht : 2 * t ≤ a) (h1 : a ≤ 2 * i) (h2 : 3 * i ≤ 2 * a) :
    ((2 ^ t : ℕ) : ℝ) * (2 : ℝ) ^ (((a + a : ℕ) : ℝ) / 5) ≤ ((a : ℝ) + 1) * a.choose i := by
  have hE := entropy a i ha h1 h2
  have h53 := log_53
  have hC : (0 : ℝ) < a.choose i := by exact_mod_cast Nat.choose_pos (by omega)
  have e : ((2 ^ t : ℕ) : ℝ) * (2 : ℝ) ^ (((a + a : ℕ) : ℝ) / 5) =
      (2 : ℝ) ^ ((t : ℝ) + ((a + a : ℕ) : ℝ) / 5) := by
    rw [Real.rpow_add (by norm_num), Real.rpow_natCast]; push_cast; ring
  rw [e]
  apply two_rpow_le (by positivity)
  have htr : (2 * t : ℝ) ≤ a := by exact_mod_cast ht
  have hl2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have ha0 : (0 : ℝ) ≤ a := Nat.cast_nonneg a
  push_cast
  nlinarith [mul_le_mul_of_nonneg_right htr hl2.le, mul_le_mul_of_nonneg_left h53.le ha0,
    mul_nonneg ha0 hl2.le]


set_option maxHeartbeats 4000000 in
theorem part5 (a K : ℕ) (ha : 1 ≤ a) (hK : 1 ≤ K) (hKa : K ≤ a + a) :
    let j := K / 2
    let Nu := a.choose j
    let Nv := a.choose (K - j)
    ((4 : ℝ) / 7 < (K : ℝ) / ((a + a : ℕ) : ℝ) → (K : ℝ) / ((a + a : ℕ) : ℝ) < Real.logb 3 2 →
      32 ≤ a + a →
      let α := 3 ^ (K - j)
      let t := (a + a) / 4
      let W := 2 ^ t
      let M := ⌈(11 * ((a + a : ℕ) : ℝ)) / 8⌉₊
      let P := half a j ×ˢ half a (K - j)
      let X : Word a × Word a → ℕ := fun uv => α * S uv.1 / W
      let Y : Word a × Word a → ℕ := fun uv => 2 ^ (a - t) * S uv.2
      let Z : Word a × Word a → ℕ := fun uv => S (cat uv.1 uv.2) / W
      (∀ uv ∈ P, Z uv = X uv + Y uv ∧ X uv < 2 ^ (M - t) ∧ Y uv < 2 ^ (M - t) ∧
        Z uv < 2 ^ (M - t) ∧ α * S uv.1 < 2 ^ M ∧ 2 ^ a * S uv.2 < 2 ^ M ∧
        S (cat uv.1 uv.2) < 2 ^ M) ∧
      (∀ q : ℝ, 1 < q →
        lpNorm P Z q ≤ ((W : ℝ) / ((Nu : ℝ) * Nv)) ^ (1 / (q / (q - 1))) ∧
        ((W : ℝ) / ((Nu : ℝ) * Nv)) ^ (1 / (q / (q - 1))) ≤
          ((a : ℝ) + 1) ^ (1 / (q / (q - 1))) *
          (2 : ℝ) ^ (-((a + a : ℕ) : ℝ) / (5 * (q / (q - 1)))) *
          min (lpNorm P X q) (lpNorm P Y q)) ∧
      (∀ B : ℕ, 1 ≤ B → max 128 (8 * B) ≤ a + a →
        let m := B * ⌈((⌈(7 * ((a + a : ℕ) : ℝ)) / 8⌉₊ : ℕ) : ℝ) / B⌉₊
        let X0 : Word a × Word a → ℕ := fun uv => α * S uv.1 / 2 ^ a
        let Y0 : Word a × Word a → ℕ := fun uv => S uv.2
        (∀ q : ℝ, 1 < q →
          (m : ℝ) / 4 ≤ Real.logb 2 (lpNorm P X0 q ^ (-(q / (q - 1)))) ∧
          (m : ℝ) / 4 ≤ Real.logb 2 (lpNorm P Y0 q ^ (-(q / (q - 1))))) ∧
        ∀ uv ∈ P, α * S uv.1 < 2 ^ (a + m) ∧ 2 ^ a * S uv.2 < 2 ^ (a + m) ∧
          S (cat uv.1 uv.2) < 2 ^ (a + m) ∧ X0 uv < 2 ^ m ∧ Y0 uv < 2 ^ m ∧
          X0 uv + Y0 uv < 2 ^ m)) := by
  intro j Nu Nv h47 hlog h32 α t W M P X Y Z
  have hjdef : j = K / 2 := rfl
  have ha16 : 16 ≤ a := by omega
  obtain ⟨hF1, hD, hF3⟩ := strip_facts a K ha16 h47 hlog
  have hj : j ≤ K := by omega
  have hu1 : a ≤ 2 * j := by omega
  have hu2 : 3 * j ≤ 2 * a := by omega
  have hv1 : a ≤ 2 * (K - j) := by omega
  have hv2 : 3 * (K - j) ≤ 2 * a := by omega
  have hNu : 0 < Nu := Nat.choose_pos (by omega)
  have hNv : 0 < Nv := Nat.choose_pos (by omega)
  have hPc : P.card = Nu * Nv := by
    show (half a j ×ˢ half a (K - j)).card = a.choose j * a.choose (K - j)
    rw [card_product, card_half, card_half]
  have hPne : P.Nonempty := by rw [← card_pos, hPc]; positivity
  have hcatS : ∀ uv ∈ P, S (cat uv.1 uv.2) = α * S uv.1 + 2 ^ a * S uv.2 := by
    intro uv huv
    have := mem_P.1 huv
    rw [S_cat, this.2]
  have hcatw : ∀ uv ∈ P, wt (cat uv.1 uv.2) = K := by
    intro uv huv
    have := mem_P.1 huv
    rw [wt_cat, this.1, this.2]; omega
  have ht : t ≤ a := by show (a + a) / 4 ≤ a; omega
  have ht2 : 2 * t ≤ a := by show 2 * ((a + a) / 4) ≤ a; omega
  refine ⟨?_, ?_, ?_⟩
  · intro uv huv
    have hM : 22 * a ≤ 8 * M := by
      have : (11 * ((a + a : ℕ) : ℝ)) / 8 ≤ (M : ℝ) := Nat.le_ceil _
      have h' : (22 * a : ℝ) ≤ 8 * M := by push_cast at this; linarith
      exact_mod_cast h'
    have hS := S_lt (cat uv.1 uv.2) (hcatw uv huv) hD hM
    have htM : t ≤ M := by omega
    have hsplit : (2 : ℕ) ^ a = 2 ^ t * 2 ^ (a - t) := by
      rw [← pow_add, Nat.add_sub_cancel' ht]
    have hZ : Z uv = X uv + Y uv := by
      show S (cat uv.1 uv.2) / 2 ^ t = α * S uv.1 / 2 ^ t + 2 ^ (a - t) * S uv.2
      rw [hcatS uv huv, hsplit, mul_assoc, Nat.add_mul_div_left _ _ (by positivity)]
    have hZlt : Z uv < 2 ^ (M - t) := by
      show S (cat uv.1 uv.2) / 2 ^ t < 2 ^ (M - t)
      rw [Nat.div_lt_iff_lt_mul (by positivity), ← pow_add, Nat.sub_add_cancel htM]
      exact hS
    have e := hcatS uv huv
    refine ⟨hZ, by omega, by omega, hZlt, by omega, by omega, hS⟩
  · intro q hq
    have hq1 : 0 < q - 1 := by linarith
    have hq0 : 0 < q := by linarith
    have he0 : 0 ≤ 1 / (q / (q - 1)) := (one_div_pos.2 (div_pos hq0 hq1)).le
    have hZf : ∀ x, ((P.filter fun uv => Z uv = x).card : ℝ) ≤ (W : ℝ) := by
      intro x; exact_mod_cast Z_fiber a j K t hj x
    have hup := lp_upper P hPne Z W hZf q hq
    rw [hPc] at hup
    push_cast at hup
    refine ⟨hup, ?_⟩
    have hX := lp_lower P hPne X Nu
      (by exact_mod_cast image_fst_le (j := j) (K := K) (fun u => α * S u / W)) q hq
    have hY := lp_lower P hPne Y Nv
      (by exact_mod_cast image_snd_le (j := j) (K := K) (fun v => 2 ^ (a - t) * S v)) q hq
    have h2e : (2 : ℝ) ^ (-((a + a : ℕ) : ℝ) / (5 * (q / (q - 1)))) =
        ((2 : ℝ) ^ (-(((a + a : ℕ) : ℝ) / 5))) ^ (1 / (q / (q - 1))) := by
      rw [← Real.rpow_mul (by norm_num)]
      congr 1
      have : q - 1 ≠ 0 := hq1.ne'
      have : q ≠ 0 := hq0.ne'
      field_simp
    rw [h2e, ← Real.mul_rpow (by positivity) (by positivity),
      mul_min_of_nonneg _ _ (by positivity)]
    have kU := K1 a t j ha ht2 hu1 hu2
    have kV := K1 a t (K - j) ha ht2 hv1 hv2
    set A : ℝ := (2 : ℝ) ^ (((a + a : ℕ) : ℝ) / 5) with hA
    have hApos : 0 < A := by positivity
    have hneg : (2 : ℝ) ^ (-(((a + a : ℕ) : ℝ) / 5)) = A⁻¹ := by
      rw [Real.rpow_neg (by norm_num)]
    rw [hneg]
    have hNur : (0 : ℝ) < Nu := by exact_mod_cast hNu
    have hNvr : (0 : ℝ) < Nv := by exact_mod_cast hNv
    have hWc : ((W : ℕ) : ℝ) = ((2 ^ t : ℕ) : ℝ) := rfl
    apply le_min
    · calc ((W : ℝ) / ((Nu : ℝ) * Nv)) ^ (1 / (q / (q - 1)))
          ≤ (((a : ℝ) + 1) * A⁻¹ * (1 / Nu)) ^ (1 / (q / (q - 1))) := by
            apply Real.rpow_le_rpow (by positivity) _ he0
            rw [show ((a : ℝ) + 1) * A⁻¹ * (1 / Nu) = ((a : ℝ) + 1) / (A * Nu) by
              field_simp, div_le_div_iff₀ (by positivity) (by positivity)]
            rw [hWc]
            nlinarith [mul_le_mul_of_nonneg_right kV hNur.le]
        _ = (((a : ℝ) + 1) * A⁻¹) ^ (1 / (q / (q - 1))) * (1 / (Nu : ℝ)) ^ (1 / (q / (q - 1))) :=
            Real.mul_rpow (by positivity) (by positivity)
        _ ≤ _ := mul_le_mul_of_nonneg_left hX (by positivity)
    · calc ((W : ℝ) / ((Nu : ℝ) * Nv)) ^ (1 / (q / (q - 1)))
          ≤ (((a : ℝ) + 1) * A⁻¹ * (1 / Nv)) ^ (1 / (q / (q - 1))) := by
            apply Real.rpow_le_rpow (by positivity) _ he0
            rw [show ((a : ℝ) + 1) * A⁻¹ * (1 / Nv) = ((a : ℝ) + 1) / (A * Nv) by
              field_simp, div_le_div_iff₀ (by positivity) (by positivity)]
            rw [hWc]
            nlinarith [mul_le_mul_of_nonneg_right kU hNvr.le]
        _ = (((a : ℝ) + 1) * A⁻¹) ^ (1 / (q / (q - 1))) * (1 / (Nv : ℝ)) ^ (1 / (q / (q - 1))) :=
            Real.mul_rpow (by positivity) (by positivity)
        _ ≤ _ := mul_le_mul_of_nonneg_left hY (by positivity)
  · intro B hB hBa m X0 Y0
    obtain ⟨c, hcdef⟩ : ∃ c, c = ⌈(7 * ((a + a : ℕ) : ℝ)) / 8⌉₊ := ⟨_, rfl⟩
    have hmdef : m = B * ⌈(c : ℝ) / B⌉₊ := by rw [hcdef]
    have hc2 : (c : ℝ) < 7 * ((a + a : ℕ) : ℝ) / 8 + 1 := by
      rw [hcdef]; exact Nat.ceil_lt_add_one (by positivity)
    have hc1 : 14 * a ≤ 8 * c := by
      have : (7 * ((a + a : ℕ) : ℝ)) / 8 ≤ (c : ℝ) := by rw [hcdef]; exact Nat.le_ceil _
      have h' : (14 * a : ℝ) ≤ 8 * c := by push_cast at this; linarith
      exact_mod_cast h'
    have hBr : (0 : ℝ) < B := by exact_mod_cast hB
    have hm1 : c ≤ m := by
      have h := Nat.le_ceil ((c : ℝ) / B)
      have : (c : ℝ) ≤ B * ⌈(c : ℝ) / B⌉₊ := by rw [div_le_iff₀ hBr] at h; linarith
      rw [hmdef]; exact_mod_cast this
    have hm2 : (m : ℝ) < c + B := by
      have h := Nat.ceil_lt_add_one (show 0 ≤ (c : ℝ) / B by positivity)
      rw [hmdef]; push_cast
      have := mul_lt_mul_of_pos_left h hBr
      rw [mul_add, mul_div_cancel₀ _ hBr.ne', mul_one] at this
      exact this
    have h8B : 8 * B ≤ a + a := le_trans (le_max_right _ _) hBa
    have ha64 : 64 ≤ a := by have := le_trans (le_max_left _ _) hBa; omega
    have hm3 : m ≤ a + a := by
      have h8 : (8 * B : ℝ) ≤ a + a := by exact_mod_cast h8B
      have : (m : ℝ) < a + a + 1 := by push_cast at hc2; linarith
      have : m < a + a + 1 := by exact_mod_cast this
      omega
    have hm4 : 14 * a ≤ 8 * m := by omega
    have hl2 := Real.log_two_gt_d9
    have hl2' := Real.log_two_lt_d9
    have h53 := log_53
    have hls := log_succ_le a
    have haR : (64 : ℝ) ≤ a := by exact_mod_cast ha64
    have hmR : (m : ℝ) ≤ a + a := by exact_mod_cast hm3
    have hNur : (0 : ℝ) < Nu := by exact_mod_cast hNu
    have hNvr : (0 : ℝ) < Nv := by exact_mod_cast hNv
    have hEu := entropy a j ha hu1 hu2
    have hEv := entropy a (K - j) ha hv1 hv2
    rw [Real.log_mul (by positivity) (by positivity)] at hEu hEv
    have hG : (2 : ℝ) ^ ((m : ℝ) / 4) ≤ (2 : ℝ) ^ ((a : ℝ) / 2) :=
      Real.rpow_le_rpow_of_exponent_le (by norm_num) (by linarith)
    have hGpos : (0 : ℝ) < (2 : ℝ) ^ ((a : ℝ) / 2) := by positivity
    have hprodU := mul_le_mul_of_nonneg_left h53.le (Nat.cast_nonneg (α := ℝ) a)
    have hprodA := mul_le_mul_of_nonneg_left hl2.le (Nat.cast_nonneg (α := ℝ) a)
    have RV : (2 : ℝ) ^ ((a : ℝ) / 2) ≤ Nv := by
      apply two_rpow_le hNvr
      linarith
    have RU2 : (2 : ℝ) ^ ((a : ℝ) / 2 + 2) ≤ Nu := by
      apply two_rpow_le hNur
      linarith
    have hKj : (4 * a : ℝ) ≤ 7 * ((K - j : ℕ) : ℝ) := by
      exact_mod_cast (show 4 * a ≤ 7 * (K - j) by omega)
    have hl3pos : (0 : ℝ) < Real.log 3 := Real.log_pos (by norm_num)
    have hprodK := mul_le_mul_of_nonneg_right hKj hl3pos.le
    have hαr : ((α : ℕ) : ℝ) = (3 : ℝ) ^ (K - j) := by
      show ((3 ^ (K - j) : ℕ) : ℝ) = (3 : ℝ) ^ (K - j)
      norm_num
    have hαpos : (0 : ℝ) < (α : ℝ) := by rw [hαr]; positivity
    have RU1 : (2 : ℝ) ^ ((a : ℝ) / 2 + a + 1) ≤ (α : ℝ) * Nu := by
      apply two_rpow_le (by positivity)
      rw [Real.log_mul hαpos.ne' hNur.ne', hαr, Real.log_pow]
      linarith
    refine ⟨?_, ?_⟩
    · intro q hq
      constructor
      · have hα : 0 < α := by positivity
        have hfib : ∀ x, ((P.filter fun uv => X0 uv = x).card : ℝ) ≤
            ((2 ^ a / α + 2 : ℕ) : ℝ) * Nv := by
          intro x; exact_mod_cast X0_fiber a j K α hα x
        apply renyi P hPne X0 _ (by positivity) hfib q hq
        rw [hPc, le_div_iff₀ (by positivity)]
        push_cast
        have hr : (((2 ^ a / α : ℕ)) : ℝ) ≤ (2 : ℝ) ^ a / α := by
          have := Nat.cast_div_le (m := 2 ^ a) (n := α) (α := ℝ)
          push_cast at this
          exact this
        have hr0 : (0 : ℝ) ≤ ((2 ^ a / α : ℕ) : ℝ) := Nat.cast_nonneg _
        have e1 : (2 : ℝ) ^ ((a : ℝ) / 2 + a + 1) = 2 ^ ((a : ℝ) / 2) * 2 ^ a * 2 := by
          rw [Real.rpow_add (by norm_num), Real.rpow_add (by norm_num), Real.rpow_natCast,
            Real.rpow_one]
        have e2 : (2 : ℝ) ^ ((a : ℝ) / 2 + 2) = 2 ^ ((a : ℝ) / 2) * 4 := by
          rw [Real.rpow_add (by norm_num)]; norm_num
        rw [e1] at RU1
        rw [e2] at RU2
        have T1 : 2 ^ ((a : ℝ) / 2) * ((2 : ℝ) ^ a / α) ≤ Nu / 2 := by
          rw [mul_div_assoc', div_le_div_iff₀ hαpos (by norm_num)]; linarith
        have key : (2 : ℝ) ^ ((m : ℝ) / 4) * (((2 ^ a / α : ℕ) : ℝ) + 2) ≤ Nu := by
          calc (2 : ℝ) ^ ((m : ℝ) / 4) * (((2 ^ a / α : ℕ) : ℝ) + 2)
              ≤ 2 ^ ((a : ℝ) / 2) * (((2 ^ a / α : ℕ) : ℝ) + 2) :=
                mul_le_mul_of_nonneg_right hG (by positivity)
            _ ≤ 2 ^ ((a : ℝ) / 2) * ((2 : ℝ) ^ a / α + 2) :=
                mul_le_mul_of_nonneg_left (by linarith) hGpos.le
            _ = 2 ^ ((a : ℝ) / 2) * ((2 : ℝ) ^ a / α) + 2 * 2 ^ ((a : ℝ) / 2) := by ring
            _ ≤ Nu := by linarith
        linarith [mul_le_mul_of_nonneg_right key hNvr.le]
      · have hfib : ∀ x, ((P.filter fun uv => Y0 uv = x).card : ℝ) ≤ (Nu : ℝ) := by
          intro x; exact_mod_cast Y0_fiber a j K x
        apply renyi P hPne Y0 _ hNur hfib q hq
        rw [hPc]
        push_cast
        rw [mul_div_cancel_left₀ _ hNur.ne']
        exact hG.trans RV
    · intro uv huv
      have hS := S_lt (cat uv.1 uv.2) (hcatw uv huv) hD (show 22 * a ≤ 8 * (a + m) by omega)
      have e := hcatS uv huv
      have hsum : X0 uv + Y0 uv = S (cat uv.1 uv.2) / 2 ^ a := by
        show α * S uv.1 / 2 ^ a + S uv.2 = _
        rw [e, Nat.add_mul_div_left _ _ (by positivity)]
      have hlt : S (cat uv.1 uv.2) / 2 ^ a < 2 ^ m := by
        rw [Nat.div_lt_iff_lt_mul (by positivity), ← pow_add, add_comm m a]; exact hS
      refine ⟨by omega, by omega, hS, by omega, by omega, by omega⟩

theorem claim : statement := by
  intro a K ha hK hKa
  obtain ⟨h1, h2, h3, h4⟩ := part14 a K ha hK hKa
  exact ⟨h1, h2, h3, h4, part5 a K ha hK hKa⟩

end Collatz.L889
