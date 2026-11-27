/-
Collatz/Wall/L262_SlackFrontierLaw/Statement.lean -- the statement of
claim L262 (slack-frontier law).

Wiki claim: wiki/theory/wall/wallk/L262_slack_frontier_law.
Statement field: Work in the charter family M_{q,c} at q = 3 (odd step
x -> 3x + c, even step x -> x/2; c = +1 the Collatz side, c = -1
the 3n-1 cousin), in Syracuse block form on odd v, INTO-1 odd
domain, ORBIT-order words; the shared tools package fixes the
definitions. Non-leaf anchor preimages are the odd u with
2^(e_u) = 3u + c (entry letter e_u) that admit backward chains;
B_u(r) is the cheapest total budget (letter sum) of a depth-r
backward chain INTO u. The census records, per cell (depth R,
budget E), the least channel value mu(R, E) = min rho over
backward INTO-1 chains there; the LADDER value at (R, E) is
3 mu(R - 1, E - s) + 2^(E - s), the anchor self-loop extension
(rung price s = v_2(3 + c)) of the minimal depth-(R - 1) chain,
DEFINED exactly when the prefix cell (R - 1, E - s) is nonempty.
The depth PAIR r compares mu(r + 1, E) against the ladder value
at (r + 1, E) on ladder-defined cells, in the slack coordinate
sigma = E - s(r + 1); at r = 1 only even slacks are
ladder-defined (the definedness-parity effect). Then, for every
depth pair r = 1..7 and both signs: (1) FRONTIER LAW: the least
E at which the pair-r equality fails is exactly E_fail(r) =
min_u [e_u + B_u(r)], the minimum over non-leaf anchor preimages
u restricted to entries landing on ladder-defined cells, and the
beater entry STRICTLY undercuts at its frontier cell; slack form
sigma_fail(r) = min_u[e_u + B_u(r)] - s(r + 1). Executed
frontier: E_fail = 8, 10, 12, 14, 16, 18, 19 at c = -1 and
10, 9, 10, 11, 13, 16, 18 at c = +1 -- the +1 side's negative
step 10 -> 9 is the definedness-parity effect at r = 1 (the
unrestricted entry min 5 = e_5 + B_5(1) lands on a
parity-undefined cell; the defined frontier is 10 via u = 85).
(2) THRESHOLD FORM, STRENGTHENED TO AN IFF: on ladder-defined
cells, equality holds iff sigma < sigma_fail(r) -- no holes
strictly below the frontier slack, no equality at or above it --
every r <= 7, both signs. (3) DOUBLE REFUTATION: both monotone
threshold profiles extrapolated from the r <= 5 window are FALSE
-- window shadows. The first-inequality slacks run
6, 7, 8, 9, 10, 11, 11 at c = -1 (r = 1..7): the staked linear
widening w(r) = r + 5 STALLS at r = 7 (11, not 12); they run
6, 3, 2, 1, 1, 2, 2 at c = +1: the staked monotone collapse to
slack-0-only breaks -- the floor RISES from 1 back to 2 at
r = 6, 7. (4) SIGN FACE: the law is sign-blind in form; sign
enters at exactly two points -- the rung price s (1 vs 2) and
the beater anchor sets with their B-spines. Widening-vs-collapse
is the sign of (spine growth - s), and the spine growth is
IRREGULAR: the unrestricted beater-entry min min_u[e_u + B_u(r)]
runs 7, 10, 12, 14, 16, 18, 19 (per-rung growth
3, 2, 2, 2, 2, 1) at c = -1 and 5, 9, 10, 11, 13, 16, 18
(growth 4, 1, 1, 2, 3, 2) at c = +1 -- no monotone profile fits,
which is exactly why both staked profiles died. Frontier
achievers: c = -1: 43, 43, 11, 43, 11, 11, 11 -- the r = 4
frontier is an entry TIE, e_11 + B_11(4) = 5 + 9 = 7 + 7 =
e_43 + B_43(4) = 14, won by 43 on branch value (383 < 869), so
the law is a statement about VALUES, never about achiever
uniqueness; c = +1: 85, then 5 six times (takeover at r = 2).
(5) CORROBORATING MATHEMATICS: the frontier law has been
re-derived from independent census machinery at all 14 (sign, r)
pairs with achievers and slacks matching exactly and the r = 4
tie arithmetic reproduced (383 < 869), and the constructive
MONOTONE FLOOR LEMMA B_u(r + 1) >= B_u(r) + 1 holds on
doubly-defined cells. FENCES: q = 3; depth <= 8 (pairs
r <= 7); window E <= 30; B_u tables are window-cut at high
(u, r); the frontier min is never window-limited
(E_fail <= 19 << 30 at every r). The asymptotic fate of
sigma_fail is the NAMED OPEN residual: it reduces exactly to the
growth of the cheapest INTO-u spines, both signs [map: charter
family M_{3,c}, Syracuse block form; the shared tools package
fixes the definitions].

