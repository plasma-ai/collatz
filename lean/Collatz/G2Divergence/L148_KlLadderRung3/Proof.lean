/-
Collatz/G2Divergence/L148_KlLadderRung3/Proof.lean -- proof of claim L148.

Wiki claim: wiki/theory/g2_divergence/b1/L148_kl_ladder_rung3 (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Consumed substrate (claim L40's Lemmas A, B(i) and claim L52's Lemma F,
  through their Lean modules): the branch-node child `L52.kid w s` with
  `3u + 1 = 2^s w` (`L52.kid_spec`), non-cycle inheritance
  (`L52.OnCycle.of_kid`), the box-closure sets `L52.boxSet` behind `P*_w`,
  Lemma F itself (`L52.lemmaF`), the fertile non-cycle roots
  `L52.Fertile`, and Step A's seed (`L52.exists_seed`: a fertile odd
  non-cycle `u ∈ Pred(m)` with `3u < 64m`).
* Lemma D3 (the mod-27 window): the branch condition and the child's
  residue mod 9 are read off the class `w mod 27`: `2^s w ≡ 1 (mod 3)`
  iff `2^s (w mod 27) ≡ 1 (mod 3)` (`branch_iff`), and the child's
  residue mod 9 is exactly `kidRes (w mod 27) s = ((2^s w mod 27) - 1)/3`
  (`kid_mod_nine`).
* Certificate (Section 4): the class vector `cv` on the eighteen
  fertile residues mod 27, its lift minima `cmin` over the three mod-27
  lifts of a mod-9 residue (`cmin_le_cv`), and this module's own weights
  `wt s = wtNum s / 10^9`, certified through the 256th power for
  `s ≥ 2` (`le_rpow_of_nat`, `wt_le`) and, for the truncated shift
  `s = 1` at `delta = 1/32` (`rho = 2^(1/32)`), through the 8192nd
  (`wt_one_le`); `wt_mul_le` turns them into bounds on the child ratios
  `childRatio`.
* Lemmas G3 and H3: the class bound `Bound w r`
  (`c_{w mod 27} r^(149/256) ≤ K G`, `K = c_max 2^(18 * 149/256) =
  1/Delta`) holds on the base `r ≤ 2^smax = 2^18` (`bound_base`); a step
  applies Lemma F to a class's six fertile shifts with child ratios in
  the previous range (`childRatio_bounds`, `step_sum`), and certificate
  inequality (b) closes it (`class_step`); induction over
  `r ≤ 2^18 rho^N`, i.e. `y ≤ smax + N delta`, gives every `r ≥ 1`
  (`lemmaH_range`, `lemmaH`). The infimum `H^m` is replaced by
  quantifying the bound over every fertile non-cycle root of the class.
* `claim` runs Steps B-F: for `x < (64/3) m` the root alone and
  `cert_small` (`c_3^256 64^149 ≤ 3^149`); otherwise Lemma H3 at the
  seed `u` with `r = x/u`, the count `boxSet u x ⊆ Pred(m) ∩ [1, x]`,
  `x/m ≤ (64/3)(x/u)`, and the certified constant `cert_large`
  (`(c_3 c_max)^256 2^3576 ≤ 3^149`).
-/
import Collatz.G2Divergence.L148_KlLadderRung3.Statement
import Collatz.G2Divergence.L52_PredecessorFloorSharpened.Proof
import Mathlib.Tactic.IntervalCases

namespace Collatz.L148

/-! Lemma D3 (the mod-27 window) -/

/-- The exact child residue `r9 = ((z mod 27) - 1)/3` of the branch node
`z = 2^s m`, read off the class `m` of the root mod 27 (Lemma D3(i)). -/
def kidRes (m s : ℕ) : ℕ :=
  (2 ^ s * m % 27 - 1) / 3

/-- `2^s w mod 27` depends on `w` only through `w mod 27`. -/
theorem mod27_eq (w s : ℕ) : 2 ^ s * w % 27 = 2 ^ s * (w % 27) % 27 := by
  rw [Nat.mul_mod, Nat.mul_mod (2 ^ s) (w % 27), Nat.mod_mod]

/-- The branch condition `2^s w ≡ 1 (mod 3)` is read off `w mod 27`. -/
theorem branch_iff (w s : ℕ) : 2 ^ s * w % 3 = 1 ↔ 2 ^ s * (w % 27) % 3 = 1 := by
  have h27 := mod27_eq w s
  generalize 2 ^ s * w = N at *
  generalize 2 ^ s * (w % 27) = M at *
  omega

/-- (Lemma D3(i)) A branch node's mod-27 residue determines its child's
residue mod 9 exactly: `kid w s mod 9 = kidRes (w mod 27) s`. -/
theorem kid_mod_nine {w s : ℕ} (hs : 1 ≤ s) (h3 : 2 ^ s * w % 3 = 1) :
    L52.kid w s % 9 = kidRes (w % 27) s := by
  obtain ⟨hk, -⟩ := L52.kid_spec hs h3
  have h27 := mod27_eq w s
  unfold kidRes
  generalize L52.kid w s = u at *
  generalize 2 ^ s * w = N at *
  generalize 2 ^ s * (w % 27) = M at *
  omega

/-! The certificate (Section 4) -/

/-- The class vector `c_m` on the fertile residues `m (mod 27)`
(min-normalized, `c_25 = 1`, maximum `c_17`; `0` off the fertile
classes). -/
noncomputable def cv (m : ℕ) : ℝ :=
  if m = 1 then 186772303 / 69688523 else
  if m = 2 then 318639941 / 94039636 else
  if m = 4 then 84341457 / 47720017 else
  if m = 5 then 51309577 / 30352547 else
  if m = 7 then 115216036 / 96333967 else
  if m = 8 then 78808249 / 35353471 else
  if m = 10 then 252925309 / 99949386 else
  if m = 11 then 288216156 / 93692533 else
  if m = 13 then 220816134 / 94862875 else
  if m = 14 then 129571727 / 72371554 else
  if m = 16 then 92488383 / 81901670 else
  if m = 17 then 336019966 / 87743291 else
  if m = 19 then 211447388 / 94359275 else
  if m = 20 then 270275159 / 81995395 else
  if m = 22 then 169312403 / 54090973 else
  if m = 23 then 104226034 / 69625343 else
  if m = 25 then 1 else
  if m = 26 then 240076450 / 83821133 else 0

