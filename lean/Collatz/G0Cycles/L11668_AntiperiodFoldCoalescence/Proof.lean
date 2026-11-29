/-
Collatz/G0Cycles/L11668_AntiperiodFoldCoalescence/Proof.lean -- proof of
claim L11668.

Wiki claim: wiki/theory/g0_cycles/L11668_antiperiod_fold_coalescence (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Carry algebra: `carry` of a concatenation, closed forms for runs of 1s
  and 2s, the loop identity `4 C(Q_j) - C(P_j) = 3 D_j` and its extension
  to a list of loops (`pair_identity`), giving `C(V) - C(U) = 2E`
  (`carry_diff`); lengths and sums of the halves (`counts`).
* The full conductor: `C(S) = E N`, `D(S) = H E` and the gcd reduction
  `q(S) = H / gcd(H, C(U) + C(V))` (`conductor_eq`).
* Exact forced orbits: for a positive word `W`, odd `d` and a seed `x`
  with `x D(W) = d C(W)`, the forced step reads the letters of `W` with
  exact exponents (`step_lemma`, `orbit_fixed`, `orbit_odd`,
  `orbit_periodic`); at an admitting `d` the source phases satisfy
  `X_i D(S) = d C(rot_i S)` (`phase_mul`).
* The folded seed: `X_0 = 55d mod 64` from the oddness of `X_3`, the
  exponents 1,2,1 and `v_2(C(U) + C(V)) = 2` (`fold_core`, `fold_chain`);
  a carry equal to `(C(U) + C(V))/4` would give a period-`t` orbit
  through the folded seed, contradicting `X_t = X_0 - 2d`
  (`coalesce_aux`, `not_carry`).
* The second seed for `u_1 = 0`: the first letters 11325 and 5113 give
  the explicit relations, `J` is not the cyclic predecessor of
  `X_{t+4}` (`J_facts`).
* Cuts and primitivity: the clock difference of `U` and `V` never
  vanishes strictly between 0 and `t`, tracked through the state rows of
  the loops (`NZ_loop`, `NZ_main`), so only the cuts 0 and `t` have
  equal half clocks (`cut_iff`); a proper power would force the cut at
  its period and hence `U = V` (`isPrimitive_wordS`).
* The unbounded family: loop lists `(0,0,4)^(a+1) (0,0,8)^(b+1)` have
  runs of at most 11 equal letters in the cyclic word (`runs_bounded`,
  through a block decomposition checked by `decide +kernel`); the
  irrational rotation `log 3 / log 2` (Dirichlet approximation with the
  loop increments of both signs, `exists_lam`, `close_pow`) gives `H`
  as small a fraction of `3^t` as wanted, and the carry lower bound
  `C >= 3^K - 2^K` for every rotation of a positive word turns this into
  an unbounded normalized minimum (`phase_lower`, `unbounded`).
-/
import Collatz.G0Cycles.L11668_AntiperiodFoldCoalescence.Statement

namespace Collatz.L11668

/-! Carry algebra -/

theorem carry_append (A B : List ℕ) :
    carry (A ++ B) = 3 ^ B.length * carry A + 2 ^ A.sum * carry B := by
  induction A with
  | nil => simp [carry]
  | cons e A ih =>
    simp only [List.cons_append, carry, ih, List.length_append, List.sum_cons]
    ring

theorem carry_replicate_one (r : ℕ) : carry (List.replicate r 1) = 3 ^ r - 2 ^ r := by
  induction r with
  | zero => simp [carry]
  | succ r ih =>
    simp only [List.replicate_succ, carry, ih, List.length_replicate]
    ring

theorem carry_replicate_two (r : ℕ) : carry (List.replicate r 2) = 2 ^ (2 * r) - 3 ^ r := by
  induction r with
  | zero => simp [carry]
  | succ r ih =>
    simp only [List.replicate_succ, carry, ih, List.length_replicate]
    ring

theorem carry_replicate_one_append (r : ℕ) (X : List ℕ) :
    carry (List.replicate r 1 ++ X) = 3 ^ X.length * (3 ^ r - 2 ^ r) + 2 ^ r * carry X := by
  simp [carry_append, carry_replicate_one]

theorem carry_replicate_two_append (r : ℕ) (X : List ℕ) :
    carry (List.replicate r 2 ++ X) =
      3 ^ X.length * (2 ^ (2 * r) - 3 ^ r) + 2 ^ (2 * r) * carry X := by
  simp [carry_append, carry_replicate_two, List.sum_replicate, pow_mul, mul_comm]

/-! Loop blocks -/

def Pf (L : List (ℕ × ℕ × ℕ)) : List ℕ := (L.map fun x => wordP x.1 x.2.1 x.2.2).flatten
def Qf (L : List (ℕ × ℕ × ℕ)) : List ℕ := (L.map fun x => wordQ x.1 x.2.1 x.2.2).flatten

theorem length_wordP (u v w : ℕ) : (wordP u v w).length = u + v + w + 8 := by
  simp [wordP]; ring

theorem sum_wordP (u v w : ℕ) : (wordP u v w).sum = 2 * u + v + w + 17 := by
  simp [wordP]; ring

theorem length_wordQ (u v w : ℕ) : (wordQ u v w).length = u + v + w + 8 := by
  simp [wordQ]; ring

theorem sum_wordQ (u v w : ℕ) : (wordQ u v w).sum = 2 * u + v + w + 17 := by
  simp [wordQ]; ring

theorem length_Pf (L : List (ℕ × ℕ × ℕ)) :
    (Pf L).length = (L.map fun x => x.1 + x.2.1 + x.2.2 + 8).sum := by
  induction L with
  | nil => simp [Pf]
  | cons x L ih => simp only [Pf, List.map_cons, List.flatten_cons, List.length_append, List.sum_cons, length_wordP] at ih ⊢; rw [ih]

theorem sum_Pf (L : List (ℕ × ℕ × ℕ)) :
    (Pf L).sum = (L.map fun x => 2 * x.1 + x.2.1 + x.2.2 + 17).sum := by
  induction L with
  | nil => simp [Pf]
  | cons x L ih => simp only [Pf, List.map_cons, List.flatten_cons, List.sum_append, List.sum_cons, sum_wordP] at ih ⊢; rw [ih]

theorem length_Qf (L : List (ℕ × ℕ × ℕ)) :
    (Qf L).length = (L.map fun x => x.1 + x.2.1 + x.2.2 + 8).sum := by
  induction L with
  | nil => simp [Qf]
  | cons x L ih => simp only [Qf, List.map_cons, List.flatten_cons, List.length_append, List.sum_cons, length_wordQ] at ih ⊢; rw [ih]

theorem sum_Qf (L : List (ℕ × ℕ × ℕ)) :
    (Qf L).sum = (L.map fun x => 2 * x.1 + x.2.1 + x.2.2 + 17).sum := by
  induction L with
  | nil => simp [Qf]
  | cons x L ih => simp only [Qf, List.map_cons, List.flatten_cons, List.sum_append, List.sum_cons, sum_wordQ] at ih ⊢; rw [ih]

theorem loop_identity (u v w : ℕ) :
    4 * carry (wordQ u v w) - carry (wordP u v w) =
      3 * (2 ^ (2 * u + v + w + 17) - 3 ^ (u + v + w + 8)) := by
  simp only [wordP, wordQ, carry_append, carry_replicate_one, carry_replicate_two,
    List.length_replicate, List.sum_append, List.sum_replicate,
    List.length_cons, List.sum_cons, List.length_nil, List.sum_nil, carry]
  simp only [smul_eq_mul]
  ring

theorem Pf_cons (x : ℕ × ℕ × ℕ) (L : List (ℕ × ℕ × ℕ)) :
    Pf (x :: L) = wordP x.1 x.2.1 x.2.2 ++ Pf L := by simp [Pf]

theorem Qf_cons (x : ℕ × ℕ × ℕ) (L : List (ℕ × ℕ × ℕ)) :
    Qf (x :: L) = wordQ x.1 x.2.1 x.2.2 ++ Qf L := by simp [Qf]

theorem pair_identity (L : List (ℕ × ℕ × ℕ)) :
    4 * carry (Qf L) - carry (Pf L) =
      3 * (2 ^ (L.map fun x => 2 * x.1 + x.2.1 + x.2.2 + 17).sum -
        3 ^ (L.map fun x => x.1 + x.2.1 + x.2.2 + 8).sum) := by
  induction L with
  | nil => simp [Pf, Qf, carry]
  | cons x L ih =>
    have h := loop_identity x.1 x.2.1 x.2.2
    rw [Pf_cons, Qf_cons, carry_append, carry_append, sum_wordP,
      sum_wordQ, length_Pf, length_Qf]
    simp only [List.map_cons, List.sum_cons, pow_add]
    simp only [pow_add] at h
    linear_combination (3 ^ (L.map fun x => x.1 + x.2.1 + x.2.2 + 8).sum) * h +
      (2 ^ (2 * x.1 + x.2.1 + x.2.2 + 17)) * ih

/-! The halves -/

theorem wordU_eq (L : List (ℕ × ℕ × ℕ)) : wordU L = [1, 1, 3] ++ Pf L ++ [2, 1, 3] := rfl

theorem wordV_eq (L : List (ℕ × ℕ × ℕ)) : wordV L = [5, 1, 1] ++ Qf L ++ [1, 1, 2] := rfl

theorem counts (L : List (ℕ × ℕ × ℕ)) : Counts L := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · simp only [wordU_eq, List.length_append, length_Pf, halfLen]; simp; ring
  · simp only [wordU_eq, List.sum_append, sum_Pf, halfSum]; simp; ring
  · simp only [wordV_eq, List.length_append, length_Qf, halfLen]; simp; ring
  · simp only [wordV_eq, List.sum_append, sum_Qf, halfSum]; simp; ring

theorem carry_wordU (L : List (ℕ × ℕ × ℕ)) :
    carry (wordU L) = 19 * 3 ^ ((Pf L).length + 3) +
      32 * (27 * carry (Pf L) + 29 * 2 ^ (Pf L).sum) := by
  simp only [wordU_eq, List.append_assoc, carry_append]
  simp [carry]
  ring

theorem carry_wordV (L : List (ℕ × ℕ × ℕ)) :
    carry (wordV L) = 169 * 3 ^ ((Qf L).length + 3) +
      128 * (27 * carry (Qf L) + 19 * 2 ^ (Qf L).sum) := by
  simp only [wordV_eq, List.append_assoc, carry_append]
  simp [carry]
  ring

theorem carry_diff (L : List (ℕ × ℕ × ℕ)) :
    carry (wordV L) - carry (wordU L) = 2 * bigE L := by
  have h := pair_identity L
  rw [carry_wordU, carry_wordV, length_Pf, sum_Pf, length_Qf, sum_Qf]
  simp only [bigE, halfLen, halfSum, pow_add, pow_succ]
  linear_combination (864 : ℤ) * h

/-! Positive words: oddness, positivity, lower bound -/

theorem carry_odd {W : List ℕ} (hW : W ≠ []) (hpos : ∀ a ∈ W, 0 < a) : Odd (carry W) := by
  induction W with
  | nil => exact absurd rfl hW
  | cons e t ih =>
    have he : 0 < e := hpos e (by simp)
    have h2 : Even (2 ^ e * carry t) := by
      exact (Int.even_pow.mpr ⟨even_two, he.ne'⟩ : Even ((2:ℤ) ^ e)).mul_right _
    have h3 : Odd ((3:ℤ) ^ t.length) := Odd.pow (by decide)
    simpa [carry] using h3.add_even h2

theorem carry_lower {W : List ℕ} (hpos : ∀ a ∈ W, 0 < a) :
    (3:ℤ) ^ W.length - 2 ^ W.length ≤ carry W := by
  induction W with
  | nil => simp [carry]
  | cons e t ih =>
    have he : 0 < e := hpos e (by simp)
    have ih := ih (fun a ha => hpos a (by simp [ha]))
    have h2 : (2:ℤ) ≤ 2 ^ e := by
      calc (2:ℤ) = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ e := pow_le_pow_right₀ (by norm_num) he
    have hnn : (0:ℤ) ≤ 3 ^ t.length - 2 ^ t.length := by
      have : (2:ℤ) ^ t.length ≤ 3 ^ t.length := pow_le_pow_left₀ (by norm_num) (by norm_num) _
      linarith
    simp only [carry, List.length_cons]
    nlinarith [mul_le_mul h2 ih hnn (by norm_num), pow_succ (3:ℤ) t.length, pow_succ (2:ℤ) t.length]

theorem carry_pos {W : List ℕ} (hW : W ≠ []) (hpos : ∀ a ∈ W, 0 < a) : 0 < carry W := by
  have h := carry_lower hpos
  have hl : 0 < W.length := List.length_pos_of_ne_nil hW
  have : (2:ℤ) ^ W.length < 3 ^ W.length := pow_lt_pow_left₀ (by norm_num) (by norm_num) hl.ne'
  linarith

theorem denom_odd {W : List ℕ} (hW : W ≠ []) (hpos : ∀ a ∈ W, 0 < a) : Odd (denom W) := by
  have hl : 0 < W.length := List.length_pos_of_ne_nil hW
  have hs : 0 < W.sum := by
    obtain ⟨a, ha⟩ := List.exists_mem_of_ne_nil W hW
    exact lt_of_lt_of_le (hpos a ha) (List.le_sum_of_mem ha)
  have h2 : Even ((2:ℤ) ^ W.sum) := Int.even_pow.mpr ⟨even_two, hs.ne'⟩
  have h3 : Odd ((3:ℤ) ^ W.length) := Odd.pow (by decide)
  exact h2.sub_odd h3

/-! The forced exact step -/

theorem padicValInt_two_pow_mul (e : ℕ) (y : ℤ) (hy : Odd y) :
    padicValInt 2 (2 ^ e * y) = e := by
  have hy0 : y ≠ 0 := by rintro rfl; simp at hy
  rw [padicValInt.mul (by positivity) hy0]
  have h1 : padicValInt 2 ((2:ℤ) ^ e) = e := by
    simp [padicValInt]
  have h2 : padicValInt 2 y = 0 := by
    apply padicValInt.eq_zero_of_not_dvd
    intro h
    exact (Int.not_even_iff_odd.mpr hy) (even_iff_two_dvd.mpr (by exact_mod_cast h))
  rw [h1, h2]; simp

theorem fstep_eq {d x y : ℤ} {e : ℕ} (h : 3 * x + d = 2 ^ e * y) (hy : Odd y) :
    fstep d x = y ∧ padicValInt 2 (3 * x + d) = e := by
  have hv : padicValInt 2 (3 * x + d) = e := by rw [h]; exact padicValInt_two_pow_mul e y hy
  refine ⟨?_, hv⟩
  unfold fstep
  rw [hv, h]
  exact Int.mul_ediv_cancel_left _ (by positivity)

theorem denom_rotate (W : List ℕ) (n : ℕ) : denom (W.rotate n) = denom W := by
  simp [denom, (List.rotate_perm W n).sum_eq]

theorem carry_rotate_one (e : ℕ) (W : List ℕ) :
    2 ^ e * carry (W ++ [e]) = 3 * carry (e :: W) + denom (e :: W) := by
  simp only [carry_append, carry, denom, List.length_cons, List.sum_cons]
  simp only [pow_succ, pow_add, List.length_nil, pow_zero]
  ring

theorem step_lemma {e : ℕ} {W : List ℕ} (hpos : ∀ a ∈ e :: W, 0 < a) {d x : ℤ} (hd : Odd d)
    (hx : x * denom (e :: W) = d * carry (e :: W)) :
    Odd x ∧ padicValInt 2 (3 * x + d) = e ∧ fstep d x * denom (W ++ [e]) = d * carry (W ++ [e]) ∧
      Odd (fstep d x) ∧ 3 * x + d = 2 ^ e * fstep d x := by
  have hD : Odd (denom (e :: W)) := denom_odd (by simp) hpos
  have hC : Odd (carry (e :: W)) := carry_odd (by simp) hpos
  have hC' : Odd (carry (W ++ [e])) := carry_odd (by simp) (by
    intro a ha
    rcases List.mem_append.mp ha with h | h
    · exact hpos a (by simp [h])
    · rw [List.mem_singleton] at h; rw [h]; exact hpos e (by simp))
  have hxodd : Odd x := by
    have : Odd (x * denom (e :: W)) := by rw [hx]; exact hd.mul hC
    exact (Int.odd_mul.mp this).1
  have hden : denom (W ++ [e]) = denom (e :: W) := by simp [denom]; ring
  have key : (3 * x + d) * denom (e :: W) = 2 ^ e * (d * carry (W ++ [e])) := by
    have := carry_rotate_one e W
    calc (3 * x + d) * denom (e :: W) = 3 * (x * denom (e :: W)) + d * denom (e :: W) := by ring
      _ = 3 * (d * carry (e :: W)) + d * denom (e :: W) := by rw [hx]
      _ = d * (3 * carry (e :: W) + denom (e :: W)) := by ring
      _ = 2 ^ e * (d * carry (W ++ [e])) := by rw [← this]; ring
  have hcop : IsCoprime ((2:ℤ) ^ e) (denom (e :: W)) := by
    apply IsCoprime.pow_left
    exact (Int.isCoprime_iff_gcd_eq_one.mpr (by
      obtain ⟨k, hk⟩ := hD
      rw [hk]; simp [Int.gcd_comm]))
  have hdvd : (2:ℤ) ^ e ∣ 3 * x + d := by
    have : (2:ℤ) ^ e ∣ (3 * x + d) * denom (e :: W) := ⟨_, key⟩
    exact hcop.dvd_of_dvd_mul_right this
  obtain ⟨y, hy⟩ := hdvd
  have hyD : y * denom (e :: W) = d * carry (W ++ [e]) := by
    have h2 : (2:ℤ) ^ e * (y * denom (e :: W)) = 2 ^ e * (d * carry (W ++ [e])) := by
      rw [← key, hy]; ring
    exact mul_left_cancel₀ (by positivity) h2
  have hyodd : Odd y := by
    have : Odd (y * denom (e :: W)) := by rw [hyD]; exact hd.mul hC'
    exact (Int.odd_mul.mp this).1
  obtain ⟨h1, h2⟩ := fstep_eq hy hyodd
  refine ⟨hxodd, h2, ?_, ?_, ?_⟩
  · rw [h1, hden]; exact hyD
  · rw [h1]; exact hyodd
  · rw [h1]; exact hy

/-! The orbit along a word -/

theorem rotate_succ_cons (W : List ℕ) (n : ℕ) (e : ℕ) (W' : List ℕ) (h : W.rotate n = e :: W') :
    W.rotate (n + 1) = W' ++ [e] := by
  have : W.rotate (n + 1) = (W.rotate n).rotate 1 := by
    rw [List.rotate_rotate]
  rw [this, h]; simp

theorem orbit_fixed {W : List ℕ} (hW : W ≠ []) (hpos : ∀ a ∈ W, 0 < a) {d x : ℤ} (hd : Odd d)
    (hx : x * denom W = d * carry W) (n : ℕ) :
    (fstep d)^[n] x * denom W = d * carry (W.rotate n) := by
  induction n with
  | zero => simpa using hx
  | succ n ih =>
    have hne : W.rotate n ≠ [] := fun h => hW (List.rotate_eq_nil_iff.mp h)
    obtain ⟨e, W', hW'⟩ := List.exists_cons_of_ne_nil hne
    have hpos' : ∀ a ∈ e :: W', 0 < a := by
      intro a ha; rw [← hW'] at ha; exact hpos a (List.mem_rotate.mp ha)
    have hx' : (fstep d)^[n] x * denom (e :: W') = d * carry (e :: W') := by
      rw [← hW', denom_rotate]; exact ih
    obtain ⟨-, -, h3, -, -⟩ := step_lemma hpos' hd hx'
    have hd2 : denom (W' ++ [e]) = denom W := by
      rw [← rotate_succ_cons W n e W' hW', denom_rotate]
    rw [Function.iterate_succ_apply', rotate_succ_cons W n e W' hW']
    rw [hd2] at h3
    exact h3

theorem orbit_odd {W : List ℕ} (hW : W ≠ []) (hpos : ∀ a ∈ W, 0 < a) {d x : ℤ} (hd : Odd d)
    (hx : x * denom W = d * carry W) (n : ℕ) :
    Odd ((fstep d)^[n] x) ∧ padicValInt 2 (3 * (fstep d)^[n] x + d) = (W.rotate n).headD 0 ∧
      3 * (fstep d)^[n] x + d = 2 ^ ((W.rotate n).headD 0) * (fstep d)^[n + 1] x := by
  have hne : W.rotate n ≠ [] := fun h => hW (List.rotate_eq_nil_iff.mp h)
  obtain ⟨e, W', hW'⟩ := List.exists_cons_of_ne_nil hne
  have hpos' : ∀ a ∈ e :: W', 0 < a := by
    intro a ha; rw [← hW'] at ha; exact hpos a (List.mem_rotate.mp ha)
  have hx' : (fstep d)^[n] x * denom (e :: W') = d * carry (e :: W') := by
    rw [← hW', denom_rotate]; exact orbit_fixed hW hpos hd hx n
  obtain ⟨h1, h2, -, -, h5⟩ := step_lemma hpos' hd hx'
  rw [hW', Function.iterate_succ_apply']
  exact ⟨h1, h2, h5⟩

theorem orbit_periodic {W : List ℕ} (hW : W ≠ []) (hpos : ∀ a ∈ W, 0 < a) {d x : ℤ} (hd : Odd d)
    (hx : x * denom W = d * carry W) (hD : 0 < denom W) :
    (fstep d)^[W.length] x = x := by
  have h := orbit_fixed hW hpos hd hx W.length
  rw [List.rotate_length, ← hx] at h
  exact mul_right_cancel₀ hD.ne' h

/-! The source word -/

theorem pos_wordP (u v w : ℕ) : ∀ a ∈ wordP u v w, 0 < a := by
  intro a ha
  simp [wordP, List.mem_replicate] at ha
  omega

theorem pos_wordQ (u v w : ℕ) : ∀ a ∈ wordQ u v w, 0 < a := by
  intro a ha
  simp [wordQ, List.mem_replicate] at ha
  omega

theorem pos_Pf (L : List (ℕ × ℕ × ℕ)) : ∀ a ∈ Pf L, 0 < a := by
  induction L with
  | nil => simp [Pf]
  | cons x L ih =>
    intro a ha
    rw [Pf_cons] at ha
    rcases List.mem_append.mp ha with h | h
    · exact pos_wordP _ _ _ a h
    · exact ih a h

theorem pos_Qf (L : List (ℕ × ℕ × ℕ)) : ∀ a ∈ Qf L, 0 < a := by
  induction L with
  | nil => simp [Qf]
  | cons x L ih =>
    intro a ha
    rw [Qf_cons] at ha
    rcases List.mem_append.mp ha with h | h
    · exact pos_wordQ _ _ _ a h
    · exact ih a h

theorem pos_wordU (L : List (ℕ × ℕ × ℕ)) : ∀ a ∈ wordU L, 0 < a := by
  intro a ha
  rw [wordU_eq] at ha
  simp only [List.mem_append, List.mem_cons, List.not_mem_nil, or_false] at ha
  rcases ha with (h | h) | h
  · omega
  · exact pos_Pf L a h
  · omega

theorem pos_wordV (L : List (ℕ × ℕ × ℕ)) : ∀ a ∈ wordV L, 0 < a := by
  intro a ha
  rw [wordV_eq] at ha
  simp only [List.mem_append, List.mem_cons, List.not_mem_nil, or_false] at ha
  rcases ha with (h | h) | h
  · omega
  · exact pos_Qf L a h
  · omega

theorem pos_wordS (L : List (ℕ × ℕ × ℕ)) : ∀ a ∈ wordS L, 0 < a := by
  intro a ha
  rcases List.mem_append.mp ha with h | h
  · exact pos_wordU L a h
  · exact pos_wordV L a h

theorem wordS_ne_nil (L : List (ℕ × ℕ × ℕ)) : wordS L ≠ [] := by
  simp [wordS, wordU]

theorem length_wordS (L : List (ℕ × ℕ × ℕ)) : (wordS L).length = 2 * halfLen L := by
  obtain ⟨h1, -, h3, -⟩ := counts L
  simp [wordS, h1, h3]; ring

theorem sum_wordS (L : List (ℕ × ℕ × ℕ)) : (wordS L).sum = 2 * halfSum L := by
  obtain ⟨-, h2, -, h4⟩ := counts L
  simp [wordS, h2, h4]; ring

theorem denom_wordS (L : List (ℕ × ℕ × ℕ)) : denom (wordS L) = bigH L * bigE L := by
  simp only [denom, length_wordS, sum_wordS, bigH, bigE]
  ring

theorem carry_wordS (L : List (ℕ × ℕ × ℕ)) :
    carry (wordS L) = bigE L * (carry (wordU L) + 2 ^ (halfSum L + 1)) := by
  obtain ⟨h1, h2, h3, h4⟩ := counts L
  have h := carry_diff L
  have hS : carry (wordS L) = 3 ^ halfLen L * carry (wordU L) + 2 ^ halfSum L * carry (wordV L) := by
    simp only [wordS, carry_append, h3, h2]
  rw [hS]
  have : carry (wordV L) = carry (wordU L) + 2 * bigE L := by linarith
  rw [this]
  simp only [bigE, pow_succ]
  ring

theorem bigE_pos (L : List (ℕ × ℕ × ℕ)) : 0 < bigE L := by
  unfold bigE; positivity

theorem carry_rotate_pos (L : List (ℕ × ℕ × ℕ)) (n : ℕ) : 0 < carry ((wordS L).rotate n) :=
  carry_pos (fun h => wordS_ne_nil L (List.rotate_eq_nil_iff.mp h))
    (fun a ha => pos_wordS L a (List.mem_rotate.mp ha))

/-! The conductor -/

theorem gcd_two_mul_odd {H M : ℤ} (hH : Odd H) (N : ℤ) (hM : M = N - H) :
    Int.gcd H (2 * M) = Int.gcd H N := by
  rw [Int.gcd_right_eq_iff]
  intro c hc
  have hcodd : Odd c := by
    have : Odd (c * (H / c)) := by
      rw [Int.mul_ediv_cancel' hc]; exact hH
    exact (Int.odd_mul.mp this).1
  have hcop : IsCoprime c 2 := by
    rw [Int.isCoprime_iff_gcd_eq_one]
    obtain ⟨k, hk⟩ := hcodd
    rw [hk]; simp [Int.gcd_comm]
  constructor
  · intro h
    have h1 : c ∣ M := hcop.dvd_of_dvd_mul_left h
    rw [hM] at h1
    exact (dvd_sub_left hc).mp h1
  · intro h
    have h1 : c ∣ M := by rw [hM]; exact dvd_sub h hc
    exact h1.mul_left 2

theorem conductor_eq {L : List (ℕ × ℕ × ℕ)} (hH : 0 < bigH L) :
    conductor (wordS L) = bigH L / (Int.gcd (bigH L) (carry (wordU L) + carry (wordV L)) : ℤ) := by
  have hE := bigE_pos L
  have hodd : Odd (bigH L) := by
    have h2 : Even ((2:ℤ) ^ halfSum L) := Int.even_pow.mpr ⟨even_two, by simp [halfSum]⟩
    exact h2.sub_odd (Odd.pow (by decide))
  set N := carry (wordU L) + 2 ^ (halfSum L + 1) with hN
  have hdiff := carry_diff L
  have hsum : carry (wordU L) + carry (wordV L) = 2 * (N - bigH L) := by
    have : carry (wordV L) = carry (wordU L) + 2 * bigE L := by linarith
    rw [this, hN]; simp only [bigE, bigH, pow_succ]; ring
  have hg : Int.gcd (bigH L) (carry (wordU L) + carry (wordV L)) = Int.gcd (bigH L) N := by
    rw [hsum]; exact gcd_two_mul_odd hodd N rfl
  rw [hg]
  unfold conductor
  rw [denom_wordS, carry_wordS, ← hN, mul_comm (bigE L) N]
  rw [Int.gcd_mul_right, Nat.cast_mul, Int.natCast_natAbs, abs_of_pos hE]
  have hgpos : 0 < (Int.gcd (bigH L) N : ℤ) := by
    exact_mod_cast Int.gcd_pos_of_ne_zero_left N hH.ne'
  obtain ⟨H1, hH1⟩ := Int.gcd_dvd_left (a := bigH L) (b := N)
  generalize (Int.gcd (bigH L) N : ℤ) = g at hgpos hH1 ⊢
  have e1 : bigH L * bigE L = (g * bigE L) * H1 := by rw [hH1]; ring
  rw [e1, Int.mul_ediv_cancel_left _ (by positivity), hH1, Int.mul_ediv_cancel_left _ hgpos.ne']

/-! Admitting forcings -/

theorem denom_wordS_pos {L : List (ℕ × ℕ × ℕ)} (hH : 0 < bigH L) : 0 < denom (wordS L) := by
  rw [denom_wordS]; exact mul_pos hH (bigE_pos L)

theorem denom_wordS_odd (L : List (ℕ × ℕ × ℕ)) : Odd (denom (wordS L)) :=
  denom_odd (wordS_ne_nil L) (pos_wordS L)

theorem dvd_of_conductor_dvd {D C d : ℤ} (hD : 0 < D) (h : D / (Int.gcd D C : ℤ) ∣ d) :
    D ∣ d * C := by
  have hg : 0 < (Int.gcd D C : ℤ) := by exact_mod_cast Int.gcd_pos_of_ne_zero_left C hD.ne'
  obtain ⟨D', hD'⟩ := Int.gcd_dvd_left (a := D) (b := C)
  obtain ⟨C', hC'⟩ := Int.gcd_dvd_right (a := D) (b := C)
  obtain ⟨k, hk⟩ := h
  generalize (Int.gcd D C : ℤ) = g at hg hD' hC' hk
  have e1 : D / g = D' := by rw [hD', Int.mul_ediv_cancel_left _ hg.ne']
  rw [e1] at hk
  exact ⟨k * C', by rw [hk, hC', hD']; ring⟩

theorem seed_spec {L : List (ℕ × ℕ × ℕ)} (hH : 0 < bigH L) {d : ℤ} (hA : Admits L d) :
    seed L d * denom (wordS L) = d * carry (wordS L) :=
  Int.ediv_mul_cancel (dvd_of_conductor_dvd (denom_wordS_pos hH) hA.2.2)

theorem admits_conductor {L : List (ℕ × ℕ × ℕ)} (hH : 0 < bigH L) :
    Admits L (conductor (wordS L)) := by
  have hD := denom_wordS_pos hH
  have hdvd : conductor (wordS L) ∣ denom (wordS L) := by
    unfold conductor
    exact ⟨(Int.gcd (denom (wordS L)) (carry (wordS L)) : ℤ),
      (Int.ediv_mul_cancel (Int.gcd_dvd_left _ _)).symm⟩
  refine ⟨?_, ?_, dvd_rfl⟩
  · unfold conductor
    exact Int.ediv_pos_of_pos_of_dvd hD (by positivity) (Int.gcd_dvd_left _ _)
  · have h := denom_wordS_odd L
    obtain ⟨k, hk⟩ := hdvd
    rw [hk] at h
    exact (Int.odd_mul.mp h).1

/-! The source orbit -/

theorem phase_mul {L : List (ℕ × ℕ × ℕ)} (hH : 0 < bigH L) {d : ℤ} (hA : Admits L d) (n : ℕ) :
    phase L d n * denom (wordS L) = d * carry ((wordS L).rotate n) :=
  orbit_fixed (wordS_ne_nil L) (pos_wordS L) hA.2.1 (seed_spec hH hA) n

theorem phase_pos {L : List (ℕ × ℕ × ℕ)} (hH : 0 < bigH L) {d : ℤ} (hA : Admits L d) (n : ℕ) :
    0 < phase L d n := by
  have h := phase_mul hH hA n
  have h1 : 0 < d * carry ((wordS L).rotate n) := mul_pos hA.1 (carry_rotate_pos L n)
  rw [← h] at h1
  exact (mul_pos_iff_of_pos_right (denom_wordS_pos hH)).mp h1

theorem phase_facts {L : List (ℕ × ℕ × ℕ)} (hH : 0 < bigH L) {d : ℤ} (hA : Admits L d) (n : ℕ) :
    Odd (phase L d n) ∧ padicValInt 2 (3 * phase L d n + d) = ((wordS L).rotate n).headD 0 ∧
      3 * phase L d n + d = 2 ^ (((wordS L).rotate n).headD 0) * phase L d (n + 1) :=
  orbit_odd (wordS_ne_nil L) (pos_wordS L) hA.2.1 (seed_spec hH hA) n

theorem phase_period {L : List (ℕ × ℕ × ℕ)} (hH : 0 < bigH L) {d : ℤ} (hA : Admits L d) :
    (fstep d)^[2 * halfLen L] (phase L d 0) = phase L d 0 := by
  have h := orbit_periodic (wordS_ne_nil L) (pos_wordS L) hA.2.1 (seed_spec hH hA)
    (denom_wordS_pos hH)
  rw [length_wordS] at h
  exact h

theorem phase_add_period {L : List (ℕ × ℕ × ℕ)} (hH : 0 < bigH L) {d : ℤ} (hA : Admits L d)
    (n : ℕ) : phase L d (n + 2 * halfLen L) = phase L d n := by
  unfold phase
  rw [Function.iterate_add_apply]
  exact congrArg _ (phase_period hH hA)

theorem phase_sub_phase_t {L : List (ℕ × ℕ × ℕ)} (hH : 0 < bigH L) {d : ℤ} (hA : Admits L d) :
    phase L d 0 - phase L d (halfLen L) = 2 * d := by
  obtain ⟨h1, h2, h3, h4⟩ := counts L
  have hD := denom_wordS_pos hH
  have e0 := phase_mul hH hA 0
  have et := phase_mul hH hA (halfLen L)
  have hrot : (wordS L).rotate (halfLen L) = wordV L ++ wordU L := by
    rw [wordS, ← h1]; exact List.rotate_append_length_eq _ _
  rw [hrot, carry_append, h1, h4] at et
  have hS : carry (wordS L) = 3 ^ halfLen L * carry (wordU L) + 2 ^ halfSum L * carry (wordV L) := by
    simp only [wordS, carry_append, h3, h2]
  rw [List.rotate_zero, hS] at e0
  have hdiff := carry_diff L
  have hden := denom_wordS L
  rw [hden] at e0 et
  have : (phase L d 0 - phase L d (halfLen L)) * (bigH L * bigE L) = 2 * d * (bigH L * bigE L) := by
    have hCV : carry (wordV L) = carry (wordU L) + 2 * bigE L := by linarith
    have hH' : bigH L = 2 ^ halfSum L - 3 ^ halfLen L := rfl
    calc (phase L d 0 - phase L d (halfLen L)) * (bigH L * bigE L)
        = phase L d 0 * (bigH L * bigE L) - phase L d (halfLen L) * (bigH L * bigE L) := by ring
      _ = d * (3 ^ halfLen L * carry (wordU L) + 2 ^ halfSum L * carry (wordV L)) -
          d * (3 ^ halfLen L * carry (wordV L) + 2 ^ halfSum L * carry (wordU L)) := by
          rw [e0, et]
      _ = 2 * d * (bigH L * bigE L) := by
          rw [hCV, hH']; simp only [bigE]; ring
  exact mul_right_cancel₀ (mul_pos hH (bigE_pos L)).ne' this

/-! The first letters -/

theorem wordS_head {L : List (ℕ × ℕ × ℕ)} (hL : L ≠ []) :
    ∃ A, wordS L = 1 :: 1 :: 3 :: 2 :: A := by
  obtain ⟨⟨u, v, w⟩, L', rfl⟩ := List.exists_cons_of_ne_nil hL
  exact ⟨((wordS ((u, v, w) :: L')).drop 4), by simp [wordS, wordU, wordP, List.replicate_succ]⟩

theorem bigH_odd (L : List (ℕ × ℕ × ℕ)) : Odd (bigH L) := by
  have h2 : Even ((2:ℤ) ^ halfSum L) := Int.even_pow.mpr ⟨even_two, by simp [halfSum]⟩
  exact h2.sub_odd (Odd.pow (by decide))

theorem phase_zero {L : List (ℕ × ℕ × ℕ)} (d : ℤ) : phase L d 0 = seed L d := rfl

theorem fold_core {L : List (ℕ × ℕ × ℕ)} (hL : L ≠ []) (hH : 0 < bigH L) {d : ℤ}
    (hA : Admits L d) :
    ∃ s m : ℤ, phase L d 0 = 55 * d + 64 * s ∧ phase L d 3 = 47 * d + 54 * s ∧
      carry (wordU L) + carry (wordV L) = 4 * m ∧ Odd m ∧
      d * m = bigH L * (27 * d + 32 * s) := by
  obtain ⟨A, hAS⟩ := wordS_head hL
  have hd := hA.2.1
  have f0 := phase_facts hH hA 0
  have f1 := phase_facts hH hA 1
  have f2 := phase_facts hH hA 2
  have f3 := phase_facts hH hA 3
  rw [hAS] at f0 f1 f2
  simp [List.rotate_cons_succ] at f0 f1 f2
  have hdo : d % 2 = 1 := Int.odd_iff.mp hd
  have h3o : phase L d 3 % 2 = 1 := Int.odd_iff.mp f3.1
  obtain ⟨-, -, e0⟩ := f0
  obtain ⟨-, -, e1⟩ := f1
  obtain ⟨-, -, e2⟩ := f2
  have hx : phase L d 0 = 55 * d + 64 * ((phase L d 0 - 55 * d) / 64) := by omega
  have h3 : phase L d 3 = 47 * d + 54 * ((phase L d 0 - 55 * d) / 64) := by omega
  set s := (phase L d 0 - 55 * d) / 64 with hs
  -- the fixed-point relation
  have hE := bigE_pos L
  have hseed := seed_spec hH hA
  rw [denom_wordS, carry_wordS] at hseed
  set N := carry (wordU L) + 2 ^ (halfSum L + 1) with hN
  have hxH : phase L d 0 * bigH L = d * N := by
    have : (phase L d 0 * bigH L - d * N) * bigE L = 0 := by
      rw [phase_zero]; linear_combination hseed
    rcases mul_eq_zero.mp this with h | h
    · linarith
    · exact absurd h hE.ne'
  have hdiff := carry_diff L
  have hsum : carry (wordU L) + carry (wordV L) = 2 * (N - bigH L) := by
    have : carry (wordV L) = carry (wordU L) + 2 * bigE L := by linarith
    rw [this, hN]; simp only [bigE, bigH, pow_succ]; ring
  have hM : d * (N - bigH L) = 2 * (bigH L * (27 * d + 32 * s)) := by
    rw [hx] at hxH
    linear_combination (-1 : ℤ) * hxH + 0 * hsum
  have hMeven : Even (N - bigH L) := by
    have h2 : Even (d * (N - bigH L)) := ⟨bigH L * (27 * d + 32 * s), by rw [hM]; ring⟩
    rcases Int.even_mul.mp h2 with h | h
    · exact absurd (Int.not_even_iff_odd.mpr hd) (by simpa using h)
    · exact h
  obtain ⟨m, hm⟩ := hMeven
  have hdm : d * m = bigH L * (27 * d + 32 * s) := by
    have : 2 * (d * m) = 2 * (bigH L * (27 * d + 32 * s)) := by
      rw [← hM, hm]; ring
    exact mul_left_cancel₀ (by norm_num) this
  have hmo : Odd m := by
    have hZo : Odd (27 * d + 32 * s) := by
      rw [Int.odd_iff]; omega
    have : Odd (d * m) := by rw [hdm]; exact (bigH_odd L).mul hZo
    exact (Int.odd_mul.mp this).2
  exact ⟨s, m, hx, h3, by rw [hsum, hm]; ring, hmo, hdm⟩

theorem fold_chain {L : List (ℕ × ℕ × ℕ)} (hL : L ≠ []) (hH : 0 < bigH L) {d : ℤ}
    (hA : Admits L d) :
    phase L d 0 - phase L d (halfLen L) = 2 * d ∧
    padicValInt 2 (carry (wordU L) + carry (wordV L)) = 2 ∧
    4 ∣ phase L d 0 + phase L d (halfLen L) ∧
    padicValInt 2 (3 * ((phase L d 0 + phase L d (halfLen L)) / 4) + d) = 1 ∧
    padicValInt 2 (3 * fstep d ((phase L d 0 + phase L d (halfLen L)) / 4) + d) = 2 ∧
    padicValInt 2 (3 * fstep d (fstep d ((phase L d 0 + phase L d (halfLen L)) / 4)) + d) = 1 ∧
    (fstep d)^[3] ((phase L d 0 + phase L d (halfLen L)) / 4) = phase L d 3 := by
  obtain ⟨s, m, hx0, hx3, hm, hmo, -⟩ := fold_core hL hH hA
  have hsub := phase_sub_phase_t hH hA
  have hdo : d % 2 = 1 := Int.odd_iff.mp hA.2.1
  have hZ : (phase L d 0 + phase L d (halfLen L)) / 4 = 27 * d + 32 * s := by omega
  have hdvd : 4 ∣ phase L d 0 + phase L d (halfLen L) := by omega
  rw [hZ]
  have s1 := fstep_eq (d := d) (x := 27 * d + 32 * s) (y := 41 * d + 48 * s) (e := 1)
    (by ring) (by rw [Int.odd_iff]; omega)
  have s2 := fstep_eq (d := d) (x := 41 * d + 48 * s) (y := 31 * d + 36 * s) (e := 2)
    (by ring) (by rw [Int.odd_iff]; omega)
  have s3 := fstep_eq (d := d) (x := 31 * d + 36 * s) (y := 47 * d + 54 * s) (e := 1)
    (by ring) (by rw [Int.odd_iff]; omega)
  refine ⟨hsub, ?_, hdvd, s1.2, ?_, ?_, ?_⟩
  · have : carry (wordU L) + carry (wordV L) = 2 ^ 2 * m := by rw [hm]; norm_num
    rw [this]; exact padicValInt_two_pow_mul 2 m hmo
  · rw [s1.1]; exact s2.2
  · rw [s1.1, s2.1]; exact s3.2
  · simp only [Function.iterate_succ, Function.iterate_zero, Function.comp, id]
    rw [s1.1, s2.1, s3.1, hx3]

/-! The folded seed is not a carry -/

theorem coalesce_aux (f : ℤ → ℤ) (x z : ℤ) (t : ℕ) (ht : 3 ≤ 2 * t) (hx : f^[2 * t] x = x)
    (hz : f^[t] z = z) (h3 : f^[3] z = f^[3] x) : f^[t] x = x := by
  have c1 : f^[3] (f^[t] x) = f^[3] x := by
    calc f^[3] (f^[t] x) = f^[3 + t] x := (Function.iterate_add_apply f 3 t x).symm
      _ = f^[t + 3] x := by rw [add_comm]
      _ = f^[t] (f^[3] x) := Function.iterate_add_apply f t 3 x
      _ = f^[t] (f^[3] z) := by rw [h3]
      _ = f^[t + 3] z := (Function.iterate_add_apply f t 3 z).symm
      _ = f^[3 + t] z := by rw [add_comm]
      _ = f^[3] (f^[t] z) := Function.iterate_add_apply f 3 t z
      _ = f^[3] z := by rw [hz]
      _ = f^[3] x := h3
  have c2 : f^[2 * t] (f^[t] x) = f^[t] x := by
    calc f^[2 * t] (f^[t] x) = f^[2 * t + t] x := (Function.iterate_add_apply f _ _ x).symm
      _ = f^[t + 2 * t] x := by rw [add_comm]
      _ = f^[t] (f^[2 * t] x) := Function.iterate_add_apply f _ _ x
      _ = f^[t] x := by rw [hx]
  calc f^[t] x = f^[2 * t] (f^[t] x) := c2.symm
    _ = f^[(2 * t - 3) + 3] (f^[t] x) := by rw [Nat.sub_add_cancel ht]
    _ = f^[2 * t - 3] (f^[3] (f^[t] x)) := Function.iterate_add_apply f _ _ _
    _ = f^[2 * t - 3] (f^[3] x) := by rw [c1]
    _ = f^[(2 * t - 3) + 3] x := (Function.iterate_add_apply f _ _ x).symm
    _ = x := by rw [Nat.sub_add_cancel ht]; exact hx

theorem halfLen_ge (L : List (ℕ × ℕ × ℕ)) : 6 ≤ halfLen L := by
  unfold halfLen; omega

theorem not_carry {L : List (ℕ × ℕ × ℕ)} (hL : L ≠ []) (hH : 0 < bigH L) :
    4 ∣ carry (wordU L) + carry (wordV L) ∧
    ∀ W : List ℕ, (∀ a ∈ W, 0 < a) → W.length = halfLen L → W.sum = halfSum L →
      carry W ≠ (carry (wordU L) + carry (wordV L)) / 4 := by
  have hA := admits_conductor hH
  set d := conductor (wordS L) with hd
  obtain ⟨s, m, hx0, hx3, hm, hmo, hdm⟩ := fold_core hL hH hA
  have hdiv : (carry (wordU L) + carry (wordV L)) / 4 = m := by
    rw [hm]; exact Int.mul_ediv_cancel_left _ (by norm_num)
  refine ⟨⟨m, hm⟩, ?_⟩
  intro W hWpos hWlen hWsum hWc
  rw [hdiv] at hWc
  have hsub := phase_sub_phase_t hH hA
  have hdo : d % 2 = 1 := Int.odd_iff.mp hA.2.1
  have hZ : (phase L d 0 + phase L d (halfLen L)) / 4 = 27 * d + 32 * s := by omega
  have hWne : W ≠ [] := by
    intro h; have := halfLen_ge L; rw [h] at hWlen; simp at hWlen; omega
  have hdenW : denom W = bigH L := by
    simp only [denom, hWlen, hWsum, bigH]
  have hZW : (27 * d + 32 * s) * denom W = d * carry W := by
    rw [hdenW, hWc]; linear_combination (-1 : ℤ) * hdm
  have hper := orbit_periodic hWne hWpos hA.2.1 hZW (by rw [hdenW]; exact hH)
  rw [hWlen] at hper
  have hchain := (fold_chain hL hH hA).2.2.2.2.2.2
  rw [hZ] at hchain
  have hx := phase_period hH hA
  have key := coalesce_aux (fstep d) (phase L d 0) (27 * d + 32 * s) (halfLen L)
    (by have := halfLen_ge L; omega) hx hper hchain
  have : phase L d (halfLen L) = phase L d 0 := key
  omega

/-! The second coalescing seed -/

theorem head_u0 (v w : ℕ) (L' : List (ℕ × ℕ × ℕ)) :
    (∃ A, wordS ((0, v, w) :: L') = 1 :: 1 :: 3 :: 2 :: 5 :: A) ∧
      ∃ B, wordV ((0, v, w) :: L') = 5 :: 1 :: 1 :: 3 :: B := by
  refine ⟨⟨((wordS ((0, v, w) :: L')).drop 5), ?_⟩, ⟨((wordV ((0, v, w) :: L')).drop 4), ?_⟩⟩
  · simp [wordS, wordU, wordP, List.replicate_succ]
  · simp [wordV, wordQ]

theorem rotate_t (L : List (ℕ × ℕ × ℕ)) (j : ℕ) :
    (wordS L).rotate (halfLen L + j) = (wordV L ++ wordU L).rotate j := by
  obtain ⟨h1, -, -, -⟩ := counts L
  have hrot : (wordS L).rotate (halfLen L) = wordV L ++ wordU L := by
    rw [wordS, ← h1]; exact List.rotate_append_length_eq _ _
  rw [← hrot, List.rotate_rotate]

theorem div512 (M x5 d : ℤ) (h : 9 * M = 512 * (8 * x5 - d)) : M = 512 * (M / 512) := by
  omega

theorem odd512 (J x5 d : ℤ) (h : 9 * (512 * J) = 512 * (8 * x5 - d)) (hx : x5 % 2 = 1)
    (hd : d % 2 = 1) : J % 2 = 1 := by
  omega

theorem J_arith {d x0 x1 x2 x3 x4 x5 y0 y1 y2 y3 y4 : ℤ} (hd : d % 2 = 1) (hdp : 0 < d)
    (hy0 : 0 < y0) (hsub : x0 - y0 = 2 * d) (e0 : 3 * x0 + d = 2 * x1)
    (e1 : 3 * x1 + d = 2 * x2) (e2 : 3 * x2 + d = 8 * x3) (e3 : 3 * x3 + d = 4 * x4)
    (e4 : 3 * x4 + d = 32 * x5) (hx5 : x5 % 2 = 1) (k0 : 3 * y0 + d = 32 * y1)
    (k1 : 3 * y1 + d = 2 * y2) (k2 : 3 * y2 + d = 2 * y3) (k3 : 3 * y3 + d = 8 * y4) :
    27 * x0 - 13 * d = 512 * ((27 * x0 - 13 * d) / 512) ∧ 0 < (27 * x0 - 13 * d) / 512 ∧
      (27 * x0 - 13 * d) / 512 % 2 = 1 ∧ 3 * ((27 * x0 - 13 * d) / 512) + d = 2 * y4 ∧
      (27 * x0 - 13 * d) / 512 ≠ y3 := by
  have hM9 : 9 * (27 * x0 - 13 * d) = 512 * (8 * x5 - d) := by linarith
  have hy3 : 128 * y3 = 27 * y0 + 169 * d := by linarith
  have hy4 : 1024 * y4 = 81 * y0 + 635 * d := by linarith
  have h1 : 27 * x0 - 13 * d = 512 * ((27 * x0 - 13 * d) / 512) := div512 _ x5 d hM9
  have hJ := h1
  generalize (27 * x0 - 13 * d) / 512 = J at hJ h1 ⊢
  have hMpos : 0 < 27 * x0 - 13 * d := by linarith
  refine ⟨h1, by linarith, ?_, by linarith, ?_⟩
  · exact odd512 J x5 d (by rw [← h1]; exact hM9) hx5 hd
  · intro h; subst h; linarith

theorem J_facts {L : List (ℕ × ℕ × ℕ)} {v w : ℕ} {L' : List (ℕ × ℕ × ℕ)}
    (hLe : L = (0, v, w) :: L') (hH : 0 < bigH L) {d : ℤ} (hA : Admits L d) :
    512 ∣ 27 * phase L d 0 - 13 * d ∧
    0 < (27 * phase L d 0 - 13 * d) / 512 ∧
    Odd ((27 * phase L d 0 - 13 * d) / 512) ∧
    padicValInt 2 (3 * ((27 * phase L d 0 - 13 * d) / 512) + d) = 1 ∧
    fstep d ((27 * phase L d 0 - 13 * d) / 512) = phase L d (halfLen L + 4) ∧
    ∀ i, phase L d i ≠ (27 * phase L d 0 - 13 * d) / 512 := by
  subst hLe
  obtain ⟨⟨A, hAS⟩, ⟨B, hBV⟩⟩ := head_u0 v w L'
  set L := (0, v, w) :: L' with hLdef
  have hd := hA.2.1
  have hdo : d % 2 = 1 := Int.odd_iff.mp hd
  have hdpos := hA.1
  have f0 := phase_facts hH hA 0
  have f1 := phase_facts hH hA 1
  have f2 := phase_facts hH hA 2
  have f3 := phase_facts hH hA 3
  have f4 := phase_facts hH hA 4
  have f5 := phase_facts hH hA 5
  have g0 := phase_facts hH hA (halfLen L + 0)
  have g1 := phase_facts hH hA (halfLen L + 1)
  have g2 := phase_facts hH hA (halfLen L + 2)
  have g3 := phase_facts hH hA (halfLen L + 3)
  have g4 := phase_facts hH hA (halfLen L + 4)
  rw [hAS] at f0 f1 f2 f3 f4
  simp [List.rotate_cons_succ] at f0 f1 f2 f3 f4
  rw [rotate_t, hBV] at g0 g1 g2 g3
  simp [List.rotate_cons_succ] at g0 g1 g2 g3
  have hsub := phase_sub_phase_t hH hA
  have hxt := phase_pos hH hA (halfLen L)
  have hx5 : phase L d 5 % 2 = 1 := Int.odd_iff.mp f5.1
  have hy4 : phase L d (halfLen L + 4) % 2 = 1 := Int.odd_iff.mp g4.1
  obtain ⟨-, -, e0⟩ := f0
  obtain ⟨-, -, e1⟩ := f1
  obtain ⟨-, -, e2⟩ := f2
  obtain ⟨-, -, e3⟩ := f3
  obtain ⟨-, -, e4⟩ := f4
  obtain ⟨-, -, k0⟩ := g0
  obtain ⟨-, -, k1⟩ := g1
  obtain ⟨-, -, k2⟩ := g2
  obtain ⟨-, -, k3⟩ := g3
  have ar := J_arith (x0 := phase L d 0) (x1 := phase L d 1) (x2 := phase L d 2)
    (x3 := phase L d 3) (x4 := phase L d 4) (x5 := phase L d 5) (y0 := phase L d (halfLen L))
    (y1 := phase L d (halfLen L + 1)) (y2 := phase L d (halfLen L + 2))
    (y3 := phase L d (halfLen L + 3)) (y4 := phase L d (halfLen L + 4)) hdo hdpos hxt hsub
    (by linarith) (by linarith) (by linarith) (by linarith)
    (by linarith) hx5 (by linarith) (by linarith) (by linarith) (by linarith)
  obtain ⟨hJ, hJpos, hJodd', hJ4, hJne⟩ := ar
  have hdvd : 512 ∣ 27 * phase L d 0 - 13 * d := ⟨_, hJ⟩
  set J := (27 * phase L d 0 - 13 * d) / 512 with hJdef
  have hJodd : Odd J := Int.odd_iff.mpr hJodd'
  have hstep := fstep_eq (d := d) (x := J) (y := phase L d (halfLen L + 4)) (e := 1)
    (by rw [pow_one]; exact hJ4) g4.1
  refine ⟨hdvd, hJpos, hJodd, hstep.2, hstep.1, ?_⟩
  intro i hi
  have hper := phase_period hH hA
  -- J lies on the cycle, so its predecessor on the cycle is the phase t + 3
  have h1 : (fstep d)^[2 * halfLen L] J = J := by
    rw [← hi]
    calc (fstep d)^[2 * halfLen L] (phase L d i) = phase L d (2 * halfLen L + i) :=
          (Function.iterate_add_apply _ _ _ _).symm
      _ = phase L d (i + 2 * halfLen L) := by rw [add_comm]
      _ = phase L d i := phase_add_period hH hA i
  have h2 : J = phase L d (halfLen L + 3) := by
    have hpos2 : 1 ≤ 2 * halfLen L := by have := halfLen_ge L; omega
    calc J = (fstep d)^[(2 * halfLen L - 1) + 1] J := by rw [Nat.sub_add_cancel hpos2]; exact h1.symm
      _ = (fstep d)^[2 * halfLen L - 1] (fstep d J) := Function.iterate_succ_apply _ _ _
      _ = (fstep d)^[2 * halfLen L - 1] (phase L d (halfLen L + 4)) := by rw [hstep.1]
      _ = phase L d ((2 * halfLen L - 1) + (halfLen L + 4)) :=
          (Function.iterate_add_apply _ _ _ _).symm
      _ = phase L d ((halfLen L + 3) + 2 * halfLen L) := by
          congr 1; have := halfLen_ge L; omega
      _ = phase L d (halfLen L + 3) := phase_add_period hH hA _
  exact hJne h2

/-! Prefix clocks and equal-half cuts -/

def prefDiff (A B : List ℕ) (i : ℕ) : ℤ := ((B.take i).sum : ℤ) - ((A.take i).sum : ℤ)

def NZ (δ : ℤ) (A B : List ℕ) : Prop :=
  ∀ i, 0 < i → i ≤ A.length → δ + prefDiff A B i ≠ 0

theorem prefDiff_append {A1 A2 B1 B2 : List ℕ} (hlen : A1.length = B1.length) {i : ℕ}
    (hi : A1.length ≤ i) :
    prefDiff (A1 ++ A2) (B1 ++ B2) i =
      prefDiff A1 B1 A1.length + prefDiff A2 B2 (i - A1.length) := by
  unfold prefDiff
  have a1 : A1.take i = A1 := List.take_of_length_le hi
  have b1 : B1.take i = B1 := List.take_of_length_le (hlen ▸ hi)
  have a2 : A1.take A1.length = A1 := List.take_length
  have b2 : B1.take A1.length = B1 := List.take_of_length_le hlen.ge
  rw [List.take_append, List.take_append, a1, b1, a2, b2, ← hlen]
  simp only [List.sum_append, Nat.cast_add]
  ring

theorem NZ_append {δ : ℤ} {A1 A2 B1 B2 : List ℕ} (hlen : A1.length = B1.length)
    (h1 : NZ δ A1 B1) (h2 : NZ (δ + prefDiff A1 B1 A1.length) A2 B2) :
    NZ δ (A1 ++ A2) (B1 ++ B2) := by
  intro i hi hle
  by_cases hc : i ≤ A1.length
  · have e1 : prefDiff (A1 ++ A2) (B1 ++ B2) i = prefDiff A1 B1 i := by
      unfold prefDiff
      rw [List.take_append_of_le_length hc, List.take_append_of_le_length (by omega)]
    rw [e1]; exact h1 i hi hc
  · have hc := not_le.mp hc
    rw [prefDiff_append hlen hc.le]
    rw [List.length_append] at hle
    have := h2 (i - A1.length) (by omega) (by omega)
    rw [← add_assoc]; exact this

theorem NZ_same {δ : ℤ} (hδ : δ ≠ 0) (A : List ℕ) : NZ δ A A := by
  intro i _ _
  simpa [prefDiff] using hδ

theorem prefDiff_full {A B : List ℕ} (hlen : A.length = B.length) :
    prefDiff A B A.length = (B.sum : ℤ) - A.sum := by
  unfold prefDiff
  rw [List.take_length, List.take_of_length_le hlen.ge]

theorem NZ_append' {δ δ' : ℤ} {A1 A2 B1 B2 : List ℕ} (hlen : A1.length = B1.length)
    (hd : δ' = δ + prefDiff A1 B1 A1.length) (h1 : NZ δ A1 B1) (h2 : NZ δ' A2 B2) :
    NZ δ (A1 ++ A2) (B1 ++ B2) := by
  subst hd; exact NZ_append hlen h1 h2

theorem wordP_aligned (u v w : ℕ) :
    wordP u v w = List.replicate u 2 ++ [2, 5] ++ List.replicate v 1 ++ [4, 1, 1] ++
      List.replicate w 1 ++ [1, 2, 1] := by
  have h1 : List.replicate (u + 1) 2 = List.replicate u 2 ++ [2] := List.replicate_succ' ..
  have h2 : List.replicate (w + 3) 1 = [1, 1] ++ List.replicate w 1 ++ [1] := by
    rw [show w + 3 = (2 + w) + 1 by omega, List.replicate_add, List.replicate_add]; simp
  simp [wordP, h1, h2]

theorem wordQ_aligned (u v w : ℕ) :
    wordQ u v w = List.replicate u 2 ++ [3, 1] ++ List.replicate v 1 ++ [1, 2, 5] ++
      List.replicate w 1 ++ [3, 1, 1] := by
  have h2 : List.replicate (v + 2) 1 = [1] ++ List.replicate v 1 ++ [1] := by
    rw [show v + 2 = (1 + v) + 1 by omega, List.replicate_add, List.replicate_add]; simp
  simp [wordQ, h2]

theorem NZ_loop (u v w : ℕ) : NZ 2 (wordP u v w) (wordQ u v w) := by
  rw [wordP_aligned, wordQ_aligned]
  simp only [List.append_assoc]
  refine NZ_append' (δ' := 2) (by simp) (by simp [prefDiff]) (NZ_same (by norm_num) _) ?_
  refine NZ_append' (δ' := -1) (by simp) (by simp [prefDiff]) ?_ ?_
  · intro i hi hle
    simp only [List.length_cons, List.length_nil] at hle
    interval_cases i <;> simp [prefDiff]
  refine NZ_append' (δ' := -1) (by simp) (by simp [prefDiff]) (NZ_same (by norm_num) _) ?_
  refine NZ_append' (δ' := 1) (by simp) (by simp [prefDiff]) ?_ ?_
  · intro i hi hle
    simp only [List.length_cons, List.length_nil] at hle
    interval_cases i <;> simp [prefDiff]
  refine NZ_append' (δ' := 1) (by simp) (by simp [prefDiff]) (NZ_same (by norm_num) _) ?_
  intro i hi hle
  simp only [List.length_cons, List.length_nil] at hle
  interval_cases i <;> simp [prefDiff]

theorem prefDiff_loop (u v w : ℕ) :
    prefDiff (wordP u v w) (wordQ u v w) (wordP u v w).length = 0 := by
  rw [prefDiff_full (by rw [length_wordP, length_wordQ]), sum_wordP, sum_wordQ]; simp

theorem NZ_Pf (L : List (ℕ × ℕ × ℕ)) : NZ 2 (Pf L) (Qf L) := by
  induction L with
  | nil => intro i hi hle; simp [Pf] at hle; omega
  | cons x L ih =>
    rw [Pf_cons, Qf_cons]
    refine NZ_append' (δ' := 2) (by rw [length_wordP, length_wordQ]) ?_ (NZ_loop _ _ _) ih
    rw [prefDiff_loop]; simp

theorem NZ_main (L : List (ℕ × ℕ × ℕ)) :
    NZ 0 ([1, 1, 3] ++ Pf L ++ [2, 1]) ([5, 1, 1] ++ Qf L ++ [1, 1]) := by
  simp only [List.append_assoc]
  refine NZ_append' (δ' := 2) (by simp) (by simp [prefDiff]) ?_ ?_
  · intro i hi hle
    simp only [List.length_cons, List.length_nil] at hle
    interval_cases i <;> simp [prefDiff]
  refine NZ_append' (δ' := 2) (by simp [length_Pf, length_Qf]) ?_ (NZ_Pf L) ?_
  · rw [prefDiff_full (by simp [length_Pf, length_Qf]), sum_Pf, sum_Qf]; simp
  intro i hi hle
  simp only [List.length_cons, List.length_nil] at hle
  interval_cases i <;> simp [prefDiff]

theorem window_sum (A B : List ℕ) (i : ℕ) (hi : i ≤ A.length) (hlen : A.length = B.length) :
    (((A ++ B).rotate i).take A.length).sum + (A.take i).sum = A.sum + (B.take i).sum := by
  have hi' : i ≤ (A ++ B).length := by rw [List.length_append]; omega
  rw [List.rotate_eq_drop_append_take hi', List.drop_append_of_le_length hi,
    List.take_append_of_le_length hi, List.take_append_of_le_length (by
      rw [List.length_append, List.length_drop]; omega), List.take_append,
    List.take_of_length_le (by rw [List.length_drop]; omega), List.length_drop]
  have h1 : A.length - (A.length - i) = i := by omega
  rw [h1, List.sum_append]
  have := List.sum_take_add_sum_drop A i
  omega

theorem prefDiff_ne (L : List (ℕ × ℕ × ℕ)) {i : ℕ} (hi : 0 < i) (hlt : i < halfLen L) :
    prefDiff (wordU L) (wordV L) i ≠ 0 := by
  have hU : wordU L = ([1, 1, 3] ++ Pf L ++ [2, 1]) ++ [3] := by simp [wordU_eq]
  have hV : wordV L = ([5, 1, 1] ++ Qf L ++ [1, 1]) ++ [2] := by simp [wordV_eq]
  have hlen : ([1, 1, 3] ++ Pf L ++ [2, 1]).length + 1 = halfLen L := by
    have := (counts L).1
    rw [hU] at this; simpa using this
  have hle : i ≤ ([1, 1, 3] ++ Pf L ++ [2, 1]).length := by omega
  have h := NZ_main L i hi hle
  have e : prefDiff (wordU L) (wordV L) i =
      prefDiff ([1, 1, 3] ++ Pf L ++ [2, 1]) ([5, 1, 1] ++ Qf L ++ [1, 1]) i := by
    unfold prefDiff
    rw [hU, hV, List.take_append_of_le_length hle, List.take_append_of_le_length (by
      have : ([5, 1, 1] ++ Qf L ++ [1, 1]).length = ([1, 1, 3] ++ Pf L ++ [2, 1]).length := by
        simp [length_Pf, length_Qf]
      omega)]
  rw [e]; simpa using h

theorem cut_iff (L : List (ℕ × ℕ × ℕ)) (i : ℕ) (hi : i < 2 * halfLen L) :
    IsEqualHalfCut (wordS L) (halfLen L) (halfSum L) i ↔ i = 0 ∨ i = halfLen L := by
  obtain ⟨h1, h2, h3, h4⟩ := counts L
  have hlenUV : (wordU L).length = (wordV L).length := by rw [h1, h3]
  have hS : wordS L = wordU L ++ wordV L := rfl
  unfold IsEqualHalfCut
  constructor
  · intro hcut
    by_contra hne
    have hne1 : i ≠ 0 := fun h => hne (Or.inl h)
    have hne2 : i ≠ halfLen L := fun h => hne (Or.inr h)
    by_cases hlt : i < halfLen L
    · have hws := window_sum (wordU L) (wordV L) i (by omega) hlenUV
      rw [h1] at hws
      rw [hS] at hcut
      rw [hcut] at hws
      apply prefDiff_ne L (by omega) hlt
      unfold prefDiff
      omega
    · obtain ⟨k, hk⟩ : ∃ k, i = halfLen L + k := ⟨i - halfLen L, by omega⟩
      subst hk
      have hk' : k < halfLen L := by omega
      have hk0 : 0 < k := by omega
      rw [rotate_t] at hcut
      have hws := window_sum (wordV L) (wordU L) k (by rw [h3]; omega) hlenUV.symm
      rw [h3] at hws
      rw [hcut] at hws
      apply prefDiff_ne L hk0 hk'
      unfold prefDiff
      omega
  · rintro (rfl | rfl)
    · rw [List.rotate_zero, hS, ← h1, List.take_left]
      exact h2
    · have := rotate_t L 0
      rw [add_zero] at this
      rw [this, List.rotate_zero, ← h3, List.take_left]
      exact h4

/-! Primitivity -/

theorem flatten_replicate_comm (V : List ℕ) (j : ℕ) :
    (List.replicate j V).flatten ++ V = V ++ (List.replicate j V).flatten := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [List.replicate_succ, List.flatten_cons, List.append_assoc, ih]

theorem isPrimitive_wordS (L : List (ℕ × ℕ × ℕ)) : IsPrimitive (wordS L) := by
  intro k V hk hS
  obtain ⟨h1, h2, h3, h4⟩ := counts L
  have ht := halfLen_ge L
  obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
  have hlen : (wordS L).length = (j + 1) * V.length := by
    rw [hS]; simp [List.length_flatten, List.map_replicate, List.sum_replicate]
  rw [length_wordS] at hlen
  have hVpos : 0 < V.length := by
    rcases Nat.eq_zero_or_pos V.length with h | h
    · rw [h] at hlen; omega
    · exact h
  have hrot : (wordS L).rotate V.length = wordS L := by
    conv_lhs => rw [hS, List.replicate_succ, List.flatten_cons]
    rw [List.rotate_append_length_eq, flatten_replicate_comm, ← List.flatten_cons,
      ← List.replicate_succ, ← hS]
  have hcut : IsEqualHalfCut (wordS L) (halfLen L) (halfSum L) V.length := by
    unfold IsEqualHalfCut
    rw [hrot]
    have : wordS L = wordU L ++ wordV L := rfl
    rw [this, ← h1, List.take_left]; exact h2
  have hlt : V.length < 2 * halfLen L := by nlinarith
  rcases (cut_iff L _ hlt).mp hcut with h | h
  · omega
  · have hj : j = 1 := by
      rw [h] at hlen; nlinarith
    subst hj
    have hS2 : wordU L ++ wordV L = V ++ V := by
      have : wordS L = wordU L ++ wordV L := rfl
      rw [← this, hS]; simp
    have hUV : wordU L = wordV L := by
      have hinj := List.append_inj hS2 (by rw [h1, h])
      exact hinj.1.trans hinj.2.symm
    have hd := carry_diff L
    rw [hUV] at hd
    have := bigE_pos L
    linarith

/-! The consequences for a single list -/

theorem consequences {L : List (ℕ × ℕ × ℕ)} (hL : L ≠ []) (hH : 0 < bigH L) :
    Consequences L :=
  ⟨carry_diff L, conductor_eq hH, length_wordS L, isPrimitive_wordS L, cut_iff L,
    fun _ hA => fold_chain hL hH hA, not_carry hL hH,
    fun _ _ _ hLe _ hA => J_facts hLe hH hA⟩

/-! Bounded runs -/

def win (Y : List ℕ) (n k : ℕ) : List ℕ := (Y.drop n).take k

theorem win_isInfix (Y : List ℕ) (n k : ℕ) : List.IsInfix (win Y n k) Y :=
  (List.take_prefix k _).isInfix.trans (List.drop_suffix n Y).isInfix

theorem infix_win {X Y : List ℕ} (h : List.IsInfix X Y) : ∃ n, X = win Y n X.length := by
  obtain ⟨s, t, rfl⟩ := h
  refine ⟨s.length, ?_⟩
  simp [win]

theorem infix_split {A B F X : List ℕ} (hX : List.IsInfix X (A ++ (B ++ F)))
    (hk : X.length ≤ B.length) :
    List.IsInfix X (A ++ B) ∨ List.IsInfix X (B ++ F) := by
  obtain ⟨n, hn⟩ := infix_win hX
  by_cases hnA : n < A.length
  · left
    have e : win (A ++ (B ++ F)) n X.length = win (A ++ B) n X.length := by
      unfold win
      rw [← List.append_assoc, List.drop_append_of_le_length (by rw [List.length_append]; omega),
        List.take_append_of_le_length (by rw [List.length_drop, List.length_append]; omega)]
    rw [hn, e]; exact win_isInfix _ _ _
  · right
    have hnA := not_lt.mp hnA
    have e : win (A ++ (B ++ F)) n X.length = win (B ++ F) (n - A.length) X.length := by
      unfold win
      rw [List.drop_append, List.drop_of_length_le hnA]; simp
    rw [hn, e]; exact win_isInfix _ _ _

theorem not_infix_flatten (k a : ℕ) (hk : 1 ≤ k) (S : List (List ℕ))
    (hlen : ∀ b ∈ S, k ≤ b.length)
    (hpair : ∀ A ∈ S, ∀ B ∈ S, ¬ List.IsInfix (List.replicate k a) (A ++ B)) :
    ¬ List.IsInfix (List.replicate k a) S.flatten := by
  induction S with
  | nil =>
    intro h
    have := h.length_le
    simp at this; omega
  | cons A T ih =>
    cases T with
    | nil =>
      intro h
      apply hpair A (by simp) A (by simp)
      simp only [List.flatten_cons, List.flatten_nil, List.append_nil] at h
      exact h.trans (List.prefix_append A A).isInfix
    | cons B T' =>
      intro h
      simp only [List.flatten_cons] at h
      rcases infix_split h (by simpa using hlen B (by simp)) with h1 | h1
      · exact hpair A (by simp) B (by simp) h1
      · refine ih (fun b hb => hlen b (by simp [hb])) (fun A' hA' B' hB' => ?_) ?_
        · exact hpair A' (by simp [hA']) B' (by simp [hB'])
        · simp only [List.flatten_cons]; exact h1

def blockSet : List (List ℕ) :=
  [[1, 1, 3] ++ wordP 0 0 4, wordP 0 0 4, wordP 0 0 8, wordP 0 0 8 ++ [2, 1, 3],
   [5, 1, 1] ++ wordQ 0 0 4, wordQ 0 0 4, wordQ 0 0 8, wordQ 0 0 8 ++ [1, 1, 2]]

theorem blockSet_pair_good : ∀ A ∈ blockSet, ∀ B ∈ blockSet, ∀ a ∈ [1, 2, 3, 4, 5],
    ¬ List.IsInfix (List.replicate 12 a) (A ++ B) := by
  decide +kernel

theorem blockSet_len : ∀ A ∈ blockSet, 12 ≤ A.length := by decide +kernel

theorem blockSet_letters : ∀ A ∈ blockSet, ∀ y ∈ A, y ∈ [1, 2, 3, 4, 5] := by decide +kernel

/-- The word of the two-loop-type list with `a + 1` loops `(0,0,4)` and `b + 1` loops
`(0,0,8)`. -/
def loopList (a b : ℕ) : List (ℕ × ℕ × ℕ) :=
  List.replicate (a + 1) (0, 0, 4) ++ List.replicate (b + 1) (0, 0, 8)

def uBlocks (a b : ℕ) : List (List ℕ) :=
  ([1, 1, 3] ++ wordP 0 0 4) ::
    (List.replicate a (wordP 0 0 4) ++ List.replicate b (wordP 0 0 8) ++
      [wordP 0 0 8 ++ [2, 1, 3]])

def vBlocks (a b : ℕ) : List (List ℕ) :=
  ([5, 1, 1] ++ wordQ 0 0 4) ::
    (List.replicate a (wordQ 0 0 4) ++ List.replicate b (wordQ 0 0 8) ++
      [wordQ 0 0 8 ++ [1, 1, 2]])

theorem map_loopList_P (a b : ℕ) :
    (loopList a b).map (fun x => wordP x.1 x.2.1 x.2.2) =
      wordP 0 0 4 :: (List.replicate a (wordP 0 0 4) ++
        (List.replicate b (wordP 0 0 8) ++ [wordP 0 0 8])) := by
  simp only [loopList, List.map_append, List.map_replicate]
  rw [List.replicate_succ, List.replicate_succ']
  simp

theorem map_loopList_Q (a b : ℕ) :
    (loopList a b).map (fun x => wordQ x.1 x.2.1 x.2.2) =
      wordQ 0 0 4 :: (List.replicate a (wordQ 0 0 4) ++
        (List.replicate b (wordQ 0 0 8) ++ [wordQ 0 0 8])) := by
  simp only [loopList, List.map_append, List.map_replicate]
  rw [List.replicate_succ, List.replicate_succ']
  simp

theorem wordU_loopList (a b : ℕ) : wordU (loopList a b) = (uBlocks a b).flatten := by
  rw [wordU_eq]
  have := map_loopList_P a b
  simp only [Pf, this, uBlocks, List.flatten_cons, List.flatten_append, List.flatten_nil, List.append_nil]
  simp only [List.append_assoc]

theorem wordV_loopList (a b : ℕ) : wordV (loopList a b) = (vBlocks a b).flatten := by
  rw [wordV_eq]
  have := map_loopList_Q a b
  simp only [Qf, this, vBlocks, List.flatten_cons, List.flatten_append, List.flatten_nil, List.append_nil]
  simp only [List.append_assoc]

theorem runs_bounded (a b : ℕ) : RunsBounded 11 (wordS (loopList a b)) := by
  intro x hx
  have hSS : wordS (loopList a b) ++ wordS (loopList a b) =
      (uBlocks a b ++ (vBlocks a b ++ (uBlocks a b ++ vBlocks a b))).flatten := by
    simp only [wordS, wordU_loopList, wordV_loopList, List.flatten_append, List.append_assoc]
  have hmem : ∀ A ∈ uBlocks a b ++ (vBlocks a b ++ (uBlocks a b ++ vBlocks a b)), A ∈ blockSet := by
    intro A hA
    simp only [uBlocks, vBlocks, List.mem_append, List.mem_cons, List.mem_replicate,
      List.cons_append, List.nil_append] at hA
    simp only [blockSet, List.mem_cons, List.not_mem_nil, or_false, List.cons_append,
      List.nil_append]
    tauto
  rw [hSS] at hx
  by_cases hxm : x ∈ [1, 2, 3, 4, 5]
  · refine not_infix_flatten 12 x (by norm_num) _ (fun A hA => blockSet_len A (hmem A hA))
      (fun A hA B hB => blockSet_pair_good A (hmem A hA) B (hmem B hB) x hxm) hx
  · have hmx : x ∈ (uBlocks a b ++ (vBlocks a b ++ (uBlocks a b ++ vBlocks a b))).flatten :=
      hx.subset (List.mem_replicate.mpr ⟨by norm_num, rfl⟩)
    rw [List.mem_flatten] at hmx
    obtain ⟨A, hA, hxA⟩ := hmx
    exact hxm (blockSet_letters A (hmem A hA) x hxA)

/-! Powers of two and three that are close: the irrational rotation -/

theorem exists_step (g0 e δ : ℝ) (_he : e ≠ 0) (hδ : |e| < δ)
    (h : (0 < e ∧ g0 ≤ 0) ∨ (e < 0 ∧ δ ≤ g0)) :
    ∃ s : ℕ, 0 < g0 + s * e ∧ g0 + s * e < δ := by
  rcases h with ⟨he0, hg⟩ | ⟨he0, hg⟩
  · have hef : e < δ := by rwa [abs_of_pos he0] at hδ
    refine ⟨⌊(-g0) / e⌋₊ + 1, ?_, ?_⟩
    · have h1 : (-g0) / e < ⌊(-g0) / e⌋₊ + 1 := Nat.lt_floor_add_one _
      have h2 : -g0 < (⌊(-g0) / e⌋₊ + 1 : ℕ) * e := by
        rw [div_lt_iff₀ he0] at h1; push_cast; linarith
      linarith
    · have h1 : (⌊(-g0) / e⌋₊ : ℝ) ≤ (-g0) / e := Nat.floor_le (div_nonneg (by linarith) he0.le)
      have h2 : (⌊(-g0) / e⌋₊ : ℝ) * e ≤ -g0 := by
        rw [le_div_iff₀ he0] at h1; exact h1
      push_cast
      nlinarith
  · have hu : 0 < -e := by linarith
    have hef : -e < δ := by rwa [abs_of_neg he0] at hδ
    refine ⟨⌊(g0 - δ) / (-e)⌋₊ + 1, ?_, ?_⟩
    · have h1 : (⌊(g0 - δ) / (-e)⌋₊ : ℝ) ≤ (g0 - δ) / (-e) :=
        Nat.floor_le (div_nonneg (by linarith) hu.le)
      have h2 : (⌊(g0 - δ) / (-e)⌋₊ : ℝ) * (-e) ≤ g0 - δ := by
        rw [le_div_iff₀ hu] at h1; exact h1
      push_cast
      nlinarith
    · have h1 : (g0 - δ) / (-e) < ⌊(g0 - δ) / (-e)⌋₊ + 1 := Nat.lt_floor_add_one _
      have h2 : g0 - δ < (⌊(g0 - δ) / (-e)⌋₊ + 1 : ℕ) * (-e) := by
        rw [div_lt_iff₀ hu] at h1; push_cast; linarith
      nlinarith

theorem exp_le_one_add_two_mul {x : ℝ} (h0 : 0 ≤ x) (h1 : x ≤ 1 / 2) : Real.exp x ≤ 1 + 2 * x := by
  have h2 : 1 - x ≤ Real.exp (-x) := by linarith [Real.add_one_le_exp (-x)]
  have h3 : Real.exp x * Real.exp (-x) = 1 := by rw [← Real.exp_add]; simp
  have h4 : 0 < Real.exp x := Real.exp_pos x
  have h5 : Real.exp x * (1 - x) ≤ 1 := by nlinarith
  nlinarith

theorem log_facts :
    0 < 21 * Real.log 2 - 12 * Real.log 3 ∧ 0 < 16 * Real.log 3 - 25 * Real.log 2 ∧
      0 < 11 * Real.log 2 - 6 * Real.log 3 := by
  have h1 : Real.log ((3:ℝ) ^ 4) < Real.log ((2:ℝ) ^ 7) :=
    Real.log_lt_log (by positivity) (by norm_num)
  have h2 : Real.log ((2:ℝ) ^ 25) < Real.log ((3:ℝ) ^ 16) :=
    Real.log_lt_log (by positivity) (by norm_num)
  have h3 : Real.log ((3:ℝ) ^ 6) < Real.log ((2:ℝ) ^ 11) :=
    Real.log_lt_log (by positivity) (by norm_num)
  rw [Real.log_pow, Real.log_pow] at h1 h2 h3
  push_cast at h1 h2 h3
  refine ⟨by linarith, by linarith, by linarith⟩

theorem no_rel (j k : ℕ) (hk : 0 < k) :
    (21 * Real.log 2 - 12 * Real.log 3) * j ≠ (16 * Real.log 3 - 25 * Real.log 2) * k := by
  intro h
  have h1 : ((21 * j + 25 * k : ℕ) : ℝ) * Real.log 2 = ((12 * j + 16 * k : ℕ) : ℝ) * Real.log 3 := by
    push_cast; linarith
  rw [← Real.log_pow, ← Real.log_pow] at h1
  have h2 : (2:ℝ) ^ (21 * j + 25 * k) = 3 ^ (12 * j + 16 * k) :=
    Real.log_injOn_pos (Set.mem_Ioi.mpr (by positivity)) (Set.mem_Ioi.mpr (by positivity)) h1
  have h3 : (2:ℕ) ^ (21 * j + 25 * k) = 3 ^ (12 * j + 16 * k) := by exact_mod_cast h2
  have h4 : Even ((2:ℕ) ^ (21 * j + 25 * k)) := Nat.even_pow.mpr ⟨even_two, by omega⟩
  have h5 : Odd ((3:ℕ) ^ (12 * j + 16 * k)) := Odd.pow (by decide)
  rw [h3] at h4
  exact (Nat.not_even_iff_odd.mpr h5) h4

theorem log_c0 : 0 < 57 * Real.log 2 - 34 * Real.log 3 := by
  have h1 : Real.log ((3:ℝ) ^ 34) < Real.log ((2:ℝ) ^ 57) :=
    Real.log_lt_log (by positivity) (by norm_num)
  rw [Real.log_pow, Real.log_pow] at h1
  push_cast at h1
  linarith

noncomputable def Lam (a b : ℕ) : ℝ :=
  (57 + 21 * a + 25 * b : ℝ) * Real.log 2 - (34 + 12 * a + 16 * b : ℝ) * Real.log 3

theorem exists_lam (δ : ℝ) (hδ : 0 < δ) : ∃ a b : ℕ, 0 < Lam a b ∧ Lam a b < δ := by
  obtain ⟨hα, hβ, -⟩ := log_facts
  have hc0 := log_c0
  obtain ⟨n, hn⟩ := exists_nat_gt ((21 * Real.log 2 - 12 * Real.log 3) / δ)
  have hαδ : 0 < (21 * Real.log 2 - 12 * Real.log 3) / δ := div_pos hα hδ
  have hn0 : 0 < n := by exact_mod_cast hαδ.trans hn
  obtain ⟨j, k, hk0, hkn, hjk⟩ := Real.exists_int_int_abs_mul_sub_le
    ((16 * Real.log 3 - 25 * Real.log 2) / (21 * Real.log 2 - 12 * Real.log 3)) hn0
  have hξ : 0 < (16 * Real.log 3 - 25 * Real.log 2) / (21 * Real.log 2 - 12 * Real.log 3) :=
    div_pos hβ hα
  have hk0' : (0:ℝ) < k := by exact_mod_cast hk0
  have hn1 : (0:ℝ) < n + 1 := by positivity
  have hinv : 1 / ((n:ℝ) + 1) ≤ 1 := by
    rw [div_le_one hn1]; have : (1:ℝ) ≤ n := by exact_mod_cast hn0
    linarith
  have hj0 : 0 ≤ j := by
    have h1 : (-1:ℝ) < j := by
      have := (abs_le.mp hjk).2
      have h2 : 0 < (k:ℝ) * ((16 * Real.log 3 - 25 * Real.log 2) / (21 * Real.log 2 - 12 * Real.log 3)) :=
        mul_pos hk0' hξ
      linarith
    have : (-1:ℤ) < j := by exact_mod_cast h1
    omega
  lift j to ℕ using hj0
  lift k to ℕ using hk0.le
  set α := 21 * Real.log 2 - 12 * Real.log 3 with hαdef
  set β := 16 * Real.log 3 - 25 * Real.log 2 with hβdef
  have hαne : α ≠ 0 := hα.ne'
  have habs : |α * (j:ℝ) - β * k| < δ := by
    have e1 : α * (j:ℝ) - β * k = -(α * ((k:ℝ) * (β / α) - j)) := by
      field_simp; ring
    rw [e1, abs_neg, abs_mul, abs_of_pos hα]
    have h2 : α * |(k:ℝ) * (β / α) - j| ≤ α * (1 / ((n:ℝ) + 1)) := by
      apply mul_le_mul_of_nonneg_left _ hα.le
      simpa using hjk
    have h3 : α * (1 / ((n:ℝ) + 1)) < δ := by
      rw [mul_one_div, div_lt_iff₀ hn1]
      rw [div_lt_iff₀ hδ] at hn
      linarith
    linarith
  have hne : α * (j:ℝ) - β * k ≠ 0 := by
    intro h
    exact no_rel j k (by exact_mod_cast hk0) (by linarith)
  have hLam : ∀ a b : ℕ, Lam a b = (57 * Real.log 2 - 34 * Real.log 3) + α * a - β * b := by
    intro a b; unfold Lam; rw [hαdef, hβdef]; ring
  rcases lt_or_gt_of_ne hne with hneg | hpos
  · -- e < 0
    obtain ⟨s, hs1, hs2⟩ := exists_step ((57 * Real.log 2 - 34 * Real.log 3) + α * ⌈δ / α⌉₊)
      (α * j - β * k) δ hne habs (Or.inr ⟨hneg, by
        have h1 : δ / α ≤ ⌈δ / α⌉₊ := Nat.le_ceil _
        rw [div_le_iff₀ hα] at h1
        nlinarith⟩)
    refine ⟨⌈δ / α⌉₊ + s * j, s * k, ?_, ?_⟩ <;> rw [hLam] <;> push_cast <;> nlinarith
  · obtain ⟨s, hs1, hs2⟩ := exists_step ((57 * Real.log 2 - 34 * Real.log 3) - β * ⌈(57 * Real.log 2 - 34 * Real.log 3) / β⌉₊)
      (α * j - β * k) δ hne habs (Or.inl ⟨hpos, by
        have h1 : (57 * Real.log 2 - 34 * Real.log 3) / β ≤ ⌈(57 * Real.log 2 - 34 * Real.log 3) / β⌉₊ :=
          Nat.le_ceil _
        rw [div_le_iff₀ hβ] at h1
        nlinarith⟩)
    refine ⟨s * j, ⌈(57 * Real.log 2 - 34 * Real.log 3) / β⌉₊ + s * k, ?_, ?_⟩ <;> rw [hLam] <;>
      push_cast <;> nlinarith

theorem close_pow (K : ℕ) (hK : 1 ≤ K) :
    ∃ a b : ℕ, 3 ^ (34 + 12 * a + 16 * b) < 2 ^ (57 + 21 * a + 25 * b) ∧
      K * 2 ^ (57 + 21 * a + 25 * b) ≤ (K + 1) * 3 ^ (34 + 12 * a + 16 * b) := by
  have hK0 : (0:ℝ) < K := by exact_mod_cast hK
  have hK1 : (1:ℝ) ≤ K := by exact_mod_cast hK
  obtain ⟨a, b, hpos, hlt⟩ := exists_lam (1 / (2 * K)) (by positivity)
  set R := 57 + 21 * a + 25 * b with hR
  set t := 34 + 12 * a + 16 * b with ht
  have hLam : Lam a b = (R:ℝ) * Real.log 2 - (t:ℝ) * Real.log 3 := by
    unfold Lam; rw [hR, ht]; push_cast; ring
  rw [hLam] at hpos hlt
  have h2R : Real.log ((2:ℝ) ^ R) = R * Real.log 2 := by rw [Real.log_pow]
  have h3t : Real.log ((3:ℝ) ^ t) = t * Real.log 3 := by rw [Real.log_pow]
  refine ⟨a, b, ?_, ?_⟩
  · have : (3:ℝ) ^ t < 2 ^ R := by
      rw [← Real.log_lt_log_iff (by positivity) (by positivity), h2R, h3t]; linarith
    exact_mod_cast this
  · have hhalf : 1 / (2 * (K:ℝ)) ≤ 1 / 2 := by
      rw [div_le_div_iff₀ (by positivity) (by norm_num)]; linarith
    have hexp := exp_le_one_add_two_mul (x := (R:ℝ) * Real.log 2 - (t:ℝ) * Real.log 3)
      hpos.le (by linarith)
    have e1 : (2:ℝ) ^ R = Real.exp ((R:ℝ) * Real.log 2 - (t:ℝ) * Real.log 3) * 3 ^ t := by
      rw [Real.exp_sub, ← h2R, ← h3t, Real.exp_log (by positivity), Real.exp_log (by positivity)]
      field_simp
    have h3 : (0:ℝ) < 3 ^ t := by positivity
    have h4 : (2:ℝ) ^ R ≤ (1 + 1 / (K:ℝ)) * 3 ^ t := by
      rw [e1]
      apply mul_le_mul_of_nonneg_right _ h3.le
      have : 2 * ((R:ℝ) * Real.log 2 - (t:ℝ) * Real.log 3) < 1 / K := by
        have : 2 * (1 / (2 * (K:ℝ))) = 1 / K := by field_simp
        linarith
      linarith
    have h5 : (K:ℝ) * 2 ^ R ≤ (K + 1) * 3 ^ t := by
      calc (K:ℝ) * 2 ^ R ≤ K * ((1 + 1 / (K:ℝ)) * 3 ^ t) := mul_le_mul_of_nonneg_left h4 hK0.le
        _ = (K + 1) * 3 ^ t := by field_simp
    exact_mod_cast h5

/-! Assembly of the unbounded family -/

theorem halfLen_loopList (a b : ℕ) : halfLen (loopList a b) = 34 + 12 * a + 16 * b := by
  simp [halfLen, loopList, List.map_append, List.map_replicate, List.sum_replicate]; ring

theorem halfSum_loopList (a b : ℕ) : halfSum (loopList a b) = 57 + 21 * a + 25 * b := by
  simp [halfSum, loopList, List.map_append, List.map_replicate, List.sum_replicate]; ring

theorem star_ineq (T H B K Q : ℤ) (hT : 0 < T) (hH : 1 ≤ H) (_hB : 0 ≤ B) (hK6 : 6 ≤ K)
    (hK : 6 * B ≤ K) (hKH : K * H ≤ T) (hQ : 9 * Q ≤ 4 * T ^ 2) :
    B * (H * (H + 2 * T)) < T ^ 2 - Q := by
  have h1 : 6 * B * H ≤ T := by nlinarith
  have h2 : 6 * H ≤ T := by nlinarith
  have a1 : (6 * B * H) * (6 * H) ≤ T * T := mul_le_mul h1 h2 (by positivity) hT.le
  have a2 : T * (6 * B * H) ≤ T * T := mul_le_mul_of_nonneg_left h1 hT.le
  have key : 36 * (B * (H * (H + 2 * T))) ≤ 13 * T ^ 2 := by nlinarith
  nlinarith [sq_pos_of_pos hT]

theorem four_nine (t : ℕ) (ht : 1 ≤ t) : (9 : ℤ) * 2 ^ (2 * t) ≤ 4 * (3 ^ t) ^ 2 := by
  obtain ⟨u, rfl⟩ : ∃ u, t = u + 1 := ⟨t - 1, by omega⟩
  have h : (4 : ℤ) ^ u ≤ 9 ^ u := pow_le_pow_left₀ (by norm_num) (by norm_num) u
  have e1 : (2 : ℤ) ^ (2 * (u + 1)) = 4 * 4 ^ u := by
    rw [pow_mul]; ring
  have e2 : ((3 : ℤ) ^ (u + 1)) ^ 2 = 9 * 9 ^ u := by
    rw [← pow_mul, show (u + 1) * 2 = 2 * (u + 1) by ring, pow_mul]; ring
  rw [e1, e2]; nlinarith

theorem phase_lower {L : List (ℕ × ℕ × ℕ)} (hH : 0 < bigH L) {d : ℤ} (hA : Admits L d) (B : ℤ)
    (hB : B * (bigH L * bigE L) < (3 : ℤ) ^ (2 * halfLen L) - 2 ^ (2 * halfLen L)) (i : ℕ) :
    B * d < phase L d i := by
  have hD := denom_wordS_pos hH
  have hm := phase_mul hH hA i
  have hcar : (3 : ℤ) ^ (2 * halfLen L) - 2 ^ (2 * halfLen L) ≤ carry ((wordS L).rotate i) := by
    have := carry_lower (W := (wordS L).rotate i) (fun a ha => pos_wordS L a (List.mem_rotate.mp ha))
    rwa [List.length_rotate, length_wordS] at this
  rw [denom_wordS] at hD hm
  have h1 : B * d * (bigH L * bigE L) < phase L d i * (bigH L * bigE L) := by
    rw [hm]
    have : d * (B * (bigH L * bigE L)) < d * carry ((wordS L).rotate i) :=
      mul_lt_mul_of_pos_left (lt_of_lt_of_le hB hcar) hA.1
    linarith
  exact lt_of_mul_lt_mul_right h1 hD.le

theorem unbounded : Unbounded := by
  refine ⟨11, fun B => ?_⟩
  have h3B1 : 1 ≤ 3 ^ B := Nat.one_le_pow _ _ (by norm_num)
  obtain ⟨a, b, hlt, hK⟩ := close_pow (6 * (B + 3 ^ B + 1)) (by omega)
  set K := 6 * (B + 3 ^ B + 1) with hKdef
  set t := 34 + 12 * a + 16 * b with ht
  set R := 57 + 21 * a + 25 * b with hR
  have hHdef : bigH (loopList a b) = 2 ^ R - 3 ^ t := by
    unfold bigH; rw [halfLen_loopList, halfSum_loopList]
  have hEdef : bigE (loopList a b) = 2 ^ R + 3 ^ t := by
    unfold bigE; rw [halfLen_loopList, halfSum_loopList]
  have hltZ : (3 : ℤ) ^ t < 2 ^ R := by exact_mod_cast hlt
  have hKZ : (K : ℤ) * 2 ^ R ≤ (K + 1) * 3 ^ t := by exact_mod_cast hK
  have hHpos : 0 < bigH (loopList a b) := by rw [hHdef]; linarith
  -- the period is large: `3^t ≥ K > 3^B`
  have hKT : K ≤ 3 ^ t := by
    have h1 : (K : ℤ) * (3 ^ t + 1) ≤ (K : ℤ) * 2 ^ R :=
      mul_le_mul_of_nonneg_left (by linarith) (by positivity)
    have : (K : ℤ) ≤ 3 ^ t := by nlinarith
    exact_mod_cast this
  have hB3 : 3 ^ B < 3 ^ t := by
    have : 3 ^ B < K := by omega
    omega
  have hBt : B < t := (Nat.pow_lt_pow_iff_right (by norm_num)).mp hB3
  refine ⟨loopList a b, by simp [loopList], hHpos, ?_, runs_bounded a b, ?_⟩
  · rw [halfLen_loopList]; omega
  · intro d hA i
    refine phase_lower hHpos hA B ?_ i
    rw [halfLen_loopList, hHdef, hEdef]
    have hT : (0 : ℤ) < 3 ^ t := by positivity
    have hH1 : (1 : ℤ) ≤ 2 ^ R - 3 ^ t := by linarith
    have hKH : (K : ℤ) * (2 ^ R - 3 ^ t) ≤ 3 ^ t := by linarith
    have hstar := star_ineq (3 ^ t) (2 ^ R - 3 ^ t) (B : ℤ) (K : ℤ) (2 ^ (2 * t)) hT hH1
      (by positivity) (by exact_mod_cast (by omega : 6 ≤ K)) (by exact_mod_cast (by omega : 6 * B ≤ K))
      hKH (four_nine t (by omega))
    have e1 : (2 : ℤ) ^ R + 3 ^ t = (2 ^ R - 3 ^ t) + 2 * 3 ^ t := by ring
    have e2 : (3 : ℤ) ^ (2 * t) = (3 ^ t) ^ 2 := by rw [← pow_mul, mul_comm]
    rw [e1, e2]
    exact hstar

theorem claim : statement :=
  ⟨fun L hL => ⟨counts L, fun hH => consequences hL hH⟩, unbounded⟩

end Collatz.L11668
