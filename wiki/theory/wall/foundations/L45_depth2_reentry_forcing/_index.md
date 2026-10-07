---
name: theory/wall/foundations/L45_depth2_reentry_forcing
desc: |
  L45 (depth-2 re-entry forcing): in the (v,t) frame, the exact
  drop identity (t >= 2 iff v = 1) and halving-budget identity
  give, on every divergent positive charter orbit, liminf share of
  t >= 2 odd steps >= log2(4/3); depth >= 3 is NOT density-forced —
  inhabited witness (10100)^inf, the itinerary of -5, shadowed by
  n = 27. Sign-blind throughout; sharp as a density bound (L44's
  marginal stratum). Proved; map: C, shortcut T in the drop
  identity.
tags: []
sources: []
id: L45
statement: |
  C is the charter map and T the shortcut map (the shared tools
  package fixes the definitions). The (v,t) frame: for odd n put
  t(n) = v_2(n + 1) (the trailing-ones run of n in binary) and
  v(n) = v_2(3n + 1); in the C-itinerary an odd step is a symbol 1
  followed by exactly v(n) symbols 0. Let (n_k) be a divergent
  positive C-orbit (unbounded; equivalently not eventually
  periodic, L29). For a cut K write O_K for the number of odd steps
  among steps 0..K-1, O_K^{t>=2} for the number of those whose
  value n has t(n) >= 2 (equivalently n = 3 mod 4), and e_K for the
  number of even steps. (i) DROP IDENTITY (exact, all odd n): if
  t(n) = tau >= 2 then v(n) = 1 and t(T(n)) = tau - 1; if
  t(n) = 1 (n = 1 mod 4) then v(n) >= 2. So t >= 2 steps are
  exactly the v = 1 ("deterministic spine") steps and t = 1 steps
  exactly the v >= 2 ("branching") steps. (ii) HALVING BUDGET
  (exact identity): e_K = I_K + P_K + sum of v_j over the completed
  odd blocks before the cut, where I_K is the initial even run read
  cut-relatively within the length-K prefix (a cut inside the
  initial run gives I_K = K) and P_K in [0, v_last) is the partial
  run of the at most one block open at the cut; hence the pointwise
  inequality e_K >= 2 O_K - O_K^{t>=2} - 2 for every K. (iii)
  DEPTH-2 FORCING: liminf_{K -> inf} O_K^{t>=2}/O_K >= log2(4/3)
  = 2 - log2(3) = 0.41504...; equivalently the limsup share of
  branching (v >= 2) odd steps is at most log2(3/2) = 0.58496....
  (iv) DEPTH >= 3 IS NOT DENSITY-FORCED: no statement whose only
  hypotheses are (a) golden-mean admissibility of the itinerary,
  (b) the divergence density window of L31, and (c) the depth-2
  bound (iii), can force a positive liminf share of odd steps with
  t >= 3. Witness: the periodic word w = (10100)^inf satisfies
  (a)-(c) with room to spare (prefix density -> 2/5, and
  log2/log6 < 2/5 < 1/2 exactly: 36 > 32 and 4 < 5), yet its
  realization has depth-3 share ZERO. The witness is inhabited: w
  is the exact C-itinerary of the 2-adic periodic point -5 (cycle
  -5 -> -14 -> -7 -> -20 -> -10 -> -5, odd t-values {2, 1}), and
  every finite prefix of w is realized by positive integers (the
  length-d prefix by the residue class of -5 mod 2^{E+1}, E = zeros
  among the first d - 1 symbols; n = 27 = -5 mod 32 follows the
  first period: 27 -> 82 -> 41 -> 124 -> 62 -> 31). (v)
  SIGN-BLINDNESS: (i)-(iv) are invariant under the 3n-1 mirror
  (negation conjugacy: N(x) = -x conjugates the 3n+1 charter
  dynamics to the 3n-1 charter dynamics branch-by-branch, carrying
  t and v across; the witness maps to the positive
  {5, 14, 7, 20, 10} cycle of 3n-1). The +1-specific integrality of
  the wall is consumed nowhere in this claim: any depth >= 3
  forcing must consume non-density inputs (integrality, positivity,
  growth) [map: C; shortcut T named in the drop identity]
