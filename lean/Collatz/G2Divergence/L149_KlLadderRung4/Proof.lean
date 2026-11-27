/-
Collatz/G2Divergence/L149_KlLadderRung4/Proof.lean -- proof of claim L149.

Wiki claim: wiki/theory/g2_divergence/b1/L149_kl_ladder_rung4 (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Consumed substrate (claim L52's Lemma F and Step A, with claim L40's
  Lemmas A, B(i) and D beneath them): the child `L52.kid w s =
  (2^s w - 1)/3` of a branch node (`L52.kid_spec`), the box-closure sets
  `L52.boxSet` behind `P*_w(X)` (`L52.mem_boxSet`, `L52.self_mem_boxSet`),
  children of non-cycle points are non-cycle (`L52.OnCycle.of_kid`), the
  ray-block recursion `L52.lemmaF` (stated there for an arbitrary finite
  shift set, never casing on the shift), and the designated fertile
  non-cycle seed `L52.exists_seed` at shift at most 6.
* Lemma D4 (the mod-81 window): the shifts `s = k0 + 2i` of one ray block
  are branch nodes (`branch_mod_three`), and the child's mod-27 residue is
  `r27 = ((2^s w mod 81) - 1)/3`, determined by `w mod 81`
  (`kid_mod27`); the term table of a class is `shifts m`, the eighteen
  shifts with fertile child.
* Certificate (Section 4): the pinned class vector `cvQ`, its lift minima
  `cminQ` over the three mod-81 lifts of `r27`, and the pinned weights
  `wtQ`, checked in exact rationals by kernel evaluation: the 54
  certificate inequalities (b) (`cert_b`), `c_max = c_71`, `c_min = 1`
  (`cvQ_bounds`, `cminQ_le`), and weight soundness (a) through the 64th
  power, `w(s)^64 2^(41 s) ≤ 3^41` (`wtQ_bounds`, `wt_le`), and, for the
  truncated shift `s = 1` at `delta = 1/32` (`rho = 2^(1/32)`), through
  the 2048th, `w(1)^2048 2^41 ≤ 1` (`wt_one_le`); the retardation floor
  (c) is `3 rho ≤ 4` (`rho_le`, from `3^32 < 2^63`), and `wt_mul_le`
  turns the weights into bounds on the child ratios `childRatio`.
* Lemmas G4 and H4: the class bound `Bound w r`
  (`c_{w mod 81} r^(41/64) ≤ K G`, `K = c_max (2^54)^(41/64) = 1/Delta`)
  holds on the base `r ≤ 2^smax = 2^54` (`bound_base`); a step applies
  Lemma F to the class's eighteen shifts with child ratios in the previous
  range (`childRatio_bounds`, `step_sum`, `shifts_spec`), and certificate
  inequality (b) closes it (`class_step`); induction over
  `r ≤ 2^54 rho^N`, i.e. `y ≤ smax + N delta`, gives every `r ≥ 1`
  (`lemmaH_range`, `lemmaH`). The infimum `H^m` and the minimum `M^{r27}`
  are replaced by quantifying the bound over every fertile non-cycle root
  and bounding each child's class value below by its lift minimum.
* `claim` runs Steps B-F: for `x < (64/3) m` the root alone and
  `cert_small` (`c_4^64 2^246 ≤ 3^41`); otherwise Lemma H4 at the seed `u`
  with `r = x/u`, the count `boxSet u x ⊆ Pred(m) ∩ [1, x]`,
  `x/m ≤ (64/3)(x/u)`, and the certified constant `cert_large`
  (`(c_4 c_max)^64 2^2460 ≤ 3^41`).
-/
import Collatz.G2Divergence.L149_KlLadderRung4.Statement
import Collatz.G2Divergence.L52_PredecessorFloorSharpened.Proof

namespace Collatz.L149

/-! Lemma D4 (the mod-81 window) -/

/-- `k0`: the first branch exponent on the ray of a fertile residue
`m (mod 81)`, `2` for `m ≡ 1 (mod 3)` and `1` for `m ≡ 2 (mod 3)`. -/
def k0 (m : ℕ) : ℕ :=
  if m % 3 = 1 then 2 else 1

/-- The child's exact mod-27 residue `r27 = ((2^s m mod 81) - 1)/3` at
shift `s` (Lemma D4(i)); it depends only on `m = w mod 81`. -/
def r27 (m s : ℕ) : ℕ :=
  (2 ^ s * m % 81 - 1) / 3

/-- The term table of class `m`: the shifts `s = k0 + 2i`, `i < 27`, of
one ray block whose child is fertile (`r27 ≢ 0 (mod 3)`). -/
def shifts (m : ℕ) : Finset ℕ :=
  ((Finset.range 27).image (fun i => k0 m + 2 * i)).filter (fun s => r27 m s % 3 ≠ 0)

/-- Consecutive branch nodes `2^(k0 + 2i) w` of a fertile `w` are
`≡ 1 (mod 3)`. -/
theorem branch_mod_three {w : ℕ} (hw : w % 3 ≠ 0) (i : ℕ) :
    2 ^ (k0 (w % 81) + 2 * i) * w % 3 = 1 := by
  have h4 : (2 ^ 2) ^ i % 3 = 1 := by
    rw [Nat.pow_mod]
    norm_num
  have hk : (w % 81) % 3 = w % 3 := Nat.mod_mod_of_dvd w (by norm_num)
  rw [pow_add, pow_mul, Nat.mul_mod, Nat.mul_mod (2 ^ k0 (w % 81)), h4]
  unfold k0
  rw [hk]
  have h : w % 3 = 1 ∨ w % 3 = 2 := by omega
  rcases h with h | h <;> simp [h]

/-- (Lemma D4(i)) The child `u = (z - 1)/3` of a branch node `z = 2^s w`
has `u mod 27 = ((z mod 81) - 1)/3`. -/
theorem kid_mod27 {w s : ℕ} (hs : 1 ≤ s) (h3 : 2 ^ s * w % 3 = 1) :
    L52.kid w s % 27 = r27 (w % 81) s := by
  obtain ⟨hk, -⟩ := L52.kid_spec hs h3
  unfold r27
  rw [Nat.mul_mod_mod]
  generalize 2 ^ s * w = N at *
  omega


/-! The certificate (Section 4) -/

/-- The class vector `c_m` on the fertile residues `m (mod 81)`, the
proof's pinned exact rationals (min-normalized, `c_79 = 1`, maximum
`c_71`; `0` off the fertile classes). -/
def cvQ (m : ℕ) : ℚ :=
  if m = 1 then 187708273 / 57871101 else
  if m = 2 then 241459182 / 57673273 else
  if m = 4 then 191043183 / 86163191 else
  if m = 5 then 85108955 / 39722124 else
  if m = 7 then 104060032 / 72881035 else
  if m = 8 then 131081981 / 46336585 else
  if m = 10 then 155110981 / 46435744 else
  if m = 11 then 168070751 / 48784502 else
  if m = 13 then 18402842 / 4853721 else
  if m = 14 then 197311163 / 88641050 else
  if m = 16 then 77644873 / 59695984 else
  if m = 17 then 1433977 / 352083 else
  if m = 19 then 216734199 / 85545566 else
  if m = 20 then 50787637 / 11475060 else
  if m = 22 then 285722923 / 79415928 else
  if m = 23 then 155863196 / 99608443 else
  if m = 25 then 102918643 / 98732195 else
  if m = 26 then 222651067 / 47881157 else
  if m = 28 then 302582161 / 87192517 else
  if m = 29 then 139143068 / 38342105 else
  if m = 31 then 204915598 / 99433071 else
  if m = 32 then 187329605 / 92382861 else
  if m = 34 then 22189625 / 19190073 else
  if m = 35 then 190712909 / 75474883 else
  if m = 37 then 238436873 / 63349723 else
  if m = 38 then 218443559 / 60008037 else
  if m = 40 then 102764568 / 33939035 else
  if m = 41 then 44001345 / 21149087 else
  if m = 43 then 5189233 / 3775789 else
  if m = 44 then 248294950 / 55354721 else
  if m = 46 then 182687075 / 74888142 else
  if m = 47 then 70958119 / 16384411 else
  if m = 49 then 298069045 / 90738122 else
  if m = 50 then 141265221 / 86926592 else
  if m = 52 then 69368965 / 69113857 else
  if m = 53 then 258272257 / 81882647 else
  if m = 55 then 67181995 / 23904787 else
  if m = 56 then 36915589 / 8330261 else
  if m = 58 then 189962705 / 98406658 else
  if m = 59 then 32864580 / 13612777 else
  if m = 61 then 91417250 / 68501671 else
  if m = 62 then 191994578 / 72320363 else
  if m = 64 then 194678609 / 61582297 else
  if m = 65 then 53764767 / 15876260 else
  if m = 67 then 162740425 / 64452437 else
  if m = 68 then 128650291 / 71365793 else
  if m = 70 then 117048870 / 75584581 else
  if m = 71 then 403527065 / 78874533 else
  if m = 73 then 133004157 / 54723080 else
  if m = 74 then 429400025 / 88520494 else
  if m = 76 then 298998402 / 72193543 else
  if m = 77 then 147456484 / 94583751 else
  if m = 79 then 1 else
  if m = 80 then 48874461 / 13053863 else
  0

