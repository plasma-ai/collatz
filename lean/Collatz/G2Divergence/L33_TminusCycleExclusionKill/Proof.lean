/-
Collatz/G2Divergence/L33_TminusCycleExclusionKill/Proof.lean -- proof of
claim L33.

Wiki claim: wiki/theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Level maps (Step 1): `stepZ_congr` -- the step respects residues, one
  power of 2 lower, from `n ≡ n' (mod 2^(e+1))` to
  `stepZ n ≡ stepZ n' (mod 2^e)` for `e ≥ j`; `V_congr` -- the
  `k`-itinerary depends only on the residue mod `2^(k+j)`.
* Per-parity injectivity (Step 2): `nd_all` is (Nd) for every `j ≥ 1`
  (automatic at `j = 1`), and `stepZ_inj` the injectivity of the level map
  on one parity class mod `2^(e+1)` (the two cases of the prose proof: same
  offset, cancelling the odd factor 3; different offsets, reducing mod
  `2^j` and applying (Nd)).
* Word counts on residues (Step 3): `card_word` -- every word of length
  `k` is realized by exactly `2^j` residues mod `2^(k+j)`, by induction on
  `k` through the bijection of a parity class onto the residues one level
  down (`card_par_class`, the injective map `φ`).
* Axiom bookkeeping (Step 4): `card_filter_periods`,
  `card_filter_Ico_bounds` and `count_word_bound` turn the residue count
  into the strong Ax3 bound `2^j` for every `N`, `k`; `posSystem` builds
  the class-A member on `Z_{>=1}` (Ax1 exactly, Ax2 with `C1`, Ax3 from the
  strong bound), and `part_a` assembles Lemma M.
* Part (b): `levelM_tminus`, the three cycles by kernel evaluation
  (`cycle1`, `cycle5`, `cycle17`), their closure, and the orbit of
  `5 * 2^m` (`Tm_iter_double`, `double_mem`, `nonReachingOne_infinite`).
* Part (c): `witness_of` builds the single member T_minus with its three
  periodic points on pairwise disjoint orbits; `part_c` instantiates it for
  an arbitrary `Q` and for the L32 statistics, which hold by
  `Collatz.L32.claim`.
-/
import Collatz.G2Divergence.L33_TminusCycleExclusionKill.Statement
import Collatz.G2Divergence.L32_ClassAStatistics.Proof

namespace Collatz.L33

open Collatz.L32 Filter

section LevelStep

variable {j : ℕ} {b : ZMod (2 ^ j) → ℤ}