status: proved
tier: 0
depends_on: [L30, L31, L44]
created: 2026-07-23T22:00:00Z
updated: 2026-10-07T21:09:14Z
---

# theory/wall/foundations/L45_depth2_reentry_forcing

[[theory/wall/foundations/_index|..]]

[[theory/wall/foundations/L45_depth2_reentry_forcing/_proof|_proof]]: Proof of L45 (depth-2 re-entry forcing): (i) by 2-adic valuation
arithmetic on 3n + 1 = 3(n + 1) - 2, (ii) by the block
decomposition of the itinerary, (iii) by combining (ii) with
L31's density window under full liminf bookkeeping, (iv) by the
inhabited witness (10100)^inf = itinerary of -5 with its positive
shadows, (v) by negation conjugacy.

[[theory/wall/foundations/L45_depth2_reentry_forcing/evidence/_index|evidence/]]: Machine evidence for L45: the drop identity exhaustively over odd
n plus structured large instances, the halving-budget identity
and inequality at every cut with the sharp -2 slack, the
(10100)^inf witness package (the -5 cycle, the n = 27 shadow, the
prefix-count formula), the integer certificates with the
log2(4/3) five-digit bracket, and the negation-conjugacy
transfer.

***

**Significance.** The first depth-quantified re-entry constraint on
divergent orbits: at least a log2(4/3) share of the odd steps must
carry trailing-ones depth t >= 2 — a divergent orbit cannot live on
branching (v >= 2) steps alone; it must keep re-entering the
deterministic spine. The mechanism is a pure exchange rate: the drop
identity (i) says depth pays for determinism (t >= 2 forces v = 1)
while shallow steps buy halvings (t = 1 forces v >= 2), and the
halving budget (ii) prices the itinerary's even steps against
[[theory/wall/foundations/L31_divergent_boundary_conditions/_index|L31]]'s density
window. Clause (iv) is the claim's own wall: the bound is a density
theorem, and density theorems stop exactly here — an inhabited
periodic witness satisfies every density hypothesis with depth-3
share zero. The bound is moreover sharp as a density bound:
[[theory/wall/foundations/L44_obstruction_stratification/_index|L44]]'s marginal
Sturmian stratum attains log2(4/3) exactly at the word level, so no
argument from these hypotheses can even raise the constant.

**Conventions.** C and T are the charter and shortcut maps; the
shared `tools` package fixes the definitions (`collatz_c`,
`collatz_t`). Itineraries are golden-mean per
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]]; densities and the
divergence window are
[[theory/wall/foundations/L31_divergent_boundary_conditions/_index|L31]]'s. The
constants appear only through exact integer comparisons
(log2(4/3) >= p/q iff 4^q >= 3^q 2^p; the witness certificates are
36 > 32, 4 < 5, 9 >= 8). At the sharper level-1 marginal words of
L44 the window-interior t-alphabet is {1, 2} (the closed-factor
box), so the depth-2 share there is carried entirely by t = 2 steps
— the extremal configuration this claim's bound is tight against.

**Scope.** Sign-blind by design, and stated so (clause (v)): every
identity and bound here survives the 3n-1 mirror, which carries
nontrivial cycles — so nothing in this claim can, by itself, separate
3n+1 from its twin, and it constrains divergent orbits without
excluding them. It is boundary-condition work: it narrows where
a divergent orbit could live, and its own clause (iv) proves that
narrowing further requires non-density inputs. Statements (iii)-(iv)
bear on divergence only; cycles are untouched.