/-- The proof's pinned weights `w(s)`, certified lower bounds on
`lambda^(-t(s))` (`wt_le`, `wt_one_le`; `0` off the shifts `1..54`). -/
def wtQ (s : ℕ) : ℚ :=
  if s = 1 then 683216414182932924987 / 692763139139392503808 else
  if s = 2 then 718847824475758395033 / 864322544959624314880 else
  if s = 3 then 204403104207267769881 / 383154302363314946048 else
  if s = 4 then 146175283997 / 427176650752 else
  if s = 5 then 125232707035510878573 / 570556516406134833152 else
  if s = 6 then 5661615643 / 40213199143 else
  if s = 7 then 31311893143 / 346724802314 else
  if s = 8 then 11733422980755403389 / 202557184279450746880 else
  if s = 9 then 32018865786 / 861739913261 else
  if s = 10 then 18803055346 / 788943732281 else
  if s = 11 then 14652465662 / 958463677343 else
  if s = 12 then 6909000697 / 704575478662 else
  if s = 13 then 2775817091795207229 / 441316814591545573376 else
  if s = 14 then 4168420137 / 1033185862813 else
  if s = 15 then 1376191485 / 531781441778 else
  if s = 16 then 134444436 / 80992440469 else
  if s = 17 then 111308052722322687 / 104538334867698483200 else
  if s = 18 then 1406947983275835 / 2060033938876792832 else
  if s = 19 then 421745707 / 962707477842 else
  if s = 20 then 264897151 / 942688704005 else
  if s = 21 then 169028164 / 937772365627 else
  if s = 22 then 50643343393181847 / 438034247941357568000 else
  if s = 23 then 74027597 / 998220973632 else
  if s = 24 then 34581291 / 726978525059 else
  if s = 25 then 17043987 / 558597406225 else
  if s = 26 then 18706689 / 955810919201 else
  if s = 27 then 8288375 / 660224740502 else
  if s = 28 then 6508556 / 808266146813 else
  if s = 29 then 3691837 / 714758950428 else
  if s = 30 then 3190079 / 962866026705 else
  if s = 31 then 1647104 / 775055474535 else
  if s = 32 then 184686814781469 / 135486180265841131520 else
  if s = 33 then 34759323685845 / 39753719263206047744 else
  if s = 34 then 447547 / 797980795453 else
  if s = 35 then 220521874382271 / 612989175885388054528 else
  if s = 36 then 18038402451333 / 78171157688364302336 else
  if s = 37 then 131879 / 890987184724 else
  if s = 38 then 1463510104749 / 15414834946191130624 else
  if s = 39 then 7730105993071 / 126933408859769798656 else
  if s = 40 then 39239 / 1004513472820 else
  if s = 41 then 8205 / 327464150036 else
  if s = 42 then 11969000100981 / 744715491478727557120 else
  if s = 43 then 9681 / 939074565781 else
  if s = 44 then 3170 / 479387230167 else
  if s = 45 then 3487 / 822103481373 else
  if s = 46 then 233001975591 / 85640951673141592064 else
  if s = 47 then 578 / 331205134123 else
  if s = 48 then 877 / 783458787746 else
  if s = 49 then 64271117691 / 89511689984986316800 else
  if s = 50 then 379 / 822906428032 else
  if s = 51 then 172872433503 / 585173070402069463040 else
  if s = 52 then 153545080689 / 810292527993939034112 else
  if s = 53 then 22548578283 / 185512181462028255232 else
  if s = 54 then 9186457819 / 117828051080268742656 else
  0

