/-
Collatz/Wall/L261_CfLadderFloors/Fidelity.lean --
statement-fidelity suite for claim L261 (the CF ladder): probes
pinned against the NAMED statement parts
(`Collatz.L261.statement`'s conjuncts), with the Theorem-Z section
carrying the per-cell provenance disclosure (kernel-certified vs
derived).

Claim pinned here: L261 -- THE CF
LADDER: Theorem B profile-uniform positivity floor over ALL
supercritical words; Theorem A chained defect floor; Lemma QC
quasi-cycle value cap (subcritical side) + the independent
anchored-floor replay;
the CF ladder of log2 3 in exact integer-power form; rung-0/rung-1
anchors; the 14-cell Theorem-Z kill table (four kernel-certified
cells, ten derived by the cell statement's monotonicities); the
sign-asymmetry datum. Wiki claim: wiki/theory/wall/wallb/d1/L261_cf_ladder.

Method, per pin: the PROSE statement is transcribed into Lean
first, then proved FROM the delivered theorem (a bare
`example := <name>` certifies agreement up to definitional
unfolding; short derivations certify propositional matches, e.g.
the tightness criterion re-read as "(2^{pR} - c)/D is a POSITIVE
integer").  Definition pins evaluate the ladder data on the prose's
own constants (rung profiles, CF convergents, the (8,5) core
842/13); consequence probes derive concrete instances; non-vacuity
witnesses show hypotheses jointly satisfiable.  Disclosed scope
facts (B(ii) stated for all R with R = 0 a harmless trivial
instance; sign consequences of B(i) ride the schedule vocabulary's
decls; the Z-cell provenance split below) are pinned as stated,
not "repaired". -/
import Collatz.Wall.L261_CfLadderFloors.Proof

/-! # Fidelity: L261, the CF ladder

Statement-fidelity pins for claim L261 (wiki claim
wiki/theory/wall/wallb/d1/L261_cf_ladder). -/

-- kernel-evaluation headroom for the 1054-letter profile literal
-- (same settings as the proof leaves)
set_option maxRecDepth 200000

namespace Collatz.L261

/-! ## Theorem B(i): the sign law by formula

Prose: "the periodic core is x_{w0} = c_{w0}/(2^p - 3^k) =
-c_{w0}/D with D := 3^k - 2^p >= 1 and c_{w0} >= 0: EVERY
supercritical core is a negative rational with odd denominator
dividing D; every subcritical core (3^k < 2^p) is >= 0." -/

/-- RESTATEMENT PIN, B(i)'s formula + denominator law: core
`= -c_w/D`, reduced denominator odd and dividing `D`. -/
private theorem pin_1 (w : List Bool) (hw : w ≠ []) :
    xwQ 3 1 w =
      -((wordC 3 w : ℚ) / ((3 ^ wordK w - 2 ^ w.length : ℤ) : ℚ)) ∧
      ((xwQ 3 1 w).den : ℤ) ∣ 3 ^ wordK w - 2 ^ w.length ∧
      Odd ((xwQ 3 1 w).den : ℤ) :=
  ⟨xwQ_display w, xwQ_den_dvd w, xwQ_den_odd hw⟩

/-- RESTATEMENT PIN, B(i)'s ingredients `D >= 1` (supercritical)
and `c_w >= 0`: the named constants have the prose's signs. -/
private theorem pin_2 {w : List Bool} (hsup : (2 : ℤ) ^ w.length < 3 ^ wordK w) :
    1 ≤ (3 : ℤ) ^ wordK w - 2 ^ w.length ∧ 0 ≤ wordC 3 w :=
  ⟨by omega, wordC_nonneg (by norm_num) w⟩

/-- CONSEQUENCE PROBE, B(i)'s subcritical face ("every subcritical
core is >= 0") -- assembled from L260's sign lemma (cited by the
row, not re-proved there) plus the `k = 0` degenerate case where
the core is exactly 0. -/
private theorem pin_3 {w : List Bool} (hsub : (3 : ℤ) ^ wordK w < 2 ^ w.length) :
    0 ≤ xwQ 3 1 w := by
  rcases Nat.eq_zero_or_pos (wordK w) with hk | hk
  · unfold xwQ
    rw [wordC_eq_zero_of_wordK_eq_zero 3 hk]
    norm_num
  · exact le_of_lt (xwQ_pos_of_subcritical (by norm_num) hk hsub)

/-- DEFINITION PIN, B(i) at the (110) rung: `D = 3^2 - 2^3 = 1`,
`c_w = 5`, core `-5` (rung 1 of the ladder). -/
private theorem pin_4 : (3 : ℤ) ^ wordK w110 - 2 ^ w110.length = 1 ∧
    wordC 3 w110 = 5 ∧ xwQ 3 1 w110 = -5 := by
  refine ⟨by decide, by decide, ?_⟩
  unfold xwQ
  rw [show wordC 3 w110 = 5 by decide, show wordD 3 w110 = -1 by decide]
  norm_num

/-! ## Theorem B(ii): the profile-uniform floor -/

/-- RESTATEMENT PIN, the `w0^R` bridge: realizing the literal
`R`-fold repeat IS agreeing with `w0^∞` to `pR` letters (the
delivery renders `w0^R` as `(List.replicate R w0).flatten`;
the bridge is proved, not assumed). -/
private theorem pin_5 (w : List Bool) (R : ℕ) (x : ℤ) :
    RealizesWord 3 1 x ((List.replicate R w).flatten) ↔
      AgreesTo 3 1 x w (w.length * R) :=
  realizes_replicate_iff w R x

/-- RESTATEMENT PIN, Theorem B(ii) ("every positive integer x whose
T-orbit realizes w0^R, any R >= 1, satisfies D x + c_{w0} >=
2^{pR}"): stated for ALL `R` (the `R = 0` instance is trivially
true -- harmless inclusion, per the card's statement audit). -/
private theorem pin_6 {w0 : List Bool} (hw : w0 ≠ [])
    (hsup : (2 : ℤ) ^ w0.length < 3 ^ wordK w0) {x : ℤ} (hx : 1 ≤ x)
    (R : ℕ) (h : RealizesWord 3 1 x ((List.replicate R w0).flatten)) :
    (2 : ℤ) ^ (w0.length * R) ≤
      (3 ^ wordK w0 - 2 ^ w0.length) * x + wordC 3 w0 :=
  uniform_floor_repeat hw hsup hx R h

/-- RESTATEMENT PIN, the class characterization CONVERSE (the
route from `companion_congruence` to an exact class description):
membership in the congruence class forces agreement. -/
private theorem pin_7 {w0 : List Bool} (hw : w0 ≠ []) {l : ℕ} {x : ℤ}
    (h : (2 : ℤ) ^ l ∣ (3 ^ wordK w0 - 2 ^ w0.length) * x + wordC 3 w0) :
    AgreesTo 3 1 x w0 l :=
  agree_class_of_congruence hw h

/-- **RESTATEMENT PIN, Theorem B tightness in the prose's own
words** (the positive-integrality form): the floor at `w0^R` is
attained by a positive-integer realizer IFF `(2^{pR} - c_{w0})/D`
is a POSITIVE integer -- transcribed literally as the existence of
an integer `t >= 1` with `D t = 2^{pR} - c_{w0}`, then proved
equivalent to the packaged pair form (`D ∣ · ∧ D <= ·`). -/
theorem tight_iff_positive_integer_quotient {w0 : List Bool}
    (hw : w0 ≠ []) (hsup : (2 : ℤ) ^ w0.length < 3 ^ wordK w0)
    (R : ℕ) :
    (∃ x : ℤ, 1 ≤ x ∧
        RealizesWord 3 1 x ((List.replicate R w0).flatten) ∧
        (3 ^ wordK w0 - 2 ^ w0.length) * x + wordC 3 w0 =
          2 ^ (w0.length * R)) ↔
      ∃ t : ℤ, 1 ≤ t ∧
        (3 ^ wordK w0 - 2 ^ w0.length) * t =
          2 ^ (w0.length * R) - wordC 3 w0 := by
  rw [uniform_floor_tight_iff hw hsup R]
  have hD1 : (1 : ℤ) ≤ 3 ^ wordK w0 - 2 ^ w0.length := by omega
  constructor
  · rintro ⟨⟨t, ht⟩, hle⟩
    refine ⟨t, ?_, ht.symm⟩
    by_contra hcon
    have ht0 : t ≤ 0 := by omega
    have hm : (3 ^ wordK w0 - 2 ^ w0.length : ℤ) * t ≤
        (3 ^ wordK w0 - 2 ^ w0.length) * 0 :=
      mul_le_mul_of_nonneg_left ht0 (by omega)
    omega
  · rintro ⟨t, ht1, ht⟩
    refine ⟨⟨t, ht.symm⟩, ?_⟩
    have hm : (3 ^ wordK w0 - 2 ^ w0.length : ℤ) * 1 ≤
        (3 ^ wordK w0 - 2 ^ w0.length) * t :=
      mul_le_mul_of_nonneg_left ht1 (by omega)
    omega

/-! ## Theorem A: the chained defect floor -/

/-- RESTATEMENT PIN, the defect notion: position `i` differs from
the periodic extension of `w0` read at phase `ph` (the phase
quantifier is a free variable, per the row's "ANY fixed phase"). -/
private theorem pin_8 (w0 : List Bool) (ph : ℕ) (x : ℤ) (i : ℕ) :
    DefectAt w0 ph x i ↔
      ¬ (Odd ((TInt 3 1)^[i] x) ↔
          w0.getD ((i + ph) % w0.length) false = true) :=
  Iff.rfl

/-- RESTATEMENT PIN, the defect count over `[0, L)`. -/
private theorem pin_9 (w0 : List Bool) (ph : ℕ) (x : ℤ) (L : ℕ) :
    defectCard w0 ph x L =
      ((Finset.range L).filter (DefectAt w0 ph x)).card :=
  rfl

/-- RESTATEMENT PIN, Theorem A in the row's `c_max` display
("constants D, c_max := max over rotations r of c_{sigma^r w0}";
run-start hypothesis = "every defect-free maximal run's START VALUE
is <= X" rendered literally as: every non-defect position whose
predecessor is a defect, or the window start, has value <= X):
`2^{L-d} <= (D X + c_max)^{d+1}`. -/
private theorem pin_10 {w0 : List Bool} (hw : w0 ≠ [])
    (hsup : (2 : ℤ) ^ w0.length < 3 ^ wordK w0) {X : ℤ} (hX : 1 ≤ X)
    (L ph : ℕ) (x : ℤ) (hx : 1 ≤ x)
    (hstart : ∀ i < L, ¬ DefectAt w0 ph x i →
      (i = 0 ∨ DefectAt w0 ph x (i - 1)) → (TInt 3 1)^[i] x ≤ X) :
    (2 : ℤ) ^ (L - defectCard w0 ph x L) ≤
      ((3 ^ wordK w0 - 2 ^ w0.length) * X + cMax w0) ^
        (defectCard w0 ph x L + 1) :=
  chained_defect_floor_cmax hw hsup hX L ph x hx hstart

/-- RESTATEMENT PIN, the row's parenthetical "window values <= X
suffices". -/
private theorem pin_11 {w0 : List Bool} (hw : w0 ≠ [])
    (hsup : (2 : ℤ) ^ w0.length < 3 ^ wordK w0) {C : ℤ}
    (hC : ∀ r : ℕ, wordC 3 (w0.rotate r) ≤ C) {X : ℤ} (hX : 1 ≤ X)
    (L ph : ℕ) (x : ℤ) (hx : 1 ≤ x)
    (hval : ∀ i < L, (TInt 3 1)^[i] x ≤ X) :
    (2 : ℤ) ^ (L - defectCard w0 ph x L) ≤
      ((3 ^ wordK w0 - 2 ^ w0.length) * X + C) ^
        (defectCard w0 ph x L + 1) :=
  chained_defect_floor_values hw hsup hC hX L ph x hx hval

/-- RESTATEMENT PIN, the `c_max` constant covers ALL rotations
(Theorem B(i) applies to every rotation -- the proof's rotated
prefix bound). -/
private theorem pin_12 {w0 : List Bool} (hw : w0 ≠ []) (r : ℕ) :
    wordC 3 (w0.rotate r) ≤ cMax w0 :=
  wordC_rotate_le_cMax hw r

/-- DEFINITION PIN, `c_max` at the canonical profile: the three
rotation constants are 5, 7, 10, so `cMax w110 = 10`. -/
private theorem pin_13 : cMax w110 = 10 ∧ wordC 3 (w110.rotate 1) = 7 ∧
    wordC 3 (w110.rotate 2) = 10 := by
  refine ⟨by decide, by decide, by decide⟩

/-- NON-VACUITY WITNESS + CONSEQUENCE PROBE, Theorem A on a real
window: `x = 27`, profile `(110)`, phase 0, `L = 10`, all window
values `<= 242` -- the hypotheses are jointly satisfiable and the
certificate holds with the concrete defect count `d = 1`. -/
private theorem pin_14 : (2 : ℤ) ^ (10 - defectCard w110 0 27 10) ≤
    ((3 ^ wordK w110 - 2 ^ w110.length) * 242 + cMax w110) ^
      (defectCard w110 0 27 10 + 1) := by
  have hval : ∀ i < 10, (TInt 3 1)^[i] 27 ≤ (242 : ℤ) := by decide
  exact chained_defect_floor_cmax (by decide) (by decide) (by norm_num)
    10 0 27 (by norm_num) (fun i hi _ _ => hval i hi)

/-- DEFINITION PIN for the probe above: the orbit word of 27
differs from `(110)^∞` at exactly one position in `[0, 10)`. -/
private theorem pin_15 : defectCard w110 0 27 10 = 1 := by decide

/-! ## Lemma QC: the quasi-cycle value cap and the L-b replay -/

/-- RESTATEMENT PIN, Lemma QC ("on any window with odd points >= 41
whose density is at-or-below critical (3^O <= 2^N),
x_{s+N} 123^O <= x_s 124^O") -- the subcriticality hypothesis IS
the subcritical-side rescope, exactly as the card fences it.  Exact
over ℕ from the OL2 product identity (`L261.ol2_product_identity`,
proved in `Ladder.lean`; consumed here, not re-proved). -/
private theorem pin_16 (n s N : ℕ)
    (h41 : ∀ j ∈ (Finset.range N).filter
      (fun j => collatzT^[s + j] n % 2 = 1), 41 ≤ collatzT^[s + j] n)
    (hsub : 3 ^ ((Finset.range N).filter
        (fun j => collatzT^[s + j] n % 2 = 1)).card ≤ 2 ^ N) :
    collatzT^[s + N] n * 123 ^ ((Finset.range N).filter
        (fun j => collatzT^[s + j] n % 2 = 1)).card
      ≤ collatzT^[s] n * 124 ^ ((Finset.range N).filter
        (fun j => collatzT^[s + j] n % 2 = 1)).card :=
  qc_value_cap n s N h41 hsub

/-- RESTATEMENT PIN, the recorded INDEPENDENT anchored-floor
replay: `2^N 123^O <= x_s 372^O` on every window with odd points
`>= 41` (`372 = 3 · 124`; no subcriticality needed). -/
private theorem pin_17 {n : ℕ} (hn : 1 ≤ n) (s N : ℕ)
    (h41 : ∀ j ∈ (Finset.range N).filter
      (fun j => collatzT^[s + j] n % 2 = 1), 41 ≤ collatzT^[s + j] n) :
    2 ^ N * 123 ^ ((Finset.range N).filter
        (fun j => collatzT^[s + j] n % 2 = 1)).card
      ≤ collatzT^[s] n * 372 ^ ((Finset.range N).filter
        (fun j => collatzT^[s + j] n % 2 = 1)).card :=
  qc_anchored_floor hn s N h41

/-- DEFINITION PIN, the per-factor mechanism: `123(3x+1) <= 124·3x`
exactly at `x >= 41` (the eta~ absorption constant, and why 41 is
the page's floor). -/
private theorem pin_18 {x : ℕ} (hx : 41 ≤ x) : 123 * (3 * x + 1) ≤ 124 * (3 * x) :=
  qc_factor hx

/-- CONSEQUENCE PROBE, QC on a real window: `n = 41`, `s = 0`,
`N = 2` (one odd point, 41 itself; subcritical since `3 <= 4`):
the cap holds and evaluates to `31 · 123 <= 41 · 124`. -/
private theorem pin_19 :
    collatzT^[0 + 2] 41 * 123 ^ ((Finset.range 2).filter
        (fun j => collatzT^[0 + j] 41 % 2 = 1)).card
      ≤ collatzT^[0] 41 * 124 ^ ((Finset.range 2).filter
        (fun j => collatzT^[0 + j] 41 % 2 = 1)).card :=
  qc_value_cap 41 0 2 (by decide) (by decide)

/-- DEFINITION PIN for the probe above: the window is `41 → 62 →
31` with exactly one odd point, and the numeric cap is real. -/
private theorem pin_20 : collatzT^[2] 41 = 31 ∧
    ((Finset.range 2).filter
      (fun j => collatzT^[0 + j] 41 % 2 = 1)).card = 1 ∧
    (31 : ℕ) * 123 ^ 1 ≤ 41 * 124 ^ 1 := by
  refine ⟨by decide, by decide, by norm_num⟩

/-! ## The CF ladder -/

/-- DEFINITION PIN, the committed ladder data: partial quotients
`[1; 1, 1, 2, 2, 3, 1, 5, 2, 23]` and convergents
`1/1, 2/1, 3/2, 8/5, 19/12, 65/41, 84/53, 485/306, 1054/665,
24727/15601` (capped at 10 terms, exactly the row's fence). -/
private theorem pin_21 : cfQuots = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23] ∧
    cfNums = [1, 2, 3, 8, 19, 65, 84, 485, 1054, 24727] ∧
    cfDens = [1, 1, 2, 5, 12, 41, 53, 306, 665, 15601] :=
  ⟨rfl, rfl, rfl⟩

/-- RESTATEMENT PIN, the CF recurrence + base cases (the committed
convergents really are the CF convergents of the quotient list). -/
private theorem pin_22 : (∀ i, 2 ≤ i → i < 10 →
    cfNums.getD i 0 =
      cfQuots.getD i 0 * cfNums.getD (i - 1) 0 + cfNums.getD (i - 2) 0 ∧
    cfDens.getD i 0 =
      cfQuots.getD i 0 * cfDens.getD (i - 1) 0 + cfDens.getD (i - 2) 0) ∧
    (cfNums.getD 0 0 = cfQuots.getD 0 0 ∧ cfDens.getD 0 0 = 1 ∧
      cfNums.getD 1 0 = cfQuots.getD 1 0 * cfQuots.getD 0 0 + 1 ∧
      cfDens.getD 1 0 = cfQuots.getD 1 0) :=
  ⟨cf_recurrence, cf_base⟩

/-- RESTATEMENT PIN, alternation around `L3` in exact integer-power
form ("convergents alternate around L3, so the SUPERCRITICAL rungs
are every other one"): even index supercritical (`3^k > 2^p`), odd
index subcritical, through `3^15601 < 2^24727`. -/
private theorem pin_23 : ∀ i, i < 10 →
    (i % 2 = 0 → 2 ^ cfNums.getD i 0 < 3 ^ cfDens.getD i 0) ∧
    (i % 2 = 1 → 3 ^ cfDens.getD i 0 < 2 ^ cfNums.getD i 0) :=
  cf_alternation

/-- CONSEQUENCE PROBE, the killing rungs are supercritical: rung 6
`(84, 53)` and rung 8 `(1054, 665)` instantiated from the
alternation theorem. -/
private theorem pin_24 : 2 ^ cfNums.getD 6 0 < 3 ^ cfDens.getD 6 0 ∧
    2 ^ cfNums.getD 8 0 < 3 ^ cfDens.getD 8 0 :=
  ⟨(cf_alternation 6 (by norm_num)).1 (by norm_num),
   (cf_alternation 8 (by norm_num)).1 (by norm_num)⟩

/-- DEFINITION PIN, the rung `D` values: `D(19,12) = 7153` exactly;
`2^75 < D(84,53) < 2^76` (the row's "76-bit integer"); `2^1039 <
D(1054,665) < 2^1040` (the row's "1040-bit integer"). -/
private theorem pin_25 : ((3 : ℤ) ^ 12 - 2 ^ 19 = 7153) ∧
    ((2 : ℤ) ^ 75 < 3 ^ 53 - 2 ^ 84 ∧ (3 : ℤ) ^ 53 - 2 ^ 84 < 2 ^ 76) ∧
    ((2 : ℤ) ^ 1039 < 3 ^ 665 - 2 ^ 1054 ∧
      (3 : ℤ) ^ 665 - 2 ^ 1054 < 2 ^ 1040) :=
  ⟨cf_D_rung2, cf_D_bracket_8453, cf_D_bracket_1054⟩

/-- RESTATEMENT PIN, the kill's own enclosure re-proved
("84/53 < L3 < 485/306 is the kill's own enclosure, re-proved by
integer powers"), `Real.logb` display form. -/
private theorem pin_26 : (84 : ℝ) / 53 < Real.logb 2 3 ∧
    Real.logb 2 3 < (485 : ℝ) / 306 :=
  cf_enclosure_logb

/-! ## Rungs 0 and 1 (the admission bar, the L260 schedule objects,
and this claim are one instrument read at successive CF scales) -/

/-- RESTATEMENT PIN, rung 0 (the all-ones word): agreement with
`1^∞` to `R` IS the ADMISSION BAR anchor congruence `2^R ∣ x + 1`,
with floor `x >= 2^R - 1` and tightness at every `R`. -/
private theorem pin_27 {x : ℤ} (hx : 1 ≤ x) {R : ℕ} (h : AgreesTo 3 1 x [true] R) :
    (2 : ℤ) ^ R ∣ x + 1 ∧ (2 : ℤ) ^ R ≤ x + 1 :=
  ⟨rung0_congruence h, rung0_floor hx h⟩

private theorem pin_28 (R : ℕ) : AgreesTo 3 1 ((2 : ℤ) ^ R - 1) [true] R ∧
    (2 : ℤ) ^ R = ((2 : ℤ) ^ R - 1) + 1 :=
  rung0_tight R

/-- RESTATEMENT PIN, rung 1 (the `(110)` word): the floor
`2^{3R} <= x + 5` (the card's `(3, 2)` worked-family display
specialized from Theorem B) and tightness at every `R >= 1`. -/
private theorem pin_29 {x : ℤ} (hx : 1 ≤ x) (R : ℕ)
    (h : RealizesWord 3 1 x ((List.replicate R w110).flatten)) :
    (2 : ℤ) ^ (3 * R) ≤ x + 5 :=
  rung1_floor hx R h

private theorem pin_30 (R : ℕ) (hR : 1 ≤ R) :
    ∃ x : ℤ, 1 ≤ x ∧
      RealizesWord 3 1 x ((List.replicate R w110).flatten) ∧
      (3 ^ wordK w110 - 2 ^ w110.length) * x + wordC 3 w110 =
        2 ^ (w110.length * R) :=
  rung1_tight R hR

/-- NON-VACUITY WITNESS, rung 1's tight member at `R = 2`:
`x = 2^6 - 5 = 59` realizes `(110)^2` and attains
`1 · 59 + 5 = 2^6` -- the floor's hypotheses are jointly
satisfiable with equality. -/
private theorem pin_31 : RealizesWord 3 1 59 ((List.replicate 2 w110).flatten) ∧
    (1 : ℤ) * 59 + 5 = 2 ^ 6 :=
  ⟨by decide, by norm_num⟩

/-! ## Theorem Z: the mechanical word and the kill cells -/

/-- RESTATEMENT PIN, the exponent clock: `eL3 n` IS
"e(n) = max {j : 3^j <= 2^n}" (the bracket `3^{e(n)} <= 2^n <
3^{e(n)+1}` characterizes the max). -/
private theorem pin_32 (n : ℕ) : 3 ^ eL3 n ≤ 2 ^ n ∧ 2 ^ n < 3 ^ (eL3 n + 1) :=
  ⟨Nat.pow_log_le_self 3 (by positivity),
   Nat.lt_pow_succ_log_self (by norm_num) (2 ^ n)⟩

/-- DEFINITION PIN, the clock on small values: `e = 0, 0, 1, 1, 2,
3` at `n = 0..5`, hence `W = 0, 1, 0, 1, 1` -- matching the
`mechW` literal's head `[false, true, false, true, true]`. -/
theorem eL3_small : eL3 0 = 0 ∧ eL3 1 = 0 ∧ eL3 2 = 1 ∧
    eL3 3 = 1 ∧ eL3 4 = 2 ∧ eL3 5 = 3 :=
  ⟨Nat.log_eq_of_pow_le_of_lt_pow (by norm_num) (by norm_num),
   Nat.log_eq_of_pow_le_of_lt_pow (by norm_num) (by norm_num),
   Nat.log_eq_of_pow_le_of_lt_pow (by norm_num) (by norm_num),
   Nat.log_eq_of_pow_le_of_lt_pow (by norm_num) (by norm_num),
   Nat.log_eq_of_pow_le_of_lt_pow (by norm_num) (by norm_num),
   Nat.log_eq_of_pow_le_of_lt_pow (by norm_num) (by norm_num)⟩

theorem mechLetter_small : mechLetter 0 = 0 ∧ mechLetter 1 = 1 ∧
    mechLetter 2 = 0 ∧ mechLetter 3 = 1 ∧ mechLetter 4 = 1 := by
  obtain ⟨h0, h1, h2, h3, h4, h5⟩ := eL3_small
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · show eL3 1 - eL3 0 = 0; omega
  · show eL3 2 - eL3 1 = 1; omega
  · show eL3 3 - eL3 2 = 0; omega
  · show eL3 4 - eL3 3 = 1; omega
  · show eL3 5 - eL3 4 = 1; omega

/-- DEFINITION PIN, the generated literal head matches. -/
private theorem pin_33 : mechW.take 5 = [false, true, false, true, true] := by decide

/-- RESTATEMENT PIN, literal fidelity for the whole window: every
letter of `mechW` is the mechanical word's letter (the
`mechCheck_spec` bracket-invariant route -- the literal is
VERIFIED against the definition, not assumed). -/
private theorem pin_34 (i : ℕ) (hi : i < 4200) :
    (mechW.getD i false = true ↔ mechLetter i = 1) :=
  mechW_letters i hi

/-- DEFINITION PIN, the killing-rung profiles: `(84, 53)` and
`(1054, 665)` letters/ones, as generated. -/
private theorem pin_35 : prof8453.length = 84 ∧ wordK prof8453 = 53 ∧
    prof1054.length = 1054 ∧ wordK prof1054 = 665 := by
  refine ⟨by decide, by decide, by decide, by decide⟩

/-- RESTATEMENT PIN, Theorem Z's four KERNEL-CERTIFIED kill cells
("UNREALIZABLE as the window word of any integral T-orbit whose
window values are <= 2^{b0}"): cells `(84,53)@L600/b0=60`,
`(1054,665)@L2400/b0=60`, `@L4200/b0=180`, `@L4200/b0=1000` --
the four kernel-certified cells of the 14-cell table, covering all
three value scales and both killing rungs (the remaining ten cells
are derived from these by the cell statement's monotonicities;
provenance itemized below). -/
private theorem pin_36 : ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 600, (TInt 3 1)^[i] x ≤ 2 ^ 60) ∧
    (∀ i < 600, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1)) :=
  z_kill_8453_600_60

private theorem pin_37 : ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 2400, (TInt 3 1)^[i] x ≤ 2 ^ 60) ∧
    (∀ i < 2400, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1)) :=
  z_kill_1054_2400_60

private theorem pin_38 : ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 4200, (TInt 3 1)^[i] x ≤ 2 ^ 180) ∧
    (∀ i < 4200, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1)) :=
  z_kill_1054_4200_180

private theorem pin_39 : ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 4200, (TInt 3 1)^[i] x ≤ 2 ^ 1000) ∧
    (∀ i < 4200, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1)) :=
  z_kill_1054_4200_1000

/-- NON-VACUITY WITNESS, the Z-cell parity constraint is per-prefix
satisfiable (the kill is about the VALUE CAP at scale, not a
vacuous word condition): `x = 18` realizes the first five
mechanical letters. -/
private theorem pin_40 : RealizesWord 3 1 18 (mechW.take 5) := by decide

/-! ## Sign asymmetry (the door-thesis datum) -/

/-- RESTATEMENT PIN, the sign-asymmetry S-block: the `(8,5)`
subcritical rung has `D' = 2^8 - 3^5 = 13` and POSITIVE
Christoffel core `842/13` (no positivity obstruction -- "the floor
reads exactly sign(3^k - 2^p)"). -/
private theorem pin_41 : wordC 3 w85 = 842 ∧ wordD 3 w85 = 13 ∧
    xwQ 3 1 w85 = 842 / 13 ∧ 0 < xwQ 3 1 w85 :=
  s_subcritical_85

/-- DEFINITION PIN, the subcritical rung data: `(8,5)` word with
`D' = 2^8 - 3^5 = 13`; the `(19,12)` supercritical rung word. -/
private theorem pin_42 : w85.length = 8 ∧ wordK w85 = 5 ∧
    ((2 : ℤ) ^ 8 - 3 ^ 5 = 13) ∧
    w19.length = 19 ∧ wordK w19 = 12 := by
  refine ⟨by decide, by decide, by norm_num, by decide, by decide⟩

/-- RESTATEMENT PIN, subcritical sustaining is value-DESCENT: the
witness `242 → 233` across one `(8,5)` block ("(3^5/2^8)^R per
block; witness x_0 = 242 -> x_8 = 233"). -/
private theorem pin_43 : RealizesWord 3 1 (242 : ℤ) w85 ∧
    (TInt 3 1)^[8] (242 : ℤ) = 233 ∧ (233 : ℤ) < 242 :=
  s_descent_witness

/-- RESTATEMENT PIN, the supercritical side of the straddle: a
positive sustainer of two `(19,12)` blocks pays the floor
`2^38 <= 7153 x + 4436782` (a `defect_floor` instance at rung 2). -/
private theorem pin_44 {x : ℤ} (hx : 1 ≤ x) (h : AgreesTo 3 1 x w19 38) :
    (2 : ℤ) ^ 38 ≤ 7153 * x + 4436782 :=
  s_straddle_1912 hx h

/-- NON-VACUITY WITNESS, the subcritical contrast: a SMALL positive
integer (`x = 5106`) sustains two `(8,5)` blocks -- the floor
really is one-sided (no exponential entry price on the subcritical
side). -/
private theorem pin_45 : RealizesWord 3 1 (5106 : ℤ) (w85 ++ w85) :=
  s_small_sustainer

/-! ## Theorem Z: per-cell provenance (the 4-kernel/10-derived split)

The four kernel-certified cells each ride their own `decide +kernel`
route (segment certificates + chunked rotation sweeps in
`Cells.lean`); the ten derived cells use NO new kernel decides --
only the cell statement's two monotonicities (value bound: a kill
under `2^{b1}` entails the kill under `2^{b0} ≤ 2^{b1}`; length: a
kill at `L` entails the kill at `L' ≥ L` by prefix restriction of
the closed-form word). Each pin lands the cell's NAMED part on its
proof, naming the provenance. -/

-- kernel-certified (decide +kernel through the 4200-letter literal)
private theorem pin_46 : zKill8453L600B60 := z_kill_8453_600_60
private theorem pin_47 : zKill1054L2400B60 := z_kill_1054_2400_60
private theorem pin_48 : zKill1054L4200B180 := z_kill_1054_4200_180
private theorem pin_49 : zKill1054L4200B1000 := z_kill_1054_4200_1000

-- derived: value-bound monotonicity from the (4200, 180) kernel cell
private theorem pin_50 : zKill1054L4200B60 := z_kill_1054_4200_60

-- derived: length monotonicity from the (2400, 60) kernel cell
private theorem pin_51 : zKill1054L12000B60 := z_kill_1054_12000_60
private theorem pin_52 : zKill1054L18000B60 := z_kill_1054_18000_60
private theorem pin_53 : zKill1054L26000B60 := z_kill_1054_26000_60

-- derived: length monotonicity from the (4200, 180) kernel cell
private theorem pin_54 : zKill1054L12000B180 := z_kill_1054_12000_180
private theorem pin_55 : zKill1054L18000B180 := z_kill_1054_18000_180
private theorem pin_56 : zKill1054L26000B180 := z_kill_1054_26000_180

-- derived: length monotonicity from the (4200, 1000) kernel cell
private theorem pin_57 : zKill1054L12000B1000 := z_kill_1054_12000_1000
private theorem pin_58 : zKill1054L18000B1000 := z_kill_1054_18000_1000
private theorem pin_59 : zKill1054L26000B1000 := z_kill_1054_26000_1000

/-! ## The packaged claim -/

/-- CONSEQUENCE PROBE, the packaged `claim` really delivers its
faces: the two leading projections land on their NAMED statement
parts and match the component pins above. -/
private theorem pin_60 : coreFormula := claim.1
private theorem pin_61 : supercriticalCoreNeg := claim.2.1

private theorem pin_62 : ∀ w : List Bool, w ≠ [] →
    xwQ 3 1 w =
      -((wordC 3 w : ℚ) / ((3 ^ wordK w - 2 ^ w.length : ℤ) : ℚ)) ∧
    ((xwQ 3 1 w).den : ℤ) ∣ 3 ^ wordK w - 2 ^ w.length ∧
    Odd ((xwQ 3 1 w).den : ℤ) :=
  claim.1

/-! ## What this file does NOT pin (recorded loud)

1. The all-scale Theorem-Z statement (every slope-1/L3 mechanical
   word, every scale) is the named open leg G2'-Z, fenced on the
   card; the 14-cell table above is the entire formal content, and
   cells beyond the certified ladder (b0 > 23683 rung availability)
   are not claimed.
2. QC's poly(N)/quasi-cycle CONSEQUENCE (values <= x_{s*} poly(N))
   consumes L63(ii)'s analytic eta~ pricing and is a prose
   scope-out; both exact caps are pinned above.
3. Faces F1/F2/F3, the Z defect-supply telescoping counts, and the
   sign-asymmetry consequence prose (the H2 pinch approaches 1/L3
   from below) are interpretive prose, not theorems.
4. The full CF property ("these are THE convergents of log2 3") is
   not claimed -- the certified content is recurrence + alternation
   + enclosure + the rung D values, matching the card's own machine
   fence (capped at 10 terms). -/

end Collatz.L261
