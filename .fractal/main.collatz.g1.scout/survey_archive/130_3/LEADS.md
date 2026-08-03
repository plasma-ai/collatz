# LEADS — 130.3 successor-demand hybrid survey (woven raw; grading is REVIEW's)

Launch wf_ce75056e-3e3, 2026-08-01T00:52:49Z, width 4, opus/max pinned per
call (meta rows verified), 4/4 reports landed 01:21–01:39Z, 0 errors,
~986K subagent tokens. One runtime-internal retry: angle 2's original agent
died mid-run at 19:03 local and was respawned by the workflow runtime with
the same brief and pins; the retry delivered. Reports byte-untouched; this
weave collects, orders for the probe pass, and grades nothing.

## Leads (probe order: computationally sharpenable first)

1. **[angle 1, f.3] Pair-rigidity saturation lemma / forbidden annulus**
   (report `01_successor_demand_digit_instrument.md`, §f). Agent's words:
   double-gap failure at one block forces the pure form
   `a·3^d ≡ −1 (mod 2^{g+1+d'})` with small odd `a` (determinant in the toll
   constants, coprimality `gcd(2^g−1, 2^{g+1}−1) = 1` pins one shared `a`);
   two pure forms at the designed spacing `s ≈ 0.2d` force `a_i = 3^s·a_{i+1}`
   exactly (no-wrap), killed by size (`0.2d·α > 0.18d`). Candidate lemma: on
   the `(6/5, 3/10)` schedule with saturation-first gap selector, no two
   consecutive blocks are unsaturated — the saturation demand with `c = 3/20`
   at every other block, elementary, effective. Composes with the
   toll-corrected deficit criterion → designed-word kill strictly outside the
   parametric wedge. Support: machine legs TEST1 28/28, TEST2 61/61 (agent
   run + seat re-run, exit 0); three strict inequalities with room. Agent's
   strength language: "strongest lead by a wide margin"; candidate, tier-0.
   Sign-site: the toll constants `2^g − 1` (three named entries). Named
   attack points: O(1) bookkeeping, both-gap forcing at threshold ceiling,
   criterion consumption at the taken gap. Novelty: medium risk on f.2 alone;
   literature pass keyed to `3^n ≡ −a (mod 2^k)` owed at mint time.
2. **[angle 2, BW-1..4] The backward toll — escape (b) constructed**
   (report `02_di_keyed_sign_site.md`). Agent's words: the hit recurrence
   composed backward and reduced mod `3^D` gives the seed-free congruence
   `H_i ≡ ε_i^{(m)} (mod 3^D)`, `D = Σ` previous `m` depths — `Θ(d_i)` on
   `w*` at `m = 2` (the staircase feeds the past); the deficit bracket pins
   every fixed realizer to the exact face `H_i = ε_i^{(m)}` (margins +62→+677
   growing on `w*`); on the exact face realizability forces
   `(KC_i): v₂(3^{d_i}ε_i^{(m)} + 2^{g_i}−1) = g_i + d_{i+1}` exactly —
   measured FAILING at every checked block of `w*`, `w_R`, `(9/8,1/10)` while
   holding on 56,523 raw-orbit windows. Open input reduced to a one-bit
   demand: `ε_i` even i.o. Coverage law `m*(R,β) = ⌈log_R(α/(R+β))⌉` finite
   on every geometric sub-critical shape; `(9/8,1/10)` (forward-unreachable)
   fires at `m = 3`. Residual: the R → 1 arithmetic-staircase edge (L614's
   family) resists both orientations — successor wall proposed. Also:
   escape (a) accounting CLOSES (0.082) but its deficit term is the scheduled
   singleton — (b) is the only self-sufficient escape. Support: 58,008/0
   congruence checks (agent + seat re-run). Candidate, tier-0.
3. **[angle 4, F1] ν(w) of the automatic witness = four values of ONE
   4-Mahler function** (report `04_kregular_mahler_automatic.md`).
   `ν(w) = 6^{1/3}h(u) + (1/3)6^{2/3}h(u²) − 3^{2/3}h(t) − 3^{1/3}h(t²)`,
   `h(z) = z + h(z⁴)/3`, `t³ = 8/9`, `u³ = 32/81`, all four points in the
   2-adic unit disc; machine-verified to 2^14 bits (agent + seat re-run,
   RESULT OK). Rung reduces to: (i) afternoon-sized lacunary independence
   lemma; (ii) the p-adic transfer of the Mahler linear lifting theorem
   (crmath.458 Thm 3) in its minimal constant-matrix slice — unprinted
   (searched absence), BDGP 1996 the genre precedent. Converges with lead 4
   (angle 3) on the same missing manuscript. CAPPED (beachhead) per route.
4. **[angle 3] The 2-adic AF transposition has no failing lemma**
   (report `03_af_2adic_transposition.md`). CZ05's vanishing theorem — the
   chain's only deep Diophantine input — is PRINTED at arbitrary places
   including ν = 2 (PRIMARY-READ, Ann. ENS 38 pp. 77–79, explicit 2-adic
   example); the three archimedean-analysis uses swap for strictly-easier
   ultrametric standards (Gauss norm, ultrametric tail, ultrametric
   subtraction); everything else place-free. Import = assembly, not
   discovery; would be the first char-0 p-adic-place Mahler-method print.
   Transposed-chain skeleton filed as map-lead (7 links, 3 named gaps, none
   deep). Supply verdict for the saturation demand: instrument CLASS only
   (after effectivization), NOT the ρ = 1 corner (bridge unbuilt).
