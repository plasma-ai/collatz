/-
Collatz/Wall/L260_ScheduleRigidity/Fidelity.lean --
statement-fidelity suite for claim L260 (schedule rigidity):
restatement pins, definition pins, consequence probes, and
non-vacuity witnesses against the card's prose, with the
packaged-claim probes reading the NAMED statement parts
(`Collatz.L260.statement`'s conjuncts).

Claim pinned here: L260 -- SCHEDULE RIGIDITY: the
periodic-schedule realizer (T1), the supercritical SIGN theorem
(T2, q-uniform per T4), the defect floor (T3), and the sigma
strengthening (S1-S3); censuses fenced at p <= 12 / p <= 8.
Wiki claim: wiki/theory/wall/wallb/d1/L260_schedule_rigidity.

Method, per pin: each pin restates the PROSE statement in Lean and
proves it FROM the named theorem (a bare `example := <name>`
certifies agreement up to definitional unfolding).  Definition pins
evaluate the word/realizer machinery
on the prose's own worked core ((1,1,0) <-> -5, the 3n-1 cycles,
the tight family 2^l - 5); consequence probes derive concrete
instances the prose implies; non-vacuity witnesses show hypotheses
jointly satisfiable.  The card's four disclosed delivery nuances
(packaged floor = unreduced primary form;
rigidity packaged at s = 0 with the eventual form an instance;
2-adic uniqueness in residue-tower form; q-uniform strengthening)
are pinned as stated, not "repaired". -/
import Collatz.Wall.L260_ScheduleRigidity.Proof

/-! # Fidelity: L260, schedule rigidity

Statement-fidelity pins for claim L260 (wiki claim
wiki/theory/wall/wallb/d1/L260_schedule_rigidity). -/

namespace Collatz.L260

/-! ## The map (page Setting): T-normalization, c-signed q-analog

Prose: "T(x) = (3x+1)/2 odd, x/2 even; q-analog T_q uses (qx+1)/2
on odd x"; the c-signed composite carries `c` in place of `+1`. -/

/-- RESTATEMENT PIN, the odd step in cleared integer form
(division-free discipline): `2 T(x) = qx + c` at odd `x`. -/
private theorem pin_1 {q c x : ℤ} (hq : Odd q) (hc : Odd c) (hx : Odd x) :
    2 * TInt q c x = q * x + c :=
  TInt_of_odd hq hc hx

/-- RESTATEMENT PIN, the even step: `2 T(x) = x`. -/
private theorem pin_2 {q c x : ℤ} (hx : ¬ Odd x) : 2 * TInt q c x = x :=
  TInt_of_even hx

/-- RESTATEMENT PIN, map fidelity: `T_{3,1}` on ℕ IS the frozen
core's `collatzT` (the row's T-normalization names the charter
shortcut map -- no shortcut-map substitution). -/
private theorem pin_3 (n : ℕ) : TInt 3 1 (n : ℤ) = (collatzT n : ℤ) :=
  TInt_three_one_eq_collatzT n

/-- DEFINITION PIN, the map on concrete values: the T-orbit
`3 → 5 → 8 → 4` and the negative side `-5 → -7 → -10 → -5` (the
negated 3n-1 cycle {5, 7, 10}, prose worked core). -/
private theorem pin_4 : TInt 3 1 3 = 5 ∧ TInt 3 1 5 = 8 ∧ TInt 3 1 8 = 4 ∧
    TInt 3 1 (-5) = -7 ∧ TInt 3 1 (-7) = -10 ∧ TInt 3 1 (-10) = -5 := by
  refine ⟨by decide, by decide, by decide, by decide, by decide, by decide⟩

/-! ## Parity words (page Setting): "parity word w_0 w_1 ...
records parity BEFORE each step" -/

/-- RESTATEMENT PIN, the word semantics: `x` realizes `u` iff
letter `i` is the parity of the orbit value before step `i`
(`true` = odd). -/
private theorem pin_5 (q c : ℤ) (u : List Bool) (x : ℤ) :
    RealizesWord q c x u ↔
      ∀ i < u.length, (Odd ((TInt q c)^[i] x) ↔ u.getD i false = true) :=
  realizesWord_iff_forall q c u x

