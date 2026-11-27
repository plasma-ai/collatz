/-
Collatz/SpinePotential/L607_TransducerCarrySustainability/Factors.lean --
claim L607, N10-N13: the realized short-factor bans and the
through-length-12 corollary.

Each ban runs N9's phase recurrence (`phaseEngine_holds`) along the
occurrence into a rational certificate (`256/243`, `2187/2048`,
`531441/524288`, `2^27/3^17`, and `32/27` for `11`), contradicted at the
stated output heights. Below the fence the height recurrence
`e_i ≤ e_(i+1) + delta_(i+1)` bounds the starting source, and the
remaining sources are replayed by a computable twin of the pass
enumeration (`facRunC`, `facAvoidC`, `facPassC`), which carries the
class start `n_(ell x)` so that N2 decides each offset with one
comparison; the sweeps are kernel-decided (`decide +kernel`, the
`1221221221` sweep in ten chunks). The corollary reduces a non-Sturmian
word of length at most 12 to one of the five minimal forbidden factors,
and certifies the thirteen Sturmian words of length 12 by rational
intercepts against `306/179 < beta < 359/210`.
-/
import Collatz.SpinePotential.L607_TransducerCarrySustainability.Fence

namespace Collatz.L607

open Filter

/-! ### Pass-word bookkeeping -/

/-- The pass word peels its first offset. -/
theorem facPassWord_succ (n i m : ℕ) :
    afsPassWord n i (m + 1) = afsPassOffset n i :: afsPassWord n (i + 1) m := by
  simp only [afsPassWord, List.range_succ_eq_map, List.map_cons, List.map_map, Nat.add_zero]
  congr 1
  refine List.map_congr_left fun j _ => ?_
  simp only [Function.comp_apply, Nat.succ_eq_add_one]
  congr 1
  omega

/-- The letters of a pass word are the pass offsets. -/
theorem facPassWord_getD {n i m : ℕ} {w : List ℕ} (h : afsPassWord n i m = w) {t : ℕ}
    (ht : t < m) : afsPassOffset n (i + t) = w.getD t 0 := by
  subst h
  simp [afsPassWord, ht]

/-- A factor of a pass word is the pass word read from its own start. -/
theorem facPassWord_infix {n i m : ℕ} {u : List ℕ} (h : u <:+: afsPassWord n i m) :
    ∃ p, p + u.length ≤ m ∧ afsPassWord n (i + p) u.length = u := by
  obtain ⟨s, t, hst⟩ := h
  have hlen := congrArg List.length hst
  simp only [List.length_append, afsPassWord, List.length_map, List.length_range] at hlen
  refine ⟨s.length, by omega, ?_⟩
  apply List.ext_getElem (by simp [afsPassWord])
  intro j hj1 hj2
  have := congrArg (fun l => l[s.length + j]?) hst
  simp only [List.append_assoc, List.getElem?_append_right (Nat.le_add_right _ _),
    Nat.add_sub_cancel_left] at this
  rw [List.getElem?_append_left (by simpa [afsPassWord] using hj1)] at this
  simp only [afsPassWord, List.getElem_map, List.getElem_range] at this ⊢
  simp [List.getElem?_range (show s.length + j < m by
    simp [afsPassWord] at hj1; omega)] at this
  rw [← Nat.add_assoc] at this
  exact (Option.some.inj ((List.getElem?_eq_getElem hj2).symm.trans this)).symm

/-- An even source's orbit passes at time 0. -/
theorem facPassTime_zero {x : ℕ} (hx : x % 2 = 0) (hx2 : 2 ≤ x) : afsPassTime x 0 = 0 := by
  obtain ⟨k, hk⟩ := exists_afsPassTime_eq (n := x) (t := 0) (by omega) (by simpa using hx)
  have := (afsPassTime_strictMono (n := x) (by omega)).monotone (Nat.zero_le k)
  omega

/-- An even source is its own orbit's first pass. -/
theorem facPassSource_zero {x : ℕ} (hx : x % 2 = 0) (hx2 : 2 ≤ x) : afsPassSource x 0 = x := by
  simp [afsPassSource, facPassTime_zero hx hx2]

/-! ### The height recurrence -/

/-- The height recurrence `e_i ≤ e_(i+1) + delta_(i+1)` (the odd run only raises). -/
theorem facHalfLen_step {n : ℕ} (hn : 1 ≤ n) (i : ℕ) :
    afsLen (afsPassHalf n i) ≤ afsLen (afsPassHalf n (i + 1)) + afsPassOffset n (i + 1) := by
  have h1 := afsLen_afsPassSource_succ hn i
  have h2 := afsOffset_add_afsLen_half (afsPassSource_even hn (i + 1))
  simp only [afsPassOffset, afsPassHalf] at *
  omega

/-- A height bound is a value bound. -/
theorem facLt_of_afsLen_le {x K N : ℕ} (h : afsLen x ≤ K) (hN : afsLen N = K + 1) : x < N := by
  by_contra hc
  have := afsLen_mono (not_lt.mp hc)
  omega

/-! ### The computable replay -/

/-- `n_(k-1) = ⌊2 n_k / 3⌋` for `k ≥ 1`. -/
theorem facClassStart_pred {K : ℕ} (hK : 1 ≤ K) :
    afsClassStart (K - 1) = 2 * afsClassStart K / 3 := by
  obtain ⟨J, rfl⟩ : ∃ J, K = J + 1 := ⟨K - 1, by omega⟩
  rcases Nat.eq_zero_or_pos J with rfl | hJ
  · rfl
  · rw [afsClassStart_succ hJ, Nat.add_sub_cancel]
    omega

/-- The offset of an even source `x` from its class start `c = n_(ell x)` (N2). -/
def facOffC (x c : ℕ) : ℕ :=
  if 2 * (2 * c / 3) ≤ x then 1 else 2

/-- The class start of `x / 2`, from the class start `c` of `x`. -/
def facHalfC (x c : ℕ) : ℕ :=
  if 2 * (2 * c / 3) ≤ x then 2 * c / 3 else 2 * (2 * c / 3) / 3

/-- The odd run from `z` (class start `c`) to the next even value, with its class start. -/
def facRunC : ℕ → ℕ → ℕ → Option (ℕ × ℕ)
  | 0, _, _ => none
  | f + 1, z, c =>
      if z % 2 = 0 then some (z, c) else facRunC f ((3 * z + 1) / 2) ((3 * c + 1) / 2)

/-- `true` certifies that the passes from source `x` (class start `c`) do not read `w`. -/
def facAvoidC : List ℕ → ℕ → ℕ → Bool
  | [], _, _ => false
  | a :: w, x, c =>
      if facOffC x c = a then
        match facRunC 100 (x / 2) (facHalfC x c) with
        | none => false
        | some (x', c') => facAvoidC w x' c'
      else true

/-- The first `m` passes from source `x` (class start `c`): offsets and output heights. -/
def facPassC : ℕ → ℕ → ℕ → Option (List (ℕ × ℕ))
  | 0, _, _ => some []
  | m + 1, x, c =>
      match facRunC 100 (x / 2) (facHalfC x c) with
      | none => none
      | some (x', c') => (facPassC m x' c').map ((facOffC x c, afsLen (x / 2)) :: ·)