/-- `cmin_r9`, the least `c_m'` over the three lifts `m' ∈ {r9, r9 + 9,
r9 + 18}` of a fertile residue `r9 (mod 9)`: `c_19`, `c_11`, `c_4`,
`c_23`, `c_25 = 1`, `c_8` for `r9 = 1, 2, 4, 5, 7, 8`. -/
noncomputable def cmin (r : ℕ) : ℝ :=
  if r = 1 then 211447388 / 94359275 else
  if r = 2 then 288216156 / 93692533 else
  if r = 4 then 84341457 / 47720017 else
  if r = 5 then 104226034 / 69625343 else
  if r = 7 then 1 else 78808249 / 35353471

/-- The numerators of the certified weights `w(s) = wtNum s / 10^9`. -/
def wtNum (s : ℕ) : ℕ :=
  if s = 1 then 987471847 else
  if s = 2 then 845827402 else
  if s = 3 then 565031794 else
  if s = 4 then 377453990 else
  if s = 5 then 252147784 else
  if s = 6 then 168440410 else
  if s = 7 then 112521996 else
  if s = 8 then 75167232 else
  if s = 9 then 50213408 else
  if s = 10 then 33543689 else
  if s = 11 then 22407941 else
  if s = 12 then 14969010 else
  if s = 13 then 9999637 else
  if s = 14 then 6679983 else
  if s = 15 then 4462379 else
  if s = 16 then 2980970 else
  if s = 17 then 1991355 else
  if s = 18 then 1330270 else 0

/-- The certified weights `w(s) ≤ lambda^(-t(s))`, `lambda = 2^(149/256)`:
`w(s) ≤ (3/2^s)^(149/256)` for `s ≥ 2` and `w(1) ≤ 2^(-149/8192)`. -/
noncomputable def wt (s : ℕ) : ℝ :=
  (wtNum s : ℝ) / 1000000000

/-- The induction step `rho = 2^delta`, `delta = 1/32`. -/
noncomputable def rho : ℝ :=
  (2 : ℝ) ^ ((1 : ℝ) / 32)

/-- The renormalized child ratio: the exact `3r/2^s` for `s ≥ 2`, and
the truncated `r/rho` for the advanced shift `s = 1`. -/
noncomputable def childRatio (r : ℝ) (s : ℕ) : ℝ :=
  if s = 1 then r / rho else 3 * r / 2 ^ s

/-- The constant `K = c_max * lambda^smax = c_17 * (2^18)^(149/256)`, so
that `Delta = 1/K`. -/
noncomputable def bigK : ℝ :=
  cv 17 * (262144 : ℝ) ^ ((149 : ℝ) / 256)

/-- The class vector is nonnegative. -/
theorem cv_nonneg (u : ℕ) : 0 ≤ cv (u % 27) := by
  have hlt : u % 27 < 27 := Nat.mod_lt _ (by norm_num)
  generalize u % 27 = k at *
  interval_cases k <;> norm_num [cv]

/-- `c_max = c_17`. -/
theorem cv_le_max (u : ℕ) : cv (u % 27) ≤ cv 17 := by
  have hlt : u % 27 < 27 := Nat.mod_lt _ (by norm_num)
  generalize u % 27 = k at *
  interval_cases k <;> norm_num [cv]

/-- `c_max = c_17 > 0`. -/
theorem cv_max_pos : 0 < cv 17 := by
  norm_num [cv]

/-- `c_{u mod 27} ≥ cmin_(u mod 9)` for fertile `u`: `u mod 27` is a lift
of `u mod 9`. -/
theorem cmin_le_cv {u : ℕ} (hu : u % 3 ≠ 0) : cmin (u % 9) ≤ cv (u % 27) := by
  have h9 : u % 9 = u % 27 % 9 := (Nat.mod_mod_of_dvd u (by norm_num : 9 ∣ 27)).symm
  have h3 : u % 3 = u % 27 % 3 := (Nat.mod_mod_of_dvd u (by norm_num : 3 ∣ 27)).symm
  have hlt : u % 27 < 27 := Nat.mod_lt _ (by norm_num)
  rw [h9]
  rw [h3] at hu
  generalize u % 27 = k at *
  interval_cases k <;> first | omega | norm_num [cmin, cv]

/-- The class vector is min-normalized: `c_m ≥ c_25 = 1` on the fertile
classes. -/
theorem one_le_cv {u : ℕ} (hu : u % 3 ≠ 0) : 1 ≤ cv (u % 27) := by
  have h3 : u % 3 = u % 27 % 3 := (Nat.mod_mod_of_dvd u (by norm_num : 3 ∣ 27)).symm
  have hlt : u % 27 < 27 := Nat.mod_lt _ (by norm_num)
  rw [h3] at hu
  generalize u % 27 = k at *
  interval_cases k <;> first | omega | norm_num [cv]

/-- The weights are nonnegative. -/
theorem wt_nonneg (s : ℕ) : 0 ≤ wt s := by
  unfold wt
  positivity

/-- A `149/256` power is bounded through the 256th power:
`a^256 ≤ b^149` gives `a ≤ b^(149/256)`. -/
theorem le_rpow_of_pow_le {a b : ℝ} (hb : 0 ≤ b) (h : a ^ 256 ≤ b ^ 149) :
    a ≤ b ^ ((149 : ℝ) / 256) := by
  have hpow : (b ^ ((149 : ℝ) / 256)) ^ (256 : ℕ) = b ^ 149 := by
    rw [← Real.rpow_mul_natCast hb]
    norm_num
  refine le_of_pow_le_pow_left₀ (n := 256) (by norm_num) (Real.rpow_nonneg hb _) ?_
  rw [hpow]
  exact h

/-- The integer-power scheme: `a^256 d^149 ≤ c^149 b^256` gives
`a/b ≤ (c/d)^(149/256)`. -/
theorem le_rpow_of_nat {a b c d : ℕ} (hb : 0 < b) (hd : 0 < d)
    (h : a ^ 256 * d ^ 149 ≤ c ^ 149 * b ^ 256) :
    (a : ℝ) / b ≤ ((c : ℝ) / d) ^ ((149 : ℝ) / 256) := by
  refine le_rpow_of_pow_le (by positivity) ?_
  rw [div_pow, div_pow, div_le_div_iff₀ (by positivity) (by positivity)]
  exact_mod_cast h