5. **[angle 3, corrections] Precedent-ledger repairs**: Adams 1966
   reclassified (p-adic Gelfond–Schneider, NOT one-variable p-adic Mahler —
   corrects the perron route's precedent line); target re-pin recommended to
   arXiv:2012.08283 (2020 successor: regular-singular hypothesis gone,
   Nullstellensatz relation-matrix core, place-free); CZ05 Prop 3's at-ν
   display unsighted (pp. 86–92 not served) — only the ramified-gauge branch
   consumes it; BDGP p-adic clause corpus-consistent (Pellarin survey
   primary-read), Inventiones original still unsighted.
6. **[angle 4, F5a] No-automatic-representation counting kill** (candidate-
   proof grade, self-contained): the digit array `bit_n(3^{−d} mod 2^K)` is
   jointly k-automatic for NO encoding — an automaton's length-K window
   output depends on O(log K) digits of `d` + bounded state ⟹ O(K) distinct
   rows, vs `2^{K−2}` forced by injectivity. Turns the census route's
   "automatic shadow = finite-modulus part" audit line into a theorem-shaped
   statement. Plus (F5b): the congruence/LTE supply zone is exactly height
   ≤ log₂d + 2 (pinnable-height exchange rate, exact) — the wall's geometry
   re-derived from the supply side.
7. **[angle 4, F3] The p-adic Adamczewski–Bugeaud digit line CONFIRMED**
   (the recorded unobtained trail): AB 2007 Ann. of Math. 165, §6
   "Transcendence of p-adic numbers" PRIMARY-READ pp. 560–565 — the p-adic
   subspace-based digit theorems exist in print; exact statements
   transcribed in the report.
8. **[angle 1, fields a–e] The published-shelf verdicts** (per-field nearest
   print + exact gap + design-freedom verdict): (a) Stewart-class — three
   fatal disqualifiers (count-vs-run factor C·log d/(1−c) → ∞; bottom-window
   non-transfer, exponent exponential in height; coefficient blowup), DEAD;
   (b) Furstenberg/Shmerkin/Wu + Lagarias mirror (primary-reads) — outputs
   are polynomial counts for fixed targets and exceptional-parameter
   dimensions, never diagonal shrinking-target statements; ineffectivity
   per se would NOT block schedulability (density-1 over d would suffice —
   recorded precisely); Lagarias Thm 1.2 tower-sparse construction is the
   standing caution; (c) Mauduit–Rivat class — |E| ≈ log N vs the field's
   open frontier N^{1/3}, different universe, DEAD; (d) subgroup exponential
   sums — segment length Θ(m) vs published floors q^δ, DEAD as
   equidistribution route (full-period structure exact and free); (e) the
   Bernstein–Lagarias conjugacy writes the demand's object as the inverse
   parity-vector map's native alphabet (formula primary-confirmed) — no
   print extracts window bounds; full-period census identity
   `#{d : residue < 2^A} = 2^{A−2}` exact (machine-checked).
9. **[angle 2, F6–F8] Closed lanes, kept as walls**: (F6) the pd/record
   condition transcribes to avoidance-only data (measure-light, no rent) —
   the hoped-for d_i-keyed floor does not exist in record structure; ghost
   admits it; (F7) the lift-dichotomy sieve on `w*` yields exactly 1
   bit/block (hopeless vs deficit) + one free corollary (no realizer orbit
   occupies a pure-tower value `2^d − 1` at interior run starts of
   all-gaps-1 stretches); (F8) escape (a) is a lawful uniformizer whose
   deficit term is the scheduled singleton = the lift-bit tail target.
10. **[probe, this seat] design_freedom_lever** (tmp/experiment/SUMMARY.md):
    Q1 zero failures at c ≤ 1/2 over d = 24..4000 both shapes; min margin
    0.8667 → 0.9969 deepening; W_max = 0 at c = 1/4; Q2b at c = 7/8, 9/10:
    1–2 base failures, design window W ≤ 5 recovers; adversarial 16-option
    greedy design cannot push margin below 0.725 over 30 blocks to
    d = 255K; zero-run excess over log₂d′ ≤ 12.9 bits. Survived-probe.

Convergences: leads 3 and 4 name the same missing p-adic lifting manuscript
from consumer and producer sides (independent agents). Leads 1 and 2 both
serve the demand-rate territory in the residue-bits currency from opposite
completions (forward 2-adic window / backward 3-adic window). Lead 8(b)'s
design-freedom analysis and lead 10's measurements agree independently.

## Angle manifest (this step's entire accounting)

- 01_successor_demand_digit_instrument — **completed** (report 42,683 B,
  01:39Z; agent ad4f53c3, opus).
- 02_di_keyed_sign_site — **completed after runtime retry** (report
  30,503 B, 01:39Z; original agent a69ff2e6 died mid-run ~19:03 local,
  runtime respawned as a95535c6, same brief/pins; report is the retry's).
- 03_af_2adic_transposition — **completed** (report 41,898 B, 01:21Z;
  agent a28d9576, opus).
- 04_kregular_mahler_automatic — **completed** (report 49,717 B, 01:31Z;
  agent a9955c58, opus).
- CUT-AT-PLAN: original history-conditional coset object (cut condition
  met-in-adjacent-form; the licensed re-pose IS angles 1–2's shape — plan
  record); queue rows 6 naive_boundary_dimension_method and 7
  wf_recurrent_stream_citations — NOT-EXECUTED (width 4 binding; ledger
  debt, queue order stands); SV 2007 + BV IJNT 2011 pulls — queued behind;
  records/extreme-value, S3 sturmian, znumber, one-variable Mahler — cuts
  stand per recorded conditions.