**Area frame.** [[theory/wall/_index|The wall chapter frames this claim as
a boundary-condition brick on its shift-side face: the depth-2
share is what density hypotheses do force, and clause (iv) is the
wall stated from inside — an inhabited witness proving that any
depth-3 forcing must consume non-density inputs (integrality,
positivity, growth), never density alone]].

**Standing.** Proved (see
[[theory/wall/foundations/L45_depth2_reentry_forcing/_proof|_proof]]); depends on
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]] (conjugacy and
cylinders, used for the witness's uniqueness and inhabitation),
[[theory/wall/foundations/L31_divergent_boundary_conditions/_index|L31]] (density
window, the (iii) input), and
[[theory/wall/foundations/L44_obstruction_stratification/_index|L44]] (the sharpness
stratum). One door is walled:
[[research/wall/foundations/depth2_reentry_forcing_l45/doors/depth3_forcing_cost/_index|depth3_forcing_cost]]
— what a depth >= 3 forcing must consume — bricked by this claim's own witness.
Machine evidence green in quick and full modes: the drop identity exhaustively
over odd n, the halving-budget identity and inequality at every cut of
exhaustive and structured starters, the witness cycle with its shadow and
prefix-count formula, the integer certificates including the log2(4/3) decimal
bracket, and the negation-conjugacy transfer. The sharpness rider is
[[theory/wall/foundations/L44_obstruction_stratification/_index|L44]]'s theorem, not
this claim's: consumers of the sharpness constant cite L44 directly, while
clauses (i)-(v) stand on L30 and L31 alone. Recorded by its author (tier 0).
This card describes a fresh-context refutation review that re-derived clauses
(i)-(v) against the proof (consuming only L30 and L31), re-ran the evidence
green with slack-shift and certificate-corrupt mutants both caught — the harness
pins the exact -2 calibration, not just its direction — and pressed three attack
legs without refutation: a drop-budget leg checking the drop identity
exhaustively to 2 x 10^6 with deep descents from 2^tau m - 1 (tau up to 257) and
the budget identity and inequality at every cut of ~4160 adversarial starters
with minimum slack 0 attained (so the -2 is calibrated and a -1 strengthening is
refuted on witnesses); a witness-mirror leg certifying cylinder inhabitation to
depth 25 with tight-modulus sibling deviation and the two-sided mirror transfer
to 10^5; and an original greedy schedule adversary that minimizes the deep share
under L31's density edge and converges to log2(4/3) on the nose (1/1000 bracket,
never below), with the edge mutated to 38/100 dropping the achievable share to
exactly 7/19 — the constant tracks the edge with zero conversion slack — and the
v = 3 variant forced strictly above the bound. The layering with L44 is acyclic
from both ends: this proof consumes L44 nowhere. No record of that review
(revision, scope, verdict, grade) is retained under `evidence/verify/`, so it
confers no tier. On 2026-10-07 the statement's clause (iv) residue class was
corrected from "-5 mod 2^{E+1}" with E undefined to the length-d prefix's class
"-5 mod 2^{E+1}, E = zeros among the first d - 1 symbols", the definition the
proof's (iv) uses.

## Roadmap

- [x] Proved: the drop identity, the halving budget with the
  calibrated -2 slack, depth-2 forcing at liminf share log2(4/3),
  the inhabited witness (10100)^inf with its positive shadows, and
  sign-blindness.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The review
  described in Standing has none.
- [x] The one door,
  [[research/wall/foundations/depth2_reentry_forcing_l45/doors/depth3_forcing_cost/_index|depth3_forcing_cost]],
  is walled by the claim's own clause (iv), with the reopening condition stated
  there (a successor must consume integrality, positivity, or growth).

Nothing mathematical is open; the bound is sharp as a density theorem,
and clause (iv) prices any further narrowing to non-density inputs.

## Research

Approaches and exploratory work concerning L45 are collected in
[[research/wall/foundations/depth2_reentry_forcing_l45/_index|its research collection]].
