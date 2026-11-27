/-
Collatz/Wall/L175_WindowedFormatInfeasibility/Fidelity.lean --
statement-fidelity suite for claim L175 (windowed format
infeasibility).

Wiki claim: wiki/theory/wall/format/L175_windowed_format_infeasibility.
Method: RESTATEMENT
PINS transcribe the card's clauses and land them on the named parts
delivered by `claim`; DEFINITION PINS evaluate the potential
tables, routings, and corner data on concrete values; CONSEQUENCE
PROBES derive the kills and brackets the card advertises; NON-VACUITY
WITNESSES exercise every bridge hypothesis on the committed
certificates.

Known documented scopings:
negation conjugacy (the card's "negation conjugacy carries every
certificate to the mirror gauge") is a PROOF DEVICE not formalized at
the operator level -- the -1 gauge is covered by direct mirrored
certificates, so the card's both-gauges claim is fully formalized;
the tight-graph / slot-slack narrative enters as the decided slack
system + strict Q0 rows; the K-L conjunct is PURE ARITHMETIC on the
quoted constant 6112620/10^7 (semantics disclaimed in-decl).
PIN-HARD: the card Theorem's "no nonzero NONNEGATIVE u" phrasing --
the theorems kill the positive-vector form `T3RFeasible`,
which is the format's own normative feasibility definition (claim
L160's form); the nonnegative gloss would need a Perron-type upgrade
of the max-ratio argument and has no Lean face.

This file is additive fidelity scaffolding: it modifies no
declaration of the proof cluster and adds no claim-surface decl.
-/
import Collatz.Wall.L175_WindowedFormatInfeasibility.Proof

/-! # Fidelity: L175 -- the windowed format infeasibility claim

Restatement pins, definition pins, consequence probes, and
non-vacuity witnesses for the claim folder. -/

namespace Collatz.L175

/-! ## The proof-shape clause: recorded ruling

The card's `statement:` field ends with a trailing PROOF SHAPE
clause -- "an integer potential beta with an acyclic tight graph,
perturbed by depth to beta' = beta - d with slot slack >= 1
everywhere; the conjugate vector v_q(a) = q^-beta'(a) contracts T_q
strictly for all q >= 21/20 (row ratios R_a(21/20) < 1 exactly, all
exponents positive so the bound is q-monotone); negation conjugacy
carries every certificate to the mirror gauge; and a chain of 4
adjacent exact-rational subintervals with worst-corner certificates
covers [100663/10^5, 21/20]".

AREA-MANAGER RULING (binding for this rendering): the clause is
DESCRIPTIVE / NON-PROPOSITIONAL -- it describes the method of proof,
not a proposition claimed; it does NOT become a statement conjunct.
`Collatz.L175.statement` renders the THEOREM and consequences
(i)-(iii) only.

Two method-level notes for the reader reconciling the clause with
this folder: (a) the kernel proof's interval leg chains 13 adjacent
exact-rational subintervals (the clause's "4" describes the machine
evidence's coarser chain -- both chains cover [100663/10^5, 21/20]
exactly); (b) negation conjugacy enters as directly mirrored -1
certificates, not as an operator-level conjugacy theorem (see the
scoping note in this file's header). -/

/-! ## Restatement pins: the named parts, delivered by `claim` -/

private theorem pin_1 : infeasibleAbovePin := claim.1
private theorem pin_2 : gammaBracket := claim.2.1
private theorem pin_3 : budgetBracket := claim.2.2.1
private theorem pin_4 : klSeparation := claim.2.2.2

/-! ## Restatement pins: the successor theorem

Card: "THEOREM: for every rational q >= 100663/10^5 there is NO
nonzero nonnegative u with T_q u >= u componentwise, in BOTH gauges"
-- feasibility in the format's normative sense (a vector positive on
the unit classes), = the normative `T3RFeasible`. -/

/-- The successor theorem transcribed, gauge +1: NO feasible vector at
ANY rate `q ≥ 100663/100000` (quantifier over all of ℚ, no bound). -/
private theorem pin_5 : ∀ q : ℚ, (100663 / 100000 : ℚ) ≤ q → ¬ T3RFeasible (-37) q 1 :=
  successor_pos

/-- The successor theorem transcribed, gauge -1 (the theorem is
sign-blind -- a wall datum). -/
private theorem pin_6 : ∀ q : ℚ, (100663 / 100000 : ℚ) ≤ q → ¬ T3RFeasible (-37) q (-1) :=
  successor_neg

/-- Landing the transcriptions on the named part: `infeasibleAbovePin`
IS the per-gauge successor theorem. -/
private theorem pin_7 : infeasibleAbovePin ↔
    ((∀ q : ℚ, (100663 / 100000 : ℚ) ≤ q → ¬ T3RFeasible (-37) q 1) ∧
      (∀ q : ℚ, (100663 / 100000 : ℚ) ≤ q → ¬ T3RFeasible (-37) q (-1))) := by
  constructor
  · exact fun h => ⟨h 1 (Or.inl rfl), h (-1) (Or.inr rfl)⟩
  · rintro ⟨h1, h2⟩ eps (rfl | rfl)
    · exact h1
    · exact h2

/-- The two legs restated separately, as the proof delivers them: TAIL
(`q ≥ Q0 = 21/20`, the potential-conjugated kill), both gauges. -/
private theorem pin_8 : (∀ q : ℚ, (21 / 20 : ℚ) ≤ q → ¬ T3RFeasible (-37) q 1) ∧
    (∀ q : ℚ, (21 / 20 : ℚ) ≤ q → ¬ T3RFeasible (-37) q (-1)) :=
  ⟨tail_pos, tail_neg⟩

/-! ## Restatement pins: consequence (i) -- the sup and gamma(C1=0)

Card: "sup{feasible q} lies in [100662, 100663]/10^5 and
gamma(C1=0) = 64 log2(sup q) is two-sided in [0.6092, 0.6102]". -/

/-- The boundedness hypothesis of the L160-side gamma facts
(`GammaFacts.lean`), DISCHARGED at both gauges (the card's
upward-transfer gap closed). -/
private theorem pin_9 : BddAbove (feasSet (-37) 1) ∧ BddAbove (feasSet (-37) (-1)) :=
  ⟨feasSetM37_bddAbove_pos, feasSetM37_bddAbove_neg⟩

/-- The sup bracket transcribed, both gauges. -/
private theorem pin_10 : ((100662 : ℝ) / 100000 ≤ sSup (feasSet (-37) 1) ∧
      sSup (feasSet (-37) 1) ≤ (100663 : ℝ) / 100000) ∧
    ((100662 : ℝ) / 100000 ≤ sSup (feasSet (-37) (-1)) ∧
      sSup (feasSet (-37) (-1)) ≤ (100663 : ℝ) / 100000) :=
  ⟨supZ_bracket_pos, supZ_bracket_neg⟩

/-- The card's LOG-FORM gamma reading transcribed:
`gamma(C1=0) ∈ [64·log2(100662/10^5), 64·log2(100663/10^5)]` -- derived
from the sup bracket by logb monotonicity (the folder delivers the
digit form; this pin recovers the exact-endpoint form). -/
private theorem pin_11 : 64 * Real.logb 2 ((100662 : ℝ) / 100000) ≤ gammaZ 1 ∧
    gammaZ 1 ≤ 64 * Real.logb 2 ((100663 : ℝ) / 100000) := by
  have h := supZ_bracket_pos
  have hlo : (0 : ℝ) < (100662 : ℝ) / 100000 := by norm_num
  have hsup : (0 : ℝ) < sSup (feasSet (-37) 1) := lt_of_lt_of_le hlo h.1
  have h1 := Real.logb_le_logb_of_le one_lt_two hlo h.1
  have h2 := Real.logb_le_logb_of_le one_lt_two hsup h.2
  have hg : gammaZ 1 = 64 * Real.logb 2 (sSup (feasSet (-37) 1)) := rfl
  rw [hg]
  constructor <;> linarith

/-- The 4th-decimal digit bracket transcribed, both gauges:
`gamma(C1=0) ∈ [0.6092, 0.6102]` TWO-SIDED. -/
private theorem pin_12 : ((6092 : ℝ) / 10 ^ 4 ≤ gammaZ 1 ∧ gammaZ 1 ≤ (6102 : ℝ) / 10 ^ 4) ∧
    ((6092 : ℝ) / 10 ^ 4 ≤ gammaZ (-1) ∧ gammaZ (-1) ≤ (6102 : ℝ) / 10 ^ 4) :=
  ⟨gammaZ_two_sided_pos, gammaZ_two_sided_neg⟩

/-! ## Restatement pins: consequence (ii) -- (B) unconditional

Card: "the additive-budget price (B) = gamma(C1=0) - gamma_w is
UNCONDITIONALLY two-sided in [0.1597, 0.1708] (endpoint certificates
on L160's named pins; this theorem supplies the ceiling side)". -/

/-- (B) unconditional transcribed, both gauges. -/
private theorem pin_13 : ((1597 : ℝ) / 10 ^ 4 ≤ gammaZ 1 - gammaW 1 ∧
      gammaZ 1 - gammaW 1 ≤ (1708 : ℝ) / 10 ^ 4) ∧
    ((1597 : ℝ) / 10 ^ 4 ≤ gammaZ (-1) - gammaW (-1) ∧
      gammaZ (-1) - gammaW (-1) ≤ (1708 : ℝ) / 10 ^ 4) :=
  ⟨priceB_unconditional_pos, priceB_unconditional_neg⟩

/-- The wiring made explicit: the unconditional form IS the
conditional statement (`priceB_conditional_pos`) instantiated with
the successor theorem (re-derived here through that decl, certifying
the advertised marriage). -/
private theorem pin_14 : (1597 : ℝ) / 10 ^ 4 ≤ gammaZ 1 - gammaW 1 :=
  (priceB_conditional_pos successor_pos).1

/-! ## Restatement pins: consequence (iii) -- the K-L comparison

Card: "the certified ceiling sits >= 0.001062 below the published
Krasikov-Lagarias untruncated level-3 value gamma_3 = 0.6112620:
0.6112620 - 0.6102 = 0.0010620 exactly. The K-L constant is
literature data, not a certificate of this corpus; the comparison is
pure arithmetic on the quoted constant." The Lean part mentions ONLY
the rational number 6112620/10^7 -- no K-L semantics. -/

/-- The gap transcribed in the card's "sits ≥ 0.001062 below" shape,
both gauges (pure arithmetic on the quoted constant). -/
private theorem pin_15 : (1062 : ℝ) / 10 ^ 6 ≤ (6112620 : ℝ) / 10 ^ 7 - gammaZ 1 ∧
    (1062 : ℝ) / 10 ^ 6 ≤ (6112620 : ℝ) / 10 ^ 7 - gammaZ (-1) := by
  have h1 := klGap_arith_pos
  have h2 := klGap_arith_neg
  constructor <;> linarith

/-- The margin is TIGHT at the certified ceiling: `0.6102 + 0.001062 =
0.6112620` exactly (the card's "= 0.0010620 exactly" clause's
arithmetic face). -/
private theorem pin_16 : (6102 : ℝ) / 10 ^ 4 + (1062 : ℝ) / 10 ^ 6 = (6112620 : ℝ) / 10 ^ 7 := by
  norm_num

/-! ## Definition pins: the potentials and routings

The proof-shape clause's "integer potential beta ... perturbed by
depth to beta' = beta - d" is rendered in Lean as `pot = -beta'`:
explicitly 38 on {2,8,11,20}, 12 on {13,22}, 76 on {17,26}, 0
elsewhere; mirror `potM(a) = potP((-a) mod 27)`. -/

-- pot = -beta' matches the explicit table, gauge +1
private theorem pin_17 : potP 2 = 38 ∧ potP 8 = 38 ∧ potP 11 = 38 ∧ potP 20 = 38 ∧
    potP 13 = 12 ∧ potP 22 = 12 ∧ potP 17 = 76 ∧ potP 26 = 76 ∧
    potP 1 = 0 ∧ potP 25 = 0 := by decide

-- the mirror table is exactly potP((-a) mod 27), entrywise below 27
private theorem pin_18 : ∀ a : ℕ, a < 27 → potM a = potP ((27 - a) % 27) := by decide

-- the tail routing is the ARGMIN-pot lift of each unit child class:
-- a trio member of minimal potential, both gauges
private theorem pin_19 : ∀ c : ℕ, c < 9 → ¬ 3 ∣ c →
    (rtP c = c ∨ rtP c = c + 9 ∨ rtP c = c + 18) ∧
    potP (rtP c) ≤ potP c ∧ potP (rtP c) ≤ potP (c + 9) ∧
    potP (rtP c) ≤ potP (c + 18) := by decide

private theorem pin_20 : ∀ c : ℕ, c < 9 → ¬ 3 ∣ c →
    (rtM c = c ∨ rtM c = c + 9 ∨ rtM c = c + 18) ∧
    potM (rtM c) ≤ potM c ∧ potM (rtM c) ≤ potM (c + 9) ∧
    potM (rtM c) ≤ potM (c + 18) := by decide

/-- The routings are valid lift selections (`TailEngine.lean`
theorems). -/
private theorem pin_21 : SelValid 1 selRtP ∧ SelValid (-1) selRtM :=
  ⟨selRtP_valid, selRtM_valid⟩

/-! ## Definition pins: the corner machinery -/

/-- The cleared corner certificate, definitionally (the corner
operator: p = 0 weight at `qh`, p ≥ 1 weights at `ql`, pinned
selection, exact geometric TAIL clearing to `qhd^37·qld^2560·v_max`
-- the strictness margin). -/
private theorem pin_22 (qln qld qhn qhd : ℕ) (eps : ℤ) (v σ : ℕ → ℕ) :
    CornerCertM37 qln qld qhn qhd eps v σ ↔
      ∀ a ∈ U27, 0 < v a ∧
        (qln ^ 64 - qld ^ 64) * cornSelN qln qld qhn qhd eps v σ a +
            qhd ^ 37 * qld ^ 2560 * vmaxN v ≤
          (qln ^ 64 - qld ^ 64) * (qhd ^ 37 * qld ^ 37 * qln ^ 2459 * v a) :=
  Iff.rfl

-- data-sharing pin: subinterval 1's corner vectors ARE the W3
-- point-kill vectors (`vW3pos`/`vW3neg` in `Certificates.lean`) -- the
-- chain starts at the pin and the data is deduplicated there, so the
-- identification is definitional and `cornerCert1_pos/neg` are
-- literally stated on the W3 vectors.

-- the -1 corner data is the exact mod-27 mirror of the +1 data
-- (the theorem's sign-blindness -- a wall datum -- as mirrored data)
private theorem pin_23 : ∀ a : ℕ, a < 27 → vW3neg a = vW3pos ((27 - a) % 27) := by decide
private theorem pin_24 : ∀ a : ℕ, a < 27 → wC13m a = wC13 ((27 - a) % 27) := by decide

-- the interval chain is nondegenerate and lands exactly on the tail
-- junction: subinterval 1 starts at the successor pin (thin end,
-- width ~1e-5) and subinterval 13 ends at Q0 = 21/20
private theorem pin_25 : (100663 : ℚ) / 100000 < 10066400663 / 10000000000 := by norm_num

private theorem pin_26 : (1489890638521853989234123108205024737460569474259013 : ℚ) /
      1421085471520200371742248535156250000000000000000000 < 21 / 20 := by
  norm_num

/-! ## Consequence probes -/

/-- Probe 1 (the upward-transfer gap closed at the pin itself): the successor theorem
reproduces the point kill at `q = 100663/10^5`, and it coexists with
the feasibility pin one step below -- the bracket is consistent and
the sup is pinched. -/
private theorem pin_27 : T3RFeasible (-37) (50331 / 50000 : ℚ) 1 ∧
    ¬ T3RFeasible (-37) (100663 / 100000 : ℚ) 1 :=
  ⟨w3_feasible_pos, successor_pos _ le_rfl⟩

/-- Probe 2 (the region above the point pin -- open under the point kill
alone -- is dead): a rate strictly inside that window, `q = 1.00664`,
is killed. -/
private theorem pin_28 : ¬ T3RFeasible (-37) (100664 / 100000 : ℚ) 1 :=
  successor_pos _ (by norm_num)

/-- Probe 3 (the vivid upward-transfer instance, closed): at `q = 2` the `G = -37`
booking's `q^37` self-loop blows up the point certificate; the
potential-conjugated tail kills `q = 2` outright, both gauges. -/
private theorem pin_29 : ¬ T3RFeasible (-37) 2 1 ∧ ¬ T3RFeasible (-37) 2 (-1) :=
  ⟨tail_pos 2 (by norm_num), tail_neg 2 (by norm_num)⟩

/-- Probe 4 (unconditional control ordering): with the
upward-transfer gap closed,
`gamma_w < gamma(C1=0)` holds unconditionally, both gauges. -/
private theorem pin_30 : gammaW 1 < gammaZ 1 ∧ gammaW (-1) < gammaZ (-1) := by
  have h1 := priceB_unconditional_pos.1
  have h2 := priceB_unconditional_neg.1
  constructor <;> linarith

/-- Probe 5 (the packaged claim produces its own components): the
theorem part kills `q = 2` at gauge -1, the separation part yields the
K-L gap at gauge +1 -- both drawn through the NAMED parts. -/
private theorem pin_31 : ¬ T3RFeasible (-37) 2 (-1) :=
  (claim.1 : infeasibleAbovePin) (-1) (Or.inr rfl) 2 (by norm_num)

private theorem pin_32 : gammaZ 1 + (1062 : ℝ) / 10 ^ 6 ≤ (6112620 : ℝ) / 10 ^ 7 :=
  (claim.2.2.2 : klSeparation) 1 (Or.inl rfl)

/-! ## Non-vacuity witnesses -/

/-- The successor theorem's rate fence `100663/10^5 ≤ q` is satisfiable
(at the pin itself and far above); the killed set is genuinely
inhabited. -/
private theorem pin_33 : (100663 / 100000 : ℚ) ≤ 100663 / 100000 ∧
    (100663 / 100000 : ℚ) ≤ 2 := by norm_num

/-- The corner bridge's hypotheses (`0 < qld`, `qld < qln`, `0 < qhd`,
valid selection, kernel certificate) are jointly satisfiable on the
committed subinterval-1 data: the bridge fires on an interior rate. -/
private theorem pin_34 : ¬ T3RFeasible (-37) (100664 / 100000 : ℚ) 1 :=
  not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
    (by norm_num) selPos_valid cornerCert1_pos (100664 / 100000)
    (by norm_num) (by norm_num)

/-- The tail leg's fence `21/20 ≤ q` is satisfiable at its own junction
point (the two legs meet with no gap). -/
private theorem pin_35 : ¬ T3RFeasible (-37) (21 / 20 : ℚ) 1 :=
  tail_pos (21 / 20) le_rfl

/-- The `eps = 1 ∨ eps = -1` gauge fence of the named parts is
satisfiable at both members. -/
private theorem pin_36 : ((6092 : ℝ) / 10 ^ 4 ≤ gammaZ 1) ∧
    ((6092 : ℝ) / 10 ^ 4 ≤ gammaZ (-1)) :=
  ⟨((claim.2.1 : gammaBracket) 1 (Or.inl rfl)).2.1,
    ((claim.2.1 : gammaBracket) (-1) (Or.inr rfl)).2.1⟩

/-- The corner vectors are positive where it matters (`0 < v a` on U27
is part of every kernel certificate; spot-checked at the extreme
subintervals). -/
private theorem pin_37 : 0 < vW3pos 1 ∧ 0 < wC13 25 ∧ wC13 25 = 3 := by decide

end Collatz.L175