Rendering notes:

* Chains are the shared chains layer (Wall/Common.lean, as L212 reads
  it): ORBIT order, `v 0` the deep end, `v r` the anchor, step
  `3 v_i + c = 2^{e_i} v_{i+1}` with every value odd (Syracuse block
  form, full extraction; the letters are then >= 1 automatically),
  budget `wE e r`, channel value `rho r e`, which satisfies the card's
  margin identity `3^r v_0 + c rho = 2^E` (L212's `marginIdentity`).
  INTO-1 chains are Common's `Realized`, and the INTO-1 census cell
  and its minimum are L212's `rhoSet` and `mu` (`sInf`; junk 0 on an
  empty cell, never read: every compared cell is nonempty). INTO-u
  chains are `RealizedInto c r v e u` (the same conditions with
  `v r = u`), cells `rhoSetInto`, minima `muInto`. A chain may pass
  through its anchor before its end (the anchor self-loop is what the
  ladder extends). The sign is quantified as `c = 1 ∨ c = -1`.
* Non-leaf anchor preimages are `NonLeafPreimage c u e`: `u` odd,
  `2^e = 3u + c`, `u ≠ 1` (u = 1 is the anchor self-loop, the ladder
  branch, not a beater -- the proof's Section 2 split and the
  executed anchor sets) and `¬ 3 ∣ u`, the proof's rendering of
  "admit backward chains" (a multiple of 3 has no odd preimage).
* `B_u(r)` is `spineB c u r = sInf` of the budgets of nonempty
  depth-r INTO-u cells; every use is guarded by such a cell existing.
* The rung price `s = v_2(3 + c)` is `rungPrice c = padicValInt 2 (3 + c)`;
  the ladder is `ladderValue`, defined exactly when `LadderDefined`
  (`s ≤ E` and the prefix cell `(R - 1, E - s)` nonempty). The slack
  `sigma = E - s(r + 1)` is integer-valued (`slack`).
* "The least E at which the pair-r equality fails" is the least
  element of `failSet c r` (ladder-defined cells of pair r where
  `mu(r + 1, E)` differs from the ladder), `eFail c r = sInf`; the
  law asserts it IS least (`IsLeast`), so the failure set is nonempty.
  `sigma_fail(r)` is the slack of `eFail`.
* "min_u [e_u + B_u(r)] restricted to entries landing on
  ladder-defined cells" is read with the proof's walk-up (Section 4):
  the least ladder-defined `E` at which some non-leaf preimage `u`
  has a depth-r INTO-u chain of budget `E - e_u` -- the least element
  of `landingSet c r`. The unrestricted min `min_u [e_u + B_u(r)]` is
  `rawSpine c r`.
