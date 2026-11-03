/-
Collatz/ModelsComputation/L20_DkExactlyRegular/Proof.lean -- proof of
claim L20.

Wiki claim: wiki/theory/models_computation/L20_dk_exactly_regular (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Words: `wordVal_append`, the bounds `wordVal_lt` and
  `two_pow_le_wordVal` (last letter 1), and existence and uniqueness of
  the canonical encoding (`exists_isEncodingOf`, `eq_of_isEncodingOf`).
* The orbit of 1 alternates 1, 2 (`orbit_one`), so sigma(1) is
  undefined and 1 lies in no `D_k`.
* Step 0: the prefix affine identity `2^j T^j(n) = 3^{a_p} n + rho_p`
  (`affine`) and the Terras class invariance (`parity_congr`): the
  first `j` parities depend only on `n mod 2^j`.
* Step 1: the threshold form `T^j(n) < n ↔ d_p > 0 ∧ N_p ≤ n`
  (`descent_iff`, over ℕ; `rho_p ≥ 0` kills the `d_p < 0` branch),
  matched with the statement's ℤ/ℚ forms (`isDipLevel_iff`,
  `descentThreshold_eq`).
* Steps 2-3: membership read off the class (`mem_descentSet_class`),
  collapsed to the least threshold `N_c` (`classThreshold_spec`,
  `mem_descentSet_iff_threshold`) and to the high part through the
  ceiling (`highThreshold_le_iff`).
* Regularity for every k: beyond `6^k` membership depends only on the
  class (`prefixRho_lt`, `mem_descentSet_large`), so the explicit
  complete DFA `genDFA k` (length capped at `3k + 1`, value mod
  `2^(3k+1)`, last letter) recognizes `encLang k` (`genRun`,
  `genAccept_iff`, `genDFA_lang`); its Mathlib DFA gives
  `IsRegular`.
* Exact minimal counts and the census at even k <= 18: a table machine
  (`tableDFA`) is certified by the pruned trie check (`trieCheck`,
  `trieCheck_spec`): a node whose prefix has a dip level with threshold
  at most `r + 2^L` has the residual of the tail state `a0` or `a1`
  (`prune_sem`), a depth-k node without one is `dead`, and every
  pruned class satisfies `N_c ≤ c + 2^k`. Access words and a separating
  tree (`accessCheck`, `classify`, `le_of_separated`) force at least as
  many states on every recognizing complete DFA, so `certify` returns
  the exact count; the nine levels are kernel-decided (`cert2` ...
  `cert18`), and `census_of` turns `N_c ≤ c + 2^k` into
  `M_c ∈ {0, 1}`.
-/
import Collatz.ModelsComputation.L20_DkExactlyRegular.Statement
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.FinCases

namespace Collatz.L20

/-! ## Words: values, last letters and canonical encodings -/

theorem wordVal_append (u v : List (Fin 2)) :
    wordVal (u ++ v) = wordVal u + 2 ^ u.length * wordVal v := by
  induction u with
  | nil => simp [wordVal]
  | cons b u ih =>
    simp only [List.cons_append, wordVal, ih, List.length_cons, pow_succ]
    ring

theorem wordVal_concat (w : List (Fin 2)) (b : Fin 2) :
    wordVal (w ++ [b]) = wordVal w + 2 ^ w.length * b.val := by
  rw [wordVal_append]
  simp [wordVal]

theorem wordVal_lt (w : List (Fin 2)) : wordVal w < 2 ^ w.length := by
  induction w with
  | nil => simp [wordVal]
  | cons b w ih =>
    simp only [wordVal, List.length_cons, pow_succ]
    have := b.isLt
    omega

theorem nil_or_concat (w : List (Fin 2)) : w = [] ∨ ∃ u b, w = u ++ [b] := by
  rcases List.eq_nil_or_concat w with h | ⟨u, b, h⟩
  · exact Or.inl h
  · exact Or.inr ⟨u, b, by simp [h]⟩

/-- The last letter of a word, `0` on the empty word. -/
def lastFin (w : List (Fin 2)) : Fin 2 :=
  w.getLast?.getD 0

theorem lastFin_concat (w : List (Fin 2)) (b : Fin 2) : lastFin (w ++ [b]) = b := by
  simp [lastFin]

theorem getLast?_eq_one_iff (w : List (Fin 2)) : w.getLast? = some 1 ↔ lastFin w = 1 := by
  rcases nil_or_concat w with rfl | ⟨u, b, rfl⟩
  · simp [lastFin]
  · simp [lastFin]

theorem two_pow_le_wordVal {w : List (Fin 2)} (h : lastFin w = 1) :
    2 ^ (w.length - 1) ≤ wordVal w := by
  rcases nil_or_concat w with rfl | ⟨u, b, rfl⟩
  · simp [lastFin] at h
  · rw [lastFin_concat] at h
    subst h
    rw [wordVal_concat]
    simp

theorem one_le_wordVal {w : List (Fin 2)} (h : lastFin w = 1) : 1 ≤ wordVal w :=
  le_trans (Nat.one_le_two_pow) (two_pow_le_wordVal h)

