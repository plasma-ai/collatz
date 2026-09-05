/-
Collatz/Wall/L261_CfLadderFloors/Proof.lean -- the proof of claim
L261 (the CF ladder): the sign-law composition and the packaged
`claim` over this folder's leaves (`Ladder.lean` for the B/A/QC/CF
theorems and the sign-asymmetry data, `MechWord.lean` for the word
certificates, `Cells.lean` for the kill cells). The module
docstring below maps the claim's parts to their proof routes.
-/
import Collatz.Wall.L261_CfLadderFloors.Statement
import Collatz.Wall.L261_CfLadderFloors.Cells

/-!
# L261: the CF ladder

Formalizes claim L261 (card: `collatz/theory/wall/wallb/d1/L261_cf_ladder/`;
ledger row: `collatz/lemmas.md`). Imports the schedule-rigidity
vocabulary from
`Collatz.L260` (words, `RealizesWord`/`AgreesTo`, the composite
identity, `companion_congruence`, `defect_floor`, the `xwQ` core);
the OL2 product identity is proved in-namespace
(`L261.ol2_product_identity` in `Ladder.lean`).

* Theorem B (SUPERCRITICAL POSITIVITY FLOOR, every profile at once):
  - (i) sign law by formula: `xwQ_display` (core `= -c_w / D` at
    `D = 3^k - 2^p`), `xwQ_den_dvd` + `xwQ_den_odd` (odd reduced
    denominator dividing `D`); negativity/positivity themselves are
    L260's `xwQ_neg_of_supercritical` / `xwQ_pos_of_subcritical` /
    `xwQ_pos_of_supercritical_neg` (cited, not re-proved).
  - (ii) the floor at `w0^R`: `uniform_floor_repeat`
    (`D x + c_w ≥ 2^(pR)` with SINGLE-period constants; the
    any-prefix-length engine is L260's `defect_floor`); word bridge
    `realizes_replicate_iff` / `infPrefix_mul_period`.
  - tightness: `agree_class_of_congruence` (the converse class
    characterization completing `companion_congruence`) and
    `uniform_floor_tight_iff` (equality attained iff
    `(2^(pR) - c_w)/D` is a POSITIVE integer; the
    positive-integrality form -- divisibility alone is not enough).
* Theorem A (CHAINED DEFECT FLOOR): `chained_defect_floor` (abstract
  rotation-uniform constant `C`), `chained_defect_floor_cmax` (the
  row's `c_max` display via `cMax`), `chained_defect_floor_values`
  (the row's "window values ≤ X suffices" form).  The proof peels at
  the first defect and never uses run maximality/completeness --
  boundary-truncated runs obey the same prefix bound, as the row
  notes.
* Lemma QC: `qc_value_cap` (`x_{s+N} 123^O ≤ x_s 124^O` on windows
  with odd points ≥ 41 at-or-below critical density) and the
  independent anchored density-floor replay `qc_anchored_floor`
  (`2^N 123^O ≤ x_s 372^O`), both exact over ℕ from
  `ol2_product_identity`.  The poly(N)/quasi-cycle consequence
  consumes L63(ii) (Tier 1, analytic) and is NOT formalized.
* CF LADDER: `cf_recurrence` + `cf_base` (the 10 committed
  convergents satisfy the CF recurrence for
  `[1;1,1,2,2,3,1,5,2,23]`), `cf_alternation` (alternation around
  `log2 3` as exact integer power comparisons through
  `3^15601 < 2^24727`), `cf_D_rung2` / `cf_D_bracket_8453` /
  `cf_D_bracket_1054` (supercritical-rung `D` values),
  `cf_enclosure_logb` (`84/53 < log2 3 < 485/306`, `Real.logb`
  display), `rung0_congruence` / `rung0_floor` / `rung0_tight` (the
  all-ones rung: the ADMISSION BAR climb anchor family
  `x ≡ -1 mod 2^R`), `rung1_floor` / `rung1_tight` (the `(110)`
  rung, tying to L260's `tight_family`).
* Theorem Z (PER-SCALE KILL): `mechLetter` (the canonical mechanical
  word via `e(n) = Nat.log 3 (2^n)`), kernel checker `mechCheck`
  with fidelity bridge `mechCheck_spec` / `mechW_letters`,
  Christoffel rung profiles as generated literals, and the 14 kill
  cells: four kernel-certified (`z_kill_8453_600_60`,
  `z_kill_1054_2400_60`, `z_kill_1054_4200_180`,
  `z_kill_1054_4200_1000`) and ten derived from those by the cell
  statement's two monotonicities (per-cell provenance disclosed in
  `Cells.lean` and `Fidelity.lean`).
* Sign asymmetry: `s_subcritical_85` (the `(8,5)` Christoffel core
  `842/13 > 0`), `s_descent_witness` (`242 → 233` across one
  block), `s_straddle_1912` + `s_small_sustainer` (S3 straddle).

q-scope: everything is `q = 3` exactly as the card commits
(supporting lemmas inherit L260's general-`(q,c)` forms where free).
Faces F1/F2/F3, the G2'-Z all-scale CF condition, the Z
defect-supply telescoping, and all analytic consumption are
scope-outs documented on the claim card.

Record: ledger row L261 (`collatz/lemmas.md`, tier 2); claim card
`collatz/theory/wall/wallb/d1/L261_cf_ladder/` (statement, _proof.md,
`evidence/main.py`); packaged decl `Collatz.L261.claim` landing on
`Collatz.L261.statement`'s named parts, with
`#print axioms Collatz.L261.claim` = exactly
{propext, Classical.choice, Quot.sound}.  The OL2 product identity
is consumed in PROOFS only; no statement here references it.
Prose-to-Lean fidelity pins: `Fidelity.lean` in this folder.
-/

namespace Collatz.L261

/-! ## The sign-law parts (composed from the schedule vocabulary) -/

/-- **B(i) sign law, supercritical side, holds**: negative at
`c = +1`, positive at `c = -1` (the 3n-1 transport reading). -/
theorem supercriticalCoreNeg_holds : supercriticalCoreNeg :=
  fun _ _ hsup =>
    ⟨xwQ_neg_of_supercritical (by norm_num) hsup,
      xwQ_pos_of_supercritical_neg (by norm_num) hsup⟩

/-- **B(i) sign law, subcritical side, holds**: nonnegative at
`c = +1` (zero exactly at the all-zeros words, where `c_w = 0`). -/
theorem subcriticalCoreNonneg_holds : subcriticalCoreNonneg := by
  intro w _ hsub
  rcases Nat.eq_zero_or_pos (wordK w) with hk0 | hk
  · have hc0 : wordC 3 w = 0 := wordC_eq_zero_of_wordK_eq_zero 3 hk0
    unfold xwQ
    rw [hc0]
    simp
  · exact le_of_lt (xwQ_pos_of_subcritical (by norm_num) hk hsub)

/-! ## The packaged claim -/

/-- **Claim L261**: the named statement parts, packaged -- each
component is the corresponding leaf theorem (or its named-part
composition), landing on the named part. -/
theorem claim : L261.statement :=
  ⟨fun w hw => ⟨xwQ_display w, xwQ_den_dvd w, xwQ_den_odd hw⟩,
    supercriticalCoreNeg_holds,
    subcriticalCoreNonneg_holds,
    fun _ hw hsup _ hx R h => uniform_floor_repeat hw hsup hx R h,
    fun _ hw hsup R => uniform_floor_tight_iff hw hsup R,
    fun _ hw hsup _ hX L ph x hx hstart =>
      chained_defect_floor_cmax hw hsup hX L ph x hx hstart,
    fun n s N h41 hsub => qc_value_cap n s N h41 hsub,
    fun _ hn s N h41 => qc_anchored_floor hn s N h41,
    cf_recurrence,
    cf_alternation,
    ⟨cf_D_rung2, cf_D_bracket_8453, cf_D_bracket_1054⟩,
    cf_enclosure_logb,
    fun _ _ h => rung0_congruence h,
    ⟨fun _ hx _ h => rung0_floor hx h, rung0_tight⟩,
    ⟨fun _ hx R h => rung1_floor hx R h, rung1_tight⟩,
    ⟨z_kill_8453_600_60, z_kill_1054_2400_60, z_kill_1054_4200_60,
      z_kill_1054_12000_60, z_kill_1054_18000_60, z_kill_1054_26000_60,
      z_kill_1054_4200_180, z_kill_1054_12000_180, z_kill_1054_18000_180,
      z_kill_1054_26000_180, z_kill_1054_4200_1000, z_kill_1054_12000_1000,
      z_kill_1054_18000_1000, z_kill_1054_26000_1000⟩,
    s_subcritical_85.1, s_subcritical_85.2.1, s_subcritical_85.2.2.1,
    s_subcritical_85.2.2.2, s_descent_witness.1, s_descent_witness.2.1,
    s_descent_witness.2.2⟩

end Collatz.L261