* "The beater entry strictly undercuts at its frontier cell" is: at
  `E = eFail`, some non-leaf preimage `u` has a present branch whose
  value `3 mu_u(r, E - e_u) + 2^(E - e_u)` (`branchValue`, the
  proof's Section 2 formula) equals `mu(r + 1, E)` and is strictly
  below the ladder value. A frontier achiever (`Achiever`) is a
  non-leaf preimage whose present branch attains `mu(r + 1, eFail)`.
* The threshold IFF (2) is fenced to the window `E ≤ 30` (FENCES).
  The definedness-parity effect is stated for every budget.
* (3): the staked widening is `sigma_fail(r) = r + 5`, which holds on
  r ≤ 5 and fails at r = 7; the staked collapse is a non-increasing
  slack profile, which holds on r ≤ 5 and breaks by the rise
  `sigma_fail(5) < sigma_fail(6)`; both profiles' executed values are
  stated as lists over r = 1..7.
* (4): the sign-blind form is the sign-uniform definitions themselves;
  the two sign entries are the rung prices `s(-1) = 1`, `s(+1) = 2`
  and the beater data stated in the profiles and achievers.
  "Widening-vs-collapse is the sign of (spine growth - s)" is the
  exact identity `sigma_fail(r + 1) - sigma_fail(r) =
  (spine(r + 1) - spine(r)) - s` with the spine on defined landings
  (r = 1..6). "No monotone profile fits" is carried by the stated
  profiles together with the double refutation (3).
* (5): the re-derivation "from independent census machinery" is a
  provenance remark with no mathematical content beyond the
  achievers, slacks and tie arithmetic stated in (1)-(4). The
  monotone floor lemma is stated for every non-leaf preimage and
  every depth r with both depth-r and depth-(r + 1) INTO-u chains
  present (doubly-defined), unfenced.
* FENCES: "E_fail <= 19 at every r" is the part `windowHeadroom`. The
  open residual's "reduces exactly" is read in the card's standing
  scope: at every depth pair r ≥ 1 (unfenced), each ladder-defined
  failure cell is a beater landing (`failSet ⊆ landingSet`), so the
  defined spine bounds `E_fail` below; the frontier equals it exactly
  where the strict undercut persists, which (1) certifies in-window.
* Lists `(List.range 7).map (fun i => f (i + 1))` read r = 1..7;
  `l.getD i 0` reads the (i + 1)-th listed achiever.
-/
import Collatz.Wall.L212_ChainStructureTheorem.Statement
import Mathlib.NumberTheory.Padics.PadicVal.Basic

namespace Collatz.L262

/-- The rung price `s = v_2(3 + c)` of the anchor self-loop
`3 * 1 + c = 2^s`. -/
def rungPrice (c : ℤ) : ℕ := padicValInt 2 (3 + c)

/-- A backward chain INTO `u` of depth `r` at sign `c`: odd values
`v 0, ..., v r` (ORBIT order, `v 0` the deep end) with `v r = u` and
each step `3 v_i + c = 2^{e_i} v_{i+1}` exact. At `u = 1` this is
Common's `Realized`. -/
def RealizedInto (c : ℤ) (r : ℕ) (v e : ℕ → ℕ) (u : ℕ) : Prop :=
  (∀ i ≤ r, Odd (v i)) ∧ v r = u ∧
    ∀ i < r, 3 * (v i : ℤ) + c = 2 ^ e i * (v (i + 1) : ℤ)

/-- The INTO-u census cell `(r, E)`: the channel values of the depth-r
INTO-u chains of budget `E`. -/
def rhoSetInto (c : ℤ) (u r E : ℕ) : Set ℕ :=
  {R | ∃ v e, RealizedInto c r v e u ∧ wE e r = E ∧ rho r e = R}

/-- The INTO-u cell minimum `mu_u(r, E)`. -/
noncomputable def muInto (c : ℤ) (u r E : ℕ) : ℕ := sInf (rhoSetInto c u r E)

/-- `u` is a non-leaf anchor preimage with entry letter `e`:
`2^e = 3u + c`, `u` odd, `u ≠ 1` (not the self-loop) and `3 ∤ u`
(it admits backward chains). -/
def NonLeafPreimage (c : ℤ) (u e : ℕ) : Prop :=
  Odd u ∧ u ≠ 1 ∧ ¬ 3 ∣ u ∧ (2 : ℤ) ^ e = 3 * u + c

/-- `B_u(r)`: the cheapest budget of a depth-r backward chain INTO `u`. -/
noncomputable def spineB (c : ℤ) (u r : ℕ) : ℕ :=
  sInf {E | (rhoSetInto c u r E).Nonempty}

/-- The ladder at `(R, E)` is defined exactly when the prefix cell
`(R - 1, E - s)` is nonempty. -/
def LadderDefined (c : ℤ) (R E : ℕ) : Prop :=
  rungPrice c ≤ E ∧ (L212.rhoSet c (R - 1) (E - rungPrice c)).Nonempty

/-- The ladder value `3 mu(R - 1, E - s) + 2^(E - s)`. -/
noncomputable def ladderValue (c : ℤ) (R E : ℕ) : ℕ :=
  3 * L212.mu c (R - 1) (E - rungPrice c) + 2 ^ (E - rungPrice c)

/-- The slack coordinate `sigma = E - s(r + 1)` of pair `r`. -/
def slack (c : ℤ) (r E : ℕ) : ℤ := (E : ℤ) - rungPrice c * (r + 1)

/-- The ladder-defined budgets at which the pair-r equality
`mu(r + 1, E) = ladder(r + 1, E)` fails. -/
def failSet (c : ℤ) (r : ℕ) : Set ℕ :=
  {E | LadderDefined c (r + 1) E ∧ L212.mu c (r + 1) E ≠ ladderValue c (r + 1) E}

/-- `E_fail(r)`: the least failing budget. -/
noncomputable def eFail (c : ℤ) (r : ℕ) : ℕ := sInf (failSet c r)

/-- `sigma_fail(r)`: the slack of the first failure. -/
noncomputable def sigmaFail (c : ℤ) (r : ℕ) : ℤ := slack c r (eFail c r)

/-- The beater landings of pair `r` on ladder-defined cells: budgets
`E = e_u + E'` with a depth-r INTO-u chain of budget `E'`, `u` a
non-leaf anchor preimage. Its least element is
`min_u [e_u + B_u(r)]` restricted to defined landings (walk-up). -/
def landingSet (c : ℤ) (r : ℕ) : Set ℕ :=
  {E | LadderDefined c (r + 1) E ∧
    ∃ u g, NonLeafPreimage c u g ∧ g ≤ E ∧ (rhoSetInto c u r (E - g)).Nonempty}

/-- The unrestricted beater-entry min `min_u [e_u + B_u(r)]`. -/
noncomputable def rawSpine (c : ℤ) (r : ℕ) : ℕ :=
  sInf {n | ∃ u g, NonLeafPreimage c u g ∧ (∃ E, (rhoSetInto c u r E).Nonempty) ∧
    n = g + spineB c u r}

/-- The beater branch value of `u` (entry letter `g`) at cell
`(r + 1, E)`: `3 mu_u(r, E - g) + 2^(E - g)`. -/
noncomputable def branchValue (c : ℤ) (u g r E : ℕ) : ℕ :=
  3 * muInto c u r (E - g) + 2 ^ (E - g)

/-- `u` achieves the pair-r frontier: its branch is present at the
frontier cell and attains the census minimum there. -/
def Achiever (c : ℤ) (r u : ℕ) : Prop :=
  ∃ g, NonLeafPreimage c u g ∧ g ≤ eFail c r ∧
    (rhoSetInto c u r (eFail c r - g)).Nonempty ∧
    branchValue c u g r (eFail c r) = L212.mu c (r + 1) (eFail c r)

/-- (1) FRONTIER LAW, every pair r = 1..7, both signs: the first
failure is least, equals the least beater landing on defined cells,
a beater strictly undercuts the ladder at the frontier cell
(attaining the census minimum), and the slack form. -/
def frontierLaw : Prop :=
  ∀ c : ℤ, c = 1 ∨ c = -1 → ∀ r, 1 ≤ r → r ≤ 7 →
    IsLeast (failSet c r) (eFail c r) ∧ IsLeast (landingSet c r) (eFail c r) ∧
    (∃ u g, NonLeafPreimage c u g ∧ g ≤ eFail c r ∧
      (rhoSetInto c u r (eFail c r - g)).Nonempty ∧
      branchValue c u g r (eFail c r) = L212.mu c (r + 1) (eFail c r) ∧
      branchValue c u g r (eFail c r) < ladderValue c (r + 1) (eFail c r)) ∧
    sigmaFail c r = ((sInf (landingSet c r) : ℕ) : ℤ) - rungPrice c * (r + 1)

/-- (1) Executed frontier, and the +1 side's r = 1 parity effect: the
unrestricted entry min 5 = e_5 + B_5(1) lands on a ladder-undefined
cell, and the defined frontier 10 is the landing of u = 85. -/
def executedFrontier : Prop :=
  (List.range 7).map (fun i => eFail (-1) (i + 1)) = [8, 10, 12, 14, 16, 18, 19] ∧
  (List.range 7).map (fun i => eFail 1 (i + 1)) = [10, 9, 10, 11, 13, 16, 18] ∧
  rawSpine 1 1 = 5 ∧ NonLeafPreimage 1 5 4 ∧ spineB 1 5 1 = 1 ∧
  ¬ LadderDefined 1 2 (4 + spineB 1 5 1) ∧
  NonLeafPreimage 1 85 8 ∧ (rhoSetInto 1 85 1 (10 - 8)).Nonempty ∧ LadderDefined 1 2 10

/-- The definedness-parity effect: at pair r = 1 only even slacks are
ladder-defined, both signs. -/
def parityEffect : Prop :=
  ∀ c : ℤ, c = 1 ∨ c = -1 → ∀ E, LadderDefined c 2 E → Even (slack c 1 E)

/-- FENCES: the frontier min is never window-limited,
`E_fail ≤ 19` at every pair r = 1..7, both signs. -/
def windowHeadroom : Prop :=
  ∀ c : ℤ, c = 1 ∨ c = -1 → ∀ r, 1 ≤ r → r ≤ 7 → eFail c r ≤ 19

/-- (2) THRESHOLD IFF: on ladder-defined cells of the window
`E ≤ 30`, equality holds iff `sigma < sigma_fail(r)`, every pair
r = 1..7, both signs. -/
def thresholdIff : Prop :=
  ∀ c : ℤ, c = 1 ∨ c = -1 → ∀ r, 1 ≤ r → r ≤ 7 → ∀ E, E ≤ 30 →
    LadderDefined c (r + 1) E →
    (L212.mu c (r + 1) E = ladderValue c (r + 1) E ↔ slack c r E < sigmaFail c r)

/-- (3) DOUBLE REFUTATION: the executed slack profiles; the staked
widening `r + 5` fits r ≤ 5 and stalls at r = 7; the staked monotone
collapse fits r ≤ 5 and the floor rises at r = 6. -/
def doubleRefutation : Prop :=
  (List.range 7).map (fun i => sigmaFail (-1) (i + 1)) = [6, 7, 8, 9, 10, 11, 11] ∧
  (List.range 7).map (fun i => sigmaFail 1 (i + 1)) = [6, 3, 2, 1, 1, 2, 2] ∧
  (∀ r, 1 ≤ r → r ≤ 5 → sigmaFail (-1) r = r + 5) ∧ sigmaFail (-1) 7 ≠ 7 + 5 ∧
  (∀ r, 1 ≤ r → r ≤ 4 → sigmaFail 1 (r + 1) ≤ sigmaFail 1 r) ∧
  sigmaFail 1 5 < sigmaFail 1 6

/-- (4) SIGN FACE: the rung prices, the slack growth as spine growth
minus `s`, and the irregular unrestricted spine profiles with their
per-rung growth. -/
def signFace : Prop :=
  rungPrice (-1) = 1 ∧ rungPrice 1 = 2 ∧
  (∀ c : ℤ, c = 1 ∨ c = -1 → ∀ r, 1 ≤ r → r ≤ 6 →
    sigmaFail c (r + 1) - sigmaFail c r =
      (((sInf (landingSet c (r + 1)) : ℕ) : ℤ) - ((sInf (landingSet c r) : ℕ) : ℤ)) -
        rungPrice c) ∧
  (List.range 7).map (fun i => rawSpine (-1) (i + 1)) = [7, 10, 12, 14, 16, 18, 19] ∧
  (List.range 7).map (fun i => rawSpine 1 (i + 1)) = [5, 9, 10, 11, 13, 16, 18] ∧
  (List.range 6).map (fun i => rawSpine (-1) (i + 2) - rawSpine (-1) (i + 1)) =
    [3, 2, 2, 2, 2, 1] ∧
  (List.range 6).map (fun i => rawSpine 1 (i + 2) - rawSpine 1 (i + 1)) =
    [4, 1, 1, 2, 3, 2]

/-- (4) Frontier achievers: 43, 43, 11, 43, 11, 11, 11 at c = -1 and
85, then 5 six times at c = +1. -/
def frontierAchievers : Prop :=
  (∀ i < 7, Achiever (-1) (i + 1) ([43, 43, 11, 43, 11, 11, 11].getD i 0)) ∧
  (∀ i < 7, Achiever 1 (i + 1) ([85, 5, 5, 5, 5, 5, 5].getD i 0))

/-- (4) The r = 4, c = -1 entry tie
`e_11 + B_11(4) = 5 + 9 = 7 + 7 = e_43 + B_43(4) = 14`, won by 43 on
branch value (383 < 869). -/
def entryTie : Prop :=
  NonLeafPreimage (-1) 11 5 ∧ spineB (-1) 11 4 = 9 ∧
  NonLeafPreimage (-1) 43 7 ∧ spineB (-1) 43 4 = 7 ∧
  5 + 9 = 14 ∧ 7 + 7 = 14 ∧ eFail (-1) 4 = 14 ∧ rawSpine (-1) 4 = 14 ∧
  branchValue (-1) 43 7 4 14 = 383 ∧ branchValue (-1) 11 5 4 14 = 869 ∧
  383 < 869 ∧ L212.mu (-1) 5 14 = 383

/-- (5) MONOTONE FLOOR LEMMA: `B_u(r + 1) ≥ B_u(r) + 1` on
doubly-defined cells, every non-leaf preimage, both signs. -/
def monotoneFloor : Prop :=
  ∀ c : ℤ, c = 1 ∨ c = -1 → ∀ u g, NonLeafPreimage c u g → ∀ r,
    (∃ E, (rhoSetInto c u r E).Nonempty) → (∃ E, (rhoSetInto c u (r + 1) E).Nonempty) →
    spineB c u r + 1 ≤ spineB c u (r + 1)

/-- The open residual's reduction, in the standing scope: at every
pair r ≥ 1, both signs, every ladder-defined failure cell is a beater
landing, so the defined spine bounds `E_fail` below. -/
def residualLowerBound : Prop :=
  ∀ c : ℤ, c = 1 ∨ c = -1 → ∀ r, 1 ≤ r → failSet c r ⊆ landingSet c r

/-- **L262 (slack-frontier law)**: the frontier law with its executed
values and the r = 1 parity effect, the window headroom, the
threshold IFF, the double refutation, the sign face with its spine
profiles, achievers and the r = 4 tie, the monotone floor, and the
residual lower bound. -/
def statement : Prop :=
  frontierLaw ∧ executedFrontier ∧ parityEffect ∧ windowHeadroom ∧ thresholdIff ∧
    doubleRefutation ∧ signFace ∧ frontierAchievers ∧ entryTie ∧ monotoneFloor ∧
    residualLowerBound

end Collatz.L262
