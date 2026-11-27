/-
Collatz/Wall/L209_WordOnlyKill/Proof.lean -- proof of claim L209.

Wiki claim: wiki/theory/wall/wallb/d4_d5/L209_word_only_kill (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Window words (_proof.md section 1): a window splits at any step
  (`windowWord_add`); `2^d·y` halves `d` times (`iter_even`) with word
  `0^N` for `N ≤ d` (`word_even`); a CLIMB point `2^d·u - 1` steps to
  `2^(d-1)·3u - 1` (`collatzT_climb`, `iter_climb`) with word `1^N`
  for `N ≤ d - 1` (`word_climb`). The four family words follow, and
  the JUMP_X interior point is read off the residue of `2^(t+1)` mod 3.
* Value jumps: the JUMP_X1 window ends at the CLIMB point and the
  JUMP_X window at `2^t w~`, whose 2-adic reads are `t`
  (`padicValNat_two_pow_mul`).
* Zero direction coefficients (section 2): past `K + N + 1` the
  length-`N` words at both window ends are constant on each family
  (the start's word is a prefix of the `(K + N)`-word,
  `windowWord_take`), so every word-only response is `0` on CLIMB and
  DESC and one value on each jump family.
* The kill (section 2, consuming L167's committed kill): a length-`N`
  parity word is a function of `x mod 2^N` (`windowWord_congr`), so a
  word-only term is a gamma-table column on `Z/2^(m+N)`; the augmented
  potential is a MARF potential at `(K, m + N, U)`
  (`augment_eval`), and L167's `noCertificate collatzT` kills it.
* General-q leg: at an anchor `2^t ∣ (q-2)x + 1` (`t ≥ 2`) the letter
  is 1 and the image is an anchor one level down (`anchor_step`).
* Separation (section 3): the witness words by exact valuations
  (`letterWord_two`), the INTO-1 chains by their step equations, and
  two equal `(r, E)` inputs with different first letters refute every
  factoring map.
-/
import Collatz.Wall.L209_WordOnlyKill.Statement
import Collatz.G0Cycles.L167_MarfNoDecreaseCertificate.Proof

namespace Collatz.L209

/-! ## Window words -/

theorem windowWord_succ (K x : ℕ) :
    windowWord (K + 1) x = x % 2 :: windowWord K (collatzT x) := by
  unfold windowWord
  rw [List.range_succ_eq_map]
  simp only [List.map_cons, List.map_map]
  congr 1

theorem windowWord_zero (x : ℕ) : windowWord 0 x = [] := by
  simp [windowWord]

theorem windowWord_add (a b x : ℕ) :
    windowWord (a + b) x = windowWord a x ++ windowWord b (collatzT^[a] x) := by
  induction a generalizing x with
  | zero => simp [windowWord_zero]
  | succ a ih =>
    rw [show a + 1 + b = (a + b) + 1 by omega, windowWord_succ, windowWord_succ, ih,
      Function.iterate_succ_apply]
    rfl

theorem length_windowWord (N x : ℕ) : (windowWord N x).length = N := by
  simp [windowWord]

theorem windowWord_take (N L x : ℕ) :
    windowWord N x = (windowWord (N + L) x).take N := by
  rw [windowWord_add, List.take_left' (length_windowWord N x)]

theorem collatzT_double (y : ℕ) : collatzT (2 * y) = y := by
  unfold collatzT
  split_ifs <;> omega

theorem iter_even {i d : ℕ} (y : ℕ) (h : i ≤ d) :
    collatzT^[i] (2 ^ d * y) = 2 ^ (d - i) * y := by
  induction i generalizing d with
  | zero => simp
  | succ i ih =>
    obtain ⟨d, rfl⟩ : ∃ d', d = d' + 1 := ⟨d - 1, by omega⟩
    rw [Function.iterate_succ_apply, show 2 ^ (d + 1) * y = 2 * (2 ^ d * y) by ring,
      collatzT_double, ih (by omega), show d + 1 - (i + 1) = d - i by omega]

theorem word_even {N d : ℕ} (y : ℕ) (h : N ≤ d) :
    windowWord N (2 ^ d * y) = List.replicate N 0 := by
  induction N generalizing d with
  | zero => simp [windowWord_zero]
  | succ N ih =>
    obtain ⟨d, rfl⟩ : ∃ d', d = d' + 1 := ⟨d - 1, by omega⟩
    rw [windowWord_succ, show 2 ^ (d + 1) * y = 2 * (2 ^ d * y) by ring,
      collatzT_double, ih (by omega), List.replicate_succ]
    congr 1
    omega

theorem collatzT_climb (d u : ℕ) (hu : 1 ≤ u) :
    collatzT (2 ^ (d + 2) * u - 1) = 2 ^ (d + 1) * (3 * u) - 1 ∧
      (2 ^ (d + 2) * u - 1) % 2 = 1 := by
  have hP : 1 ≤ 2 ^ (d + 1) := Nat.one_le_two_pow
  have hm : 1 ≤ 2 ^ (d + 1) * u := Nat.one_le_iff_ne_zero.mpr (by positivity)
  rw [show 2 ^ (d + 2) * u = 2 * (2 ^ (d + 1) * u) by ring,
    show 2 ^ (d + 1) * (3 * u) = 3 * (2 ^ (d + 1) * u) by ring]
  generalize 2 ^ (d + 1) * u = m at hm ⊢
  unfold collatzT
  constructor
  · split_ifs <;> omega
  · omega

theorem iter_climb {i d u : ℕ} (h : i + 1 ≤ d) (hu : 1 ≤ u) :
    collatzT^[i] (2 ^ d * u - 1) = 2 ^ (d - i) * (3 ^ i * u) - 1 := by
  induction i generalizing d u with
  | zero => simp
  | succ i ih =>
    obtain ⟨d, rfl⟩ : ∃ d', d = d' + 2 := ⟨d - 2, by omega⟩
    rw [Function.iterate_succ_apply, (collatzT_climb d u hu).1, ih (by omega) (by omega),
      show d + 1 - i = d + 2 - (i + 1) by omega, pow_succ]
    ring_nf

theorem word_climb {N d u : ℕ} (h : N + 1 ≤ d) (hu : 1 ≤ u) :
    windowWord N (2 ^ d * u - 1) = List.replicate N 1 := by
  induction N generalizing d u with
  | zero => simp [windowWord_zero]
  | succ N ih =>
    obtain ⟨d, rfl⟩ : ∃ d', d = d' + 2 := ⟨d - 2, by omega⟩
    rw [windowWord_succ, (collatzT_climb d u hu).1, (collatzT_climb d u hu).2,
      ih (by omega) (by omega), List.replicate_succ]

theorem padicValNat_two_pow_mul {u : ℕ} (t : ℕ) (hu : Odd u) :
    padicValNat 2 (2 ^ t * u) = t := by
  have hu0 : u ≠ 0 := by rintro rfl; exact absurd hu (by decide)
  rw [padicValNat.mul (by positivity) hu0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd (by rwa [← even_iff_two_dvd, Nat.not_even_iff_odd]),
    add_zero]

/-! ## Theorem A: the family words, interior points and value jumps -/

theorem family_words : familyWords := by
  refine ⟨fun K t w h => ?_, fun K t w h => ?_, fun K t w => ?_, fun K t z w' hK hz => ?_⟩
  · exact word_climb h (by omega)
  · exact word_even _ h
  · exact word_even _ le_rfl
  · obtain ⟨j, rfl⟩ : ∃ j, K = j + 1 := ⟨K - 1, by omega⟩
    rw [show j + 1 - 1 = j by omega, windowWord_add, word_even _ le_rfl,
      iter_even _ le_rfl, Nat.sub_self, pow_zero, one_mul, windowWord_succ, windowWord_zero,
      Nat.odd_iff.mp hz.1]

theorem two_pow_mod_three (n : ℕ) : 2 ^ n % 3 = 1 ∨ 2 ^ n % 3 = 2 := by
  induction n with
  | zero => left; rfl
  | succ n ih => rw [pow_succ]; omega

theorem interior_exists : jumpXInteriorExists := by
  intro t
  have hev : 2 ^ (t + 1) % 2 = 0 := by
    rw [pow_succ]; omega
  have h3 := two_pow_mod_three (t + 1)
  obtain ⟨P, hP⟩ : ∃ P, 2 ^ (t + 1) = P := ⟨_, rfl⟩
  rw [hP] at h3 hev
  rcases h3 with h | h
  · refine ⟨(P - 1) / 3, 1, ?_, odd_one, ?_⟩
    · rw [Nat.odd_iff]; omega
    · rw [hP]; omega
  · refine ⟨(5 * P - 1) / 3, 5, ?_, ⟨2, rfl⟩, ?_⟩
    · rw [Nat.odd_iff]; omega
    · rw [hP]; omega

theorem jumps_move_values : jumpsMoveValues := by
  refine ⟨fun K t w => ⟨?_, ?_⟩, fun K t z w' hK hz => ⟨?_, ?_⟩⟩
  · rw [jumpX1, iter_even _ le_rfl, Nat.sub_self, pow_zero, one_mul]
  · have h1 : 1 ≤ 2 ^ t * (2 * w + 1) := Nat.one_le_iff_ne_zero.mpr (by positivity)
    rw [climb, Nat.sub_add_cancel h1]
    exact padicValNat_two_pow_mul t ⟨w, rfl⟩
  · obtain ⟨j, rfl⟩ : ∃ j, K = j + 1 := ⟨K - 1, by omega⟩
    rw [show j + 1 - 1 = j by omega, Function.iterate_succ_apply', iter_even _ le_rfl,
      Nat.sub_self, pow_zero, one_mul]
    have h3 : 3 * z + 1 = 2 * (2 ^ t * w') := by rw [hz.2.2, pow_succ]; ring
    have h4 := Nat.odd_iff.mp hz.1
    unfold collatzT
    split_ifs <;> omega
  · exact padicValNat_two_pow_mul t hz.2.1

/-! ## Theorem A: zero direction coefficients -/

theorem response_eq {K N : ℕ} (Φ : List ℕ → ℝ) {x y : ℕ}
    (h1 : windowWord N (collatzT^[K] x) = windowWord N (collatzT^[K] y))
    (h2 : windowWord N x = windowWord N y) :
    response K N Φ x = response K N Φ y := by
  rw [response, response, h1, h2]

theorem word_only_response : wordOnlyResponse := by
  intro K N Φ
  refine ⟨K + N + 1, fun t w ht => ?_, fun t w ht => ?_, fun t t' w w' ht ht' => ?_,
    fun t t' z z' v v' hK ht ht' hz hz' => ?_⟩
  · rw [response, climb, iter_climb (by omega) (by omega),
      word_climb (d := t - K) (by omega) (Nat.one_le_iff_ne_zero.mpr (by positivity)),
      word_climb (d := t) (by omega) (by omega), sub_self]
  · rw [response, desc, iter_even _ (by omega), word_even _ (by omega), word_even _ (by omega),
      sub_self]
  · have hend : ∀ s v : ℕ, N + 1 ≤ s →
        windowWord N (collatzT^[K] (jumpX1 K s v)) = List.replicate N 1 := by
      intro s v hs
      rw [jumpX1, iter_even _ le_rfl, Nat.sub_self, pow_zero, one_mul, climb,
        word_climb hs (by omega)]
    have hstart : ∀ s v : ℕ, N + 1 ≤ s →
        windowWord N (jumpX1 K s v) = (List.replicate K 0 ++ List.replicate N 1).take N := by
      intro s v hs
      rw [windowWord_take N K, add_comm, windowWord_add, jumpX1, word_even _ le_rfl,
        iter_even _ le_rfl, Nat.sub_self, pow_zero, one_mul, climb, word_climb hs (by omega)]
    exact response_eq Φ (by rw [hend t w (by omega), hend t' w' (by omega)])
      (by rw [hstart t w (by omega), hstart t' w' (by omega)])
  · obtain ⟨j, rfl⟩ : ∃ j, K = j + 1 := ⟨K - 1, by omega⟩
    have hend : ∀ s y v : ℕ, N ≤ s → JumpXInterior s y v →
        windowWord N (collatzT^[j + 1] (2 ^ (j + 1 - 1) * y)) = List.replicate N 0 := by
      intro s y v hs hy
      rw [(jumps_move_values.2 (j + 1) s y v (by omega) hy).1, word_even _ hs]
    have hstart : ∀ s y v : ℕ, N ≤ s → JumpXInterior s y v →
        windowWord N (2 ^ (j + 1 - 1) * y) =
          (List.replicate j 0 ++ [1] ++ List.replicate N 0).take N := by
      intro s y v hs hy
      rw [windowWord_take N (j + 1), add_comm, windowWord_add,
        family_words.2.2.2 (j + 1) s y v (by omega) hy, hend s y v hs hy, Nat.add_sub_cancel]
    exact response_eq Φ (by rw [hend t z v (by omega) hz, hend t' z' v' (by omega) hz'])
      (by rw [hstart t z v (by omega) hz, hstart t' z' v' (by omega) hz'])

/-! ## Theorem A: the wholesale kill -/

/-- A length-`N` parity word is a function of `x mod 2^N`. -/
theorem windowWord_congr (N : ℕ) {x y : ℕ} (h : (2 : ℤ) ^ N ∣ (x : ℤ) - y) :
    windowWord N x = windowWord N y := by
  induction N generalizing x y with
  | zero => simp [windowWord_zero]
  | succ N ih =>
    obtain ⟨k, hk⟩ := h
    have hk' : (x : ℤ) - y = 2 * (2 ^ N * k) := by rw [hk, pow_succ]; ring
    set m := (2 : ℤ) ^ N * k with hm
    have hpar : x % 2 = y % 2 := by omega
    have hT : ((collatzT x : ℕ) : ℤ) - collatzT y = 3 ^ (x % 2) * m := by
      unfold collatzT
      rcases Nat.mod_two_eq_zero_or_one x with h0 | h0
      · have hy : y % 2 = 0 := by omega
        simp only [h0, hy, ↓reduceIte, pow_zero, one_mul]
        omega
      · have hy : y % 2 = 1 := by omega
        simp only [h0, hy, one_ne_zero, ↓reduceIte, pow_one]
        omega
    rw [windowWord_succ, windowWord_succ, hpar, ih ⟨3 ^ (x % 2) * k, by rw [hT, hm]; ring⟩]

/-- The word-only term as a gamma-table column on `Z/2^(m+N)`. -/
noncomputable def augment {m : ℕ} (N : ℕ) (R : L167.Marf m) (Φ : List ℕ → ℝ) :
    L167.Marf (m + N) :=
  ⟨R.α, R.β, fun a => R.γ (ZMod.castHom (pow_dvd_pow 2 (Nat.le_add_right m N))
    (ZMod (2 ^ m)) a) + Φ (windowWord N a.val)⟩

theorem augment_eval {m N : ℕ} (U : Finset (ℤ × ℤ)) (R : L167.Marf m) (Φ : List ℕ → ℝ)
    (x : ℕ) : (augment N R Φ).eval U x = R.eval U x + Φ (windowWord N x) := by
  have h1 : ZMod.castHom (pow_dvd_pow 2 (Nat.le_add_right m N)) (ZMod (2 ^ m))
      ((x : ℕ) : ZMod (2 ^ (m + N))) = (x : ZMod (2 ^ m)) := map_natCast _ x
  have h2 : windowWord N ((x : ZMod (2 ^ (m + N))).val) = windowWord N x := by
    rw [ZMod.val_natCast]
    apply windowWord_congr
    refine dvd_trans (pow_dvd_pow 2 (Nat.le_add_left N m))
      ⟨-((x / 2 ^ (m + N) : ℕ) : ℤ), ?_⟩
    have h := congrArg (Nat.cast : ℕ → ℤ) (Nat.mod_add_div x (2 ^ (m + N)))
    rw [Nat.cast_add, Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat] at h
    linarith
  simp only [augment, L167.Marf.eval, h1, h2]
  ring

theorem word_only_kill : wordOnlyKill := by
  rintro K m N U Φ hK hU ⟨R, δ, n0, hδ, hv⟩
  have hL := L167.claim
  unfold L167.statement at hL
  refine hL.1 K (m + N) U hK hU ⟨augment N R Φ, δ, n0, hδ, fun x hx => ?_⟩
  rw [augment_eval, augment_eval]
  linarith [hv x hx]

/-! ## The general-q climb anchors -/

theorem padicValInt_two_pow_mul {u : ℤ} (k : ℕ) (hu : Odd u) :
    padicValInt 2 (2 ^ k * u) = k := by
  unfold padicValInt
  rw [Int.natAbs_mul, Int.natAbs_pow]
  exact padicValNat_two_pow_mul k (Int.natAbs_odd.mpr hu)

theorem letter_eq {q c v u : ℤ} {k : ℕ} (h : q * v + c = 2 ^ k * u) (hu : Odd u) :
    letter q c v = k := by
  rw [letter, h, padicValInt_two_pow_mul k hu]

theorem oddStep_eq {q c v u : ℤ} {k : ℕ} (h : q * v + c = 2 ^ k * u) (hu : Odd u) :
    oddStep q c v = u := by
  rw [oddStep, letter_eq h hu, h]
  exact Int.mul_ediv_cancel_left u (by positivity)

theorem letterAt_zero (q c v : ℤ) : letterAt q c v 0 = letter q c v := rfl

theorem letterAt_succ (q c v : ℤ) (i : ℕ) :
    letterAt q c v (i + 1) = letterAt q c (oddStep q c v) i := by
  rw [letterAt, letterAt, Function.iterate_succ_apply]

/-- At an anchor `2^(s+2) ∣ (q-2)x + 1` the letter is 1 and the image
is an anchor one level down. -/
theorem anchor_step {q x : ℤ} {s : ℕ} (h : 2 ^ (s + 2) ∣ (q - 2) * x + 1) :
    letter q 1 x = 1 ∧ 2 ^ (s + 1) ∣ (q - 2) * oddStep q 1 x + 1 := by
  obtain ⟨a, ha⟩ := h
  have hodd : Odd ((q - 2) * x) := ⟨2 * (2 ^ s * a) - 1, by rw [pow_add] at ha; linarith⟩
  have hx : Odd x := (Int.odd_mul.mp hodd).2
  have hs : q * x + 1 = 2 ^ 1 * (2 * (2 ^ s * a) + x) := by linear_combination ha
  have hu : Odd (2 * (2 ^ s * a) + x) := (even_two_mul _).add_odd hx
  refine ⟨letter_eq hs hu, ⟨q * a, ?_⟩⟩
  rw [oddStep_eq hs hu]
  linear_combination ha

theorem general_q_climb : generalQClimb := by
  intro q _
  have key : ∀ m t : ℕ, ∀ x : ℤ, 2 ^ t ∣ (q - 2) * x + 1 → m + 1 ≤ t →
      ∀ i < m, letterAt q 1 x i = 1 := by
    intro m
    induction m with
    | zero => intro t x _ _ i hi; omega
    | succ m ih =>
      intro t x hx hm i hi
      obtain ⟨s, rfl⟩ : ∃ s, t = s + 2 := ⟨t - 2, by omega⟩
      obtain ⟨h1, h2⟩ := anchor_step hx
      rcases i with _ | i
      · rw [letterAt_zero, h1]
      · rw [letterAt_succ]
        exact ih (s + 1) _ h2 (by omega) i (by omega)
  intro t x hx m hm
  refine List.eq_replicate_iff.mpr ⟨by simp [letterWord], fun b hb => ?_⟩
  simp only [letterWord, List.mem_map, List.mem_range] at hb
  obtain ⟨i, hi, rfl⟩ := hb
  exact key m t x hx hm i hi

/-! ## Theorem B: separation -/

theorem letterWord_two {q c v u₁ u₂ : ℤ} {k₁ k₂ : ℕ}
    (h₁ : q * v + c = 2 ^ k₁ * u₁) (hu₁ : Odd u₁) (h₂ : q * u₁ + c = 2 ^ k₂ * u₂)
    (hu₂ : Odd u₂) :
    letterWord q c v 2 = [k₁, k₂] := by
  rw [letterWord, show List.range 2 = [0, 1] from rfl, List.map_cons, List.map_cons,
    List.map_nil, letterAt_succ, letterAt_zero, letterAt_zero, letter_eq h₁ hu₁,
    oddStep_eq h₁ hu₁, letter_eq h₂ hu₂]

theorem not_factorsForward {q x y : ℤ} {a b c d : ℕ} (hx : 0 < x) (hxo : Odd x) (hy : 0 < y)
    (hyo : Odd y) (h₁ : letterWord q 1 x 2 = [a, b]) (h₂ : letterWord q 1 y 2 = [c, d])
    (hs : a + b = c + d) (hne : a ≠ c) : ¬ FactorsForward q firstLetter := by
  rintro ⟨g, hg⟩
  have e₁ := hg x hx hxo 2 (by norm_num)
  have e₂ := hg y hy hyo 2 (by norm_num)
  rw [h₁] at e₁
  rw [h₂] at e₂
  simp only [firstLetter, List.headD_cons, List.sum_cons, List.sum_nil, add_zero] at e₁ e₂
  rw [hs] at e₁
  exact hne (e₁.trans e₂.symm)

theorem realized_227 :
    Realized 1 2 (fun i => [227, 341, 1].getD i 1) (fun i => [1, 10].getD i 0) := by
  refine ⟨fun i hi => ?_, rfl, fun i hi => ?_⟩ <;> interval_cases i <;> decide

theorem realized_213 :
    Realized 1 2 (fun i => [213, 5, 1].getD i 1) (fun i => [7, 4].getD i 0) := by
  refine ⟨fun i hi => ?_, rfl, fun i hi => ?_⟩ <;> interval_cases i <;> decide

theorem not_factorsInto1 : ¬ FactorsInto1 firstLetter := by
  rintro ⟨g, hg⟩
  have e₁ := hg 2 _ _ (by norm_num) realized_227 (by intro i hi; interval_cases i <;> decide)
  have e₂ := hg 2 _ _ (by norm_num) realized_213 (by intro i hi; interval_cases i <;> decide)
  have w₁ : wE (fun i => [1, 10].getD i 0) 2 = 11 := by decide
  have w₂ : wE (fun i => [7, 4].getD i 0) 2 = 11 := by decide
  rw [w₁] at e₁
  rw [w₂] at e₂
  have f₁ : firstLetter ((List.range 2).map fun i => [1, 10].getD i 0) = 1 := rfl
  have f₂ : firstLetter ((List.range 2).map fun i => [7, 4].getD i 0) = 7 := rfl
  rw [f₁] at e₁
  rw [f₂] at e₂
  omega

theorem separation_holds : separation := by
  have w39 : letterWord 3 1 9 2 = [2, 1] :=
    letterWord_two (u₁ := 7) (u₂ := 11) (by norm_num) ⟨3, by norm_num⟩ (by norm_num)
      ⟨5, by norm_num⟩
  have w311 : letterWord 3 1 11 2 = [1, 2] :=
    letterWord_two (u₁ := 17) (u₂ := 13) (by norm_num) ⟨8, by norm_num⟩ (by norm_num)
      ⟨6, by norm_num⟩
  have w57 : letterWord 5 1 7 2 = [2, 1] :=
    letterWord_two (u₁ := 9) (u₂ := 23) (by norm_num) ⟨4, by norm_num⟩ (by norm_num)
      ⟨11, by norm_num⟩
  have w59 : letterWord 5 1 9 2 = [1, 2] :=
    letterWord_two (u₁ := 23) (u₂ := 29) (by norm_num) ⟨11, by norm_num⟩ (by norm_num)
      ⟨14, by norm_num⟩
  have w911 : letterWord 9 1 11 2 = [2, 1] :=
    letterWord_two (u₁ := 25) (u₂ := 113) (by norm_num) ⟨12, by norm_num⟩ (by norm_num)
      ⟨56, by norm_num⟩
  have w913 : letterWord 9 1 13 2 = [1, 2] :=
    letterWord_two (u₁ := 59) (u₂ := 133) (by norm_num) ⟨29, by norm_num⟩ (by norm_num)
      ⟨66, by norm_num⟩
  refine ⟨w39, w311, w57, w59, w911, w913, realized_227, realized_213, ?_, ?_, ?_,
    not_factorsInto1⟩
  · exact not_factorsForward (by norm_num) ⟨4, by norm_num⟩ (by norm_num) ⟨5, by norm_num⟩
      w39 w311 rfl (by norm_num)
  · exact not_factorsForward (by norm_num) ⟨3, by norm_num⟩ (by norm_num) ⟨4, by norm_num⟩
      w57 w59 rfl (by norm_num)
  · exact not_factorsForward (by norm_num) ⟨5, by norm_num⟩ (by norm_num) ⟨6, by norm_num⟩
      w911 w913 rfl (by norm_num)

theorem constant_factors : constantFactors :=
  fun _ k =>
    ⟨fun _ => ⟨fun _ _ => k, fun _ _ _ _ _ => rfl⟩,
      ⟨fun _ _ => k, fun _ _ _ _ _ _ => rfl⟩⟩

theorem claim : statement :=
  ⟨family_words, interior_exists, jumps_move_values, word_only_response, word_only_kill,
    general_q_climb, separation_holds, constant_factors⟩

end Collatz.L209