/-- The offset at an integer is determined by its residue mod `2^j`. -/
lemma cast_eq_of_modEq {n n' : ℤ} (h : n ≡ n' [ZMOD 2 ^ j]) :
    (n : ZMod (2 ^ j)) = (n' : ZMod (2 ^ j)) := by
  rw [ZMod.intCast_eq_intCast_iff]
  exact_mod_cast h

lemma val_cast_mod_two (hj : 1 ≤ j) (n : ℕ) :
    ((n : ℕ) : ZMod (2 ^ j)).val % 2 = n % 2 := by
  rw [ZMod.val_natCast]
  exact Nat.mod_mod_of_dvd _ (dvd_pow_self 2 (by omega))

lemma val_cast_int_mod_two (hj : 1 ≤ j) (n : ℤ) :
    ((n : ℤ) : ZMod (2 ^ j)).val % 2 = (n % 2).toNat := by
  have hv := ZMod.val_intCast (n := 2 ^ j) n
  have h2 : (2 : ℤ) ∣ ((2 ^ j : ℕ) : ℤ) := by
    exact_mod_cast dvd_pow_self 2 (by omega : j ≠ 0)
  have := Int.emod_emod_of_dvd n h2
  omega

lemma stepZ_even (n : ℤ) (h : n % 2 = 0) : stepZ j b n = n / 2 := by
  simp [stepZ, h]

lemma stepZ_odd (n : ℤ) (h : n % 2 ≠ 0) :
    stepZ j b n = (3 * n + b (n : ZMod (2 ^ j))) / 2 := by
  simp [stepZ, h]

/-- On odd `n` the offset is odd, so the division by 2 is exact. -/
lemma odd_offset (hj : 1 ≤ j) (hb : ∀ r : ZMod (2 ^ j), r.val % 2 = 1 → Odd (b r))
    (n : ℤ) (h : n % 2 ≠ 0) : (3 * n + b (n : ZMod (2 ^ j))) % 2 = 0 := by
  have h1 := val_cast_int_mod_two hj n
  have h2 := hb (n : ZMod (2 ^ j)) (by omega)
  obtain ⟨c, hc⟩ := h2
  omega

lemma two_mul_stepZ (hj : 1 ≤ j)
    (hb : ∀ r : ZMod (2 ^ j), r.val % 2 = 1 → Odd (b r)) (n : ℤ) :
    2 * stepZ j b n = if n % 2 = 0 then n else 3 * n + b (n : ZMod (2 ^ j)) := by
  by_cases h : n % 2 = 0
  · rw [stepZ_even n h]; simp [h]; omega
  · rw [stepZ_odd n h]; simp [h]
    have := odd_offset hj hb n h
    omega

/-- Step 1 of the proof: the step respects residues, one power of 2 lower. -/
lemma stepZ_congr (hj : 1 ≤ j) (hb : ∀ r : ZMod (2 ^ j), r.val % 2 = 1 → Odd (b r))
    {e : ℕ} (he : j ≤ e) {n n' : ℤ} (h : n ≡ n' [ZMOD 2 ^ (e + 1)]) :
    stepZ j b n ≡ stepZ j b n' [ZMOD 2 ^ e] := by
  obtain ⟨t, ht⟩ := Int.modEq_iff_dvd.1 h
  have hK : (2 : ℤ) ^ (e + 1) = 2 * 2 ^ e := pow_succ' 2 e
  have hn' : n' = n + 2 * (2 ^ e * t) := by rw [hK] at ht; linarith
  generalize hu : (2 : ℤ) ^ e * t = u at hn'
  have hjmod : n ≡ n' [ZMOD 2 ^ j] :=
    Int.ModEq.of_dvd (pow_dvd_pow 2 (by omega)) h
  apply Int.modEq_iff_dvd.2
  by_cases hp : n % 2 = 0
  · have hp' : n' % 2 = 0 := by omega
    rw [stepZ_even n hp, stepZ_even n' hp']
    exact ⟨t, by omega⟩
  · have hp' : n' % 2 ≠ 0 := by omega
    rw [stepZ_odd n hp, stepZ_odd n' hp', ← cast_eq_of_modEq hjmod]
    have := odd_offset hj hb n hp
    exact ⟨3 * t, by have : (2 : ℤ) ^ e * (3 * t) = 3 * (2 ^ e * t) := by ring
                     omega⟩

/-- The parity of an integer as an element of `Fin 2`. -/
def par (n : ℤ) : Fin 2 := if n % 2 = 0 then 0 else 1

/-- The `k`-itinerary of an integer under `stepZ`. -/
def V (j : ℕ) (b : ZMod (2 ^ j) → ℤ) (k : ℕ) (n : ℤ) : Fin k → Fin 2 :=
  fun i => par ((stepZ j b)^[i] n)

lemma V_succ_iff (k : ℕ) (n : ℤ) (w : Fin (k + 1) → Fin 2) :
    V j b (k + 1) n = w ↔ par n = w 0 ∧ V j b k (stepZ j b n) = Fin.tail w := by
  constructor
  · intro h
    refine ⟨?_, ?_⟩
    · have := congrFun h 0
      simpa [V] using this
    · funext i
      have := congrFun h i.succ
      simpa [V, Fin.tail, Function.iterate_succ_apply] using this
  · rintro ⟨h0, h1⟩
    funext i
    refine Fin.cases ?_ (fun i => ?_) i
    · simpa [V] using h0
    · have := congrFun h1 i
      simpa [V, Fin.tail, Function.iterate_succ_apply] using this

lemma par_eq_of_modEq {m : ℕ} (hm : 1 ≤ m) {n n' : ℤ} (h : n ≡ n' [ZMOD 2 ^ m]) :
    par n = par n' := by
  have h2 : (2 : ℤ) ∣ 2 ^ m := dvd_pow_self 2 (by omega)
  have := Int.emod_emod_of_dvd n h2
  have h' := Int.ModEq.of_dvd h2 h
  unfold Int.ModEq at h'
  unfold par
  rw [h']

/-- The itinerary of length `k` depends only on the residue mod `2^(k+j)`. -/
lemma V_congr (hj : 1 ≤ j) (hb : ∀ r : ZMod (2 ^ j), r.val % 2 = 1 → Odd (b r))
    (k : ℕ) : ∀ {n n' : ℤ}, n ≡ n' [ZMOD 2 ^ (k + j)] →
      V j b k n = V j b k n' := by
  induction k with
  | zero => intro n n' _; funext i; exact i.elim0
  | succ k ih =>
    intro n n' h
    have h' : n ≡ n' [ZMOD 2 ^ ((k + j) + 1)] := by
      have : k + 1 + j = (k + j) + 1 := by omega
      rwa [this] at h
    have hs := stepZ_congr hj hb (e := k + j) (by omega) h'
    rw [V_succ_iff]
    refine ⟨by simpa [V] using par_eq_of_modEq (by omega) h', ?_⟩
    rw [ih hs]
    funext i
    simp [V, Fin.tail, Function.iterate_succ_apply]

lemma eq_zero_of_dvd_of_abs_lt {K x : ℤ} (hK : 0 < K) (hx : K ∣ x) (h1 : -K < x)
    (h2 : x < K) : x = 0 := by
  obtain ⟨t, rfl⟩ := hx
  have : t = 0 := by
    by_contra ht
    rcases lt_or_gt_of_ne ht with h | h
    · nlinarith
    · nlinarith
  simp [this]

/-- (Nd) for all `j ≥ 1`: automatic at `j = 1`, the hypothesis otherwise. -/
lemma nd_all (hj : 1 ≤ j) (hb : ∀ r : ZMod (2 ^ j), r.val % 2 = 1 → Odd (b r))
    (hnd : 2 ≤ j → ∀ r r' : ℕ, r < 2 ^ (j + 1) → r' < 2 ^ (j + 1) →
      r % 2 = 1 → r' % 2 = 1 →
      stepZ j b r ≡ stepZ j b r' [ZMOD 2 ^ j] → r = r')
    {r r' : ℕ} (hr : r < 2 ^ (j + 1)) (hr' : r' < 2 ^ (j + 1))
    (hp : r % 2 = 1) (hp' : r' % 2 = 1)
    (h : stepZ j b r ≡ stepZ j b r' [ZMOD 2 ^ j]) : r = r' := by
  by_cases h2 : 2 ≤ j
  · exact hnd h2 r r' hr hr' hp hp' h
  · have hj1 : j = 1 := by omega
    subst hj1
    have hr4 : r < 4 := by simpa using hr
    have hr4' : r' < 4 := by simpa using hr'
    have hc : ((3 : ℤ) : ZMod (2 ^ 1)) = ((1 : ℤ) : ZMod (2 ^ 1)) :=
      cast_eq_of_modEq (by decide)
    have hB := hb ((1 : ℤ) : ZMod (2 ^ 1)) (by decide)
    obtain ⟨c, hc'⟩ := hB
    have s1 : stepZ 1 b ((1 : ℕ) : ℤ) = (3 * 1 + b ((1 : ℤ) : ZMod (2 ^ 1))) / 2 := by
      rw [stepZ_odd _ (by norm_num)]; norm_num
    have s3 : stepZ 1 b ((3 : ℕ) : ℤ) = (3 * 3 + b ((1 : ℤ) : ZMod (2 ^ 1))) / 2 := by
      rw [stepZ_odd _ (by norm_num), ← hc]; norm_num
    have hr13 : r = 1 ∨ r = 3 := by omega
    have hr13' : r' = 1 ∨ r' = 3 := by omega
    rcases hr13 with rfl | rfl <;> rcases hr13' with rfl | rfl
    · rfl
    · rw [s1, s3] at h; unfold Int.ModEq at h; omega
    · rw [s1, s3] at h; unfold Int.ModEq at h; omega
    · rfl

/-- Step 2 of the proof: on one parity class mod `2^(e+1)` the level map is
injective. -/
lemma stepZ_inj (hj : 1 ≤ j) (hb : ∀ r : ZMod (2 ^ j), r.val % 2 = 1 → Odd (b r))
    (hnd : 2 ≤ j → ∀ r r' : ℕ, r < 2 ^ (j + 1) → r' < 2 ^ (j + 1) →
      r % 2 = 1 → r' % 2 = 1 →
      stepZ j b r ≡ stepZ j b r' [ZMOD 2 ^ j] → r = r')
    {e : ℕ} (he : j ≤ e) {r r' : ℕ} (hr : r < 2 ^ (e + 1)) (hr' : r' < 2 ^ (e + 1))
    (hpar : r % 2 = r' % 2) (h : stepZ j b r ≡ stepZ j b r' [ZMOD 2 ^ e]) :
    r = r' := by
  have hK : (2 : ℤ) ^ (e + 1) = 2 * 2 ^ e := pow_succ' 2 e
  have hKpos : (0 : ℤ) < 2 ^ e := by positivity
  have hrz : (r : ℤ) < 2 * 2 ^ e := by rw [← hK]; exact_mod_cast hr
  have hrz' : (r' : ℤ) < 2 * 2 ^ e := by rw [← hK]; exact_mod_cast hr'
  by_cases hp : (r : ℤ) % 2 = 0
  · have hp' : (r' : ℤ) % 2 = 0 := by omega
    rw [stepZ_even _ hp, stepZ_even _ hp'] at h
    have hd := eq_zero_of_dvd_of_abs_lt hKpos (Int.modEq_iff_dvd.1 h)
      (by omega) (by omega)
    omega
  · have hp' : (r' : ℤ) % 2 ≠ 0 := by omega
    have h2 : 2 * stepZ j b r ≡ 2 * stepZ j b r' [ZMOD 2 ^ (e + 1)] := by
      have := Int.ModEq.mul_left' (c := 2) h
      rwa [← hK] at this
    rw [two_mul_stepZ hj hb, two_mul_stepZ hj hb] at h2
    simp only [hp, hp', ↓reduceIte] at h2
    by_cases hmod : (r : ℤ) ≡ r' [ZMOD 2 ^ j]
    · rw [← cast_eq_of_modEq hmod] at h2
      have h3 : (2 : ℤ) ^ (e + 1) ∣ (r' - r) * 3 := by
        have := Int.modEq_iff_dvd.1 h2
        convert this using 1
        ring
      have hcop : IsCoprime ((2 : ℤ) ^ (e + 1)) 3 :=
        IsCoprime.pow_left (Int.isCoprime_iff_gcd_eq_one.2 (by norm_num))
      have h4 := hcop.dvd_of_dvd_mul_right h3
      have hd := eq_zero_of_dvd_of_abs_lt (by positivity) h4 (by omega) (by omega)
      omega
    · exfalso
      have hrm : r % 2 ^ (j + 1) < 2 ^ (j + 1) := Nat.mod_lt _ (by positivity)
      have hrm' : r' % 2 ^ (j + 1) < 2 ^ (j + 1) := Nat.mod_lt _ (by positivity)
      have h2j : 2 ∣ 2 ^ (j + 1) := dvd_pow_self 2 (by omega)
      have hq : r % 2 ^ (j + 1) % 2 = 1 := by
        rw [Nat.mod_mod_of_dvd _ h2j]; omega
      have hq' : r' % 2 ^ (j + 1) % 2 = 1 := by
        rw [Nat.mod_mod_of_dvd _ h2j]; omega
      have e1 : stepZ j b ((r % 2 ^ (j + 1) : ℕ) : ℤ) ≡ stepZ j b r [ZMOD 2 ^ j] := by
        apply stepZ_congr hj hb (le_refl j)
        push_cast
        exact Int.mod_modEq _ _
      have e2 : stepZ j b ((r' % 2 ^ (j + 1) : ℕ) : ℤ) ≡ stepZ j b r' [ZMOD 2 ^ j] := by
        apply stepZ_congr hj hb (le_refl j)
        push_cast
        exact Int.mod_modEq _ _
      have e3 : stepZ j b r ≡ stepZ j b r' [ZMOD 2 ^ j] :=
        Int.ModEq.of_dvd (pow_dvd_pow 2 he) h
      have := nd_all hj hb hnd hrm hrm' hq hq' (e1.trans (e3.trans e2.symm))
      apply hmod
      have e4 : (r : ℤ) ≡ r' [ZMOD 2 ^ (j + 1)] := by
        have a1 : ((r % 2 ^ (j + 1) : ℕ) : ℤ) ≡ r [ZMOD 2 ^ (j + 1)] := by
          push_cast; exact Int.mod_modEq _ _
        have a2 : ((r' % 2 ^ (j + 1) : ℕ) : ℤ) ≡ r' [ZMOD 2 ^ (j + 1)] := by
          push_cast; exact Int.mod_modEq _ _
        rw [this] at a1
        exact a1.symm.trans a2
      exact Int.ModEq.of_dvd (pow_dvd_pow 2 (by omega)) e4

lemma par_eq_iff (n n' : ℤ) : par n = par n' ↔ n % 2 = n' % 2 := by
  unfold par
  split_ifs <;> simp <;> omega

lemma card_par_class (M : ℕ) (c : Fin 2) :
    ((Finset.range (2 * M)).filter (fun r : ℕ => par (r : ℤ) = c)).card = M := by
  have hc : c.val = 0 ∨ c.val = 1 := by omega
  have : (Finset.range (2 * M)).filter (fun r : ℕ => par (r : ℤ) = c) =
      (Finset.range M).image (fun t => 2 * t + c.val) := by
    ext r
    simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_image]
    constructor
    · rintro ⟨h1, h2⟩
      refine ⟨r / 2, by omega, ?_⟩
      unfold par at h2
      split_ifs at h2 with h3 <;> rcases hc with hc | hc <;>
        simp [Fin.ext_iff] at h2 <;> omega
    · rintro ⟨t, ht, rfl⟩
      refine ⟨by omega, ?_⟩
      unfold par
      rcases hc with hc | hc
      · have : ((2 * t + c.val : ℕ) : ℤ) % 2 = 0 := by push_cast; omega
        simp only [this, ↓reduceIte]; ext; simp [hc]
      · have : ((2 * t + c.val : ℕ) : ℤ) % 2 ≠ 0 := by push_cast; omega
        simp only [this, ↓reduceIte]; ext; simp [hc]
  rw [this, Finset.card_image_of_injective _ (fun a b h => by simp at h; omega)]
  simp

open Classical in
/-- Step 3 of the proof: each word of length `k` is realized by exactly `2^j`
residues mod `2^(k+j)`. -/
lemma card_word (hj : 1 ≤ j) (hb : ∀ r : ZMod (2 ^ j), r.val % 2 = 1 → Odd (b r))
    (hnd : 2 ≤ j → ∀ r r' : ℕ, r < 2 ^ (j + 1) → r' < 2 ^ (j + 1) →
      r % 2 = 1 → r' % 2 = 1 →
      stepZ j b r ≡ stepZ j b r' [ZMOD 2 ^ j] → r = r')
    (k : ℕ) : ∀ w : Fin k → Fin 2,
      ((Finset.range (2 ^ (k + j))).filter (fun r : ℕ => V j b k (r : ℤ) = w)).card
        = 2 ^ j := by
  induction k with
  | zero =>
    intro w
    have : (Finset.range (2 ^ (0 + j))).filter (fun r : ℕ => V j b 0 (r : ℤ) = w) =
        Finset.range (2 ^ (0 + j)) := by
      apply Finset.filter_true_of_mem
      intro r _
      funext i; exact i.elim0
    rw [this, Finset.card_range, zero_add]
  | succ k ih =>
    intro w
    set M : ℕ := 2 ^ (k + j) with hM
    have hMz : (M : ℤ) = 2 ^ (k + j) := by rw [hM]; push_cast; rfl
    have hMpos : 0 < M := by positivity
    have h2M : 2 ^ (k + 1 + j) = 2 * M := by rw [hM]; ring
    rw [h2M]
    set φ : ℕ → ℕ := fun r => ((stepZ j b r) % (M : ℤ)).toNat with hφ
    have hφz : ∀ r : ℕ, ((φ r : ℕ) : ℤ) = stepZ j b r % (M : ℤ) := by
      intro r
      rw [hφ]
      exact Int.toNat_of_nonneg (Int.emod_nonneg _ (by omega))
    have hφlt : ∀ r : ℕ, φ r < M := by
      intro r
      have := hφz r
      have := Int.emod_lt_of_pos (stepZ j b r) (by omega : (0 : ℤ) < M)
      omega
    have hφV : ∀ r : ℕ, V j b k ((φ r : ℕ) : ℤ) = V j b k (stepZ j b r) := by
      intro r
      apply V_congr hj hb
      rw [hφz, ← hMz]
      exact Int.mod_modEq _ _
    set A := (Finset.range M).filter (fun r : ℕ => V j b k (r : ℤ) = Fin.tail w) with hA
    have hcardA : A.card = 2 ^ j := ih _
    set E := (Finset.range (2 * M)).filter (fun r : ℕ => par (r : ℤ) = w 0) with hE
    have hcardE : E.card = M := card_par_class M (w 0)
    have hinjE : Set.InjOn φ (E : Set ℕ) := by
      intro r hr r' hr' hrr
      simp only [hE, Finset.mem_coe, Finset.mem_filter, Finset.mem_range] at hr hr'
      apply stepZ_inj hj hb hnd (e := k + j) (by omega) (by rw [← h2M] at hr; omega)
        (by rw [← h2M] at hr'; omega)
      · have := (par_eq_iff r r').1 (hr.2.trans hr'.2.symm)
        omega
      · have h1 := hφz r
        have h2 := hφz r'
        rw [hrr] at h1
        rw [← hMz]
        exact h1.symm.trans h2
    have himg : E.image φ = Finset.range M := by
      apply Finset.eq_of_subset_of_card_le
      · intro a ha
        obtain ⟨r, _, rfl⟩ := Finset.mem_image.1 ha
        exact Finset.mem_range.2 (hφlt r)
      · rw [Finset.card_image_of_injOn hinjE, hcardE, Finset.card_range]
    have hS : (Finset.range (2 * M)).filter (fun r : ℕ => V j b (k + 1) (r : ℤ) = w)
        = E.filter (fun r : ℕ => V j b k (stepZ j b r) = Fin.tail w) := by
      ext r
      simp only [Finset.mem_filter, Finset.mem_range, hE, V_succ_iff]
      tauto
    rw [hS, ← hcardA]
    refine Finset.card_bij (fun r _ => φ r) ?_ ?_ ?_
    · intro r hr
      simp only [Finset.mem_filter] at hr
      simp only [hA, Finset.mem_filter, Finset.mem_range]
      exact ⟨hφlt r, by rw [hφV]; exact hr.2⟩
    · intro r hr r' hr' hrr
      exact hinjE (Finset.mem_filter.1 hr).1 (Finset.mem_filter.1 hr').1 hrr
    · intro a ha
      simp only [hA, Finset.mem_filter, Finset.mem_range] at ha
      have : a ∈ E.image φ := by rw [himg]; exact Finset.mem_range.2 ha.1
      obtain ⟨r, hr, hra⟩ := Finset.mem_image.1 this
      refine ⟨r, Finset.mem_filter.2 ⟨hr, ?_⟩, hra⟩
      rw [← hφV, hra]
      exact ha.2

end LevelStep

section Counting

/-- `q` consecutive periods of a periodic predicate contain `q` times the
per-period count. -/
lemma card_filter_periods (M : ℕ) (p : ℕ → Prop) [DecidablePred p] (pp : Function.Periodic p M) (a : ℕ) :
    ∀ q : ℕ, ((Finset.Ico a (a + q * M)).filter p).card = q * M.count p := by
  intro q
  induction q with
  | zero => simp
  | succ q ih =>
    have h1 : a + (q + 1) * M = (a + q * M) + M := by ring
    have hu : Finset.Ico a (a + (q + 1) * M) =
        Finset.Ico a (a + q * M) ∪ Finset.Ico (a + q * M) ((a + q * M) + M) := by
      rw [h1]
      exact (Finset.Ico_union_Ico_eq_Ico (by omega) (by omega)).symm
    rw [hu, Finset.filter_union, Finset.card_union_of_disjoint, ih,
      Nat.filter_Ico_card_eq_of_periodic _ _ p pp]
    · ring
    · exact Finset.disjoint_filter_filter (Finset.Ico_disjoint_Ico_consecutive _ _ _)

/-- The count of a periodic predicate on `1..N` is within one period count of
`N / M` periods. -/
lemma card_filter_Ico_bounds (M : ℕ) (hM : 0 < M) (p : ℕ → Prop) [DecidablePred p]
    (pp : Function.Periodic p M) (N : ℕ) :
    (N / M) * M.count p ≤ ((Finset.Ico 1 (N + 1)).filter p).card ∧
      ((Finset.Ico 1 (N + 1)).filter p).card ≤ (N / M) * M.count p + M.count p := by
  have hq : N / M * M ≤ N := Nat.div_mul_le_self N M
  have hlt : N < N / M * M + M := Nat.lt_div_mul_add hM
  have hsplit : Finset.Ico 1 (N + 1) =
      Finset.Ico 1 (1 + N / M * M) ∪ Finset.Ico (1 + N / M * M) (N + 1) :=
    (Finset.Ico_union_Ico_eq_Ico (by omega) (by omega)).symm
  have hA := card_filter_periods M p pp 1 (N / M)
  have hB : ((Finset.Ico (1 + N / M * M) (N + 1)).filter p).card ≤ M.count p := by
    rw [← Nat.filter_Ico_card_eq_of_periodic (1 + N / M * M) M p pp]
    apply Finset.card_le_card
    apply Finset.filter_subset_filter
    apply Finset.Ico_subset_Ico (le_refl _)
    omega
  rw [hsplit, Finset.filter_union, Finset.card_union_of_disjoint, hA]
  · exact ⟨by omega, by omega⟩
  · exact Finset.disjoint_filter_filter (Finset.Ico_disjoint_Ico_consecutive _ _ _)

open Classical in
/-- The strong form of Ax3 on the integer itinerary: the number of `1 ≤ n ≤ N`
with itinerary `w` is within `2^j` of `N 2^(-k)`. -/
lemma count_word_bound {j : ℕ} {b : ZMod (2 ^ j) → ℤ} (hj : 1 ≤ j)
    (hb : ∀ r : ZMod (2 ^ j), r.val % 2 = 1 → Odd (b r))
    (hnd : 2 ≤ j → ∀ r r' : ℕ, r < 2 ^ (j + 1) → r' < 2 ^ (j + 1) →
      r % 2 = 1 → r' % 2 = 1 →
      stepZ j b r ≡ stepZ j b r' [ZMOD 2 ^ j] → r = r')
    (k N : ℕ) (w : Fin k → Fin 2) :
    |(((Finset.Ico 1 (N + 1)).filter (fun n : ℕ => V j b k (n : ℤ) = w)).card : ℝ)
        - N * (2⁻¹ : ℝ) ^ k| ≤ 2 ^ j := by
  have hM : 0 < 2 ^ (k + j) := by positivity
  have pp : Function.Periodic (fun n : ℕ => V j b k (n : ℤ) = w) (2 ^ (k + j)) := by
    intro n
    have : V j b k ((n + 2 ^ (k + j) : ℕ) : ℤ) = V j b k (n : ℤ) := by
      apply V_congr hj hb
      push_cast
      exact Int.modEq_iff_dvd.2 ⟨-1, by ring⟩
    simp only [this]
  obtain ⟨h1, h2⟩ := card_filter_Ico_bounds _ hM _ pp N
  have hc := card_word hj hb hnd k w
  simp only [Nat.count_eq_card_filter_range] at h1 h2
  rw [hc] at h1 h2
  set C := ((Finset.Ico 1 (N + 1)).filter (fun n : ℕ => V j b k (n : ℤ) = w)).card
  set q := N / 2 ^ (k + j)
  have hq : q * 2 ^ (k + j) ≤ N := Nat.div_mul_le_self N _
  have hlt : N < q * 2 ^ (k + j) + 2 ^ (k + j) := Nat.lt_div_mul_add hM
  have hqr : (q : ℝ) * 2 ^ (k + j) ≤ N := by exact_mod_cast hq
  have hltr : (N : ℝ) < q * 2 ^ (k + j) + 2 ^ (k + j) := by exact_mod_cast hlt
  have hh1 : (q : ℝ) * 2 ^ j ≤ C := by exact_mod_cast h1
  have hh2 : (C : ℝ) ≤ q * 2 ^ j + 2 ^ j := by exact_mod_cast h2
  have hkey : (N : ℝ) * (2⁻¹ : ℝ) ^ k = N * 2 ^ j / 2 ^ (k + j) := by
    rw [pow_add, inv_pow]
    field_simp
  have hpos : (0 : ℝ) < 2 ^ (k + j) := by positivity
  have hlo : (q : ℝ) * 2 ^ j ≤ N * (2⁻¹ : ℝ) ^ k := by
    rw [hkey, le_div_iff₀ hpos]
    calc (q : ℝ) * 2 ^ j * 2 ^ (k + j) = (q * 2 ^ (k + j)) * 2 ^ j := by ring
      _ ≤ N * 2 ^ j := by gcongr
  have hhi : (N : ℝ) * (2⁻¹ : ℝ) ^ k ≤ q * 2 ^ j + 2 ^ j := by
    rw [hkey, div_le_iff₀ hpos]
    calc (N : ℝ) * 2 ^ j ≤ (q * 2 ^ (k + j) + 2 ^ (k + j)) * 2 ^ j := by gcongr
      _ = (q * 2 ^ j + 2 ^ j) * 2 ^ (k + j) := by ring
  rw [abs_le]
  constructor <;> linarith

end Counting

section System

variable {j : ℕ} {b : ZMod (2 ^ j) → ℤ}

/-- The map `T_b` on the point set `Z_{>=1}`, using (WD). -/
def Tpos (hwd : ∀ n : ℕ, 1 ≤ n → 1 ≤ stepZ j b n) (x : ↥pointSet) : ↥pointSet :=
  ⟨Tb j b x, by
    have h1 : 1 ≤ (x : ℕ) := x.2
    have := hwd x h1
    show 1 ≤ Tb j b x
    unfold Tb
    omega⟩

/-- The parity structure map on the point set. -/
def piPos (x : ↥pointSet) : Fin 2 := ⟨(x : ℕ) % 2, Nat.mod_lt _ (by norm_num)⟩

lemma Tpos_val (hwd : ∀ n : ℕ, 1 ≤ n → 1 ≤ stepZ j b n) (x : ↥pointSet) :
    (((Tpos hwd x : ↥pointSet) : ℕ) : ℤ) = stepZ j b (x : ℕ) := by
  have h1 : 1 ≤ (x : ℕ) := x.2
  have := hwd x h1
  show ((Tb j b x : ℕ) : ℤ) = _
  unfold Tb
  omega

lemma Tpos_iter (hwd : ∀ n : ℕ, 1 ≤ n → 1 ≤ stepZ j b n) (i : ℕ) (x : ↥pointSet) :
    ((((Tpos hwd)^[i] x : ↥pointSet) : ℕ) : ℤ) = (stepZ j b)^[i] ((x : ℕ) : ℤ) := by
  induction i with
  | zero => rfl
  | succ i ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', Tpos_val, ← ih]

lemma itinerary_Tpos (hwd : ∀ n : ℕ, 1 ≤ n → 1 ≤ stepZ j b n) (k : ℕ) (x : ↥pointSet) :
    itinerary (Tpos hwd) piPos k x = V j b k ((x : ℕ) : ℤ) := by
  funext i
  have h := Tpos_iter hwd i x
  unfold itinerary V piPos par
  apply Fin.ext
  simp only
  split_ifs with h1 <;> omega

lemma ncard_pointSet (F : Finset ℕ) (hF : ∀ n ∈ F, 1 ≤ n) (P : ℕ → Prop)
    (h : ∀ n, 1 ≤ n → (P n ↔ n ∈ F)) :
    {x : ↥pointSet | P x}.ncard = F.card := by
  have : {x : ↥pointSet | P x} = Subtype.val ⁻¹' (F : Set ℕ) := by
    ext x
    have h1 : 1 ≤ (x : ℕ) := x.2
    simp [h _ h1]
  rw [this, Set.ncard_preimage_of_injective_subset_range Subtype.val_injective,
    Set.ncard_coe_finset]
  intro n hn
  exact ⟨⟨n, hF n hn⟩, rfl⟩

lemma le_maxOff (hj : 1 ≤ j) (n : ℕ) (hn : n % 2 = 1) :
    (b ((n : ℤ) : ZMod (2 ^ j))).natAbs ≤ maxOff j b := by
  unfold maxOff
  have := val_cast_mod_two (j := j) hj n
  exact Finset.le_sup (f := fun r : ZMod (2 ^ j) => (b r).natAbs)
    (Finset.mem_filter.2 ⟨Finset.mem_univ _, by simpa using this.trans hn⟩)

lemma one_le_maxOff (hj : 1 ≤ j) (hb : ∀ r : ZMod (2 ^ j), r.val % 2 = 1 → Odd (b r)) :
    1 ≤ maxOff j b := by
  have h1 := le_maxOff (b := b) hj 1 rfl
  have h2 := hb (((1 : ℕ) : ℤ) : ZMod (2 ^ j)) (by
    have := val_cast_mod_two (j := j) hj 1
    simpa using this)
  obtain ⟨c, hc⟩ := h2
  have : 1 ≤ (b (((1 : ℕ) : ℤ) : ZMod (2 ^ j))).natAbs := by omega
  omega

lemma count_pointSet (N : ℕ) : count (fun x : ↥pointSet => (x : ℕ)) N = N := by
  unfold count
  have := ncard_pointSet (Finset.Ico 1 (N + 1)) (fun n hn => (Finset.mem_Ico.1 hn).1)
    (fun n => n ≤ N) (fun n hn => by simp [Finset.mem_Ico]; omega)
  simpa using this

lemma ax2_even_aux (hwd : ∀ n : ℕ, 1 ≤ n → 1 ≤ stepZ j b n) (hj : 1 ≤ j)
    (hb : ∀ r : ZMod (2 ^ j), r.val % 2 = 1 → Odd (b r)) (x : ↥pointSet)
    (hx : (piPos x : ℕ) = 0) :
    ((((Tpos hwd x : ↥pointSet) : ℕ) : ℝ) = ((x : ℕ) : ℝ) / 2) := by
  have h := Tpos_val hwd x
  have h2 := two_mul_stepZ hj hb ((x : ℕ) : ℤ)
  have hx' : ((x : ℕ) : ℤ) % 2 = 0 := by
    have : (x : ℕ) % 2 = 0 := hx
    omega
  simp only [hx', ↓reduceIte] at h2
  have h3 : (2 : ℤ) * (((Tpos hwd x : ↥pointSet) : ℕ) : ℤ) = ((x : ℕ) : ℤ) := by
    rw [h]; exact h2
  have h4 : (2 : ℝ) * ((((Tpos hwd x : ↥pointSet) : ℕ) : ℝ)) = ((x : ℕ) : ℝ) := by
    exact_mod_cast h3
  linarith

lemma ax2_odd_aux (hwd : ∀ n : ℕ, 1 ≤ n → 1 ≤ stepZ j b n) (hj : 1 ≤ j)
    (hb : ∀ r : ZMod (2 ^ j), r.val % 2 = 1 → Odd (b r)) (x : ↥pointSet)
    (hx : (piPos x : ℕ) = 1) :
    |(((Tpos hwd x : ↥pointSet) : ℕ) : ℝ) - 3 * ((x : ℕ) : ℝ) / 2| ≤
      (1 + (maxOff j b : ℝ)) / 2 := by
  have h := Tpos_val hwd x
  have h2 := two_mul_stepZ hj hb ((x : ℕ) : ℤ)
  have hx' : ¬ (((x : ℕ) : ℤ) % 2 = 0) := by
    have : (x : ℕ) % 2 = 1 := hx
    omega
  simp only [hx', ↓reduceIte] at h2
  have h3 : (2 : ℤ) * (((Tpos hwd x : ↥pointSet) : ℕ) : ℤ) =
      3 * ((x : ℕ) : ℤ) + b (((x : ℕ) : ℤ) : ZMod (2 ^ j)) := by
    rw [h]; exact h2
  have h4 : (2 : ℝ) * ((((Tpos hwd x : ↥pointSet) : ℕ) : ℝ)) =
      3 * ((x : ℕ) : ℝ) + (b (((x : ℕ) : ℤ) : ZMod (2 ^ j)) : ℝ) := by
    exact_mod_cast h3
  have h5 := le_maxOff (b := b) hj x (by have : (x : ℕ) % 2 = 1 := hx; exact this)
  have h6 : abs ((b (((x : ℕ) : ℤ) : ZMod (2 ^ j)) : ℝ)) ≤ (maxOff j b : ℝ) := by
    rw [← Int.cast_abs, ← Nat.cast_natAbs]
    · exact_mod_cast h5
  have h7 : (((Tpos hwd x : ↥pointSet) : ℕ) : ℝ) - 3 * ((x : ℕ) : ℝ) / 2 =
      (b (((x : ℕ) : ℤ) : ZMod (2 ^ j)) : ℝ) / 2 := by linarith
  rw [h7, abs_div, abs_two]
  have : (0 : ℝ) ≤ 1 := zero_le_one
  linarith

open Classical in
/-- The strong form of Ax3 for the system `Tpos`. -/
lemma countWord_Tpos_bound (hwd : ∀ n : ℕ, 1 ≤ n → 1 ≤ stepZ j b n) (hj : 1 ≤ j)
    (hb : ∀ r : ZMod (2 ^ j), r.val % 2 = 1 → Odd (b r))
    (hnd : 2 ≤ j → ∀ r r' : ℕ, r < 2 ^ (j + 1) → r' < 2 ^ (j + 1) →
      r % 2 = 1 → r' % 2 = 1 →
      stepZ j b r ≡ stepZ j b r' [ZMOD 2 ^ j] → r = r')
    (N k : ℕ) (w : Fin k → Fin 2) :
    |(countWord (Tpos hwd) (fun x : ↥pointSet => (x : ℕ)) piPos k w N : ℝ)
        - N * (2⁻¹ : ℝ) ^ k| ≤ 2 ^ j := by
  have hc : countWord (Tpos hwd) (fun x : ↥pointSet => (x : ℕ)) piPos k w N =
      ((Finset.Ico 1 (N + 1)).filter (fun n : ℕ => V j b k (n : ℤ) = w)).card := by
    unfold countWord
    have : {x : ↥pointSet | (x : ℕ) ≤ N ∧ itinerary (Tpos hwd) piPos k x = w} =
        {x : ↥pointSet | (fun n : ℕ => n ≤ N ∧ V j b k (n : ℤ) = w) x} := by
      ext x
      simp [itinerary_Tpos]
    rw [this]
    refine ncard_pointSet _ ?_ (fun n : ℕ => n ≤ N ∧ V j b k (n : ℤ) = w) ?_
    · intro n hn
      exact (Finset.mem_Ico.1 (Finset.mem_filter.1 hn).1).1
    · intro n hn
      simp only [Finset.mem_filter, Finset.mem_Ico]
      constructor
      · rintro ⟨h1, h2⟩
        exact ⟨⟨hn, by omega⟩, h2⟩
      · rintro ⟨⟨_, h1⟩, h2⟩
        exact ⟨by omega, h2⟩
  rw [hc]
  exact count_word_bound hj hb hnd k N w

instance instInfinitePointSetL33 : Infinite ↥pointSet :=
  Set.infinite_coe_iff.2
    (Set.infinite_of_injective_forall_mem (f := fun n : ℕ => n + 1)
      (fun a b h => by simpa using h) (fun n => by show 1 ≤ n + 1; omega))

/-- The Level-M system `T_b` as a member of class A. -/
noncomputable def posSystem (hL : LevelM j b) : ParitySystem ↥pointSet where
  T := Tpos hL.2.2.1
  s := fun x => (x : ℕ)
  pi := piPos
  C0 := 1
  C1 := (1 + (maxOff j b : ℝ)) / 2
  C2 := 2 ^ j + 1
  countable := inferInstance
  infinite := inferInstance
  s_pos := fun x => x.2
  C0_ge := le_refl _
  C1_ge := by
    have := one_le_maxOff (b := b) hL.1 hL.2.1
    have : (1 : ℝ) ≤ maxOff j b := by exact_mod_cast this
    linarith
  C2_ge := by
    have : (1 : ℝ) ≤ 2 ^ j := one_le_pow₀ (by norm_num)
    linarith
  ax1 := by
    intro N hN
    rw [count_pointSet]
    simp only [sub_self, abs_zero, one_mul]
    exact Real.sqrt_nonneg _
  ax2_even := by
    intro x hx
    rw [ax2_even_aux hL.2.2.1 hL.1 hL.2.1 x (by simpa using congrArg Fin.val hx)]
    simp only [sub_self, abs_zero]
    have := one_le_maxOff (b := b) hL.1 hL.2.1
    have : (1 : ℝ) ≤ maxOff j b := by exact_mod_cast this
    linarith
  ax2_odd := fun x hx =>
    ax2_odd_aux hL.2.2.1 hL.1 hL.2.1 x (by simpa using congrArg Fin.val hx)
  ax3 := by
    intro N hN k hk hk2 w
    have h1 := countWord_Tpos_bound hL.2.2.1 hL.1 hL.2.1 hL.2.2.2 N k w
    have h2 : (1 : ℝ) ≤ Real.sqrt N := by
      rw [Real.one_le_sqrt]
      exact_mod_cast (by omega : 1 ≤ N)
    have h3 : (1 : ℝ) ≤ 2 ^ j := one_le_pow₀ (by norm_num)
    have h4 : (0 : ℝ) ≤ 2 ^ j := by positivity
    calc _ ≤ (2 : ℝ) ^ j := h1
      _ ≤ (2 ^ j + 1) * 1 := by linarith
      _ ≤ (2 ^ j + 1) * Real.sqrt N := by gcongr

end System

/-- Part (a), Lemma M. -/
theorem part_a : ∀ (j : ℕ) (b : ZMod (2 ^ j) → ℤ), LevelM j b →
    ∃ S : ParitySystem ↥pointSet, IsSystemOf pointSet j b S ∧
      S.C0 = 1 ∧ S.C1 = (1 + (maxOff j b : ℝ)) / 2 ∧
      S.C2 = 2 ^ j + 1 ∧
      ∀ (N k : ℕ) (w : Fin k → Fin 2),
        |(countWord S.T S.s S.pi k w N : ℝ) - N * (2⁻¹ : ℝ) ^ k| ≤
          2 ^ j + 1 := by
  intro j b hL
  refine ⟨posSystem hL, ⟨fun _ => rfl, fun _ => rfl, fun _ => rfl⟩, rfl, rfl, rfl, ?_⟩
  intro N k w
  have h1 := countWord_Tpos_bound hL.2.2.1 hL.1 hL.2.1 hL.2.2.2 N k w
  exact le_trans h1 (by linarith)

section TMinus

/-- The map `T_minus`. -/
abbrev Tm : ℕ → ℕ := Tb 1 (fun _ => -1)

lemma Tm_eq (n : ℕ) : Tm n = if n % 2 = 0 then n / 2 else (3 * n - 1) / 2 := by
  unfold Tm Tb stepZ
  beta_reduce
  split_ifs <;> omega

lemma levelM_tminus : LevelM 1 (fun _ => -1) := by
  refine ⟨le_refl _, fun _ _ => ⟨-1, by norm_num⟩, ?_, fun h => absurd h (by norm_num)⟩
  intro n hn
  unfold stepZ
  beta_reduce
  split_ifs <;> omega

lemma iterate_mem_of_closed (l : List ℕ) (hcl : ∀ y ∈ l, Tm y ∈ l) {x : ℕ}
    (hx : x ∈ l) : ∀ m : ℕ, Tm^[m] x ∈ l := by
  intro m
  induction m with
  | zero => exact hx
  | succ m ih => rw [Function.iterate_succ_apply']; exact hcl _ ih

lemma cycle1 : IsCycle Tm [1] := by
  unfold IsCycle Tm Tb stepZ; decide +kernel

lemma cycle5 : IsCycle Tm [5, 7, 10] := by
  unfold IsCycle Tm Tb stepZ; decide +kernel

lemma cycle17 : IsCycle Tm [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34] := by
  unfold IsCycle Tm Tb stepZ; decide +kernel

lemma closed1 : ∀ y ∈ [1], Tm y ∈ [1] := by
  unfold Tm Tb stepZ; decide +kernel

lemma closed5 : ∀ y ∈ [5, 7, 10], Tm y ∈ [5, 7, 10] := by
  unfold Tm Tb stepZ; decide +kernel

lemma closed17 : ∀ y ∈ [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34],
    Tm y ∈ [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34] := by
  unfold Tm Tb stepZ; decide +kernel

lemma Tm_iter_double (m : ℕ) : ∀ i, i ≤ m → Tm^[i] (5 * 2 ^ m) = 5 * 2 ^ (m - i) := by
  intro i
  induction i with
  | zero => intro _; simp
  | succ i ih =>
    intro hi
    rw [Function.iterate_succ_apply', ih (by omega), Tm_eq]
    have : m - i = (m - (i + 1)) + 1 := by omega
    rw [this, pow_succ]
    have h2 : 5 * (2 ^ (m - (i + 1)) * 2) % 2 = 0 := by omega
    simp only [h2, ↓reduceIte]
    omega

lemma double_mem (m : ℕ) : 5 * 2 ^ m ∈ nonReachingOne Tm := by
  refine ⟨by have := Nat.one_le_two_pow (n := m); omega, ?_⟩
  intro i hi
  by_cases him : i ≤ m
  · rw [Tm_iter_double m i him] at hi
    have := Nat.one_le_two_pow (n := m - i)
    omega
  · have h1 : Tm^[i] (5 * 2 ^ m) = Tm^[i - m] 5 := by
      have := Tm_iter_double m m le_rfl
      rw [show i = (i - m) + m by omega, Function.iterate_add_apply, this]
      simp
    have h2 := iterate_mem_of_closed [5, 7, 10] closed5 (x := 5) (by simp) (i - m)
    rw [h1] at hi
    rw [hi] at h2
    simp at h2

lemma nonReachingOne_infinite : (nonReachingOne Tm).Infinite :=
  Set.infinite_of_injective_forall_mem (f := fun m : ℕ => 5 * 2 ^ m)
    (fun a b h => Nat.pow_right_injective (le_refl 2) (by simpa using h)) double_mem

lemma orbit_ne {l : List ℕ} (hcl : ∀ y ∈ l, Tm y ∈ l) {x y : ℕ} (hx : x ∈ l) (hy : y ∉ l)
    (m : ℕ) : Tm^[m] x ≠ y := fun h =>
  hy (h ▸ iterate_mem_of_closed l hcl hx m)

lemma Tpos_iter_val {j : ℕ} {b : ZMod (2 ^ j) → ℤ}
    (hwd : ∀ n : ℕ, 1 ≤ n → 1 ≤ stepZ j b n) (i : ℕ) (x : ↥pointSet) :
    (((Tpos hwd)^[i] x : ↥pointSet) : ℕ) = (Tb j b)^[i] (x : ℕ) := by
  induction i with
  | zero => rfl
  | succ i ih => rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ← ih]; rfl

/-- The points `1, 5, 17` of the point set. -/
def pt (n : ℕ) (h : 1 ≤ n) : ↥pointSet := ⟨n, h⟩

lemma witness_of (Q : ∀ X : Type, ParitySystem X → Prop)
    (hQ : Q ↥pointSet (posSystem levelM_tminus)) : Witness Q := by
  have hwd := levelM_tminus.2.2.1
  set x : Fin 3 → ↥pointSet :=
    ![pt 1 (by norm_num), pt 5 (by norm_num), pt 17 (by norm_num)] with hx
  have hper : ∀ i, IsPeriodicPt (posSystem levelM_tminus).T (x i) := by
    intro i
    fin_cases i
    · refine ⟨1, le_refl _, Subtype.ext ?_⟩
      show (((Tpos hwd)^[1] (pt 1 (by norm_num)) : ↥pointSet) : ℕ) = 1
      rw [Tpos_iter_val]
      change Tm^[1] 1 = 1
      unfold Tm Tb stepZ; decide +kernel
    · refine ⟨3, by norm_num, Subtype.ext ?_⟩
      show (((Tpos hwd)^[3] (pt 5 (by norm_num)) : ↥pointSet) : ℕ) = 5
      rw [Tpos_iter_val]
      change Tm^[3] 5 = 5
      unfold Tm Tb stepZ; decide +kernel
    · refine ⟨11, by norm_num, Subtype.ext ?_⟩
      show (((Tpos hwd)^[11] (pt 17 (by norm_num)) : ↥pointSet) : ℕ) = 17
      rw [Tpos_iter_val]
      change Tm^[11] 17 = 17
      unfold Tm Tb stepZ; decide +kernel
  have hdis : ∀ i j, i ≠ j → ∀ m : ℕ, (posSystem levelM_tminus).T^[m] (x i) ≠ x j := by
    intro i j hij m h
    have h2 : (((Tpos hwd)^[m] (x i) : ↥pointSet) : ℕ) = (x j : ℕ) := congrArg Subtype.val h
    rw [Tpos_iter_val] at h2
    fin_cases i <;> fin_cases j
    · exact hij rfl
    · exact orbit_ne closed1 (x := 1) (y := 5) (by simp) (by simp) m h2
    · exact orbit_ne closed1 (x := 1) (y := 17) (by simp) (by simp) m h2
    · exact orbit_ne closed5 (x := 5) (y := 1) (by simp) (by simp) m h2
    · exact hij rfl
    · exact orbit_ne closed5 (x := 5) (y := 17) (by simp) (by simp) m h2
    · exact orbit_ne closed17 (x := 17) (y := 1) (by simp) (by simp) m h2
    · exact orbit_ne closed17 (x := 17) (y := 5) (by simp) (by simp) m h2
    · exact hij rfl
  refine ⟨pointSet, subset_rfl, show 1 ≤ 1 from le_refl _, posSystem levelM_tminus,
    ⟨fun _ => rfl, fun _ => rfl, fun _ => rfl⟩, hQ, ?_, ⟨x, hper, hdis⟩, ?_⟩
  · exact nonReachingOne_infinite.mono (fun x hx => ⟨hx, hx.1⟩)
  · intro hu
    obtain ⟨m, hm⟩ := hu (x 0) (x 1) (hper 0) (hper 1)
    exact hdis 0 1 (by decide) m hm

/-- Part (b), the 3n-1 witness. -/
theorem part_b : LevelM 1 (fun _ => -1) ∧
    IsCycle (Tb 1 (fun _ => -1)) [1] ∧
    IsCycle (Tb 1 (fun _ => -1)) [5, 7, 10] ∧
    IsCycle (Tb 1 (fun _ => -1))
      [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34] ∧
    (∀ x ∈ [1], x ∉ [5, 7, 10]) ∧
    (∀ x ∈ [1], x ∉ [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]) ∧
    (∀ x ∈ [5, 7, 10], x ∉ [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]) ∧
    (nonReachingOne (Tb 1 (fun _ => -1))).Infinite ∧
    (∀ m : ℕ, 5 * 2 ^ m ∈ nonReachingOne (Tb 1 (fun _ => -1))) :=
  ⟨levelM_tminus, cycle1, cycle5, cycle17, by decide, by decide, by decide,
    nonReachingOne_infinite, double_mem⟩

end TMinus

/-- Part (c), the no-go consequence. -/
theorem part_c :
    (∀ Q : (∀ X : Type, ParitySystem X → Prop), (∀ X S, Q X S) → Witness Q) ∧
      Witness (fun _ S => Stats S) :=
  ⟨fun Q hQ => witness_of Q (hQ _ _),
    witness_of _ (Collatz.L32.claim _ (posSystem levelM_tminus))⟩

/-- The claim: Lemma M, the T_minus witness and the no-go consequence. -/
theorem claim : statement :=
  ⟨part_a, part_b, part_c⟩

end Collatz.L33
