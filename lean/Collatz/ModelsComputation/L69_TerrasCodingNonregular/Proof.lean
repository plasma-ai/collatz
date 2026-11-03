/-
Collatz/ModelsComputation/L69_TerrasCodingNonregular/Proof.lean -- proof
of claim L69.

Wiki claim: wiki/theory/models_computation/L69_terras_coding_nonregular
(see Statement.lean for the statement transcription; the card's
_proof.md page carries the prose proof this module renders).

Proof route:

* Step 0, the prefix identity: `T^l(s + 2^l t) = T^l(s) + 3^{a_l(s)} t`
  with the odd-step count unchanged (`prefix_identity`, from the
  one-step `collatzT_add_two_mul`), so the parity of `T^i` depends only
  on the residue mod `2^{i+1}` (`iterate_mod_two_eq`) and congruence
  drops one level per step in both directions (`collatzT_modEq`,
  `modEq_of_collatzT_modEq`).
* Step 0, the machine: membership in `R` is liveness (`LiveW`,
  `mem_codingR_iff`; prefix closure `liveW_of_append`), a live word
  extends letter by letter through `stepState` from its extension state
  (`liveW_append_singleton`, `extState_append_singleton`), and
  `x ++ y ∈ R` iff `y` is live from `extState x`
  (`mem_codingR_append_iff`).
* Lemma A (`lemmaA`): states congruent mod `2^j` have the same live
  extensions of length `≤ j`. Lemma B: an incongruent `u`-component is
  separated by zero s-bits within `j` letters (`lemmaB_u`); an
  incongruent odd `A`-component over congruent `u` by one s-bit 1 and
  then case (i) (`lemmaB_A`). Together: `distinguishes_iff`.
* Theorem 1 (`notRegular_proof`): the all-ones words (C1, `allOnes`)
  have states `(3^m, 3^m - 1)`, pairwise distinguishable by Lemma B, so
  their left quotients are pairwise distinct and Mathlib's Myhill-Nerode
  (`IsRegular.finite_range_leftQuotient`) refutes regularity.
* C2 (`realize_of_lte`, `realize_modEq`): with
  `3^{2^{j-2}} = 1 + 2^j δ`, `δ` odd (lifting the exponent,
  `three_pow_lte`), the all-ones base word of length `m = n + 2^{j-2} f`
  followed by an all-even window landing on residue 0 (`allEven`)
  reaches `(3^m, C)` with `C ≡ c0 + δ f mod 2^j` (odd slope), so every
  `(3^n, ω)` mod `2^j` is realized; depths `j < 3` reduce from `j + 3`.
  The base family is the card's all-ones word itself, swept with step
  `2^{j-2}`, where the card's P'_m adds one even letter and steps by
  `2^{j-1}`; the window and odd-slope sweep are the card's.
* Theorem 2's count: the reachable states mod `2^j` are
  `{3^n} × Z/2^j` (`reachMod_eq`), of size `ord_{2^j}(3) * 2^j`
  (`card_range_three_pow` through the unit 3, `card_reachMod`), with
  `ord_{2^j}(3) = 2^{j-2}` for `j ≥ 3` (`orderOf_three`) and the
  values 1, 2 at `j = 1, 2`. The Nerode classes are the fibers of the
  state reduction (`nerode_class_eq`), giving the bijection
  (`classesBiject_proof`).
-/
import Collatz.ModelsComputation.L69_TerrasCodingNonregular.Statement
import Mathlib

namespace Collatz.L69

/-! ## Step 0: the prefix identity -/

theorem collatzT_zero : collatzT 0 = 0 := by
  simp [collatzT]

