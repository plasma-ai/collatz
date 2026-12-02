/-
Collatz/G2Divergence/L9390_ExpandingPoleGrammar/Proof.lean -- proof of
claim L9390.

Wiki claim: wiki/theory/g2_divergence/L9390_expanding_pole_grammar (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Shift law: shifting an orbit start by `2^L q` preserves its length-`L`
  parity word and shifts the endpoint by `3^o q`, `o` the odd count;
  conversely the word fixes the pole parameter modulo `2^L` (`reads`,
  `lit_iff_reads`, `step_shift`, `shift_word`, `scaled_diff`,
  `param_dvd`).
* Residue classes and returns: these give both residue classes and their
  exact returns (`center_lit`, `center_end`, `ret_translate`,
  `block_translate`, `block_rule`).
* Divergence: each literal block strictly increases the positive
  parameter, and a uniform bound on the decrease inside a block sends both
  orbits to infinity (`start_succ`, `start_bound`, `ret_growth`,
  `step_bounds`, `iterate_bounds`, `tendsto_from_starts`).
* Run bounds: checking every adjacent block pair gives the odd-run and
  insertion bounds (`window_check`, `run_bounds`, `infinite_rule`).
* The fixed word: the kernel checks the same 349-bit least parameter at
  precisions 350 and 369, all 372 source inequalities and the failure of
  both extensions (`pairReads`, `compat_iff_check`, `least_compat`,
  `above`, `above_sound`, `paid`).
-/
import Collatz.G2Divergence.L9390_ExpandingPoleGrammar.Statement

namespace Collatz.L9390

set_option maxRecDepth 20000
set_option maxHeartbeats 2000000

private theorem lit_cons {x : ℤ} {b : Bool} {w : List Bool} :
    Lit x (b :: w) ↔ par x = b ∧ Lit (tz x) w := by
  constructor
  · intro h
    refine ⟨h 0 (by simp), fun i hi => ?_⟩
    exact h (i+1) (by simpa using hi)
  · rintro ⟨hb, hw⟩ (_ | i) hi
    · exact hb
    · exact hw i (by simpa using hi)

private def reads (x : ℤ) : List Bool → Bool
  | [] => true
  | b :: w => (par x == b) && reads (tz x) w

private theorem lit_iff_reads (w : List Bool) (x : ℤ) :
    Lit x w ↔ reads x w = true := by
  induction w generalizing x with
  | nil => simp [Lit, reads]
  | cons b w ih => simp [lit_cons, reads, ih]

private def factor (b : Bool) : ℤ := if b then 3 else 1

private def slope : List Bool → ℤ
  | [] => 1
  | b :: w => slope w * factor b

private theorem step_eq {x : ℤ} {b : Bool} (h : par x = b) :
    2 * tz x = factor b * x + (if b then 1 else 0) := by
  cases b <;> simp [par] at h <;> simp [tz, factor] <;> split <;> omega

private theorem step_shift (x d : ℤ) :
    par (x + 2 * d) = par x ∧
    tz (x + 2 * d) = tz x + factor (par x) * d := by
  have hp : par (x + 2*d) = par x := by
    unfold par
    rw [show (x + 2*d) % 2 = x % 2 by omega]
  refine ⟨hp, ?_⟩
  have ha := step_eq hp
  have hb := step_eq (x := x) rfl
  nlinarith only [ha, hb]

private theorem shift_word (w : List Bool) (x q : ℤ) (h : Lit x w) :
    Lit (x + 2^w.length*q) w ∧
    tz^[w.length] (x + 2^w.length*q) = tz^[w.length] x + slope w * q := by
  induction w generalizing x q with
  | nil => simp [slope, Lit]
  | cons b w ih =>
    obtain ⟨hb, hw⟩ := lit_cons.mp h
    rw [List.length_cons, pow_succ, show 2^w.length * 2 * q = 2 * (2^w.length*q) by ring]
    obtain ⟨hp, ht⟩ := step_shift x (2^w.length*q)
    rw [hb] at ht
    rw [show factor b * (2^w.length*q) = 2^w.length * (factor b*q) by ring] at ht
    obtain ⟨hl, hv⟩ := ih (tz x) (factor b*q) hw
    rw [lit_cons, Function.iterate_succ_apply, Function.iterate_succ_apply, ht, hv]
    exact ⟨⟨hp.trans hb, hl⟩, by simp only [slope]; ring⟩

private theorem scaled_diff {w : List Bool} {x y : ℤ} (hx : Lit x w) (hy : Lit y w) :
    (2:ℤ)^w.length * (tz^[w.length] x - tz^[w.length] y) = slope w * (x-y) := by
  induction w generalizing x y with
  | nil => simp [slope]
  | cons b w ih =>
    obtain ⟨hbx, htx⟩ := lit_cons.mp hx
    obtain ⟨hby, hty⟩ := lit_cons.mp hy
    have hd : 2 * (tz x - tz y) = factor b * (x-y) := by
      linear_combination step_eq hbx - step_eq hby
    simp only [List.length_cons, pow_succ, Function.iterate_succ_apply, slope]
    linear_combination 2 * ih htx hty + slope w * hd

private theorem coprime_slope (w : List Bool) : IsCoprime (2:ℤ) (slope w) := by
  induction w with
  | nil => exact isCoprime_one_right
  | cons b w ih =>
    apply ih.mul_right
    cases b
    · exact isCoprime_one_right
    · exact ⟨-1, 1, by decide⟩

private theorem param_dvd {w : List Bool} {s p : ℤ}
    (hs : Lit (27*s-1) w) (hp : Lit (27*p-1) w) : (2:ℤ)^w.length ∣ s-p := by
  have hd := scaled_diff hs hp
  have hc : IsCoprime (2:ℤ) 27 := ⟨-13, 1, by decide⟩
  apply hc.pow_left.dvd_of_dvd_mul_left
  apply (coprime_slope w).pow_left.dvd_of_dvd_mul_left
  refine ⟨tz^[w.length] (27*s-1) - tz^[w.length] (27*p-1), ?_⟩
  rw [hd]
  ring

private def blockSlope (r : Bool) : ℤ := if r then 3^13 else 3^12

private theorem block_sizes (r : Bool) :
    (2:ℤ)^(blockX r).length = modulus r ∧ (2:ℤ)^(blockY r).length = modulus r ∧
    slope (blockX r) = blockSlope r ∧ slope (blockY r) = blockSlope r := by
  cases r <;> decide +kernel

private theorem center_lit (r : Bool) : LitPair (residue r) (blockX r) (blockY r) := by
  unfold LitPair
  simp only [lit_iff_reads]
  cases r <;> decide +kernel

private theorem center_end (r : Bool) :
    tz^[(blockX r).length] (27*residue r-1) = 27*ret r (residue r)-1 ∧
    tz^[(blockY r).length] (7*residue r-1) = 7*ret r (residue r)-1 := by
  cases r <;> decide +kernel

private theorem ret_translate (r : Bool) (q : ℤ) :
    modulus r ∣ retNum r (residue r + modulus r*q) ∧
    ret r (residue r + modulus r*q) = ret r (residue r) + blockSlope r*q := by
  cases r <;> norm_num [modulus, retNum, residue, ret, blockSlope] <;> constructor <;> omega

private theorem block_translate (r : Bool) (q : ℤ) :
    let s := residue r + modulus r*q
    LitPair s (blockX r) (blockY r) ∧ modulus r ∣ retNum r s ∧
    tz^[(blockX r).length] (27*s-1) = 27*ret r s-1 ∧
    tz^[(blockY r).length] (7*s-1) = 7*ret r s-1 := by
  dsimp only
  obtain ⟨xpow, ypow, xslope, yslope⟩ := block_sizes r
  obtain ⟨x0,y0⟩ := center_lit r
  obtain ⟨x1,y1⟩ := center_end r
  obtain ⟨hd, hr⟩ := ret_translate r q
  have hx := shift_word _ _ (27*q) x0
  have hy := shift_word _ _ (7*q) y0
  rw [xpow, xslope, x1] at hx
  rw [ypow, yslope, y1] at hy
  unfold LitPair
  rw [show 27*(residue r + modulus r*q)-1 = 27*residue r-1+modulus r*(27*q) by ring,
      show 7*(residue r + modulus r*q)-1 = 7*residue r-1+modulus r*(7*q) by ring, hr]
  exact ⟨⟨hx.1,hy.1⟩, hd, hx.2.trans (by ring), hy.2.trans (by ring)⟩

private theorem block_rule (r : Bool) (s : ℤ) :
    (LitPair s (blockX r) (blockY r) ↔ s % modulus r = residue r) ∧
    (LitPair s (blockX r) (blockY r) →
      modulus r ∣ retNum r s ∧
      tz^[(blockX r).length] (27*s-1) = 27*ret r s-1 ∧
      tz^[(blockY r).length] (7*s-1) = 7*ret r s-1) := by
  have mod_center : residue r % modulus r = residue r := by cases r <;> decide
  have necessity (h : LitPair s (blockX r) (blockY r)) : s % modulus r = residue r := by
    have hd := param_dvd h.1 (center_lit r).1
    rw [(block_sizes r).1] at hd
    have heq : residue r % modulus r = s % modulus r := Int.modEq_iff_dvd.mpr hd
    exact heq.symm.trans mod_center
  have expansion (h : s % modulus r = residue r) :
      s = residue r + modulus r*(s / modulus r) := by
    rw [← h, Int.emod_add_mul_ediv]
  refine ⟨⟨necessity, fun h => ?_⟩, fun h => ?_⟩
  · exact expansion h ▸ (block_translate r (s / modulus r)).1
  · exact expansion (necessity h) ▸ (block_translate r (s / modulus r)).2

private theorem block_lengths (r : Bool) :
    (blockX r).length = (blockY r).length ∧
    19 ≤ (blockX r).length ∧ (blockX r).length ≤ 20 := by
  cases r <;> decide

private theorem start_succ (c : ℕ → Bool) (k : ℕ) :
    startPos c (k+1) = startPos c k + (blockX (c k)).length := by
  simp [startPos, Finset.sum_range_succ]

private theorem start_bound (c : ℕ → Bool) (k : ℕ) : startPos c k ≤ 20*k := by
  induction k with
  | zero => simp [startPos]
  | succ k ih =>
    rw [start_succ]
    have := (block_lengths (c k)).2.2
    omega

private theorem cover_clock (c : ℕ → Bool) (t : ℕ) :
    ∃ k i, t = startPos c k + i ∧ i < (blockX (c k)).length := by
  induction t with
  | zero =>
    exact ⟨0, 0, by simp [startPos], by have := (block_lengths (c 0)).2.1; omega⟩
  | succ t ih =>
    obtain ⟨k,i,ht,hi⟩ := ih
    by_cases h : i+1 < (blockX (c k)).length
    · exact ⟨k, i+1, by omega, h⟩
    · exact ⟨k+1, 0, by rw [start_succ]; omega, by have := (block_lengths (c (k+1))).2.1; omega⟩

private theorem ret_growth {r : Bool} {p : ℤ} (hp : 0 < p)
    (hd : modulus r ∣ retNum r p) : p < ret r p := by
  have he := Int.ediv_mul_cancel hd
  change ret r p * modulus r = retNum r p at he
  cases r <;> norm_num [modulus, retNum] at he <;> omega

private theorem pole_at {c : ℕ → Bool} {s : ℤ} (hs : 0 < s) (h : InfLit c s) (k : ℕ) :
    ∃ p : ℤ, s + k ≤ p ∧
      tz^[startPos c k] (27*s-1) = 27*p-1 ∧ tz^[startPos c k] (7*s-1) = 7*p-1 := by
  induction k with
  | zero => exact ⟨s, by simp, by simp [startPos], by simp [startPos]⟩
  | succ k ih =>
    obtain ⟨p, hp, hx, hy⟩ := ih
    have hh := h k
    rw [hx, hy] at hh
    obtain ⟨hd, ex, ey⟩ := (block_rule (c k) p).2 hh
    have hg := ret_growth (by omega : 0 < p) hd
    refine ⟨ret (c k) p, by exact_mod_cast (by omega : s + ((k:ℤ)+1) ≤ ret (c k) p), ?_, ?_⟩
    · rw [start_succ, Nat.add_comm, Function.iterate_add_apply, hx, ex]
    · rw [start_succ, Nat.add_comm, Function.iterate_add_apply, hy, (block_lengths (c k)).1, ey]

private theorem step_bounds (x : ℤ) (hx : 0 ≤ x) : 0 ≤ tz x ∧ x ≤ 2*tz x := by
  unfold tz
  split <;> omega

private theorem iterate_bounds (i : ℕ) (x : ℤ) (hx : 0 ≤ x) :
    0 ≤ tz^[i] x ∧ x ≤ 2^i * tz^[i] x := by
  induction i generalizing x with
  | zero => simpa using hx
  | succ i ih =>
    obtain ⟨ha,hb⟩ := step_bounds x hx
    obtain ⟨hn,hc⟩ := ih (tz x) ha
    refine ⟨hn, ?_⟩
    rw [Function.iterate_succ_apply, pow_succ]
    calc x ≤ 2 * tz x := hb
         _ ≤ 2 * (2^i * tz^[i] (tz x)) := by linarith only [hc]
         _ = _ := by ring

private theorem tendsto_from_starts (c : ℕ → Bool) (z : ℤ)
    (h : ∀ k : ℕ, (k:ℤ) ≤ tz^[startPos c k] z) :
    Filter.Tendsto (fun t => tz^[t] z) Filter.atTop Filter.atTop := by
  apply Filter.tendsto_atTop_atTop.mpr
  intro b
  refine ⟨20*(1048576*b.toNat+1), fun t ht => ?_⟩
  obtain ⟨k,i,hclock,hi⟩ := cover_clock c t
  have hlen := (block_lengths (c k)).2.2
  have hstart := start_bound c k
  have hk : 1048576*b.toNat ≤ k := by omega
  have hki : (1048576:ℤ)*b.toNat ≤ (k:ℤ) := by exact_mod_cast hk
  have hz := h k
  obtain ⟨hn, hsize⟩ := iterate_bounds i (tz^[startPos c k] z) (by omega)
  have hpow : (2:ℤ)^i ≤ 1048576 := by
    calc (2:ℤ)^i ≤ 2^20 := pow_le_pow_right₀ (by decide) (by omega)
         _ = 1048576 := by decide
  have := mul_le_mul_of_nonneg_right hpow hn
  rw [hclock, Nat.add_comm, Function.iterate_add_apply]
  omega

private theorem lit_append {x : ℤ} {u v : List Bool} (hu : Lit x u)
    (hv : Lit (tz^[u.length] x) v) : Lit x (u ++ v) := by
  intro i hi
  by_cases h : i < u.length
  · rw [List.getD_append _ _ _ _ h]
    exact hu i h
  · rw [List.getD_append_right _ _ _ _ (by omega)]
    have hx := hv (i-u.length) (by simp only [List.length_append] at hi; omega)
    rwa [← Function.iterate_add_apply, Nat.sub_add_cancel (by omega)] at hx

private theorem window_check (a b : Bool) : ∀ i : Fin (blockX a).length,
    (∃ j : Fin 6, (blockX a ++ blockX b).getD (i.val+j.val) false = false) ∧
    (∃ j : Fin 6, (blockY a ++ blockY b).getD (i.val+j.val) false = false) ∧
    ((blockX a ++ blockX b).getD i.val false = false →
     (blockY a ++ blockY b).getD i.val false = true →
     ∃ j : Fin 5, (blockY a ++ blockY b).getD (i.val+j.val) false = false) := by
  cases a <;> cases b <;> decide +kernel

private theorem run_bounds {c : ℕ → Bool} {s : ℤ} (h : InfLit c s) (t : ℕ) :
    (¬ ∀ i, i < 6 → par (tz^[t+i] (27*s-1)) = true) ∧
    (¬ ∀ i, i < 6 → par (tz^[t+i] (7*s-1)) = true) ∧
    (par (tz^[t] (27*s-1)) = false → par (tz^[t] (7*s-1)) = true →
      ¬ ∀ i, i < 5 → par (tz^[t+i] (7*s-1)) = true) := by
  obtain ⟨k,i,ht,hi⟩ := cover_clock c t
  obtain ⟨hx, hy⟩ := h k
  obtain ⟨hx', hy'⟩ := h (k+1)
  rw [start_succ, Nat.add_comm, Function.iterate_add_apply] at hx' hy'
  rw [(block_lengths (c k)).1] at hy'
  have lx := lit_append hx hx'
  have ly := lit_append hy hy'
  obtain ⟨he, _, _⟩ := block_lengths (c k)
  obtain ⟨he', hlo, _⟩ := block_lengths (c (k+1))
  have px (j : ℕ) (hj : j < 6) : par (tz^[t+j] (27*s-1)) =
      (blockX (c k) ++ blockX (c (k+1))).getD (i+j) false := by
    rw [show t+j = (i+j) + startPos c k by omega, Function.iterate_add_apply]
    apply lx
    simp only [List.length_append]
    omega
  have py (j : ℕ) (hj : j < 6) : par (tz^[t+j] (7*s-1)) =
      (blockY (c k) ++ blockY (c (k+1))).getD (i+j) false := by
    rw [show t+j = (i+j) + startPos c k by omega, Function.iterate_add_apply]
    apply ly
    simp only [List.length_append]
    omega
  obtain ⟨wx,wy,wi⟩ := window_check (c k) (c (k+1)) ⟨i,hi⟩
  refine ⟨fun allx => ?_, fun ally => ?_, fun xi yi ally => ?_⟩
  · obtain ⟨j,hj⟩ := wx
    exact Bool.false_ne_true (hj.symm.trans ((px j j.isLt).symm.trans (allx j j.isLt)))
  · obtain ⟨j,hj⟩ := wy
    exact Bool.false_ne_true (hj.symm.trans ((py j j.isLt).symm.trans (ally j j.isLt)))
  · obtain ⟨j,hj⟩ := wi ((px 0 (by decide)).symm.trans xi) ((py 0 (by decide)).symm.trans yi)
    have hj6 : j.val < 6 := by have := j.isLt; omega
    exact Bool.false_ne_true (hj.symm.trans ((py j hj6).symm.trans (ally j j.isLt)))

private theorem infinite_rule (c : ℕ → Bool) (s : ℤ) (hs : 0 < s) (h : InfLit c s) :
    Filter.Tendsto (fun t => tz^[t] (27*s-1)) Filter.atTop Filter.atTop ∧
    Filter.Tendsto (fun t => tz^[t] (7*s-1)) Filter.atTop Filter.atTop ∧
    (∀ t, ¬ ∀ i, i < 6 → par (tz^[t+i] (27*s-1)) = true) ∧
    (∀ t, ¬ ∀ i, i < 6 → par (tz^[t+i] (7*s-1)) = true) ∧
    (∀ t, par (tz^[t] (27*s-1)) = false → par (tz^[t] (7*s-1)) = true →
      ¬ ∀ i, i < 5 → par (tz^[t+i] (7*s-1)) = true) := by
  refine ⟨tendsto_from_starts c _ ?_, tendsto_from_starts c _ ?_,
    fun t => (run_bounds h t).1, fun t => (run_bounds h t).2.1, fun t => (run_bounds h t).2.2⟩
  · intro k
    obtain ⟨p,hp,hx,_⟩ := pole_at hs h k
    rw [hx]
    omega
  · intro k
    obtain ⟨p,hp,_,hy⟩ := pole_at hs h k
    rw [hy]
    omega

private def pairReads (cs : List Bool) (s : ℤ) : Bool :=
  reads (27*s-1) (wordX cs) && reads (7*s-1) (wordY cs)

private theorem compat_iff_check (cs : List Bool) (s : ℤ) :
    Compat cs s ↔ pairReads cs s = true := by
  simp [Compat, LitPair, lit_iff_reads, pairReads]

private theorem least_compat {cs : List Bool} {p : ℤ} (hp : 0 ≤ p) (hc : Compat cs p)
    (hb : p < (2:ℤ)^(wordX cs).length) : IsLeast {s : ℤ | 0 ≤ s ∧ Compat cs s} p := by
  refine ⟨⟨hp,hc⟩, ?_⟩
  rintro s ⟨hs,hl⟩
  obtain ⟨q, hq⟩ := param_dvd hl.1 hc.1
  have hm : (0:ℤ) ≤ 2^(wordX cs).length := by positivity
  by_cases h : 0 ≤ q
  · have := mul_nonneg hm h
    omega
  · have := mul_le_mul_of_nonneg_left (by omega : q ≤ -1) hm
    rw [mul_neg_one] at this
    omega

private def above (a : ℤ) : ℕ → ℤ → Bool
  | 0, _ => true
  | k+1, x => decide (a < tz x) && above a k (tz x)

private theorem above_sound {a x : ℤ} {k : ℕ} (h : above a k x = true) :
    ∀ j, 1 ≤ j → j ≤ k → a < tz^[j] x := by
  induction k generalizing x with
  | zero => intro j hj1 hj2; omega
  | succ k ih =>
    simp only [above, Bool.and_eq_true, decide_eq_true_eq] at h
    intro j hj1 hj2
    cases j with
    | zero => omega
    | succ j =>
      rw [Function.iterate_succ_apply]
      cases j with
      | zero => exact h.1
      | succ j => exact ih h.2 _ (by omega) (by omega)

private def paid : ℤ :=
  733196304020426254468345594240645858250229212726893422792934768992564723862542123773269444425240555372038

/-- Claim L9390. -/
theorem claim : statement := by
  have h18 : Compat (wordW.take 18) paid := (compat_iff_check _ _).mpr (by decide +kernel)
  have h19 : Compat wordW paid := (compat_iff_check _ _).mpr (by decide +kernel)
  have hp : 0 < paid := by decide
  have hx : (wordX wordW).length = 369 := by decide +kernel
  have hy : (wordY wordW).length = 369 := by decide +kernel
  refine ⟨block_rule, infinite_rule, paid, least_compat hp.le h18 (by decide +kernel),
    least_compat hp.le h19 (by decide +kernel), by decide +kernel, hx, hp, by decide +kernel,
    ?_, ?_, ?_, ?_, ?_⟩
  · intro t ht
    rw [Function.iterate_add_apply, show tz^[3] (8*paid-1) = 27*paid-1 by decide +kernel]
    exact ⟨h19.1 t (hx ▸ ht), h19.2 t (hy ▸ ht)⟩
  · apply above_sound
    decide +kernel
  · intro r
    rw [compat_iff_check]
    cases r <;> decide +kernel
  · exact ⟨1981, by decide +kernel⟩
  · exact ⟨2239, by decide +kernel⟩

end Collatz.L9390
