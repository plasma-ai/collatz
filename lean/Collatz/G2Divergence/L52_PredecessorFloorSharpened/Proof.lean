/-
Collatz/G2Divergence/L52_PredecessorFloorSharpened/Proof.lean -- proof of
claim L52.

Wiki claim: wiki/theory/g2_divergence/b1/L52_predecessor_floor_sharpened
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Consumed substrate (claim L40's Lemmas A, B(i), D): the ray walk
  `L40.iterate_two_pow_mul`, `L40.reaches_trans`, and the two designated
  fertile children `L40.child m c` of the first mod-9 window, at shift
  `L40.childExp m c ≤ 6` (`L40.child_spec`, `L40.child_reaches`).
* Ray geometry and cycles (Section 0): the child `kid w s = (2^s w - 1)/3`
  of a branch node is odd with `3u + 1 = 2^s w` (`kid_spec`); its orbit
  climbs and walks the ray down (`iterate_kid_add`, `iterate_kid_le`),
  and an odd value it reaches after a step is reached from the parent
  (`kid_odd_target`). `OnCycle` is periodicity; a cycle point lies in
  the forward orbit of its orbit (`OnCycle.mem_orbit`), and children of
  non-cycle points are non-cycle (`OnCycle.of_kid`, Lemma F(iii)).
* Box-closure counts: `boxSet w X` is the set behind `P*_w(X)`
  (`mem_boxSet`), monotone in `X` (`boxSet_mono`) and containing `w`
  (`self_mem_boxSet`); `G_w(y)` is its card at `X = 2^y w`, written with
  the ratio `r = 2^y`.
* Lemma F (`lemmaF`): the children's box sets inject into `boxSet w X`
  and are pairwise disjoint for non-cycle `w` (`kid_orbit_disjoint`).
* Certificate (Section 4): the class vector `cv`, its lift minima
  `cmin` (`cmin_le_cv`), and this module's own weights `wt`, certified by
  integer powers through the 64th power (`le_rpow_of_pow_le`, `wt_le`)
  and, for the truncated shift `s = 1` at `delta = 1/16`
  (`rho = 2^(1/16)`), through the 1024th (`wt_one_le`); `wt_mul_le`
  turns them into bounds on the child ratios `childRatio`.
* Lemmas G and H: the class bound `Bound w r`
  (`c_{w mod 9} r^(27/64) ≤ K G`, `K = c_max 4096^(27/64) = 1/Delta`)
  holds on the base `r ≤ 2^smax = 4096` (`bound_base`); a step applies
  Lemma F to a class's four fertile shifts with child ratios in the
  previous range (`childRatio_bounds`, `step_sum`), and certificate
  inequality (b) closes it (`class_step`); induction over
  `r ≤ 4096 rho^N`, i.e. `y ≤ smax + N delta`, gives every `r ≥ 1`
  (`lemmaH_range`, `lemmaH`). The infimum `H^m` is replaced by
  quantifying the bound over every fertile non-cycle root of the class.
* Step A (`exists_seed`): of the two designated children, at most one
  lies in the forward orbit of `m` (`first_visit_order`,
  `not_both_in_orbit`), so one is non-cycle.
* `claim` runs Steps B-F: for `x < (64/3) m` the root alone and
  `cert_small`; otherwise Lemma H at the seed `u` with `r = x/u`, the
  count `boxSet u x ⊆ Pred(m) ∩ [1, x]`, `x/m ≤ (64/3)(x/u)`, and the
  certified constant `cert_large`
  (`(c_* c_max)^64 2^486 ≤ 3^27`).
-/
import Collatz.G2Divergence.L52_PredecessorFloorSharpened.Statement
import Collatz.G2Divergence.L40_RootUniformPredecessorPressure.Proof
import Mathlib.Tactic.IntervalCases

namespace Collatz.L52

/-! Ray geometry and cycles (Section 0) -/

/-- `w` lies on a `C`-cycle: some positive iterate returns to `w`. -/
def OnCycle (w : ℕ) : Prop :=
  ∃ p : ℕ, 0 < p ∧ collatzC^[p] w = w

/-- The odd preimage `(2^s w - 1)/3` of the branch node `2^s w`. -/
def kid (w s : ℕ) : ℕ :=
  (2 ^ s * w - 1) / 3

/-- For a branch node `2^s w` (`s ≥ 1`, `2^s w ≡ 1 (mod 3)`), the child
`u = kid w s` satisfies `3u + 1 = 2^s w` exactly and is odd. -/
theorem kid_spec {w s : ℕ} (hs : 1 ≤ s) (h3 : 2 ^ s * w % 3 = 1) :
    3 * kid w s + 1 = 2 ^ s * w ∧ kid w s % 2 = 1 := by
  have hev : 2 ^ s * w % 2 = 0 :=
    Nat.mod_eq_zero_of_dvd (dvd_mul_of_dvd_left (dvd_pow_self 2 (by omega)) w)
  unfold kid
  generalize 2 ^ s * w = N at *
  omega

/-- From an odd preimage `u` of the branch node `2^a v`, the orbit climbs
to `2^a v` and walks the ray down: `C^(a+1+j)(u) = C^j(v)`. -/
theorem iterate_kid_add {u v a : ℕ} (hu : u % 2 = 1) (h : 3 * u + 1 = 2 ^ a * v) (j : ℕ) :
    collatzC^[a + 1 + j] u = collatzC^[j] v := by
  rw [add_comm, Function.iterate_add_apply, Function.iterate_succ_apply, collatzC_of_odd hu, h,
    L40.iterate_two_pow_mul]

/-- The forced segment from `u` to `v` stays below the branch node:
`C^i(u) ≤ 2^a v` for `1 ≤ i ≤ a + 1`. -/
theorem iterate_kid_le {u v a i : ℕ} (hu : u % 2 = 1) (h : 3 * u + 1 = 2 ^ a * v)
    (hi1 : 1 ≤ i) (hi : i ≤ a + 1) : collatzC^[i] u ≤ 2 ^ a * v := by
  obtain ⟨i, rfl⟩ : ∃ i', i = i' + 1 := ⟨i - 1, by omega⟩
  have hsplit : 2 ^ a * v = 2 ^ i * (2 ^ (a - i) * v) := by
    rw [← mul_assoc, ← pow_add, show i + (a - i) = a by omega]
  rw [Function.iterate_succ_apply, collatzC_of_odd hu, h, hsplit, L40.iterate_two_pow_mul]
  exact Nat.le_mul_of_pos_left _ (by positivity)

/-- An odd value reached from the child `u` of `2^a v` in at least one
step is reached from `v`: the forced segment between them is even. -/
theorem kid_odd_target {u v a e v' : ℕ} (hu : u % 2 = 1) (h : 3 * u + 1 = 2 ^ a * v)
    (he : 1 ≤ e) (hv' : v' % 2 = 1) (hreach : collatzC^[e] u = v') :
    a + 1 ≤ e ∧ collatzC^[e - (a + 1)] v = v' := by
  by_cases hea : a + 1 ≤ e
  · refine ⟨hea, ?_⟩
    have hj := iterate_kid_add hu h (e - (a + 1))
    rwa [show a + 1 + (e - (a + 1)) = e by omega, hreach, eq_comm] at hj
  · exfalso
    obtain ⟨e, rfl⟩ : ∃ e', e = e' + 1 := ⟨e - 1, by omega⟩
    have hsplit : 2 ^ a * v = 2 ^ e * (2 ^ (a - e) * v) := by
      rw [← mul_assoc, ← pow_add, show e + (a - e) = a by omega]
    rw [Function.iterate_succ_apply, collatzC_of_odd hu, h, hsplit,
      L40.iterate_two_pow_mul] at hreach
    have hev : (2 ^ (a - e) * v) % 2 = 0 :=
      Nat.mod_eq_zero_of_dvd (dvd_mul_of_dvd_left (dvd_pow_self 2 (by omega)) v)
    omega

/-- A point on a cycle lies in the forward orbit of every point of its
orbit: `C^q(u) = v` with `u` periodic gives `C^k(v) = u`. -/
theorem OnCycle.mem_orbit {u v q : ℕ} (hu : OnCycle u) (hq : collatzC^[q] u = v) :
    ∃ k : ℕ, collatzC^[k] v = u := by
  obtain ⟨p, hp, hpu⟩ := hu
  refine ⟨p * q - q, ?_⟩
  rw [← hq, ← Function.iterate_add_apply, show p * q - q + q = p * q by
    have : q ≤ p * q := Nat.le_mul_of_pos_left q hp
    omega, Function.iterate_mul, Function.iterate_fixed hpu]

/-- (Lemma F(iii)) A child of a non-cycle point is non-cycle: a cycle
through the child `u` of `2^a v` passes through `v`. -/
theorem OnCycle.of_kid {u v a : ℕ} (hu : u % 2 = 1) (h : 3 * u + 1 = 2 ^ a * v)
    (hc : OnCycle u) : OnCycle v := by
  obtain ⟨p, hp, hpu⟩ := hc
  refine ⟨p, hp, ?_⟩
  have hv := iterate_kid_add hu h 0
  rw [add_zero, Function.iterate_zero, id] at hv
  rw [← hv, ← Function.iterate_add_apply, add_comm, Function.iterate_add_apply, hpu]

/-! Box-closure counts (Section 0) -/

/-- A witness `C`-path from `n` to `w` whose elements all lie in the box
`[1, X]` (the elements are positive when `n` is). -/
def BoxPath (X : ℝ) (n w : ℕ) : Prop :=
  ∃ k : ℕ, collatzC^[k] n = w ∧ ∀ j ≤ k, (collatzC^[j] n : ℝ) ≤ X

/-- The box-closure set behind `P*_w(X)`: the `n ≥ 1` whose whole
`C`-path to `w` stays in `[1, X]`. -/
noncomputable def boxSet (w : ℕ) (X : ℝ) : Finset ℕ :=
  @Finset.filter ℕ (fun n => 1 ≤ n ∧ BoxPath X n w) (Classical.decPred _)
    (Finset.range (⌊X⌋₊ + 1))

/-- Membership in `boxSet w X`: `n ≥ 1` with a witness path in the box. -/
theorem mem_boxSet {w n : ℕ} {X : ℝ} : n ∈ boxSet w X ↔ 1 ≤ n ∧ BoxPath X n w := by
  simp only [boxSet, Finset.mem_filter, Finset.mem_range]
  constructor
  · exact fun h => h.2
  · rintro ⟨h1, k, hk, hX⟩
    refine ⟨Nat.lt_succ_of_le (Nat.le_floor ?_), h1, k, hk, hX⟩
    simpa using hX 0 (Nat.zero_le _)

/-- `P*_w(X)` is nondecreasing in `X`. -/
theorem boxSet_mono {w : ℕ} {X X' : ℝ} (h : X ≤ X') : boxSet w X ⊆ boxSet w X' := by
  intro n hn
  rw [mem_boxSet] at hn ⊢
  obtain ⟨h1, k, hk, hX⟩ := hn
  exact ⟨h1, k, hk, fun j hj => (hX j hj).trans h⟩

/-- The trivial path: `w ∈ boxSet w X` for `1 ≤ w ≤ X`. -/
theorem self_mem_boxSet {w : ℕ} {X : ℝ} (hw : 1 ≤ w) (hX : (w : ℝ) ≤ X) :
    w ∈ boxSet w X :=
  mem_boxSet.mpr ⟨hw, 0, rfl, fun j hj => by
    rw [Nat.le_zero.mp hj]
    simpa using hX⟩

/-! Lemma F (ray-block recursion, box semantics) -/

/-- (Lemma F(ii)) Two distinct children `kid w s`, `kid w t` of a
non-cycle odd `w` are not both in the forward orbit of one `n` with the
first visited no later than the second. -/
theorem kid_orbit_disjoint {w s t a b n : ℕ} (hnc : ¬ OnCycle w) (hw : 1 ≤ w)
    (hs : 1 ≤ s) (hs3 : 2 ^ s * w % 3 = 1) (ht : 1 ≤ t) (ht3 : 2 ^ t * w % 3 = 1)
    (hst : s ≠ t) (ha : collatzC^[a] n = kid w s) (hb : collatzC^[b] n = kid w t)
    (hab : a ≤ b) : False := by
  obtain ⟨hus, husodd⟩ := kid_spec hs hs3
  obtain ⟨hut, hutodd⟩ := kid_spec ht ht3
  rcases hab.lt_or_eq with hlt | heq
  · -- `C^e(u_s) = u_t` with `e = b - a ≥ 1` returns `w` to itself.
    have he : collatzC^[b - a] (kid w s) = kid w t := by
      rw [← ha, ← Function.iterate_add_apply, Nat.sub_add_cancel hab, hb]
    obtain ⟨hle, hw'⟩ := kid_odd_target husodd hus (by omega) hutodd he
    have hback := iterate_kid_add hutodd hut 0
    rw [add_zero, Function.iterate_zero, id] at hback
    refine hnc ⟨t + 1 + (b - a - (s + 1)), by omega, ?_⟩
    rw [Function.iterate_add_apply, hw', hback]
  · -- Equal visiting times force equal children, hence `s = t`.
    subst heq
    have hk : kid w s = kid w t := ha.symm.trans hb
    have h2 : 2 ^ s * w = 2 ^ t * w := by rw [← hus, ← hut, hk]
    exact hst (Nat.pow_right_injective (le_refl 2) (Nat.eq_of_mul_eq_mul_right hw h2))

/-- (Lemma F) For a non-cycle odd `w` and a finite set `S` of branch-node
shifts `s` with `2^s w ≤ X`, the box-closure sets of the children
`kid w s` in boxes `Y s ≤ X` are disjoint subsets of `boxSet w X`. -/
theorem lemmaF {w : ℕ} (hw : w % 2 = 1) (hnc : ¬ OnCycle w) {X : ℝ} (S : Finset ℕ)
    (Y : ℕ → ℝ)
    (hS : ∀ s ∈ S,
      1 ≤ s ∧ 2 ^ s * w % 3 = 1 ∧ ((2 ^ s * w : ℕ) : ℝ) ≤ X ∧ Y s ≤ X) :
    ∑ s ∈ S, (boxSet (kid w s) (Y s)).card ≤ (boxSet w X).card := by
  classical
  have hw1 : 1 ≤ w := by omega
  rw [← Finset.card_biUnion]
  · refine Finset.card_le_card fun n hn => ?_
    rw [Finset.mem_biUnion] at hn
    obtain ⟨s, hsS, hn⟩ := hn
    obtain ⟨hs1, hs3, hsX, hYX⟩ := hS s hsS
    obtain ⟨hus, husodd⟩ := kid_spec hs1 hs3
    rw [mem_boxSet] at hn ⊢
    obtain ⟨hn1, k, hk, hkY⟩ := hn
    refine ⟨hn1, s + 1 + k, ?_, fun j hj => ?_⟩
    · have hd := iterate_kid_add husodd hus 0
      rw [add_zero, Function.iterate_zero, id] at hd
      rw [show s + 1 + k = (s + 1) + k from rfl, Function.iterate_add_apply, hk, hd]
    · rcases le_or_gt j k with hjk | hjk
      · exact (hkY j hjk).trans hYX
      · have hsplit : collatzC^[j] n = collatzC^[j - k] (kid w s) := by
          rw [← hk, ← Function.iterate_add_apply, Nat.sub_add_cancel hjk.le]
        have hle := iterate_kid_le husodd hus (i := j - k) (by omega) (by omega)
        rw [hsplit]
        exact le_trans (by exact_mod_cast hle) hsX
  · intro s hs t ht hst
    simp only [Function.onFun]
    rw [Finset.disjoint_left]
    intro n hns hnt
    obtain ⟨hs1, hs3, -, -⟩ := hS s hs
    obtain ⟨ht1, ht3, -, -⟩ := hS t ht
    obtain ⟨a, ha, -⟩ := (mem_boxSet.mp hns).2
    obtain ⟨b, hb, -⟩ := (mem_boxSet.mp hnt).2
    rcases le_total a b with hab | hab
    · exact kid_orbit_disjoint hnc hw1 hs1 hs3 ht1 ht3 hst ha hb hab
    · exact kid_orbit_disjoint hnc hw1 ht1 ht3 hs1 hs3 (Ne.symm hst) hb ha hab

/-! The certificate (Section 4) -/

/-- The class vector `c_m` on the fertile residues `m (mod 9)`
(min-normalized, `c_7 = 1`, maximum `c_2`; `0` off the fertile classes). -/
noncomputable def cv (m : ℕ) : ℝ :=
  if m = 1 then 94042664 / 52399949 else
  if m = 2 then 86978903 / 39502253 else
  if m = 4 then 134294724 / 79196015 else
  if m = 5 then 128843837 / 96175980 else
  if m = 7 then 1 else
  if m = 8 then 189169462 / 94560881 else 0

/-- `cmin_gamma`, the least `c_m'` over the three lifts `m' ≡ gamma (mod 3)`:
`c_7 = 1` for `gamma = 1` and `c_5` for `gamma = 2`. -/
noncomputable def cmin (g : ℕ) : ℝ :=
  if g = 1 then 1 else 128843837 / 96175980

/-- The certified weights `w(s) ≤ lambda^(-t(s))`, `lambda = 2^(27/64)`:
`w(s) ≤ (3/2^s)^(27/64)` for `s ≥ 2` and `w(1) ≤ 2^(-27/1024)`. -/
noncomputable def wt (s : ℕ) : ℝ :=
  if s = 1 then 9818 / 10000 else
  if s = 2 then 8857 / 10000 else
  if s = 3 then 6611 / 10000 else
  if s = 4 then 4935 / 10000 else
  if s = 5 then 3683 / 10000 else
  if s = 6 then 2749 / 10000 else
  if s = 7 then 2052 / 10000 else
  if s = 8 then 1532 / 10000 else
  if s = 9 then 1143 / 10000 else
  if s = 10 then 853 / 10000 else
  if s = 11 then 637 / 10000 else
  if s = 12 then 475 / 10000 else 0

/-- The induction step `rho = 2^delta`, `delta = 1/16`. -/
noncomputable def rho : ℝ :=
  (2 : ℝ) ^ ((1 : ℝ) / 16)

/-- The renormalized child ratio: the exact `3r/2^s` for `s ≥ 2`, and
the truncated `r/rho` for the advanced shift `s = 1`. -/
noncomputable def childRatio (r : ℝ) (s : ℕ) : ℝ :=
  if s = 1 then r / rho else 3 * r / 2 ^ s

/-- The constant `K = c_max * lambda^smax = c_2 * 4096^(27/64)`, so that
`Delta = 1/K`. -/
noncomputable def bigK : ℝ :=
  cv 2 * (4096 : ℝ) ^ ((27 : ℝ) / 64)

/-- The class vector is nonnegative. -/
theorem cv_nonneg (m : ℕ) : 0 ≤ cv m := by
  unfold cv
  split_ifs <;> norm_num

/-- `c_max = c_2`. -/
theorem cv_le_max (m : ℕ) : cv m ≤ cv 2 := by
  have h2 : cv 2 = 86978903 / 39502253 := by norm_num [cv]
  rw [h2]
  unfold cv
  split_ifs <;> norm_num

/-- `c_{u mod 9} ≥ cmin_(u mod 3)` for fertile `u`: `u mod 9` is a lift of
`u mod 3`. -/
theorem cmin_le_cv {u : ℕ} (hu : u % 3 ≠ 0) : cmin (u % 3) ≤ cv (u % 9) := by
  have h : (u % 3 = 1 ∧ (u % 9 = 1 ∨ u % 9 = 4 ∨ u % 9 = 7)) ∨
      (u % 3 = 2 ∧ (u % 9 = 2 ∨ u % 9 = 5 ∨ u % 9 = 8)) := by omega
  rcases h with ⟨h3, h9 | h9 | h9⟩ | ⟨h3, h9 | h9 | h9⟩ <;>
    rw [h3, h9] <;> norm_num [cmin, cv]

/-- The class vector is min-normalized: `c_m ≥ c_7 = 1` on the fertile
classes. -/
theorem one_le_cv {u : ℕ} (hu : u % 3 ≠ 0) : 1 ≤ cv (u % 9) := by
  have h : u % 9 = 1 ∨ u % 9 = 2 ∨ u % 9 = 4 ∨ u % 9 = 5 ∨ u % 9 = 7 ∨ u % 9 = 8 := by
    omega
  rcases h with h | h | h | h | h | h <;> rw [h] <;> norm_num [cv]

/-- The weights are nonnegative. -/
theorem wt_nonneg (s : ℕ) (h1 : 1 ≤ s) (h2 : s ≤ 12) : 0 ≤ wt s := by
  interval_cases s <;> norm_num [wt]

/-- A `27/64` power is bounded through the 64th power:
`a^64 ≤ b^27` gives `a ≤ b^(27/64)`. -/
theorem le_rpow_of_pow_le {a b : ℝ} (hb : 0 ≤ b) (h : a ^ 64 ≤ b ^ 27) :
    a ≤ b ^ ((27 : ℝ) / 64) := by
  have hpow : (b ^ ((27 : ℝ) / 64)) ^ (64 : ℕ) = b ^ 27 := by
    rw [← Real.rpow_mul_natCast hb]
    norm_num
  refine le_of_pow_le_pow_left₀ (n := 64) (by norm_num) (Real.rpow_nonneg hb _) ?_
  rw [hpow]
  exact h

/-- `rho^16 = 2`. -/
theorem rho_pow : rho ^ 16 = 2 := by
  rw [rho, ← Real.rpow_mul_natCast (by norm_num)]
  norm_num

/-- `rho > 1`. -/
theorem one_lt_rho : 1 < rho :=
  Real.one_lt_rpow (by norm_num) (by norm_num)

/-- `rho ≤ 4/3`, from `2 ≤ (4/3)^16`: every untruncated shift `s ≥ 2` is
retarded by at least `delta` (`3^16 < 2^31`). -/
theorem rho_le : 3 * rho ≤ 4 := by
  have h : rho ^ 16 ≤ (4 / 3 : ℝ) ^ 16 := by
    rw [rho_pow]
    norm_num
  have := le_of_pow_le_pow_left₀ (by norm_num) (by norm_num) h
  linarith

/-- (Hypothesis (a), weight soundness, `s ≥ 2`)
`w(s)^64 2^(27 s) ≤ 3^27`. -/
theorem wt_le (s : ℕ) (h1 : 2 ≤ s) (h2 : s ≤ 12) :
    wt s ≤ (3 / 2 ^ s : ℝ) ^ ((27 : ℝ) / 64) := by
  interval_cases s <;>
    exact le_rpow_of_pow_le (by norm_num) (by norm_num [wt])

/-- (Hypothesis (a), weight soundness, `s = 1`) `w(1)^1024 2^27 ≤ 1`,
so `w(1) rho^(27/64) ≤ 1`. -/
theorem wt_one_le : wt 1 * rho ^ ((27 : ℝ) / 64) ≤ 1 := by
  have h2 : (0 : ℝ) ≤ 2 ^ ((27 : ℝ) / 1024) := Real.rpow_nonneg (by norm_num) _
  have hr : rho ^ ((27 : ℝ) / 64) = (2 : ℝ) ^ ((27 : ℝ) / 1024) := by
    rw [rho, ← Real.rpow_mul (by norm_num)]
    norm_num
  have hpow : ((2 : ℝ) ^ ((27 : ℝ) / 1024)) ^ (1024 : ℕ) = 2 ^ 27 := by
    rw [← Real.rpow_mul_natCast (by norm_num)]
    norm_num
  rw [hr]
  refine le_of_pow_le_pow_left₀ (n := 1024) (by norm_num) (by norm_num) ?_
  have hw : wt 1 = 9818 / 10000 := by norm_num [wt]
  rw [mul_pow, hpow, hw, one_pow, div_pow, div_mul_eq_mul_div, div_le_one (by positivity)]
  exact_mod_cast (by decide +kernel : (9818 : ℕ) ^ 1024 * 2 ^ 27 ≤ 10000 ^ 1024)

/-- The weights bound the child ratios: `w(s) r^(27/64) ≤ (r_s')^(27/64)`. -/
theorem wt_mul_le (s : ℕ) (h1 : 1 ≤ s) (h2 : s ≤ 12) {r : ℝ} (hr : 0 ≤ r) :
    wt s * r ^ ((27 : ℝ) / 64) ≤ childRatio r s ^ ((27 : ℝ) / 64) := by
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
    have h0 := Real.rpow_nonneg hr ((27 : ℝ) / 64)
    nlinarith

/-! Lemma H (linear growth by monotone induction) -/

/-- A fertile odd non-cycle root. -/
def Fertile (w : ℕ) : Prop :=
  w % 2 = 1 ∧ w % 3 ≠ 0 ∧ ¬ OnCycle w

/-- The class bound at renormalized ratio `r = 2^y`:
`Delta c_{w mod 9} lambda^y ≤ G_w(y)`, written `c r^(27/64) ≤ K * G`. -/
def Bound (w : ℕ) (r : ℝ) : Prop :=
  cv (w % 9) * r ^ ((27 : ℝ) / 64) ≤ bigK * (boxSet w (r * w)).card

/-- (Lemma H, base) For `1 ≤ r ≤ 2^smax = 4096`, the root alone gives
`G ≥ 1 ≥ Delta c r^(27/64)`. -/
theorem bound_base {w : ℕ} (hw : w % 2 = 1) {r : ℝ} (hr1 : 1 ≤ r) (hr : r ≤ 4096) :
    Bound w r := by
  have hw1 : 1 ≤ w := by omega
  have hmem : w ∈ boxSet w (r * w) := by
    refine self_mem_boxSet hw1 ?_
    have : (0 : ℝ) ≤ w := Nat.cast_nonneg w
    nlinarith
  have hcard : (1 : ℝ) ≤ (boxSet w (r * w)).card := by
    exact_mod_cast Finset.card_pos.mpr ⟨w, hmem⟩
  have hpow : r ^ ((27 : ℝ) / 64) ≤ (4096 : ℝ) ^ ((27 : ℝ) / 64) :=
    Real.rpow_le_rpow (by linarith) hr (by norm_num)
  have hpow0 : 0 ≤ r ^ ((27 : ℝ) / 64) := Real.rpow_nonneg (by linarith) _
  have hK : 0 ≤ bigK := mul_nonneg (cv_nonneg 2) (Real.rpow_nonneg (by norm_num) _)
  calc cv (w % 9) * r ^ ((27 : ℝ) / 64) ≤ cv 2 * (4096 : ℝ) ^ ((27 : ℝ) / 64) :=
        mul_le_mul (cv_le_max _) hpow hpow0 (cv_nonneg 2)
    _ = bigK * 1 := by rw [bigK, mul_one]
    _ ≤ bigK * (boxSet w (r * w)).card := mul_le_mul_of_nonneg_left hcard hK

/-- The child ratios stay in the induction range: for `4096 < r ≤ 4096 rho^(N+1)`
and `1 ≤ s ≤ 12`, `1 ≤ r_s' ≤ 4096 rho^N` (Lemma G's retardations are at
least `delta`), and `r_s' ≤ 3r/2^s` (the child's box fits in `w`'s). -/
theorem childRatio_bounds {s N : ℕ} (h1 : 1 ≤ s) (h2 : s ≤ 12) {r : ℝ} (hr : 4096 < r)
    (hrN : r ≤ 4096 * rho ^ (N + 1)) :
    1 ≤ childRatio r s ∧ childRatio r s ≤ 4096 * rho ^ N ∧
      childRatio r s ≤ 3 * r / 2 ^ s := by
  have hrho1 := one_lt_rho
  have hrho0 : 0 < rho := lt_trans one_pos hrho1
  have hrho4 := rho_le
  have hpowN : 0 < rho ^ N := pow_pos hrho0 N
  have hdiv : r / rho ≤ 4096 * rho ^ N := by
    rw [div_le_iff₀ hrho0, mul_assoc, ← pow_succ]
    exact hrN
  rcases h1.lt_or_eq with h | h
  · have hs : s ≠ 1 := by omega
    simp only [childRatio, hs, ↓reduceIte]
    have hp4 : (4 : ℝ) ≤ 2 ^ s := by
      calc (4 : ℝ) = 2 ^ 2 := by norm_num
        _ ≤ 2 ^ s := pow_le_pow_right₀ (by norm_num) h
    have hp12 : (2 : ℝ) ^ s ≤ 4096 := by
      calc (2 : ℝ) ^ s ≤ 2 ^ 12 := pow_le_pow_right₀ (by norm_num) h2
        _ = 4096 := by norm_num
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

/-- (Lemmas F and G) One induction step: for a fertile non-cycle `w`, a
set `S` of branch-node shifts `s ≤ smax` with fertile children, and the
induction hypothesis on the range `[1, 4096 rho^N]`, the sum of the
children's certified contributions bounds `K * G_w`. -/
theorem step_sum {w : ℕ} (hw : Fertile w) {r : ℝ} (hr : 4096 < r) {N : ℕ}
    (hrN : r ≤ 4096 * rho ^ (N + 1))
    (ih : ∀ v, Fertile v → ∀ r' : ℝ, 1 ≤ r' → r' ≤ 4096 * rho ^ N → Bound v r')
    (S : Finset ℕ)
    (hS : ∀ s ∈ S, 1 ≤ s ∧ s ≤ 12 ∧ 2 ^ s * w % 3 = 1 ∧ kid w s % 3 ≠ 0) :
    ∑ s ∈ S, cmin (kid w s % 3) * wt s * r ^ ((27 : ℝ) / 64) ≤
      bigK * (boxSet w (r * w)).card := by
  obtain ⟨hwodd, -, hnc⟩ := hw
  have hr0 : (0 : ℝ) ≤ r := by linarith
  have hK : 0 ≤ bigK := mul_nonneg (cv_nonneg 2) (Real.rpow_nonneg (by norm_num) _)
  -- Lemma F with the child boxes `r_s' * kid w s`.
  have hF := lemmaF hwodd hnc (X := r * w) S (fun s => childRatio r s * kid w s) (by
    intro s hs
    obtain ⟨hs1, hs12, hs3, -⟩ := hS s hs
    obtain ⟨hk, -⟩ := kid_spec hs1 hs3
    obtain ⟨-, -, hle⟩ := childRatio_bounds hs1 hs12 hr hrN
    have hp12 : (2 : ℝ) ^ s ≤ 4096 := by
      calc (2 : ℝ) ^ s ≤ 2 ^ 12 := pow_le_pow_right₀ (by norm_num) hs12
        _ = 4096 := by norm_num
    have hp0 : (0 : ℝ) < 2 ^ s := by positivity
    have hkR : (3 : ℝ) * kid w s + 1 = 2 ^ s * w := by exact_mod_cast hk
    have hw0 : (0 : ℝ) ≤ w := Nat.cast_nonneg w
    have hk0 : (0 : ℝ) ≤ kid w s := Nat.cast_nonneg _
    refine ⟨hs1, hs3, ?_, ?_⟩
    · push_cast
      nlinarith
    · calc childRatio r s * kid w s ≤ 3 * r / 2 ^ s * kid w s :=
            mul_le_mul_of_nonneg_right hle hk0
        _ = r * (3 * kid w s) / 2 ^ s := by ring
        _ ≤ r * (2 ^ s * w) / 2 ^ s := by gcongr r * ?_ / _; linarith
        _ = r * w := by field_simp)
  calc ∑ s ∈ S, cmin (kid w s % 3) * wt s * r ^ ((27 : ℝ) / 64)
      ≤ ∑ s ∈ S, bigK * ((boxSet (kid w s) (childRatio r s * kid w s)).card : ℝ) := by
        refine Finset.sum_le_sum fun s hs => ?_
        obtain ⟨hs1, hs12, hs3, hk3⟩ := hS s hs
        obtain ⟨hk, hkodd⟩ := kid_spec hs1 hs3
        obtain ⟨hlo, hhi, -⟩ := childRatio_bounds hs1 hs12 hr hrN
        have hkf : Fertile (kid w s) :=
          ⟨hkodd, hk3, fun hc => hnc (OnCycle.of_kid hkodd hk hc)⟩
        have hb := ih (kid w s) hkf (childRatio r s) hlo hhi
        have hwt := wt_mul_le s hs1 hs12 hr0
        have hwt0 : 0 ≤ wt s * r ^ ((27 : ℝ) / 64) :=
          mul_nonneg (wt_nonneg s hs1 hs12) (Real.rpow_nonneg hr0 _)
        calc cmin (kid w s % 3) * wt s * r ^ ((27 : ℝ) / 64)
            = cmin (kid w s % 3) * (wt s * r ^ ((27 : ℝ) / 64)) := by ring
          _ ≤ cv (kid w s % 9) * (wt s * r ^ ((27 : ℝ) / 64)) :=
            mul_le_mul_of_nonneg_right (cmin_le_cv hk3) hwt0
          _ ≤ cv (kid w s % 9) * childRatio r s ^ ((27 : ℝ) / 64) :=
            mul_le_mul_of_nonneg_left hwt (cv_nonneg _)
          _ ≤ _ := hb
    _ = bigK * ((∑ s ∈ S, (boxSet (kid w s) (childRatio r s * kid w s)).card : ℕ) : ℝ) := by
        rw [Nat.cast_sum, Finset.mul_sum]
    _ ≤ bigK * (boxSet w (r * w)).card := by
        refine mul_le_mul_of_nonneg_left ?_ hK
        exact_mod_cast hF

/-- (Lemma G with certificate inequality (b)) The step for one class: if
the class's four terms certify `c_m ≤ sum cmin_gamma w(s)`, the bound
propagates from `[1, 4096 rho^N]` to `r`. -/
theorem class_step {w : ℕ} (hw : Fertile w) {r : ℝ} (hr : 4096 < r) {N : ℕ}
    (hrN : r ≤ 4096 * rho ^ (N + 1))
    (ih : ∀ v, Fertile v → ∀ r' : ℝ, 1 ≤ r' → r' ≤ 4096 * rho ^ N → Bound v r')
    (S : Finset ℕ)
    (hS : ∀ s ∈ S, 1 ≤ s ∧ s ≤ 12 ∧ 2 ^ s * w % 3 = 1 ∧ kid w s % 3 ≠ 0)
    (hcert : cv (w % 9) ≤ ∑ s ∈ S, cmin (kid w s % 3) * wt s) : Bound w r := by
  have h0 : 0 ≤ r ^ ((27 : ℝ) / 64) := Real.rpow_nonneg (by linarith) _
  calc cv (w % 9) * r ^ ((27 : ℝ) / 64)
      ≤ (∑ s ∈ S, cmin (kid w s % 3) * wt s) * r ^ ((27 : ℝ) / 64) :=
        mul_le_mul_of_nonneg_right hcert h0
    _ = ∑ s ∈ S, cmin (kid w s % 3) * wt s * r ^ ((27 : ℝ) / 64) := Finset.sum_mul _ _ _
    _ ≤ _ := step_sum hw hr hrN ih S hS

/-- (Lemma H, the induction over `y ∈ [0, smax + N delta]`) The class
bound holds for every fertile non-cycle root on the range
`1 ≤ r ≤ 4096 rho^N`. -/
theorem lemmaH_range (N : ℕ) :
    ∀ w, Fertile w → ∀ r : ℝ, 1 ≤ r → r ≤ 4096 * rho ^ N → Bound w r := by
  induction N with
  | zero =>
    intro w hw r hr1 hr
    exact bound_base hw.1 hr1 (by simpa using hr)
  | succ N ih =>
    intro w hw r hr1 hrN
    rcases le_or_gt r 4096 with hr | hr
    · exact bound_base hw.1 hr1 hr
    · have hw3 := hw.2.1
      have hm : w % 9 = 1 ∨ w % 9 = 2 ∨ w % 9 = 4 ∨ w % 9 = 5 ∨ w % 9 = 7 ∨
          w % 9 = 8 := by
        omega
      rcases hm with hm | hm | hm | hm | hm | hm
      · -- class 1: shifts 2, 4, 8, 10
        refine class_step hw hr hrN ih {2, 4, 8, 10} ?_ ?_
        · intro s hs
          simp only [Finset.mem_insert, Finset.mem_singleton] at hs
          rcases hs with rfl | rfl | rfl | rfl <;> simp only [kid, Nat.reducePow] <;> omega
        · rw [hm, Finset.sum_insert (by decide), Finset.sum_insert (by decide),
            Finset.sum_insert (by decide), Finset.sum_singleton,
            show kid w 2 % 3 = 1 by simp only [kid, Nat.reducePow]; omega,
            show kid w 4 % 3 = 2 by simp only [kid, Nat.reducePow]; omega,
            show kid w 8 % 3 = 1 by simp only [kid, Nat.reducePow]; omega,
            show kid w 10 % 3 = 2 by simp only [kid, Nat.reducePow]; omega]
          norm_num [cv, cmin, wt]
      · -- class 2: shifts 1, 3, 7, 9
        refine class_step hw hr hrN ih {1, 3, 7, 9} ?_ ?_
        · intro s hs
          simp only [Finset.mem_insert, Finset.mem_singleton] at hs
          rcases hs with rfl | rfl | rfl | rfl <;> simp only [kid, Nat.reducePow] <;> omega
        · rw [hm, Finset.sum_insert (by decide), Finset.sum_insert (by decide),
            Finset.sum_insert (by decide), Finset.sum_singleton,
            show kid w 1 % 3 = 1 by simp only [kid, Nat.reducePow]; omega,
            show kid w 3 % 3 = 2 by simp only [kid, Nat.reducePow]; omega,
            show kid w 7 % 3 = 1 by simp only [kid, Nat.reducePow]; omega,
            show kid w 9 % 3 = 2 by simp only [kid, Nat.reducePow]; omega]
          norm_num [cv, cmin, wt]
      · -- class 4: shifts 2, 6, 8, 12
        refine class_step hw hr hrN ih {2, 6, 8, 12} ?_ ?_
        · intro s hs
          simp only [Finset.mem_insert, Finset.mem_singleton] at hs
          rcases hs with rfl | rfl | rfl | rfl <;> simp only [kid, Nat.reducePow] <;> omega
        · rw [hm, Finset.sum_insert (by decide), Finset.sum_insert (by decide),
            Finset.sum_insert (by decide), Finset.sum_singleton,
            show kid w 2 % 3 = 2 by simp only [kid, Nat.reducePow]; omega,
            show kid w 6 % 3 = 1 by simp only [kid, Nat.reducePow]; omega,
            show kid w 8 % 3 = 2 by simp only [kid, Nat.reducePow]; omega,
            show kid w 12 % 3 = 1 by simp only [kid, Nat.reducePow]; omega]
          norm_num [cv, cmin, wt]
      · -- class 5: shifts 3, 5, 9, 11
        refine class_step hw hr hrN ih {3, 5, 9, 11} ?_ ?_
        · intro s hs
          simp only [Finset.mem_insert, Finset.mem_singleton] at hs
          rcases hs with rfl | rfl | rfl | rfl <;> simp only [kid, Nat.reducePow] <;> omega
        · rw [hm, Finset.sum_insert (by decide), Finset.sum_insert (by decide),
            Finset.sum_insert (by decide), Finset.sum_singleton,
            show kid w 3 % 3 = 1 by simp only [kid, Nat.reducePow]; omega,
            show kid w 5 % 3 = 2 by simp only [kid, Nat.reducePow]; omega,
            show kid w 9 % 3 = 1 by simp only [kid, Nat.reducePow]; omega,
            show kid w 11 % 3 = 2 by simp only [kid, Nat.reducePow]; omega]
          norm_num [cv, cmin, wt]
      · -- class 7: shifts 4, 6, 10, 12
        refine class_step hw hr hrN ih {4, 6, 10, 12} ?_ ?_
        · intro s hs
          simp only [Finset.mem_insert, Finset.mem_singleton] at hs
          rcases hs with rfl | rfl | rfl | rfl <;> simp only [kid, Nat.reducePow] <;> omega
        · rw [hm, Finset.sum_insert (by decide), Finset.sum_insert (by decide),
            Finset.sum_insert (by decide), Finset.sum_singleton,
            show kid w 4 % 3 = 1 by simp only [kid, Nat.reducePow]; omega,
            show kid w 6 % 3 = 2 by simp only [kid, Nat.reducePow]; omega,
            show kid w 10 % 3 = 1 by simp only [kid, Nat.reducePow]; omega,
            show kid w 12 % 3 = 2 by simp only [kid, Nat.reducePow]; omega]
          norm_num [cv, cmin, wt]
      · -- class 8: shifts 1, 5, 7, 11
        refine class_step hw hr hrN ih {1, 5, 7, 11} ?_ ?_
        · intro s hs
          simp only [Finset.mem_insert, Finset.mem_singleton] at hs
          rcases hs with rfl | rfl | rfl | rfl <;> simp only [kid, Nat.reducePow] <;> omega
        · rw [hm, Finset.sum_insert (by decide), Finset.sum_insert (by decide),
            Finset.sum_insert (by decide), Finset.sum_singleton,
            show kid w 1 % 3 = 2 by simp only [kid, Nat.reducePow]; omega,
            show kid w 5 % 3 = 1 by simp only [kid, Nat.reducePow]; omega,
            show kid w 7 % 3 = 2 by simp only [kid, Nat.reducePow]; omega,
            show kid w 11 % 3 = 1 by simp only [kid, Nat.reducePow]; omega]
          norm_num [cv, cmin, wt]

/-- (Lemma H) `Delta c_{w mod 9} lambda^y ≤ G_w(y)` for every fertile
non-cycle root `w` and every real `y ≥ 0` (`r = 2^y ≥ 1`). -/
theorem lemmaH {w : ℕ} (hw : Fertile w) {r : ℝ} (hr : 1 ≤ r) : Bound w r := by
  obtain ⟨N, hN⟩ := pow_unbounded_of_one_lt r one_lt_rho
  refine lemmaH_range N w hw r hr ?_
  have : (0 : ℝ) ≤ rho ^ N := pow_nonneg (lt_trans one_pos one_lt_rho).le N
  linarith

/-! Step A (a designated fertile non-cycle child) -/

/-- The first visit of `m`'s orbit to the child `u_b` cannot come after
a visit to another child `u_a`: from `u_a` the orbit is forced back down
to `m` through even values, so `u_b` would have been met earlier. -/
theorem first_visit_order {m a ua ub ka kb : ℕ} (hua : ua % 2 = 1)
    (ha : 3 * ua + 1 = 2 ^ a * m) (hub : ub % 2 = 1) (hka : collatzC^[ka] m = ua)
    (hkb : collatzC^[kb] m = ub) (hmin : ∀ k < kb, collatzC^[k] m ≠ ub) (hlt : ka < kb) :
    False := by
  have he : collatzC^[kb - ka] ua = ub := by
    rw [← hka, ← Function.iterate_add_apply, Nat.sub_add_cancel hlt.le, hkb]
  obtain ⟨-, hm⟩ := kid_odd_target hua ha (by omega) hub he
  exact hmin _ (by omega) hm

/-- (Step A) At most one odd child on the ray of `m` lies in the forward
orbit of `m`: two distinct ones `u_a`, `u_b` cannot both be visited. -/
theorem not_both_in_orbit {m a b ua ub : ℕ} (hua : ua % 2 = 1) (hub : ub % 2 = 1)
    (ha : 3 * ua + 1 = 2 ^ a * m) (hb : 3 * ub + 1 = 2 ^ b * m) (hne : ua ≠ ub)
    (hka : ∃ k : ℕ, collatzC^[k] m = ua) (hkb : ∃ k : ℕ, collatzC^[k] m = ub) : False := by
  classical
  rcases lt_trichotomy (Nat.find hka) (Nat.find hkb) with h | h | h
  · exact first_visit_order hua ha hub (Nat.find_spec hka) (Nat.find_spec hkb)
      (fun k hk => Nat.find_min hkb hk) h
  · exact hne ((Nat.find_spec hka).symm.trans (h ▸ Nat.find_spec hkb))
  · exact first_visit_order hub hb hua (Nat.find_spec hkb) (Nat.find_spec hka)
      (fun k hk => Nat.find_min hka hk) h

/-- (Step A) Every `m` with `3 ∤ m` has a fertile odd non-cycle child
`u ∈ Pred(m)` at shift at most 6, so `3u < 64m`: of the two fertile
children of the first window (claim L40's designated children of the
classes 1 and 2), at most one lies on a cycle, since a cycle child lies in
`m`'s forward orbit. -/
theorem exists_seed {m : ℕ} (hm3 : m % 3 ≠ 0) :
    ∃ u : ℕ, Fertile u ∧ (∃ k : ℕ, collatzC^[k] u = m) ∧ 3 * u < 64 * m := by
  obtain ⟨h1, h1c, h1o, h1lt⟩ := L40.child_spec hm3 (Or.inl rfl)
  obtain ⟨h2, h2c, h2o, h2lt⟩ := L40.child_spec hm3 (Or.inr rfl)
  have r1 := L40.child_reaches hm3 (Or.inl rfl)
  have r2 := L40.child_reaches hm3 (Or.inr rfl)
  by_cases c1 : OnCycle (L40.child m 1)
  · by_cases c2 : OnCycle (L40.child m 2)
    · exact (not_both_in_orbit h1o h2o h1 h2 (by omega) (c1.mem_orbit r1)
        (c2.mem_orbit r2)).elim
    · exact ⟨L40.child m 2, ⟨h2o, by omega, c2⟩, ⟨_, r2⟩, h2lt⟩
  · exact ⟨L40.child m 1, ⟨h1o, by omega, c1⟩, ⟨_, r1⟩, h1lt⟩

/-! The theorem (Steps B-F) -/

/-- (Step B certificate) `c_* (64/3)^(27/64) ≤ 1`, from
`c_*^64 64^27 ≤ 3^27`. -/
theorem cert_small :
    (8095023335726428583502783 / 2166063406385685928716795904 : ℝ) *
      (64 / 3 : ℝ) ^ ((27 : ℝ) / 64) ≤ 1 := by
  have h : (8095023335726428583502783 / 2166063406385685928716795904 : ℝ) ≤
      (3 / 64 : ℝ) ^ ((27 : ℝ) / 64) :=
    le_rpow_of_pow_le (by norm_num) (by norm_num)
  have h1 : (3 / 64 : ℝ) ^ ((27 : ℝ) / 64) * (64 / 3 : ℝ) ^ ((27 : ℝ) / 64) = 1 := by
    rw [← Real.mul_rpow (by norm_num) (by norm_num)]
    norm_num
  have h0 : (0 : ℝ) ≤ (64 / 3 : ℝ) ^ ((27 : ℝ) / 64) := Real.rpow_nonneg (by norm_num) _
  nlinarith

/-- (Step F certificate) `c_* (64/3)^(27/64) K ≤ 1`, i.e.
`c_* ≤ Delta (3/64)^(27/64)`, from `(c_* c_max)^64 2^486 ≤ 3^27`. -/
theorem cert_large :
    (8095023335726428583502783 / 2166063406385685928716795904 : ℝ) *
      (64 / 3 : ℝ) ^ ((27 : ℝ) / 64) * bigK ≤ 1 := by
  have h : (8095023335726428583502783 / 2166063406385685928716795904 : ℝ) * cv 2 ≤
      (3 / 262144 : ℝ) ^ ((27 : ℝ) / 64) :=
    le_rpow_of_pow_le (by norm_num) (by norm_num [cv])
  have h1 : (3 / 262144 : ℝ) ^ ((27 : ℝ) / 64) *
      ((64 / 3 : ℝ) ^ ((27 : ℝ) / 64) * (4096 : ℝ) ^ ((27 : ℝ) / 64)) = 1 := by
    rw [← Real.mul_rpow (by norm_num) (by norm_num),
      ← Real.mul_rpow (by norm_num) (by norm_num)]
    norm_num
  have h0 : (0 : ℝ) ≤ (64 / 3 : ℝ) ^ ((27 : ℝ) / 64) * (4096 : ℝ) ^ ((27 : ℝ) / 64) :=
    mul_nonneg (Real.rpow_nonneg (by norm_num) _) (Real.rpow_nonneg (by norm_num) _)
  have hK : (8095023335726428583502783 / 2166063406385685928716795904 : ℝ) *
      (64 / 3 : ℝ) ^ ((27 : ℝ) / 64) * bigK =
      (8095023335726428583502783 / 2166063406385685928716795904 : ℝ) * cv 2 *
        ((64 / 3 : ℝ) ^ ((27 : ℝ) / 64) * (4096 : ℝ) ^ ((27 : ℝ) / 64)) := by
    rw [bigK]
    ring
  rw [hK]
  nlinarith

/-- The predecessor floor sharpened to `27/64`. -/
theorem claim : statement := by
  intro m hm hm3 x hx
  have hm3' : m % 3 ≠ 0 := fun h => hm3 (Nat.dvd_of_mod_eq_zero h)
  have hmR : (0 : ℝ) < m := by exact_mod_cast hm
  have hexp : (0 : ℝ) ≤ 27 / 64 := by norm_num
  have hxm0 : 0 ≤ x / m := div_nonneg (by linarith) hmR.le
  have hc0 : (0 : ℝ) ≤ 8095023335726428583502783 / 2166063406385685928716795904 := by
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
    obtain ⟨u, hu, hum, hult⟩ := exists_seed hm3'
    have hu1 : 1 ≤ u := by have := hu.1; omega
    have huR : (0 : ℝ) < u := by exact_mod_cast hu1
    have hultR : (3 : ℝ) * u < 64 * m := by exact_mod_cast hult
    have hux : (u : ℝ) ≤ x := by linarith
    have hr1 : 1 ≤ x / u := by rw [le_div_iff₀ huR]; linarith
    -- Steps C-D: seed at `u` and apply Lemma H at `r = x/u`.
    have hH := lemmaH hu hr1
    rw [Bound, div_mul_cancel₀ x huR.ne'] at hH
    have hcount : (boxSet u x).card ≤ L40.predCount m x := by
      refine L40.card_le_predCount fun n hn => ?_
      obtain ⟨hn1, k, hk, hkX⟩ := mem_boxSet.mp hn
      refine ⟨⟨hn1, L40.reaches_trans ⟨k, hk⟩ hum⟩, by exact_mod_cast hn1, ?_⟩
      simpa using hkX 0 (Nat.zero_le _)
    have hcountR : ((boxSet u x).card : ℝ) ≤ L40.predCount m x := by exact_mod_cast hcount
    have hK : 0 ≤ bigK := mul_nonneg (cv_nonneg 2) (Real.rpow_nonneg (by norm_num) _)
    have hr0 : 0 ≤ (x / u) ^ ((27 : ℝ) / 64) := Real.rpow_nonneg (by linarith) _
    have hcv := one_le_cv hu.2.1
    have hmain : (x / u) ^ ((27 : ℝ) / 64) ≤ bigK * L40.predCount m x := by
      calc (x / u) ^ ((27 : ℝ) / 64) ≤ cv (u % 9) * (x / u) ^ ((27 : ℝ) / 64) :=
            le_mul_of_one_le_left hr0 hcv
        _ ≤ bigK * (boxSet u x).card := hH
        _ ≤ bigK * L40.predCount m x := mul_le_mul_of_nonneg_left hcountR hK
    -- Step E: undo the renormalizations, `x/m ≤ (64/3) (x/u)`.
    have hxmu : x / m ≤ 64 / 3 * (x / u) := by
      rw [div_le_iff₀ hmR, mul_div_assoc', div_mul_eq_mul_div, le_div_iff₀ huR]
      nlinarith
    have hpow : (x / m) ^ ((27 : ℝ) / 64) ≤
        (64 / 3 : ℝ) ^ ((27 : ℝ) / 64) * (x / u) ^ ((27 : ℝ) / 64) := by
      rw [← Real.mul_rpow (by norm_num) (by linarith)]
      exact Real.rpow_le_rpow hxm0 hxmu hexp
    -- Step F: the certified constant.
    have hcert := cert_large
    have h64 : 0 ≤ (64 / 3 : ℝ) ^ ((27 : ℝ) / 64) := Real.rpow_nonneg (by norm_num) _
    have hP0 : (0 : ℝ) ≤ L40.predCount m x := Nat.cast_nonneg _
    calc (8095023335726428583502783 / 2166063406385685928716795904 : ℝ) *
          (x / m) ^ ((27 : ℝ) / 64)
        ≤ (8095023335726428583502783 / 2166063406385685928716795904 : ℝ) *
          ((64 / 3 : ℝ) ^ ((27 : ℝ) / 64) * (bigK * L40.predCount m x)) := by
          refine mul_le_mul_of_nonneg_left (hpow.trans ?_) hc0
          exact mul_le_mul_of_nonneg_left hmain h64
      _ = (8095023335726428583502783 / 2166063406385685928716795904 : ℝ) *
          (64 / 3 : ℝ) ^ ((27 : ℝ) / 64) * bigK * L40.predCount m x := by ring
      _ ≤ 1 * L40.predCount m x := mul_le_mul_of_nonneg_right hcert hP0
      _ = L40.predCount m x := one_mul _

end Collatz.L52
