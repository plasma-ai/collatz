/-
Collatz/G0Cycles/L891_ThinBalancedFiberFlatteningBound/Proof.lean -- proof of
claim L891.

Wiki claim: wiki/theory/g0_cycles/L891_thin_balanced_fiber_flattening_bound
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Word calculus: the one-step laws for weight and carry under `Fin.cons`
  (`wt_cons`, `S_cons`), the carry bound `S_bound` (all ones moved to the
  right), injectivity of the carry at fixed weight by parity and halving
  (`S_inj`), the balanced carry identity `S(uv) = 3^wt(v) S(u) + 2^a S(v)`
  (`S_append`), and the fixed-weight count `card_half`.
* Atoms: `alpha = 3^(12n-1) > 2^(12n) = W` (`W_lt_alpha`) makes the
  quotient `floor(alpha s / W)` strictly increasing in `s`
  (`floor_strict`), so `X` is injective on its half-words (`X_inj`); `Y`
  is injective by `S_inj`. On the product space the laws of `X` and `Y`
  are the laws of their factors (`image_prod_fst`, `law_prod_fst` and the
  `snd` twins), uniform on `binom(12n,2n+1)` and `12n` atoms
  (`law_inj`, `choose_gt_one`).
* Quotient and grid: the carry identity gives `floor(S(uv)/W) = X + Y`
  (`Z_eq`), and `S_bound` with `3^14 < 2^23` gives `S(uv) < 2^(33n)`
  (`S_cat_lt`), hence `X + Y < 2^(21n)` (`sum_lt`). The conductor bound
  uses `3^15 < 2^24` (`conductor`).
* Convolution lower bound: the uniform factor has norm
  `||law(X)||_q = (1/binom)^(1/q')` (`lp_uniform`), and the power-mean
  lower bound `lp_lower` on the pair space (the instance of the prose's
  positivity inequality (3) for these uniform factor laws) gives
  `||law(X+Y)||_q >= (1/(12n binom))^(1/q') = (12n)^(-1/q') ||law(X)||_q`
  (`conv_lower`).
* Threshold: for `n >= 16` and `sqrt n >= 4/(21 epsilon q')`,
  `12n < 16^floor(sqrt n) <= 2^(21 epsilon q' n)` (`twelve_lt_sixteen`,
  `key_exp`), so `(12n)^(-1/q') > 2^(-21 epsilon n)` and the proposed
  bound fails (`explicit`); multiples `n = B * N` of any block length
  give the cofinal failures (`no_uniform`).
-/
import Collatz.G0Cycles.L891_ThinBalancedFiberFlatteningBound.Statement

namespace Collatz.L891

open Finset

/-! ### Word calculus -/

lemma wt_cons {n : ℕ} (b : Bool) (w : Word n) :
    wt (Fin.cons b w : Word (n+1)) = (if b = true then 1 else 0) + wt w := by
  simp only [wt, Fin.sum_univ_succ, Fin.cons_zero, Fin.cons_succ]

lemma S_cons {n : ℕ} (b : Bool) (w : Word n) :
    S (Fin.cons b w : Word (n+1)) = (if b = true then 3 ^ wt w else 0) + 2 * S w := by
  simp only [S, wt, Fin.sum_univ_succ, Fin.cons_zero, Fin.cons_succ, Fin.val_zero, Fin.val_succ,
    pow_zero, one_mul, false_and, ite_false, zero_add, Fin.succ_pos, true_and,
    Fin.succ_lt_succ_iff, Fin.not_lt_zero]
  congr 1
  rw [Finset.mul_sum]
  refine sum_congr rfl ?_
  intro x _
  split_ifs <;> ring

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
    · simp only [Bool.false_eq_true, ite_false, zero_add, pow_succ]
      nlinarith
    · simp only [ite_true, pow_succ, pow_add]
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
  rw [Fin.lt_def, Fin.lt_def, Fin.val_castAdd, Fin.val_castAdd]

lemma castAdd_lt_natAdd {m n : ℕ} (i : Fin m) (h : Fin n) :
    (Fin.castAdd n i < Fin.natAdd m h) := by
  simp [Fin.lt_def]; omega

lemma not_natAdd_lt_castAdd {m n : ℕ} (i : Fin n) (h : Fin m) :
    ¬ (Fin.natAdd m i < Fin.castAdd n h) := by
  simp [Fin.lt_def]; omega