/-- Checks `p` on the even values `x, x + 2, ...` (`m` of them), carrying the class start. -/
def facSweepUp (p : ℕ → ℕ → Bool) : ℕ → ℕ → ℕ → Bool
  | 0, _, _ => true
  | m + 1, x, c =>
      if (3 * c + 1) / 2 ≤ x then
        (decide (x < (3 * ((3 * c + 1) / 2) + 1) / 2) && p x ((3 * c + 1) / 2)) &&
          facSweepUp p m (x + 2) ((3 * c + 1) / 2)
      else p x c && facSweepUp p m (x + 2) c

/-- The twin's offset and half class start are N2's offset and `n_(ell(x/2))`. -/
theorem facOffC_eq {x : ℕ} (hx : x % 2 = 0) (hx2 : 2 ≤ x) :
    facOffC x (afsClassStart (afsLen x)) = afsOffset x ∧
      facHalfC x (afsClassStart (afsLen x)) = afsClassStart (afsLen (x / 2)) := by
  have hK : 1 ≤ afsLen x := one_le_afsLen (by omega)
  have hp := facClassStart_pred hK
  have hcrit := afsOffset_eq_one_iff hx hx2
  have hmem := afsOffset_mem hx hx2
  have hadd := afsOffset_add_afsLen_half hx
  unfold facOffC facHalfC
  rw [← hp]
  by_cases h : 2 * afsClassStart (afsLen x - 1) ≤ x
  · simp only [h, ↓reduceIte]
    refine ⟨(hcrit.2 h).symm, ?_⟩
    have := hcrit.2 h
    congr 1
    omega
  · have h2 : afsOffset x = 2 := by
      rcases hmem with h1 | h2
      · exact absurd (hcrit.1 h1) h
      · exact h2
    simp only [h, ↓reduceIte]
    rw [← facClassStart_pred (by omega : 1 ≤ afsLen x - 1)]
    refine ⟨h2.symm, ?_⟩
    congr 1
    omega

/-- The odd run reaches the first even value of the orbit, with its class start. -/
theorem facRunC_spec : ∀ (f z c x' c' : ℕ), 1 ≤ z → c = afsClassStart (afsLen z) →
    facRunC f z c = some (x', c') →
    (∃ h, collatzT^[h] z = x' ∧ x' % 2 = 0 ∧ ∀ j < h, collatzT^[j] z % 2 = 1) ∧
      c' = afsClassStart (afsLen x')
  | 0, _, _, _, _, _, _, h => by simp [facRunC] at h
  | f + 1, z, c, x', c', hz, hc, h => by
      rw [facRunC] at h
      split_ifs at h with hpar
      · simp only [Option.some.injEq, Prod.mk.injEq] at h
        obtain ⟨rfl, rfl⟩ := h
        exact ⟨⟨0, rfl, hpar, fun j hj => absurd hj (Nat.not_lt_zero j)⟩, hc⟩
      · have hodd : z % 2 = 1 := by omega
        have hT : collatzT z = (3 * z + 1) / 2 := by simp [collatzT, hpar]
        have hlen := afsLen_collatzT_of_odd hodd
        obtain ⟨⟨k, hk, hev, hk2⟩, hc'⟩ := facRunC_spec f _ _ x' c' (by omega)
          (by rw [← hT, hlen, afsClassStart_succ (one_le_afsLen hz), hc]) h
        refine ⟨⟨k + 1, ?_, hev, ?_⟩, hc'⟩
        · rw [Function.iterate_succ_apply, hT, hk]
        · intro j hj
          cases j with
          | zero => simpa using hodd
          | succ j =>
              rw [Function.iterate_succ_apply, hT]
              exact hk2 j (by omega)

