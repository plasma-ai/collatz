/-
Collatz/Wall/L260_ScheduleRigidity/Proof.lean -- the proof of claim
L260 (schedule rigidity, the supercritical sign theorem, and the
defect floor): the T1-T4/sigma theorems over this folder's
vocabulary leaves, and the packaged `claim`. The census legs are
kernel-decided in `Census.lean`.
-/
import Collatz.Wall.L260_ScheduleRigidity.Statement
import Collatz.Wall.L260_ScheduleRigidity.Census

/-!
# L260: schedule rigidity, the supercritical sign theorem, and the defect floor

Formalizes claim L260 (card:
`collatz/theory/wall/wallb/d1/L260_schedule_rigidity/`; ledger row:
`collatz/lemmas.md`).

Setting: the c-signed q-analog shortcut map `T_{q,c}(x) = (qx+c)/2`
on odd `x`, `x/2` on even `x`, over `ℤ` (the row's T-normalization
is `q = 3, c = 1`; the frozen core's `collatzT` is recovered on `ℕ`
by `TInt_three_one_eq_collatzT`).  A parity word records the parity
BEFORE each step (`true` = odd).

* T1: `composite_identity` (the affine composite, cleared integer
  form), `xwQ_fixed`/`xwQ_unique` (the rational fixed point), the
  residue bijection pair `two_pow_dvd_sub_of_realizes` /
  `exists_realizer` with determination `companion_congruence` (the
  2-adic realizer in residue-tower form), and RIGIDITY
  `periodic_word_cycle` + `periodic_realizer_identity`.
* T2: `t2_supercritical_sign` (no positive integer realizes any
  supercritical periodic schedule, even eventually); the p ≤ 12
  census `census_neg_q3` / `negTable_checks` (the three 3n-1
  cycles); the worked core (1,1,0) ↔ -5 is `negTable` row 2.