lemma natAdd_lt_natAdd {m n : ℕ} (i h : Fin n) :
    (Fin.natAdd m i < Fin.natAdd m h) ↔ i < h := by
  rw [Fin.lt_def, Fin.lt_def, Fin.val_natAdd, Fin.val_natAdd]; omega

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
      false_and, ite_false, sum_const_zero, zero_add]
  simp only [e1, e2, Fin.append_left, Fin.append_right, Fin.val_castAdd, Fin.val_natAdd,
    Finset.mul_sum]
  congr 1
  · refine sum_congr rfl ?_
    intro x _
    split_ifs <;> ring
  · refine sum_congr rfl ?_
    intro x _
    split_ifs <;> ring

lemma wt_eq_card {L : ℕ} (w : Word L) : wt w = (univ.filter fun i => w i = true).card := by
  unfold wt; rw [card_filter]

lemma card_half (L k : ℕ) : (half L k).card = L.choose k := by
  classical
  have : (half L k).card = (powersetCard k (univ : Finset (Fin L))).card := by
    refine card_nbij' (fun w => univ.filter fun i => w i = true) (fun s i => decide (i ∈ s))
      ?_ ?_ ?_ ?_
    · intro w hw
      simp only [half, coe_filter, mem_univ, true_and, Set.mem_ofPred_eq, mem_coe] at hw ⊢
      rw [mem_powersetCard]
      exact ⟨subset_univ _, by rw [← wt_eq_card, hw]⟩
    · intro s hs
      simp only [mem_coe, mem_powersetCard] at hs
      simp only [half, coe_filter, mem_univ, true_and, Set.mem_ofPred_eq]
      rw [wt_eq_card]
      convert hs.2 using 2
      ext i; simp
    · intro w _; funext i; simp
    · intro s _; ext i; simp
  rw [this, card_powersetCard, card_univ, Fintype.card_fin]

lemma mem_half {L k : ℕ} {u : Word L} : u ∈ half L k ↔ wt u = k := by
  simp [half]

lemma half_nonempty {L k : ℕ} (hk : k ≤ L) : (half L k).Nonempty := by
  rw [← card_pos, card_half]; exact Nat.choose_pos hk

/-! ### Laws on a product space -/

lemma image_prod_fst {β γ : Type*} (s : Finset β) (t : Finset γ) (ht : t.Nonempty)
    (g : β → ℕ) : (s ×ˢ t).image (fun p => g p.1) = s.image g := by
  ext x
  simp only [mem_image, mem_product]
  constructor
  · rintro ⟨p, ⟨hp1, _⟩, rfl⟩; exact ⟨p.1, hp1, rfl⟩
  · rintro ⟨u, hu, rfl⟩; obtain ⟨v, hv⟩ := ht; exact ⟨(u, v), ⟨hu, hv⟩, rfl⟩

lemma image_prod_snd {β γ : Type*} (s : Finset β) (t : Finset γ) (hs : s.Nonempty)
    (g : γ → ℕ) : (s ×ˢ t).image (fun p => g p.2) = t.image g := by
  ext x
  simp only [mem_image, mem_product]
  constructor
  · rintro ⟨p, ⟨_, hp2⟩, rfl⟩; exact ⟨p.2, hp2, rfl⟩
  · rintro ⟨v, hv, rfl⟩; obtain ⟨u, hu⟩ := hs; exact ⟨(u, v), ⟨hu, hv⟩, rfl⟩

lemma law_prod_fst {β γ : Type*} (s : Finset β) (t : Finset γ) (ht : t.Nonempty)
    (g : β → ℕ) (x : ℕ) : law (s ×ˢ t) (fun p => g p.1) x = law s g x := by
  unfold law
  rw [filter_product_left (fun b => g b = x), card_product, card_product]
  have : (t.card : ℝ) ≠ 0 := by exact_mod_cast ht.card_pos.ne'
  push_cast
  rw [mul_div_mul_right _ _ this]

lemma law_prod_snd {β γ : Type*} (s : Finset β) (t : Finset γ) (hs : s.Nonempty)
    (g : γ → ℕ) (x : ℕ) : law (s ×ˢ t) (fun p => g p.2) x = law t g x := by
  unfold law
  rw [filter_product_right (fun b => g b = x), card_product, card_product]
  have : (s.card : ℝ) ≠ 0 := by exact_mod_cast hs.card_pos.ne'
  push_cast
  rw [mul_div_mul_left _ _ this]