/-- From pass `i`'s output, the odd run lands on the next even source. -/
theorem facRunC_pass {n : ℕ} (hn : 1 ≤ n) (i : ℕ) {f x' c' : ℕ}
    (h : facRunC f (afsPassSource n i / 2) (afsClassStart (afsLen (afsPassSource n i / 2))) =
      some (x', c')) :
    x' = afsPassSource n (i + 1) ∧ c' = afsClassStart (afsLen x') := by
  have hy : afsPassHalf n i = afsPassSource n i / 2 := rfl
  obtain ⟨⟨k, hk, hev, hodd⟩, hc'⟩ :=
    facRunC_spec f _ _ x' c' (hy ▸ one_le_afsPassHalf hn i) rfl h
  refine ⟨?_, hc'⟩
  have hs := afsPassSource_succ hn i
  rw [hy] at hs
  rcases lt_trichotomy k (afsPassRun n i) with hlt | heq | hgt
  · have := afsPassRun_odd hn i k hlt
    rw [hy, hk] at this
    omega
  · rw [hs, ← heq, hk]
  · have := hodd _ hgt
    rw [← hs, afsPassSource_even hn (i + 1)] at this
    omega

/-- A `true` avoidance check rules out the word at that pass. -/
theorem facAvoidC_spec {n : ℕ} (hn : 1 ≤ n) : ∀ (w : List ℕ) (i : ℕ),
    facAvoidC w (afsPassSource n i) (afsClassStart (afsLen (afsPassSource n i))) = true →
      afsPassWord n i w.length ≠ w
  | [], _, h => by simp [facAvoidC] at h
  | a :: w, i, h => by
      obtain ⟨hoff, hhalf⟩ := facOffC_eq (afsPassSource_even hn i) (two_le_afsPassSource hn i)
      rw [List.length_cons, facPassWord_succ]
      rw [facAvoidC, hoff, hhalf] at h
      split_ifs at h with ha
      · split at h
        · simp at h
        · rename_i x' c' hrun
          obtain ⟨rfl, rfl⟩ := facRunC_pass hn i hrun
          intro hc
          exact facAvoidC_spec hn w (i + 1) h (List.cons.inj hc).2
      · intro hc
        exact ha (List.cons.inj hc).1

/-- The full replay returns the pass offsets and output heights. -/
theorem facPassC_spec {n : ℕ} (hn : 1 ≤ n) : ∀ (m i : ℕ) (L : List (ℕ × ℕ)),
    facPassC m (afsPassSource n i) (afsClassStart (afsLen (afsPassSource n i))) = some L →
      L = (List.range m).map fun j => (afsPassOffset n (i + j), afsLen (afsPassHalf n (i + j)))
  | 0, _, L, h => by simp [facPassC] at h; simp [h]
  | m + 1, i, L, h => by
      obtain ⟨hoff, hhalf⟩ := facOffC_eq (afsPassSource_even hn i) (two_le_afsPassSource hn i)
      rw [facPassC, hoff, hhalf] at h
      split at h
      · simp at h
      · rename_i x' c' hrun
        obtain ⟨rfl, rfl⟩ := facRunC_pass hn i hrun
        obtain ⟨L', hL', rfl⟩ := Option.map_eq_some_iff.mp h
        rw [facPassC_spec hn m (i + 1) L' hL', List.range_succ_eq_map, List.map_cons,
          List.map_map]
        simp only [Nat.add_zero, afsPassOffset, afsPassHalf]
        congr 1
        refine List.map_congr_left fun j _ => ?_
        simp only [Function.comp_apply, Nat.succ_eq_add_one]
        rw [show i + 1 + j = i + (j + 1) by omega]

/-- A passing sweep checks every even value with its true class start. -/
theorem facSweepUp_spec (p : ℕ → ℕ → Bool) : ∀ (m x K : ℕ), 1 ≤ K → afsClassStart K ≤ x →
    facSweepUp p m x (afsClassStart K) = true →
      ∀ j < m, p (x + 2 * j) (afsClassStart (afsLen (x + 2 * j))) = true
  | 0, _, _, _, _, _, j, hj => absurd hj (Nat.not_lt_zero j)
  | m + 1, x, K, hK, hx, h, j, hj => by
      have hs1 := afsClassStart_succ hK
      have hs2 := afsClassStart_succ (by omega : 1 ≤ K + 1)
      rw [facSweepUp] at h
      split_ifs at h with hup
      · simp only [Bool.and_eq_true, decide_eq_true_eq] at h
        obtain ⟨⟨hlt, hp⟩, hrest⟩ := h
        rw [← hs1] at hlt hp hrest
        rw [← hs2] at hlt
        cases j with
        | zero =>
            have : afsLen x = K + 1 := (afsLen_eq_iff x (K + 1)).2 ⟨by rw [hs1]; exact hup, hlt⟩
            simpa [this] using hp
        | succ j =>
            have := facSweepUp_spec p m (x + 2) (K + 1) (by omega) (by rw [hs1]; omega) hrest j
              (by omega)
            rwa [show x + 2 + 2 * j = x + 2 * (j + 1) by omega] at this
      · simp only [Bool.and_eq_true] at h
        obtain ⟨hp, hrest⟩ := h
        cases j with
        | zero =>
            have : afsLen x = K := (afsLen_eq_iff x K).2 ⟨hx, by rw [hs1]; omega⟩
            simpa [this] using hp
        | succ j =>
            have := facSweepUp_spec p m (x + 2) K hK (by omega) hrest j (by omega)
            rwa [show x + 2 + 2 * j = x + 2 * (j + 1) by omega] at this

/-! ### The certificates -/

/-- `a beta - b = log_r(2^a / r^b)`. -/
theorem facBeta_mul_sub (a b : ℕ) :
    (a : ℝ) * afsBeta - b = Real.logb (3 / 2) (2 ^ a / (3 / 2) ^ b) := by
  rw [Real.logb_div (by positivity) (by positivity), Real.logb_pow, Real.logb_pow,
    Real.logb_self_eq_one (by norm_num), afsBeta]
  ring

/-- `K eps_H ≤ a beta - b` from `(1 + 1/n_H)^K ≤ 2^a / r^b`. -/
theorem facEps_mul_le {H N K a b : ℕ} (hH : afsClassStart H = N) (hN : 0 < N)
    (h : ((1 : ℝ) + 1 / N) ^ K ≤ 2 ^ a / (3 / 2) ^ b) :
    (K : ℝ) * afsEps H ≤ a * afsBeta - b := by
  rw [facBeta_mul_sub, afsEps, hH, ← Real.logb_pow]
  exact Real.logb_le_logb_of_le (by norm_num) (by positivity) h

/-- `log_r(1 + 1/x) ≤ b - a beta` for `x ≥ N` from `1 + 1/N ≤ r^b / 2^a`. -/
theorem facLog_le_sub {x N a b : ℕ} (hN : 0 < N) (hx : N ≤ x)
    (h : (1 : ℝ) + 1 / N ≤ (3 / 2) ^ b / 2 ^ a) :
    Real.logb (3 / 2) (1 + 1 / (x : ℝ)) ≤ b - a * afsBeta := by
  rw [show (b : ℝ) - a * afsBeta = -((a : ℝ) * afsBeta - b) by ring, facBeta_mul_sub,
    ← Real.logb_inv, inv_div]
  have hN' : (0 : ℝ) < N := by exact_mod_cast hN
  have hx' : (N : ℝ) ≤ x := by exact_mod_cast hx
  refine Real.logb_le_logb_of_le (by norm_num) (by positivity) (le_trans ?_ h)
  gcongr

/-- The phase step (N9.2) at pass `i + t` of an occurrence of `w` at pass `i`. -/
theorem facPhase_step {n i m : ℕ} (hn : 1 ≤ n) {w : List ℕ} (hw : afsPassWord n i m = w)
    {t : ℕ} (ht : t < m) :
    afsPhase n (i + (t + 1)) =
        afsPhase n (i + t) + ((w.getD t 0 : ℕ) : ℝ) - afsBeta + afsDrift n (i + t) ∧
      0 ≤ afsDrift n (i + t) := by
  obtain ⟨-, -, -, hp, hd, -⟩ := phaseEngine_holds.2 n hn (i + t)
  rw [← facPassWord_getD hw ht]
  exact ⟨hp, hd⟩

/-- The error caps of N9 at output height at least `H`. -/
theorem facPhase_cap {n i H : ℕ} (hn : 1 ≤ n) (hH : 1 ≤ H)
    (he : H ≤ afsLen (afsPassHalf n i)) :
    afsDrift n i ≤ afsEps H ∧ Real.logb (3 / 2) (1 + 1 / (afsPassHalf n i : ℝ)) ≤ afsEps H :=
  have c := (phaseEngine_holds.2 n hn i).2.2.2.2.2.2.2.2.2 H hH he
  ⟨c.2.2, c.1⟩

/-- The `11` fence: no occurrence has both outputs at height at least 6. -/
theorem fac11_fence {n i : ℕ} (hn : 1 ≤ n) (hw : afsPassWord n i 2 = [1, 1]) :
    ∃ j < 2, afsLen (afsPassHalf n (i + j)) < 6 := by
  by_contra hcon
  simp only [not_exists, not_and, not_lt] at hcon
  have pe := phaseEngine_holds.2 n hn
  have d1 := facPassWord_getD hw (t := 1) (by norm_num)
  obtain ⟨s0, -⟩ := facPhase_step hn hw (t := 0) (by norm_num)
  have k0 := facPhase_cap hn (by norm_num) (hcon 0 (by norm_num))
  have k1 := facPhase_cap hn (by norm_num) (hcon 1 (by norm_num))
  norm_num at d1 s0
  simp only [Nat.add_zero] at k0
  have q0 := (pe i).2.2.2.2.2.1
  have l1 := (pe (i + 1)).2.2.2.2.2.2.2.2.1 d1
  have heps := facEps_mul_le (H := 6) (N := 12) (K := 2) (a := 2) (b := 3) (by decide) (by norm_num)
    (by norm_num)
  push_cast at heps
  unfold afsCut at l1
  linarith [k0.1, k1.2]

/-- The `121` certificate: no occurrence has all three outputs at height at least 10. -/
theorem fac121_fence {n i : ℕ} (hn : 1 ≤ n) (hw : afsPassWord n i 3 = [1, 2, 1]) :
    ∃ j < 3, afsLen (afsPassHalf n (i + j)) < 10 := by
  by_contra hcon
  simp only [not_exists, not_and, not_lt] at hcon
  have pe := phaseEngine_holds.2 n hn
  have d2 := facPassWord_getD hw (t := 2) (by norm_num)
  obtain ⟨s0, -⟩ := facPhase_step hn hw (t := 0) (by norm_num)
  obtain ⟨s1, -⟩ := facPhase_step hn hw (t := 1) (by norm_num)
  have k0 := facPhase_cap hn (by norm_num) (hcon 0 (by norm_num))
  have k1 := facPhase_cap hn (by norm_num) (hcon 1 (by norm_num))
  have k2 := facPhase_cap hn (by norm_num) (hcon 2 (by norm_num))
  norm_num at d2 s0 s1
  simp only [Nat.add_zero] at k0
  have q0 := (pe i).2.2.2.2.2.1
  have l2 := (pe (i + 2)).2.2.2.2.2.2.2.2.1 d2
  have heps := facEps_mul_le (H := 10) (N := 62) (K := 3) (a := 3) (b := 5) (by decide)
    (by norm_num) (by norm_num)
  push_cast at heps
  unfold afsCut at l2
  linarith [k0.1, k1.1, k2.2]

/-- The `2222` certificate: an occurrence starts at a source below `n_7 = 18`. -/
theorem fac2222_lt {n i : ℕ} (hn : 1 ≤ n) (hw : afsPassWord n i 4 = [2, 2, 2, 2]) :
    afsPassSource n i < 18 := by
  by_contra hcon
  have pe := phaseEngine_holds.2 n hn
  have d3 := facPassWord_getD hw (t := 3) (by norm_num)
  obtain ⟨s0, z0⟩ := facPhase_step hn hw (t := 0) (by norm_num)
  obtain ⟨s1, z1⟩ := facPhase_step hn hw (t := 1) (by norm_num)
  obtain ⟨s2, z2⟩ := facPhase_step hn hw (t := 2) (by norm_num)
  norm_num at d3 s0 s1 s2 z0
  have g0 := (pe i).2.2.2.2.2.2.1
  have u3 := (pe (i + 3)).2.2.2.2.2.2.2.1 d3
  have hL := facLog_le_sub (x := afsPassSource n i) (N := 18) (a := 4) (b := 7) (by norm_num)
    (by omega) (by norm_num)
  push_cast at hL
  unfold afsCut at u3
  linarith

/-- The `2221222` certificate: an occurrence starts at a source below `n_11 = 93`. -/
theorem fac2221222_lt {n i : ℕ} (hn : 1 ≤ n)
    (hw : afsPassWord n i 7 = [2, 2, 2, 1, 2, 2, 2]) : afsPassSource n i < 93 := by
  by_contra hcon
  have pe := phaseEngine_holds.2 n hn
  have d6 := facPassWord_getD hw (t := 6) (by norm_num)
  obtain ⟨s0, z0⟩ := facPhase_step hn hw (t := 0) (by norm_num)
  obtain ⟨s1, z1⟩ := facPhase_step hn hw (t := 1) (by norm_num)
  obtain ⟨s2, z2⟩ := facPhase_step hn hw (t := 2) (by norm_num)
  obtain ⟨s3, z3⟩ := facPhase_step hn hw (t := 3) (by norm_num)
  obtain ⟨s4, z4⟩ := facPhase_step hn hw (t := 4) (by norm_num)
  obtain ⟨s5, z5⟩ := facPhase_step hn hw (t := 5) (by norm_num)
  norm_num at d6 s0 s1 s2 s3 s4 s5 z0
  have g0 := (pe i).2.2.2.2.2.2.1
  have u6 := (pe (i + 6)).2.2.2.2.2.2.2.1 d6
  have hL := facLog_le_sub (x := afsPassSource n i) (N := 93) (a := 7) (b := 12) (by norm_num)
    (by omega) (by norm_num)
  push_cast at hL
  unfold afsCut at u6
  linarith

/-- The `1221221221` certificate: no occurrence has all ten outputs at height at least 14. -/
theorem fac1221_fence {n i : ℕ} (hn : 1 ≤ n)
    (hw : afsPassWord n i 10 = [1, 2, 2, 1, 2, 2, 1, 2, 2, 1]) :
    ∃ j < 10, afsLen (afsPassHalf n (i + j)) < 14 := by
  by_contra hcon
  simp only [not_exists, not_and, not_lt] at hcon
  have pe := phaseEngine_holds.2 n hn
  have d9 := facPassWord_getD hw (t := 9) (by norm_num)
  obtain ⟨s0, -⟩ := facPhase_step hn hw (t := 0) (by norm_num)
  obtain ⟨s1, -⟩ := facPhase_step hn hw (t := 1) (by norm_num)
  obtain ⟨s2, -⟩ := facPhase_step hn hw (t := 2) (by norm_num)
  obtain ⟨s3, -⟩ := facPhase_step hn hw (t := 3) (by norm_num)
  obtain ⟨s4, -⟩ := facPhase_step hn hw (t := 4) (by norm_num)
  obtain ⟨s5, -⟩ := facPhase_step hn hw (t := 5) (by norm_num)
  obtain ⟨s6, -⟩ := facPhase_step hn hw (t := 6) (by norm_num)
  obtain ⟨s7, -⟩ := facPhase_step hn hw (t := 7) (by norm_num)
  obtain ⟨s8, -⟩ := facPhase_step hn hw (t := 8) (by norm_num)
  have k0 := facPhase_cap hn (by norm_num) (hcon 0 (by norm_num))
  have k1 := facPhase_cap hn (by norm_num) (hcon 1 (by norm_num))
  have k2 := facPhase_cap hn (by norm_num) (hcon 2 (by norm_num))
  have k3 := facPhase_cap hn (by norm_num) (hcon 3 (by norm_num))
  have k4 := facPhase_cap hn (by norm_num) (hcon 4 (by norm_num))
  have k5 := facPhase_cap hn (by norm_num) (hcon 5 (by norm_num))
  have k6 := facPhase_cap hn (by norm_num) (hcon 6 (by norm_num))
  have k7 := facPhase_cap hn (by norm_num) (hcon 7 (by norm_num))
  have k8 := facPhase_cap hn (by norm_num) (hcon 8 (by norm_num))
  have k9 := facPhase_cap hn (by norm_num) (hcon 9 (by norm_num))
  norm_num at d9 s0 s1 s2 s3 s4 s5 s6 s7 s8
  simp only [Nat.add_zero] at k0
  have q0 := (pe i).2.2.2.2.2.1
  have l9 := (pe (i + 9)).2.2.2.2.2.2.2.2.1 d9
  have heps := facEps_mul_le (H := 14) (N := 315) (K := 10) (a := 10) (b := 17) (by decide)
    (by norm_num) (by norm_num)
  push_cast at heps
  unfold afsCut at l9
  linarith [k0.1, k1.1, k2.1, k3.1, k4.1, k5.1, k6.1, k7.1, k8.1, k9.2]

/-! ### Replays -/

/-- A sweep from `x0` covers every even `x` in its range. -/
theorem facSweep_at {p : ℕ → ℕ → Bool} {m x0 K x : ℕ} (hK : 1 ≤ K) (hc : afsClassStart K ≤ x0)
    (h : facSweepUp p m x0 (afsClassStart K) = true) (hx : x % 2 = 0) (hx0 : x0 % 2 = 0)
    (hlo : x0 ≤ x) (hhi : x < x0 + 2 * m) : p x (afsClassStart (afsLen x)) = true := by
  have := facSweepUp_spec p m x0 K hK hc h ((x - x0) / 2) (by omega)
  rwa [show x0 + 2 * ((x - x0) / 2) = x by omega] at this

/-- The sweep test: the passes from `x` avoid `w`, or `x` is a listed source. -/
def facTest (w hits : List ℕ) (x c : ℕ) : Bool :=
  facAvoidC w x c || hits.contains x

/-- A sweep test with no listed sources rules the word out. -/
theorem facTest_avoid {n i : ℕ} (hn : 1 ≤ n) {w : List ℕ}
    (h : facTest w [] (afsPassSource n i) (afsClassStart (afsLen (afsPassSource n i))) = true) :
    afsPassWord n i w.length ≠ w :=
  facAvoidC_spec hn w i (by simpa [facTest] using h)

/-- A source beginning the word passes its sweep test only as a listed source. -/
theorem facTest_mem {w hits : List ℕ} {x : ℕ} (hx : x % 2 = 0) (hx2 : 2 ≤ x)
    (h : facTest w hits x (afsClassStart (afsLen x)) = true)
    (hw : afsPassWord x 0 w.length = w) : x ∈ hits := by
  simp only [facTest, Bool.or_eq_true, List.contains_iff_mem] at h
  rcases h with h | h
  · exact absurd hw (facAvoidC_spec (n := x) (by omega) w 0
      (by rw [facPassSource_zero hx hx2]; exact h))
  · exact h

/-- `true` certifies that the first `m` passes from `x` read `w` and that some output has
height at most `H`. -/
def facReplay (m x : ℕ) (w : List ℕ) (H : ℕ) : Bool :=
  x % 2 == 0 && 2 ≤ x &&
    match facPassC m x (afsClassStart (afsLen x)) with
    | none => false
    | some L => L.map Prod.fst == w && L.any fun p => decide (p.2 ≤ H)

/-- A passing replay gives the source's word and a low output. -/
theorem facReplay_spec {m x H : ℕ} {w : List ℕ} (h : facReplay m x w H = true) :
    x % 2 = 0 ∧ 2 ≤ x ∧ afsPassWord x 0 m = w ∧ ∃ j < m, afsLen (afsPassHalf x j) ≤ H := by
  unfold facReplay at h
  simp only [Bool.and_eq_true, beq_iff_eq, decide_eq_true_eq] at h
  obtain ⟨⟨hx, hx2⟩, h⟩ := h
  refine ⟨hx, hx2, ?_⟩
  split at h
  · simp at h
  · rename_i L hL
    rw [← facPassSource_zero hx hx2] at hL
    have hL' := facPassC_spec (n := x) (by omega) m 0 L hL
    simp only [Bool.and_eq_true, beq_iff_eq, List.any_eq_true, decide_eq_true_eq] at h
    obtain ⟨hw, p, hp, hpH⟩ := h
    subst hL'
    refine ⟨?_, ?_⟩
    · rw [← hw]
      simp [afsPassWord, List.map_map, Function.comp_def]
    · simp only [List.mem_map, List.mem_range, Nat.zero_add] at hp
      obtain ⟨j, hj, rfl⟩ := hp
      exact ⟨j, hj, hpH⟩

/-! ### N10: the `121` fence and its source set -/

/-- The `121` sources (N10). -/
def fac121Hits : List ℕ := [6, 10, 16, 24, 26, 40]

/-- Every even source below `n_14 = 315` avoids `121` or is listed. -/
theorem fac121_sweep :
    facSweepUp (facTest [1, 2, 1] fac121Hits) 157 2 (afsClassStart 2) = true := by
  decide +kernel

/-- The six `121` sources, replayed. -/
theorem fac121_replay : fac121Hits.all (fun x => facReplay 3 x [1, 2, 1] 4) = true := by
  decide +kernel

/-- A `121` occurrence at pass 0 starts below `n_14 = 315`. -/
theorem fac121_source_lt {x : ℕ} (hx : x % 2 = 0) (hx2 : 2 ≤ x)
    (hw : afsPassWord x 0 3 = [1, 2, 1]) : x < 315 := by
  have hn : 1 ≤ x := by omega
  obtain ⟨j, hj, he⟩ := fac121_fence hn hw
  have s0 : afsLen (afsPassHalf x 0) ≤ afsLen (afsPassHalf x 1) +
      afsPassOffset x 1 := facHalfLen_step hn 0
  have s1 : afsLen (afsPassHalf x 1) ≤ afsLen (afsPassHalf x 2) +
      afsPassOffset x 2 := facHalfLen_step hn 1
  have d0 := facPassWord_getD hw (t := 0) (by norm_num)
  have d1 := facPassWord_getD hw (t := 1) (by norm_num)
  have d2 := facPassWord_getD hw (t := 2) (by norm_num)
  norm_num at d0 d1 d2
  have hadd := afsOffset_add_afsLen_half hx
  have e0 : afsPassHalf x 0 = x / 2 := by simp [afsPassHalf, facPassSource_zero hx hx2]
  have o0 : afsPassOffset x 0 = afsOffset x := by simp [afsPassOffset, facPassSource_zero hx hx2]
  rw [e0] at s0
  rw [o0] at d0
  refine facLt_of_afsLen_le (K := 13) ?_ (by decide +kernel)
  interval_cases j <;> simp only [Nat.zero_add, e0] at he <;> omega

/-- **N10.** The `121` fence and its exact source set `{6, 10, 16, 24, 26, 40}`. -/
theorem ban121_holds : ban121 := by
  have hr := List.all_eq_true.mp fac121_replay
  refine ⟨fun n i hn hw => fac121_fence hn hw, ?_, ?_⟩
  · ext x
    simp only [Set.mem_ofPred_eq, Set.mem_insert_iff, Set.mem_singleton_iff]
    constructor
    · rintro ⟨hx, hx2, hw⟩
      have hm := facTest_mem hx hx2 (facSweep_at (K := 2) (by norm_num) (by decide +kernel)
        fac121_sweep hx (by norm_num) hx2 (by have := fac121_source_lt hx hx2 hw; omega)) hw
      simpa [fac121Hits] using hm
    · intro h
      have hx : x ∈ fac121Hits := by
        simp only [fac121Hits]
        rcases h with h | h | h | h | h | h <;> simp [h]
      obtain ⟨h1, h2, h3, -⟩ := facReplay_spec (hr x hx)
      exact ⟨h1, h2, h3⟩
  · intro x h
    have hx : x ∈ fac121Hits := by
      simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at h
      simp only [fac121Hits]; rcases h with h | h | h | h | h | h <;> simp [h]
    exact (facReplay_spec (hr x hx)).2.2.2

/-! ### N11, N12: the global bans -/

/-- No even source below `n_7 = 18` reads `2222`. -/
theorem fac2222_sweep : facSweepUp (facTest [2, 2, 2, 2] []) 8 2 (afsClassStart 2) = true := by
  decide +kernel

/-- **N11.** `2222` is globally forbidden. -/
theorem ban2222_holds : ban2222 := by
  intro n i hn hw
  have hx := afsPassSource_even hn i
  exact facTest_avoid hn (facSweep_at (K := 2) (by norm_num) (by decide +kernel) fac2222_sweep hx
    (by norm_num) (two_le_afsPassSource hn i) (by have := fac2222_lt hn hw; omega)) hw

/-- No even source below `n_11 = 93` reads `2221222`. -/
theorem fac2221222_sweep :
    facSweepUp (facTest [2, 2, 2, 1, 2, 2, 2] []) 46 2 (afsClassStart 2) = true := by
  decide +kernel

/-- **N12.** `2221222` is globally forbidden. -/
theorem ban2221222_holds : ban2221222 := by
  intro n i hn hw
  have hx := afsPassSource_even hn i
  exact facTest_avoid hn (facSweep_at (K := 2) (by norm_num) (by decide +kernel) fac2221222_sweep
    hx (by norm_num) (two_le_afsPassSource hn i) (by have := fac2221222_lt hn hw; omega)) hw

/-! ### N13: the `1221221221` fence and its sources -/

/-- The long factor `1221221221`. -/
def fac1221Word : List ℕ := [1, 2, 2, 1, 2, 2, 1, 2, 2, 1]

/-- The thirty `1221221221` sources (N13). -/
def fac1221Hits : List ℕ :=
  [306, 312, 314, 456, 458, 460, 472, 688, 692, 696, 698, 708, 1040, 1044, 1048, 1050, 1056,
    1058, 1064, 1568, 1576, 1578, 1584, 1588, 2304, 2368, 2384, 2388, 3584, 5376]

/-- Chunk 0 of the `1221221221` sweep. -/
theorem fac1221_chunk0 :
    facSweepUp (facTest fac1221Word fac1221Hits) 10369 2 (afsClassStart 2) = true := by
  decide +kernel

/-- Chunk 1 of the `1221221221` sweep. -/
theorem fac1221_chunk1 :
    facSweepUp (facTest fac1221Word fac1221Hits) 10369 20740 (afsClassStart 24) = true := by
  decide +kernel

/-- Chunk 2 of the `1221221221` sweep. -/
theorem fac1221_chunk2 :
    facSweepUp (facTest fac1221Word fac1221Hits) 10369 41478 (afsClassStart 26) = true := by
  decide +kernel

/-- Chunk 3 of the `1221221221` sweep. -/
theorem fac1221_chunk3 :
    facSweepUp (facTest fac1221Word fac1221Hits) 10369 62216 (afsClassStart 27) = true := by
  decide +kernel

/-- Chunk 4 of the `1221221221` sweep. -/
theorem fac1221_chunk4 :
    facSweepUp (facTest fac1221Word fac1221Hits) 10369 82954 (afsClassStart 27) = true := by
  decide +kernel

/-- Chunk 5 of the `1221221221` sweep. -/
theorem fac1221_chunk5 :
    facSweepUp (facTest fac1221Word fac1221Hits) 10369 103692 (afsClassStart 28) = true := by
  decide +kernel

/-- Chunk 6 of the `1221221221` sweep. -/
theorem fac1221_chunk6 :
    facSweepUp (facTest fac1221Word fac1221Hits) 10369 124430 (afsClassStart 28) = true := by
  decide +kernel

/-- Chunk 7 of the `1221221221` sweep. -/
theorem fac1221_chunk7 :
    facSweepUp (facTest fac1221Word fac1221Hits) 10369 145168 (afsClassStart 29) = true := by
  decide +kernel

/-- Chunk 8 of the `1221221221` sweep. -/
theorem fac1221_chunk8 :
    facSweepUp (facTest fac1221Word fac1221Hits) 10369 165906 (afsClassStart 29) = true := by
  decide +kernel

/-- Chunk 9 of the `1221221221` sweep. -/
theorem fac1221_chunk9 :
    facSweepUp (facTest fac1221Word fac1221Hits) 10369 186644 (afsClassStart 29) = true := by
  decide +kernel

/-- Every even source below `n_30` avoids `1221221221` or is listed. -/
theorem fac1221_sweep {x : ℕ} (hx : x % 2 = 0) (hx2 : 2 ≤ x) (hlt : x < 207381) :
    facTest fac1221Word fac1221Hits x (afsClassStart (afsLen x)) = true := by
  by_cases h0 : x < 20740
  · exact facSweep_at (K := 2) (by norm_num) (by decide +kernel) fac1221_chunk0 hx
      (by norm_num) (by omega) (by omega)
  by_cases h1 : x < 41478
  · exact facSweep_at (K := 24) (by norm_num) (by decide +kernel) fac1221_chunk1 hx
      (by norm_num) (by omega) (by omega)
  by_cases h2 : x < 62216
  · exact facSweep_at (K := 26) (by norm_num) (by decide +kernel) fac1221_chunk2 hx
      (by norm_num) (by omega) (by omega)
  by_cases h3 : x < 82954
  · exact facSweep_at (K := 27) (by norm_num) (by decide +kernel) fac1221_chunk3 hx
      (by norm_num) (by omega) (by omega)
  by_cases h4 : x < 103692
  · exact facSweep_at (K := 27) (by norm_num) (by decide +kernel) fac1221_chunk4 hx
      (by norm_num) (by omega) (by omega)
  by_cases h5 : x < 124430
  · exact facSweep_at (K := 28) (by norm_num) (by decide +kernel) fac1221_chunk5 hx
      (by norm_num) (by omega) (by omega)
  by_cases h6 : x < 145168
  · exact facSweep_at (K := 28) (by norm_num) (by decide +kernel) fac1221_chunk6 hx
      (by norm_num) (by omega) (by omega)
  by_cases h7 : x < 165906
  · exact facSweep_at (K := 29) (by norm_num) (by decide +kernel) fac1221_chunk7 hx
      (by norm_num) (by omega) (by omega)
  by_cases h8 : x < 186644
  · exact facSweep_at (K := 29) (by norm_num) (by decide +kernel) fac1221_chunk8 hx
      (by norm_num) (by omega) (by omega)
  exact facSweep_at (K := 29) (by norm_num) (by decide +kernel) fac1221_chunk9 hx
    (by norm_num) (by omega) (by omega)

/-- The thirty `1221221221` sources, replayed. -/
theorem fac1221_replay : fac1221Hits.all (fun x => facReplay 10 x fac1221Word 5) = true := by
  decide +kernel

/-- A `1221221221` occurrence at pass 0 starts below `n_30 = 207381`. -/
theorem fac1221_source_lt {x : ℕ} (hx : x % 2 = 0) (hx2 : 2 ≤ x)
    (hw : afsPassWord x 0 10 = [1, 2, 2, 1, 2, 2, 1, 2, 2, 1]) : x < 207381 := by
  have hn : 1 ≤ x := by omega
  obtain ⟨j, hj, he⟩ := fac1221_fence hn hw
  have s0 : afsLen (afsPassHalf x 0) ≤ afsLen (afsPassHalf x 1) +
      afsPassOffset x 1 := facHalfLen_step hn 0
  have s1 : afsLen (afsPassHalf x 1) ≤ afsLen (afsPassHalf x 2) +
      afsPassOffset x 2 := facHalfLen_step hn 1
  have s2 : afsLen (afsPassHalf x 2) ≤ afsLen (afsPassHalf x 3) +
      afsPassOffset x 3 := facHalfLen_step hn 2
  have s3 : afsLen (afsPassHalf x 3) ≤ afsLen (afsPassHalf x 4) +
      afsPassOffset x 4 := facHalfLen_step hn 3
  have s4 : afsLen (afsPassHalf x 4) ≤ afsLen (afsPassHalf x 5) +
      afsPassOffset x 5 := facHalfLen_step hn 4
  have s5 : afsLen (afsPassHalf x 5) ≤ afsLen (afsPassHalf x 6) +
      afsPassOffset x 6 := facHalfLen_step hn 5
  have s6 : afsLen (afsPassHalf x 6) ≤ afsLen (afsPassHalf x 7) +
      afsPassOffset x 7 := facHalfLen_step hn 6
  have s7 : afsLen (afsPassHalf x 7) ≤ afsLen (afsPassHalf x 8) +
      afsPassOffset x 8 := facHalfLen_step hn 7
  have s8 : afsLen (afsPassHalf x 8) ≤ afsLen (afsPassHalf x 9) +
      afsPassOffset x 9 := facHalfLen_step hn 8
  have d0 := facPassWord_getD hw (t := 0) (by norm_num)
  have d1 := facPassWord_getD hw (t := 1) (by norm_num)
  have d2 := facPassWord_getD hw (t := 2) (by norm_num)
  have d3 := facPassWord_getD hw (t := 3) (by norm_num)
  have d4 := facPassWord_getD hw (t := 4) (by norm_num)
  have d5 := facPassWord_getD hw (t := 5) (by norm_num)
  have d6 := facPassWord_getD hw (t := 6) (by norm_num)
  have d7 := facPassWord_getD hw (t := 7) (by norm_num)
  have d8 := facPassWord_getD hw (t := 8) (by norm_num)
  have d9 := facPassWord_getD hw (t := 9) (by norm_num)
  norm_num at d0 d1 d2 d3 d4 d5 d6 d7 d8 d9
  have hadd := afsOffset_add_afsLen_half hx
  have e0 : afsPassHalf x 0 = x / 2 := by simp [afsPassHalf, facPassSource_zero hx hx2]
  have o0 : afsPassOffset x 0 = afsOffset x := by simp [afsPassOffset, facPassSource_zero hx hx2]
  rw [e0] at s0
  rw [o0] at d0
  refine facLt_of_afsLen_le (K := 29) ?_ (by decide +kernel)
  interval_cases j <;> simp only [Nat.zero_add, e0] at he <;> omega

/-- The `1221221221` sources are exactly the listed thirty. -/
theorem fac1221_mem {x : ℕ} :
    (x % 2 = 0 ∧ 2 ≤ x ∧ afsPassWord x 0 10 = [1, 2, 2, 1, 2, 2, 1, 2, 2, 1]) ↔
      x ∈ fac1221Hits := by
  constructor
  · rintro ⟨hx, hx2, hw⟩
    exact facTest_mem hx hx2 (fac1221_sweep hx hx2 (fac1221_source_lt hx hx2 hw)) hw
  · intro h
    obtain ⟨h1, h2, h3, -⟩ := facReplay_spec (List.all_eq_true.mp fac1221_replay x h)
    exact ⟨h1, h2, h3⟩

/-! ### The Sturmian words of length 12 -/

set_option exponentiation.threshold 400 in
/-- `306/179 < beta < 359/210`, from `3^306 < 2^485` and `2^569 < 3^359`. -/
theorem facBeta_bounds : (306 / 179 : ℝ) < afsBeta ∧ afsBeta < 359 / 210 := by
  have h1 := facBeta_mul_sub 179 306
  have h2 := facBeta_mul_sub 210 359
  have p1 : 0 < Real.logb (3 / 2) (2 ^ 179 / (3 / 2) ^ 306) :=
    Real.logb_pos (by norm_num) (by norm_num)
  have p2 : Real.logb (3 / 2) (2 ^ 210 / (3 / 2) ^ 359) < 0 :=
    Real.logb_neg (by norm_num) (by positivity) (by norm_num)
  push_cast at h1 h2
  constructor <;> linarith

/-- A rational certificate that the rotation coding from intercept `φ` has letter `a` at
index `i`, valid for every `beta` in `[306/179, 359/210]`. -/
def facCodeTest (φ : ℚ) (i a : ℕ) : Bool :=
  decide (φ - i * (306 / 179) < ⌊φ - i * (359 / 210 : ℚ)⌋ + 1) &&
    if a = 1 then decide ((i + 1) * (359 / 210 : ℚ) ≤ φ - ⌊φ - i * (359 / 210 : ℚ)⌋ + 1)
    else decide (a = 2) && decide (φ - ⌊φ - i * (359 / 210 : ℚ)⌋ + 1 < (i + 1) * (306 / 179))

/-- A passing letter certificate fixes the rotation coding's letter. -/
theorem facCodeTest_spec {φ : ℚ} {i a : ℕ} (h : facCodeTest φ i a = true) :
    sturmCoding (φ : ℝ) i = a := by
  obtain ⟨hb1, hb2⟩ := facBeta_bounds
  have hi : (0 : ℝ) ≤ i := Nat.cast_nonneg i
  have hm1 : (i : ℝ) * afsBeta ≤ i * (359 / 210) := mul_le_mul_of_nonneg_left hb2.le hi
  have hm2 : (i : ℝ) * (306 / 179) ≤ i * afsBeta := mul_le_mul_of_nonneg_left hb1.le hi
  have hF1 := Int.floor_le (φ - i * (359 / 210 : ℚ))
  unfold facCodeTest at h
  generalize ⌊φ - i * (359 / 210 : ℚ)⌋ = F at h hF1
  simp only [Bool.and_eq_true, decide_eq_true_eq] at h
  obtain ⟨hF2, h⟩ := h
  have hF1' := (Rat.cast_le (K := ℝ)).mpr hF1
  have hF2' := (Rat.cast_lt (K := ℝ)).mpr hF2
  push_cast at hF1' hF2'
  have hfl : ⌊(φ : ℝ) + i * afsAlpha⌋ = F + 2 * i := by
    rw [Int.floor_eq_iff]
    push_cast
    unfold afsAlpha
    constructor <;> linarith
  have hfr : Int.fract ((φ : ℝ) + i * afsAlpha) = φ + i * afsAlpha - (F + 2 * i) := by
    rw [Int.fract, hfl]
    push_cast
    ring
  unfold sturmCoding
  rw [hfr]
  unfold afsAlpha
  split_ifs at h with ha
  · subst ha
    simp only [decide_eq_true_eq] at h
    have h' := (Rat.cast_le (K := ℝ)).mpr h
    push_cast at h'
    simp only [ite_eq_left_iff]
    intro hc
    exact absurd (by nlinarith) hc
  · simp only [Bool.and_eq_true, decide_eq_true_eq] at h
    obtain ⟨rfl, h⟩ := h
    have h' := (Rat.cast_lt (K := ℝ)).mpr h
    push_cast at h'
    simp only [ite_eq_right_iff]
    intro hc
    exact absurd hc (by nlinarith)

/-- The thirteen Sturmian words of length 12, each with a rational intercept. -/
def facW12 : List (List ℕ × ℚ) :=
  [
    ([1, 2, 2, 1, 2, 2, 1, 2, 2, 2, 1, 2], 983 / 1000),
    ([1, 2, 2, 1, 2, 2, 2, 1, 2, 2, 1, 2], 451 / 500),
    ([1, 2, 2, 2, 1, 2, 2, 1, 2, 2, 1, 2], 821 / 1000),
    ([1, 2, 2, 2, 1, 2, 2, 1, 2, 2, 2, 1], 757 / 1000),
    ([2, 1, 2, 2, 1, 2, 2, 1, 2, 2, 2, 1], 693 / 1000),
    ([2, 1, 2, 2, 1, 2, 2, 2, 1, 2, 2, 1], 153 / 250),
    ([2, 1, 2, 2, 2, 1, 2, 2, 1, 2, 2, 1], 531 / 1000),
    ([2, 1, 2, 2, 2, 1, 2, 2, 1, 2, 2, 2], 467 / 1000),
    ([2, 2, 1, 2, 2, 1, 2, 2, 1, 2, 2, 2], 201 / 500),
    ([2, 2, 1, 2, 2, 1, 2, 2, 2, 1, 2, 2], 321 / 1000),
    ([2, 2, 1, 2, 2, 2, 1, 2, 2, 1, 2, 2], 193 / 1000),
    ([2, 2, 2, 1, 2, 2, 1, 2, 2, 1, 2, 2], 14 / 125),
    ([2, 2, 2, 1, 2, 2, 1, 2, 2, 2, 1, 2], 6 / 125)]

/-- The thirteen words' letter certificates. -/
theorem facW12_test : facW12.all (fun p =>
    (List.range p.1.length).all fun i => facCodeTest p.2 i (p.1.getD i 0)) = true := by
  decide +kernel

/-- The thirteen words are Sturmian. -/
theorem facW12_sturm : ∀ p ∈ facW12, p.1 ∈ sturmLang := by
  intro p hp
  have h := List.all_eq_true.mp facW12_test p hp
  rw [List.all_eq_true] at h
  refine ⟨(p.2 : ℝ), fun i hi => ?_⟩
  rw [← List.getD_eq_getElem p.1 0 hi]
  exact (facCodeTest_spec (h i (List.mem_range.mpr hi))).symm

/-- The Sturmian language is prefix-closed. -/
theorem facSturm_prefix {w v : List ℕ} (h : w <+: v) (hv : v ∈ sturmLang) : w ∈ sturmLang := by
  obtain ⟨φ, hφ⟩ := hv
  exact ⟨φ, fun i hi => by rw [h.getElem hi]; exact hφ i _⟩

/-- The minimal forbidden factors of the Sturmian language through length 12. -/
def facMF : List (List ℕ) :=
  [[1, 1], [1, 2, 1], [2, 2, 2, 2], [2, 2, 2, 1, 2, 2, 2], [1, 2, 2, 1, 2, 2, 1, 2, 2, 1]]

/-- `u` occurs in `w` as a factor. -/
def facHasInfix (u w : List ℕ) : Bool :=
  (List.range (w.length + 1)).any fun p => u.isPrefixOf (w.drop p)

/-- The factor check is sound. -/
theorem facHasInfix_sound {u w : List ℕ} (h : facHasInfix u w = true) : u <:+: w := by
  obtain ⟨p, -, hp⟩ := List.any_eq_true.mp h
  exact (List.isPrefixOf_iff_prefix.mp hp).isInfix.trans (List.drop_suffix p w).isInfix

/-- Every one-letter extension of a prefix of a Sturmian word of length 12 contains a minimal
forbidden factor or is again such a prefix. -/
theorem facExtend_check : facW12.all (fun p => (List.range 12).all fun m => [1, 2].all fun a =>
    facMF.any (fun u => facHasInfix u (p.1.take m ++ [a])) ||
      facW12.any fun q => (p.1.take m ++ [a]).isPrefixOf q.1) = true := by
  decide +kernel

/-- An offset word of length at most 12 avoiding the minimal forbidden factors is a prefix of
a Sturmian word of length 12. -/
theorem facPrefix_of_avoid : ∀ (m : ℕ) (w : List ℕ), m ≤ 12 → w.length = m →
    IsAfsOffsetWord w → (∀ u ∈ facMF, ¬ u <:+: w) → ∃ v ∈ facW12, w <+: v.1
  | 0, w, _, hl, _, _ => by
      rw [List.length_eq_zero_iff] at hl
      subst hl
      exact ⟨_, List.mem_cons_self .., List.nil_prefix⟩
  | m + 1, w, hm, hl, hw, hav => by
      have hne : w ≠ [] := by rintro rfl; simp at hl
      have hsplit := List.dropLast_append_getLast hne
      obtain ⟨v, hv, hpre⟩ := facPrefix_of_avoid m w.dropLast (by omega) (by simp [hl])
        (fun x hx => hw x (List.mem_of_mem_dropLast hx))
        (fun u hu hinf => hav u hu (hinf.trans (List.dropLast_prefix w).isInfix))
      have hpre' : w.dropLast = v.1.take m := by
        rw [List.prefix_iff_eq_take] at hpre
        simpa [hl] using hpre
      have ha := hw _ (List.getLast_mem hne)
      have hc := List.all_eq_true.mp facExtend_check v hv
      simp only [List.all_eq_true, List.mem_range] at hc
      have hc' := hc m (by omega) (w.getLast hne) (by rcases ha with h | h <;> simp [h])
      rw [← hpre', hsplit] at hc'
      simp only [Bool.or_eq_true, List.any_eq_true] at hc'
      rcases hc' with ⟨u, hu, hinf⟩ | ⟨q, hq, hpq⟩
      · exact absurd (facHasInfix_sound hinf) (hav u hu)
      · exact ⟨q, hq, List.isPrefixOf_iff_prefix.mp hpq⟩

/-- The through-length-12 corollary of N13. -/
theorem facThrough12 {n i m : ℕ} (hn : 1 ≤ n) (hm : m ≤ 12)
    (hh : ∀ j < m, 14 ≤ afsLen (afsPassHalf n (i + j))) : afsPassWord n i m ∈ sturmLang := by
  have hoff : IsAfsOffsetWord (afsPassWord n i m) := by
    intro a ha
    simp only [afsPassWord, List.mem_map] at ha
    obtain ⟨j, -, rfl⟩ := ha
    exact afsOffset_mem (afsPassSource_even hn _) (two_le_afsPassSource hn _)
  have hav : ∀ u ∈ facMF, ¬ u <:+: afsPassWord n i m := by
    intro u hu hinf
    obtain ⟨p, hp, hw⟩ := facPassWord_infix hinf
    have hh' : ∀ j < u.length, 14 ≤ afsLen (afsPassHalf n (i + p + j)) := fun j hj => by
      have := hh (p + j) (by omega)
      rwa [← Nat.add_assoc] at this
    simp only [facMF, List.mem_cons, List.not_mem_nil, or_false] at hu
    rcases hu with rfl | rfl | rfl | rfl | rfl
    · obtain ⟨j, hj, he⟩ := fac11_fence hn hw
      have := hh' j hj
      omega
    · obtain ⟨j, hj, he⟩ := fac121_fence hn hw
      have := hh' j hj
      omega
    · exact ban2222_holds n (i + p) hn hw
    · exact ban2221222_holds n (i + p) hn hw
    · obtain ⟨j, hj, he⟩ := fac1221_fence hn hw
      have := hh' j hj
      omega
  obtain ⟨v, hv, hpre⟩ := facPrefix_of_avoid m _ hm (by simp [afsPassWord]) hoff hav
  exact facSturm_prefix hpre (facW12_sturm v hv)

/-- **N13.** The `1221221221` fence, its thirty sources, and the through-12 corollary. -/
theorem ban1221221221_holds : ban1221221221 := by
  have hr := List.all_eq_true.mp fac1221_replay
  refine ⟨fun n i hn hw => fac1221_fence hn hw, ?_, by decide +kernel, ?_,
    fun n i m hn hm hh => facThrough12 hn hm hh⟩
  · have hset : {x : ℕ | x % 2 = 0 ∧ 2 ≤ x ∧
        afsPassWord x 0 10 = [1, 2, 2, 1, 2, 2, 1, 2, 2, 1]} = (fac1221Hits.toFinset : Set ℕ) := by
      ext x
      simp only [Set.mem_ofPred_eq, Finset.mem_coe, List.mem_toFinset]
      exact fac1221_mem
    rw [hset, Set.encard_coe_eq_coe_finsetCard,
      show fac1221Hits.toFinset.card = 30 by decide +kernel]
    rfl
  · intro x hx hx2 hw
    exact ⟨fac1221_source_lt hx hx2 hw,
      (facReplay_spec (hr x (fac1221_mem.mp ⟨hx, hx2, hw⟩))).2.2.2⟩

end Collatz.L607