/-- RESTATEMENT PIN, "agrees with w^∞ to length l": position `i`
reads the periodic extension `w.getD (i % p)`. -/
private theorem pin_6 (q c x : ℤ) (w : List Bool) (n : ℕ) :
    AgreesTo q c x w n ↔
      ∀ i < n,
        (Odd ((TInt q c)^[i] x) ↔ w.getD (i % w.length) false = true) :=
  Iff.rfl

/-- DEFINITION PIN, word data at the canonical G2' word `(1,1,0)`:
period 3, ones count 2, affine constant `c_w = 5`, denominator
`D = 2^3 - 3^2 = -1`. -/
private theorem pin_7 : w110 = [true, true, false] ∧ w110.length = 3 ∧
    wordK w110 = 2 ∧ wordC 3 w110 = 5 ∧ wordD 3 w110 = -1 := by
  refine ⟨by decide, by decide, by decide, by decide, by decide⟩

/-- DEFINITION PIN, the prose's closed form for `c_w` at `(1,1,0)`:
`c_w = 3^{k_0} 2^0 + 3^{k_1} 2^1 = 3 + 2 = 5` (`k_i` = ones
strictly after position `i`). -/
private theorem pin_8 : (3 : ℤ) ^ 1 * 2 ^ 0 + 3 ^ 0 * 2 ^ 1 = wordC 3 w110 := by
  decide

/-! ## T1: the affine composite and the realizer -/

/-- RESTATEMENT PIN, T1's composite ("A period-p word w with k ones
has affine composite A_w(x) = (3^k x + c_w)/2^p", cleared integer
form at the c-signed q-analog): `2^p x_p = q^k x + c c_w`. -/
private theorem pin_9 {q c : ℤ} (hq : Odd q) (hc : Odd c) (u : List Bool) (x : ℤ)
    (h : RealizesWord q c x u) :
    2 ^ u.length * (TInt q c)^[u.length] x =
      q ^ wordK u * x + c * wordC q u :=
  composite_identity hq hc u x h

/-- RESTATEMENT PIN, the prose's displayed `c_w` sum formula:
`c_w = sum_{i : w_i = 1} q^{k_i} 2^i` with `k_i = #{j > i : w_j = 1}`. -/
private theorem pin_10 (q : ℤ) (w : List Bool) :
    wordC q w = ∑ i ∈ Finset.range w.length,
      (if w.getD i false = true then
        q ^ ((w.drop (i + 1)).count true) * 2 ^ i else 0) :=
  wordC_eq_sum q w

/-- DEFINITION PIN, the composite at the worked window: following
`(1,1,0)` from `x = 3` gives `2^3 · 4 = 3^2 · 3 + 5`. -/
private theorem pin_11 : 2 ^ 3 * (TInt 3 1)^[3] 3 = 3 ^ 2 * 3 + 1 * wordC 3 w110 := by
  decide

/-- RESTATEMENT PIN, T1's bijection leg, uniqueness half
("length-l words <-> residues mod 2^l"): two realizers of the same
length-`l` word are congruent mod `2^l`.  Machine-capped at
`l <= 14` on the page; PROVED for all `l` here (disclosed
strengthening). -/
private theorem pin_12 {q c : ℤ} (hq : Odd q) (hc : Odd c) (u : List Bool) (x y : ℤ)
    (hx : RealizesWord q c x u) (hy : RealizesWord q c y u) :
    (2 : ℤ) ^ u.length ∣ x - y :=
  two_pow_dvd_sub_of_realizes hq hc u x y hx hy

/-- RESTATEMENT PIN, bijection leg, existence half: every finite
word has an integer realizer, and the realizer set is a full
residue class mod `2^l`. -/
private theorem pin_13 {q c : ℤ} (hq : Odd q) (hc : Odd c) (u : List Bool) :
    (∃ x : ℤ, RealizesWord q c x u) ∧
      ∀ (x t : ℤ), RealizesWord q c x u →
        RealizesWord q c (x + 2 ^ u.length * t) u :=
  ⟨exists_realizer hq hc u, fun x t h => realizes_add_two_pow hq hc u x t h⟩