/-- `rho^32 = 2`. -/
theorem rho_pow : rho ^ 32 = 2 := by
  rw [rho, ← Real.rpow_mul_natCast (by norm_num)]
  norm_num

/-- `rho > 1`. -/
theorem one_lt_rho : 1 < rho :=
  Real.one_lt_rpow (by norm_num) (by norm_num)

/-- `rho ≤ 4/3`, from `2 ≤ (4/3)^32`: every untruncated shift `s ≥ 2` is
retarded by at least `delta` (`3^32 < 2^63`). -/
theorem rho_le : 3 * rho ≤ 4 := by
  have h : rho ^ 32 ≤ (4 / 3 : ℝ) ^ 32 := by
    rw [rho_pow]
    norm_num
  have := le_of_pow_le_pow_left₀ (by norm_num) (by norm_num) h
  linarith

/-- (Hypothesis (a), weight soundness, `s ≥ 2`)
`w(s)^256 2^(149 s) ≤ 3^149`. -/
theorem wt_le (s : ℕ) (h1 : 2 ≤ s) (h2 : s ≤ 18) :
    wt s ≤ (3 / 2 ^ s : ℝ) ^ ((149 : ℝ) / 256) := by
  have key : ∀ t : ℕ, wtNum t ^ 256 * (2 ^ t) ^ 149 ≤ 3 ^ 149 * 1000000000 ^ 256 →
      wt t ≤ (3 / 2 ^ t : ℝ) ^ ((149 : ℝ) / 256) := by
    intro t ht
    have := le_rpow_of_nat (a := wtNum t) (b := 1000000000) (c := 3) (d := 2 ^ t)
      (by norm_num) (by positivity) ht
    simpa [wt] using this
  interval_cases s <;> exact key _ (by decide +kernel)

/-- (Hypothesis (a), weight soundness, `s = 1`) `w(1)^8192 2^149 ≤ 1`,
so `w(1) rho^(149/256) ≤ 1`. -/
theorem wt_one_le : wt 1 * rho ^ ((149 : ℝ) / 256) ≤ 1 := by
  have hr : rho ^ ((149 : ℝ) / 256) = (2 : ℝ) ^ ((149 : ℝ) / 8192) := by
    rw [rho, ← Real.rpow_mul (by norm_num)]
    norm_num
  have hpow : ((2 : ℝ) ^ ((149 : ℝ) / 8192)) ^ (8192 : ℕ) = 2 ^ 149 := by
    rw [← Real.rpow_mul_natCast (by norm_num)]
    norm_num
  have key : ∀ a D : ℕ, 0 < D → a ^ 8192 * 2 ^ 149 ≤ D ^ 8192 →
      (a : ℝ) / D * (2 : ℝ) ^ ((149 : ℝ) / 8192) ≤ 1 := by
    intro a D hD h
    refine le_of_pow_le_pow_left₀ (n := 8192) (by norm_num) (by norm_num) ?_
    rw [mul_pow, hpow, one_pow, div_pow, div_mul_eq_mul_div, div_le_one (by positivity)]
    exact_mod_cast h
  rw [hr]
  have h := key (wtNum 1) 1000000000 (by norm_num) (by decide +kernel)
  simpa [wt] using h

/-- The weights bound the child ratios: `w(s) r^θ ≤ (r_s')^θ`. -/
theorem wt_mul_le (s : ℕ) (h1 : 1 ≤ s) (h2 : s ≤ 18) {r : ℝ} (hr : 0 ≤ r) :
    wt s * r ^ ((149 : ℝ) / 256) ≤ childRatio r s ^ ((149 : ℝ) / 256) := by
  have hrho : 0 < rho := lt_trans one_pos one_lt_rho
  rcases h1.lt_or_eq with h | h
  · have hs : s ≠ 1 := by omega
    simp only [childRatio, hs, ↓reduceIte]
    rw [mul_div_right_comm, Real.mul_rpow (by positivity) hr]
    exact mul_le_mul_of_nonneg_right (wt_le s h h2) (Real.rpow_nonneg hr _)
  · subst h
    simp only [childRatio, ↓reduceIte]
    rw [Real.div_rpow hr hrho.le, le_div_iff₀ (Real.rpow_pos_of_pos hrho _)]
    have := wt_one_le
    have h0 := Real.rpow_nonneg hr ((149 : ℝ) / 256)
    nlinarith

/-! Lemma H3 (linear growth by monotone induction) -/

/-- The class bound at renormalized ratio `r = 2^y`:
`Delta c_{w mod 27} lambda^y ≤ G_w(y)`, written `c r^θ ≤ K * G`. -/
def Bound (w : ℕ) (r : ℝ) : Prop :=
  cv (w % 27) * r ^ ((149 : ℝ) / 256) ≤ bigK * (L52.boxSet w (r * w)).card

/-- `K ≥ 0`. -/
theorem bigK_nonneg : 0 ≤ bigK :=
  mul_nonneg cv_max_pos.le (Real.rpow_nonneg (by norm_num) _)

/-- (Lemma H3, base) For `1 ≤ r ≤ 2^smax = 2^18`, the root alone gives
`G ≥ 1 ≥ Delta c r^θ`. -/
theorem bound_base {w : ℕ} (hw : w % 2 = 1) {r : ℝ} (hr1 : 1 ≤ r) (hr : r ≤ 262144) :
    Bound w r := by
  have hw1 : 1 ≤ w := by omega
  have hmem : w ∈ L52.boxSet w (r * w) := by
    refine L52.self_mem_boxSet hw1 ?_
    have : (0 : ℝ) ≤ w := Nat.cast_nonneg w
    nlinarith
  have hcard : (1 : ℝ) ≤ (L52.boxSet w (r * w)).card := by
    exact_mod_cast Finset.card_pos.mpr ⟨w, hmem⟩
  have hpow : r ^ ((149 : ℝ) / 256) ≤ (262144 : ℝ) ^ ((149 : ℝ) / 256) :=
    Real.rpow_le_rpow (by linarith) hr (by norm_num)
  have hpow0 : 0 ≤ r ^ ((149 : ℝ) / 256) := Real.rpow_nonneg (by linarith) _
  calc cv (w % 27) * r ^ ((149 : ℝ) / 256) ≤ cv 17 * (262144 : ℝ) ^ ((149 : ℝ) / 256) :=
        mul_le_mul (cv_le_max _) hpow hpow0 cv_max_pos.le
    _ = bigK * 1 := by rw [bigK, mul_one]
    _ ≤ bigK * (L52.boxSet w (r * w)).card := mul_le_mul_of_nonneg_left hcard bigK_nonneg