* T3: `defect_floor` (exact, unreduced primary form),
  `defect_floor_reduced` (the row's lowest-terms `d x + a` form),
  `tight_family` (ALL `l ≥ 3`, superseding the machine cap
  `l ∈ [3,60] ∪ {180}`), `phase_uniform_110` (`2^l ≤ x + 10`),
  `growth_ledger` (odd steps exact: `odd_step_exact`), `block_cap`,
  and the abstract `defect_pigeonhole`.
* T4: the sign law is q-uniform (`s3_kill` is stated for odd `q`);
  censuses at `q = 5, 9`, `p ≤ 8`: `census_q5`, `census_q9`, with
  the attainment legs `q5Table_realizesInf` / `q9Table_realizesInf`
  (the realizer sets are exactly the tabled cycles, negated).
* S1-S5: `s1_involution`, the `xwQ_*` sign lemmas, the both-signs
  kill `s3_kill`, inhabitation witnesses `posTable_checks` /
  `negTable_checks`, and `s5_cells` (the 17-cycle denominator
  `-139 = 2^11 - 3^7` at cell (7,11)).

Everything is proved over `ℤ`/`ℚ`; no 2-adic completion is needed
(the residue tower carries the inverse-limit content).  Census facts
are FENCED at `p ≤ 12` (q = 3) / `p ≤ 8` (q ∈ {5,9}) exactly as on
the page; no G2'-kill and no cycle-free claim is made or implied.

Claim record: the card lives at
`collatz/theory/wall/wallb/d1/L260_schedule_rigidity/` (statement, _proof.md,
and `evidence/main.py`); the ledger row is `collatz/lemmas.md` row
L260.  The packaged decl is `Collatz.L260.claim` (23 conjuncts, one
per named part in `Statement.lean`); its axioms are exactly
{propext, Classical.choice, Quot.sound} (enforced by the universal
axiom audit, `lake exe audit --check`).  Prose-to-Lean fidelity
pins live in `Fidelity.lean`.
-/

namespace Collatz

/-! ## T1: composite identity and rigidity -/

/-- The affine composite in cleared integer form: realizing a word of
length `p` with `k` ones gives `2^p x_p = q^k x + c c_w`. -/
theorem composite_identity {q c : ℤ} (hq : Odd q) (hc : Odd c) :
    ∀ (u : List Bool) (x : ℤ), RealizesWord q c x u →
      2 ^ u.length * (TInt q c)^[u.length] x = q ^ wordK u * x + c * wordC q u
  | [], x, _ => by simp
  | b :: v, x, h => by
    rw [realizesWord_cons] at h
    obtain ⟨hb, hv⟩ := h
    have IH := composite_identity hq hc v (TInt q c x) hv
    rw [List.length_cons, Function.iterate_succ_apply]
    cases b with
    | true =>
      have hox : Odd x := hb.mpr rfl
      have hT := TInt_of_odd hq hc hox
      rw [wordK_cons_true, wordC_cons_true]
      linear_combination 2 * IH + (q ^ wordK v) * hT
    | false =>
      have hox : ¬ Odd x := fun hh => by simpa using hb.mp hh
      have hT := TInt_of_even (q := q) (c := c) hox
      rw [wordK_cons_false, wordC_cons_false]
      linear_combination 2 * IH + (q ^ wordK v) * hT

/-- An integer divisible by every power of two is determined. -/
theorem eq_of_forall_two_pow_dvd_sub {x y : ℤ}
    (h : ∀ n : ℕ, (2 : ℤ) ^ n ∣ x - y) : x = y := by
  have hlt : ∀ n : ℕ, (n : ℤ) < 2 ^ n := by
    intro n
    induction n with
    | zero => norm_num
    | succ n ih =>
      have h1 : (0 : ℤ) < 2 ^ n := by positivity
      rw [pow_succ]
      push_cast
      omega
  by_contra hne
  have hd : x - y ≠ 0 := sub_ne_zero.mpr hne
  have h1 : (2 : ℤ) ^ (x - y).natAbs ∣ |x - y| := (dvd_abs _ _).mpr (h _)
  have h2 : (2 : ℤ) ^ (x - y).natAbs ≤ |x - y| :=
    Int.le_of_dvd (abs_pos.mpr hd) h1
  have h3 : |x - y| = ((x - y).natAbs : ℤ) := Int.abs_eq_natAbs _
  have h4 := hlt (x - y).natAbs
  omega

/-- RIGIDITY (T1 consequence): an orbit whose parity word is exactly
`w^∞` returns after one period (`x` and `T^p x` both realize every
finite prefix of `w^∞`, so they are congruent mod `2^n` for all `n`). -/
theorem periodic_word_cycle {q c x : ℤ} (hq : Odd q) (hc : Odd c)
    {w : List Bool} (h : RealizesInf q c x w) :
    (TInt q c)^[w.length] x = x := by
  apply eq_of_forall_two_pow_dvd_sub
  intro n
  have h1 : RealizesWord q c x (infPrefix w n) :=
    agreesTo_iff_realizes.mp (h n)
  have h2 : RealizesWord q c ((TInt q c)^[w.length] x) (infPrefix w n) :=
    agreesTo_iff_realizes.mp (realizesInf_shift h n)
  have h3 := two_pow_dvd_sub_of_realizes hq hc (infPrefix w n) _ _ h2 h1
  rwa [infPrefix_length] at h3

/-- The integer realizer identity: a full realizer of `w^∞` satisfies
`D x = c c_w` exactly. -/
theorem periodic_realizer_identity {q c x : ℤ} (hq : Odd q) (hc : Odd c)
    {w : List Bool} (h : RealizesInf q c x w) :
    wordD q w * x = c * wordC q w := by
  have hcyc := periodic_word_cycle hq hc h
  have h1 : RealizesWord q c x w := by
    have := agreesTo_iff_realizes.mp (h w.length)
    rwa [infPrefix_self] at this
  have hcomp := composite_identity hq hc w x h1
  rw [hcyc] at hcomp
  unfold wordD
  linear_combination hcomp

/-! ## T2/S3: the sign theorem (kill, both signs, q-uniform) -/

/-- S3 KILL (both signs, q-uniform): a positive integer realizing a
periodic schedule forces the schedule subcritical at `c = 1` and
supercritical at `c = -1`.  (Read as kill + inhabitation, never
per-schedule existence.) -/
theorem s3_kill {q c x : ℤ} (hq : Odd q) (hq1 : 1 ≤ q)
    (hc : c = 1 ∨ c = -1) (hx : 1 ≤ x) {w : List Bool} (hw : w ≠ [])
    (h : RealizesInf q c x w) :
    (c = 1 → q ^ wordK w < 2 ^ w.length) ∧
      (c = -1 → 2 ^ w.length < q ^ wordK w) := by
  have hcodd : Odd c := by
    rcases hc with rfl | rfl
    · exact ⟨0, by norm_num⟩
    · exact ⟨-1, by norm_num⟩
  have hid := periodic_realizer_identity hq hcodd h
  have hk1 : 1 ≤ wordK w := by
    by_contra hk0
    have hz : wordK w = 0 := by omega
    have hcw := wordC_eq_zero_of_wordK_eq_zero q hz
    rw [hcw, mul_zero] at hid
    exact (mul_ne_zero (wordD_ne_zero hq hw) (by omega : x ≠ 0)) hid
  have hcw1 : 1 ≤ wordC q w := wordC_pos hq1 hk1
  unfold wordD at hid
  constructor
  · rintro rfl
    by_contra hle
    rw [not_lt] at hle
    have hD : (2 : ℤ) ^ w.length - q ^ wordK w ≤ 0 := by omega
    have h1 : ((2 : ℤ) ^ w.length - q ^ wordK w) * x ≤ 0 := by
      have h2 := mul_le_mul_of_nonneg_right hD (by omega : (0 : ℤ) ≤ x)
      simpa using h2
    omega
  · rintro rfl
    by_contra hle
    rw [not_lt] at hle
    have hD : (0 : ℤ) ≤ 2 ^ w.length - q ^ wordK w := by omega
    have h1 : (0 : ℤ) ≤ ((2 : ℤ) ^ w.length - q ^ wordK w) * x :=
      mul_nonneg hD (by omega)
    omega

/-- T2 (SIGN THEOREM): no positive integer realizes any supercritical
periodic schedule, even eventually. -/
theorem t2_supercritical_sign {q : ℤ} (hq : Odd q) (hq3 : 3 ≤ q)
    {x : ℤ} (hx : 1 ≤ x) {w : List Bool} (hw : w ≠ [])
    (hsup : 2 ^ w.length < q ^ wordK w) (s : ℕ) :
    ¬ RealizesInf q 1 ((TInt q 1)^[s] x) w := by
  intro h
  have hxs : 1 ≤ (TInt q 1)^[s] x :=
    TInt_iterate_pos hq hq3 (Or.inl rfl) hx s
  have h1 := (s3_kill hq (by omega) (Or.inl rfl) hxs hw h).1 rfl
  omega

/-! ## T1 rational layer: the fixed point `x_w(c)` -/


/-- `D ≠ 0` survives the cast to ℚ (for the `xwQ` denominators). -/
theorem wordD_cast_ne_zero {q : ℤ} (hq : Odd q) {w : List Bool} (hw : w ≠ []) :
    ((wordD q w : ℤ) : ℚ) ≠ 0 :=
  Int.cast_ne_zero.mpr (wordD_ne_zero hq hw)

/-- The cast of `D` to ℚ in display form. -/
theorem wordD_cast_eq {q : ℤ} (w : List Bool) :
    ((wordD q w : ℤ) : ℚ) = 2 ^ w.length - (q : ℚ) ^ wordK w := by
  unfold wordD
  push_cast
  ring

/-- `x_w(c)` is a fixed point of `A^c_w`. -/
theorem xwQ_fixed {q c : ℤ} (hq : Odd q) {w : List Bool} (hw : w ≠ []) :
    affineA q c w (xwQ q c w) = xwQ q c w := by
  have hD := wordD_cast_ne_zero hq hw
  have h2 : ((2 : ℚ)) ^ w.length ≠ 0 := by positivity
  rw [wordD_cast_eq] at hD
  unfold affineA xwQ
  rw [wordD_cast_eq]
  field_simp
  ring

/-- `x_w(c)` is the unique fixed point of `A^c_w`. -/
theorem xwQ_unique {q c : ℤ} (hq : Odd q) {w : List Bool} (hw : w ≠ [])
    {t : ℚ} (h : affineA q c w t = t) : t = xwQ q c w := by
  have hD := wordD_cast_ne_zero hq hw
  have h2 : ((2 : ℚ)) ^ w.length ≠ 0 := by positivity
  unfold affineA at h
  rw [div_eq_iff h2] at h
  unfold xwQ
  rw [eq_div_iff hD, wordD_cast_eq]
  linear_combination -h

/-- S1: the sigma-swap `c → -c` negates the realizer. -/
theorem s1_involution (q c : ℤ) (w : List Bool) :
    xwQ q (-c) w = - xwQ q c w := by
  unfold xwQ
  push_cast
  rw [neg_mul, neg_div]

/-- S2, supercritical face at `c = 1`: `x_w < 0`. -/
theorem xwQ_neg_of_supercritical {q : ℤ} (hq1 : 1 ≤ q) {w : List Bool}
    (hsup : 2 ^ w.length < q ^ wordK w) : xwQ q 1 w < 0 := by
  have hk : 1 ≤ wordK w := by
    by_contra hk0
    have hz : wordK w = 0 := by omega
    rw [hz, pow_zero] at hsup
    have h1 : (0 : ℤ) < 2 ^ w.length := by positivity
    omega
  have hcw : (0 : ℚ) < ((wordC q w : ℤ) : ℚ) := by
    exact_mod_cast wordC_pos hq1 hk
  have hD : ((wordD q w : ℤ) : ℚ) < 0 := by
    have h1 : wordD q w < 0 := by unfold wordD; omega
    exact_mod_cast h1
  unfold xwQ
  simpa using div_neg_of_pos_of_neg hcw hD

/-- S2, subcritical face at `c = 1` (needs `k ≥ 1`): `x_w > 0`. -/
theorem xwQ_pos_of_subcritical {q : ℤ} (hq1 : 1 ≤ q) {w : List Bool}
    (hk : 1 ≤ wordK w) (hsub : q ^ wordK w < 2 ^ w.length) :
    0 < xwQ q 1 w := by
  have hcw : (0 : ℚ) < ((wordC q w : ℤ) : ℚ) := by
    exact_mod_cast wordC_pos hq1 hk
  have hD : (0 : ℚ) < ((wordD q w : ℤ) : ℚ) := by
    have h1 : 0 < wordD q w := by unfold wordD; omega
    exact_mod_cast h1
  unfold xwQ
  simpa using div_pos hcw hD

/-- S2, supercritical face at `c = -1`: `x_w(-1) > 0`. -/
theorem xwQ_pos_of_supercritical_neg {q : ℤ} (hq1 : 1 ≤ q) {w : List Bool}
    (hsup : 2 ^ w.length < q ^ wordK w) : 0 < xwQ q (-1) w := by
  have h := xwQ_neg_of_supercritical hq1 hsup
  have hs := s1_involution q 1 w
  rw [show ((-1 : ℤ)) = -(1 : ℤ) from rfl, hs]
  linarith

/-- S2, subcritical face at `c = -1` (needs `k ≥ 1`): `x_w(-1) < 0`. -/
theorem xwQ_neg_of_subcritical_neg {q : ℤ} (hq1 : 1 ≤ q) {w : List Bool}
    (hk : 1 ≤ wordK w) (hsub : q ^ wordK w < 2 ^ w.length) :
    xwQ q (-1) w < 0 := by
  have h := xwQ_pos_of_subcritical hq1 hk hsub
  have hs := s1_involution q 1 w
  rw [show ((-1 : ℤ)) = -(1 : ℤ) from rfl, hs]
  linarith

/-! ## T3: the companion congruence and the defect floor -/

/-- Residue determination: an integer agreeing with `w^∞` to length
`n` satisfies `2^n ∣ D x - c c_w` (the residue-tower form of "the
realizer set of `w^∞` is a nested intersection of single residue
classes mod `2^l`"; compatibility across levels is
`pow_dvd_pow 2 ∘ dvd_trans`). -/
theorem companion_congruence {q c : ℤ} (hq : Odd q) (hc : Odd c) :
    ∀ (n : ℕ) (w : List Bool), w ≠ [] → ∀ x : ℤ,
      RealizesWord q c x (infPrefix w n) →
      (2 : ℤ) ^ n ∣ wordD q w * x - c * wordC q w
  | 0, w, _, x, _ => by simp
  | n + 1, w, hw, x, h => by
    obtain ⟨b, v, rfl⟩ := List.exists_cons_of_ne_nil hw
    rw [infPrefix_cons_succ, realizesWord_cons] at h
    obtain ⟨hb, hv⟩ := h
    have hvne : v ++ [b] ≠ [] := by simp
    obtain ⟨t, ht⟩ :=
      companion_congruence hq hc n (v ++ [b]) hvne (TInt q c x) hv
    rw [wordD_rotate] at ht
    cases b with
    | true =>
      have hox : Odd x := hb.mpr rfl
      have hT := TInt_of_odd hq hc hox
      have hrot := wordC_rotate_true q v
      have key : q * (wordD q (true :: v) * x - c * wordC q (true :: v)) =
          2 ^ (n + 1) * t := by
        linear_combination 2 * ht - wordD q (true :: v) * hT + c * hrot
      exact odd_dvd_transfer hq (n + 1) ⟨t, key⟩
    | false =>
      have hox : ¬ Odd x := fun hh => by simpa using hb.mp hh
      have hT := TInt_of_even (q := q) (c := c) hox
      have hrot := wordC_rotate_false q v
      exact ⟨t, by
        linear_combination 2 * ht - wordD q (false :: v) * hT + c * hrot⟩

/-- T3 divisibility, unreduced primary form (at `c = 1`, supercritical
orientation): `2^l ∣ (q^k - 2^p) x + c_w`. -/
theorem defect_floor_dvd {q x : ℤ} (hq : Odd q) {w : List Bool}
    (hw : w ≠ []) {l : ℕ} (h : AgreesTo q 1 x w l) :
    (2 : ℤ) ^ l ∣ (q ^ wordK w - 2 ^ w.length) * x + wordC q w := by
  have h1 := companion_congruence hq ⟨0, by norm_num⟩ l w hw x
    (agreesTo_iff_realizes.mp h)
  have h2 : (q ^ wordK w - 2 ^ w.length) * x + wordC q w =
      -(wordD q w * x - 1 * wordC q w) := by
    unfold wordD
    ring
  rw [h2]
  exact dvd_neg.mpr h1

/-- T3 (DEFECT FLOOR, exact, unreduced): a positive integer agreeing
with a supercritical `w^∞` to length `l` obeys
`2^l ≤ (q^k - 2^p) x + c_w`. -/
theorem defect_floor {q x : ℤ} (hq : Odd q) (hq1 : 1 ≤ q) {w : List Bool}
    (hw : w ≠ []) (hsup : 2 ^ w.length < q ^ wordK w) (hx : 1 ≤ x)
    {l : ℕ} (h : AgreesTo q 1 x w l) :
    (2 : ℤ) ^ l ≤ (q ^ wordK w - 2 ^ w.length) * x + wordC q w := by
  have hd := defect_floor_dvd hq hw h
  have hA : (1 : ℤ) ≤ q ^ wordK w - 2 ^ w.length := by omega
  have hAx : (1 : ℤ) ≤ (q ^ wordK w - 2 ^ w.length) * x := by
    calc (1 : ℤ) = 1 * 1 := by norm_num
    _ ≤ (q ^ wordK w - 2 ^ w.length) * x :=
        mul_le_mul hA hx (by norm_num) (by omega)
  have hcw : (0 : ℤ) ≤ wordC q w := wordC_nonneg (by omega) w
  exact Int.le_of_dvd (by omega) hd

/-- T3 in the row's lowest-terms display: with the odd common factor
`g` extracted (`q^k - 2^p = g d`, `c_w = g a`), both the divisibility
`2^l ∣ d x + a` and the floor `2^l ≤ d x + a` hold. -/
theorem defect_floor_reduced {q x : ℤ} (hq : Odd q) (hq1 : 1 ≤ q)
    {w : List Bool} (hw : w ≠ []) (hsup : 2 ^ w.length < q ^ wordK w)
    (hx : 1 ≤ x) {l : ℕ} (h : AgreesTo q 1 x w l) {g d a : ℤ}
    (hg : Odd g) (hg1 : 1 ≤ g)
    (hgd : q ^ wordK w - 2 ^ w.length = g * d) (hga : wordC q w = g * a) :
    (2 : ℤ) ^ l ∣ d * x + a ∧ (2 : ℤ) ^ l ≤ d * x + a := by
  have hdvd := defect_floor_dvd hq hw h
  rw [hgd, hga] at hdvd
  have h1 : (2 : ℤ) ^ l ∣ g * (d * x + a) := by
    have he : g * d * x + g * a = g * (d * x + a) := by ring
    rwa [he] at hdvd
  have h2 := odd_dvd_transfer hg l h1
  refine ⟨h2, ?_⟩
  have hA : (1 : ℤ) ≤ q ^ wordK w - 2 ^ w.length := by omega
  have hd1 : 1 ≤ d := by
    by_contra hd0
    have hd0' : d ≤ 0 := by omega
    have h3 : g * d ≤ g * 0 := mul_le_mul_of_nonneg_left hd0' (by omega)
    omega
  have hcw : (0 : ℤ) ≤ wordC q w := wordC_nonneg (by omega) w
  have ha0 : 0 ≤ a := by
    by_contra ha
    have ha' : a ≤ -1 := by omega
    have h3 : g * a ≤ g * (-1) := mul_le_mul_of_nonneg_left ha' (by omega)
    omega
  have hdx : (1 : ℤ) ≤ d * x := by
    calc (1 : ℤ) = 1 * 1 := by norm_num
    _ ≤ d * x := mul_le_mul hd1 hx (by norm_num) (by omega)
  exact Int.le_of_dvd (by omega) h2


/-- Phase-uniform floor at the canonical profile: agreement with ANY
rotation of `(1,1,0)^∞` obeys `2^l ≤ x + 10` (realizers -5, -7, -10). -/
theorem phase_uniform_110 {x : ℤ} (hx : 1 ≤ x) {l : ℕ}
    (h : AgreesTo 3 1 x w110 l ∨ AgreesTo 3 1 x [true, false, true] l ∨
      AgreesTo 3 1 x [false, true, true] l) :
    (2 : ℤ) ^ l ≤ x + 10 := by
  have hq : Odd (3 : ℤ) := ⟨1, by norm_num⟩
  rcases h with h | h | h
  · have h1 := defect_floor hq (by norm_num) (by simp [w110]) (by decide)
      hx h
    have e1 : wordK w110 = 2 := by decide
    have e2 : wordC 3 w110 = 5 := by decide
    have e3 : w110.length = 3 := by decide
    rw [e1, e2, e3] at h1
    norm_num at h1
    omega
  · have h1 := defect_floor hq (by norm_num) (by simp) (by decide) hx h
    have e1 : wordK [true, false, true] = 2 := by decide
    have e2 : wordC 3 [true, false, true] = 7 := by decide
    have e3 : ([true, false, true] : List Bool).length = 3 := by decide
    rw [e1, e2, e3] at h1
    norm_num at h1
    omega
  · have h1 := defect_floor hq (by norm_num) (by simp) (by decide) hx h
    have e1 : wordK [false, true, true] = 2 := by decide
    have e2 : wordC 3 [false, true, true] = 10 := by decide
    have e3 : ([false, true, true] : List Bool).length = 3 := by decide
    rw [e1, e2, e3] at h1
    norm_num at h1
    omega

/-! ## T3 tightness: the family `x = 2^l - 5`, ALL `l ≥ 3` -/

/-- Tightness engine: for every `j` and odd `m ≥ 1`, the value
`2^j m - 5` agrees with `(1,1,0)^∞` to length exactly `j` (agreement
to `j`, mismatch at `j`).  The page's machine caps `l ∈ [3,60] ∪
{180}` are instances of `j = l, m = 1`. -/
theorem tight_core : ∀ (j : ℕ) (m : ℤ), Odd m → 1 ≤ m →
    AgreesTo 3 1 (2 ^ j * m - 5) w110 j ∧
      ¬ (Odd ((TInt 3 1)^[j] (2 ^ j * m - 5)) ↔
          w110.getD (j % 3) false = true)
  | 0, m, hm, _ => by
    constructor
    · intro i hi
      omega
    · obtain ⟨r, hr⟩ := hm
      simp only [pow_zero, one_mul, Function.iterate_zero_apply]
      rw [show w110.getD (0 % 3) false = true from rfl]
      have h1 : ¬ Odd (m - 5) := by
        rw [Int.not_odd_iff_even]
        exact ⟨r - 2, by omega⟩
      simpa using h1
  | 1, m, hm, _ => by
    obtain ⟨r, hr⟩ := hm
    have hq : Odd (3 : ℤ) := ⟨1, by norm_num⟩
    have hc : Odd (1 : ℤ) := ⟨0, by norm_num⟩
    have hox : Odd (2 ^ 1 * m - 5) := ⟨m - 3, by ring⟩
    have hTe := TInt_of_odd hq hc hox
    have hT1 : TInt 3 1 (2 ^ 1 * m - 5) = 3 * m - 7 := by omega
    constructor
    · intro i hi
      have hi0 : i = 0 := by omega
      subst hi0
      simp only [show w110.length = 3 from rfl]
      rw [show w110.getD (0 % 3) false = true from rfl]
      simpa using hox
    · rw [Function.iterate_one, hT1,
        show w110.getD (1 % 3) false = true from rfl]
      have h1 : ¬ Odd (3 * m - 7) := by
        rw [Int.not_odd_iff_even]
        exact ⟨3 * r - 2, by omega⟩
      simpa using h1
  | 2, m, hm, _ => by
    obtain ⟨r, hr⟩ := hm
    have hq : Odd (3 : ℤ) := ⟨1, by norm_num⟩
    have hc : Odd (1 : ℤ) := ⟨0, by norm_num⟩
    have hox : Odd (2 ^ 2 * m - 5) := ⟨2 * m - 3, by ring⟩
    have hTe := TInt_of_odd hq hc hox
    have hT1 : TInt 3 1 (2 ^ 2 * m - 5) = 6 * m - 7 := by omega
    have hox1 : Odd (6 * m - 7) := ⟨3 * m - 4, by ring⟩
    have hTe' := TInt_of_odd hq hc hox1
    have hT2 : TInt 3 1 (6 * m - 7) = 9 * m - 10 := by omega
    have e1 : (TInt 3 1)^[1] (2 ^ 2 * m - 5) = 6 * m - 7 := by
      rw [Function.iterate_one, hT1]
    have e2 : (TInt 3 1)^[2] (2 ^ 2 * m - 5) = 9 * m - 10 := by
      rw [show (2 : ℕ) = 1 + 1 from rfl, Function.iterate_succ_apply',
        e1, hT2]
    constructor
    · intro i hi
      simp only [show w110.length = 3 from rfl]
      interval_cases i
      · rw [show w110.getD (0 % 3) false = true from rfl]
        simpa using hox
      · rw [e1, show w110.getD (1 % 3) false = true from rfl]
        simpa using hox1
    · rw [e2, show w110.getD (2 % 3) false = false from rfl]
      have h1 : Odd (9 * m - 10) := ⟨9 * r - 1, by omega⟩
      simpa using h1
  | (j + 3), m, hm, hm1 => by
    obtain ⟨r, hr⟩ := hm
    have hq : Odd (3 : ℤ) := ⟨1, by norm_num⟩
    have hc : Odd (1 : ℤ) := ⟨0, by norm_num⟩
    have h2j : (0 : ℤ) < 2 ^ j := by positivity
    set A : ℤ := 2 ^ j * m with hA
    have hApos : 1 ≤ A := by
      have h1 : (1 : ℤ) * 1 ≤ 2 ^ j * m :=
        mul_le_mul (by omega) hm1 (by norm_num) (by omega)
      simpa [hA] using h1
    have hx0 : 2 ^ (j + 3) * m - 5 = 8 * A - 5 := by
      rw [hA, pow_add]
      ring
    have hox : Odd (8 * A - 5) := ⟨4 * A - 3, by ring⟩
    have hT1e := TInt_of_odd hq hc hox
    have hT1 : TInt 3 1 (8 * A - 5) = 12 * A - 7 := by omega
    have hox1 : Odd (12 * A - 7) := ⟨6 * A - 4, by ring⟩
    have hT2e := TInt_of_odd hq hc hox1
    have hT2 : TInt 3 1 (12 * A - 7) = 18 * A - 10 := by omega
    have hox2 : ¬ Odd (18 * A - 10) := by
      rw [Int.not_odd_iff_even]
      exact ⟨9 * A - 5, by ring⟩
    have hT3e := TInt_of_even (q := 3) (c := 1) hox2
    have hT3 : TInt 3 1 (18 * A - 10) = 9 * A - 5 := by omega
    have h9A : 9 * A - 5 = 2 ^ j * (9 * m) - 5 := by
      rw [hA]
      ring
    have e1 : (TInt 3 1)^[1] (8 * A - 5) = 12 * A - 7 := by
      rw [Function.iterate_one, hT1]
    have e2 : (TInt 3 1)^[2] (8 * A - 5) = 18 * A - 10 := by
      rw [show (2 : ℕ) = 1 + 1 from rfl, Function.iterate_succ_apply',
        e1, hT2]
    have e3 : (TInt 3 1)^[3] (8 * A - 5) = 2 ^ j * (9 * m) - 5 := by
      rw [show (3 : ℕ) = 2 + 1 from rfl, Function.iterate_succ_apply',
        e2, hT3, h9A]
    have IH := tight_core j (9 * m) ⟨9 * r + 4, by omega⟩ (by omega)
    rw [hx0]
    constructor
    · intro i hi
      simp only [show w110.length = 3 from rfl]
      by_cases hi3 : i < 3
      · interval_cases i
        · rw [show w110.getD (0 % 3) false = true from rfl]
          simpa using hox
        · rw [e1, show w110.getD (1 % 3) false = true from rfl]
          simpa using hox1
        · rw [e2, show w110.getD (2 % 3) false = false from rfl]
          simpa using hox2
      · obtain ⟨i', rfl⟩ : ∃ i', i = i' + 3 := ⟨i - 3, by omega⟩
        have hiter : (TInt 3 1)^[i' + 3] (8 * A - 5) =
            (TInt 3 1)^[i'] (2 ^ j * (9 * m) - 5) := by
          rw [Function.iterate_add_apply, e3]
        rw [hiter, show (i' + 3) % 3 = i' % 3 by omega]
        have IH1 := IH.1 i' (by omega)
        simp only [show w110.length = 3 from rfl] at IH1
        exact IH1
    · have hiter : (TInt 3 1)^[j + 3] (8 * A - 5) =
          (TInt 3 1)^[j] (2 ^ j * (9 * m) - 5) := by
        rw [Function.iterate_add_apply, e3]
      rw [hiter, show (j + 3) % 3 = j % 3 by omega]
      exact IH.2

/-- T3 TIGHT (all `l ≥ 3`, superseding the machine cap): `x = 2^l - 5`
is a positive integer that agrees with `(1,1,0)^∞` to exactly `l` and
attains the floor with equality: `1 · x + 5 = 2^l`. -/
theorem tight_family {l : ℕ} (hl : 3 ≤ l) :
    1 ≤ (2 : ℤ) ^ l - 5 ∧
      AgreesTo 3 1 (2 ^ l - 5) w110 l ∧
      ¬ AgreesTo 3 1 (2 ^ l - 5) w110 (l + 1) ∧
      1 * ((2 : ℤ) ^ l - 5) + 5 = 2 ^ l := by
  have h := tight_core l 1 ⟨0, by norm_num⟩ (by norm_num)
  rw [mul_one] at h
  have hpos : (8 : ℤ) ≤ 2 ^ l := by
    calc (8 : ℤ) = 2 ^ 3 := by norm_num
    _ ≤ 2 ^ l := pow_le_pow_right₀ (by norm_num) hl
  refine ⟨by omega, h.1, ?_, by ring⟩
  intro hcon
  exact h.2 (hcon l (by omega))

/-! ## T3 per-window legs: the growth ledger and the defect pigeonhole -/

/-- One-step recurrence for the odd-step counter. -/
theorem oddCount_succ (q c x : ℤ) (j : ℕ) :
    oddCount q c x (j + 1) =
      oddCount q c x j + if Odd ((TInt q c)^[j] x) then 1 else 0 := by
  unfold oddCount
  rw [Finset.range_add_one, Finset.filter_insert]
  by_cases h : Odd ((TInt q c)^[j] x)
  · rw [if_pos h, if_pos h, Finset.card_insert_of_notMem (by simp)]
  · rw [if_neg h, if_neg h, add_zero]

/-- Odd steps are EXACT on the `(x+1)`-clock: `2 (T x + 1) = 3 (x + 1)`. -/
theorem odd_step_exact {x : ℤ} (hx : Odd x) :
    2 * (TInt 3 1 x + 1) = 3 * (x + 1) := by
  have h := TInt_of_odd (q := 3) (c := 1) ⟨1, by norm_num⟩ ⟨0, by norm_num⟩ hx
  omega

/-- The exact growth ledger: `2^o (x_j + 1) ≤ 3^o (x_0 + 1)` with `o`
the number of odd steps (odd steps exact, even steps shrink). -/
theorem growth_ledger {x : ℤ} (hx : 1 ≤ x) (j : ℕ) :
    2 ^ oddCount 3 1 x j * ((TInt 3 1)^[j] x + 1) ≤
      3 ^ oddCount 3 1 x j * (x + 1) := by
  have hq : Odd (3 : ℤ) := ⟨1, by norm_num⟩
  induction j with
  | zero => simp [oddCount]
  | succ j ih =>
    rw [oddCount_succ, Function.iterate_succ_apply']
    set y := (TInt 3 1)^[j] x with hy
    set o := oddCount 3 1 x j with ho
    have hy1 : 1 ≤ y := TInt_iterate_pos hq (by norm_num) (Or.inl rfl) hx j
    by_cases hodd : Odd y
    · rw [if_pos hodd, pow_succ, pow_succ]
      have hstep := odd_step_exact hodd
      calc 2 ^ o * 2 * (TInt 3 1 y + 1) = 2 ^ o * (2 * (TInt 3 1 y + 1)) := by
            ring
      _ = 2 ^ o * (3 * (y + 1)) := by rw [hstep]
      _ = 3 * (2 ^ o * (y + 1)) := by ring
      _ ≤ 3 * (3 ^ o * (x + 1)) := by
            have h1 := mul_le_mul_of_nonneg_left ih (by norm_num : (0:ℤ) ≤ 3)
            linarith
      _ = 3 ^ o * 3 * (x + 1) := by ring
    · rw [if_neg hodd, add_zero]
      have hstep := TInt_of_even (q := 3) (c := 1) hodd
      have h1 : TInt 3 1 y + 1 ≤ y + 1 := by omega
      calc 2 ^ o * (TInt 3 1 y + 1) ≤ 2 ^ o * (y + 1) :=
            mul_le_mul_of_nonneg_left h1 (by positivity)
      _ ≤ 3 ^ o * (x + 1) := ih

/-- Per-window BLOCK CAP (the row's chained corollary, log-free): an
agreement block of length `l` starting at step `b` of the orbit obeys
`2^{l + o} ≤ ((q^k - 2^p) + c_w) · 3^o (x_0 + 1)` with `o` the odd
steps before the block (here `q = 3`). -/
theorem block_cap {w : List Bool} (hw : w ≠ [])
    (hsup : (2 : ℤ) ^ w.length < 3 ^ wordK w) {x : ℤ} (hx : 1 ≤ x) (b l : ℕ)
    (h : AgreesTo 3 1 ((TInt 3 1)^[b] x) w l) :
    (2 : ℤ) ^ (l + oddCount 3 1 x b) ≤
      ((3 ^ wordK w - 2 ^ w.length) + wordC 3 w) *
        (3 ^ oddCount 3 1 x b * (x + 1)) := by
  have hq : Odd (3 : ℤ) := ⟨1, by norm_num⟩
  set y := (TInt 3 1)^[b] x with hy
  set o := oddCount 3 1 x b with ho
  have hy1 : 1 ≤ y := TInt_iterate_pos hq (by norm_num) (Or.inl rfl) hx b
  have hfl := defect_floor hq (by norm_num) hw hsup hy1 h
  have hled := growth_ledger hx b
  rw [← hy, ← ho] at hled
  set A : ℤ := 3 ^ wordK w - 2 ^ w.length with hAdef
  set B : ℤ := wordC 3 w with hBdef
  have hA1 : (1 : ℤ) ≤ A := by
    rw [hAdef]
    omega
  have hB0 : (0 : ℤ) ≤ B := wordC_nonneg (by norm_num) w
  have hmid : A * y + B ≤ (A + B) * (y + 1) := by
    have hexp : (A + B) * (y + 1) = A * y + B + (A + B * y) := by ring
    have hBy : (0 : ℤ) ≤ B * y := mul_nonneg hB0 (by omega)
    rw [hexp]
    linarith
  calc (2 : ℤ) ^ (l + o) = 2 ^ l * 2 ^ o := by rw [pow_add]
  _ ≤ (A * y + B) * 2 ^ o :=
      mul_le_mul_of_nonneg_right hfl (by positivity)
  _ ≤ ((A + B) * (y + 1)) * 2 ^ o :=
      mul_le_mul_of_nonneg_right hmid (by positivity)
  _ = (A + B) * (2 ^ o * (y + 1)) := by ring
  _ ≤ (A + B) * (3 ^ o * (x + 1)) :=
      mul_le_mul_of_nonneg_left hled (by linarith)

/-- Abstract DEFECT PIGEONHOLE (the segment reading): if every window
of `B + 1` consecutive positions inside `[0, N)` contains a defect,
the defect count in `[0, N)` is at least `⌊N / (B+1)⌋` (which is
`≥ N/(B+1) - 1`, the row's display). -/
theorem defect_pigeonhole {f : ℕ → Bool} {N B : ℕ}
    (hgap : ∀ i, i + B < N → ∃ j, i ≤ j ∧ j ≤ i + B ∧ f j = true) :
    N / (B + 1) ≤ ((Finset.range N).filter (fun i => f i = true)).card := by
  have hkey : ∀ t : ℕ, t < N / (B + 1) → t * (B + 1) + B < N := by
    intro t ht
    have h1 : t + 1 ≤ N / (B + 1) := ht
    have h2 : (t + 1) * (B + 1) ≤ N :=
      (Nat.le_div_iff_mul_le (by omega)).mp h1
    have h3 : (t + 1) * (B + 1) = t * (B + 1) + B + 1 := by ring
    omega
  have hchoice : ∀ t : ℕ, ∃ j, t < N / (B + 1) →
      (t * (B + 1) ≤ j ∧ j ≤ t * (B + 1) + B ∧ f j = true) := by
    intro t
    by_cases ht : t < N / (B + 1)
    · obtain ⟨j, hj⟩ := hgap (t * (B + 1)) (hkey t ht)
      exact ⟨j, fun _ => hj⟩
    · exact ⟨0, fun h => absurd h ht⟩
  choose g hg using hchoice
  have hmaps : ∀ t ∈ Finset.range (N / (B + 1)),
      g t ∈ (Finset.range N).filter (fun i => f i = true) := by
    intro t ht
    rw [Finset.mem_range] at ht
    obtain ⟨h1, h2, h3⟩ := hg t ht
    rw [Finset.mem_filter, Finset.mem_range]
    exact ⟨by have := hkey t ht; omega, h3⟩
  have hinj : Set.InjOn g (Finset.range (N / (B + 1))) := by
    have key : ∀ t1 t2 : ℕ, t1 < N / (B + 1) → t2 < N / (B + 1) →
        g t1 = g t2 → t1 < t2 → False := by
      intro t1 t2 h1 h2 heq hlt
      obtain ⟨a1, a2, _⟩ := hg t1 h1
      obtain ⟨b1, b2, _⟩ := hg t2 h2
      have hstep : (t1 + 1) * (B + 1) ≤ t2 * (B + 1) :=
        Nat.mul_le_mul_right _ (by omega)
      have h3 : (t1 + 1) * (B + 1) = t1 * (B + 1) + B + 1 := by ring
      omega
    intro t1 h1 t2 h2 heq
    rw [Finset.mem_coe, Finset.mem_range] at h1 h2
    by_contra hne
    rcases Nat.lt_or_ge t1 t2 with hlt | hge
    · exact key t1 t2 h1 h2 heq hlt
    · exact key t2 t1 h2 h1 heq.symm (by omega)
  have := Finset.card_le_card_of_injOn g hmaps hinj
  simpa using this


/-! ## The packaged claim -/

namespace L260

/-- **Claim L260**: the 23 named statement parts, packaged -- each
component proof lands on the corresponding named part (the two T4
attainment parts land on the census witness legs
`q5Table_realizesInf` / `q9Table_realizesInf`). -/
theorem claim : L260.statement :=
  ⟨fun _ _ hq hc => composite_identity hq hc,
    fun _ _ hq _ hw => ⟨xwQ_fixed hq hw, fun _ ht => xwQ_unique hq hw ht⟩,
    fun _ _ hq hc => two_pow_dvd_sub_of_realizes hq hc,
    fun _ _ hq hc => exists_realizer hq hc,
    fun _ _ hq hc => companion_congruence hq hc,
    fun _ _ _ hq hc _ h => periodic_word_cycle hq hc h,
    fun _ _ hq hq3 hx _ hw hsup s => t2_supercritical_sign hq hq3 hx hw hsup s,
    fun _ _ _ hq hq1 hc hx _ hw h => s3_kill hq hq1 hc hx hw h,
    fun q c w => s1_involution q c w,
    fun _ _ hq hq1 _ hw hsup hx _ h => defect_floor hq hq1 hw hsup hx h,
    fun _ hl => tight_family hl,
    fun _ hx _ h => phase_uniform_110 hx h,
    fun _ hx => odd_step_exact hx,
    fun _ hx j => growth_ledger hx j,
    census_neg_q3,
    negTable_realizesInf,
    census_pos_q3,
    posTable_realizesInf,
    census_q5.1,
    q5Table_realizesInf,
    census_q9.1,
    q9Table_realizesInf,
    s5_cells.2.2.2.2.2.2.2.2⟩

end L260

end Collatz