/-- `cmin_{r27}`, the least `c_m'` over the three mod-81 lifts
`m' ∈ {r27, r27 + 27, r27 + 54}` of the child's mod-27 residue. -/
def cminQ (r : ℕ) : ℚ :=
  min (min (cvQ r) (cvQ (r + 27))) (cvQ (r + 54))

/-- (Certificate inequalities (b)) For every fertile class `m (mod 81)`,
`c_m ≤ sum over the eighteen terms (s, r27) of cmin_{r27} w(s)`, an exact
rational comparison. -/
theorem cert_b : ∀ m < 81, m % 3 ≠ 0 →
    cvQ m ≤ ∑ s ∈ shifts m, cminQ (r27 m s) * wtQ s := by
  decide +kernel

/-- The class vector is positive with maximum `c_71` on the residues
`m < 81`, and min-normalized (`c_m ≥ 1`) on the fertile ones. -/
theorem cvQ_bounds : ∀ m < 81, 0 ≤ cvQ m ∧ cvQ m ≤ cvQ 71 ∧ (m % 3 ≠ 0 → 1 ≤ cvQ m) := by
  decide +kernel

/-- `c_m ≥ cmin_{m mod 27}` on the fertile residues: `m` is one of the
three lifts of `m mod 27`. -/
theorem cminQ_le : ∀ m < 81, m % 3 ≠ 0 → cminQ (m % 27) ≤ cvQ m := by
  decide +kernel

/-- (Hypothesis (a), integer form, `s ≥ 2`) `w(s)^64 2^(41 s) ≤ 3^41`, and
the weights are nonnegative. -/
theorem wtQ_bounds : ∀ s < 55, 0 ≤ wtQ s ∧ (2 ≤ s → wtQ s ^ 64 * 2 ^ (41 * s) ≤ 3 ^ 41) := by
  decide +kernel


/-- The class vector in `ℝ`. -/
noncomputable def cv (m : ℕ) : ℝ :=
  cvQ m

/-- The lift minima in `ℝ`. -/
noncomputable def cmin (r : ℕ) : ℝ :=
  cminQ r

/-- The weights in `ℝ`. -/
noncomputable def wt (s : ℕ) : ℝ :=
  wtQ s

/-- The induction step `rho = 2^delta`, `delta = 1/32`. -/
noncomputable def rho : ℝ :=
  (2 : ℝ) ^ ((1 : ℝ) / 32)

/-- The renormalized child ratio: the exact `3r/2^s` for `s ≥ 2`, and
the truncated `r/rho` for the advanced shift `s = 1`. -/
noncomputable def childRatio (r : ℝ) (s : ℕ) : ℝ :=
  if s = 1 then r / rho else 3 * r / 2 ^ s

/-- The constant `K = c_max * lambda^smax = c_71 * (2^54)^(41/64)`, so that
`Delta = 1/K`. -/
noncomputable def bigK : ℝ :=
  cv 71 * ((2 : ℝ) ^ 54) ^ ((41 : ℝ) / 64)

/-- The class vector is nonnegative on the residues `m < 81`. -/
theorem cv_nonneg {m : ℕ} (hm : m < 81) : 0 ≤ cv m := by
  unfold cv
  exact_mod_cast (cvQ_bounds m hm).1

/-- `c_max = c_71`. -/
theorem cv_le_max {m : ℕ} (hm : m < 81) : cv m ≤ cv 71 := by
  unfold cv
  exact_mod_cast (cvQ_bounds m hm).2.1