theorem eq_of_wordVal_eq_of_length_eq :
    ∀ {w w' : List (Fin 2)}, w.length = w'.length → wordVal w = wordVal w' → w = w'
  | [], [], _, _ => rfl
  | b :: w, b' :: w', hl, hv => by
    simp only [wordVal] at hv
    have hb := b.isLt
    have hb' := b'.isLt
    have h1 : b = b' := Fin.ext (by omega)
    have h2 : wordVal w = wordVal w' := by omega
    rw [h1, eq_of_wordVal_eq_of_length_eq (by simpa using hl) h2]

theorem eq_of_isEncodingOf {w w' : List (Fin 2)} {n : ℕ} (h : IsEncodingOf w n)
    (h' : IsEncodingOf w' n) : w = w' := by
  obtain ⟨hv, hl⟩ := h
  obtain ⟨hv', hl'⟩ := h'
  rw [getLast?_eq_one_iff] at hl hl'
  have a1 := two_pow_le_wordVal hl
  have a2 := two_pow_le_wordVal hl'
  have b1 := wordVal_lt w
  have b2 := wordVal_lt w'
  have hlen : w.length = w'.length := by
    by_contra hne
    rcases Nat.lt_or_gt_of_ne hne with hlt | hlt
    · have : 2 ^ w.length ≤ 2 ^ (w'.length - 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
      omega
    · have : 2 ^ w'.length ≤ 2 ^ (w.length - 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
      omega
  exact eq_of_wordVal_eq_of_length_eq hlen (by omega)

theorem exists_isEncodingOf : ∀ n : ℕ, 1 ≤ n → ∃ w, IsEncodingOf w n := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro hn
    rcases Nat.lt_or_ge n 2 with h | h
    · refine ⟨[1], ?_, rfl⟩
      simp [wordVal]
      omega
    · obtain ⟨u, hu, hl⟩ := ih (n / 2) (by omega) (by omega)
      rw [getLast?_eq_one_iff] at hl
      rcases nil_or_concat u with rfl | ⟨v, b, rfl⟩
      · simp [lastFin] at hl
      · refine ⟨⟨n % 2, Nat.mod_lt _ (by norm_num)⟩ :: (v ++ [b]), ?_, ?_⟩
        · simp only [wordVal]
          rw [hu]
          omega
        · rw [← List.cons_append, getLast?_eq_one_iff, lastFin_concat]
          rwa [lastFin_concat] at hl

theorem mem_encLang_iff {k : ℕ} {w : List (Fin 2)} :
    w ∈ encLang k ↔ lastFin w = 1 ∧ wordVal w ∈ descentSet k := by
  constructor
  · rintro ⟨n, hn, hv, hl⟩
    exact ⟨(getLast?_eq_one_iff w).mp hl, hv ▸ hn⟩
  · rintro ⟨hl, hn⟩
    exact ⟨wordVal w, hn, rfl, (getLast?_eq_one_iff w).mpr hl⟩

/-! ## The orbit of 1 -/

theorem orbit_one (i : ℕ) : collatzT^[2 * i] 1 = 1 ∧ collatzT^[2 * i + 1] 1 = 2 := by
  have h1 : collatzT 1 = 2 := by decide
  have h2 : collatzT 2 = 1 := by decide
  have he : ∀ i : ℕ, collatzT^[2 * i] 1 = 1 := by
    intro i
    induction i with
    | zero => rfl
    | succ i ih =>
      rw [show 2 * (i + 1) = 2 * i + 2 by ring, Function.iterate_add_apply]
      simp [h1, h2, ih]
  refine ⟨he i, ?_⟩
  rw [Function.iterate_succ_apply', he i, h1]

theorem sigmaOneUndefined_holds : sigmaOneUndefined := by
  have hge : ∀ j : ℕ, 1 ≤ collatzT^[j] 1 := by
    intro j
    obtain ⟨i, rfl | rfl⟩ := Nat.even_or_odd' j
    · rw [(orbit_one i).1]
    · rw [(orbit_one i).2]
      omega
  have hne : ¬ (stoppingTimeSet 1).Nonempty := by
    rintro ⟨j, -, hj⟩
    have := hge j
    omega
  exact ⟨orbit_one, hne, fun k hk => hne hk.2.1⟩

/-! ## Step 0: the affine identity and the Terras class invariance -/

theorem oddSteps_succ (n j : ℕ) : oddSteps n (j + 1) = oddSteps n j + parityVec n j := by
  simp [oddSteps, Finset.sum_range_succ]

theorem parityVec_lt_two (n i : ℕ) : parityVec n i < 2 :=
  Nat.mod_lt _ (by norm_num)

/-- The prefix affine identity `2^j T^j(n) = 3^{a_p} n + rho_p`. -/
theorem affine (n j : ℕ) :
    2 ^ j * collatzT^[j] n = 3 ^ oddSteps n j * n + prefixRho n j := by
  induction j with
  | zero => simp [oddSteps, prefixRho]
  | succ j ih =>
    rw [Function.iterate_succ_apply', oddSteps_succ, prefixRho]
    have hp : parityVec n j = collatzT^[j] n % 2 := rfl
    rw [hp]
    set x := collatzT^[j] n with hx
    rcases Nat.mod_two_eq_zero_or_one x with h | h
    · rw [collatzT_of_even h, h]
      have h2 : 2 * (x / 2) = x := Nat.mul_div_cancel' (Nat.dvd_of_mod_eq_zero h)
      calc 2 ^ (j + 1) * (x / 2) = 2 ^ j * (2 * (x / 2)) := by ring
        _ = 2 ^ j * x := by rw [h2]
        _ = _ := by rw [ih]; ring
    · rw [collatzT_of_odd h, h]
      have h2 : 2 * ((3 * x + 1) / 2) = 3 * x + 1 :=
        Nat.mul_div_cancel' (by omega)
      calc 2 ^ (j + 1) * ((3 * x + 1) / 2) = 2 ^ j * (2 * ((3 * x + 1) / 2)) := by ring
        _ = 3 * (2 ^ j * x) + 2 ^ j := by rw [h2]; ring
        _ = _ := by rw [ih, pow_succ]; ring

theorem oddSteps_congr {n n' j : ℕ} (h : ∀ i < j, parityVec n i = parityVec n' i) :
    oddSteps n j = oddSteps n' j :=
  Finset.sum_congr rfl fun i hi => h i (Finset.mem_range.mp hi)

theorem prefixRho_congr {n n' j : ℕ} (h : ∀ i < j, parityVec n i = parityVec n' i) :
    prefixRho n j = prefixRho n' j := by
  induction j with
  | zero => rfl
  | succ j ih =>
    simp only [prefixRho]
    rw [ih fun i hi => h i (by omega), h j (by omega)]

/-- The Terras class invariance: the first `j` parities depend only on
the residue mod `2^j`. -/
theorem parity_congr (j : ℕ) :
    ∀ n n' : ℕ, n % 2 ^ j = n' % 2 ^ j → ∀ i < j, parityVec n i = parityVec n' i := by
  induction j with
  | zero => intro _ _ _ i hi; omega
  | succ j ih =>
    intro n n' h i hi
    have hdvd : 2 ^ j ∣ 2 ^ (j + 1) := pow_dvd_pow 2 (Nat.le_succ j)
    have h' : n % 2 ^ j = n' % 2 ^ j := by
      rw [← Nat.mod_mod_of_dvd n hdvd, h, Nat.mod_mod_of_dvd _ hdvd]
    rcases Nat.lt_succ_iff_lt_or_eq.mp hi with hi | rfl
    · exact ih n n' h' i hi
    · have hA := oddSteps_congr (ih n n' h')
      have hR := prefixRho_congr (ih n n' h')
      have e1 := affine n i
      have e2 := affine n' i
      rw [hA, hR] at e1
      have hd : ((2 : ℤ) ^ (i + 1)) ∣ (n' : ℤ) - n := by
        have := (Nat.modEq_iff_dvd (n := 2 ^ (i + 1)) (a := n) (b := n')).mp h
        exact_mod_cast this
      obtain ⟨s, hs⟩ := hd
      set y := collatzT^[i] n
      set y' := collatzT^[i] n'
      have hz : (2 : ℤ) ^ i * ((y' : ℤ) - y) = 2 ^ i * (2 * (3 ^ oddSteps n' i * s)) := by
        have e1' : (2 : ℤ) ^ i * y = 3 ^ oddSteps n' i * n + prefixRho n' i := by
          exact_mod_cast e1
        have e2' : (2 : ℤ) ^ i * y' = 3 ^ oddSteps n' i * n' + prefixRho n' i := by
          exact_mod_cast e2
        linear_combination e2' - e1' + 3 ^ oddSteps n' i * hs
      have hz' := mul_left_cancel₀ (pow_ne_zero i (by norm_num : (2 : ℤ) ≠ 0)) hz
      show y % 2 = y' % 2
      omega

theorem classPrefixInvariant_holds : classPrefixInvariant := fun _ c n h =>
  parity_congr _ n c h

/-! ## Step 1: the threshold form of one descent event -/

/-- `d_p > 0` at the length-`j` prefix of `c`, over ℕ. -/
def dipAt (c j : ℕ) : Prop :=
  3 ^ oddSteps c j < 2 ^ j

/-- The descent threshold `floor(rho_p / d_p) + 1` over ℕ. -/
def thr (c j : ℕ) : ℕ :=
  prefixRho c j / (2 ^ j - 3 ^ oddSteps c j) + 1

theorem descent_iff (n j : ℕ) : collatzT^[j] n < n ↔ dipAt n j ∧ thr n j ≤ n := by
  have e := affine n j
  unfold dipAt thr
  set y := collatzT^[j] n
  set A := 3 ^ oddSteps n j
  set R := prefixRho n j
  set P := 2 ^ j
  have hP : 0 < P := by positivity
  constructor
  · intro hy
    have h1 : P * y < P * n := Nat.mul_lt_mul_of_pos_left hy hP
    have hAP : A < P := by
      by_contra hc
      have : P * n ≤ A * n := Nat.mul_le_mul_right n (by omega)
      omega
    refine ⟨hAP, ?_⟩
    have hAn : A * n ≤ P * n := Nat.mul_le_mul_right n hAP.le
    have : R < n * (P - A) := by rw [Nat.mul_sub, mul_comm n P, mul_comm n A]; omega
    have := (Nat.div_lt_iff_lt_mul (by omega : 0 < P - A)).mpr this
    omega
  · rintro ⟨hAP, hn⟩
    have h2 : R < n * (P - A) := (Nat.div_lt_iff_lt_mul (by omega)).mp (by omega)
    have hAn : A * n ≤ P * n := Nat.mul_le_mul_right n hAP.le
    rw [Nat.mul_sub, mul_comm n P, mul_comm n A] at h2
    have h3 : P * y < P * n := by omega
    exact Nat.lt_of_mul_lt_mul_left h3

theorem one_le_of_dipAt {c j : ℕ} (h : dipAt c j) : 1 ≤ j := by
  rcases Nat.eq_zero_or_pos j with rfl | hj
  · simp [dipAt, oddSteps] at h
  · exact hj

theorem isDipLevel_iff {k c j : ℕ} : IsDipLevel k c j ↔ j ≤ k ∧ dipAt c j := by
  unfold IsDipLevel dipGap dipAt
  constructor
  · rintro ⟨h1, h2⟩
    exact ⟨h1, by exact_mod_cast sub_pos.mp h2⟩
  · rintro ⟨h1, h2⟩
    exact ⟨h1, sub_pos.mpr (by exact_mod_cast h2)⟩

theorem descentThreshold_eq {c j : ℕ} (h : dipAt c j) : descentThreshold c j = thr c j := by
  unfold descentThreshold thr dipGap
  unfold dipAt at h
  set D := 2 ^ j - 3 ^ oddSteps c j with hD
  have hD0 : 0 < D := by omega
  have hcast : (((2 : ℤ) ^ j - 3 ^ oddSteps c j : ℤ) : ℚ) = (D : ℚ) := by
    rw [hD, Nat.cast_sub h.le]
    push_cast
    ring
  rw [hcast]
  have hfl : ⌊(prefixRho c j : ℚ) / D⌋ = ((prefixRho c j / D : ℕ) : ℤ) := by
    rw [Int.floor_eq_iff]
    have hDq : (0 : ℚ) < D := by exact_mod_cast hD0
    have hm := Nat.div_add_mod (prefixRho c j) D
    have hlt := Nat.mod_lt (prefixRho c j) hD0
    constructor
    · rw [le_div_iff₀ hDq]
      have : (prefixRho c j / D) * D ≤ prefixRho c j := Nat.div_mul_le_self _ _
      push_cast
      exact_mod_cast this
    · rw [div_lt_iff₀ hDq]
      have : prefixRho c j < (prefixRho c j / D + 1) * D := by
        rw [Nat.add_mul, one_mul, mul_comm]
        omega
      push_cast
      exact_mod_cast this
  rw [hfl]
  push_cast
  ring

/-! ## Membership in D_k -/

theorem mem_descentSet_iff {k n : ℕ} :
    n ∈ descentSet k ↔ 1 ≤ n ∧ ∃ j, 1 ≤ j ∧ j ≤ k ∧ collatzT^[j] n < n := by
  constructor
  · rintro ⟨hn, hne, hle⟩
    have := Nat.sInf_mem hne
    exact ⟨hn, stoppingTime n, this.1, hle, this.2⟩
  · rintro ⟨hn, j, hj1, hjk, hj⟩
    have hmem : j ∈ stoppingTimeSet n := ⟨hj1, hj⟩
    exact ⟨hn, ⟨j, hmem⟩, le_trans (Nat.sInf_le hmem) hjk⟩

/-- Membership read off the class of `c`: `n ≡ c mod 2^k` lies in `D_k`
iff some dip level of the class has its threshold at most `n`. -/
theorem mem_descentSet_class {k c n : ℕ} (hc : n % 2 ^ k = c % 2 ^ k) :
    n ∈ descentSet k ↔ ∃ j, IsDipLevel k c j ∧ thr c j ≤ n := by
  rw [mem_descentSet_iff]
  have hpar := parity_congr k n c hc
  have key : ∀ j ≤ k, (collatzT^[j] n < n ↔ dipAt c j ∧ thr c j ≤ n) := by
    intro j hj
    rw [descent_iff]
    have h1 : oddSteps n j = oddSteps c j := oddSteps_congr fun i hi => hpar i (by omega)
    have h2 : prefixRho n j = prefixRho c j := prefixRho_congr fun i hi => hpar i (by omega)
    simp only [dipAt, thr, h1, h2]
  constructor
  · rintro ⟨-, j, -, hjk, hj⟩
    exact ⟨j, isDipLevel_iff.mpr ⟨hjk, ((key j hjk).mp hj).1⟩, ((key j hjk).mp hj).2⟩
  · rintro ⟨j, hj, hthr⟩
    obtain ⟨hjk, hd⟩ := isDipLevel_iff.mp hj
    refine ⟨le_trans (Nat.le_add_left 1 _) hthr, j, one_le_of_dipAt hd, hjk, (key j hjk).mpr ⟨hd, hthr⟩⟩

/-! ## Step 3: the per-class collapse -/

theorem classThreshold_le {k c j : ℕ} (h : IsDipLevel k c j) : classThreshold k c ≤ thr c j :=
  Nat.sInf_le ⟨j, h, (descentThreshold_eq (isDipLevel_iff.mp h).2).symm⟩

theorem classThreshold_spec {k c : ℕ} (h : HasDipLevel k c) :
    ∃ j, IsDipLevel k c j ∧ classThreshold k c = thr c j := by
  obtain ⟨j, hj⟩ := h
  have hne : ({N | ∃ j, IsDipLevel k c j ∧ (N : ℤ) = descentThreshold c j} : Set ℕ).Nonempty :=
    ⟨thr c j, j, hj, (descentThreshold_eq (isDipLevel_iff.mp hj).2).symm⟩
  obtain ⟨j', hj', heq⟩ := Nat.sInf_mem hne
  refine ⟨j', hj', ?_⟩
  rw [descentThreshold_eq (isDipLevel_iff.mp hj').2] at heq
  exact_mod_cast heq

theorem mem_descentSet_iff_threshold {k c n : ℕ} (hc : n % 2 ^ k = c % 2 ^ k) :
    n ∈ descentSet k ↔ HasDipLevel k c ∧ classThreshold k c ≤ n := by
  rw [mem_descentSet_class hc]
  constructor
  · rintro ⟨j, hj, h⟩
    exact ⟨⟨j, hj⟩, le_trans (classThreshold_le hj) h⟩
  · rintro ⟨hd, h⟩
    obtain ⟨j, hj, he⟩ := classThreshold_spec hd
    exact ⟨j, hj, he ▸ h⟩

theorem highThreshold_le_iff (k c m : ℕ) :
    highThreshold k c ≤ m ↔ classThreshold k c ≤ c + m * 2 ^ k := by
  unfold highThreshold
  rw [max_le_iff, Int.ceil_le, div_le_iff₀ (by positivity)]
  constructor
  · rintro ⟨-, h⟩
    have : (classThreshold k c : ℚ) ≤ c + m * 2 ^ k := by push_cast at h; linarith
    exact_mod_cast this
  · intro h
    refine ⟨by positivity, ?_⟩
    have : (classThreshold k c : ℚ) ≤ c + m * 2 ^ k := by exact_mod_cast h
    push_cast
    linarith

theorem classCollapse_holds : classCollapse := by
  intro k _ c _ m
  have hc : (c + m * 2 ^ k) % 2 ^ k = c % 2 ^ k := Nat.add_mul_mod_self_right c m (2 ^ k)
  refine ⟨mem_descentSet_iff_threshold hc, ?_⟩
  rw [mem_descentSet_iff_threshold hc, highThreshold_le_iff]

/-! ## A Boolean decision procedure for D_k -/

/-- Does some `T^i(x)`, `1 ≤ i ≤ f`, drop below `n`? -/
def descLoop (n : ℕ) : ℕ → ℕ → Bool
  | 0, _ => false
  | f + 1, x => Nat.blt (collatzT x) n || descLoop n f (collatzT x)

theorem descLoop_iff (n f x : ℕ) :
    descLoop n f x = true ↔ ∃ i, 1 ≤ i ∧ i ≤ f ∧ collatzT^[i] x < n := by
  induction f generalizing x with
  | zero =>
    simp only [descLoop, Bool.false_eq_true, false_iff, not_exists, not_and]
    intro i h1 h2
    omega
  | succ f ih =>
    simp only [descLoop, Bool.or_eq_true, Nat.blt_eq, ih]
    constructor
    · rintro (h | ⟨i, h1, h2, h3⟩)
      · exact ⟨1, le_rfl, by omega, by simpa using h⟩
      · exact ⟨i + 1, by omega, by omega, by rwa [Function.iterate_succ_apply]⟩
    · rintro ⟨i, h1, h2, h3⟩
      rcases i with _ | i
      · omega
      rcases i with _ | i
      · left
        simpa using h3
      · right
        exact ⟨i + 1, by omega, by omega, by rwa [Function.iterate_succ_apply] at h3⟩

/-- The decision procedure for `n ∈ D_k`: run `k` steps of the orbit. -/
def inDkB (k n : ℕ) : Bool :=
  Nat.ble 1 n && descLoop n k n

theorem inDkB_iff {k n : ℕ} : inDkB k n = true ↔ n ∈ descentSet k := by
  simp only [inDkB, Bool.and_eq_true, Nat.ble_eq, descLoop_iff, mem_descentSet_iff]

/-! ## Ultimate periodicity of D_k -/

theorem prefixRho_lt (c j : ℕ) : prefixRho c j + 1 ≤ 6 ^ j := by
  induction j with
  | zero => simp [prefixRho]
  | succ j ih =>
    simp only [prefixRho]
    have h2 : 2 ^ j ≤ 6 ^ j := Nat.pow_le_pow_left (by norm_num) j
    have h6 : 6 ^ (j + 1) = 6 * 6 ^ j := by ring
    have hv := parityVec_lt_two c j
    rcases (by omega : parityVec c j = 0 ∨ parityVec c j = 1) with h | h <;> rw [h] <;> simp <;>
      omega

theorem thr_le (c j : ℕ) : thr c j ≤ 6 ^ j :=
  le_trans (Nat.add_le_add_right (Nat.div_le_self _ _) 1) (prefixRho_lt c j)

/-- Beyond `6^k`, membership in `D_k` depends only on the residue mod
`2^k`: it is "the class has a dip level". -/
theorem mem_descentSet_large {k n : ℕ} (hn : 6 ^ k ≤ n) :
    n ∈ descentSet k ↔ HasDipLevel k (n % 2 ^ k) := by
  rw [mem_descentSet_class (c := n % 2 ^ k) (Nat.mod_mod n (2 ^ k)).symm]
  constructor
  · rintro ⟨j, hj, -⟩
    exact ⟨j, hj⟩
  · rintro ⟨j, hj⟩
    refine ⟨j, hj, le_trans (thr_le _ j) (le_trans ?_ hn)⟩
    exact Nat.pow_le_pow_right (by norm_num) (isDipLevel_iff.mp hj).1

/-! ## The general construction: a complete DFA for every k -/

/-- The length cutoff `L0 = 3k + 1` (so `2^(L0 - 1) = 8^k ≥ 6^k`). -/
def genL0 (k : ℕ) : ℕ :=
  3 * k + 1

/-- States: the length read so far capped at `L0`, the value read so
far mod `2^L0`, and the last letter read. -/
abbrev GenState (k : ℕ) : Type :=
  Fin (genL0 k + 1) × Fin (2 ^ genL0 k) × Fin 2

/-- Read one letter: advance the capped length, add the letter's
place value below the cap, record the letter. -/
def genStep (k : ℕ) (s : GenState k) (b : Fin 2) : GenState k :=
  if h : s.1.val < genL0 k then
    (⟨s.1.val + 1, by omega⟩,
      ⟨(s.2.1.val + 2 ^ s.1.val * b.val) % 2 ^ genL0 k, Nat.mod_lt _ (by positivity)⟩, b)
  else (s.1, s.2.1, b)

/-- Accept a canonical word whose value lies in `D_k`; past the cap
the value is read through a representative above `6^k` of its class. -/
def genAccept (k : ℕ) (s : GenState k) : Bool :=
  s.2.2.val == 1 &&
    (if s.1.val < genL0 k then inDkB k s.2.1.val else inDkB k (s.2.1.val + 2 ^ genL0 k))

/-- The empty word. -/
def genStart (k : ℕ) : GenState k :=
  (⟨0, by omega⟩, ⟨0, by positivity⟩, 0)

theorem genRun (k : ℕ) (w : List (Fin 2)) :
    w.foldl (genStep k) (genStart k) =
      (⟨min w.length (genL0 k), by omega⟩,
        ⟨wordVal w % 2 ^ genL0 k, Nat.mod_lt _ (by positivity)⟩, lastFin w) := by
  induction w using List.reverseRecOn with
  | nil => rfl
  | append_singleton w b ih =>
    rw [List.foldl_append, ih]
    simp only [List.foldl_cons, List.foldl_nil, genStep, lastFin_concat, List.length_append,
      List.length_singleton]
    split_ifs with h
    · have hm : min w.length (genL0 k) = w.length := by omega
      refine Prod.ext (Fin.ext (by simp; omega)) (Prod.ext (Fin.ext ?_) rfl)
      simp only [hm, wordVal_concat]
      exact Nat.mod_add_mod _ _ _
    · have hm : min w.length (genL0 k) = genL0 k := by omega
      refine Prod.ext (Fin.ext (by simp at h ⊢; omega)) (Prod.ext (Fin.ext ?_) rfl)
      simp only [wordVal_concat]
      obtain ⟨t, ht⟩ : 2 ^ genL0 k ∣ 2 ^ w.length := pow_dvd_pow 2 (by omega)
      rw [ht, mul_assoc, Nat.add_mul_mod_self_left]

theorem genAccept_iff (k : ℕ) (w : List (Fin 2)) :
    genAccept k (w.foldl (genStep k) (genStart k)) = true ↔ w ∈ encLang k := by
  rw [genRun, mem_encLang_iff]
  simp only [genAccept, Bool.and_eq_true, beq_iff_eq]
  have hfin : (lastFin w).val = 1 ↔ lastFin w = 1 := by
    constructor
    · intro h; exact Fin.ext h
    · intro h; rw [h]; rfl
  rw [hfin]
  apply and_congr_right
  intro hl
  have hL0 : 6 ^ k ≤ 2 ^ (genL0 k - 1) := by
    rw [show genL0 k - 1 = 3 * k by unfold genL0; omega, pow_mul]
    exact Nat.pow_le_pow_left (by norm_num) k
  split_ifs with h
  · have hm : min w.length (genL0 k) = w.length := by
      rcases le_total w.length (genL0 k) with h' | h' <;> simp_all
    rw [inDkB_iff]
    have hlt : wordVal w < 2 ^ genL0 k :=
      lt_of_lt_of_le (wordVal_lt w) (Nat.pow_le_pow_right (by norm_num) (by omega))
    rw [Nat.mod_eq_of_lt hlt]
  · have hm : genL0 k ≤ w.length := by
      by_contra h'
      exact h (by omega)
    rw [inDkB_iff]
    have hb : 2 ^ (genL0 k - 1) ≤ wordVal w :=
      le_trans (Nat.pow_le_pow_right (by norm_num) (by omega)) (two_pow_le_wordVal hl)
    have hP : 2 ^ (genL0 k - 1) ≤ 2 ^ genL0 k := Nat.pow_le_pow_right (by norm_num) (by omega)
    rw [mem_descentSet_large (by omega), mem_descentSet_large (by omega)]
    have hdvd : 2 ^ k ∣ 2 ^ genL0 k := pow_dvd_pow 2 (by unfold genL0; omega)
    obtain ⟨t, ht⟩ := hdvd
    rw [ht, Nat.add_mul_mod_self_left, Nat.mod_mod_of_dvd _ (dvd_mul_right _ _)]

/-- A complete DFA over `Fin N` transported from any state type along an
equivalence. -/
def CompleteDFA.ofEquiv {σ : Type} {N : ℕ} (e : σ ≃ Fin N) (step : σ → Fin 2 → σ)
    (acc : σ → Bool) (s : σ) : CompleteDFA N :=
  ⟨fun q b => e (step (e.symm q) b), fun q => acc (e.symm q), e s⟩

theorem CompleteDFA.ofEquiv_run {σ : Type} {N : ℕ} (e : σ ≃ Fin N) (step : σ → Fin 2 → σ)
    (w : List (Fin 2)) (s : σ) :
    w.foldl (fun q b => e (step (e.symm q) b)) (e s) = e (w.foldl step s) := by
  induction w generalizing s with
  | nil => rfl
  | cons b w ih =>
    simp only [List.foldl_cons, Equiv.symm_apply_apply]
    exact ih _

theorem CompleteDFA.ofEquiv_lang {σ : Type} {N : ℕ} (e : σ ≃ Fin N) (step : σ → Fin 2 → σ)
    (acc : σ → Bool) (s : σ) :
    (CompleteDFA.ofEquiv e step acc s).lang = {w | acc (w.foldl step s) = true} := by
  ext w
  simp only [CompleteDFA.lang, CompleteDFA.ofEquiv, CompleteDFA.ofEquiv_run,
    Equiv.symm_apply_apply]

/-- The state-space numbering `GenState k ≃ Fin _`. -/
def genEquiv (k : ℕ) : GenState k ≃ Fin ((genL0 k + 1) * (2 ^ genL0 k * 2)) :=
  (Equiv.prodCongr (Equiv.refl _) finProdFinEquiv).trans finProdFinEquiv

/-- The explicit complete DFA for `encLang k`. -/
def genDFA (k : ℕ) : CompleteDFA ((genL0 k + 1) * (2 ^ genL0 k * 2)) :=
  CompleteDFA.ofEquiv (genEquiv k) (genStep k) (genAccept k) (genStart k)

theorem genDFA_lang (k : ℕ) : (genDFA k).lang = encLang k := by
  rw [genDFA, CompleteDFA.ofEquiv_lang]
  ext w
  exact genAccept_iff k w

/-- A complete DFA as a Mathlib DFA. -/
def CompleteDFA.toDFA {N : ℕ} (M : CompleteDFA N) : DFA (Fin 2) (Fin N) :=
  ⟨M.step, M.start, {q | M.accept q = true}⟩

theorem CompleteDFA.toDFA_accepts {N : ℕ} (M : CompleteDFA N) : M.toDFA.accepts = M.lang :=
  rfl

theorem exactlyRegular_holds : exactlyRegular := fun k _ =>
  ⟨_, inferInstance, (genDFA k).toDFA, by rw [CompleteDFA.toDFA_accepts, genDFA_lang]⟩

theorem dfaConstructible_holds : dfaConstructible :=
  ⟨fun k => ⟨_, genDFA k⟩, fun k _ => genDFA_lang k⟩

/-! ## Exact minimal counts: certified table machines -/

/-- A complete DFA read off packed data: entry `2q + b` (`B` bits) of
`tbl` is `step q b`, bit `q` of `acc` the acceptance of `q`, and
state 0 the start. -/
def tableDFA (N B : ℕ) (hN : 0 < N) (tbl acc : ℕ) : CompleteDFA N where
  step q b := ⟨tbl / 2 ^ (B * (2 * q.val + b.val)) % 2 ^ B % N, Nat.mod_lt _ hN⟩
  accept q := acc / 2 ^ q.val % 2 == 1
  start := ⟨0, hN⟩

section Machine

variable {N : ℕ} (M : CompleteDFA N)

/-- The three tail states: `dead` (empty residual), `a0` (residual
"nonempty, last letter 1") and `a1` (`a0` plus the empty word). -/
def atomCheck (dead a0 a1 : Fin N) : Bool :=
  M.step dead 0 == dead && M.step dead 1 == dead && !M.accept dead &&
    M.step a0 0 == a0 && M.step a0 1 == a1 && M.step a1 0 == a0 && M.step a1 1 == a1 &&
    !M.accept a0 && M.accept a1

/-! Child data of a trie node `(r, p = 2^L, A = 3^a, rho)` along the
letter `b`: the child value, the parity `v_L` of the child class, and
the updated prefix data. -/

def kidR (r p : ℕ) (b : Fin 2) : ℕ :=
  r + b.val * p

def kidV (r p A rho : ℕ) (b : Fin 2) : ℕ :=
  ((A * r + rho) / p + b.val * A) % 2

def kidA (r p A rho : ℕ) (b : Fin 2) : ℕ :=
  3 ^ kidV r p A rho b * A

def kidRho (r p A rho : ℕ) (b : Fin 2) : ℕ :=
  3 ^ kidV r p A rho b * rho + kidV r p A rho b * p

def kidDip (r p A rho : ℕ) (dip : Bool) (b : Fin 2) : Bool :=
  dip || Nat.blt (kidA r p A rho b) (2 * p)

def kidN (r p A rho : ℕ) (dip : Bool) (nmin : ℕ) (b : Fin 2) : ℕ :=
  if Nat.blt (kidA r p A rho b) (2 * p) = true then
    (if dip = true then
        min nmin (kidRho r p A rho b / (2 * p - kidA r p A rho b) + 1)
      else kidRho r p A rho b / (2 * p - kidA r p A rho b) + 1)
  else nmin

/-- The pruned trie check at level `k`: a node whose prefix already
has a dip level with threshold at most `r + 2^L` has residual `a0` or
`a1`; at depth `k` a node without a dip level is `dead`; every other
node checks its acceptance and recurses. -/
def trieCheck (k : ℕ) (dead a0 a1 : Fin N) :
    ℕ → Fin N → ℕ → ℕ → ℕ → ℕ → Bool → ℕ → ℕ → Bool
  | d, q, r, p, A, rho, dip, nmin, lb =>
    if (dip && Nat.ble nmin (r + p)) = true then
      q == (if (lb == 1 && inDkB k r) = true then a1 else a0)
    else
      match d with
      | 0 => !dip && q == dead
      | d + 1 =>
        (M.accept q == (lb == 1 && inDkB k r)) &&
          trieCheck k dead a0 a1 d (M.step q 0) (kidR r p 0) (2 * p) (kidA r p A rho 0)
            (kidRho r p A rho 0) (kidDip r p A rho dip 0) (kidN r p A rho dip nmin 0)
            (0 : Fin 2).val &&
          trieCheck k dead a0 a1 d (M.step q 1) (kidR r p 1) (2 * p) (kidA r p A rho 1)
            (kidRho r p A rho 1) (kidDip r p A rho dip 1) (kidN r p A rho dip nmin 1)
            (1 : Fin 2).val

/-- `q` recognizes the residual of `w` in `encLang k`. -/
def Good (k : ℕ) (q : Fin N) (w : List (Fin 2)) : Prop :=
  ∀ v : List (Fin 2), M.accept (v.foldl M.step q) = true ↔ w ++ v ∈ encLang k

end Machine

/-- The census below a node: every class under `w` with a dip level
has `N_c ≤ c + 2^k`. -/
def CensusBelow (k : ℕ) (w : List (Fin 2)) : Prop :=
  ∀ c < 2 ^ k, c % 2 ^ w.length = wordVal w → HasDipLevel k c → classThreshold k c ≤ c + 2 ^ k

/-- The data a trie node carries for the word `w`. -/
structure TrieInv (w : List (Fin 2)) (r p A rho : ℕ) (dip : Bool) (nmin lb : ℕ) : Prop where
  hr : r = wordVal w
  hp : p = 2 ^ w.length
  hA : A = 3 ^ oddSteps r w.length
  hrho : rho = prefixRho r w.length
  hlb : lb = (lastFin w).val
  hno : dip = false → ∀ j ≤ w.length, ¬ dipAt r j
  hyes : dip = true → ∃ j ≤ w.length, dipAt r j ∧ thr r j ≤ nmin

/-- Prefix data agree below `L` on one class mod `2^L`. -/
theorem prefix_congr {n n' L : ℕ} (h : n % 2 ^ L = n' % 2 ^ L) {j : ℕ} (hj : j ≤ L) :
    oddSteps n j = oddSteps n' j ∧ prefixRho n j = prefixRho n' j ∧
      (dipAt n j ↔ dipAt n' j) ∧ thr n j = thr n' j := by
  have hpar := parity_congr L n n' h
  have h1 : oddSteps n j = oddSteps n' j := oddSteps_congr fun i hi => hpar i (by omega)
  have h2 : prefixRho n j = prefixRho n' j := prefixRho_congr fun i hi => hpar i (by omega)
  refine ⟨h1, h2, ?_, ?_⟩
  · unfold dipAt
    rw [h1]
  · unfold thr
    rw [h1, h2]

theorem TrieInv.kid {w : List (Fin 2)} {r p A rho : ℕ} {dip : Bool} {nmin lb : ℕ}
    (h : TrieInv w r p A rho dip nmin lb) (b : Fin 2) :
    TrieInv (w ++ [b]) (kidR r p b) (2 * p) (kidA r p A rho b) (kidRho r p A rho b)
      (kidDip r p A rho dip b) (kidN r p A rho dip nmin b) b.val := by
  obtain ⟨hr, hp, hA, hrho, -, hno, hyes⟩ := h
  set L := w.length with hL
  have hr' : kidR r p b = wordVal (w ++ [b]) := by
    rw [kidR, wordVal_concat, hr, hp]
    ring
  have hcls : kidR r p b % 2 ^ L = r % 2 ^ L := by
    rw [kidR, hp, Nat.add_mul_mod_self_right]
  have hc := fun j (hj : j ≤ L) => prefix_congr hcls hj
  -- the parity of the child class at position L
  have hv : parityVec (kidR r p b) L = kidV r p A rho b := by
    have e := affine (kidR r p b) L
    rw [(hc L le_rfl).1, (hc L le_rfl).2.1, ← hA, ← hrho, ← hp] at e
    have e0 := affine r L
    rw [← hA, ← hrho, ← hp] at e0
    have hp0 : 0 < p := by rw [hp]; positivity
    have hq : collatzT^[L] (kidR r p b) = (A * r + rho) / p + b.val * A := by
      have hdiv : (A * r + rho) / p = collatzT^[L] r := by
        rw [← e0, Nat.mul_div_cancel_left _ hp0]
      rw [hdiv]
      apply Nat.eq_of_mul_eq_mul_left hp0
      have hm : p * (collatzT^[L] r + b.val * A) = p * collatzT^[L] r + p * (b.val * A) :=
        Nat.mul_add _ _ _
      rw [e, kidR, hm, e0]
      ring
    rw [kidV, ← hq]
    rfl
  have hA' : kidA r p A rho b = 3 ^ oddSteps (kidR r p b) (L + 1) := by
    rw [oddSteps_succ, hv, (hc L le_rfl).1, pow_add, ← hA, kidA]
    ring
  have hrho' : kidRho r p A rho b = prefixRho (kidR r p b) (L + 1) := by
    rw [prefixRho, hv, (hc L le_rfl).2.1, ← hrho, ← hp, kidRho]
  have hdip' : (Nat.blt (kidA r p A rho b) (2 * p) = true) ↔ dipAt (kidR r p b) (L + 1) := by
    rw [Nat.blt_eq, dipAt, ← hA', hp, pow_succ, mul_comm]
  have hthr' : thr (kidR r p b) (L + 1) =
      kidRho r p A rho b / (2 * p - kidA r p A rho b) + 1 := by
    rw [thr, ← hA', ← hrho', hp, pow_succ, mul_comm (2 ^ L) 2]
  refine ⟨hr', by rw [hp, List.length_append, List.length_singleton, pow_succ, mul_comm],
    by rw [List.length_append, List.length_singleton]; exact hA',
    by rw [List.length_append, List.length_singleton]; exact hrho',
    by rw [lastFin_concat], ?_, ?_⟩
  · intro hd j hj
    rw [List.length_append, List.length_singleton] at hj
    simp only [kidDip, Bool.or_eq_false_iff] at hd
    rcases Nat.lt_or_ge j (L + 1) with hj' | hj'
    · rw [(hc j (by omega)).2.2.1]
      exact hno hd.1 j (by omega)
    · have : j = L + 1 := by omega
      subst this
      rw [← hdip']
      simp [hd.2]
  · intro hd
    simp only [List.length_append, List.length_singleton]
    by_cases hb : Nat.blt (kidA r p A rho b) (2 * p) = true
    · have hnew := hdip'.mp hb
      cases hdip : dip
      · exact ⟨L + 1, le_rfl, hnew, by simp only [kidN, hb, ↓reduceIte, Bool.false_eq_true, hthr', le_refl]⟩
      · obtain ⟨j, hj, hjd, hjt⟩ := hyes hdip
        simp only [kidN, hb, ↓reduceIte]
        rcases le_total nmin (kidRho r p A rho b / (2 * p - kidA r p A rho b) + 1) with hm | hm
        · refine ⟨j, by omega, (hc j hj).2.2.1.mpr hjd, ?_⟩
          rw [(hc j hj).2.2.2, min_eq_left hm]
          exact hjt
        · exact ⟨L + 1, le_rfl, hnew, by rw [min_eq_right hm, hthr']⟩
    · have hdt : dip = true := by
        simp only [kidDip, Bool.or_eq_true] at hd
        exact hd.resolve_right hb
      obtain ⟨j, hj, hjd, hjt⟩ := hyes hdt
      refine ⟨j, by omega, (hc j hj).2.2.1.mpr hjd, ?_⟩
      rw [(hc j hj).2.2.2]
      simp only [kidN, hb, ↓reduceIte, Bool.false_eq_true]
      exact hjt

/-- A pruned node: past a dip level whose threshold is at most
`r + 2^L`, a nonempty extension is a member iff its last letter is 1. -/
theorem prune_sem {k : ℕ} {w : List (Fin 2)} {r p A rho : ℕ} {nmin lb : ℕ}
    (h : TrieInv w r p A rho true nmin lb) (hk : w.length ≤ k) (hn : nmin ≤ r + p)
    (u : List (Fin 2)) (b : Fin 2) : w ++ (u ++ [b]) ∈ encLang k ↔ b = 1 := by
  obtain ⟨j, hj, hjd, hjt⟩ := h.hyes rfl
  rw [mem_encLang_iff, ← List.append_assoc, lastFin_concat]
  constructor
  · exact fun h' => h'.1
  · rintro rfl
    refine ⟨rfl, ?_⟩
    rw [List.append_assoc]
    have hn1 : wordVal (w ++ (u ++ [1])) = r + 2 ^ w.length * wordVal (u ++ [1]) := by
      rw [wordVal_append w, h.hr]
    have hv1 : 1 ≤ wordVal (u ++ [1]) := one_le_wordVal (lastFin_concat u 1)
    have hcls : wordVal (w ++ (u ++ [1])) % 2 ^ w.length = r % 2 ^ w.length := by
      rw [hn1, Nat.add_mul_mod_self_left]
    have hc := prefix_congr hcls hj
    have hge : r + p ≤ wordVal (w ++ (u ++ [1])) := by
      rw [hn1, h.hp]
      have := Nat.mul_le_mul_left (2 ^ w.length) hv1
      omega
    rw [mem_descentSet_iff]
    refine ⟨le_trans (Nat.le_add_left 1 _) (le_trans (hc.2.2.2 ▸ hjt) (by omega)),
      j, one_le_of_dipAt hjd, by omega, ?_⟩
    rw [descent_iff]
    exact ⟨hc.2.2.1.mpr hjd, by rw [hc.2.2.2]; omega⟩

section Machine

variable {N : ℕ} (M : CompleteDFA N)

theorem atomCheck_spec {dead a0 a1 : Fin N} (h : atomCheck M dead a0 a1 = true) :
    M.step dead 0 = dead ∧ M.step dead 1 = dead ∧ M.accept dead = false ∧
      M.step a0 0 = a0 ∧ M.step a0 1 = a1 ∧ M.step a1 0 = a0 ∧ M.step a1 1 = a1 ∧
      M.accept a0 = false ∧ M.accept a1 = true := by
  simpa only [atomCheck, Bool.and_eq_true, beq_iff_eq, Bool.not_eq_true', and_assoc] using h

theorem dead_run {dead a0 a1 : Fin N} (h : atomCheck M dead a0 a1 = true) (v : List (Fin 2)) :
    v.foldl M.step dead = dead := by
  have ht := atomCheck_spec M h
  induction v with
  | nil => rfl
  | cons b v ih =>
    have hb : M.step dead b = dead := by
      fin_cases b
      · exact ht.1
      · exact ht.2.1
    simp only [List.foldl_cons, hb, ih]

theorem atom_run {dead a0 a1 : Fin N} (h : atomCheck M dead a0 a1 = true) (b : Fin 2) :
    ∀ (u : List (Fin 2)) (q : Fin N), (q = a0 ∨ q = a1) →
      (u ++ [b]).foldl M.step q = if b = 1 then a1 else a0 := by
  have ht := atomCheck_spec M h
  have hstep : ∀ (q : Fin N) (b : Fin 2), (q = a0 ∨ q = a1) →
      M.step q b = if b = 1 then a1 else a0 := by
    intro q b hq
    fin_cases b <;> rcases hq with rfl | rfl <;> simp [ht]
  intro u
  induction u with
  | nil => intro q hq; exact hstep q b hq
  | cons x u ih =>
    intro q hq
    rw [List.cons_append, List.foldl_cons]
    apply ih
    rw [hstep q x hq]
    split_ifs
    · exact Or.inr rfl
    · exact Or.inl rfl

theorem good_atom {k : ℕ} {dead a0 a1 : Fin N} (h : atomCheck M dead a0 a1 = true)
    {w : List (Fin 2)} (m : Bool) (hm : m = true ↔ w ∈ encLang k)
    (htail : ∀ u b, w ++ (u ++ [b]) ∈ encLang k ↔ b = 1) :
    Good M k (if m = true then a1 else a0) w := by
  have ht := atomCheck_spec M h
  intro v
  rcases nil_or_concat v with rfl | ⟨u, b, rfl⟩
  · rw [List.foldl_nil, List.append_nil, ← hm]
    cases m <;> simp [ht]
  · rw [atom_run M h b u _ (by cases m <;> simp), htail]
    split_ifs with hb <;> simp [ht, hb]

theorem good_dead {k : ℕ} {dead a0 a1 : Fin N} (h : atomCheck M dead a0 a1 = true)
    {w : List (Fin 2)} (hw : ∀ v, w ++ v ∉ encLang k) : Good M k dead w := by
  have ht := atomCheck_spec M h
  intro v
  rw [dead_run M h, ht.2.2.1]
  simp [hw v]

/-- The pruned trie check certifies the residuals and the census. -/
theorem trieCheck_spec {k : ℕ} {dead a0 a1 : Fin N} (hT : atomCheck M dead a0 a1 = true) :
    ∀ (d : ℕ) (w : List (Fin 2)) (q : Fin N) (r p A rho : ℕ) (dip : Bool) (nmin lb : ℕ),
      w.length + d = k → TrieInv w r p A rho dip nmin lb →
      trieCheck M k dead a0 a1 d q r p A rho dip nmin lb = true →
      Good M k q w ∧ CensusBelow k w := by
  intro d
  induction d with
  | zero =>
    intro w q r p A rho dip nmin lb hlen hinv hchk
    rw [trieCheck] at hchk
    by_cases hpr : (dip && Nat.ble nmin (r + p)) = true
    · simp only [hpr, ↓reduceIte] at hchk
      exact prune_case hT hlen hinv hpr hchk
    · simp only [hpr, ↓reduceIte, Bool.false_eq_true] at hchk
      simp only [Bool.and_eq_true, Bool.not_eq_true', beq_iff_eq] at hchk
      obtain ⟨hd, rfl⟩ := hchk
      have hno := hinv.hno hd
      have hnodip : ∀ j, ¬ IsDipLevel k r j := by
        intro j hj
        obtain ⟨hjk, hjd⟩ := isDipLevel_iff.mp hj
        exact hno j (by omega) hjd
      refine ⟨good_dead M hT fun v hv => ?_, ?_⟩
      · rw [mem_encLang_iff, wordVal_append] at hv
        have hk : w.length = k := by omega
        have hcls : (wordVal w + 2 ^ w.length * wordVal v) % 2 ^ k = r % 2 ^ k := by
          rw [hk, Nat.add_mul_mod_self_left, hinv.hr]
        obtain ⟨j, hj, -⟩ := (mem_descentSet_class hcls).mp hv.2
        exact hnodip j hj
      · intro c hc hcr hdip
        rw [← hinv.hr, show w.length = k by omega, Nat.mod_eq_of_lt hc] at hcr
        obtain ⟨j, hj⟩ := hdip
        exact absurd (hcr ▸ hj) (hnodip j)
  | succ d ih =>
    intro w q r p A rho dip nmin lb hlen hinv hchk
    rw [trieCheck] at hchk
    by_cases hpr : (dip && Nat.ble nmin (r + p)) = true
    · simp only [hpr, ↓reduceIte] at hchk
      exact prune_case hT (by omega) hinv hpr hchk
    · simp only [hpr, ↓reduceIte, Bool.false_eq_true] at hchk
      simp only [Bool.and_eq_true, beq_iff_eq] at hchk
      obtain ⟨⟨hacc, h0⟩, h1⟩ := hchk
      have g0 := ih (w ++ [0]) _ _ _ _ _ _ _ _ (by simp; omega) (hinv.kid 0) h0
      have g1 := ih (w ++ [1]) _ _ _ _ _ _ _ _ (by simp; omega) (hinv.kid 1) h1
      refine ⟨?_, ?_⟩
      · intro v
        rcases v with _ | ⟨b, v⟩
        · rw [List.foldl_nil, List.append_nil, hacc, mem_encLang_iff, ← inDkB_iff, hinv.hlb]
          simp only [Bool.and_eq_true, beq_iff_eq]
          rw [hinv.hr]
          constructor
          · rintro ⟨h1, h2⟩; exact ⟨Fin.ext h1, h2⟩
          · rintro ⟨h1, h2⟩; exact ⟨by rw [h1]; rfl, h2⟩
        · rw [List.foldl_cons, show w ++ b :: v = (w ++ [b]) ++ v by simp]
          fin_cases b
          · exact g0.1 v
          · exact g1.1 v
      · intro c hc hcr hdip
        have hsplit : c % 2 ^ (w.length + 1) =
            c % 2 ^ w.length + 2 ^ w.length * (c / 2 ^ w.length % 2) := Nat.mod_pow_succ
        have hb2 : c / 2 ^ w.length % 2 < 2 := Nat.mod_lt _ (by norm_num)
        rcases (by omega : c / 2 ^ w.length % 2 = 0 ∨ c / 2 ^ w.length % 2 = 1) with hb | hb
        · apply g0.2 c hc _ hdip
          rw [List.length_append, List.length_singleton, hsplit, hb, wordVal_concat, hcr]
          simp
        · apply g1.2 c hc _ hdip
          rw [List.length_append, List.length_singleton, hsplit, hb, wordVal_concat, hcr]
          simp
where
  prune_case {k : ℕ} {dead a0 a1 : Fin N} (hT : atomCheck M dead a0 a1 = true)
      {w : List (Fin 2)} {d : ℕ} {q : Fin N} {r p A rho : ℕ} {dip : Bool} {nmin lb : ℕ}
      (hlen : w.length + d = k) (hinv : TrieInv w r p A rho dip nmin lb)
      (hpr : (dip && Nat.ble nmin (r + p)) = true)
      (hchk : (q == if (lb == 1 && inDkB k r) = true then a1 else a0) = true) :
      Good M k q w ∧ CensusBelow k w := by
    simp only [Bool.and_eq_true, Nat.ble_eq] at hpr
    obtain ⟨rfl, hn⟩ := hpr
    have hmem : ((lb == 1 && inDkB k r) = true) ↔ w ∈ encLang k := by
      rw [mem_encLang_iff, ← inDkB_iff, hinv.hlb, hinv.hr]
      simp only [Bool.and_eq_true, beq_iff_eq]
      constructor
      · rintro ⟨h1, h2⟩; exact ⟨Fin.ext h1, h2⟩
      · rintro ⟨h1, h2⟩; exact ⟨by rw [h1]; rfl, h2⟩
    rw [beq_iff_eq] at hchk
    refine ⟨hchk ▸ good_atom M hT _ hmem (prune_sem hinv (by omega) hn), ?_⟩
    intro c hc hcr hdip
    obtain ⟨j, hj, hjd, hjt⟩ := hinv.hyes rfl
    have hrl : r < 2 ^ w.length := hinv.hr ▸ wordVal_lt w
    have hcls : c % 2 ^ w.length = r % 2 ^ w.length := by
      rw [hcr, ← hinv.hr, Nat.mod_eq_of_lt hrl]
    have hcg := prefix_congr hcls hj
    have hjk : IsDipLevel k c j := isDipLevel_iff.mpr ⟨by omega, hcg.2.2.1.mpr hjd⟩
    have hrc : r ≤ c := by rw [← hinv.hr] at hcr; rw [← hcr]; exact Nat.mod_le _ _
    have hpk : 2 ^ w.length ≤ 2 ^ k := Nat.pow_le_pow_right (by norm_num) (by omega)
    have := classThreshold_le hjk
    rw [hcg.2.2.2] at this
    rw [hinv.hp] at hn
    omega

end Machine

/-! ## Separation: a lower bound on every recognizing complete DFA -/

/-- A separating tree: a node tests acceptance after the word with code
`e`, a leaf names a state. -/
inductive STree where
  | leaf (q : ℕ)
  | node (e : ℕ) (f t : STree)

/-- Decode a word code `val(w) + 2^|w|`, LSB first. -/
def decodeAux : ℕ → ℕ → List (Fin 2)
  | 0, _ => []
  | f + 1, c => if c ≤ 1 then [] else ⟨c % 2, Nat.mod_lt _ (by norm_num)⟩ :: decodeAux f (c / 2)

/-- The word with code `c`. -/
def decodeWord (c : ℕ) : List (Fin 2) :=
  decodeAux 64 c

/-- `ℕ`-indexed universal check below `n`. -/
def allBelow (f : ℕ → Bool) : ℕ → Bool
  | 0 => true
  | n + 1 => f n && allBelow f n

theorem allBelow_spec {f : ℕ → Bool} {n : ℕ} (h : allBelow f n = true) : ∀ i < n, f i = true := by
  induction n with
  | zero => intro i hi; omega
  | succ n ih =>
    simp only [allBelow, Bool.and_eq_true] at h
    intro i hi
    rcases Nat.lt_succ_iff_lt_or_eq.mp hi with hi | rfl
    · exact ih h.2 i hi
    · exact h.1

section Machine

variable {N : ℕ} (M : CompleteDFA N)

/-- The leaf a state reaches in the separating tree. -/
def classify : STree → Fin N → ℕ
  | .leaf i, _ => i
  | .node e f t, q =>
    if M.accept ((decodeWord e).foldl M.step q) = true then classify t q else classify f q

theorem classify_congr (t : STree) {q q' : Fin N}
    (h : ∀ e : List (Fin 2), M.accept (e.foldl M.step q) = M.accept (e.foldl M.step q')) :
    classify M t q = classify M t q' := by
  induction t with
  | leaf i => rfl
  | node e f t ihf iht => simp only [classify, h, ihf, iht]

/-- Every state reaches the leaf naming it. -/
def classifyAll (t : STree) : Bool :=
  allBelow (fun i => if h : i < N then classify M t ⟨i, h⟩ == i else false) N

/-- The `j`-th code of the list is an access word of state `i + j`. -/
def accessCheck : ℕ → List ℕ → Bool
  | _, [] => true
  | i, c :: cs => ((decodeWord c).foldl M.step M.start).val == i && accessCheck (i + 1) cs

theorem accessCheck_spec : ∀ (W : List ℕ) (i : ℕ), accessCheck M i W = true →
    ∀ j < W.length, ((decodeWord (W.getD j 0)).foldl M.step M.start).val = i + j := by
  intro W
  induction W with
  | nil => intro i _ j hj; simp at hj
  | cons c cs ih =>
    intro i h j hj
    simp only [accessCheck, Bool.and_eq_true, beq_iff_eq] at h
    rcases j with _ | j
    · simpa using h.1
    · simp only [List.getD_cons_succ]
      rw [ih (i + 1) h.2 j (by simpa using hj)]
      ring

/-- Separation: `N` reachable, pairwise distinguishable states force at
least `N` states on every complete DFA with the same language. -/
theorem le_of_separated (W : List ℕ) (t : STree) (hlen : W.length = N)
    (hacc : accessCheck M 0 W = true) (hcls : classifyAll M t = true)
    {N' : ℕ} (M' : CompleteDFA N') (hM : M'.lang = M.lang) : N ≤ N' := by
  have hrun := accessCheck_spec M W 0 hacc
  have hcl := allBelow_spec hcls
  let f : Fin N → Fin N' := fun i => (decodeWord (W.getD i.val 0)).foldl M'.step M'.start
  have hsame : ∀ x : List (Fin 2),
      M'.accept (x.foldl M'.step M'.start) = M.accept (x.foldl M.step M.start) := by
    intro x
    exact Bool.eq_iff_iff.mpr (Set.ext_iff.mp hM x)
  have hstate : ∀ i : Fin N,
      (decodeWord (W.getD i.val 0)).foldl M.step M.start = i := by
    intro i
    apply Fin.ext
    rw [hrun i.val (by omega)]
    simp
  have hinj : Function.Injective f := by
    intro i j hij
    have hall : ∀ e : List (Fin 2),
        M.accept (e.foldl M.step i) = M.accept (e.foldl M.step j) := by
      intro e
      have hi := hsame (decodeWord (W.getD i.val 0) ++ e)
      have hj := hsame (decodeWord (W.getD j.val 0) ++ e)
      rw [List.foldl_append, List.foldl_append, hstate] at hi hj
      rw [← hi, ← hj]
      show M'.accept (e.foldl M'.step (f i)) = M'.accept (e.foldl M'.step (f j))
      rw [hij]
    have hc := classify_congr M t hall
    have hi := hcl i.val i.isLt
    have hj := hcl j.val j.isLt
    simp only [i.isLt, j.isLt, dite_true, beq_iff_eq] at hi hj
    exact Fin.ext (by rw [← hi, ← hj, hc])
  simpa using Fintype.card_le_of_injective f hinj

/-- The certificate: a table machine passing the trie check, with a
separating tree, has exactly the minimal state count, and gives the
census at level `k`. -/
theorem certify {k : ℕ} (dead a0 a1 : Fin N) (W : List ℕ) (t : STree)
    (hT : atomCheck M dead a0 a1 = true)
    (hD : trieCheck M k dead a0 a1 k M.start 0 1 1 0 false 0 0 = true)
    (hlen : W.length = N) (hacc : accessCheck M 0 W = true) (hcls : classifyAll M t = true) :
    minStates (encLang k) = N ∧
      ∀ c < 2 ^ k, HasDipLevel k c → classThreshold k c ≤ c + 2 ^ k := by
  have hinv : TrieInv [] 0 1 1 0 false 0 0 := by
    refine ⟨rfl, rfl, by simp [oddSteps], rfl, rfl, ?_, by simp⟩
    intro _ j hj
    have : j = 0 := by simpa using hj
    subst this
    simp [dipAt, oddSteps]
  obtain ⟨hgood, hcen⟩ := trieCheck_spec M hT k [] M.start 0 1 1 0 false 0 0 (by simp) hinv hD
  have hlang : M.lang = encLang k := by
    ext w
    exact hgood w
  refine ⟨le_antisymm (Nat.sInf_le ⟨M, hlang⟩) ?_, fun c hc hd => hcen c hc (by simp [wordVal, Nat.mod_one]) hd⟩
  obtain ⟨M', hM'⟩ := Nat.sInf_mem (⟨N, M, hlang⟩ : {N | ∃ M : CompleteDFA N, M.lang = encLang k}.Nonempty)
  exact le_of_separated M W t hlen hacc hcls M' (hM'.trans hlang.symm)

end Machine

/-! ## The nine certified levels -/

/-- Level 2: the minimal complete DFA (5 states) as packed transition
and acceptance data; its tail states are `4` (dead), `1` and `3`. -/
def tbl2 : ℕ :=
  0x100400c010100100c0100801

/-- Level 2: acceptance bits. -/
def acc2 : ℕ :=
  0x8

/-- Level 2: the table machine. -/
def machine2 : CompleteDFA 5 :=
  tableDFA 5 10 (by norm_num) tbl2 acc2

/-- Level 2: access words (codes) of the 5 states, in state order. -/
def access2 : List ℕ :=
  [1, 2, 3, 6, 7]

/-- Level 2: a separating tree of the 5 states. -/
def sep2 : STree :=
  STree.node 1 (STree.node 3 (STree.node 6 (STree.leaf 4) (STree.node 13 (STree.leaf 2) (STree.leaf
    0))) (STree.leaf 1)) (STree.leaf 3)

/-- Level 2: the minimal count is 5, and the census holds. -/
theorem cert2 : minStates (encLang 2) = 5 ∧
    ∀ c < 2 ^ 2, HasDipLevel 2 c → classThreshold 2 c ≤ c + 2 ^ 2 :=
  certify machine2 ⟨4, by norm_num⟩ ⟨1, by norm_num⟩ ⟨3, by norm_num⟩ access2 sep2
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel)

/-- Level 4: the minimal complete DFA (7 states) as packed transition
and acceptance data; its tail states are `6` (dead), `1` and `3`. -/
def tbl4 : ℕ :=
  0x1806018010180500c010100100c0100801

/-- Level 4: acceptance bits. -/
def acc4 : ℕ :=
  0x18

/-- Level 4: the table machine. -/
def machine4 : CompleteDFA 7 :=
  tableDFA 7 10 (by norm_num) tbl4 acc4

/-- Level 4: access words (codes) of the 7 states, in state order. -/
def access4 : List ℕ :=
  [1, 2, 3, 6, 7, 11, 15]

/-- Level 4: a separating tree of the 7 states. -/
def sep4 : STree :=
  STree.node 1 (STree.node 3 (STree.node 7 (STree.node 6 (STree.leaf 6) (STree.leaf 5)) (STree.leaf
    0)) (STree.node 7 (STree.leaf 2) (STree.leaf 1))) (STree.node 3 (STree.leaf 4) (STree.leaf 3))

/-- Level 4: the minimal count is 7, and the census holds. -/
theorem cert4 : minStates (encLang 4) = 7 ∧
    ∀ c < 2 ^ 4, HasDipLevel 4 c → classThreshold 4 c ≤ c + 2 ^ 4 :=
  certify machine4 ⟨6, by norm_num⟩ ⟨1, by norm_num⟩ ⟨3, by norm_num⟩ access4 sep4
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel)

/-- Level 6: the minimal complete DFA (10 states) as packed transition
and acceptance data; its tail states are `9` (dead), `1` and `3`. -/
def tbl6 : ℕ :=
  0x240900c09024010240801c010180500c010100100c0100801

/-- Level 6: acceptance bits. -/
def acc6 : ℕ :=
  0x98

/-- Level 6: the table machine. -/
def machine6 : CompleteDFA 10 :=
  tableDFA 10 10 (by norm_num) tbl6 acc6

/-- Level 6: access words (codes) of the 10 states, in state order. -/
def access6 : List ℕ :=
  [1, 2, 3, 6, 7, 11, 15, 27, 23, 31]

/-- Level 6: a separating tree of the 10 states. -/
def sep6 : STree :=
  STree.node 1 (STree.node 3 (STree.node 7 (STree.node 6 (STree.leaf 9) (STree.leaf 6)) (STree.leaf
    0)) (STree.node 7 (STree.node 29 (STree.leaf 2) (STree.leaf 5)) (STree.node 6 (STree.leaf 8)
    (STree.leaf 1)))) (STree.node 3 (STree.node 14 (STree.leaf 4) (STree.leaf 7)) (STree.leaf 3))

/-- Level 6: the minimal count is 10, and the census holds. -/
theorem cert6 : minStates (encLang 6) = 10 ∧
    ∀ c < 2 ^ 6, HasDipLevel 6 c → classThreshold 6 c ≤ c + 2 ^ 6 :=
  certify machine6 ⟨9, by norm_num⟩ ⟨1, by norm_num⟩ ⟨3, by norm_num⟩ access6 sep6
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel)

/-- Level 8: the minimal complete DFA (25 states) as packed transition
and acceptance data; its tail states are `21` (dead), `1` and `3`. -/
def tbl8 : ℕ :=
  0x54010540100c150541505c150541605c01054180580105c01058150541404c120441003c0e0340c00c0b028010240801c010180500c010100100c0100801

/-- Level 8: acceptance bits. -/
def acc8 : ℕ :=
  0x8282d8

/-- Level 8: the table machine. -/
def machine8 : CompleteDFA 25 :=
  tableDFA 25 10 (by norm_num) tbl8 acc8

/-- Level 8: access words (codes) of the 25 states, in state order. -/
def access8 : List ℕ :=
  [1, 2, 3, 6, 7, 11, 15, 27, 23, 31, 59, 39, 47, 63, 91, 123, 71, 103, 79, 111, 95, 127, 219, 251,
    167]

/-- Level 8: a separating tree of the 25 states. -/
def sep8 : STree :=
  STree.node 1 (STree.node 3 (STree.node 7 (STree.node 6 (STree.leaf 21) (STree.node 12 (STree.node
    14 (STree.leaf 13) (STree.leaf 19)) (STree.node 14 (STree.leaf 12) (STree.leaf 24))))
    (STree.node 6 (STree.leaf 14) (STree.node 13 (STree.leaf 16) (STree.leaf 0)))) (STree.node 7
    (STree.node 6 (STree.node 12 (STree.leaf 20) (STree.leaf 11)) (STree.node 15 (STree.leaf 18)
    (STree.leaf 5))) (STree.node 6 (STree.node 14 (STree.leaf 22) (STree.leaf 10)) (STree.node 12
    (STree.leaf 8) (STree.node 29 (STree.leaf 2) (STree.leaf 1)))))) (STree.node 3 (STree.node 6
    (STree.node 13 (STree.leaf 17) (STree.leaf 9)) (STree.node 7 (STree.leaf 23) (STree.leaf 7)))
    (STree.node 7 (STree.node 13 (STree.leaf 6) (STree.leaf 15)) (STree.node 14 (STree.leaf 4)
    (STree.leaf 3))))

/-- Level 8: the minimal count is 25, and the census holds. -/
theorem cert8 : minStates (encLang 8) = 25 ∧
    ∀ c < 2 ^ 8, HasDipLevel 8 c → classThreshold 8 c ≤ c + 2 ^ 8 :=
  certify machine8 ⟨21, by norm_num⟩ ⟨1, by norm_num⟩ ⟨3, by norm_num⟩ access8 sep8
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel)

/-- Level 10: the minimal complete DFA (38 states) as packed transition
and acceptance data; its tail states are `32` (dead), `1` and `3`. -/
def tbl10 : ℕ :=
  0x800100c20080240942009020080200802308c010802200c21084010880100c230880100c22084200801f0781d0741c06c010581a064010600105c160541404c120441003c0e0340c00c0b028010240801c010180500c010100100c0100801

/-- Level 10: acceptance bits. -/
def acc10 : ℕ :=
  0x20490282d8

/-- Level 10: the table machine. -/
def machine10 : CompleteDFA 38 :=
  tableDFA 38 10 (by norm_num) tbl10 acc10

/-- Level 10: access words (codes) of the 38 states, in state order. -/
def access10 : List ℕ :=
  [1, 2, 3, 6, 7, 11, 15, 27, 23, 31, 59, 39, 47, 63, 91, 123, 71, 103, 79, 111, 95, 127, 155, 219,
    251, 199, 167, 207, 175, 239, 223, 191, 255, 411, 347, 327, 923, 859]

/-- Level 10: a separating tree of the 38 states. -/
def sep10 : STree :=
  STree.node 1 (STree.node 3 (STree.node 6 (STree.node 7 (STree.node 15 (STree.node 12 (STree.node
    24 (STree.leaf 32) (STree.leaf 21)) (STree.leaf 31)) (STree.leaf 22)) (STree.node 13
    (STree.leaf 33) (STree.leaf 14))) (STree.node 7 (STree.node 12 (STree.node 14 (STree.node 24
    (STree.leaf 29) (STree.leaf 13)) (STree.node 13 (STree.leaf 35) (STree.leaf 19))) (STree.leaf
    12)) (STree.node 13 (STree.node 15 (STree.leaf 26) (STree.leaf 16)) (STree.leaf 0))))
    (STree.node 6 (STree.node 7 (STree.node 14 (STree.node 12 (STree.leaf 34) (STree.leaf 20))
    (STree.leaf 11)) (STree.node 14 (STree.node 12 (STree.leaf 36) (STree.leaf 25)) (STree.node 15
    (STree.leaf 10) (STree.leaf 28)))) (STree.node 7 (STree.node 15 (STree.leaf 18) (STree.leaf 5))
    (STree.node 12 (STree.node 24 (STree.leaf 23) (STree.leaf 8)) (STree.node 29 (STree.leaf 2)
    (STree.leaf 1)))))) (STree.node 3 (STree.node 6 (STree.node 14 (STree.leaf 9) (STree.leaf 17))
    (STree.node 7 (STree.node 13 (STree.node 15 (STree.leaf 37) (STree.leaf 27)) (STree.leaf 30))
    (STree.node 15 (STree.leaf 24) (STree.leaf 7)))) (STree.node 7 (STree.node 13 (STree.leaf 6)
    (STree.leaf 15)) (STree.node 14 (STree.leaf 4) (STree.leaf 3))))

/-- Level 10: the minimal count is 38, and the census holds. -/
theorem cert10 : minStates (encLang 10) = 38 ∧
    ∀ c < 2 ^ 10, HasDipLevel 10 c → classThreshold 10 c ≤ c + 2 ^ 10 :=
  certify machine10 ⟨32, by norm_num⟩ ⟨1, by norm_num⟩ ⟨3, by norm_num⟩ access10 sep10
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel)

/-- Level 12: the minimal complete DFA (75 states) as packed transition
and acceptance data; its tail states are `50` (dead), `1` and `3`. -/
def tbl12 : ℕ :=
  0xc8010c80100c320c84a0c84a12032124320c8480c8471100100c430c84500c470c8440c8471183200c45118011103210c011143200c440c84310c320c832108320c8340e0350cc32104330e0321003f0f83d0e83c0c83b0d83a0e4380dc360d4340c8330c8310c02f09c010b82d0b02600c2b0a8010a4280980100c270980100c2509023088210801f0781d0700106c1a064010600105c160541404c120441003c0e0340c00c0b028010240801c010180500c010100100c0100801

/-- Level 12: acceptance bits. -/
def acc12 : ℕ :=
  0x24642800201110282d8

/-- Level 12: the table machine. -/
def machine12 : CompleteDFA 75 :=
  tableDFA 75 10 (by norm_num) tbl12 acc12

/-- Level 12: access words (codes) of the 75 states, in state order. -/
def access12 : List ℕ :=
  [1, 2, 3, 6, 7, 11, 15, 27, 23, 31, 59, 39, 47, 63, 91, 123, 71, 103, 79, 111, 95, 127, 155, 219,
    251, 199, 167, 231, 207, 175, 239, 159, 223, 191, 255, 283, 411, 347, 507, 327, 359, 487, 463,
    303, 495, 287, 415, 319, 447, 383, 511, 539, 667, 923, 603, 859, 763, 1019, 583, 615, 743, 719,
    975, 559, 815, 799, 895, 1563, 1435, 1627, 2043, 1255, 2587, 3483, 3067]

/-- Level 12: a separating tree of the 75 states. -/
def sep12 : STree :=
  STree.node 1 (STree.node 3 (STree.node 6 (STree.node 7 (STree.node 12 (STree.node 13 (STree.node
    15 (STree.node 14 (STree.node 24 (STree.node 26 (STree.node 27 (STree.leaf 50) (STree.leaf 46))
    (STree.leaf 35)) (STree.node 48 (STree.leaf 48) (STree.leaf 60))) (STree.leaf 63)) (STree.node
    27 (STree.node 31 (STree.leaf 44) (STree.leaf 54)) (STree.leaf 22))) (STree.node 24 (STree.leaf
    51) (STree.leaf 21))) (STree.node 24 (STree.leaf 52) (STree.node 30 (STree.leaf 71) (STree.leaf
    33)))) (STree.node 13 (STree.node 15 (STree.leaf 56) (STree.node 28 (STree.leaf 69) (STree.leaf
    43))) (STree.node 24 (STree.leaf 14) (STree.leaf 36)))) (STree.node 7 (STree.node 14
    (STree.node 12 (STree.node 24 (STree.node 26 (STree.node 50 (STree.leaf 34) (STree.leaf 40))
    (STree.node 30 (STree.leaf 61) (STree.leaf 31))) (STree.leaf 13)) (STree.leaf 12)) (STree.node
    12 (STree.node 13 (STree.node 30 (STree.leaf 30) (STree.node 28 (STree.leaf 67) (STree.leaf
    39))) (STree.leaf 19)) (STree.node 15 (STree.leaf 74) (STree.leaf 47)))) (STree.node 13
    (STree.node 25 (STree.leaf 26) (STree.leaf 16)) (STree.leaf 0)))) (STree.node 7 (STree.node 6
    (STree.node 12 (STree.node 13 (STree.node 25 (STree.leaf 49) (STree.leaf 59)) (STree.node 15
    (STree.node 30 (STree.leaf 68) (STree.leaf 37)) (STree.leaf 45))) (STree.node 14 (STree.node 13
    (STree.leaf 27) (STree.leaf 20)) (STree.leaf 11))) (STree.node 51 (STree.leaf 5) (STree.leaf
    18))) (STree.node 6 (STree.node 14 (STree.node 13 (STree.leaf 42) (STree.node 12 (STree.leaf
    72) (STree.node 56 (STree.leaf 64) (STree.leaf 25)))) (STree.node 15 (STree.node 26 (STree.leaf
    38) (STree.leaf 10)) (STree.node 56 (STree.leaf 58) (STree.leaf 29)))) (STree.node 12
    (STree.node 24 (STree.node 60 (STree.leaf 53) (STree.leaf 23)) (STree.leaf 8)) (STree.node 29
    (STree.leaf 2) (STree.leaf 1)))))) (STree.node 3 (STree.node 7 (STree.node 6 (STree.node 12
    (STree.leaf 66) (STree.node 13 (STree.leaf 70) (STree.leaf 9))) (STree.node 13 (STree.leaf 73)
    (STree.node 57 (STree.leaf 55) (STree.leaf 32)))) (STree.node 6 (STree.node 12 (STree.leaf 41)
    (STree.leaf 17)) (STree.node 15 (STree.leaf 65) (STree.node 25 (STree.node 53 (STree.leaf 24)
    (STree.leaf 7)) (STree.leaf 28))))) (STree.node 7 (STree.node 13 (STree.node 24 (STree.leaf 6)
    (STree.leaf 57)) (STree.leaf 15)) (STree.node 6 (STree.leaf 62) (STree.node 14 (STree.leaf 4)
    (STree.leaf 3)))))

/-- Level 12: the minimal count is 75, and the census holds. -/
theorem cert12 : minStates (encLang 12) = 75 ∧
    ∀ c < 2 ^ 12, HasDipLevel 12 c → classThreshold 12 c ≤ c + 2 ^ 12 :=
  certify machine12 ⟨50, by norm_num⟩ ⟨1, by norm_num⟩ ⟨3, by norm_num⟩ access12 sep12
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel)

/-- Level 14: the minimal complete DFA (118 states) as packed transition
and acceptance data; its tail states are `81` (dead), `1` and `3`. -/
def tbl14 : ℕ :=
  0xc51144011440100c741d4011d401144741cc011d4511cc011447500c751447400c741cc511446f19c6e19c511446d1a4681c8671446f1c06f1b4711446b1b4711c06f1a45119c6e1a86d1b4511b06b1ac511ac6a1a4681446714451144661906516851168621846400c611506318c5116c011545100c621486100c5e1805f15c5e1445d1645d1700116c5a00c581640115855150011605700c56154541445214c521445013c411384d0ec381304b12849120350ec4711845110430f442104400fc3e0e43d0f03b0e8390e0370d8350d0330c8310c0010bc2e0b42800c2c0ac010a8290a00100c270980100c2509023088210801f0781d0700106c1a064010600105c160541404c120441003c0e0340c00c0b028010240801c010180500c010100100c0100801

/-- Level 14: acceptance bits. -/
def acc14 : ℕ :=
  0xd12011a08815094140c01110282d8

/-- Level 14: the table machine. -/
def machine14 : CompleteDFA 118 :=
  tableDFA 118 10 (by norm_num) tbl14 acc14

/-- Level 14: access words (codes) of the 118 states, in state order. -/
def access14 : List ℕ :=
  [1, 2, 3, 6, 7, 11, 15, 27, 23, 31, 59, 39, 47, 63, 91, 123, 71, 103, 79, 111, 95, 127, 155, 219,
    251, 199, 167, 231, 207, 175, 239, 159, 223, 191, 255, 283, 411, 347, 507, 327, 423, 359, 487,
    463, 303, 495, 287, 415, 479, 319, 447, 383, 511, 539, 795, 667, 923, 603, 859, 763, 1019, 583,
    679, 935, 615, 871, 743, 719, 975, 559, 815, 751, 799, 671, 927, 735, 991, 703, 959, 895, 767,
    1023, 1051, 1563, 1179, 1691, 1435, 1115, 1627, 2043, 1191, 1703, 1959, 1127, 1255, 1231, 1743,
    1071, 1327, 1695, 1503, 1407, 1279, 2075, 2587, 3611, 2203, 3227, 3483, 3163, 3067, 2727, 3751,
    2983, 3119, 6171, 4635, 4251]

/-- Level 14: a separating tree of the 118 states. -/
def sep14 : STree :=
  STree.node 1 (STree.node 3 (STree.node 6 (STree.node 7 (STree.node 12 (STree.node 15 (STree.node
    13 (STree.node 14 (STree.node 24 (STree.node 27 (STree.node 29 (STree.node 48 (STree.leaf 81)
    (STree.leaf 80)) (STree.leaf 73)) (STree.node 58 (STree.leaf 71) (STree.leaf 47))) (STree.node
    28 (STree.node 48 (STree.leaf 65) (STree.leaf 102)) (STree.leaf 66))) (STree.leaf 99))
    (STree.node 28 (STree.leaf 85) (STree.leaf 74))) (STree.node 30 (STree.node 54 (STree.leaf 87)
    (STree.leaf 45)) (STree.leaf 57))) (STree.node 15 (STree.node 24 (STree.node 28 (STree.leaf 54)
    (STree.leaf 93)) (STree.node 26 (STree.leaf 111) (STree.leaf 55))) (STree.node 14 (STree.leaf
    22) (STree.leaf 94)))) (STree.node 13 (STree.node 15 (STree.node 27 (STree.leaf 78) (STree.leaf
    100)) (STree.node 26 (STree.leaf 109) (STree.leaf 59))) (STree.node 14 (STree.node 30
    (STree.leaf 36) (STree.leaf 14)) (STree.node 30 (STree.leaf 76) (STree.leaf 88))))) (STree.node
    7 (STree.node 12 (STree.node 14 (STree.node 13 (STree.node 30 (STree.leaf 82) (STree.leaf 41))
    (STree.leaf 13)) (STree.node 24 (STree.node 28 (STree.leaf 107) (STree.leaf 39)) (STree.leaf
    35))) (STree.node 13 (STree.node 15 (STree.node 24 (STree.leaf 31) (STree.node 30 (STree.leaf
    30) (STree.leaf 116))) (STree.node 24 (STree.leaf 49) (STree.leaf 48))) (STree.node 24
    (STree.node 28 (STree.leaf 69) (STree.node 25 (STree.leaf 84) (STree.leaf 19))) (STree.leaf
    12)))) (STree.node 13 (STree.node 14 (STree.node 24 (STree.leaf 77) (STree.leaf 101))
    (STree.node 25 (STree.leaf 113) (STree.leaf 16))) (STree.node 12 (STree.leaf 21) (STree.node 31
    (STree.leaf 26) (STree.leaf 0)))))) (STree.node 6 (STree.node 7 (STree.node 12 (STree.node 13
    (STree.node 29 (STree.leaf 90) (STree.leaf 51)) (STree.node 15 (STree.node 30 (STree.leaf 103)
    (STree.leaf 37)) (STree.node 29 (STree.leaf 64) (STree.leaf 95)))) (STree.node 14 (STree.node
    13 (STree.node 15 (STree.leaf 33) (STree.leaf 27)) (STree.leaf 20)) (STree.leaf 11)))
    (STree.node 12 (STree.node 15 (STree.node 26 (STree.leaf 38) (STree.leaf 10)) (STree.node 14
    (STree.leaf 117) (STree.leaf 61))) (STree.node 15 (STree.node 28 (STree.leaf 53) (STree.leaf
    86)) (STree.node 24 (STree.leaf 25) (STree.node 26 (STree.leaf 104) (STree.leaf 44))))))
    (STree.node 7 (STree.node 12 (STree.node 14 (STree.node 26 (STree.leaf 34) (STree.leaf 67))
    (STree.leaf 98)) (STree.node 15 (STree.leaf 110) (STree.leaf 5))) (STree.node 12 (STree.node 14
    (STree.node 13 (STree.node 15 (STree.leaf 62) (STree.leaf 97)) (STree.node 24 (STree.leaf 23)
    (STree.leaf 8))) (STree.node 30 (STree.node 27 (STree.leaf 46) (STree.leaf 56)) (STree.node 24
    (STree.leaf 106) (STree.leaf 29)))) (STree.node 15 (STree.leaf 40) (STree.node 29 (STree.leaf
    2) (STree.node 24 (STree.leaf 75) (STree.node 59 (STree.leaf 18) (STree.leaf 1)))))))))
    (STree.node 3 (STree.node 6 (STree.node 7 (STree.node 14 (STree.node 12 (STree.node 24
    (STree.leaf 52) (STree.leaf 96)) (STree.node 13 (STree.leaf 105) (STree.leaf 9))) (STree.node
    28 (STree.node 48 (STree.leaf 50) (STree.leaf 79)) (STree.leaf 92))) (STree.node 12 (STree.leaf
    42) (STree.leaf 17))) (STree.node 7 (STree.node 13 (STree.leaf 115) (STree.node 27 (STree.leaf
    32) (STree.leaf 58))) (STree.node 14 (STree.leaf 89) (STree.node 29 (STree.leaf 112)
    (STree.node 53 (STree.leaf 24) (STree.leaf 7)))))) (STree.node 7 (STree.node 6 (STree.leaf 91)
    (STree.node 13 (STree.node 12 (STree.leaf 83) (STree.node 24 (STree.leaf 6) (STree.leaf 63)))
    (STree.node 15 (STree.leaf 108) (STree.node 29 (STree.leaf 60) (STree.leaf 15))))) (STree.node
    6 (STree.node 12 (STree.leaf 68) (STree.leaf 114)) (STree.node 14 (STree.node 13 (STree.leaf
    43) (STree.node 15 (STree.leaf 4) (STree.leaf 70))) (STree.node 13 (STree.leaf 72) (STree.node
    29 (STree.leaf 28) (STree.leaf 3)))))))

/-- Level 14: the minimal count is 118, and the census holds. -/
theorem cert14 : minStates (encLang 14) = 118 ∧
    ∀ c < 2 ^ 14, HasDipLevel 14 c → classThreshold 14 c ≤ c + 2 ^ 14 :=
  certify machine14 ⟨81, by norm_num⟩ ⟨1, by norm_num⟩ ⟨3, by norm_num⟩ access14 sep14
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel)

/-- Level 16: the minimal complete DFA (352 states) as packed transition
and acceptance data; its tail states are `249` (dead), `1` and `3`. -/
def tbl16 : ℕ :=
  0x3e40100cf93e4015740100d5f5780157401578013e55f578f93e55f00d5f3e55e00d5e574f93e5573e5575455c5555b5455c5595a558f9561575555b3e5563e55354cf95595a565535615754956544f9554f95515154d523e5513e54f540f952c01520015040150c01500f93e5403e54751cf95014451949538014f0f9520014f4015394f3e54a50d3f4f80100d3e00d4d541433e54f528f94fd3d5394f5294c5154d50401514f900d495294c5154d00d445380152c015080100d4c00d4d00d3d5194900d4c4f1413e53c52d4600d4400d4151d3e3e5454f94a00d4900d433e5463e53f52147518f94f401509455014450c0150801505404fcf94f8014f53c3e4f94cd2b3e5344893b4d101400ff4e129408013e4fc3f1313e915405354d0f93e93a00d3947d064e00100d284dd044d90e4d51a00d2d00d274c13441d31481334b9123e53348532408014a5274952a3f0f94c92541d3147001498014c12c4412f4392e4952d00d2c4a5234592b00d1e44c014a929430014892800d0c49d2249925490fa464013e52348d224851445d094600140d0b4440141c01480fe47d1e4251d4711b4311a4290900d154650b460fd45c0145801439133e9154010f3f50700d0800d1444d124451043d0e3ec014110d4050c42d0a4250800d07418f9414fd4110340901400ff00cfe3f4fc3ecfa3e4f73e0f13dcf63d4f4300d83ccf23c4dd3c0ef274ee3b4c5344ec34ceb29ca62c0ea3a4a53a0e7398e53909e294e3388e1380b437cde344d0374c0370db28cda364d835cd6354d434cd2344d033cce3349a318cc32cbb328c9320c7318c52a4c430c9f308c1300bf2f8a52d0bd2f0bb2e8b9288b82dcb62d4b42ccb22c4b02bcae2b4ac2acaa2a4a829ca6294a428ca2284a027c9e2749c26c9a2649825c962549424c922449023c8e2348c00c8b2288900c8821c86214841b40120c82204801987f1f8011f47c00c7b1e87900c781dc7600c751d0731c8711c06f1b8011b46c1ac6a00c691a00119c66194011906300c621846017c5e1745c16c5a1645815c561545414c521445013c4e1344c12c4a1244811c461144410c42104400fc3e0f43c0ec3a0e4380dc360d4340cc320c4010c02f0b82d00c2c0ac010a8290a00100c270980100c2509023088210801f0781d0700106c1a064010600105c160541404c120441003c0e0340c00c0b028010240801c010180500c010100100c0100801

/-- Level 16: acceptance bits. -/
def acc16 : ℕ :=
  0x2331490401c1005393c200050901031090aa240014a288882080200864816930220a8a8a2a280c05110282d8

/-- Level 16: the table machine. -/
def machine16 : CompleteDFA 352 :=
  tableDFA 352 10 (by norm_num) tbl16 acc16

/-- Level 16: access words (codes) of the 352 states, in state order. -/
def access16 : List ℕ :=
  [1, 2, 3, 6, 7, 11, 15, 27, 23, 31, 59, 39, 47, 63, 91, 123, 71, 103, 79, 111, 95, 127, 155, 219,
    251, 199, 167, 231, 207, 175, 239, 159, 223, 191, 255, 283, 411, 347, 507, 327, 423, 359, 487,
    463, 303, 367, 495, 287, 415, 479, 319, 447, 383, 511, 539, 795, 667, 923, 603, 859, 763, 1019,
    583, 839, 679, 935, 615, 871, 743, 999, 719, 975, 559, 815, 623, 879, 751, 1007, 543, 799, 671,
    927, 735, 991, 575, 831, 703, 959, 639, 895, 767, 1023, 1051, 1563, 1307, 1819, 1179, 1691,
    1435, 1115, 1627, 1883, 1275, 1787, 2043, 1095, 1351, 1863, 1191, 1703, 1959, 1127, 1639, 1383,
    1895, 1255, 1767, 1511, 1231, 1743, 1487, 1071, 1583, 1327, 1135, 1647, 1903, 1263, 1519, 2031,
    1055, 1567, 1183, 1695, 1439, 1951, 1247, 1503, 2015, 1087, 1343, 1855, 1215, 1727, 1471, 1983,
    1151, 1663, 1407, 1919, 1279, 1791, 1535, 2047, 2075, 3099, 2587, 3611, 2331, 3355, 2843, 3867,
    2203, 3227, 2715, 3739, 2459, 3483, 2139, 3163, 2651, 3675, 2907, 3931, 2299, 3323, 2811, 3835,
    3067, 4091, 2119, 3143, 2375, 3399, 2887, 2215, 3239, 2727, 3751, 2983, 3175, 2663, 3687, 2407,
    3431, 3943, 2279, 2791, 3815, 2535, 3559, 2255, 3279, 3791, 2511, 3119, 2607, 3631, 2351, 3375,
    2159, 3183, 2671, 3695, 2927, 3951, 2287, 3311, 2543, 3055, 4079, 3103, 2207, 3231, 3743, 2463,
    3487, 2975, 3295, 2527, 3551, 3039, 4063, 3135, 2367, 2239, 2751, 3519, 3007, 2175, 3199, 3711,
    2431, 3455, 2303, 3327, 2815, 3839, 3583, 4095, 4123, 6171, 5147, 7195, 4635, 5659, 7707, 4379,
    6427, 5403, 7451, 6939, 7963, 4251, 5275, 7323, 4763, 6811, 5787, 4507, 4187, 6235, 5211, 7259,
    4699, 6747, 5723, 5371, 7931, 7163, 8187, 6215, 5447, 4935, 6983, 4263, 5287, 7335, 6823, 6503,
    5479, 7527, 6887, 5863, 7911, 6631, 4303, 5839, 7887, 4655, 4399, 5423, 4207, 5231, 6767, 5999,
    6383, 4255, 5535, 6623, 7647, 7135, 7231, 4287, 4799, 4863, 8219, 12315, 14363, 13339, 11291,
    15387, 12827, 13851, 11803, 8475, 13595, 11547, 15643, 9371, 11419, 12379, 11355, 9819, 16379,
    10599, 14055, 16411, 20507, 28699, 30747, 29723, 23579, 21019, 29211, 30235, 19995, 23835,
    19547, 49179, 36891, 47131]

/-- Level 16: a separating tree of the 352 states. -/
def sep16 : STree :=
  STree.node 1 (STree.node 3 (STree.node 6 (STree.node 7 (STree.node 14 (STree.node 12 (STree.node
    15 (STree.node 13 (STree.node 26 (STree.node 29 (STree.node 28 (STree.node 24 (STree.node 25
    (STree.node 27 (STree.node 31 (STree.node 30 (STree.node 56 (STree.node 62 (STree.node 49
    (STree.node 48 (STree.leaf 249) (STree.leaf 315)) (STree.leaf 161)) (STree.leaf 195))
    (STree.node 120 (STree.leaf 153) (STree.leaf 222))) (STree.leaf 298)) (STree.leaf 291))
    (STree.leaf 285)) (STree.leaf 259)) (STree.node 48 (STree.leaf 262) (STree.leaf 335)))
    (STree.node 60 (STree.leaf 247) (STree.leaf 307))) (STree.node 61 (STree.leaf 237) (STree.leaf
    306))) (STree.node 56 (STree.leaf 266) (STree.leaf 95))) (STree.node 28 (STree.node 25
    (STree.node 29 (STree.leaf 302) (STree.leaf 325)) (STree.leaf 164)) (STree.leaf 160)))
    (STree.node 13 (STree.node 27 (STree.node 25 (STree.node 24 (STree.node 31 (STree.node 55
    (STree.leaf 217) (STree.leaf 309)) (STree.leaf 330)) (STree.leaf 305)) (STree.leaf 246))
    (STree.leaf 185)) (STree.node 26 (STree.leaf 207) (STree.leaf 97)))) (STree.node 13 (STree.node
    28 (STree.node 30 (STree.node 24 (STree.leaf 271) (STree.node 54 (STree.leaf 127) (STree.leaf
    229))) (STree.leaf 55)) (STree.node 24 (STree.leaf 326) (STree.node 48 (STree.leaf 190)
    (STree.leaf 343)))) (STree.leaf 250))) (STree.node 12 (STree.node 13 (STree.node 15 (STree.node
    30 (STree.node 24 (STree.node 29 (STree.node 54 (STree.leaf 241) (STree.leaf 308)) (STree.leaf
    155)) (STree.leaf 194)) (STree.node 26 (STree.node 62 (STree.leaf 114) (STree.leaf 327))
    (STree.leaf 182))) (STree.leaf 253)) (STree.node 15 (STree.leaf 272) (STree.leaf 46)))
    (STree.node 13 (STree.node 15 (STree.node 28 (STree.node 24 (STree.leaf 203) (STree.leaf 283))
    (STree.leaf 111)) (STree.node 26 (STree.leaf 324) (STree.leaf 201))) (STree.leaf 68))))
    (STree.node 13 (STree.node 12 (STree.node 14 (STree.node 15 (STree.node 26 (STree.node 27
    (STree.leaf 252) (STree.leaf 320)) (STree.leaf 210)) (STree.node 30 (STree.node 31 (STree.leaf
    159) (STree.leaf 342)) (STree.leaf 238))) (STree.leaf 134)) (STree.node 15 (STree.leaf 290)
    (STree.node 28 (STree.node 29 (STree.node 25 (STree.leaf 99) (STree.leaf 170)) (STree.node 24
    (STree.leaf 87) (STree.leaf 149))) (STree.leaf 22)))) (STree.node 14 (STree.node 15 (STree.node
    31 (STree.node 24 (STree.leaf 218) (STree.leaf 76)) (STree.leaf 137)) (STree.node 29
    (STree.leaf 265) (STree.leaf 225))) (STree.node 12 (STree.node 24 (STree.node 28 (STree.leaf
    321) (STree.leaf 117)) (STree.node 30 (STree.leaf 199) (STree.leaf 14))) (STree.leaf 120)))))
    (STree.node 7 (STree.node 12 (STree.node 14 (STree.node 13 (STree.node 26 (STree.node 25
    (STree.node 48 (STree.leaf 261) (STree.leaf 144)) (STree.node 27 (STree.leaf 168) (STree.leaf
    236))) (STree.node 30 (STree.node 56 (STree.leaf 316) (STree.leaf 91)) (STree.node 25
    (STree.leaf 92) (STree.leaf 274)))) (STree.node 15 (STree.node 28 (STree.leaf 88) (STree.leaf
    150)) (STree.node 26 (STree.leaf 80) (STree.leaf 140)))) (STree.node 24 (STree.node 26
    (STree.node 52 (STree.leaf 147) (STree.leaf 245)) (STree.leaf 339)) (STree.node 28 (STree.leaf
    35) (STree.leaf 239)))) (STree.node 13 (STree.node 14 (STree.node 15 (STree.node 24 (STree.node
    27 (STree.leaf 216) (STree.leaf 282)) (STree.leaf 56)) (STree.leaf 94)) (STree.node 15
    (STree.node 26 (STree.node 24 (STree.leaf 267) (STree.leaf 113)) (STree.node 24 (STree.leaf
    173) (STree.node 29 (STree.leaf 351) (STree.leaf 30)))) (STree.leaf 286))) (STree.node 15
    (STree.node 27 (STree.node 24 (STree.leaf 317) (STree.leaf 19)) (STree.node 49 (STree.leaf 300)
    (STree.leaf 12))) (STree.node 29 (STree.leaf 219) (STree.leaf 135))))) (STree.node 12
    (STree.node 14 (STree.node 13 (STree.node 28 (STree.leaf 297) (STree.leaf 77)) (STree.node 24
    (STree.leaf 116) (STree.leaf 13))) (STree.node 15 (STree.node 26 (STree.leaf 133) (STree.leaf
    176)) (STree.node 30 (STree.leaf 130) (STree.node 28 (STree.leaf 166) (STree.leaf 165)))))
    (STree.node 13 (STree.node 14 (STree.node 15 (STree.node 25 (STree.leaf 332) (STree.leaf 86))
    (STree.node 24 (STree.leaf 60) (STree.leaf 148))) (STree.node 15 (STree.leaf 31) (STree.node 25
    (STree.node 26 (STree.leaf 115) (STree.leaf 346)) (STree.node 24 (STree.leaf 50) (STree.node 29
    (STree.node 31 (STree.leaf 255) (STree.leaf 204)) (STree.leaf 16)))))) (STree.node 15
    (STree.leaf 39) (STree.node 31 (STree.leaf 26) (STree.node 25 (STree.leaf 296) (STree.leaf
    0)))))))) (STree.node 6 (STree.node 7 (STree.node 13 (STree.node 12 (STree.node 15 (STree.node
    24 (STree.node 29 (STree.node 25 (STree.leaf 314) (STree.node 49 (STree.leaf 132) (STree.leaf
    319))) (STree.leaf 224)) (STree.node 26 (STree.node 25 (STree.leaf 174) (STree.leaf 270))
    (STree.leaf 197))) (STree.leaf 106)) (STree.node 14 (STree.node 30 (STree.node 25 (STree.node
    28 (STree.leaf 90) (STree.leaf 146)) (STree.leaf 52)) (STree.leaf 48)) (STree.node 15
    (STree.node 25 (STree.leaf 244) (STree.leaf 33)) (STree.leaf 11)))) (STree.node 12 (STree.node
    15 (STree.node 14 (STree.node 28 (STree.node 29 (STree.leaf 234) (STree.leaf 337)) (STree.node
    51 (STree.leaf 152) (STree.leaf 226))) (STree.node 26 (STree.leaf 124) (STree.leaf 128)))
    (STree.node 28 (STree.node 24 (STree.leaf 299) (STree.node 26 (STree.leaf 329) (STree.leaf
    154))) (STree.node 30 (STree.leaf 66) (STree.leaf 118)))) (STree.node 14 (STree.node 15
    (STree.leaf 212) (STree.leaf 143)) (STree.leaf 20)))) (STree.node 12 (STree.node 15 (STree.node
    13 (STree.node 14 (STree.node 30 (STree.node 26 (STree.leaf 221) (STree.leaf 257)) (STree.leaf
    108)) (STree.leaf 145)) (STree.node 14 (STree.node 30 (STree.leaf 260) (STree.leaf 179))
    (STree.node 28 (STree.leaf 192) (STree.leaf 10)))) (STree.node 14 (STree.node 13 (STree.leaf
    169) (STree.node 30 (STree.node 24 (STree.leaf 350) (STree.leaf 184)) (STree.leaf 269)))
    (STree.node 13 (STree.leaf 58) (STree.node 56 (STree.leaf 268) (STree.leaf 69))))) (STree.node
    14 (STree.node 13 (STree.node 24 (STree.leaf 85) (STree.leaf 180)) (STree.node 15 (STree.node
    24 (STree.leaf 323) (STree.leaf 129)) (STree.node 28 (STree.node 24 (STree.leaf 54) (STree.leaf
    36)) (STree.node 26 (STree.leaf 347) (STree.node 48 (STree.leaf 275) (STree.leaf 208))))))
    (STree.node 15 (STree.node 24 (STree.node 25 (STree.leaf 78) (STree.leaf 98)) (STree.leaf 38))
    (STree.node 24 (STree.node 30 (STree.leaf 103) (STree.node 28 (STree.leaf 243) (STree.leaf
    139))) (STree.node 28 (STree.leaf 277) (STree.leaf 25))))))) (STree.node 7 (STree.node 12
    (STree.node 14 (STree.node 13 (STree.leaf 41) (STree.node 15 (STree.node 26 (STree.leaf 102)
    (STree.leaf 70)) (STree.node 30 (STree.leaf 230) (STree.leaf 63)))) (STree.node 13 (STree.node
    30 (STree.leaf 293) (STree.leaf 333)) (STree.node 15 (STree.node 26 (STree.leaf 158)
    (STree.leaf 231)) (STree.leaf 123)))) (STree.node 13 (STree.node 14 (STree.leaf 27) (STree.node
    15 (STree.node 26 (STree.leaf 187) (STree.leaf 313)) (STree.leaf 49))) (STree.node 15
    (STree.node 24 (STree.leaf 72) (STree.node 28 (STree.leaf 142) (STree.node 27 (STree.node 31
    (STree.leaf 348) (STree.leaf 96)) (STree.leaf 242)))) (STree.node 29 (STree.leaf 303)
    (STree.leaf 5))))) (STree.node 12 (STree.node 14 (STree.node 13 (STree.node 30 (STree.leaf 318)
    (STree.leaf 121)) (STree.node 15 (STree.leaf 21) (STree.node 24 (STree.node 28 (STree.node 27
    (STree.leaf 206) (STree.leaf 264)) (STree.leaf 74)) (STree.leaf 8)))) (STree.node 15
    (STree.node 28 (STree.leaf 64) (STree.leaf 37)) (STree.node 28 (STree.node 26 (STree.leaf 105)
    (STree.node 24 (STree.leaf 338) (STree.leaf 263))) (STree.node 30 (STree.leaf 47) (STree.node
    24 (STree.leaf 200) (STree.leaf 84)))))) (STree.node 15 (STree.node 13 (STree.node 28
    (STree.leaf 193) (STree.leaf 254)) (STree.node 24 (STree.leaf 40) (STree.node 27 (STree.node 25
    (STree.leaf 301) (STree.leaf 178)) (STree.leaf 191)))) (STree.node 14 (STree.node 13
    (STree.leaf 138) (STree.node 24 (STree.node 26 (STree.node 29 (STree.leaf 198) (STree.leaf
    276)) (STree.leaf 136)) (STree.node 26 (STree.leaf 235) (STree.leaf 44)))) (STree.node 13
    (STree.node 25 (STree.leaf 196) (STree.leaf 189)) (STree.node 24 (STree.node 28 (STree.node 31
    (STree.leaf 45) (STree.node 26 (STree.leaf 295) (STree.leaf 172))) (STree.node 30 (STree.leaf
    23) (STree.node 52 (STree.leaf 62) (STree.leaf 162)))) (STree.node 29 (STree.node 25
    (STree.leaf 214) (STree.leaf 2)) (STree.node 28 (STree.node 48 (STree.leaf 82) (STree.leaf 29))
    (STree.node 26 (STree.leaf 156) (STree.node 59 (STree.leaf 18) (STree.node 48 (STree.leaf 227)
    (STree.leaf 1)))))))))))))) (STree.node 3 (STree.node 6 (STree.node 7 (STree.node 12
    (STree.node 14 (STree.node 15 (STree.node 30 (STree.node 24 (STree.leaf 292) (STree.leaf 336))
    (STree.leaf 151)) (STree.node 24 (STree.leaf 240) (STree.leaf 256))) (STree.leaf 81))
    (STree.node 14 (STree.node 13 (STree.node 24 (STree.leaf 223) (STree.node 29 (STree.leaf 341)
    (STree.leaf 67))) (STree.leaf 9)) (STree.node 15 (STree.leaf 288) (STree.node 30 (STree.leaf
    51) (STree.node 28 (STree.leaf 89) (STree.leaf 331)))))) (STree.node 12 (STree.node 14
    (STree.node 13 (STree.leaf 42) (STree.leaf 215)) (STree.leaf 83)) (STree.node 14 (STree.leaf
    183) (STree.leaf 17)))) (STree.node 7 (STree.node 14 (STree.node 12 (STree.node 13 (STree.node
    25 (STree.leaf 248) (STree.leaf 304)) (STree.leaf 53)) (STree.node 26 (STree.node 24
    (STree.leaf 287) (STree.leaf 119)) (STree.leaf 211))) (STree.node 13 (STree.node 15 (STree.node
    12 (STree.leaf 175) (STree.node 24 (STree.leaf 122) (STree.leaf 349))) (STree.node 24
    (STree.leaf 163) (STree.leaf 311))) (STree.node 27 (STree.leaf 101) (STree.leaf 258))))
    (STree.node 13 (STree.node 14 (STree.leaf 334) (STree.node 29 (STree.node 26 (STree.leaf 110)
    (STree.node 30 (STree.leaf 104) (STree.node 25 (STree.leaf 344) (STree.leaf 310)))) (STree.node
    25 (STree.node 30 (STree.leaf 112) (STree.node 31 (STree.leaf 7) (STree.leaf 202))) (STree.leaf
    24)))) (STree.node 15 (STree.node 30 (STree.leaf 209) (STree.leaf 32)) (STree.node 12
    (STree.leaf 107) (STree.node 29 (STree.leaf 251) (STree.leaf 188))))))) (STree.node 7
    (STree.node 6 (STree.node 12 (STree.node 24 (STree.leaf 289) (STree.leaf 322)) (STree.node 14
    (STree.leaf 186) (STree.leaf 157))) (STree.node 15 (STree.node 13 (STree.node 12 (STree.leaf
    328) (STree.node 24 (STree.leaf 6) (STree.leaf 279))) (STree.node 12 (STree.leaf 34)
    (STree.node 27 (STree.leaf 345) (STree.node 55 (STree.leaf 59) (STree.leaf 220))))) (STree.node
    14 (STree.leaf 109) (STree.node 13 (STree.leaf 126) (STree.node 12 (STree.leaf 131) (STree.node
    27 (STree.node 29 (STree.leaf 280) (STree.node 61 (STree.leaf 61) (STree.node 53 (STree.leaf
    65) (STree.leaf 15)))) (STree.leaf 167))))))) (STree.node 6 (STree.node 12 (STree.node 14
    (STree.leaf 281) (STree.node 28 (STree.leaf 100) (STree.leaf 71))) (STree.node 14 (STree.node
    30 (STree.leaf 340) (STree.leaf 205)) (STree.node 15 (STree.leaf 141) (STree.node 28
    (STree.leaf 273) (STree.leaf 232))))) (STree.node 14 (STree.node 12 (STree.node 24 (STree.leaf
    284) (STree.leaf 125)) (STree.node 13 (STree.leaf 43) (STree.node 15 (STree.leaf 4) (STree.node
    26 (STree.leaf 294) (STree.leaf 73))))) (STree.node 15 (STree.node 13 (STree.node 25
    (STree.leaf 278) (STree.leaf 93)) (STree.node 29 (STree.leaf 79) (STree.node 25 (STree.leaf
    312) (STree.leaf 75)))) (STree.node 12 (STree.node 30 (STree.leaf 57) (STree.leaf 181))
    (STree.node 29 (STree.node 27 (STree.leaf 28) (STree.leaf 213)) (STree.node 31 (STree.node 27
    (STree.leaf 177) (STree.leaf 233)) (STree.node 28 (STree.leaf 171) (STree.node 30 (STree.leaf
    228) (STree.leaf 3)))))))))))

/-- Level 16: the minimal count is 352, and the census holds. -/
theorem cert16 : minStates (encLang 16) = 352 ∧
    ∀ c < 2 ^ 16, HasDipLevel 16 c → classThreshold 16 c ≤ c + 2 ^ 16 :=
  certify machine16 ⟨249, by norm_num⟩ ⟨1, by norm_num⟩ ⟨3, by norm_num⟩ access16 sep16
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel)

/-- Level 18: the minimal complete DFA (645 states) as packed transition
and acceptance data; its tail states are `432` (dead), `1` and `3`. -/
def tbl18 : ℕ :=
  0x6c0016c00100db06c2846c284a0db06c282a09b09f40100e806c27e9fc01a040100e7da05b06c2806c280a040100e809fc019f9b06c27d9f8016c27f9f40100e7f00e7e9fdb09f8019f5b09f00100e739d26c6c2679b67300e796c27600e739a0016c2709f0016c2759da7b9c4019dc0199db06c26f9e0019da7b00e7b9e00100e779c1b09f2769ae7a9a8016c27a00e6e9ea7900e6e9de759c8019a8019ea7900e7b9de759b5b099e779e9b000e799e2699aa6f6c2699dc019be6e9c4019d9b000e6c6c2759bdb09c8019d26c9d1b09ac019a0019c26a9ac019b67300e6b9ca6d9c6709be6e6c26d00e6c9a66b00e6a9a5b09a2676c25b98e2d6c26398db06c240931b095db093a4d8ae319926598a6188e4c6c2428d9b06c25d8ba2d975b0976338fa5b95a54959b09824599a4198a576c25798245981b09565492a388964e8f23a6c2388f23a8e22a6c232992658ae636c250992508be5188e5c98e2d98a6193a6093e528a22f8c9b08ca4e97e4f8be42902436c23c8d2338aa5e8a637901b096a359225d88e5c8fa59912438fa5b922478ee3a8f65895a5496a2c906538fa598f6586c25695e3e93e569565492a499065391a4593e529463d6c24c9424f93a4d9324192e2a92a49902439224791a459124390a3d909b0906408fe3e8f63c8ee3a8e6266c2358e1b08a6378d62b8da268d5b08d23389a328ae318c22f8ba2d8b22b8aa288a6246c22889e2389a25892236c1b07bdcd79e027bdb081a226c203839e580e02839e578dea841cc70c018860c881b07ce1f7f1d385e1b7edd200dd581c0176a1e875da829b082a098361c790017c80100e1b869f500dfb6ee19801f5860017180175001861c98300185e167c5f877c016f9ee855b66d9ba7a5ed806156f9ee6c215851bf7da0972608788017ec016e5fc00df26cdfe00e13849fe6d1b16c2126fe12845b9841cc83dc476dca79c0176e0e835d973801780018320b7de0a72c017da097180100db2821c581e06819e073c0100e0500db36d5b200dec811c380e0278201805b7801b07fdf37f9fd7f1fb7e9f900df8744017c9f77d8017d5f47cdf26e1f100dd400dcc7c1cf00ded715de78c0171dd87980171def00db900dee7a5ed00db77a9ec7adea73de900de800dba6fdb379c01799e57900178c01789e100de077ddb00dde769dd771db751da00dd900dd800dd7741d600dd5749d474dd2745d073c01739cd00dcc72dc700dca725c6721c7719c500dc400dc3709be705b0705b5701bf6f9bd6c8016f1bb6d9ba6e4016e0016ddb66d5b46cc016c9b16c1ad6adaa6bdae6b5ac6adaa58da96a1a7699a5689a46416b6240168da1555a2685a067d9e4c99d4919c66d9a665344d19800d97658015619565193649916400100d8f6398d6312862d8a00d6d6252445d6100d7b62187511866158161183609816017f5f9205f4015f17b5e9795d1784413d45977449765d5744797350c01578015c96c5c5704d96f5b96d00d6c5ad6a5a56800d4659d3459801595645040158d6200d615815f5795d5715b5295a4f001565575615055d565555454d52544015414f5394d5314b52801478015254851d464814500d4450d42505404fd3e00d3d4f13b4e9394e0014dc014d9354d1334c9314c12f00d1f00d2e4b52c4ad2a4a52849c014992549123489214811f00d1e4751c46d1346919461174591500d1444d124451043d0e4350c42d0a4250831107419054110340901400ff3f8fd360fc368fb3e8f93e0f73d8c13d4f43ccf23c4f03bcee3b4ec3acb53a8e9360d73a0e7398e5390e3388e1380df378dd370db368d9360d7358d5350d3330d2344bd340cf338cd330cb328c9320c7318c5310c3308c1300bf2f8bd2f0bb2e8b92e0b72d8b52d0b32c8b12c0af2b8ad2b0ab2a8a92a0a7298a5290a3288a12809f2789d2709b26899260972589525093248912408f2388d00c8c22c8a00c8922087218851b40121083208812007f1f8011f47c00c7b1e87900c781dc7600c751d0731c8711c06f1b8011b46c1ac6a00c691a00119c66194011906300c621846017c5e1745c16c5a1645815c561545414c521445013c4e1344c12c4a1244811c461144410c42104400fc3e0f43c0ec3a0e4380dc360d4340cc320c4010c02f0b82d00c2c0ac010a8290a00100c270980100c2509023088210801f0781d0700106c1a064010600105c160541404c120441003c0e0340c00c0b028010240801c010180500c010100100c0100801

/-- Level 18: acceptance bits. -/
def acc18 : ℕ :=
  0xa1116015484200d508a5142820503a090844100dc80024801110081400245532160064280502a168815c428c00142280504620454551100005155515045004010648169302a0a8a8a2a280c05110282d8

/-- Level 18: the table machine. -/
def machine18 : CompleteDFA 645 :=
  tableDFA 645 10 (by norm_num) tbl18 acc18

/-- Level 18: access words (codes) of the 645 states, in state order. -/
def access18 : List ℕ :=
  [1, 2, 3, 6, 7, 11, 15, 27, 23, 31, 59, 39, 47, 63, 91, 123, 71, 103, 79, 111, 95, 127, 155, 219,
    251, 199, 167, 231, 207, 175, 239, 159, 223, 191, 255, 283, 411, 347, 507, 327, 423, 359, 487,
    463, 303, 367, 495, 287, 415, 479, 319, 447, 383, 511, 539, 795, 667, 923, 603, 859, 763, 1019,
    583, 839, 679, 935, 615, 871, 743, 999, 719, 975, 559, 815, 623, 879, 751, 1007, 543, 799, 671,
    927, 735, 991, 575, 831, 703, 959, 639, 895, 767, 1023, 1051, 1563, 1307, 1819, 1179, 1691,
    1435, 1115, 1627, 1883, 1275, 1787, 2043, 1095, 1351, 1863, 1191, 1703, 1959, 1127, 1639, 1383,
    1895, 1255, 1767, 1511, 1231, 1743, 1487, 1071, 1583, 1327, 1135, 1647, 1903, 1263, 1775, 1519,
    2031, 1055, 1567, 1183, 1695, 1439, 1951, 1247, 1503, 2015, 1087, 1343, 1855, 1215, 1727, 1471,
    1983, 1151, 1663, 1407, 1919, 1279, 1791, 1535, 2047, 2075, 3099, 2587, 3611, 2331, 3355, 2843,
    3867, 2203, 3227, 2715, 3739, 2459, 3483, 2139, 3163, 2651, 3675, 2907, 3931, 2299, 3323, 2811,
    3835, 3067, 4091, 2119, 3143, 2375, 3399, 2887, 3911, 2215, 3239, 2727, 3751, 2983, 4007, 2151,
    3175, 2663, 3687, 2407, 3431, 2919, 3943, 2279, 3303, 2791, 3815, 2535, 3559, 2255, 3279, 3791,
    2511, 2095, 3119, 2607, 3631, 2351, 3375, 2159, 3183, 2671, 3695, 2927, 3951, 2287, 3311, 2799,
    3823, 2543, 3567, 3055, 4079, 2079, 3103, 2207, 3231, 3743, 2463, 3487, 2975, 3999, 2271, 3295,
    2527, 3551, 3039, 4063, 3135, 2367, 3391, 2879, 3903, 2239, 2751, 2495, 3519, 3007, 4031, 2175,
    3199, 2687, 3711, 2431, 3455, 2943, 2303, 3327, 2815, 3839, 2559, 3583, 3071, 4095, 4123, 6171,
    5147, 7195, 4635, 5659, 7707, 4379, 6427, 5403, 7451, 6939, 5915, 7963, 4251, 5275, 7323, 4763,
    6811, 5787, 7835, 4507, 6555, 7579, 4187, 6235, 5211, 7259, 4699, 6747, 5723, 5979, 8027, 4347,
    6395, 5371, 7419, 4859, 6907, 7931, 7163, 6139, 8187, 4167, 6215, 5191, 4423, 6471, 5447, 7495,
    4935, 6983, 5959, 4263, 5287, 7335, 4775, 6823, 7079, 6055, 8103, 4199, 6247, 5223, 7271, 6759,
    5735, 7783, 4455, 6503, 5479, 7527, 7015, 8039, 5351, 4839, 6887, 5863, 7911, 4583, 6631, 5607,
    4303, 6351, 5839, 7887, 6607, 6191, 4655, 6703, 5679, 7727, 4399, 5423, 7471, 4207, 5231, 7279,
    6767, 5999, 4335, 6383, 5359, 4847, 4591, 5615, 7663, 5103, 7151, 8175, 6175, 5151, 7199, 4255,
    6303, 5279, 7327, 7839, 4511, 5535, 7583, 6367, 4575, 6623, 7647, 5087, 7135, 6111, 7231, 4415,
    6463, 5439, 7487, 4927, 7999, 4287, 4799, 6591, 5567, 7615, 5055, 6079, 4223, 6271, 5247, 7295,
    4735, 7807, 4991, 4351, 6399, 5375, 7423, 4863, 5887, 7935, 4607, 6655, 5631, 7679, 8191, 8219,
    12315, 14363, 9243, 13339, 11291, 15387, 12827, 13851, 11803, 8475, 12571, 9499, 13595, 11547,
    15643, 15131, 16155, 8347, 9371, 11419, 15515, 8859, 12955, 15003, 9883, 16027, 8603, 10651,
    14747, 15771, 8283, 12379, 10331, 14427, 9307, 11355, 8795, 10843, 9819, 10075, 12123, 8443,
    12539, 10491, 9467, 15611, 8955, 11003, 15099, 16123, 15355, 10235, 14331, 16379, 9287, 8519,
    10567, 14663, 9543, 9031, 11079, 8359, 14247, 10343, 9319, 13415, 11367, 15463, 14951, 9831,
    8551, 10599, 14695, 9575, 13671, 11623, 15719, 15207, 16231, 13543, 10983, 15079, 14055, 9703,
    14543, 14031, 16079, 8751, 9775, 11823, 15919, 15663, 8303, 14959, 14191, 12527, 10479, 9711,
    12447, 10399, 10719, 14815, 13279, 10559, 15679, 9023, 8895, 15807, 9151, 8831, 15999, 13183,
    8703, 16411, 24603, 20507, 28699, 30747, 17435, 29723, 27675, 23579, 31771, 21019, 29211,
    22043, 30235, 19995, 16667, 20763, 28955, 25883, 29979, 23835, 31515, 24731, 17563, 25755,
    19611, 27803, 23707, 31899, 17051, 25243, 29339, 18075, 26267, 24219, 32411, 16795, 24987,
    22939, 31131, 32155, 24667, 20571, 28763, 18523, 26715, 25691, 19547, 19035, 18267, 26459,
    20315, 24827, 18683, 17659, 25339, 18427, 17479, 16711, 17223, 25703, 18023, 16743, 24935,
    26983, 30055, 23399, 32303, 32795, 49179, 57371, 36891, 45083, 47131, 33819, 46107, 62491,
    44059, 60443, 56347, 37403, 49435, 46363, 64283, 58523, 56475, 48283, 49819, 42651, 51291,
    98331, 114715, 122907, 89115, 102939, 229403, 253979, 154651]

/-- Level 18: a separating tree of the 645 states. -/
def sep18 : STree :=
  STree.node 1 (STree.node 3 (STree.node 6 (STree.node 7 (STree.node 14 (STree.node 12 (STree.node
    13 (STree.node 15 (STree.node 27 (STree.node 29 (STree.node 28 (STree.node 31 (STree.node 26
    (STree.node 24 (STree.node 25 (STree.node 30 (STree.node 57 (STree.node 48 (STree.node 59
    (STree.node 58 (STree.node 56 (STree.node 51 (STree.node 54 (STree.node 62 (STree.node 53
    (STree.node 52 (STree.node 63 (STree.node 49 (STree.node 50 (STree.node 61 (STree.node 60
    (STree.node 114 (STree.node 106 (STree.node 121 (STree.node 125 (STree.node 96 (STree.leaf 432)
    (STree.leaf 546)) (STree.leaf 410)) (STree.leaf 419)) (STree.leaf 374)) (STree.leaf 271))
    (STree.leaf 544)) (STree.leaf 543)) (STree.leaf 542)) (STree.leaf 541)) (STree.leaf 540))
    (STree.leaf 532)) (STree.leaf 530)) (STree.leaf 522)) (STree.leaf 509)) (STree.leaf 491))
    (STree.leaf 476)) (STree.leaf 450)) (STree.leaf 445)) (STree.node 96 (STree.leaf 467)
    (STree.leaf 603))) (STree.node 121 (STree.leaf 429) (STree.leaf 526))) (STree.leaf 611))
    (STree.leaf 576)) (STree.node 56 (STree.leaf 436) (STree.node 48 (STree.leaf 588) (STree.leaf
    629)))) (STree.node 58 (STree.leaf 534) (STree.node 55 (STree.leaf 605) (STree.leaf 289))))
    (STree.node 25 (STree.node 63 (STree.leaf 284) (STree.leaf 599)) (STree.leaf 362))) (STree.node
    60 (STree.node 108 (STree.leaf 427) (STree.leaf 495)) (STree.node 57 (STree.leaf 598)
    (STree.leaf 270)))) (STree.node 26 (STree.node 24 (STree.node 48 (STree.node 53 (STree.leaf
    565) (STree.leaf 254)) (STree.leaf 425)) (STree.leaf 514)) (STree.leaf 383))) (STree.node 26
    (STree.node 30 (STree.node 56 (STree.node 59 (STree.leaf 456) (STree.leaf 592)) (STree.leaf
    325)) (STree.node 56 (STree.leaf 200) (STree.leaf 357))) (STree.leaf 95))) (STree.node 31
    (STree.node 27 (STree.node 24 (STree.node 29 (STree.node 55 (STree.node 97 (STree.leaf 449)
    (STree.leaf 224)) (STree.node 52 (STree.leaf 548) (STree.leaf 395))) (STree.leaf 418))
    (STree.leaf 416)) (STree.leaf 412)) (STree.node 27 (STree.node 28 (STree.node 51 (STree.leaf
    615) (STree.leaf 343)) (STree.leaf 453)) (STree.leaf 187)))) (STree.node 15 (STree.node 24
    (STree.node 28 (STree.node 29 (STree.node 62 (STree.node 53 (STree.node 101 (STree.leaf 345)
    (STree.leaf 520)) (STree.leaf 578)) (STree.leaf 162)) (STree.node 25 (STree.node 26 (STree.node
    57 (STree.node 49 (STree.leaf 624) (STree.leaf 373)) (STree.node 50 (STree.leaf 367)
    (STree.leaf 455))) (STree.leaf 497)) (STree.leaf 165))) (STree.leaf 161)) (STree.node 28
    (STree.node 50 (STree.leaf 233) (STree.leaf 401)) (STree.leaf 521))) (STree.node 25 (STree.leaf
    214) (STree.leaf 266)))) (STree.node 13 (STree.node 15 (STree.node 28 (STree.node 24
    (STree.node 62 (STree.leaf 552) (STree.leaf 375)) (STree.node 30 (STree.node 31 (STree.node 26
    (STree.leaf 297) (STree.leaf 505)) (STree.node 112 (STree.leaf 127) (STree.leaf 242)))
    (STree.leaf 55))) (STree.node 24 (STree.node 25 (STree.node 56 (STree.node 48 (STree.leaf 634)
    (STree.leaf 385)) (STree.node 60 (STree.leaf 305) (STree.leaf 464))) (STree.leaf 501))
    (STree.node 26 (STree.node 30 (STree.leaf 640) (STree.leaf 194)) (STree.leaf 570))))
    (STree.leaf 503)) (STree.node 24 (STree.leaf 272) (STree.leaf 415)))) (STree.node 12
    (STree.node 15 (STree.node 13 (STree.node 30 (STree.node 29 (STree.node 25 (STree.node 26
    (STree.node 58 (STree.node 54 (STree.leaf 515) (STree.leaf 572)) (STree.leaf 268)) (STree.leaf
    411)) (STree.leaf 336)) (STree.leaf 156)) (STree.node 24 (STree.node 27 (STree.node 56
    (STree.node 58 (STree.node 50 (STree.node 54 (STree.leaf 260) (STree.leaf 623)) (STree.leaf
    376)) (STree.node 62 (STree.leaf 426) (STree.leaf 461))) (STree.leaf 114)) (STree.leaf 457))
    (STree.leaf 198))) (STree.leaf 298)) (STree.node 13 (STree.node 24 (STree.leaf 304) (STree.leaf
    390)) (STree.node 26 (STree.leaf 275) (STree.leaf 46)))) (STree.node 13 (STree.node 15
    (STree.node 30 (STree.node 24 (STree.leaf 481) (STree.leaf 581)) (STree.leaf 111)) (STree.node
    27 (STree.leaf 477) (STree.leaf 539))) (STree.node 15 (STree.node 28 (STree.leaf 183)
    (STree.leaf 346)) (STree.node 26 (STree.leaf 68) (STree.leaf 207)))))) (STree.node 13
    (STree.node 15 (STree.node 14 (STree.node 12 (STree.node 27 (STree.node 25 (STree.node 29
    (STree.node 48 (STree.node 51 (STree.leaf 500) (STree.leaf 568)) (STree.leaf 274)) (STree.leaf
    428)) (STree.leaf 281)) (STree.node 24 (STree.node 48 (STree.leaf 617) (STree.leaf 535))
    (STree.leaf 438))) (STree.leaf 351)) (STree.node 12 (STree.node 26 (STree.leaf 391) (STree.node
    29 (STree.leaf 499) (STree.leaf 135))) (STree.leaf 322))) (STree.node 12 (STree.node 14
    (STree.node 28 (STree.node 30 (STree.node 29 (STree.node 25 (STree.node 27 (STree.leaf 417)
    (STree.leaf 637)) (STree.leaf 510)) (STree.node 31 (STree.leaf 485) (STree.leaf 579)))
    (STree.leaf 255)) (STree.node 25 (STree.leaf 199) (STree.leaf 573))) (STree.leaf 160))
    (STree.node 14 (STree.node 24 (STree.node 28 (STree.leaf 99) (STree.leaf 22)) (STree.node 28
    (STree.node 56 (STree.leaf 87) (STree.leaf 150)) (STree.leaf 342))) (STree.leaf 442))))
    (STree.node 14 (STree.node 15 (STree.node 12 (STree.node 24 (STree.node 28 (STree.leaf 474)
    (STree.leaf 227)) (STree.node 31 (STree.leaf 76) (STree.leaf 138))) (STree.leaf 347))
    (STree.node 24 (STree.node 28 (STree.leaf 288) (STree.leaf 236)) (STree.node 30 (STree.leaf
    590) (STree.leaf 338)))) (STree.node 12 (STree.node 24 (STree.node 28 (STree.node 29
    (STree.leaf 378) (STree.node 26 (STree.leaf 468) (STree.leaf 517))) (STree.leaf 117))
    (STree.node 30 (STree.leaf 205) (STree.leaf 14))) (STree.leaf 120))))) (STree.node 7
    (STree.node 12 (STree.node 14 (STree.node 13 (STree.node 15 (STree.node 26 (STree.node 25
    (STree.node 24 (STree.node 31 (STree.node 50 (STree.node 98 (STree.leaf 386) (STree.leaf 512))
    (STree.leaf 608)) (STree.leaf 283)) (STree.leaf 285)) (STree.leaf 169)) (STree.node 30
    (STree.node 31 (STree.leaf 621) (STree.leaf 433)) (STree.node 25 (STree.node 29 (STree.leaf
    319) (STree.leaf 92)) (STree.leaf 300)))) (STree.leaf 513)) (STree.node 15 (STree.node 24
    (STree.node 25 (STree.leaf 388) (STree.leaf 443)) (STree.leaf 88)) (STree.node 26 (STree.leaf
    80) (STree.leaf 141)))) (STree.node 24 (STree.node 28 (STree.node 26 (STree.leaf 148)
    (STree.leaf 638)) (STree.node 30 (STree.leaf 475) (STree.leaf 577))) (STree.node 25 (STree.node
    26 (STree.leaf 447) (STree.leaf 559)) (STree.node 28 (STree.leaf 35) (STree.leaf 257)))))
    (STree.node 13 (STree.node 14 (STree.node 15 (STree.node 28 (STree.node 26 (STree.leaf 145)
    (STree.leaf 466)) (STree.node 26 (STree.leaf 263) (STree.node 56 (STree.leaf 223) (STree.leaf
    394)))) (STree.leaf 94)) (STree.node 15 (STree.node 26 (STree.node 24 (STree.node 28
    (STree.leaf 209) (STree.leaf 290)) (STree.leaf 113)) (STree.node 29 (STree.leaf 644)
    (STree.leaf 30))) (STree.node 24 (STree.leaf 550) (STree.node 28 (STree.leaf 335) (STree.leaf
    620))))) (STree.node 15 (STree.node 14 (STree.leaf 557) (STree.node 24 (STree.node 28
    (STree.leaf 315) (STree.node 25 (STree.node 56 (STree.leaf 471) (STree.leaf 507)) (STree.leaf
    434))) (STree.node 27 (STree.node 25 (STree.leaf 622) (STree.leaf 19)) (STree.leaf 12))))
    (STree.node 56 (STree.leaf 229) (STree.leaf 136))))) (STree.node 12 (STree.node 14 (STree.node
    13 (STree.node 15 (STree.leaf 252) (STree.node 28 (STree.leaf 363) (STree.leaf 77)))
    (STree.node 24 (STree.node 28 (STree.leaf 318) (STree.leaf 116)) (STree.leaf 13))) (STree.node
    15 (STree.node 13 (STree.node 26 (STree.leaf 134) (STree.node 24 (STree.leaf 596) (STree.leaf
    248))) (STree.leaf 151)) (STree.node 13 (STree.node 30 (STree.node 28 (STree.leaf 380)
    (STree.leaf 131)) (STree.node 25 (STree.node 28 (STree.leaf 249) (STree.leaf 193)) (STree.leaf
    239))) (STree.leaf 439)))) (STree.node 15 (STree.node 14 (STree.node 31 (STree.node 30
    (STree.leaf 488) (STree.leaf 355)) (STree.node 24 (STree.leaf 320) (STree.node 54 (STree.leaf
    56) (STree.leaf 493)))) (STree.node 13 (STree.node 28 (STree.leaf 387) (STree.node 24
    (STree.leaf 31) (STree.leaf 633))) (STree.node 25 (STree.node 30 (STree.leaf 469) (STree.leaf
    39)) (STree.leaf 364)))) (STree.node 13 (STree.node 14 (STree.leaf 478) (STree.node 29
    (STree.node 24 (STree.leaf 50) (STree.node 26 (STree.leaf 115) (STree.node 31 (STree.node 49
    (STree.leaf 277) (STree.leaf 421)) (STree.node 49 (STree.leaf 589) (STree.leaf 210)))))
    (STree.node 30 (STree.node 58 (STree.leaf 86) (STree.leaf 149)) (STree.node 25 (STree.leaf 600)
    (STree.leaf 16))))) (STree.node 14 (STree.leaf 60) (STree.node 25 (STree.node 29 (STree.node 27
    (STree.leaf 354) (STree.leaf 561)) (STree.leaf 399)) (STree.node 31 (STree.leaf 26) (STree.leaf
    0))))))))) (STree.node 6 (STree.node 7 (STree.node 13 (STree.node 12 (STree.node 15 (STree.node
    14 (STree.node 24 (STree.node 26 (STree.node 25 (STree.node 27 (STree.node 49 (STree.leaf 533)
    (STree.leaf 562)) (STree.leaf 408)) (STree.node 30 (STree.leaf 630) (STree.leaf 437)))
    (STree.leaf 133)) (STree.node 29 (STree.leaf 175) (STree.node 25 (STree.leaf 225) (STree.leaf
    296)))) (STree.node 24 (STree.leaf 518) (STree.leaf 203))) (STree.node 28 (STree.node 31
    (STree.leaf 235) (STree.node 24 (STree.leaf 489) (STree.leaf 404))) (STree.leaf 106)))
    (STree.node 14 (STree.node 30 (STree.node 28 (STree.leaf 52) (STree.leaf 147)) (STree.node 24
    (STree.leaf 48) (STree.node 48 (STree.leaf 446) (STree.leaf 563)))) (STree.node 15 (STree.leaf
    33) (STree.leaf 11)))) (STree.node 12 (STree.node 15 (STree.node 14 (STree.node 26 (STree.node
    30 (STree.node 29 (STree.leaf 523) (STree.leaf 639)) (STree.leaf 547)) (STree.leaf 247))
    (STree.leaf 129)) (STree.node 14 (STree.node 24 (STree.node 26 (STree.node 25 (STree.leaf 490)
    (STree.leaf 430)) (STree.node 27 (STree.node 31 (STree.leaf 554) (STree.leaf 97)) (STree.leaf
    360))) (STree.node 26 (STree.node 28 (STree.leaf 452) (STree.node 48 (STree.leaf 66)
    (STree.leaf 470))) (STree.node 28 (STree.leaf 155) (STree.leaf 118)))) (STree.leaf 237)))
    (STree.node 14 (STree.node 15 (STree.leaf 308) (STree.leaf 531)) (STree.leaf 20)))) (STree.node
    12 (STree.node 15 (STree.node 14 (STree.node 13 (STree.node 26 (STree.node 30 (STree.node 25
    (STree.leaf 232) (STree.leaf 508)) (STree.leaf 259)) (STree.node 27 (STree.leaf 217)
    (STree.node 25 (STree.leaf 292) (STree.leaf 334)))) (STree.node 28 (STree.leaf 108) (STree.node
    29 (STree.leaf 153) (STree.leaf 397)))) (STree.node 28 (STree.node 26 (STree.node 30
    (STree.leaf 574) (STree.leaf 146)) (STree.node 48 (STree.leaf 231) (STree.leaf 196)))
    (STree.leaf 10))) (STree.node 14 (STree.node 13 (STree.node 24 (STree.leaf 170) (STree.leaf
    202)) (STree.node 28 (STree.node 24 (STree.leaf 642) (STree.leaf 635)) (STree.leaf 405)))
    (STree.node 13 (STree.leaf 313) (STree.node 28 (STree.node 24 (STree.node 25 (STree.leaf 458)
    (STree.leaf 631)) (STree.leaf 58)) (STree.node 26 (STree.node 24 (STree.leaf 344) (STree.leaf
    185)) (STree.node 56 (STree.node 52 (STree.leaf 333) (STree.leaf 353)) (STree.leaf 69)))))))
    (STree.node 14 (STree.node 15 (STree.node 24 (STree.node 25 (STree.leaf 282) (STree.node 48
    (STree.leaf 524) (STree.leaf 441))) (STree.node 26 (STree.leaf 451) (STree.leaf 130)))
    (STree.node 13 (STree.node 26 (STree.node 25 (STree.leaf 555) (STree.leaf 171)) (STree.node 24
    (STree.leaf 85) (STree.leaf 181))) (STree.node 26 (STree.node 24 (STree.node 28 (STree.leaf 54)
    (STree.leaf 618)) (STree.leaf 567)) (STree.node 24 (STree.leaf 279) (STree.node 50 (STree.node
    48 (STree.leaf 403) (STree.leaf 585)) (STree.leaf 358)))))) (STree.node 15 (STree.node 13
    (STree.leaf 90) (STree.node 26 (STree.leaf 264) (STree.leaf 219))) (STree.node 28 (STree.node
    30 (STree.node 24 (STree.leaf 144) (STree.node 62 (STree.leaf 317) (STree.leaf 36)))
    (STree.node 24 (STree.leaf 262) (STree.node 26 (STree.leaf 307) (STree.leaf 38)))) (STree.node
    24 (STree.node 25 (STree.leaf 78) (STree.node 26 (STree.node 30 (STree.leaf 473) (STree.leaf
    140)) (STree.leaf 321))) (STree.node 26 (STree.leaf 609) (STree.node 50 (STree.node 60
    (STree.leaf 414) (STree.leaf 25)) (STree.leaf 215))))))))) (STree.node 7 (STree.node 12
    (STree.node 14 (STree.node 13 (STree.node 24 (STree.leaf 41) (STree.leaf 253)) (STree.node 15
    (STree.node 26 (STree.node 25 (STree.leaf 128) (STree.leaf 591)) (STree.leaf 70)) (STree.node
    30 (STree.node 24 (STree.node 25 (STree.leaf 102) (STree.leaf 243)) (STree.leaf 211))
    (STree.leaf 63)))) (STree.node 13 (STree.node 30 (STree.node 25 (STree.leaf 349) (STree.leaf
    420)) (STree.node 29 (STree.leaf 492) (STree.leaf 472))) (STree.node 30 (STree.node 24
    (STree.leaf 244) (STree.leaf 372)) (STree.node 28 (STree.leaf 159) (STree.leaf 504)))))
    (STree.node 13 (STree.node 14 (STree.node 24 (STree.leaf 27) (STree.leaf 371)) (STree.node 15
    (STree.node 24 (STree.node 30 (STree.leaf 265) (STree.leaf 331)) (STree.node 26 (STree.leaf
    189) (STree.leaf 627))) (STree.node 26 (STree.leaf 460) (STree.leaf 49)))) (STree.node 15
    (STree.node 28 (STree.leaf 72) (STree.node 27 (STree.node 48 (STree.leaf 96) (STree.leaf 604))
    (STree.leaf 606))) (STree.node 31 (STree.node 25 (STree.leaf 480) (STree.leaf 601)) (STree.node
    29 (STree.leaf 368) (STree.leaf 5)))))) (STree.node 12 (STree.node 14 (STree.node 13
    (STree.node 15 (STree.leaf 423) (STree.node 28 (STree.node 30 (STree.leaf 435) (STree.leaf
    463)) (STree.leaf 356))) (STree.node 30 (STree.node 28 (STree.node 24 (STree.leaf 619)
    (STree.leaf 494)) (STree.leaf 21)) (STree.node 24 (STree.node 27 (STree.leaf 213) (STree.leaf
    287)) (STree.node 28 (STree.leaf 377) (STree.leaf 8))))) (STree.node 15 (STree.node 26
    (STree.node 29 (STree.leaf 124) (STree.leaf 240)) (STree.leaf 64)) (STree.node 13 (STree.leaf
    454) (STree.node 24 (STree.node 31 (STree.leaf 37) (STree.node 28 (STree.leaf 595) (STree.node
    56 (STree.node 50 (STree.leaf 291) (STree.leaf 593)) (STree.leaf 206)))) (STree.node 28
    (STree.node 26 (STree.leaf 105) (STree.node 30 (STree.node 48 (STree.leaf 324) (STree.leaf
    286)) (STree.leaf 549))) (STree.node 31 (STree.node 48 (STree.leaf 47) (STree.leaf 123))
    (STree.node 60 (STree.leaf 303) (STree.leaf 84)))))))) (STree.node 15 (STree.node 13
    (STree.node 27 (STree.node 25 (STree.leaf 177) (STree.leaf 537)) (STree.node 28 (STree.leaf
    197) (STree.node 25 (STree.leaf 328) (STree.leaf 276)))) (STree.node 24 (STree.leaf 40)
    (STree.node 26 (STree.leaf 98) (STree.node 29 (STree.leaf 143) (STree.node 31 (STree.node 25
    (STree.leaf 365) (STree.node 27 (STree.leaf 594) (STree.leaf 261))) (STree.node 27 (STree.leaf
    407) (STree.leaf 195))))))) (STree.node 14 (STree.node 13 (STree.leaf 139) (STree.node 24
    (STree.node 28 (STree.node 30 (STree.leaf 498) (STree.leaf 121)) (STree.node 29 (STree.leaf
    204) (STree.node 26 (STree.leaf 302) (STree.leaf 340)))) (STree.node 26 (STree.node 30
    (STree.node 29 (STree.leaf 192) (STree.leaf 613)) (STree.leaf 293)) (STree.node 30 (STree.leaf
    44) (STree.leaf 309))))) (STree.node 13 (STree.node 28 (STree.leaf 167) (STree.node 25
    (STree.node 29 (STree.leaf 583) (STree.node 49 (STree.leaf 326) (STree.leaf 201))) (STree.node
    49 (STree.leaf 413) (STree.leaf 191)))) (STree.node 24 (STree.node 28 (STree.node 26
    (STree.leaf 352) (STree.node 60 (STree.leaf 556) (STree.leaf 173))) (STree.node 30 (STree.node
    25 (STree.leaf 74) (STree.leaf 137)) (STree.node 48 (STree.leaf 23) (STree.node 52 (STree.leaf
    62) (STree.node 96 (STree.leaf 186) (STree.leaf 163)))))) (STree.node 31 (STree.node 29
    (STree.leaf 2) (STree.node 48 (STree.leaf 45) (STree.leaf 179))) (STree.node 30 (STree.node 26
    (STree.node 56 (STree.leaf 103) (STree.leaf 157)) (STree.leaf 251)) (STree.node 28 (STree.node
    48 (STree.leaf 379) (STree.leaf 29)) (STree.node 59 (STree.leaf 18) (STree.node 48 (STree.leaf
    82) (STree.node 49 (STree.leaf 221) (STree.node 56 (STree.leaf 238) (STree.leaf
    1)))))))))))))))) (STree.node 3 (STree.node 6 (STree.node 7 (STree.node 12 (STree.node 14
    (STree.node 15 (STree.node 13 (STree.node 28 (STree.node 29 (STree.node 26 (STree.node 24
    (STree.node 48 (STree.leaf 154) (STree.leaf 566)) (STree.leaf 628)) (STree.leaf 409))
    (STree.node 24 (STree.leaf 348) (STree.leaf 516))) (STree.node 124 (STree.leaf 267) (STree.leaf
    431))) (STree.leaf 525)) (STree.node 24 (STree.leaf 258) (STree.leaf 306))) (STree.node 13
    (STree.node 15 (STree.node 62 (STree.leaf 424) (STree.leaf 496)) (STree.leaf 278)) (STree.leaf
    81))) (STree.node 14 (STree.node 13 (STree.node 26 (STree.node 29 (STree.leaf 641) (STree.leaf
    67)) (STree.node 28 (STree.leaf 545) (STree.leaf 553))) (STree.leaf 9)) (STree.node 15
    (STree.node 13 (STree.node 24 (STree.leaf 527) (STree.node 28 (STree.leaf 329) (STree.leaf
    586))) (STree.leaf 234)) (STree.node 25 (STree.node 27 (STree.leaf 482) (STree.leaf 465))
    (STree.node 116 (STree.leaf 51) (STree.leaf 89)))))) (STree.node 12 (STree.node 14 (STree.node
    24 (STree.node 31 (STree.leaf 528) (STree.leaf 584)) (STree.leaf 42)) (STree.leaf 83))
    (STree.node 13 (STree.node 15 (STree.leaf 389) (STree.node 28 (STree.leaf 184) (STree.leaf
    538))) (STree.leaf 17)))) (STree.node 7 (STree.node 13 (STree.node 15 (STree.node 12
    (STree.node 14 (STree.leaf 529) (STree.leaf 226)) (STree.node 14 (STree.leaf 327) (STree.node
    28 (STree.leaf 122) (STree.node 24 (STree.leaf 174) (STree.leaf 643))))) (STree.node 29
    (STree.node 24 (STree.leaf 164) (STree.leaf 636)) (STree.node 24 (STree.leaf 228) (STree.leaf
    398)))) (STree.node 14 (STree.node 25 (STree.leaf 610) (STree.leaf 119)) (STree.node 12
    (STree.leaf 369) (STree.node 25 (STree.node 24 (STree.leaf 479) (STree.node 26 (STree.leaf 402)
    (STree.leaf 616))) (STree.node 51 (STree.leaf 381) (STree.leaf 280)))))) (STree.node 13
    (STree.node 15 (STree.node 12 (STree.node 24 (STree.leaf 602) (STree.leaf 176)) (STree.node 14
    (STree.leaf 506) (STree.node 24 (STree.leaf 392) (STree.leaf 625)))) (STree.node 14 (STree.leaf
    487) (STree.node 25 (STree.node 30 (STree.leaf 112) (STree.node 24 (STree.leaf 166) (STree.node
    31 (STree.leaf 7) (STree.leaf 571)))) (STree.node 29 (STree.node 31 (STree.leaf 396)
    (STree.leaf 582)) (STree.node 49 (STree.leaf 208) (STree.leaf 24)))))) (STree.node 15
    (STree.node 30 (STree.leaf 502) (STree.leaf 32)) (STree.node 12 (STree.leaf 107) (STree.node 14
    (STree.leaf 222) (STree.node 26 (STree.leaf 110) (STree.node 27 (STree.node 29 (STree.node 61
    (STree.leaf 273) (STree.leaf 295)) (STree.leaf 359)) (STree.node 25 (STree.node 29 (STree.leaf
    558) (STree.leaf 190)) (STree.leaf 406)))))))))) (STree.node 7 (STree.node 6 (STree.node 13
    (STree.node 12 (STree.node 24 (STree.leaf 152) (STree.leaf 310)) (STree.node 14 (STree.leaf
    612) (STree.leaf 158))) (STree.node 12 (STree.node 24 (STree.leaf 384) (STree.node 28
    (STree.node 29 (STree.leaf 341) (STree.leaf 483)) (STree.leaf 459))) (STree.leaf 440)))
    (STree.node 13 (STree.node 12 (STree.node 14 (STree.node 25 (STree.leaf 269) (STree.leaf 370))
    (STree.node 24 (STree.leaf 91) (STree.node 28 (STree.node 29 (STree.leaf 448) (STree.leaf 462))
    (STree.leaf 366)))) (STree.node 15 (STree.node 24 (STree.leaf 6) (STree.node 26 (STree.leaf
    256) (STree.node 29 (STree.leaf 632) (STree.node 55 (STree.leaf 382) (STree.leaf 339)))))
    (STree.node 14 (STree.leaf 422) (STree.leaf 484)))) (STree.node 15 (STree.node 14 (STree.leaf
    218) (STree.node 12 (STree.leaf 536) (STree.node 27 (STree.node 26 (STree.leaf 188) (STree.node
    31 (STree.leaf 101) (STree.leaf 614))) (STree.node 49 (STree.leaf 393) (STree.node 51
    (STree.leaf 560) (STree.leaf 230)))))) (STree.node 14 (STree.leaf 109) (STree.node 27
    (STree.node 29 (STree.leaf 314) (STree.node 31 (STree.leaf 569) (STree.leaf 15))) (STree.node
    29 (STree.leaf 126) (STree.node 31 (STree.leaf 337) (STree.node 53 (STree.leaf 65) (STree.node
    51 (STree.leaf 168) (STree.leaf 250)))))))))) (STree.node 6 (STree.node 12 (STree.node 14
    (STree.node 15 (STree.leaf 294) (STree.leaf 626)) (STree.node 26 (STree.node 24 (STree.leaf
    486) (STree.leaf 316)) (STree.leaf 71))) (STree.node 14 (STree.node 26 (STree.leaf 551)
    (STree.node 48 (STree.leaf 301) (STree.leaf 587))) (STree.node 15 (STree.leaf 142) (STree.node
    26 (STree.node 24 (STree.leaf 519) (STree.node 28 (STree.leaf 330) (STree.leaf 575)))
    (STree.node 30 (STree.leaf 299) (STree.leaf 245)))))) (STree.node 15 (STree.node 12 (STree.node
    24 (STree.leaf 180) (STree.leaf 53)) (STree.node 14 (STree.leaf 4) (STree.node 13 (STree.node
    25 (STree.node 57 (STree.leaf 311) (STree.leaf 361)) (STree.node 28 (STree.leaf 511)
    (STree.leaf 93))) (STree.node 31 (STree.node 25 (STree.node 30 (STree.leaf 216) (STree.leaf
    400)) (STree.node 27 (STree.leaf 597) (STree.leaf 59))) (STree.node 29 (STree.leaf 79)
    (STree.node 27 (STree.leaf 312) (STree.leaf 75))))))) (STree.node 12 (STree.node 14 (STree.node
    25 (STree.leaf 34) (STree.leaf 444)) (STree.node 28 (STree.node 24 (STree.leaf 580) (STree.leaf
    100)) (STree.node 30 (STree.leaf 125) (STree.node 31 (STree.leaf 132) (STree.leaf 182)))))
    (STree.node 14 (STree.node 13 (STree.leaf 43) (STree.node 24 (STree.leaf 350) (STree.node 30
    (STree.leaf 607) (STree.leaf 332)))) (STree.node 13 (STree.leaf 564) (STree.node 29 (STree.node
    27 (STree.leaf 28) (STree.leaf 220)) (STree.node 31 (STree.node 25 (STree.leaf 104) (STree.node
    27 (STree.leaf 178) (STree.leaf 246))) (STree.node 30 (STree.node 52 (STree.leaf 57)
    (STree.leaf 241)) (STree.node 24 (STree.node 28 (STree.leaf 323) (STree.leaf 73)) (STree.node
    28 (STree.leaf 172) (STree.node 26 (STree.leaf 212) (STree.node 51 (STree.leaf 61) (STree.leaf
    3)))))))))))))))

/-- Level 18: the minimal count is 645, and the census holds. -/
theorem cert18 : minStates (encLang 18) = 645 ∧
    ∀ c < 2 ^ 18, HasDipLevel 18 c → classThreshold 18 c ≤ c + 2 ^ 18 :=
  certify machine18 ⟨432, by norm_num⟩ ⟨1, by norm_num⟩ ⟨3, by norm_num⟩ access18 sep18
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel)

/-! ## The census and the claim -/

theorem census_of {k : ℕ}
    (h : ∀ c < 2 ^ k, HasDipLevel k c → classThreshold k c ≤ c + 2 ^ k) :
    ∀ c < 2 ^ k, HasDipLevel k c → highThreshold k c = 0 ∨ highThreshold k c = 1 := by
  intro c hc hd
  have h1 : highThreshold k c ≤ 1 := by
    have := (highThreshold_le_iff k c 1).mpr (by simpa using h c hc hd)
    exact_mod_cast this
  have h0 : 0 ≤ highThreshold k c := le_max_left _ _
  omega

theorem thresholdCensus_holds : thresholdCensus := by
  intro k hk hev hk18
  have hcases : k = 2 ∨ k = 4 ∨ k = 6 ∨ k = 8 ∨ k = 10 ∨ k = 12 ∨ k = 14 ∨ k = 16 ∨
      k = 18 := by
    obtain ⟨r, hr⟩ := hev
    omega
  rcases hcases with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact census_of cert2.2
  · exact census_of cert4.2
  · exact census_of cert6.2
  · exact census_of cert8.2
  · exact census_of cert10.2
  · exact census_of cert12.2
  · exact census_of cert14.2
  · exact census_of cert16.2
  · exact census_of cert18.2

theorem minimalCounts_holds : minimalCounts :=
  ⟨cert2.1, cert4.1, cert6.1, cert8.1, cert10.1, cert12.1, cert14.1, cert16.1, cert18.1⟩

theorem encodingUnique_holds : encodingUnique := by
  intro n hn
  obtain ⟨w, hw⟩ := exists_isEncodingOf n hn
  exact ⟨w, hw, fun w' hw' => eq_of_isEncodingOf hw' hw⟩

theorem claim : statement :=
  ⟨sigmaOneUndefined_holds, encodingUnique_holds, exactlyRegular_holds, dfaConstructible_holds,
    classPrefixInvariant_holds, classCollapse_holds, thresholdCensus_holds, minimalCounts_holds⟩

end Collatz.L20