lemma law_inj {β : Type*} (s : Finset β) (g : β → ℕ) (hg : Set.InjOn g s) (x : ℕ)
    (hx : x ∈ s.image g) : law s g x = 1 / s.card := by
  unfold law
  obtain ⟨u, hu, rfl⟩ := mem_image.1 hx
  have : (s.filter fun b => g b = g u) = {u} := by
    ext b
    simp only [mem_filter, mem_singleton]
    constructor
    · rintro ⟨hb, he⟩; exact hg hb hu he
    · rintro rfl; exact ⟨hu, rfl⟩
  rw [this, card_singleton, Nat.cast_one]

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

lemma lp_uniform {β : Type*} (s : Finset β) (f : β → ℕ) (c : ℕ) (hc : 0 < c)
    (hI : (s.image f).card = c) (hl : ∀ x ∈ s.image f, law s f x = 1 / (c : ℝ))
    (q : ℝ) (hq : 1 < q) : lpNorm s f q = (1 / (c : ℝ)) ^ (1 / (q / (q - 1))) := by
  unfold lpNorm
  rw [sum_congr rfl (fun x hx => by rw [hl x hx]), sum_const, hI, nsmul_eq_mul]
  have hc0 : (0 : ℝ) < c := by exact_mod_cast hc
  have e : (c : ℝ) * (1 / (c : ℝ)) ^ q = (1 / (c : ℝ)) ^ (q - 1) := by
    rw [Real.rpow_sub (by positivity), Real.rpow_one]
    field_simp
  rw [e, exp_eq q hq, Real.rpow_mul (by positivity)]

/-! ### The thin fiber -/

lemma W_pos (n : ℕ) : 0 < W n := by unfold W; positivity

lemma W_lt_alpha {n : ℕ} (hn : 1 ≤ n) : W n < alpha n := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  unfold W alpha
  rw [show 12 * (m + 1) - 1 = 11 + 12 * m by omega, show 12 * (m + 1) = 12 + 12 * m by ring,
    pow_add, pow_add, pow_mul, pow_mul]
  have h := Nat.pow_le_pow_left (show 2 ^ 12 ≤ 3 ^ 12 by norm_num) m
  have hp : 0 < (2 ^ 12) ^ m := by positivity
  calc 2 ^ 12 * (2 ^ 12) ^ m < 3 ^ 11 * (2 ^ 12) ^ m := Nat.mul_lt_mul_of_pos_right (by norm_num) hp
    _ ≤ 3 ^ 11 * (3 ^ 12) ^ m := Nat.mul_le_mul_left _ h

lemma floor_strict {α w s s' : ℕ} (hw : 0 < w) (hα : w < α) (h : s < s') :
    α * s / w < α * s' / w := by
  have h0 : α * (s + 1) ≤ α * s' := Nat.mul_le_mul_left α h
  have h1 : α * s + w ≤ α * s' := by rw [mul_add, mul_one] at h0; omega
  calc α * s / w < α * s / w + 1 := Nat.lt_succ_self _
    _ = (α * s + w) / w := (Nat.add_div_right _ hw).symm
    _ ≤ α * s' / w := Nat.div_le_div_right h1