/-- The class vector is min-normalized: `c_{u mod 81} ≥ c_79 = 1` for
fertile `u`. -/
theorem one_le_cv {u : ℕ} (hu : u % 3 ≠ 0) : 1 ≤ cv (u % 81) := by
  have h3 : u % 81 % 3 ≠ 0 := by omega
  unfold cv
  exact_mod_cast (cvQ_bounds (u % 81) (Nat.mod_lt u (by norm_num))).2.2 h3

/-- `c_{u mod 81} ≥ cmin_{u mod 27}` for fertile `u`: `u mod 81` is a lift
of `u mod 27`. -/
theorem cmin_le_cv {u : ℕ} (hu : u % 3 ≠ 0) : cmin (u % 27) ≤ cv (u % 81) := by
  have h3 : u % 81 % 3 ≠ 0 := by omega
  have h27 : u % 81 % 27 = u % 27 := Nat.mod_mod_of_dvd u (by norm_num)
  have h := cminQ_le (u % 81) (Nat.mod_lt u (by norm_num)) h3
  rw [h27] at h
  unfold cmin cv
  exact_mod_cast h

/-- The lift minima are nonnegative. -/
theorem cmin_nonneg (r : ℕ) (hr : r < 27) : 0 ≤ cmin r := by
  unfold cmin cminQ
  have h1 := (cvQ_bounds r (by omega)).1
  have h2 := (cvQ_bounds (r + 27) (by omega)).1
  have h3 := (cvQ_bounds (r + 54) (by omega)).1
  exact_mod_cast le_min (le_min h1 h2) h3

/-- The weights are nonnegative. -/
theorem wt_nonneg (s : ℕ) (h2 : s ≤ 54) : 0 ≤ wt s := by
  unfold wt
  exact_mod_cast (wtQ_bounds s (by omega)).1

/-- A `41/64` power is bounded through the 64th power:
`a^64 ≤ b^41` gives `a ≤ b^(41/64)`. -/
theorem le_rpow_of_pow_le {a b : ℝ} (hb : 0 ≤ b) (h : a ^ 64 ≤ b ^ 41) :
    a ≤ b ^ ((41 : ℝ) / 64) := by
  have hpow : (b ^ ((41 : ℝ) / 64)) ^ (64 : ℕ) = b ^ 41 := by
    rw [← Real.rpow_mul_natCast hb]
    norm_num
  refine le_of_pow_le_pow_left₀ (n := 64) (by norm_num) (Real.rpow_nonneg hb _) ?_
  rw [hpow]
  exact h

/-- `rho^32 = 2`. -/
theorem rho_pow : rho ^ 32 = 2 := by
  rw [rho, ← Real.rpow_mul_natCast (by norm_num)]
  norm_num

/-- `rho > 1`. -/
theorem one_lt_rho : 1 < rho :=
  Real.one_lt_rpow (by norm_num) (by norm_num)

/-- (Hypothesis (c), retardation floor) `rho ≤ 4/3`, from `2 ≤ (4/3)^32`
(`3^32 < 2^63`): every untruncated shift `s ≥ 2` is retarded by at least
`delta`. -/
theorem rho_le : 3 * rho ≤ 4 := by
  have h : rho ^ 32 ≤ (4 / 3 : ℝ) ^ 32 := by
    rw [rho_pow]
    norm_num
  have := le_of_pow_le_pow_left₀ (by norm_num) (by norm_num) h
  linarith

/-- (Hypothesis (a), weight soundness, `s ≥ 2`)
`w(s) ≤ (3/2^s)^(41/64) = lambda^(-(s - alpha))`. -/
theorem wt_le (s : ℕ) (h1 : 2 ≤ s) (h2 : s ≤ 54) :
    wt s ≤ (3 / 2 ^ s : ℝ) ^ ((41 : ℝ) / 64) := by
  refine le_rpow_of_pow_le (by positivity) ?_
  have hQ := (wtQ_bounds s (by omega)).2 h1
  have hR : (wt s) ^ 64 * (2 : ℝ) ^ (41 * s) ≤ 3 ^ 41 := by
    unfold wt
    exact_mod_cast hQ
  rw [div_pow, ← pow_mul, le_div_iff₀ (by positivity), mul_comm s 41]
  exact hR

/-- (Hypothesis (a), weight soundness, `s = 1`) `w(1)^2048 2^41 ≤ 1`,
so `w(1) rho^(41/64) ≤ 1`. -/
theorem wt_one_le : wt 1 * rho ^ ((41 : ℝ) / 64) ≤ 1 := by
  have h2 : (0 : ℝ) ≤ 2 ^ ((41 : ℝ) / 2048) := Real.rpow_nonneg (by norm_num) _
  have hr : rho ^ ((41 : ℝ) / 64) = (2 : ℝ) ^ ((41 : ℝ) / 2048) := by
    rw [rho, ← Real.rpow_mul (by norm_num)]
    norm_num
  have hpow : ((2 : ℝ) ^ ((41 : ℝ) / 2048)) ^ (2048 : ℕ) = 2 ^ 41 := by
    rw [← Real.rpow_mul_natCast (by norm_num)]
    norm_num
  rw [hr]
  refine le_of_pow_le_pow_left₀ (n := 2048) (by norm_num) (by norm_num) ?_
  have hw : wt 1 = 683216414182932924987 / 692763139139392503808 := by
    norm_num [wt, wtQ]
  rw [mul_pow, hpow, hw, one_pow, div_pow, div_mul_eq_mul_div, div_le_one (by positivity)]
  exact_mod_cast (by decide +kernel : (683216414182932924987 : ℕ) ^ 2048 * 2 ^ 41 ≤
    692763139139392503808 ^ 2048)