/-- RESTATEMENT PIN, the residue-tower determination ("the realizer
set of w^∞ is a nested intersection of single residue classes mod
2^l"): agreement to `n` letters pins `2^n ∣ D x - c c_w`.  A
ℤ_2-packaged limit point is deliberately NOT constructed (the
card's delivery nuance (iii): the tower IS the content). -/
private theorem pin_14 {q c : ℤ} (hq : Odd q) (hc : Odd c) (n : ℕ) (w : List Bool)
    (hw : w ≠ []) (x : ℤ) (h : RealizesWord q c x (infPrefix w n)) :
    (2 : ℤ) ^ n ∣ wordD q w * x - c * wordC q w :=
  companion_congruence hq hc n w hw x h

/-- RESTATEMENT PIN, T1 RIGIDITY, eventual form as in the prose
("a positive-integer T-orbit whose word is eventually periodic is
eventually a CYCLE -- if the word from step s on equals w^∞, then
... A_w-fixedness returns the orbit to x_s after p steps"): the
packaged s = 0 statement instantiated at `x_s = T^s x` (the card's
delivery nuance (ii)). -/
private theorem pin_15 {q c x : ℤ} (hq : Odd q) (hc : Odd c) {w : List Bool} (s : ℕ)
    (h : RealizesInf q c ((TInt q c)^[s] x) w) :
    (TInt q c)^[w.length] ((TInt q c)^[s] x) = (TInt q c)^[s] x :=
  periodic_word_cycle hq hc h

/-- RESTATEMENT PIN, the margin identity on full realizers ("the
lane's margin identity 2^E - q^r v_0 = c rho is this realizer
statement's INTO-1 special case"): `D x = c c_w`. -/
private theorem pin_16 {q c x : ℤ} (hq : Odd q) (hc : Odd c) {w : List Bool}
    (h : RealizesInf q c x w) : wordD q w * x = c * wordC q w :=
  periodic_realizer_identity hq hc h

/-- RESTATEMENT PIN, T1's rational fixed point: `x_w := c c_w / D`
is a fixed point of `A^c_w` and the unique one. -/
private theorem pin_17 {q c : ℤ} (hq : Odd q) {w : List Bool} (hw : w ≠ []) :
    affineA q c w (xwQ q c w) = xwQ q c w ∧
      ∀ t : ℚ, affineA q c w t = t → t = xwQ q c w :=
  ⟨xwQ_fixed hq hw, fun _ ht => xwQ_unique hq hw ht⟩

/-- DEFINITION PIN, the worked core: `(1,1,0)^∞ ↔ x_w = 5/(8-9) =
-5` (the card's "Worked core" display). -/
theorem xwQ_w110 : xwQ 3 1 w110 = -5 := by
  unfold xwQ
  rw [show wordC 3 w110 = 5 by decide, show wordD 3 w110 = -1 by decide]
  norm_num

/-! ## T2/S3: the supercritical sign theorem -/

/-- RESTATEMENT PIN, the supercriticality threshold ("equality
3^k = 2^p is impossible", so the threshold is never attained;
for all odd `q` here): `2^p ≠ q^k` for odd `q`, `p >= 1`. -/
private theorem pin_18 {q : ℤ} (hq : Odd q) {p : ℕ} (hp : 1 ≤ p) (k : ℕ) :
    (2 : ℤ) ^ p ≠ q ^ k :=
  two_pow_ne_q_pow hq hp k

/-- RESTATEMENT PIN, T2 (the SIGN THEOREM) at the row's committed
domain `q = 3`: "NO positive integer realizes ANY supercritical
periodic schedule, even eventually" -- supercritical = the integer
comparison `3^k > 2^p`, "even eventually" = the ∀ s form. -/
private theorem pin_19 {x : ℤ} (hx : 1 ≤ x) {w : List Bool} (hw : w ≠ [])
    (hsup : (2 : ℤ) ^ w.length < 3 ^ wordK w) (s : ℕ) :
    ¬ RealizesInf 3 1 ((TInt 3 1)^[s] x) w :=
  t2_supercritical_sign ⟨1, by norm_num⟩ (by norm_num) hx hw hsup s

/-- RESTATEMENT PIN, T4 ("the sign theorem is q-uniform"): the same
kill at every odd `q >= 3` (disclosed strengthening over the row's
q = 3 committed domain; the card's delivery nuance (iv)). -/
private theorem pin_20 {q : ℤ} (hq : Odd q) (hq3 : 3 ≤ q) {x : ℤ} (hx : 1 ≤ x)
    {w : List Bool} (hw : w ≠ [])
    (hsup : 2 ^ w.length < q ^ wordK w) (s : ℕ) :
    ¬ RealizesInf q 1 ((TInt q 1)^[s] x) w :=
  t2_supercritical_sign hq hq3 hx hw hsup s

/-- RESTATEMENT PIN, T2-sigma S3 ("READ AS KILL + INHABITATION,
never per-schedule existence"): positive integer periodic cores at
`c = +1` live only on SUBcritical schedules, at `c = -1` only on
SUPERcritical schedules. -/
private theorem pin_21 {q c x : ℤ} (hq : Odd q) (hq1 : 1 ≤ q) (hc : c = 1 ∨ c = -1)
    (hx : 1 ≤ x) {w : List Bool} (hw : w ≠ [])
    (h : RealizesInf q c x w) :
    (c = 1 → q ^ wordK w < 2 ^ w.length) ∧
      (c = -1 → 2 ^ w.length < q ^ wordK w) :=
  s3_kill hq hq1 hc hx hw h

/-- RESTATEMENT PIN, S1 (the sigma involution): `x_w(-c) = -x_w(c)`. -/
private theorem pin_22 (q c : ℤ) (w : List Bool) : xwQ q (-c) w = - xwQ q c w :=
  s1_involution q c w

/-- RESTATEMENT PIN, S2 ("sign(x_w(c)) = c sign(2^p - 3^k) for
k >= 1"), delivered as the four-face trichotomy (this suite's
rendering of the sign equation). -/
private theorem pin_23 {q : ℤ} (hq1 : 1 ≤ q) {w : List Bool} (hk : 1 ≤ wordK w) :
    (2 ^ w.length < q ^ wordK w →
      xwQ q 1 w < 0 ∧ 0 < xwQ q (-1) w) ∧
    (q ^ wordK w < 2 ^ w.length →
      0 < xwQ q 1 w ∧ xwQ q (-1) w < 0) :=
  ⟨fun hsup => ⟨xwQ_neg_of_supercritical hq1 hsup,
      xwQ_pos_of_supercritical_neg hq1 hsup⟩,
   fun hsub => ⟨xwQ_pos_of_subcritical hq1 hk hsub,
      xwQ_neg_of_subcritical_neg hq1 hk hsub⟩⟩

/-- CONSEQUENCE PROBE, T2 at the canonical word: no positive
integer realizes `(1,1,0)^∞` AT ALL (`s = 0` instance; the wall's
"density 2/3 > 1/L3" word, certificate `3^2 > 2^3`). -/
private theorem pin_24 (x : ℤ) (hx : 1 ≤ x) : ¬ RealizesInf 3 1 x w110 := by
  have h := t2_supercritical_sign (q := 3) ⟨1, by norm_num⟩
    (by norm_num) hx (show w110 ≠ [] by decide) (by decide) 0
  rwa [Function.iterate_zero_apply] at h

/-- NON-VACUITY WITNESS, T2's hypotheses (jointly satisfiable at
the canonical word): `q = 3` odd and `>= 3`, `w110` nonempty and
supercritical (`2^3 < 3^2`). -/
private theorem pin_25 : Odd (3 : ℤ) ∧ (3 : ℤ) ≤ 3 ∧ w110 ≠ [] ∧
    (2 : ℤ) ^ w110.length < 3 ^ wordK w110 :=
  ⟨⟨1, by norm_num⟩, le_refl 3, by decide, by decide⟩

/-! ## The censuses (fenced at p <= 12 / p <= 8, exactly as on the
page -- the fence is IN the statements via `wordsUpTo`) -/

/-- RESTATEMENT PIN, the census fence is explicit and complete:
`wordsUpTo P` is exactly the nonempty words of length `<= P` (no
fence laundering; "positive integer realizers = {1, 2}" is a
census datum about p <= 12 words, NOT a no-nontrivial-cycles
claim). -/
private theorem pin_26 {P : ℕ} {w : List Bool} :
    w ∈ wordsUpTo P ↔ (1 ≤ w.length ∧ w.length ≤ P) :=
  mem_wordsUpTo

/-- RESTATEMENT PIN, the q = 3 negative census, SOUND half ("the
negative integer realizers are PRECISELY the full member sets of
the three known 3n-1 cycles ... each supercritical"). -/
private theorem pin_27 : ∀ w ∈ wordsUpTo 12, wordC 3 w % wordD 3 w = 0 →
    wordC 3 w / wordD 3 w < 0 →
      wordC 3 w / wordD 3 w ∈ negValues ∧
        2 ^ w.length < 3 ^ wordK w :=
  census_neg_q3

/-- RESTATEMENT PIN, the q = 3 positive census: positive integer
realizers are exactly `{1, 2}` on subcritical words (p <= 12). -/
private theorem pin_28 : ∀ w ∈ wordsUpTo 12, wordC 3 w % wordD 3 w = 0 →
    0 < wordC 3 w / wordD 3 w →
      wordC 3 w / wordD 3 w ∈ ([1, 2] : List ℤ) ∧
        3 ^ wordK w < 2 ^ w.length :=
  census_pos_q3

/-- DEFINITION PIN, the census value set: the 15 negatives = the
member sets of the three 3n-1 cycles with odd minima 1, 5, 17
(1 + 3 + 11 members, evens included -- prose "{1} / {5, 7, 10} /
the 11-step 17-cycle"). -/
private theorem pin_29 : negValues = [-1, -5, -7, -10, -17, -25, -34, -37, -41,
    -55, -61, -68, -82, -91, -136] := by
  decide

/-- CONSEQUENCE PROBE, census ATTAINMENT ("each cycle member
realizing its own word rotation"): `-5` fully realizes
`(1,1,0)^∞`, and `1` fully realizes `(1,0)^∞` (the trivial cycle,
S4's c = +1 side). -/
private theorem pin_30 : RealizesInf 3 1 (-5) w110 ∧
    RealizesInf 3 1 1 [true, false] :=
  ⟨negTable_realizesInf (-5, w110) (by decide),
   posTable_realizesInf (1, [true, false]) (by decide)⟩

/-- CONSEQUENCE PROBE, S3's inhabitation faces on the witnesses:
the trivial-cycle word `(1,0)` is forced SUBcritical by its
positive realizer `1`. -/
private theorem pin_31 : (3 : ℤ) ^ wordK [true, false] <
    2 ^ ([true, false] : List Bool).length :=
  (s3_kill ⟨1, by norm_num⟩ (by norm_num) (Or.inl rfl) (by norm_num)
    (by decide) (posTable_realizesInf (1, [true, false]) (by decide))).1
    rfl

/-- RESTATEMENT PIN, T4 censuses at q = 5 and q = 9 (fenced
p <= 8): negative realizers `{-1, -2}` (5n-1 cycle) and
`{-1, -2, -4}` (9n-1 cycle), all supercritical. -/
private theorem pin_32 : (∀ w ∈ wordsUpTo 8, wordC 5 w % wordD 5 w = 0 →
    wordC 5 w / wordD 5 w < 0 →
      wordC 5 w / wordD 5 w ∈ ([-1, -2] : List ℤ) ∧
        2 ^ w.length < 5 ^ wordK w) ∧
    (∀ w ∈ wordsUpTo 8, wordC 9 w % wordD 9 w = 0 →
      wordC 9 w / wordD 9 w < 0 →
        wordC 9 w / wordD 9 w ∈ ([-1, -2, -4] : List ℤ) ∧
          2 ^ w.length < 9 ^ wordK w) :=
  ⟨census_q5.1, census_q9.1⟩

/-- CONSEQUENCE PROBE, T4 census ATTAINMENT (the prose's "realizers
{-1, -2}" / "{-1, -2, -4}" read as set EQUALITIES): each tabled
value fully realizes its own word rotation -- `-1` realizes
`(1,0)^∞` at q = 5 and `(1,0,0)^∞` at q = 9. -/
private theorem pin_33 : RealizesInf 5 1 (-1) [true, false] ∧
    RealizesInf 9 1 (-1) [true, false, false] :=
  ⟨q5Table_realizesInf ((-1 : ℤ), [true, false]) (by decide),
   q9Table_realizesInf ((-1 : ℤ), [true, false, false]) (by decide)⟩

/-- DEFINITION PIN, S5's cells: the three cycles at `(k, p) =
(1,1), (2,3), (7,11)` with realizer denominators `-1, -1, -139`,
and the 17-cycle rho factor `139 = 3^7 - 2^11` (the L157
minus-witness-cell tie, constructively exhibited). -/
private theorem pin_34 : wordD 3 [true] = -1 ∧ wordD 3 w110 = -1 ∧
    wordD 3 w17 = -139 ∧ (3 : ℤ) ^ 7 - 2 ^ 11 = 139 ∧
    w17.length = 11 ∧ wordK w17 = 7 := by
  refine ⟨by decide, by decide, by decide, by norm_num, by decide,
    by decide⟩

/-- DEFINITION PIN, the negated 3n-1 cycles really cycle: one
period returns each witness (`-1` in 1 step, `-5` in 3, `-17` in
11). -/
private theorem pin_35 : (TInt 3 1)^[1] (-1) = -1 ∧ (TInt 3 1)^[3] (-5) = -5 ∧
    (TInt 3 1)^[11] (-17) = -17 := by
  refine ⟨by decide, by decide, by decide⟩

/-! ## T3: the defect floor and the tight family -/

/-- RESTATEMENT PIN, T3 in the packaged (unreduced primary) form:
agreement to `l` with a supercritical profile costs
`2^l <= (q^k - 2^p) x + c_w` (the card's delivery nuance (i)). -/
private theorem pin_36 {q x : ℤ} (hq : Odd q) (hq1 : 1 ≤ q) {w : List Bool}
    (hw : w ≠ []) (hsup : 2 ^ w.length < q ^ wordK w) (hx : 1 ≤ x)
    {l : ℕ} (h : AgreesTo q 1 x w l) :
    (2 : ℤ) ^ l ≤ (q ^ wordK w - 2 ^ w.length) * x + wordC q w :=
  defect_floor hq hq1 hw hsup hx h

/-- RESTATEMENT PIN, T3's prose display in lowest terms ("x ≡ x_w
mod 2^l ..., i.e. 2^l | d x + a with d x + a > 0, hence
2^l <= d x + a"), instantiated at the canonical profile where
`(d, a) = (1, 5)` in lowest terms (g = 1). -/
private theorem pin_37 {x : ℤ} (hx : 1 ≤ x) {l : ℕ} (h : AgreesTo 3 1 x w110 l) :
    (2 : ℤ) ^ l ∣ 1 * x + 5 ∧ (2 : ℤ) ^ l ≤ 1 * x + 5 :=
  defect_floor_reduced (g := 1) ⟨1, by norm_num⟩ (by norm_num)
    (by decide) (by decide) hx h ⟨0, by norm_num⟩ (by norm_num)
    (by decide) (by decide)

/-- NON-VACUITY WITNESS for the lowest-terms hypotheses at a
NONTRIVIAL common factor: the all-ones word of length 2 has
`D = 3^2 - 2^2 = 5 = c_w`, so `g = 5` reduces the floor to
`2^l | x + 1` -- the odd-g hypothesis set is genuinely inhabited
beyond g = 1. -/
private theorem pin_38 {x : ℤ} (hx : 1 ≤ x) {l : ℕ}
    (h : AgreesTo 3 1 x [true, true] l) :
    (2 : ℤ) ^ l ∣ 1 * x + 1 ∧ (2 : ℤ) ^ l ≤ 1 * x + 1 :=
  defect_floor_reduced (g := 5) ⟨1, by norm_num⟩ (by norm_num)
    (by decide) (by decide) hx h ⟨2, by norm_num⟩ (by norm_num)
    (by decide) (by decide)

/-- RESTATEMENT PIN, T3 TIGHT ("x = 2^l - 5 agrees with (1,1,0)^∞
to EXACTLY l and attains 1 · x + 5 = 2^l with equality"), for ALL
`l >= 3` -- strictly stronger than the page's machine caps
`l ∈ [3,60] ∪ {180}`, which become instances (the card's delivery
nuance (iv)). -/
private theorem pin_39 {l : ℕ} (hl : 3 ≤ l) :
    1 ≤ (2 : ℤ) ^ l - 5 ∧
      AgreesTo 3 1 (2 ^ l - 5) w110 l ∧
      ¬ AgreesTo 3 1 (2 ^ l - 5) w110 (l + 1) ∧
      1 * ((2 : ℤ) ^ l - 5) + 5 = 2 ^ l :=
  tight_family hl

/-- DEFINITION PIN, the tight witness at `l = 5` (`x = 27`): the
first five letters of its orbit word are `(1,1,0)(1,1)` --
kernel-checked against the raw orbit `27 → 41 → 62 → 31 → 47`. -/
private theorem pin_40 : RealizesWord 3 1 27 (infPrefix w110 5) ∧
    (TInt 3 1)^[1] 27 = 41 ∧ (TInt 3 1)^[2] 27 = 62 ∧
    (TInt 3 1)^[3] 27 = 31 ∧ (TInt 3 1)^[4] 27 = 47 := by
  refine ⟨by decide, by decide, by decide, by decide, by decide⟩

/-- RESTATEMENT PIN, the phase-uniform form ("the three rotations
of (1,1,0) have realizers {-5, -7, -10} ..., so agreement with ANY
phase obeys 2^l <= x + 10"). -/
private theorem pin_41 {x : ℤ} (hx : 1 ≤ x) {l : ℕ}
    (h : AgreesTo 3 1 x w110 l ∨ AgreesTo 3 1 x [true, false, true] l ∨
      AgreesTo 3 1 x [false, true, true] l) :
    (2 : ℤ) ^ l ≤ x + 10 :=
  phase_uniform_110 hx h

/-- CONSEQUENCE PROBE, the floor at `l = 10`: any positive integer
agreeing with `(1,1,0)^∞` to 10 letters is at least
`2^10 - 5 = 1019` -- the exponential entry price, concretely. -/
private theorem pin_42 {x : ℤ} (hx : 1 ≤ x) (h : AgreesTo 3 1 x w110 10) :
    1019 ≤ x := by
  have hfl := defect_floor (q := 3) ⟨1, by norm_num⟩ (by norm_num)
    (show w110 ≠ [] by decide) (by decide) hx h
  rw [show wordK w110 = 2 by decide, show w110.length = 3 by decide,
    show wordC 3 w110 = 5 by decide] at hfl
  norm_num at hfl
  omega

/-! ## T3 per-window legs (the chained corollary's two exact legs
plus the abstract pigeonhole; the maximal-block/segment
decomposition composes PROSE-SIDE per the card's consumer
note -- deliberately not defined in Lean) -/

/-- RESTATEMENT PIN, the growth ledger's per-step form: odd steps
are EXACT on the (x+1)-clock, `2(Tx + 1) = 3(x + 1)`. -/
private theorem pin_43 {x : ℤ} (hx : Odd x) : 2 * (TInt 3 1 x + 1) = 3 * (x + 1) :=
  odd_step_exact hx

/-- RESTATEMENT PIN, the exact growth ledger:
`2^o (x_j + 1) <= 3^o (x_0 + 1)` with `o` the odd steps. -/
private theorem pin_44 {x : ℤ} (hx : 1 ≤ x) (j : ℕ) :
    2 ^ oddCount 3 1 x j * ((TInt 3 1)^[j] x + 1) ≤
      3 ^ oddCount 3 1 x j * (x + 1) :=
  growth_ledger hx j

/-- DEFINITION PIN, the ledger on a concrete all-odd window
(`x = 3`, two odd steps to 8): equality, `2^2 · 9 = 3^2 · 4`. -/
private theorem pin_45 : oddCount 3 1 3 2 = 2 ∧
    (2 : ℤ) ^ 2 * ((TInt 3 1)^[2] 3 + 1) = 3 ^ 2 * (3 + 1) := by
  refine ⟨by decide, by decide⟩

/-- RESTATEMENT PIN, the floor and the ledger chained (the block
cap, log-free integer-power form): an agreement block of length `l`
starting at step `b` obeys
`2^{l+o} <= ((3^k - 2^p) + c_w) · 3^o (x_0 + 1)`. -/
private theorem pin_46 {w : List Bool} (hw : w ≠ [])
    (hsup : (2 : ℤ) ^ w.length < 3 ^ wordK w) {x : ℤ} (hx : 1 ≤ x)
    (b l : ℕ) (h : AgreesTo 3 1 ((TInt 3 1)^[b] x) w l) :
    (2 : ℤ) ^ (l + oddCount 3 1 x b) ≤
      ((3 ^ wordK w - 2 ^ w.length) + wordC 3 w) *
        (3 ^ oddCount 3 1 x b * (x + 1)) :=
  block_cap hw hsup hx b l h

/-- RESTATEMENT PIN, the abstract defect pigeonhole (the SEGMENT
reading): if every `(B+1)`-window in `[0, N)` contains a
defect, the count is at least `⌊N/(B+1)⌋ >= N/(B+1) - 1`. -/
private theorem pin_47 {f : ℕ → Bool} {N B : ℕ}
    (hgap : ∀ i, i + B < N → ∃ j, i ≤ j ∧ j ≤ i + B ∧ f j = true) :
    N / (B + 1) ≤ ((Finset.range N).filter (fun i => f i = true)).card :=
  defect_pigeonhole hgap


/-! ## The packaged claim -/

/-- CONSEQUENCE PROBE, the packaged `claim` really delivers its
faces: each projection lands on its NAMED statement part; the two
leading parts are then re-read against the component pins above. -/
private theorem pin_48 : compositeIdentity := claim.1
private theorem pin_49 : fixedPointUnique := claim.2.1

private theorem pin_50 : ∀ (q c : ℤ), Odd q → Odd c → ∀ (u : List Bool) (x : ℤ),
    RealizesWord q c x u →
      2 ^ u.length * (TInt q c)^[u.length] x =
        q ^ wordK u * x + c * wordC q u :=
  claim.1

private theorem pin_51 : ∀ (q c : ℤ), Odd q → ∀ w : List Bool, w ≠ [] →
    affineA q c w (xwQ q c w) = xwQ q c w ∧
      ∀ t : ℚ, affineA q c w t = t → t = xwQ q c w :=
  claim.2.1

/-! ## What this file does NOT pin (recorded loud)

1. The G2' kill, adaptive profiles, and the entropy class are page
   honesty clauses, deliberately NOT theorems (the row itself:
   "T3 does NOT close G2'"); nothing here upgrades them.
2. The maximal-block/segment decomposition of a specific orbit
   window (defect-count corollary bookkeeping) composes prose-side
   (the card's consumer note); the two exact legs + pigeonhole are
   the formal content and are pinned above.
3. The c = -1 census is formalized on the equivalent
   c = +1-at-negative-integers side (the page's own derivation
   route); no separate 3n-1 map decl exists, and the negative-value
   pins above are stated accordingly.
4. The N = 3000 window exhibit from `2^60 - 5` is machine color on
   the page, deliberately not pinned in Lean. -/

end Collatz.L260