lemma X_inj {n : ℕ} (hn : 1 ≤ n) :
    Set.InjOn (fun u : Word (12 * n) => alpha n * S u / W n) (half (12 * n) (2 * n + 1)) := by
  intro u hu u' hu' h
  rw [mem_coe, mem_half] at hu hu'
  simp only at h
  have hwt : wt u = wt u' := by rw [hu, hu']
  rcases lt_trichotomy (S u) (S u') with h1 | h1 | h1
  · exact absurd h (floor_strict (W_pos n) (W_lt_alpha hn) h1).ne
  · exact S_inj _ _ _ hwt h1
  · exact absurd h (floor_strict (W_pos n) (W_lt_alpha hn) h1).ne'

lemma Y_inj (n : ℕ) : Set.InjOn (fun v : Word (12 * n) => S v) (half (12 * n) (12 * n - 1)) := by
  intro v hv v' hv' h
  rw [mem_coe, mem_half] at hv hv'
  exact S_inj _ _ _ (by rw [hv, hv']) h

lemma choose_gt_one {n : ℕ} (hn : 1 ≤ n) : 1 < (12 * n).choose (2 * n + 1) := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  rw [show 12 * (m + 1) = (12 * m + 11) + 1 by ring, show 2 * (m + 1) + 1 = (2 * m + 2) + 1 by ring,
    Nat.choose_succ_succ]
  have h1 := Nat.choose_pos (show 2 * m + 2 ≤ 12 * m + 11 by omega)
  have h2 := Nat.choose_pos (show (2 * m + 2).succ ≤ 12 * m + 11 by omega)
  omega

lemma choose_right (n : ℕ) (hn : 1 ≤ n) : (12 * n).choose (12 * n - 1) = 12 * n := by
  rw [Nat.choose_symm (by omega : 1 ≤ 12 * n), Nat.choose_one_right]

lemma S_cat_eq {n : ℕ} (u v : Word (12 * n)) (hv : wt v = 12 * n - 1) :
    S (cat u v) = alpha n * S u + W n * S v := by
  unfold cat alpha W
  rw [S_append, hv]

lemma Z_eq {n : ℕ} (p : Word (12 * n) × Word (12 * n)) (hp : p ∈ pairs n) :
    S (cat p.1 p.2) / W n = X n p + Y n p := by
  rw [pairs, mem_product, mem_half, mem_half] at hp
  rw [S_cat_eq p.1 p.2 hp.2, Nat.add_mul_div_left _ _ (W_pos n)]
  rfl

lemma S_cat_lt {n : ℕ} (hn : 1 ≤ n) (p : Word (12 * n) × Word (12 * n)) (hp : p ∈ pairs n) :
    S (cat p.1 p.2) < 2 ^ M n := by
  rw [pairs, mem_product, mem_half, mem_half] at hp
  have hb := S_bound (12 * n + 12 * n) (cat p.1 p.2)
  have hw : wt (cat p.1 p.2) = 14 * n := by
    unfold cat; rw [wt_append, hp.1, hp.2]; omega
  rw [hw] at hb
  have h3 : 3 ^ (14 * n) < 2 ^ (23 * n) := by
    rw [pow_mul, pow_mul]
    exact Nat.pow_lt_pow_left (by norm_num) (by omega)
  have h4 : 2 ^ (12 * n + 12 * n) * 3 ^ (14 * n) < 2 ^ (14 * n) * 2 ^ (33 * n) := by
    calc 2 ^ (12 * n + 12 * n) * 3 ^ (14 * n) < 2 ^ (12 * n + 12 * n) * 2 ^ (23 * n) :=
          Nat.mul_lt_mul_of_pos_left h3 (by positivity)
      _ = 2 ^ (14 * n) * 2 ^ (33 * n) := by rw [← pow_add, ← pow_add]; ring_nf
  have h5 : 2 ^ (14 * n) * S (cat p.1 p.2) < 2 ^ (14 * n) * 2 ^ (33 * n) :=
    calc 2 ^ (14 * n) * S (cat p.1 p.2)
        ≤ 2 ^ (14 * n) * (S (cat p.1 p.2) + 2 ^ (12 * n + 12 * n)) :=
          Nat.mul_le_mul_left _ (Nat.le_add_right _ _)
      _ < _ := lt_of_le_of_lt hb h4
  unfold M
  exact Nat.lt_of_mul_lt_mul_left h5

lemma sum_lt {n : ℕ} (hn : 1 ≤ n) (p : Word (12 * n) × Word (12 * n)) (hp : p ∈ pairs n) :
    X n p + Y n p < 2 ^ (21 * n) := by
  rw [← Z_eq p hp, Nat.div_lt_iff_lt_mul (W_pos n)]
  have := S_cat_lt hn p hp
  unfold M at this
  unfold W
  rw [← pow_add]
  convert this using 2
  ring

lemma conductor {n : ℕ} (hn : 1 ≤ n) :
    (2 : ℤ) ^ (24 * n - 1) < 2 ^ (24 * n) - 3 ^ (14 * n) := by
  have h15 : 3 ^ (15 * n) < 2 ^ (24 * n) := by
    rw [pow_mul, pow_mul]
    exact Nat.pow_lt_pow_left (by norm_num) (by omega)
  have h3 : 3 ≤ 3 ^ n := by
    calc 3 = 3 ^ 1 := by norm_num
      _ ≤ 3 ^ n := Nat.pow_le_pow_right (by norm_num) hn
  have hsplit : 3 ^ (15 * n) = 3 ^ n * 3 ^ (14 * n) := by rw [← pow_add]; ring_nf
  have hkey : 3 * 3 ^ (14 * n) < 2 ^ (24 * n) := by
    calc 3 * 3 ^ (14 * n) ≤ 3 ^ n * 3 ^ (14 * n) := Nat.mul_le_mul_right _ h3
      _ = 3 ^ (15 * n) := hsplit.symm
      _ < _ := h15
  have h2 : (2 : ℤ) ^ (24 * n) = 2 * 2 ^ (24 * n - 1) := by
    rw [← pow_succ']; congr 1; omega
  have hkeyZ : (3 : ℤ) * 3 ^ (14 * n) < 2 ^ (24 * n) := by exact_mod_cast hkey
  have hpos : (0 : ℤ) < 2 ^ (24 * n - 1) := by positivity
  rw [h2] at hkeyZ ⊢
  linarith

lemma slope {n : ℕ} (hn : 1 ≤ n) : ((14 * n : ℕ) : ℚ) / ((24 * n : ℕ) : ℚ) = 7 / 12 := by
  have : (n : ℚ) ≠ 0 := by exact_mod_cast (show n ≠ 0 by omega)
  push_cast
  field_simp
  ring

lemma image_X (n : ℕ) (hn : 1 ≤ n) :
    (pairs n).image (X n) = (half (12 * n) (2 * n + 1)).image
      (fun u : Word (12 * n) => alpha n * S u / W n) :=
  image_prod_fst _ _ (half_nonempty (by omega)) (fun u : Word (12 * n) => alpha n * S u / W n)

lemma image_Y (n : ℕ) (hn : 1 ≤ n) :
    (pairs n).image (Y n) = (half (12 * n) (12 * n - 1)).image (fun v : Word (12 * n) => S v) :=
  image_prod_snd _ _ (half_nonempty (by omega)) (fun v : Word (12 * n) => S v)

lemma card_image_X {n : ℕ} (hn : 1 ≤ n) :
    ((pairs n).image (X n)).card = (12 * n).choose (2 * n + 1) := by
  rw [image_X n hn, card_image_of_injOn (X_inj hn), card_half]

lemma card_image_Y {n : ℕ} (hn : 1 ≤ n) : ((pairs n).image (Y n)).card = 12 * n := by
  rw [image_Y n hn, card_image_of_injOn (Y_inj n), card_half, choose_right n hn]

lemma law_X {n : ℕ} (hn : 1 ≤ n) (x : ℕ) (hx : x ∈ (pairs n).image (X n)) :
    law (pairs n) (X n) x = 1 / ((12 * n).choose (2 * n + 1) : ℝ) := by
  have e : law (pairs n) (X n) x = law (half (12 * n) (2 * n + 1))
      (fun u : Word (12 * n) => alpha n * S u / W n) x :=
    law_prod_fst _ _ (half_nonempty (by omega)) (fun u : Word (12 * n) => alpha n * S u / W n) x
  rw [image_X n hn] at hx
  rw [e, law_inj _ _ (X_inj hn) x hx, card_half]

lemma law_Y {n : ℕ} (hn : 1 ≤ n) (y : ℕ) (hy : y ∈ (pairs n).image (Y n)) :
    law (pairs n) (Y n) y = 1 / ((12 * n : ℕ) : ℝ) := by
  have e : law (pairs n) (Y n) y = law (half (12 * n) (12 * n - 1))
      (fun v : Word (12 * n) => S v) y :=
    law_prod_snd _ _ (half_nonempty (by omega)) (fun v : Word (12 * n) => S v) y
  rw [image_Y n hn] at hy
  rw [e, law_inj _ _ (Y_inj n) y hy, card_half, choose_right n hn]

lemma lp_X {n : ℕ} (hn : 1 ≤ n) (q : ℝ) (hq : 1 < q) :
    lpNorm (pairs n) (X n) q =
      (1 / ((12 * n).choose (2 * n + 1) : ℝ)) ^ (1 / (q / (q - 1))) :=
  lp_uniform _ _ _ (by have := choose_gt_one hn; omega) (card_image_X hn) (law_X hn) q hq

lemma card_pairs {n : ℕ} (hn : 1 ≤ n) :
    (pairs n).card = (12 * n).choose (2 * n + 1) * (12 * n) := by
  rw [pairs, card_product, card_half, card_half, choose_right n hn]

lemma conv_lower {n : ℕ} (hn : 1 ≤ n) (q : ℝ) (hq : 1 < q) :
    ((12 * n : ℕ) : ℝ) ^ (-(1 / (q / (q - 1)))) * lpNorm (pairs n) (X n) q ≤
      lpNorm (pairs n) (fun p => X n p + Y n p) q := by
  have hC : (0 : ℝ) < ((12 * n).choose (2 * n + 1) : ℝ) := by
    have := choose_gt_one hn; exact_mod_cast (show 0 < (12 * n).choose (2 * n + 1) by omega)
  have h12 : (0 : ℝ) < ((12 * n : ℕ) : ℝ) := by exact_mod_cast (show 0 < 12 * n by omega)
  have hne : (pairs n).Nonempty := by
    rw [← card_pos, card_pairs hn]; have := choose_gt_one hn; positivity
  have hlow := lp_lower (pairs n) hne (fun p => X n p + Y n p)
    (((12 * n).choose (2 * n + 1) : ℝ) * ((12 * n : ℕ) : ℝ))
    (by
      have := card_image_le (s := pairs n) (f := fun p => X n p + Y n p)
      rw [card_pairs hn] at this
      exact_mod_cast this) q hq
  rw [lp_X hn q hq, Real.rpow_neg h12.le, ← Real.inv_rpow h12.le,
    ← Real.mul_rpow (by positivity) (by positivity)]
  convert hlow using 2
  field_simp

theorem thin_fiber : thinFiber := by
  intro n hn
  dsimp only
  have hC := choose_gt_one hn
  refine ⟨⟨?_, ?_⟩, ⟨card_image_X hn, law_X hn⟩, ⟨card_image_Y hn, law_Y hn⟩,
    fun p hp => Z_eq p hp, fun p hp => ?_, ?_, slope hn, conv_lower hn⟩
  · rw [card_image_X hn]; exact hC
  · rw [card_image_Y hn]; omega
  · have hs := sum_lt hn p hp
    have hpos : (0 : ℝ) < 2 ^ (21 * n) := by positivity
    have hsR : (X n p : ℝ) + Y n p < 2 ^ (21 * n) := by exact_mod_cast hs
    have hX0 : (0 : ℝ) ≤ X n p := Nat.cast_nonneg _
    have hY0 : (0 : ℝ) ≤ Y n p := Nat.cast_nonneg _
    refine ⟨S_cat_lt hn p hp, ⟨by positivity, ?_⟩, ⟨by positivity, ?_⟩, ⟨by positivity, ?_⟩⟩
    · rw [div_lt_one hpos]; linarith
    · rw [div_lt_one hpos]; linarith
    · rw [← add_div, div_lt_one hpos]; exact hsR
  · exact conductor hn

/-! ### The threshold -/

lemma twelve_lt_sixteen : ∀ m : ℕ, 4 ≤ m → 12 * (m + 1) ^ 2 < 16 ^ m := by
  intro m hm
  induction m, hm using Nat.le_induction with
  | base => norm_num
  | succ m hm ih =>
    rw [pow_succ 16 m]
    nlinarith

lemma key_exp {n : ℕ} {c : ℝ} (hc : 0 < c) (hn : 16 ≤ n) (h4 : 4 ≤ c * Real.sqrt n) :
    ((12 * n : ℕ) : ℝ) < (2 : ℝ) ^ (c * n) := by
  set s := Real.sqrt n with hs
  have hs0 : 0 ≤ s := Real.sqrt_nonneg _
  have hsq : s * s = n := Real.mul_self_sqrt (Nat.cast_nonneg _)
  have hs4 : (4 : ℝ) ≤ s := by
    rw [hs, show (4 : ℝ) = Real.sqrt 16 by
      rw [show (16 : ℝ) = 4 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]]
    exact Real.sqrt_le_sqrt (by exact_mod_cast hn)
  set m := ⌊s⌋₊ with hm
  have hm4 : 4 ≤ m := Nat.le_floor (by exact_mod_cast hs4)
  have hms : (m : ℝ) ≤ s := Nat.floor_le hs0
  have hsm : s < m + 1 := Nat.lt_floor_add_one s
  have hn_lt : (n : ℝ) < ((m : ℝ) + 1) ^ 2 := by
    rw [← hsq]; nlinarith
  have hnat := twelve_lt_sixteen m hm4
  have hR : (12 : ℝ) * ((m : ℝ) + 1) ^ 2 < 16 ^ m := by exact_mod_cast hnat
  have hcn : 4 * (m : ℝ) ≤ c * n := by
    rw [← hsq]; nlinarith
  have h16 : (16 : ℝ) ^ m = (2 : ℝ) ^ (4 * (m : ℝ)) := by
    rw [show (4 : ℝ) * m = ((4 * m : ℕ) : ℝ) by push_cast; ring, Real.rpow_natCast, pow_mul]
    norm_num
  have hmono : (2 : ℝ) ^ (4 * (m : ℝ)) ≤ (2 : ℝ) ^ (c * n) :=
    Real.rpow_le_rpow_of_exponent_le (by norm_num) hcn
  push_cast
  nlinarith

lemma explicit_fail {q ε : ℝ} (hq : 1 < q) (hε : 0 < ε) {n : ℕ}
    (hn : max 16 ⌈(4 / (21 * ε * (q / (q - 1)))) ^ 2⌉₊ ≤ n) : ¬ flatGain n q ε := by
  have hn16 : 16 ≤ n := le_trans (le_max_left _ _) hn
  have hnc : ⌈(4 / (21 * ε * (q / (q - 1)))) ^ 2⌉₊ ≤ n := le_trans (le_max_right _ _) hn
  have hn1 : 1 ≤ n := by omega
  set q' := q / (q - 1) with hq'
  have hq'0 : 0 < q' := by
    have : 0 < q - 1 := by linarith
    have : 0 < q := by linarith
    positivity
  set c := 21 * ε * q' with hcdef
  have hc : 0 < c := by positivity
  have hsq : 4 / c ≤ Real.sqrt n := by
    have h1 : (4 / c) ^ 2 ≤ (n : ℝ) :=
      le_trans (Nat.le_ceil _) (by exact_mod_cast hnc)
    calc 4 / c = Real.sqrt ((4 / c) ^ 2) := (Real.sqrt_sq (by positivity)).symm
      _ ≤ Real.sqrt n := Real.sqrt_le_sqrt h1
  have h4 : 4 ≤ c * Real.sqrt n := by
    rw [div_le_iff₀ hc] at hsq; linarith
  have hk := key_exp hc hn16 h4
  have h12 : (0 : ℝ) < ((12 * n : ℕ) : ℝ) := by exact_mod_cast (show 0 < 12 * n by omega)
  set r := 1 / q' with hr
  have hr0 : 0 < r := by positivity
  have hpow : ((12 * n : ℕ) : ℝ) ^ r < (2 : ℝ) ^ (ε * ((21 * n : ℕ) : ℝ)) := by
    have := Real.rpow_lt_rpow h12.le hk hr0
    rw [← Real.rpow_mul (by norm_num)] at this
    convert this using 2
    rw [hcdef, hr]
    push_cast
    field_simp
  have hinv : (2 : ℝ) ^ (-ε * ((21 * n : ℕ) : ℝ)) < ((12 * n : ℕ) : ℝ) ^ (-r) := by
    rw [neg_mul, Real.rpow_neg (by norm_num), Real.rpow_neg h12.le]
    exact (inv_lt_inv₀ (by positivity) (by positivity)).2 hpow
  have hX : 0 < lpNorm (pairs n) (X n) q := by
    rw [lp_X hn1 q hq]
    have := choose_gt_one hn1
    have : (0 : ℝ) < ((12 * n).choose (2 * n + 1) : ℝ) := by
      exact_mod_cast (show 0 < (12 * n).choose (2 * n + 1) by omega)
    positivity
  have hlow : ((12 * n : ℕ) : ℝ) ^ (-r) * lpNorm (pairs n) (X n) q ≤
      lpNorm (pairs n) (fun p => X n p + Y n p) q := conv_lower hn1 q hq
  intro hgain
  unfold flatGain at hgain
  have := mul_lt_mul_of_pos_right hinv hX
  linarith

theorem explicit : explicitFailure := fun _ hq _ hε _ hn => explicit_fail hq hε hn

theorem no_uniform : noUniformGain := by
  intro q hq ε hε n₀ B hB
  set N := n₀ + 16 + ⌈(4 / (21 * ε * (q / (q - 1)))) ^ 2⌉₊ with hN
  have hle : N ≤ B * N := Nat.le_mul_of_pos_left N hB
  refine ⟨B * N, by omega, by omega, Dvd.intro (21 * N) (by ring), ?_⟩
  exact explicit_fail hq hε (max_le (by omega) (by omega))

theorem claim : statement := ⟨thin_fiber, no_uniform, explicit⟩

end Collatz.L891