/-- The weights bound the child ratios: `w(s) r^(41/64) ≤ (r_s')^(41/64)`. -/
theorem wt_mul_le (s : ℕ) (h1 : 1 ≤ s) (h2 : s ≤ 54) {r : ℝ} (hr : 0 ≤ r) :
    wt s * r ^ ((41 : ℝ) / 64) ≤ childRatio r s ^ ((41 : ℝ) / 64) := by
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
    have h0 := Real.rpow_nonneg hr ((41 : ℝ) / 64)
    nlinarith


/-! Lemma H4 (linear growth by monotone induction) -/

/-- The class bound at renormalized ratio `r = 2^y`:
`Delta c_{w mod 81} lambda^y ≤ G_w(y)`, written `c r^(41/64) ≤ K * G`. -/
def Bound (w : ℕ) (r : ℝ) : Prop :=
  cv (w % 81) * r ^ ((41 : ℝ) / 64) ≤ bigK * (L52.boxSet w (r * w)).card

/-- `K ≥ 0`. -/
theorem bigK_nonneg : 0 ≤ bigK :=
  mul_nonneg (cv_nonneg (by norm_num)) (Real.rpow_nonneg (by norm_num) _)

/-- (Lemma H4, base) For `1 ≤ r ≤ 2^smax = 2^54`, the root alone gives
`G ≥ 1 ≥ Delta c r^(41/64)`. -/
theorem bound_base {w : ℕ} (hw : w % 2 = 1) {r : ℝ} (hr1 : 1 ≤ r) (hr : r ≤ 2 ^ 54) :
    Bound w r := by
  have hw1 : 1 ≤ w := by omega
  have hw81 : w % 81 < 81 := Nat.mod_lt w (by norm_num)
  have hmem : w ∈ L52.boxSet w (r * w) := by
    refine L52.self_mem_boxSet hw1 ?_
    have : (0 : ℝ) ≤ w := Nat.cast_nonneg w
    nlinarith
  have hcard : (1 : ℝ) ≤ (L52.boxSet w (r * w)).card := by
    exact_mod_cast Finset.card_pos.mpr ⟨w, hmem⟩
  have hpow : r ^ ((41 : ℝ) / 64) ≤ ((2 : ℝ) ^ 54) ^ ((41 : ℝ) / 64) :=
    Real.rpow_le_rpow (by linarith) hr (by norm_num)
  have hpow0 : 0 ≤ r ^ ((41 : ℝ) / 64) := Real.rpow_nonneg (by linarith) _
  calc cv (w % 81) * r ^ ((41 : ℝ) / 64) ≤ cv 71 * ((2 : ℝ) ^ 54) ^ ((41 : ℝ) / 64) :=
        mul_le_mul (cv_le_max hw81) hpow hpow0 (cv_nonneg (by norm_num))
    _ = bigK * 1 := by rw [bigK, mul_one]
    _ ≤ bigK * (L52.boxSet w (r * w)).card := mul_le_mul_of_nonneg_left hcard bigK_nonneg