/-- One step of the prefix identity: `T(u + 2m) = T(u) + 3^{u mod 2} m`. -/
theorem collatzT_add_two_mul (u m : ℕ) :
    collatzT (u + 2 * m) = collatzT u + 3 ^ (u % 2) * m := by
  rcases Nat.mod_two_eq_zero_or_one u with h | h
  · have h' : (u + 2 * m) % 2 = 0 := by omega
    rw [collatzT_of_even h', collatzT_of_even h, h, pow_zero]
    omega
  · have h' : (u + 2 * m) % 2 = 1 := by omega
    rw [collatzT_of_odd h', collatzT_of_odd h, h, pow_one]
    omega

theorem oddSteps_succ (s l : ℕ) :
    oddSteps s (l + 1) = oddSteps s l + collatzT^[l] s % 2 := by
  simp [oddSteps, parityVec, Finset.sum_range_succ]

/-- **Prefix identity.** `T^l(s + 2^l t) = T^l(s) + 3^{a_l(s)} t`, and the
first `l` steps of `s + 2^l t` have the odd-step count of `s`. -/
theorem prefix_identity (l s t : ℕ) :
    collatzT^[l] (s + 2 ^ l * t) = collatzT^[l] s + 3 ^ oddSteps s l * t ∧
      oddSteps (s + 2 ^ l * t) l = oddSteps s l := by
  induction l generalizing t with
  | zero => simp [oddSteps]
  | succ l ih =>
    obtain ⟨h1, h2⟩ := ih (2 * t)
    have e : s + 2 ^ (l + 1) * t = s + 2 ^ l * (2 * t) := by ring
    have e2 : 3 ^ oddSteps s l * (2 * t) = 2 * (3 ^ oddSteps s l * t) := by ring
    have key : collatzT^[l] (s + 2 ^ l * (2 * t)) % 2 = collatzT^[l] s % 2 := by
      rw [h1, e2]
      omega
    rw [e]
    refine ⟨?_, ?_⟩
    · rw [Function.iterate_succ_apply', Function.iterate_succ_apply', h1, e2,
        collatzT_add_two_mul, oddSteps_succ, pow_add]
      ring
    · rw [oddSteps_succ, oddSteps_succ, h2, key]

/-- The parity of `T^i(n)` depends only on `n mod 2^{i+1}`. -/
theorem iterate_mod_two_mod (n i : ℕ) :
    collatzT^[i] n % 2 = collatzT^[i] (n % 2 ^ (i + 1)) % 2 := by
  have hn : n = n % 2 ^ (i + 1) + 2 ^ i * (2 * (n / 2 ^ (i + 1))) := by
    have := Nat.mod_add_div n (2 ^ (i + 1))
    rw [pow_succ] at this ⊢
    linarith
  have e2 : 3 ^ oddSteps (n % 2 ^ (i + 1)) i * (2 * (n / 2 ^ (i + 1))) =
      2 * (3 ^ oddSteps (n % 2 ^ (i + 1)) i * (n / 2 ^ (i + 1))) := by ring
  conv_lhs => rw [hn]
  rw [(prefix_identity i _ _).1, e2]
  omega

theorem iterate_mod_two_eq {n n' i : ℕ} (h : n % 2 ^ (i + 1) = n' % 2 ^ (i + 1)) :
    collatzT^[i] n % 2 = collatzT^[i] n' % 2 := by
  rw [iterate_mod_two_mod n, iterate_mod_two_mod n', h]

/-- Appending high bits beyond position `i` leaves the parity of `T^i`. -/
theorem iterate_add_pow_mod_two {s b l i : ℕ} (h : i < l) :
    collatzT^[i] (s + 2 ^ l * b) % 2 = collatzT^[i] s % 2 := by
  apply iterate_mod_two_eq
  have e : 2 ^ l * b = 2 ^ (i + 1) * (2 ^ (l - (i + 1)) * b) := by
    rw [← mul_assoc, ← pow_add, Nat.add_sub_cancel' (by omega)]
  rw [e, Nat.add_mul_mod_self_left]

/-- `x ≡ x' mod 2^{m+1}` gives `T x ≡ T x' mod 2^m`. -/
theorem collatzT_modEq {x x' m : ℕ} (h : x ≡ x' [MOD 2 ^ (m + 1)]) :
    collatzT x ≡ collatzT x' [MOD 2 ^ m] := by
  have red : ∀ y : ℕ, collatzT y ≡ collatzT (y % 2 ^ (m + 1)) [MOD 2 ^ m] := by
    intro y
    have hy : y = y % 2 ^ (m + 1) + 2 * (2 ^ m * (y / 2 ^ (m + 1))) := by
      have := Nat.mod_add_div y (2 ^ (m + 1))
      rw [pow_succ] at this ⊢
      linarith
    have e : 3 ^ (y % 2 ^ (m + 1) % 2) * (2 ^ m * (y / 2 ^ (m + 1))) =
        2 ^ m * (3 ^ (y % 2 ^ (m + 1) % 2) * (y / 2 ^ (m + 1))) := by ring
    unfold Nat.ModEq
    conv_lhs => rw [hy]
    rw [collatzT_add_two_mul, e, Nat.add_mul_mod_self_left]
  have h' : x % 2 ^ (m + 1) = x' % 2 ^ (m + 1) := h
  have hx := red x
  rw [h'] at hx
  exact hx.trans (red x').symm

/-- The converse lift: equal parity and `T u ≡ T u' mod 2^m` give
`u ≡ u' mod 2^{m+1}`. -/
theorem modEq_of_collatzT_modEq {u u' m : ℕ} (hp : u % 2 = u' % 2)
    (h : collatzT u ≡ collatzT u' [MOD 2 ^ m]) : u ≡ u' [MOD 2 ^ (m + 1)] := by
  rcases Nat.mod_two_eq_zero_or_one u with h0 | h0
  · have h0' : u' % 2 = 0 := by omega
    rw [collatzT_of_even h0, collatzT_of_even h0'] at h
    have := Nat.ModEq.mul_left' 2 h
    rw [← pow_succ'] at this
    rwa [Nat.mul_div_cancel' (Nat.dvd_of_mod_eq_zero h0),
      Nat.mul_div_cancel' (Nat.dvd_of_mod_eq_zero h0')] at this
  · have h0' : u' % 2 = 1 := by omega
    rw [collatzT_of_odd h0, collatzT_of_odd h0'] at h
    have := Nat.ModEq.mul_left' 2 h
    rw [← pow_succ'] at this
    rw [Nat.mul_div_cancel' (by omega), Nat.mul_div_cancel' (by omega)] at this
    have h3 := Nat.ModEq.add_right_cancel' 1 this
    exact Nat.ModEq.cancel_left_of_coprime
      (Nat.Coprime.pow_left _ (by norm_num)) h3

/-! ## Step 0: words, liveness and the extension-state machine -/

theorem sTape_append (x y : List Letter) :
    sTape (x ++ y) = sTape x + 2 ^ x.length * sTape y := by
  induction x with
  | nil => simp [sTape]
  | cons a x ih =>
    simp only [List.cons_append, sTape, ih, List.length_cons, pow_succ]
    ring

theorem sTape_lt (x : List Letter) : sTape x < 2 ^ x.length := by
  induction x with
  | nil => simp [sTape]
  | cons a x ih =>
    simp only [sTape, List.length_cons, pow_succ]
    have := a.1.isLt
    omega

/-- Bit `i` of `sTape x` is the first component of letter `i`. -/
theorem sTape_bit (x : List Letter) (i : ℕ) (h : i < x.length) :
    sTape x / 2 ^ i % 2 = (x[i]).1.val := by
  induction x generalizing i with
  | nil => simp at h
  | cons a x ih =>
    have := a.1.isLt
    cases i with
    | zero => simp only [sTape, pow_zero, Nat.div_one, List.getElem_cons_zero]; omega
    | succ i =>
      simp only [List.length_cons] at h
      simp only [List.getElem_cons_succ, ← ih i (by omega), sTape, pow_succ',
        ← Nat.div_div_eq_div_mul]
      congr 2
      omega

/-- A word whose first components are the bits of `s` encodes `s mod 2^k`. -/
theorem sTape_eq_mod (x : List Letter) (s : ℕ)
    (h : ∀ i (hi : i < x.length), (x[i]).1.val = s / 2 ^ i % 2) :
    sTape x = s % 2 ^ x.length := by
  induction x generalizing s with
  | nil => simp only [sTape, List.length_nil, pow_zero, Nat.mod_one]
  | cons a x ih =>
    have h0 := h 0 (by simp)
    simp only [List.getElem_cons_zero, pow_zero, Nat.div_one] at h0
    have ht : sTape x = s / 2 % 2 ^ x.length := by
      apply ih
      intro i hi
      have := h (i + 1) (by simp; omega)
      simp only [List.getElem_cons_succ] at this
      rw [this, pow_succ', ← Nat.div_div_eq_div_mul]
    simp only [sTape, ht, h0, List.length_cons, pow_succ', Nat.mod_mul]

theorem length_levelWord (s k : ℕ) : (levelWord s k).length = k := by
  simp [levelWord]

theorem getElem_levelWord (s k i : ℕ) (h : i < (levelWord s k).length) :
    (levelWord s k)[i] = (bitOf s i, vBit s k i) := by
  simp [levelWord]

theorem sTape_levelWord (s k : ℕ) : sTape (levelWord s k) = s % 2 ^ k := by
  rw [sTape_eq_mod _ s, length_levelWord]
  intro i hi
  rw [getElem_levelWord]
  rfl

/-- Liveness: at every position the parity letter is the parity forced
by the class read so far. -/
def LiveW (x : List Letter) : Prop :=
  ∀ i (h : i < x.length), (x[i]).2.val = collatzT^[i] (sTape x) % 2

theorem mem_codingR_iff (x : List Letter) : x ∈ codingR ↔ LiveW x := by
  constructor
  · rintro ⟨k, s, hs, rfl⟩ i hi
    rw [getElem_levelWord, sTape_levelWord, Nat.mod_eq_of_lt hs]
    have hik : i < k := by rwa [length_levelWord] at hi
    show collatzT^[i] (s + 2 ^ k) % 2 = _
    simpa using iterate_add_pow_mod_two (s := s) (b := 1) hik
  · intro h
    refine ⟨x.length, sTape x, sTape_lt x, ?_⟩
    apply List.ext_getElem (by rw [length_levelWord])
    intro i h1 h2
    rw [getElem_levelWord]
    refine Prod.ext (Fin.ext ?_) (Fin.ext ?_)
    · exact (sTape_bit x i h1).symm
    · rw [h i h1]
      show _ = collatzT^[i] (sTape x + 2 ^ x.length) % 2
      simpa using (iterate_add_pow_mod_two (s := sTape x) (b := 1) h1).symm

theorem liveW_of_append {x y : List Letter} (h : LiveW (x ++ y)) : LiveW x := by
  intro i hi
  have := h i (by simp; omega)
  rw [List.getElem_append_left hi, sTape_append, iterate_add_pow_mod_two hi] at this
  exact this

/-- One machine step from state `(A, u)` on s-bit `b`: the value
`x = A b + u` steps to `(A, x/2)` or `(3A, (3x+1)/2)`. -/
def stepState (p : ℕ × ℕ) (b : ℕ) : ℕ × ℕ :=
  (p.1 * 3 ^ ((p.1 * b + p.2) % 2), collatzT (p.1 * b + p.2))

/-- The extension words live from a machine state. -/
def liveFrom : ℕ × ℕ → List Letter → Prop
  | _, [] => True
  | p, c :: y => c.2.val = (p.1 * c.1.val + p.2) % 2 ∧ liveFrom (stepState p c.1.val) y

theorem sTape_append_singleton (x : List Letter) (c : Letter) :
    sTape (x ++ [c]) = sTape x + 2 ^ x.length * c.1.val := by
  rw [sTape_append]
  simp [sTape]

theorem iterate_append_singleton (x : List Letter) (c : Letter) :
    collatzT^[x.length] (sTape (x ++ [c])) = (extState x).1 * c.1.val + (extState x).2 := by
  rw [sTape_append_singleton, (prefix_identity _ _ _).1, extState]
  ring

theorem liveW_append_singleton {x : List Letter} (hx : LiveW x) (c : Letter) :
    LiveW (x ++ [c]) ↔ c.2.val = ((extState x).1 * c.1.val + (extState x).2) % 2 := by
  constructor
  · intro h
    have := h x.length (by simp)
    rw [List.getElem_concat_length rfl, iterate_append_singleton] at this
    exact this
  · intro hc i hi
    simp only [List.length_append, List.length_singleton] at hi
    rcases Nat.lt_or_ge i x.length with hlt | hge
    · rw [List.getElem_append_left hlt, sTape_append_singleton, iterate_add_pow_mod_two hlt]
      exact hx i hlt
    · have hi' : i = x.length := by omega
      subst hi'
      rw [List.getElem_concat_length rfl, iterate_append_singleton]
      exact hc

theorem extState_append_singleton (x : List Letter) (c : Letter) :
    extState (x ++ [c]) = stepState (extState x) c.1.val := by
  have h1 := iterate_append_singleton x c
  have h2 : oddSteps (sTape (x ++ [c])) x.length = oddSteps (sTape x) x.length := by
    rw [sTape_append_singleton, (prefix_identity _ _ _).2]
  simp only [extState, stepState, List.length_append, List.length_singleton]
  rw [oddSteps_succ, h1, h2, pow_add, Function.iterate_succ_apply', h1]
  rfl

/-- The machine reads membership: from a live prefix, `x ++ y ∈ R` iff
`y` is live from the extension state of `x`. -/
theorem liveW_append_iff {x : List Letter} (hx : LiveW x) (y : List Letter) :
    LiveW (x ++ y) ↔ liveFrom (extState x) y := by
  induction y generalizing x with
  | nil => simp [liveFrom, hx]
  | cons c y ih =>
    have e : x ++ c :: y = (x ++ [c]) ++ y := by simp
    rw [e]
    by_cases hc : c.2.val = ((extState x).1 * c.1.val + (extState x).2) % 2
    · have hxc := (liveW_append_singleton hx c).2 hc
      rw [ih hxc, extState_append_singleton]
      simp only [liveFrom, hc, true_and]
    · simp only [liveFrom, hc, false_and, iff_false]
      intro h
      exact hc ((liveW_append_singleton hx c).1 (liveW_of_append h))

theorem isLivePrefix_iff (x : List Letter) : IsLivePrefix x ↔ LiveW x := by
  constructor
  · rintro ⟨y, hy⟩
    exact liveW_of_append ((mem_codingR_iff _).1 hy)
  · intro h
    exact ⟨[], by rw [List.append_nil, mem_codingR_iff]; exact h⟩

theorem mem_codingR_append_iff {x : List Letter} (hx : LiveW x) (y : List Letter) :
    x ++ y ∈ codingR ↔ liveFrom (extState x) y := by
  rw [mem_codingR_iff, liveW_append_iff hx]

/-! ## Step 1: Lemma A (congruence implies indistinguishability) -/

/-- **Lemma A.** States congruent mod `2^j` have the same live extension
words of length `≤ j`. -/
theorem lemmaA (y : List Letter) : ∀ (j : ℕ) (p p' : ℕ × ℕ), y.length ≤ j →
    p.1 ≡ p'.1 [MOD 2 ^ j] → p.2 ≡ p'.2 [MOD 2 ^ j] →
    (liveFrom p y ↔ liveFrom p' y) := by
  induction y with
  | nil => intros; simp [liveFrom]
  | cons c y ih =>
    intro j p p' hj hA hu
    obtain ⟨j, rfl⟩ : ∃ j', j = j' + 1 := ⟨j - 1, by simp at hj; omega⟩
    have hx : p.1 * c.1.val + p.2 ≡ p'.1 * c.1.val + p'.2 [MOD 2 ^ (j + 1)] :=
      (hA.mul_right _).add hu
    have hx2 : (p.1 * c.1.val + p.2) % 2 = (p'.1 * c.1.val + p'.2) % 2 :=
      Nat.ModEq.of_dvd (dvd_pow_self 2 (by omega)) hx
    simp only [liveFrom]
    rw [hx2, ih j (stepState p c.1.val) (stepState p' c.1.val) (by simp at hj; omega) ?_ ?_]
    · simp only [stepState]
      rw [hx2]
      exact Nat.ModEq.mul_right _ (Nat.ModEq.of_dvd (pow_dvd_pow 2 (by omega)) hA)
    · exact collatzT_modEq hx

/-! ## Step 2: Lemma B (separation with witness `≤ j`) -/

/-- **Lemma B, case (i).** States whose `u`-components differ mod `2^j`
are separated by a word of length `≤ j` (s-bits all zero). -/
theorem lemmaB_u (j : ℕ) : ∀ (p p' : ℕ × ℕ), ¬ p.2 ≡ p'.2 [MOD 2 ^ j] →
    ∃ y : List Letter, y.length ≤ j ∧ ¬ (liveFrom p y ↔ liveFrom p' y) := by
  induction j with
  | zero => intro p p' h; exact absurd (by simp [Nat.ModEq, Nat.mod_one]) h
  | succ j ih =>
    intro p p' h
    by_cases hp : p.2 % 2 = p'.2 % 2
    · have hT : ¬ collatzT p.2 ≡ collatzT p'.2 [MOD 2 ^ j] :=
        fun hT => h (modEq_of_collatzT_modEq hp hT)
      obtain ⟨y, hy, hd⟩ :=
        ih (stepState p 0) (stepState p' 0) (by simpa [stepState] using hT)
      refine ⟨((0 : Fin 2), (⟨p.2 % 2, Nat.mod_lt _ (by norm_num)⟩ : Fin 2)) :: y,
        by simp; omega, ?_⟩
      simpa [liveFrom, hp] using hd
    · refine ⟨[((0 : Fin 2), (⟨p.2 % 2, Nat.mod_lt _ (by norm_num)⟩ : Fin 2))], by simp, ?_⟩
      simp [liveFrom, hp]

/-- **Lemma B, case (ii).** Odd `A`-components differing mod `2^j` over
congruent `u`-components: one s-bit 1, then case (i). -/
theorem lemmaB_A (j : ℕ) (p p' : ℕ × ℕ) (hA : p.1 % 2 = 1) (hA' : p'.1 % 2 = 1)
    (hu : p.2 ≡ p'.2 [MOD 2 ^ j]) (hne : ¬ p.1 ≡ p'.1 [MOD 2 ^ j]) :
    ∃ y : List Letter, y.length ≤ j ∧ ¬ (liveFrom p y ↔ liveFrom p' y) := by
  obtain ⟨j, rfl⟩ : ∃ j', j = j' + 1 := by
    rcases j with _ | j
    · exact absurd (by simp [Nat.ModEq, Nat.mod_one]) hne
    · exact ⟨j, rfl⟩
  have hu2 : p.2 % 2 = p'.2 % 2 := Nat.ModEq.of_dvd (dvd_pow_self 2 (by omega)) hu
  have hx2 : (p.1 * 1 + p.2) % 2 = (p'.1 * 1 + p'.2) % 2 := by omega
  have hT : ¬ collatzT (p.1 * 1 + p.2) ≡ collatzT (p'.1 * 1 + p'.2) [MOD 2 ^ j] := by
    intro hT
    have := modEq_of_collatzT_modEq hx2 hT
    simp only [mul_one] at this
    exact hne (Nat.ModEq.add_right_cancel hu this)
  obtain ⟨y, hy, hd⟩ :=
    lemmaB_u j (stepState p 1) (stepState p' 1) (by simpa [stepState] using hT)
  refine ⟨((1 : Fin 2), (⟨(p.1 * 1 + p.2) % 2, Nat.mod_lt _ (by norm_num)⟩ : Fin 2)) :: y,
    by simp; omega, ?_⟩
  simp only [mul_one] at hx2
  simpa [liveFrom, hx2] using hd

theorem extState_fst_odd (x : List Letter) : (extState x).1 % 2 = 1 := by
  simp only [extState]
  exact Nat.odd_iff.mp (Odd.pow (by decide))

/-- **Theorem 2's characterization** for live words. -/
theorem distinguishes_iff {j : ℕ} {x x' : List Letter} (hx : LiveW x) (hx' : LiveW x') :
    Distinguishes j x x' ↔ ¬ ((extState x).1 ≡ (extState x').1 [MOD 2 ^ j] ∧
      (extState x).2 ≡ (extState x').2 [MOD 2 ^ j]) := by
  constructor
  · rintro ⟨y, hy, hd⟩ ⟨hA, hu⟩
    apply hd
    rw [mem_codingR_append_iff hx, mem_codingR_append_iff hx']
    exact lemmaA y j _ _ hy hA hu
  · intro h
    have key : ∃ y : List Letter, y.length ≤ j ∧
        ¬ (liveFrom (extState x) y ↔ liveFrom (extState x') y) := by
      by_cases hu : (extState x).2 ≡ (extState x').2 [MOD 2 ^ j]
      · exact lemmaB_A j _ _ (extState_fst_odd x) (extState_fst_odd x') hu
          (fun hA => h ⟨hA, hu⟩)
      · exact lemmaB_u j _ _ hu
    obtain ⟨y, hy, hd⟩ := key
    exact ⟨y, hy, by rwa [mem_codingR_append_iff hx, mem_codingR_append_iff hx']⟩

/-! ## Step 3: Lemma C (realization) -/

theorem levelWord_mem (s k : ℕ) (hs : s < 2 ^ k) : levelWord s k ∈ codingR :=
  ⟨k, s, hs, rfl⟩

/-- **C0.** The state of the level-`k` word of `s ∈ [0, 2^k)`. -/
theorem extState_levelWord (s k : ℕ) (hs : s < 2 ^ k) :
    extState (levelWord s k) = (3 ^ oddSteps s k, collatzT^[k] s) := by
  simp only [extState, sTape_levelWord, length_levelWord, Nat.mod_eq_of_lt hs]

/-- **C1 (all-ones family)**, generalized:
`T^i(2^i q - 1) = 3^i q - 1` with every step odd. -/
theorem allOnes (i q : ℕ) (hq : 1 ≤ q) :
    collatzT^[i] (2 ^ i * q - 1) = 3 ^ i * q - 1 ∧ oddSteps (2 ^ i * q - 1) i = i := by
  induction i generalizing q with
  | zero => simp [oddSteps]
  | succ i ih =>
    obtain ⟨h1, h2⟩ := ih (2 * q) (by omega)
    have e : 2 ^ (i + 1) * q = 2 ^ i * (2 * q) := by ring
    have hpos : 0 < 3 ^ i * q := Nat.mul_pos (by positivity) hq
    have e2 : 3 ^ i * (2 * q) = 2 * (3 ^ i * q) := by ring
    have hodd : (3 ^ i * (2 * q) - 1) % 2 = 1 := by omega
    rw [e]
    refine ⟨?_, ?_⟩
    · rw [Function.iterate_succ_apply', h1, collatzT_of_odd hodd]
      have e3 : 3 ^ (i + 1) * q = 3 * (3 ^ i * q) := by ring
      omega
    · rw [oddSteps_succ, h2, h1, hodd]

theorem oddSteps_zero (j : ℕ) : oddSteps 0 j = 0 := by
  simp [oddSteps, parityVec, Function.iterate_fixed collatzT_zero]

theorem oddSteps_add (s m j : ℕ) :
    oddSteps s (m + j) = oddSteps s m + oddSteps (collatzT^[m] s) j := by
  induction j with
  | zero => simp [oddSteps]
  | succ j ih =>
    rw [← add_assoc, oddSteps_succ, oddSteps_succ, ih, add_comm m j,
      Function.iterate_add_apply]
    ring

/-- The all-even window: `T^j(2^j c) = c` with no odd step. -/
theorem allEven (j c : ℕ) : collatzT^[j] (2 ^ j * c) = c ∧ oddSteps (2 ^ j * c) j = 0 := by
  have h := prefix_identity j 0 c
  rw [zero_add, Function.iterate_fixed collatzT_zero, oddSteps_zero] at h
  simpa using h

/-- **Lifting the exponent.** `3^{2^{i+1}} = 1 + 2^{i+3} δ` with `δ` odd. -/
theorem three_pow_lte (i : ℕ) : ∃ δ : ℕ, δ % 2 = 1 ∧ 3 ^ 2 ^ (i + 1) = 1 + 2 ^ (i + 3) * δ := by
  induction i with
  | zero => exact ⟨1, rfl, by norm_num⟩
  | succ i ih =>
    obtain ⟨δ, hδ, h⟩ := ih
    refine ⟨δ + 2 ^ (i + 2) * δ ^ 2, ?_, ?_⟩
    · have : 2 ^ (i + 2) * δ ^ 2 = 2 * (2 ^ (i + 1) * δ ^ 2) := by ring
      omega
    · rw [pow_succ 2 (i + 1), pow_mul, h]
      ring

theorem one_add_pow_expand (a f : ℕ) : ∃ Q : ℕ, (1 + a) ^ f = 1 + a * f + a ^ 2 * Q := by
  induction f with
  | zero => exact ⟨0, by simp⟩
  | succ f ih =>
    obtain ⟨Q, hQ⟩ := ih
    exact ⟨f + Q + a * Q, by rw [pow_succ, hQ]; ring⟩

/-- **C2 (saturation), the assembly.** Given `3^K = 1 + 2^j δ` with `δ`
odd, every pair `(3^n, ω)` mod `2^j` is the state of a live word: the
all-ones base word of length `m = n + K f` followed by the all-even
window block `g0 - 1`, whose lift `C` sweeps all residues as `f` runs
(odd slope `δ`). -/
theorem realize_of_lte {j K δ : ℕ} (hj : 1 ≤ j) (hK : 1 ≤ K) (hδ : δ % 2 = 1)
    (hlte : 3 ^ K = 1 + 2 ^ j * δ) (n ω : ℕ) :
    ∃ x : List Letter, LiveW x ∧ ((extState x).1 : ZMod (2 ^ j)) = 3 ^ n ∧
      ((extState x).2 : ZMod (2 ^ j)) = ω := by
  have h2 : ((2 : ZMod (2 ^ j)) ^ j) = 0 := by exact_mod_cast ZMod.natCast_self (2 ^ j)
  have h3K : ((3 : ZMod (2 ^ j)) ^ K) = 1 := by
    have : ((3 ^ K : ℕ) : ZMod (2 ^ j)) = ((1 + 2 ^ j * δ : ℕ) : ZMod (2 ^ j)) := by rw [hlte]
    push_cast at this
    rw [this, h2]
    ring
  have hj1 : 1 < 2 ^ j := Nat.one_lt_two_pow (by omega)
  -- the window block `g0`: `3^n g0 ≡ 1 mod 2^j`, `g0` odd in `[1, 2^j)`
  obtain ⟨g0, hg0⟩ : ∃ g0, g0 = 3 ^ (n * (K - 1)) % 2 ^ j := ⟨_, rfl⟩
  have hg0odd : g0 % 2 = 1 := by
    have h1 : 3 ^ (n * (K - 1)) % 2 = 1 := Nat.odd_iff.mp (Odd.pow (by decide))
    have : g0 % 2 = 3 ^ (n * (K - 1)) % 2 := by
      rw [hg0, Nat.mod_mod_of_dvd _ (dvd_pow_self 2 (by omega))]
    omega
  have hg0lt : g0 < 2 ^ j := by rw [hg0]; exact Nat.mod_lt _ (by positivity)
  have hg0Z : ((3 ^ n * g0 : ℕ) : ZMod (2 ^ j)) = 1 := by
    rw [Nat.cast_mul, hg0, ZMod.natCast_mod]
    obtain ⟨K', rfl⟩ : ∃ K', K = K' + 1 := ⟨K - 1, by omega⟩
    push_cast
    rw [← pow_add, show n + n * K' = (K' + 1) * n by ring,
      pow_mul, h3K, one_pow]
  have hg0N : 3 ^ n * g0 % 2 ^ j = 1 := by
    have := (ZMod.natCast_eq_natCast_iff' (3 ^ n * g0) 1 (2 ^ j)).1 (by rw [hg0Z, Nat.cast_one])
    rwa [Nat.mod_eq_of_lt hj1] at this
  obtain ⟨c0, hc0e⟩ : ∃ c0, 3 ^ n * g0 = 1 + 2 ^ j * c0 := by
    refine ⟨3 ^ n * g0 / 2 ^ j, ?_⟩
    have := Nat.mod_add_div (3 ^ n * g0) (2 ^ j)
    omega
  -- the sweep parameter `f`
  have hcop : Nat.Coprime δ (2 ^ j) :=
    Nat.Coprime.pow_right j (Nat.coprime_two_right.mpr (Nat.odd_iff.mpr hδ))
  obtain ⟨f, hf⟩ : ∃ f : ℕ, f = (((ω : ZMod (2 ^ j)) - c0) * (δ : ZMod (2 ^ j))⁻¹).val :=
    ⟨_, rfl⟩
  have hfZ : ((f : ℕ) : ZMod (2 ^ j)) = ((ω : ZMod (2 ^ j)) - c0) * (δ : ZMod (2 ^ j))⁻¹ := by
    rw [hf, ZMod.natCast_zmod_val]
  have hδinv : (δ : ZMod (2 ^ j)) * (δ : ZMod (2 ^ j))⁻¹ = 1 := ZMod.coe_mul_inv_eq_one δ hcop
  obtain ⟨Q, hQ⟩ := one_add_pow_expand (2 ^ j * δ) f
  obtain ⟨m, hm⟩ : ∃ m, m = n + K * f := ⟨_, rfl⟩
  have h3m : 3 ^ m = 3 ^ n * (1 + 2 ^ j * δ * f + (2 ^ j * δ) ^ 2 * Q) := by
    rw [hm, pow_add, pow_mul, hlte, hQ]
  obtain ⟨C, hC⟩ : ∃ C, C = c0 + δ * f + 2 ^ j * (δ ^ 2 * Q + c0 * δ * f + 2 ^ j * c0 * δ ^ 2 * Q) :=
    ⟨_, rfl⟩
  have hmain : 3 ^ m * g0 = 1 + 2 ^ j * C := by
    rw [h3m, hC]
    calc 3 ^ n * (1 + 2 ^ j * δ * f + (2 ^ j * δ) ^ 2 * Q) * g0
        = (3 ^ n * g0) * (1 + 2 ^ j * δ * f + (2 ^ j * δ) ^ 2 * Q) := by ring
      _ = _ := by rw [hc0e]; ring
  -- the word: `m` all-ones letters, then the window block `g0 - 1`
  have hg1 : 1 ≤ g0 := by omega
  obtain ⟨s, hs⟩ : ∃ s, s = (2 ^ m * 1 - 1) + 2 ^ m * (g0 - 1) := ⟨_, rfl⟩
  have hslt : s < 2 ^ (m + j) := by
    have h1 : 1 ≤ 2 ^ m := Nat.one_le_two_pow
    have h2' : 2 ^ m * (g0 - 1) + 2 ^ m ≤ 2 ^ m * 2 ^ j := by
      rw [← Nat.mul_succ]
      exact Nat.mul_le_mul_left _ (by omega)
    rw [pow_add]
    omega
  refine ⟨levelWord s (m + j), (mem_codingR_iff _).1 (levelWord_mem _ _ hslt), ?_⟩
  rw [extState_levelWord _ _ hslt]
  have hTm : collatzT^[m] s = 2 ^ j * C := by
    rw [hs, (prefix_identity m _ _).1, (allOnes m 1 le_rfl).1, (allOnes m 1 le_rfl).2]
    have e1 : 3 ^ m * (g0 - 1) + 3 ^ m = 3 ^ m * g0 := by
      rw [← Nat.mul_succ]
      congr 1
      omega
    have h1 : 1 ≤ 3 ^ m := Nat.one_le_pow _ _ (by norm_num)
    omega
  have hodd : oddSteps s (m + j) = m := by
    rw [oddSteps_add, hTm, (allEven j C).2, hs, (prefix_identity m _ _).2,
      (allOnes m 1 le_rfl).2, Nat.add_zero]
  have hTl : collatzT^[m + j] s = C := by
    rw [show m + j = j + m from add_comm m j, Function.iterate_add_apply, hTm, (allEven j C).1]
  rw [hodd, hTl]
  refine ⟨?_, ?_⟩
  · rw [Nat.cast_pow, Nat.cast_ofNat, hm, pow_add, pow_mul, h3K, one_pow, mul_one]
  · rw [hC]
    push_cast
    rw [h2, zero_mul, add_zero, hfZ]
    linear_combination ((ω : ZMod (2 ^ j)) - c0) * hδinv

/-- **C2 at every depth**, as congruences: realize mod `2^{j+3}` and
reduce. -/
theorem realize_modEq (j n ω : ℕ) : ∃ x : List Letter, LiveW x ∧
    (extState x).1 ≡ 3 ^ n [MOD 2 ^ j] ∧ (extState x).2 ≡ ω [MOD 2 ^ j] := by
  obtain ⟨δ, hδ, hlte⟩ := three_pow_lte j
  obtain ⟨x, hx, h1, h2⟩ :=
    realize_of_lte (by omega) Nat.one_le_two_pow hδ hlte n ω
  have hd : 2 ^ j ∣ 2 ^ (j + 3) := pow_dvd_pow 2 (by omega)
  refine ⟨x, hx, ?_, ?_⟩
  · refine Nat.ModEq.of_dvd hd ((ZMod.natCast_eq_natCast_iff _ _ _).1 ?_)
    rw [h1]
    push_cast
    rfl
  · exact Nat.ModEq.of_dvd hd ((ZMod.natCast_eq_natCast_iff _ _ _).1 h2)

/-! ## Step 4: the theorem (Myhill-Nerode on the all-ones family) -/

theorem notRegular_proof : notRegular := by
  intro hreg
  have hfin := hreg.finite_range_leftQuotient
  have hlt : ∀ m : ℕ, 2 ^ m * 1 - 1 < 2 ^ m := fun m => by
    have := Nat.one_le_two_pow (n := m)
    omega
  let P : ℕ → List Letter := fun m => levelWord (2 ^ m * 1 - 1) m
  have hP : ∀ m, LiveW (P m) := fun m => (mem_codingR_iff _).1 (levelWord_mem _ _ (hlt m))
  have hst : ∀ m, (extState (P m)).1 = 3 ^ m := by
    intro m
    show (extState (levelWord (2 ^ m * 1 - 1) m)).1 = 3 ^ m
    rw [extState_levelWord _ _ (hlt m), (allOnes m 1 le_rfl).2]
  have hinj : Function.Injective (fun m => codingR.leftQuotient (P m)) := by
    intro m m' h
    have hnd : ∀ j, ¬ Distinguishes j (P m) (P m') := by
      rintro j ⟨y, -, hd⟩
      apply hd
      have := congrArg (fun L : Language Letter => y ∈ L) h
      simpa [Language.mem_leftQuotient] using this
    have hA : 3 ^ m = 3 ^ m' := by
      have := hnd (3 ^ m + 3 ^ m')
      rw [distinguishes_iff (hP m) (hP m'), hst, hst, not_not] at this
      have h1 : 3 ^ m % 2 ^ (3 ^ m + 3 ^ m') = 3 ^ m' % 2 ^ (3 ^ m + 3 ^ m') := this.1
      have hb : 3 ^ m + 3 ^ m' < 2 ^ (3 ^ m + 3 ^ m') := Nat.lt_two_pow_self
      rw [Nat.mod_eq_of_lt (lt_of_le_of_lt (Nat.le_add_right _ _) hb),
        Nat.mod_eq_of_lt (lt_of_le_of_lt (Nat.le_add_left _ _) hb)] at h1
      exact h1
    exact Nat.pow_right_injective (by norm_num) hA
  exact (Set.infinite_range_of_injective hinj)
    (hfin.subset (fun _ ⟨m, hm⟩ => ⟨P m, hm⟩))

/-! ## Theorem 2: the reachable states, their count, and the bijection -/

theorem reachMod_eq (j : ℕ) :
    reachMod j = Set.range (fun n : ℕ => (3 : ZMod (2 ^ j)) ^ n) ×ˢ Set.univ := by
  ext ⟨a, ω⟩
  constructor
  · rintro ⟨x, -, h⟩
    simp only [Prod.mk.injEq] at h
    refine ⟨⟨oddSteps (sTape x) x.length, ?_⟩, Set.mem_univ _⟩
    rw [h.1, extState]
    push_cast
    rfl
  · rintro ⟨⟨n, rfl⟩, -⟩
    obtain ⟨x, hx, h1, h2⟩ := realize_modEq j n ω.val
    refine ⟨x, (isLivePrefix_iff x).2 hx, ?_⟩
    refine Prod.ext ?_ ?_
    · show (3 : ZMod (2 ^ j)) ^ n = ((extState x).1 : ZMod (2 ^ j))
      rw [(ZMod.natCast_eq_natCast_iff _ _ _).2 h1]
      push_cast
      rfl
    · show ω = ((extState x).2 : ZMod (2 ^ j))
      rw [(ZMod.natCast_eq_natCast_iff _ _ _).2 h2, ZMod.natCast_zmod_val]

/-- The powers of 3 mod `2^j` number `ord_{2^j}(3)` (3 is a unit). -/
theorem card_range_three_pow (j : ℕ) :
    Nat.card (Set.range (fun n : ℕ => (3 : ZMod (2 ^ j)) ^ n)) = orderOf (3 : ZMod (2 ^ j)) := by
  let u := ZMod.unitOfCoprime 3 (Nat.Coprime.pow_right j (by norm_num) : Nat.Coprime 3 (2 ^ j))
  have hu : (u : ZMod (2 ^ j)) = 3 := by simp [u]
  have himg : Set.range (fun n : ℕ => (3 : ZMod (2 ^ j)) ^ n) =
      Units.val '' (Submonoid.powers u : Set (ZMod (2 ^ j))ˣ) := by
    rw [Submonoid.coe_powers, ← Set.range_comp]
    congr 1
  rw [himg, Nat.card_image_of_injective Units.val_injective, ← hu, orderOf_units]
  exact Nat.card_submonoidPowers

theorem card_reachMod (j : ℕ) : Nat.card (reachMod j) = orderOf (3 : ZMod (2 ^ j)) * 2 ^ j := by
  rw [reachMod_eq, Nat.card_congr (Equiv.Set.prod _ _), Nat.card_prod, Nat.card_univ,
    Nat.card_zmod, card_range_three_pow]

theorem orderOf_three (i : ℕ) : orderOf (3 : ZMod (2 ^ (i + 3))) = 2 ^ (i + 1) := by
  apply orderOf_eq_prime_pow
  · rcases i with _ | i
    · decide
    · obtain ⟨δ, hδ, h⟩ := three_pow_lte i
      intro h1
      have h1' : ((3 ^ 2 ^ (i + 1) : ℕ) : ZMod (2 ^ (i + 1 + 3))) = ((1 : ℕ) : ZMod _) := by
        push_cast
        exact h1
      rw [h] at h1'
      have hm := (ZMod.natCast_eq_natCast_iff _ _ _).1 h1'
      have hdvd := (Nat.modEq_iff_dvd' (by omega)).1 hm.symm
      rw [Nat.add_sub_cancel_left, show 2 ^ (i + 1 + 3) = 2 ^ (i + 3) * 2 by ring] at hdvd
      have := Nat.dvd_of_mul_dvd_mul_left (by positivity) hdvd
      omega
  · obtain ⟨δ, hδ, h⟩ := three_pow_lte i
    have h1 : ((3 ^ 2 ^ (i + 1) : ℕ) : ZMod (2 ^ (i + 3))) = ((1 + 2 ^ (i + 3) * δ : ℕ) : ZMod _) := by
      rw [h]
    push_cast at h1
    rw [h1, show ((2 : ZMod (2 ^ (i + 3))) ^ (i + 3)) = 0 by
      exact_mod_cast ZMod.natCast_self (2 ^ (i + 3))]
    ring

theorem orderOf_three_mul (j : ℕ) (hj : 3 ≤ j) :
    orderOf (3 : ZMod (2 ^ j)) * 2 ^ j = 2 ^ (2 * j - 2) := by
  obtain ⟨i, rfl⟩ : ∃ i, j = i + 3 := ⟨j - 3, by omega⟩
  rw [orderOf_three, ← pow_add]
  congr 1
  omega

theorem orderOf_three_two : orderOf (3 : ZMod (2 ^ 1)) = 1 :=
  orderOf_eq_one_iff.mpr (by decide)

theorem orderOf_three_four : orderOf (3 : ZMod (2 ^ 2)) = 2 :=
  orderOf_eq_prime (by decide) (by decide)

/-- The depth-`j` class of a live word is its fiber of the state
reduction mod `2^j`. -/
theorem nerode_class_eq {j : ℕ} {x : List Letter} (hx : IsLivePrefix x) :
    {x' | IsLivePrefix x' ∧ ¬ Distinguishes j x x'} =
      {x' | IsLivePrefix x' ∧
        (((extState x').1 : ZMod (2 ^ j)), ((extState x').2 : ZMod (2 ^ j))) =
          (((extState x).1 : ZMod (2 ^ j)), ((extState x).2 : ZMod (2 ^ j)))} := by
  ext x'
  simp only [Set.mem_ofPred_eq]
  constructor
  · rintro ⟨hx', hd⟩
    refine ⟨hx', ?_⟩
    rw [distinguishes_iff ((isLivePrefix_iff x).1 hx) ((isLivePrefix_iff x').1 hx'),
      not_not] at hd
    rw [Prod.mk.injEq, ZMod.natCast_eq_natCast_iff, ZMod.natCast_eq_natCast_iff]
    exact ⟨hd.1.symm, hd.2.symm⟩
  · rintro ⟨hx', he⟩
    refine ⟨hx', ?_⟩
    rw [distinguishes_iff ((isLivePrefix_iff x).1 hx) ((isLivePrefix_iff x').1 hx'),
      not_not]
    rw [Prod.mk.injEq, ZMod.natCast_eq_natCast_iff, ZMod.natCast_eq_natCast_iff] at he
    exact ⟨he.1.symm, he.2.symm⟩

theorem classesBiject_proof : classesBiject := by
  intro j
  let key : List Letter → ZMod (2 ^ j) × ZMod (2 ^ j) := fun x =>
    (((extState x).1 : ZMod (2 ^ j)), ((extState x).2 : ZMod (2 ^ j)))
  have hcls : ∀ c ∈ nerodeClasses j, ∀ x, IsLivePrefix x →
      c = {x' | IsLivePrefix x' ∧ ¬ Distinguishes j x x'} →
      c = {x' | IsLivePrefix x' ∧ key x' = key x} := by
    rintro c - x hx rfl
    exact nerode_class_eq hx
  let F : nerodeClasses j → reachMod j := fun c =>
    ⟨key c.2.choose, c.2.choose, c.2.choose_spec.1, rfl⟩
  have hF : ∀ c : nerodeClasses j,
      c.1 = {x' | IsLivePrefix x' ∧ key x' = key c.2.choose} := fun c =>
    hcls c.1 c.2 _ c.2.choose_spec.1 c.2.choose_spec.2
  refine ⟨Equiv.ofBijective F ⟨?_, ?_⟩⟩
  · intro c c' h
    have hk : key c.2.choose = key c'.2.choose := congrArg Subtype.val h
    apply Subtype.ext
    rw [hF c, hF c', hk]
  · rintro ⟨p, x, hx, rfl⟩
    refine ⟨⟨{x' | IsLivePrefix x' ∧ ¬ Distinguishes j x x'}, x, hx, rfl⟩, ?_⟩
    apply Subtype.ext
    set c : nerodeClasses j := ⟨{x' | IsLivePrefix x' ∧ ¬ Distinguishes j x x'}, x, hx, rfl⟩
    have hmem : x ∈ c.1 := by
      show x ∈ {x' | IsLivePrefix x' ∧ ¬ Distinguishes j x x'}
      rw [nerode_class_eq hx]
      exact ⟨hx, rfl⟩
    rw [hF c] at hmem
    exact hmem.2.symm

/-! ## The claim -/

theorem claim : statement := by
  refine ⟨?_, ?_, notRegular_proof, ?_, classesBiject_proof, card_reachMod, ?_⟩
  · intro n n' i _ _ h
    exact iterate_mod_two_eq h
  · intro s k n _ h i hi
    show collatzT^[i] n % 2 = collatzT^[i] (s + 2 ^ k) % 2
    have hd : 2 ^ (i + 1) ∣ 2 ^ k := pow_dvd_pow 2 hi
    apply iterate_mod_two_eq
    rw [← Nat.mod_mod_of_dvd n hd, h, Nat.mod_mod_of_dvd s hd]
    have e : 2 ^ k = 2 ^ (i + 1) * 2 ^ (k - (i + 1)) := by
      rw [← pow_add, Nat.add_sub_cancel' (by omega)]
    rw [e, Nat.add_mul_mod_self_left]
  · intro j x x' hx hx'
    exact distinguishes_iff ((isLivePrefix_iff x).1 hx) ((isLivePrefix_iff x').1 hx')
  · refine ⟨orderOf_three_mul, by norm_num [orderOf_three_two], by norm_num [orderOf_three_four],
      ?_, ?_, ?_⟩
    · intro j hj
      rw [card_reachMod, orderOf_three_mul j hj]
    · rw [card_reachMod, orderOf_three_two]
      norm_num
    · rw [card_reachMod, orderOf_three_four]
      norm_num

end Collatz.L69