/-- The child ratios stay in the induction range: for
`2^18 < r ≤ 2^18 rho^(N+1)` and `1 ≤ s ≤ 18`, `1 ≤ r_s' ≤ 2^18 rho^N`
(Lemma G3's retardations are at least `delta`), and `r_s' ≤ 3r/2^s` (the
child's box fits in `w`'s). -/
theorem childRatio_bounds {s N : ℕ} (h1 : 1 ≤ s) (h2 : s ≤ 18) {r : ℝ} (hr : 262144 < r)
    (hrN : r ≤ 262144 * rho ^ (N + 1)) :
    1 ≤ childRatio r s ∧ childRatio r s ≤ 262144 * rho ^ N ∧
      childRatio r s ≤ 3 * r / 2 ^ s := by
  have hrho1 := one_lt_rho
  have hrho0 : 0 < rho := lt_trans one_pos hrho1
  have hrho4 := rho_le
  have hpowN : 0 < rho ^ N := pow_pos hrho0 N
  have hdiv : r / rho ≤ 262144 * rho ^ N := by
    rw [div_le_iff₀ hrho0, mul_assoc, ← pow_succ]
    exact hrN
  rcases h1.lt_or_eq with h | h
  · have hs : s ≠ 1 := by omega
    simp only [childRatio, hs, ↓reduceIte]
    have hp4 : (4 : ℝ) ≤ 2 ^ s := by
      calc (4 : ℝ) = 2 ^ 2 := by norm_num
        _ ≤ 2 ^ s := pow_le_pow_right₀ (by norm_num) h
    have hp18 : (2 : ℝ) ^ s ≤ 262144 := by
      calc (2 : ℝ) ^ s ≤ 2 ^ 18 := pow_le_pow_right₀ (by norm_num) h2
        _ = 262144 := by norm_num
    have hp0 : (0 : ℝ) < 2 ^ s := by positivity
    refine ⟨?_, ?_, le_refl _⟩
    · rw [le_div_iff₀ hp0]
      linarith
    · refine le_trans ?_ hdiv
      rw [div_le_div_iff₀ hp0 hrho0]
      nlinarith
  · subst h
    simp only [childRatio, ↓reduceIte]
    refine ⟨?_, hdiv, ?_⟩
    · rw [le_div_iff₀ hrho0]
      linarith
    · rw [div_le_div_iff₀ hrho0 (by norm_num)]
      nlinarith

/-- (Lemmas F and G3) One induction step: for a fertile non-cycle `w` of
class `m = w mod 27`, a set `S` of branch-node shifts `s ≤ smax` with
fertile children, and the induction hypothesis on the range
`[1, 2^18 rho^N]`, the sum of the children's certified contributions
bounds `K * G_w`. -/
theorem step_sum {w m : ℕ} (hw : L52.Fertile w) (hm : w % 27 = m) {r : ℝ} (hr : 262144 < r)
    {N : ℕ} (hrN : r ≤ 262144 * rho ^ (N + 1))
    (ih : ∀ v, L52.Fertile v → ∀ r' : ℝ, 1 ≤ r' → r' ≤ 262144 * rho ^ N → Bound v r')
    (S : Finset ℕ)
    (hS : ∀ s ∈ S, 1 ≤ s ∧ s ≤ 18 ∧ 2 ^ s * m % 3 = 1 ∧ kidRes m s % 3 ≠ 0) :
    ∑ s ∈ S, cmin (kidRes m s) * wt s * r ^ ((149 : ℝ) / 256) ≤
      bigK * (L52.boxSet w (r * w)).card := by
  obtain ⟨hwodd, -, hnc⟩ := hw
  have hr0 : (0 : ℝ) ≤ r := by linarith
  -- The class data of each shift, transported from `m` to `w` (Lemma D3).
  have hS' : ∀ s ∈ S, 1 ≤ s ∧ s ≤ 18 ∧ 2 ^ s * w % 3 = 1 ∧
      L52.kid w s % 9 = kidRes m s ∧ L52.kid w s % 3 ≠ 0 := by
    intro s hs
    obtain ⟨hs1, hs18, hs3, hk3⟩ := hS s hs
    have hb : 2 ^ s * w % 3 = 1 := (branch_iff w s).mpr (hm ▸ hs3)
    have hk9 := kid_mod_nine hs1 hb
    rw [hm] at hk9
    refine ⟨hs1, hs18, hb, hk9, ?_⟩
    omega
  -- Lemma F with the child boxes `r_s' * kid w s`.
  have hF := L52.lemmaF hwodd hnc (X := r * w) S (fun s => childRatio r s * L52.kid w s) (by
    intro s hs
    obtain ⟨hs1, hs18, hs3, -, -⟩ := hS' s hs
    obtain ⟨hk, -⟩ := L52.kid_spec hs1 hs3
    obtain ⟨-, -, hle⟩ := childRatio_bounds hs1 hs18 hr hrN
    have hp18 : (2 : ℝ) ^ s ≤ 262144 := by
      calc (2 : ℝ) ^ s ≤ 2 ^ 18 := pow_le_pow_right₀ (by norm_num) hs18
        _ = 262144 := by norm_num
    have hp0 : (0 : ℝ) < 2 ^ s := by positivity
    have hkR : (3 : ℝ) * L52.kid w s + 1 = 2 ^ s * w := by exact_mod_cast hk
    have hw0 : (0 : ℝ) ≤ w := Nat.cast_nonneg w
    have hk0 : (0 : ℝ) ≤ L52.kid w s := Nat.cast_nonneg _
    refine ⟨hs1, hs3, ?_, ?_⟩
    · push_cast
      nlinarith
    · calc childRatio r s * L52.kid w s ≤ 3 * r / 2 ^ s * L52.kid w s :=
            mul_le_mul_of_nonneg_right hle hk0
        _ = r * (3 * L52.kid w s) / 2 ^ s := by ring
        _ ≤ r * (2 ^ s * w) / 2 ^ s := by gcongr r * ?_ / _; linarith
        _ = r * w := by field_simp)
  calc ∑ s ∈ S, cmin (kidRes m s) * wt s * r ^ ((149 : ℝ) / 256)
      ≤ ∑ s ∈ S, bigK *
          ((L52.boxSet (L52.kid w s) (childRatio r s * L52.kid w s)).card : ℝ) := by
        refine Finset.sum_le_sum fun s hs => ?_
        obtain ⟨hs1, hs18, hs3, hk9, hk3⟩ := hS' s hs
        obtain ⟨hk, hkodd⟩ := L52.kid_spec hs1 hs3
        obtain ⟨hlo, hhi, -⟩ := childRatio_bounds hs1 hs18 hr hrN
        have hkf : L52.Fertile (L52.kid w s) :=
          ⟨hkodd, hk3, fun hc => hnc (L52.OnCycle.of_kid hkodd hk hc)⟩
        have hb := ih (L52.kid w s) hkf (childRatio r s) hlo hhi
        have hwt := wt_mul_le s hs1 hs18 hr0
        have hwt0 : 0 ≤ wt s * r ^ ((149 : ℝ) / 256) :=
          mul_nonneg (wt_nonneg s) (Real.rpow_nonneg hr0 _)
        calc cmin (kidRes m s) * wt s * r ^ ((149 : ℝ) / 256)
            = cmin (L52.kid w s % 9) * (wt s * r ^ ((149 : ℝ) / 256)) := by rw [hk9]; ring
          _ ≤ cv (L52.kid w s % 27) * (wt s * r ^ ((149 : ℝ) / 256)) :=
            mul_le_mul_of_nonneg_right (cmin_le_cv hk3) hwt0
          _ ≤ cv (L52.kid w s % 27) * childRatio r s ^ ((149 : ℝ) / 256) :=
            mul_le_mul_of_nonneg_left hwt (cv_nonneg _)
          _ ≤ _ := hb
    _ = bigK * ((∑ s ∈ S,
          (L52.boxSet (L52.kid w s) (childRatio r s * L52.kid w s)).card : ℕ) : ℝ) := by
        rw [Nat.cast_sum, Finset.mul_sum]
    _ ≤ bigK * (L52.boxSet w (r * w)).card := by
        refine mul_le_mul_of_nonneg_left ?_ bigK_nonneg
        exact_mod_cast hF

/-- (Lemma G3 with certificate inequality (b)) The step for one class: if
the class's six terms certify `c_m ≤ sum cmin_r9 w(s)`, the bound
propagates from `[1, 2^18 rho^N]` to `r`. -/
theorem class_step {w m : ℕ} (hw : L52.Fertile w) {r : ℝ} (hr : 262144 < r) {N : ℕ}
    (hrN : r ≤ 262144 * rho ^ (N + 1))
    (ih : ∀ v, L52.Fertile v → ∀ r' : ℝ, 1 ≤ r' → r' ≤ 262144 * rho ^ N → Bound v r')
    (hm : w % 27 = m) (S : Finset ℕ)
    (hS : ∀ s ∈ S, 1 ≤ s ∧ s ≤ 18 ∧ 2 ^ s * m % 3 = 1 ∧ kidRes m s % 3 ≠ 0)
    (hcert : cv m ≤ ∑ s ∈ S, cmin (kidRes m s) * wt s) : Bound w r := by
  have h0 : 0 ≤ r ^ ((149 : ℝ) / 256) := Real.rpow_nonneg (by linarith) _
  unfold Bound
  rw [hm]
  calc cv m * r ^ ((149 : ℝ) / 256)
      ≤ (∑ s ∈ S, cmin (kidRes m s) * wt s) * r ^ ((149 : ℝ) / 256) :=
        mul_le_mul_of_nonneg_right hcert h0
    _ = ∑ s ∈ S, cmin (kidRes m s) * wt s * r ^ ((149 : ℝ) / 256) := Finset.sum_mul _ _ _
    _ ≤ _ := step_sum hw hm hr hrN ih S hS

/-- Certificate inequality (b) for class `m = 1`, terms `(s, r9)` =
`(2, 1), (4, 5), (8, 4), (10, 8), (14, 7), (16, 2)`. -/
theorem cert_1 :
    cv 1 ≤ ∑ s ∈ ({2, 4, 8, 10, 14, 16} : Finset ℕ), cmin (kidRes 1 s) * wt s := by
  simp [Finset.sum_insert, kidRes, cv, cmin, wt, wtNum]
  norm_num

/-- Certificate inequality (b) for class `m = 2`, terms `(s, r9)` =
`(1, 1), (3, 5), (7, 4), (9, 8), (13, 7), (15, 2)`. -/
theorem cert_2 :
    cv 2 ≤ ∑ s ∈ ({1, 3, 7, 9, 13, 15} : Finset ℕ), cmin (kidRes 2 s) * wt s := by
  simp [Finset.sum_insert, kidRes, cv, cmin, wt, wtNum]
  norm_num

/-- Certificate inequality (b) for class `m = 4`, terms `(s, r9)` =
`(2, 5), (6, 4), (8, 8), (12, 7), (14, 2), (18, 1)`. -/
theorem cert_4 :
    cv 4 ≤ ∑ s ∈ ({2, 6, 8, 12, 14, 18} : Finset ℕ), cmin (kidRes 4 s) * wt s := by
  simp [Finset.sum_insert, kidRes, cv, cmin, wt, wtNum]
  norm_num

/-- Certificate inequality (b) for class `m = 5`, terms `(s, r9)` =
`(3, 4), (5, 8), (9, 7), (11, 2), (15, 1), (17, 5)`. -/
theorem cert_5 :
    cv 5 ≤ ∑ s ∈ ({3, 5, 9, 11, 15, 17} : Finset ℕ), cmin (kidRes 5 s) * wt s := by
  simp [Finset.sum_insert, kidRes, cv, cmin, wt, wtNum]
  norm_num

/-- Certificate inequality (b) for class `m = 7`, terms `(s, r9)` =
`(4, 1), (6, 5), (10, 4), (12, 8), (16, 7), (18, 2)`. -/
theorem cert_7 :
    cv 7 ≤ ∑ s ∈ ({4, 6, 10, 12, 16, 18} : Finset ℕ), cmin (kidRes 7 s) * wt s := by
  simp [Finset.sum_insert, kidRes, cv, cmin, wt, wtNum]
  norm_num

/-- Certificate inequality (b) for class `m = 8`, terms `(s, r9)` =
`(1, 5), (5, 4), (7, 8), (11, 7), (13, 2), (17, 1)`. -/
theorem cert_8 :
    cv 8 ≤ ∑ s ∈ ({1, 5, 7, 11, 13, 17} : Finset ℕ), cmin (kidRes 8 s) * wt s := by
  simp [Finset.sum_insert, kidRes, cv, cmin, wt, wtNum]
  norm_num

/-- Certificate inequality (b) for class `m = 10`, terms `(s, r9)` =
`(2, 4), (4, 8), (8, 7), (10, 2), (14, 1), (16, 5)`. -/
theorem cert_10 :
    cv 10 ≤ ∑ s ∈ ({2, 4, 8, 10, 14, 16} : Finset ℕ), cmin (kidRes 10 s) * wt s := by
  simp [Finset.sum_insert, kidRes, cv, cmin, wt, wtNum]
  norm_num

/-- Certificate inequality (b) for class `m = 11`, terms `(s, r9)` =
`(1, 7), (3, 2), (7, 1), (9, 5), (13, 4), (15, 8)`. -/
theorem cert_11 :
    cv 11 ≤ ∑ s ∈ ({1, 3, 7, 9, 13, 15} : Finset ℕ), cmin (kidRes 11 s) * wt s := by
  simp [Finset.sum_insert, kidRes, cv, cmin, wt, wtNum]
  norm_num

/-- Certificate inequality (b) for class `m = 13`, terms `(s, r9)` =
`(2, 8), (6, 7), (8, 2), (12, 1), (14, 5), (18, 4)`. -/
theorem cert_13 :
    cv 13 ≤ ∑ s ∈ ({2, 6, 8, 12, 14, 18} : Finset ℕ), cmin (kidRes 13 s) * wt s := by
  simp [Finset.sum_insert, kidRes, cv, cmin, wt, wtNum]
  norm_num

/-- Certificate inequality (b) for class `m = 14`, terms `(s, r9)` =
`(3, 1), (5, 5), (9, 4), (11, 8), (15, 7), (17, 2)`. -/
theorem cert_14 :
    cv 14 ≤ ∑ s ∈ ({3, 5, 9, 11, 15, 17} : Finset ℕ), cmin (kidRes 14 s) * wt s := by
  simp [Finset.sum_insert, kidRes, cv, cmin, wt, wtNum]
  norm_num

/-- Certificate inequality (b) for class `m = 16`, terms `(s, r9)` =
`(4, 4), (6, 8), (10, 7), (12, 2), (16, 1), (18, 5)`. -/
theorem cert_16 :
    cv 16 ≤ ∑ s ∈ ({4, 6, 10, 12, 16, 18} : Finset ℕ), cmin (kidRes 16 s) * wt s := by
  simp [Finset.sum_insert, kidRes, cv, cmin, wt, wtNum]
  norm_num

/-- Certificate inequality (b) for class `m = 17`, terms `(s, r9)` =
`(1, 2), (5, 1), (7, 5), (11, 4), (13, 8), (17, 7)`. -/
theorem cert_17 :
    cv 17 ≤ ∑ s ∈ ({1, 5, 7, 11, 13, 17} : Finset ℕ), cmin (kidRes 17 s) * wt s := by
  simp [Finset.sum_insert, kidRes, cv, cmin, wt, wtNum]
  norm_num

/-- Certificate inequality (b) for class `m = 19`, terms `(s, r9)` =
`(2, 7), (4, 2), (8, 1), (10, 5), (14, 4), (16, 8)`. -/
theorem cert_19 :
    cv 19 ≤ ∑ s ∈ ({2, 4, 8, 10, 14, 16} : Finset ℕ), cmin (kidRes 19 s) * wt s := by
  simp [Finset.sum_insert, kidRes, cv, cmin, wt, wtNum]
  norm_num

/-- Certificate inequality (b) for class `m = 20`, terms `(s, r9)` =
`(1, 4), (3, 8), (7, 7), (9, 2), (13, 1), (15, 5)`. -/
theorem cert_20 :
    cv 20 ≤ ∑ s ∈ ({1, 3, 7, 9, 13, 15} : Finset ℕ), cmin (kidRes 20 s) * wt s := by
  simp [Finset.sum_insert, kidRes, cv, cmin, wt, wtNum]
  norm_num

/-- Certificate inequality (b) for class `m = 22`, terms `(s, r9)` =
`(2, 2), (6, 1), (8, 5), (12, 4), (14, 8), (18, 7)`. -/
theorem cert_22 :
    cv 22 ≤ ∑ s ∈ ({2, 6, 8, 12, 14, 18} : Finset ℕ), cmin (kidRes 22 s) * wt s := by
  simp [Finset.sum_insert, kidRes, cv, cmin, wt, wtNum]
  norm_num

/-- Certificate inequality (b) for class `m = 23`, terms `(s, r9)` =
`(3, 7), (5, 2), (9, 1), (11, 5), (15, 4), (17, 8)`. -/
theorem cert_23 :
    cv 23 ≤ ∑ s ∈ ({3, 5, 9, 11, 15, 17} : Finset ℕ), cmin (kidRes 23 s) * wt s := by
  simp [Finset.sum_insert, kidRes, cv, cmin, wt, wtNum]
  norm_num

/-- Certificate inequality (b) for class `m = 25`, terms `(s, r9)` =
`(4, 7), (6, 2), (10, 1), (12, 5), (16, 4), (18, 8)`. -/
theorem cert_25 :
    cv 25 ≤ ∑ s ∈ ({4, 6, 10, 12, 16, 18} : Finset ℕ), cmin (kidRes 25 s) * wt s := by
  simp [Finset.sum_insert, kidRes, cv, cmin, wt, wtNum]
  norm_num

/-- Certificate inequality (b) for class `m = 26`, terms `(s, r9)` =
`(1, 8), (5, 7), (7, 2), (11, 1), (13, 5), (17, 4)`. -/
theorem cert_26 :
    cv 26 ≤ ∑ s ∈ ({1, 5, 7, 11, 13, 17} : Finset ℕ), cmin (kidRes 26 s) * wt s := by
  simp [Finset.sum_insert, kidRes, cv, cmin, wt, wtNum]
  norm_num

/-- (Lemma H3, the induction over `y ∈ [0, smax + N delta]`) The class
bound holds for every fertile non-cycle root on the range
`1 ≤ r ≤ 2^18 rho^N`. -/
theorem lemmaH_range (N : ℕ) :
    ∀ w, L52.Fertile w → ∀ r : ℝ, 1 ≤ r → r ≤ 262144 * rho ^ N → Bound w r := by
  induction N with
  | zero =>
    intro w hw r hr1 hr
    exact bound_base hw.1 hr1 (by simpa using hr)
  | succ N ih =>
    intro w hw r hr1 hrN
    rcases le_or_gt r 262144 with hr | hr
    · exact bound_base hw.1 hr1 hr
    · have hw3 := hw.2.1
      have hm : w % 27 = 1 ∨ w % 27 = 2 ∨ w % 27 = 4 ∨ w % 27 = 5 ∨ w % 27 = 7 ∨
          w % 27 = 8 ∨ w % 27 = 10 ∨ w % 27 = 11 ∨ w % 27 = 13 ∨ w % 27 = 14 ∨
          w % 27 = 16 ∨ w % 27 = 17 ∨ w % 27 = 19 ∨ w % 27 = 20 ∨ w % 27 = 22 ∨
          w % 27 = 23 ∨ w % 27 = 25 ∨ w % 27 = 26 := by
        omega
      rcases hm with hm | hm | hm | hm | hm | hm | hm | hm | hm | hm | hm | hm | hm | hm |
        hm | hm | hm | hm
      · exact class_step hw hr hrN ih hm {2, 4, 8, 10, 14, 16} (by decide) cert_1
      · exact class_step hw hr hrN ih hm {1, 3, 7, 9, 13, 15} (by decide) cert_2
      · exact class_step hw hr hrN ih hm {2, 6, 8, 12, 14, 18} (by decide) cert_4
      · exact class_step hw hr hrN ih hm {3, 5, 9, 11, 15, 17} (by decide) cert_5
      · exact class_step hw hr hrN ih hm {4, 6, 10, 12, 16, 18} (by decide) cert_7
      · exact class_step hw hr hrN ih hm {1, 5, 7, 11, 13, 17} (by decide) cert_8
      · exact class_step hw hr hrN ih hm {2, 4, 8, 10, 14, 16} (by decide) cert_10
      · exact class_step hw hr hrN ih hm {1, 3, 7, 9, 13, 15} (by decide) cert_11
      · exact class_step hw hr hrN ih hm {2, 6, 8, 12, 14, 18} (by decide) cert_13
      · exact class_step hw hr hrN ih hm {3, 5, 9, 11, 15, 17} (by decide) cert_14
      · exact class_step hw hr hrN ih hm {4, 6, 10, 12, 16, 18} (by decide) cert_16
      · exact class_step hw hr hrN ih hm {1, 5, 7, 11, 13, 17} (by decide) cert_17
      · exact class_step hw hr hrN ih hm {2, 4, 8, 10, 14, 16} (by decide) cert_19
      · exact class_step hw hr hrN ih hm {1, 3, 7, 9, 13, 15} (by decide) cert_20
      · exact class_step hw hr hrN ih hm {2, 6, 8, 12, 14, 18} (by decide) cert_22
      · exact class_step hw hr hrN ih hm {3, 5, 9, 11, 15, 17} (by decide) cert_23
      · exact class_step hw hr hrN ih hm {4, 6, 10, 12, 16, 18} (by decide) cert_25
      · exact class_step hw hr hrN ih hm {1, 5, 7, 11, 13, 17} (by decide) cert_26

/-- (Lemma H3) `Delta c_{w mod 27} lambda^y ≤ G_w(y)` for every fertile
non-cycle root `w` and every real `y ≥ 0` (`r = 2^y ≥ 1`). -/
theorem lemmaH {w : ℕ} (hw : L52.Fertile w) {r : ℝ} (hr : 1 ≤ r) : Bound w r := by
  obtain ⟨N, hN⟩ := pow_unbounded_of_one_lt r one_lt_rho
  refine lemmaH_range N w hw r hr ?_
  have : (0 : ℝ) ≤ rho ^ N := pow_nonneg (lt_trans one_pos one_lt_rho).le N
  linarith

/-! The theorem (Steps B-F) -/

/-- (Step B certificate) `c_3 (64/3)^θ ≤ 1`, from
`c_3^256 64^149 ≤ 3^149`. -/
theorem cert_small :
    (1441224530791897 / 46687012164942079588 : ℝ) *
      (64 / 3 : ℝ) ^ ((149 : ℝ) / 256) ≤ 1 := by
  have h : (1441224530791897 / 46687012164942079588 : ℝ) ≤
      (3 / 64 : ℝ) ^ ((149 : ℝ) / 256) := by
    have := le_rpow_of_nat (a := 1441224530791897) (b := 46687012164942079588) (c := 3)
      (d := 64) (by norm_num) (by norm_num) (by decide +kernel)
    exact_mod_cast this
  have h1 : (3 / 64 : ℝ) ^ ((149 : ℝ) / 256) * (64 / 3 : ℝ) ^ ((149 : ℝ) / 256) = 1 := by
    rw [← Real.mul_rpow (by norm_num) (by norm_num)]
    norm_num
  have h0 : (0 : ℝ) ≤ (64 / 3 : ℝ) ^ ((149 : ℝ) / 256) := Real.rpow_nonneg (by norm_num) _
  nlinarith

/-- (Step F certificate) `c_3 (64/3)^θ K ≤ 1`, i.e.
`c_3 ≤ Delta (3/64)^θ`, from `(c_3 c_max)^256 2^3576 ≤ 3^149`. -/
theorem cert_large :
    (1441224530791897 / 46687012164942079588 : ℝ) *
      (64 / 3 : ℝ) ^ ((149 : ℝ) / 256) * bigK ≤ 1 := by
  have h : (1441224530791897 / 46687012164942079588 : ℝ) * cv 17 ≤
      (3 / 16777216 : ℝ) ^ ((149 : ℝ) / 256) := by
    have := le_rpow_of_nat (a := 1441224530791897 * 336019966)
      (b := 46687012164942079588 * 87743291) (c := 3) (d := 16777216) (by norm_num)
      (by norm_num) (by decide +kernel)
    have hc : cv 17 = 336019966 / 87743291 := by norm_num [cv]
    rw [hc]
    push_cast at this
    exact le_trans (le_of_eq (by norm_num)) this
  have h1 : (3 / 16777216 : ℝ) ^ ((149 : ℝ) / 256) *
      ((64 / 3 : ℝ) ^ ((149 : ℝ) / 256) * (262144 : ℝ) ^ ((149 : ℝ) / 256)) = 1 := by
    rw [← Real.mul_rpow (by norm_num) (by norm_num),
      ← Real.mul_rpow (by norm_num) (by norm_num)]
    norm_num
  have h0 : (0 : ℝ) ≤ (64 / 3 : ℝ) ^ ((149 : ℝ) / 256) * (262144 : ℝ) ^ ((149 : ℝ) / 256) :=
    mul_nonneg (Real.rpow_nonneg (by norm_num) _) (Real.rpow_nonneg (by norm_num) _)
  have hK : (1441224530791897 / 46687012164942079588 : ℝ) *
      (64 / 3 : ℝ) ^ ((149 : ℝ) / 256) * bigK =
      (1441224530791897 / 46687012164942079588 : ℝ) * cv 17 *
        ((64 / 3 : ℝ) ^ ((149 : ℝ) / 256) * (262144 : ℝ) ^ ((149 : ℝ) / 256)) := by
    rw [bigK]
    ring
  rw [hK]
  nlinarith

/-- The predecessor floor at the third ladder rung, `149/256`. -/
theorem claim : statement := by
  intro m hm hm3 x hx
  have hm3' : m % 3 ≠ 0 := fun h => hm3 (Nat.dvd_of_mod_eq_zero h)
  have hmR : (0 : ℝ) < m := by exact_mod_cast hm
  have hexp : (0 : ℝ) ≤ 149 / 256 := by norm_num
  have hxm0 : 0 ≤ x / m := div_nonneg (by linarith) hmR.le
  have hc0 : (0 : ℝ) ≤ 1441224530791897 / 46687012164942079588 := by
    norm_num
  rcases lt_or_ge x (64 / 3 * m) with hsmall | hlarge
  · -- Step B: the range `m ≤ x < (64/3) m` is trivial.
    have hP : ({m} : Finset ℕ).card ≤ L40.predCount m x := by
      refine L40.card_le_predCount fun n hn => ?_
      rw [Finset.mem_singleton] at hn
      subst hn
      exact ⟨⟨hm, 0, rfl⟩, by exact_mod_cast hm, hx⟩
    have hP' : (1 : ℝ) ≤ L40.predCount m x := by
      rw [Finset.card_singleton] at hP
      exact_mod_cast hP
    have hxm : x / m ≤ 64 / 3 := by
      rw [div_le_iff₀ hmR]
      linarith
    have h1 := Real.rpow_le_rpow hxm0 hxm hexp
    have h2 := mul_le_mul_of_nonneg_left h1 hc0
    linarith [cert_small]
  · -- Step A: the seed `u`, fertile odd non-cycle with `3u < 64m`.
    obtain ⟨u, hu, hum, hult⟩ := L52.exists_seed hm3'
    have hu1 : 1 ≤ u := by have := hu.1; omega
    have huR : (0 : ℝ) < u := by exact_mod_cast hu1
    have hultR : (3 : ℝ) * u < 64 * m := by exact_mod_cast hult
    have hux : (u : ℝ) ≤ x := by linarith
    have hr1 : 1 ≤ x / u := by rw [le_div_iff₀ huR]; linarith
    -- Steps C-D: seed at `u` and apply Lemma H3 at `r = x/u`.
    have hH := lemmaH hu hr1
    rw [Bound, div_mul_cancel₀ x huR.ne'] at hH
    have hcount : (L52.boxSet u x).card ≤ L40.predCount m x := by
      refine L40.card_le_predCount fun n hn => ?_
      obtain ⟨hn1, k, hk, hkX⟩ := L52.mem_boxSet.mp hn
      refine ⟨⟨hn1, L40.reaches_trans ⟨k, hk⟩ hum⟩, by exact_mod_cast hn1, ?_⟩
      simpa using hkX 0 (Nat.zero_le _)
    have hcountR : ((L52.boxSet u x).card : ℝ) ≤ L40.predCount m x := by
      exact_mod_cast hcount
    have hr0 : 0 ≤ (x / u) ^ ((149 : ℝ) / 256) := Real.rpow_nonneg (by linarith) _
    have hcv := one_le_cv hu.2.1
    have hmain : (x / u) ^ ((149 : ℝ) / 256) ≤ bigK * L40.predCount m x := by
      calc (x / u) ^ ((149 : ℝ) / 256) ≤ cv (u % 27) * (x / u) ^ ((149 : ℝ) / 256) :=
            le_mul_of_one_le_left hr0 hcv
        _ ≤ bigK * (L52.boxSet u x).card := hH
        _ ≤ bigK * L40.predCount m x := mul_le_mul_of_nonneg_left hcountR bigK_nonneg
    -- Step E: undo the renormalizations, `x/m ≤ (64/3) (x/u)`.
    have hxmu : x / m ≤ 64 / 3 * (x / u) := by
      rw [div_le_iff₀ hmR, mul_div_assoc', div_mul_eq_mul_div, le_div_iff₀ huR]
      nlinarith
    have hpow : (x / m) ^ ((149 : ℝ) / 256) ≤
        (64 / 3 : ℝ) ^ ((149 : ℝ) / 256) * (x / u) ^ ((149 : ℝ) / 256) := by
      rw [← Real.mul_rpow (by norm_num) (by linarith)]
      exact Real.rpow_le_rpow hxm0 hxmu hexp
    -- Step F: the certified constant.
    have hcert := cert_large
    have h64 : 0 ≤ (64 / 3 : ℝ) ^ ((149 : ℝ) / 256) := Real.rpow_nonneg (by norm_num) _
    have hP0 : (0 : ℝ) ≤ L40.predCount m x := Nat.cast_nonneg _
    calc (1441224530791897 / 46687012164942079588 : ℝ) * (x / m) ^ ((149 : ℝ) / 256)
        ≤ (1441224530791897 / 46687012164942079588 : ℝ) *
          ((64 / 3 : ℝ) ^ ((149 : ℝ) / 256) * (bigK * L40.predCount m x)) := by
          refine mul_le_mul_of_nonneg_left (hpow.trans ?_) hc0
          exact mul_le_mul_of_nonneg_left hmain h64
      _ = (1441224530791897 / 46687012164942079588 : ℝ) *
          (64 / 3 : ℝ) ^ ((149 : ℝ) / 256) * bigK * L40.predCount m x := by ring
      _ ≤ 1 * L40.predCount m x := mul_le_mul_of_nonneg_right hcert hP0
      _ = L40.predCount m x := one_mul _

end Collatz.L148