/-- The child ratios stay in the induction range: for
`2^54 < r ≤ 2^54 rho^(N+1)` and `1 ≤ s ≤ 54`, `1 ≤ r_s' ≤ 2^54 rho^N`
(Lemma G4's retardations are at least `delta`), and `r_s' ≤ 3r/2^s` (the
child's box fits in `w`'s). -/
theorem childRatio_bounds {s N : ℕ} (h1 : 1 ≤ s) (h2 : s ≤ 54) {r : ℝ} (hr : 2 ^ 54 < r)
    (hrN : r ≤ 2 ^ 54 * rho ^ (N + 1)) :
    1 ≤ childRatio r s ∧ childRatio r s ≤ 2 ^ 54 * rho ^ N ∧
      childRatio r s ≤ 3 * r / 2 ^ s := by
  have hrho1 := one_lt_rho
  have hrho0 : 0 < rho := lt_trans one_pos hrho1
  have hrho4 := rho_le
  have hpowN : 0 < rho ^ N := pow_pos hrho0 N
  have hdiv : r / rho ≤ 2 ^ 54 * rho ^ N := by
    rw [div_le_iff₀ hrho0, mul_assoc, ← pow_succ]
    exact hrN
  rcases h1.lt_or_eq with h | h
  · have hs : s ≠ 1 := by omega
    simp only [childRatio, hs, ↓reduceIte]
    have hp4 : (4 : ℝ) ≤ 2 ^ s := by
      calc (4 : ℝ) = 2 ^ 2 := by norm_num
        _ ≤ 2 ^ s := pow_le_pow_right₀ (by norm_num) h
    have hp54 : (2 : ℝ) ^ s ≤ 2 ^ 54 := pow_le_pow_right₀ (by norm_num) h2
    have hp0 : (0 : ℝ) < 2 ^ s := by positivity
    refine ⟨?_, ?_, le_refl _⟩
    · rw [le_div_iff₀ hp0]
      linarith
    · refine le_trans ?_ hdiv
      rw [div_le_div_iff₀ hp0 hrho0]
      nlinarith
  · subst h
    simp only [childRatio, ↓reduceIte]
    have h54 : (1 : ℝ) ≤ 2 ^ 54 := by norm_num
    refine ⟨?_, hdiv, ?_⟩
    · rw [le_div_iff₀ hrho0]
      nlinarith
    · rw [div_le_div_iff₀ hrho0 (by norm_num)]
      nlinarith

/-- (Lemmas F and G4) One induction step: for a fertile non-cycle `w`, a
set `S` of branch-node shifts `s ≤ smax` with fertile children, and the
induction hypothesis on the range `[1, 2^54 rho^N]`, the sum of the
children's certified contributions bounds `K * G_w`. -/
theorem step_sum {w : ℕ} (hw : L52.Fertile w) {r : ℝ} (hr : 2 ^ 54 < r) {N : ℕ}
    (hrN : r ≤ 2 ^ 54 * rho ^ (N + 1))
    (ih : ∀ v, L52.Fertile v → ∀ r' : ℝ, 1 ≤ r' → r' ≤ 2 ^ 54 * rho ^ N → Bound v r')
    (S : Finset ℕ)
    (hS : ∀ s ∈ S, 1 ≤ s ∧ s ≤ 54 ∧ 2 ^ s * w % 3 = 1 ∧ L52.kid w s % 3 ≠ 0) :
    ∑ s ∈ S, cmin (L52.kid w s % 27) * wt s * r ^ ((41 : ℝ) / 64) ≤
      bigK * (L52.boxSet w (r * w)).card := by
  obtain ⟨hwodd, -, hnc⟩ := hw
  have hr0 : (0 : ℝ) ≤ r := by linarith
  -- Lemma F with the child boxes `r_s' * kid w s`.
  have hF := L52.lemmaF hwodd hnc (X := r * w) S (fun s => childRatio r s * L52.kid w s) (by
    intro s hs
    obtain ⟨hs1, hs54, hs3, -⟩ := hS s hs
    obtain ⟨hk, -⟩ := L52.kid_spec hs1 hs3
    obtain ⟨-, -, hle⟩ := childRatio_bounds hs1 hs54 hr hrN
    have hp54 : (2 : ℝ) ^ s ≤ 2 ^ 54 := pow_le_pow_right₀ (by norm_num) hs54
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
  calc ∑ s ∈ S, cmin (L52.kid w s % 27) * wt s * r ^ ((41 : ℝ) / 64)
      ≤ ∑ s ∈ S, bigK *
          ((L52.boxSet (L52.kid w s) (childRatio r s * L52.kid w s)).card : ℝ) := by
        refine Finset.sum_le_sum fun s hs => ?_
        obtain ⟨hs1, hs54, hs3, hk3⟩ := hS s hs
        obtain ⟨hk, hkodd⟩ := L52.kid_spec hs1 hs3
        obtain ⟨hlo, hhi, -⟩ := childRatio_bounds hs1 hs54 hr hrN
        have hkf : L52.Fertile (L52.kid w s) :=
          ⟨hkodd, hk3, fun hc => hnc (L52.OnCycle.of_kid hkodd hk hc)⟩
        have hb := ih (L52.kid w s) hkf (childRatio r s) hlo hhi
        have hwt := wt_mul_le s hs1 hs54 hr0
        have hwt0 : 0 ≤ wt s * r ^ ((41 : ℝ) / 64) :=
          mul_nonneg (wt_nonneg s hs54) (Real.rpow_nonneg hr0 _)
        calc cmin (L52.kid w s % 27) * wt s * r ^ ((41 : ℝ) / 64)
            = cmin (L52.kid w s % 27) * (wt s * r ^ ((41 : ℝ) / 64)) := by ring
          _ ≤ cv (L52.kid w s % 81) * (wt s * r ^ ((41 : ℝ) / 64)) :=
            mul_le_mul_of_nonneg_right (cmin_le_cv hk3) hwt0
          _ ≤ cv (L52.kid w s % 81) * childRatio r s ^ ((41 : ℝ) / 64) :=
            mul_le_mul_of_nonneg_left hwt (cv_nonneg (Nat.mod_lt _ (by norm_num)))
          _ ≤ _ := hb
    _ = bigK * ((∑ s ∈ S,
          (L52.boxSet (L52.kid w s) (childRatio r s * L52.kid w s)).card : ℕ) : ℝ) := by
        rw [Nat.cast_sum, Finset.mul_sum]
    _ ≤ bigK * (L52.boxSet w (r * w)).card := by
        refine mul_le_mul_of_nonneg_left ?_ bigK_nonneg
        exact_mod_cast hF

/-- (Lemma G4 with certificate inequality (b)) The step for one class: if
the class's terms certify `c_m ≤ sum cmin_{r27} w(s)`, the bound
propagates from `[1, 2^54 rho^N]` to `r`. -/
theorem class_step {w : ℕ} (hw : L52.Fertile w) {r : ℝ} (hr : 2 ^ 54 < r) {N : ℕ}
    (hrN : r ≤ 2 ^ 54 * rho ^ (N + 1))
    (ih : ∀ v, L52.Fertile v → ∀ r' : ℝ, 1 ≤ r' → r' ≤ 2 ^ 54 * rho ^ N → Bound v r')
    (S : Finset ℕ)
    (hS : ∀ s ∈ S, 1 ≤ s ∧ s ≤ 54 ∧ 2 ^ s * w % 3 = 1 ∧ L52.kid w s % 3 ≠ 0)
    (hcert : cv (w % 81) ≤ ∑ s ∈ S, cmin (L52.kid w s % 27) * wt s) : Bound w r := by
  have h0 : 0 ≤ r ^ ((41 : ℝ) / 64) := Real.rpow_nonneg (by linarith) _
  calc cv (w % 81) * r ^ ((41 : ℝ) / 64)
      ≤ (∑ s ∈ S, cmin (L52.kid w s % 27) * wt s) * r ^ ((41 : ℝ) / 64) :=
        mul_le_mul_of_nonneg_right hcert h0
    _ = ∑ s ∈ S, cmin (L52.kid w s % 27) * wt s * r ^ ((41 : ℝ) / 64) := Finset.sum_mul _ _ _
    _ ≤ _ := step_sum hw hr hrN ih S hS

/-- (Lemma G4) The term table of `w mod 81` is a valid shift set for `w`:
each shift `s = k0 + 2i ≤ 54` is a branch node of `w` with a fertile child,
and the class's certificate inequality holds with the children's exact
mod-27 residues. -/
theorem shifts_spec {w : ℕ} (hw : w % 3 ≠ 0) :
    (∀ s ∈ shifts (w % 81), 1 ≤ s ∧ s ≤ 54 ∧ 2 ^ s * w % 3 = 1 ∧ L52.kid w s % 3 ≠ 0) ∧
      cv (w % 81) ≤ ∑ s ∈ shifts (w % 81), cmin (L52.kid w s % 27) * wt s := by
  have hk0 : 1 ≤ k0 (w % 81) ∧ k0 (w % 81) ≤ 2 := by
    unfold k0
    split_ifs <;> omega
  have hmem : ∀ s ∈ shifts (w % 81), 1 ≤ s ∧ s ≤ 54 ∧ 2 ^ s * w % 3 = 1 ∧
      L52.kid w s % 27 = r27 (w % 81) s ∧ r27 (w % 81) s % 3 ≠ 0 := by
    intro s hs
    simp only [shifts, Finset.mem_filter, Finset.mem_image, Finset.mem_range] at hs
    obtain ⟨⟨i, hi, rfl⟩, hr⟩ := hs
    have h3 := branch_mod_three hw i
    exact ⟨by omega, by omega, h3, kid_mod27 (by omega) h3, hr⟩
  refine ⟨fun s hs => ?_, ?_⟩
  · obtain ⟨h1, h54, h3, h27, hr⟩ := hmem s hs
    refine ⟨h1, h54, h3, ?_⟩
    rw [← Nat.mod_mod_of_dvd (L52.kid w s) (by norm_num : 3 ∣ 27), h27]
    exact hr
  · have hw3 : w % 81 % 3 ≠ 0 := by omega
    have hc := cert_b (w % 81) (Nat.mod_lt w (by norm_num)) hw3
    rw [Finset.sum_congr rfl fun s hs => by rw [(hmem s hs).2.2.2.1]]
    unfold cv cmin wt
    exact_mod_cast hc

/-- (Lemma H4, the induction over `y ∈ [0, smax + N delta]`) The class
bound holds for every fertile non-cycle root on the range
`1 ≤ r ≤ 2^54 rho^N`. -/
theorem lemmaH_range (N : ℕ) :
    ∀ w, L52.Fertile w → ∀ r : ℝ, 1 ≤ r → r ≤ 2 ^ 54 * rho ^ N → Bound w r := by
  induction N with
  | zero =>
    intro w hw r hr1 hr
    exact bound_base hw.1 hr1 (by simpa using hr)
  | succ N ih =>
    intro w hw r hr1 hrN
    rcases le_or_gt r (2 ^ 54) with hr | hr
    · exact bound_base hw.1 hr1 hr
    · obtain ⟨hS, hcert⟩ := shifts_spec hw.2.1
      exact class_step hw hr hrN ih (shifts (w % 81)) hS hcert

/-- (Lemma H4) `Delta c_{w mod 81} lambda^y ≤ G_w(y)` for every fertile
non-cycle root `w` and every real `y ≥ 0` (`r = 2^y ≥ 1`). -/
theorem lemmaH {w : ℕ} (hw : L52.Fertile w) {r : ℝ} (hr : 1 ≤ r) : Bound w r := by
  obtain ⟨N, hN⟩ := pow_unbounded_of_one_lt (r / 2 ^ 54) one_lt_rho
  refine lemmaH_range N w hw r hr ?_
  rw [div_lt_iff₀ (by norm_num)] at hN
  linarith


/-! The theorem (Steps A-F) -/

/-- (Step B certificate) `c_4 (64/3)^(41/64) ≤ 1`, from
`c_4^64 2^246 ≤ 3^41`. -/
theorem cert_small :
    (236623599 / 222935164968095780060 : ℝ) * (64 / 3 : ℝ) ^ ((41 : ℝ) / 64) ≤ 1 := by
  have h : (236623599 / 222935164968095780060 : ℝ) ≤ (3 / 64 : ℝ) ^ ((41 : ℝ) / 64) :=
    le_rpow_of_pow_le (by norm_num) (by norm_num)
  have h1 : (3 / 64 : ℝ) ^ ((41 : ℝ) / 64) * (64 / 3 : ℝ) ^ ((41 : ℝ) / 64) = 1 := by
    rw [← Real.mul_rpow (by norm_num) (by norm_num)]
    norm_num
  have h0 : (0 : ℝ) ≤ (64 / 3 : ℝ) ^ ((41 : ℝ) / 64) := Real.rpow_nonneg (by norm_num) _
  nlinarith

/-- (Step F certificate) `c_4 (64/3)^(41/64) K ≤ 1`, i.e.
`c_4 ≤ Delta (3/64)^(41/64)`, from `(c_4 c_max)^64 2^2460 ≤ 3^41`. -/
theorem cert_large :
    (236623599 / 222935164968095780060 : ℝ) * (64 / 3 : ℝ) ^ ((41 : ℝ) / 64) * bigK ≤ 1 := by
  have hc : cv 71 = 403527065 / 78874533 := by
    norm_num [cv, cvQ]
  have h : (236623599 / 222935164968095780060 : ℝ) * cv 71 ≤
      (3 / 2 ^ 60 : ℝ) ^ ((41 : ℝ) / 64) :=
    le_rpow_of_pow_le (by norm_num) (by rw [hc]; norm_num)
  have h1 : (3 / 2 ^ 60 : ℝ) ^ ((41 : ℝ) / 64) *
      ((64 / 3 : ℝ) ^ ((41 : ℝ) / 64) * ((2 : ℝ) ^ 54) ^ ((41 : ℝ) / 64)) = 1 := by
    rw [← Real.mul_rpow (by norm_num) (by norm_num),
      ← Real.mul_rpow (by norm_num) (by norm_num)]
    norm_num
  have h0 : (0 : ℝ) ≤ (64 / 3 : ℝ) ^ ((41 : ℝ) / 64) * ((2 : ℝ) ^ 54) ^ ((41 : ℝ) / 64) :=
    mul_nonneg (Real.rpow_nonneg (by norm_num) _) (Real.rpow_nonneg (by norm_num) _)
  have hK : (236623599 / 222935164968095780060 : ℝ) * (64 / 3 : ℝ) ^ ((41 : ℝ) / 64) * bigK =
      (236623599 / 222935164968095780060 : ℝ) * cv 71 *
        ((64 / 3 : ℝ) ^ ((41 : ℝ) / 64) * ((2 : ℝ) ^ 54) ^ ((41 : ℝ) / 64)) := by
    rw [bigK]
    ring
  rw [hK]
  nlinarith

/-- The predecessor floor at the fourth ladder rung, `41/64`. -/
theorem claim : statement := by
  intro m hm hm3 x hx
  have hm3' : m % 3 ≠ 0 := fun h => hm3 (Nat.dvd_of_mod_eq_zero h)
  have hmR : (0 : ℝ) < m := by exact_mod_cast hm
  have hexp : (0 : ℝ) ≤ 41 / 64 := by norm_num
  have hxm0 : 0 ≤ x / m := div_nonneg (by linarith) hmR.le
  have hc0 : (0 : ℝ) ≤ 236623599 / 222935164968095780060 := by norm_num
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
    -- Steps C-D: seed at `u` and apply Lemma H4 at `r = x/u`.
    have hH := lemmaH hu hr1
    rw [Bound, div_mul_cancel₀ x huR.ne'] at hH
    have hcount : (L52.boxSet u x).card ≤ L40.predCount m x := by
      refine L40.card_le_predCount fun n hn => ?_
      obtain ⟨hn1, k, hk, hkX⟩ := L52.mem_boxSet.mp hn
      refine ⟨⟨hn1, L40.reaches_trans ⟨k, hk⟩ hum⟩, by exact_mod_cast hn1, ?_⟩
      simpa using hkX 0 (Nat.zero_le _)
    have hcountR : ((L52.boxSet u x).card : ℝ) ≤ L40.predCount m x := by
      exact_mod_cast hcount
    have hr0 : 0 ≤ (x / u) ^ ((41 : ℝ) / 64) := Real.rpow_nonneg (by linarith) _
    have hcv := one_le_cv hu.2.1
    have hmain : (x / u) ^ ((41 : ℝ) / 64) ≤ bigK * L40.predCount m x := by
      calc (x / u) ^ ((41 : ℝ) / 64) ≤ cv (u % 81) * (x / u) ^ ((41 : ℝ) / 64) :=
            le_mul_of_one_le_left hr0 hcv
        _ ≤ bigK * (L52.boxSet u x).card := hH
        _ ≤ bigK * L40.predCount m x := mul_le_mul_of_nonneg_left hcountR bigK_nonneg
    -- Step E: undo the renormalizations, `x/m ≤ (64/3) (x/u)`.
    have hxmu : x / m ≤ 64 / 3 * (x / u) := by
      rw [div_le_iff₀ hmR, mul_div_assoc', div_mul_eq_mul_div, le_div_iff₀ huR]
      nlinarith
    have hpow : (x / m) ^ ((41 : ℝ) / 64) ≤
        (64 / 3 : ℝ) ^ ((41 : ℝ) / 64) * (x / u) ^ ((41 : ℝ) / 64) := by
      rw [← Real.mul_rpow (by norm_num) (by linarith)]
      exact Real.rpow_le_rpow hxm0 hxmu hexp
    -- Step F: the certified constant.
    have hcert := cert_large
    have h64 : 0 ≤ (64 / 3 : ℝ) ^ ((41 : ℝ) / 64) := Real.rpow_nonneg (by norm_num) _
    have hP0 : (0 : ℝ) ≤ L40.predCount m x := Nat.cast_nonneg _
    calc (236623599 / 222935164968095780060 : ℝ) * (x / m) ^ ((41 : ℝ) / 64)
        ≤ (236623599 / 222935164968095780060 : ℝ) *
          ((64 / 3 : ℝ) ^ ((41 : ℝ) / 64) * (bigK * L40.predCount m x)) := by
          refine mul_le_mul_of_nonneg_left (hpow.trans ?_) hc0
          exact mul_le_mul_of_nonneg_left hmain h64
      _ = (236623599 / 222935164968095780060 : ℝ) * (64 / 3 : ℝ) ^ ((41 : ℝ) / 64) * bigK *
          L40.predCount m x := by ring
      _ ≤ 1 * L40.predCount m x := mul_le_mul_of_nonneg_right hcert hP0
      _ = L40.predCount m x := one_mul _

end Collatz.L149
