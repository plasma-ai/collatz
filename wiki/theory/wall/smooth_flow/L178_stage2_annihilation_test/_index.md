---
name: theory/wall/smooth_flow/L178_stage2_annihilation_test
desc: |
  L178 (stage-2 annihilation test): the explicit quadratic
  slope-faithful deformation f_h* = f_C + h* sin^2(pi x) (exact
  dyadic Chebyshev coefficients n_k/2^40) has certified connection
  modulus osc(E_h*) <= 0.000249547, strictly below L171's certified
  floor for the undeformed map, in both unit conventions. The
  modulus is ANNIHILABLE -- interpolation decoration, not
  integer-data content; that smooth-level rigidity sees exactly
  sign(2^A - 3^m) and nothing more is interpretation, not
  certified. Proved; map: shortcut T via f_C.
tags: []
sources: []
id: L178
statement: |
  Map convention: the shortcut map T via Chamberland's entire
  extension f_C and its connection data on [-1, 0], as in
  [[theory/wall/smooth_flow/L171_connection_cocycle_nonconstant/_index|L171]]
  (the shared tools package fixes the integer map as collatz_t).
  Let h*(x) = sum_{k=0..2} (n_k / 2^40) T_k(2x + 1) in the shifted
  Chebyshev basis on [-1, 0], with the exact dyadic coefficients
  (n_0, n_1, n_2) = (-144658706413, -6973250902, -23341701541) --
  a quadratic polynomial -- and let
  f_h*(x) = f_C(x) + h*(x) sin^2(pi x) be the corresponding
  slope-faithful deformation (sin^2(pi x) has zeros of order
  exactly 2 on Z, so the deformation fixes every integer value and
  every integer slope of the extension). Then:
  (0) ADMISSIBILITY: f_h*(0) = 0, f_h*(-1) = -1, f_h*'(0) = 1/2,
  f_h*'(-1) = 3/2 exactly (symbolic double zeros), and, certified
  by interval arithmetic with exact rational endpoints, f_h*' > 0
  on [-1, 0] and f_h* > id on (-1, 0); so f_h* has the SAME exact
  connection data as f_C, its Koenigs clocks s0, s1 and cocycle
  E_h* = s0 - s1 are defined as in L171, and osc(E_h*) is its
  connection modulus. (a) ANNIHILATION BOUND, certified:
  osc(E_h*) <= 0.000249547 < 0.00398479854300 <= osc(E), the
  right-hand quantities being L171's certified floor for the
  undeformed cocycle E of f_C -- the deformed modulus sits below
  1/15 of the certified undeformed floor. (b) BOTH UNIT
  CONVENTIONS: in anchored repelling log-multiplier units, for
  every basepoint choice, sup |E_A[h*]| <= log(3/2) osc(E_h*)
  <= 0.000101183 < 0.00159649715182 <= sup |E_A|, the right-hand
  bound being L171's certified positive pin for the undeformed map;
  and independently of any anchoring convention the comparison (a)
  reads the same canonical invariant osc across the two maps.
  (c) VERDICT: a slope-faithful deformation drives the connection
  modulus strictly below the certified floor, so the modulus is
  ANNIHILABLE within the slope-faithful class -- interpolation
  decoration, not an invariant of the integer data. The
  connection modulus on [-1, 0] is thereby dead as integer-data
  content, and any route that would mine the connection modulus
  for residue data beyond sign(2^A - 3^m) (in particular a
  Baker-bridge residue branch) is closed at this criterion.
  INTERPRETATION, not certified: with the Koenigs collapse of local
  data to the multipliers, this reads as smooth-level rigidity of
  slope-faithful extensions seeing exactly sign(2^A - 3^m) and
  nothing more; the "nothing more" rests on the connection modulus
  being the only semi-global candidate, an enumeration _proof.md
  section (c) argues but does not prove. SCOPE FENCE (per
  [[theory/wall/smooth_flow/L177_flow_embedding_criterion/_index|L177]]):
  osc(E_h*) <= U with U > 0 leaves the sign of osc(E_h*) undecided
  -- embeddability of f_h* itself is neither claimed nor needed;
  and nothing here weakens L171 or L177's corollary: f_C itself
  retains its certified positive modulus and admits no
  interpolating semiflow. [map: shortcut T via the Chamberland
  extension f_C]
status: proved
tier: 0
depends_on:
  - L171
  - L177
created: 2026-07-23T22:50:00Z
updated: 2026-10-07T22:43:31Z
---

# theory/wall/smooth_flow/L178_stage2_annihilation_test

[[theory/wall/smooth_flow/_index|..]]

[[theory/wall/smooth_flow/L178_stage2_annihilation_test/_proof|_proof]]: Proof of L178: exact admissibility algebra for the quadratic
slope-faithful deformation f_h*; the protocol that chose h*
(projection of an exact annihilating field onto quadratic
Chebyshev truncations -- context only, no float enters the
certificate); and the certificate: certified preconditions and
clock-derivative tail lemmas, a mean-value adaptive box cover of
one s0-period, and exact-rational comparisons against the frozen
quotable, the stage-1 floor, and the anchored-unit pin.

[[theory/wall/smooth_flow/L178_stage2_annihilation_test/evidence/_index|evidence/]]: Machine evidence for L178: exact admissibility identities,
certified preconditions for f_h*, the h = 0 stage-1 regression,
clock smokes, and the kill cover (adaptive mean-value box
enclosures of E_h* over one s0-period) deciding the frozen
quotables by exact rational comparisons.

***

**Significance.** The family-closing kill. L171 certifies that the
connection cocycle of Chamberland's extension is non-constant --
the extension carries a genuine semi-global analytic invariant
beyond the multiplier family -- and
[[theory/wall/smooth_flow/L177_flow_embedding_criterion/_index|L177]]
converts that number into structure: f_C admits no interpolating
semiflow. What remained undecided between those two pages is the
STATUS of the invariant: is the connection modulus integer-data
content (something the integer orbit data forces on every
slope-faithful extension, hence a possible mine for new arithmetic
obstructions), or decoration of the particular interpolation f_C?
This page decides it by exhibiting one explicit slope-faithful
deformation -- quadratic, with exact dyadic coefficients -- whose
certified modulus sits strictly below the certified undeformed
floor, in both unit conventions. A quantity that a slope-faithful
deformation can push below the floor is not pinned by the integer
data; the modulus is annihilable, and the only
interpolation-independent smooth data at the integer fixed points
remains the multiplier family, i.e. the exponent data 2^A vs 3^m
itself. That closes the smooth-rigidity family as framed here: local
data collapses to multipliers (Koenigs), multipliers transport the
sign of 2^A - 3^m verbatim, and the one produced semi-global
invariant is certified deformable below its own floor -- nothing is
left for a residue-refinement or Baker-bridge branch to consume from
the connection modulus. The reading that Archimedean smooth rigidity
of slope-faithful extensions sees exactly sign(2^A - 3^m) and nothing
more is interpretation, not certified: it rests on the connection
modulus being the only semi-global candidate, which _proof.md
section (c) argues but does not prove.

**Conventions.** Clocks, cocycle, oscillation, and the anchored
form E_A as on the
[[theory/wall/smooth_flow/L171_connection_cocycle_nonconstant/_index|L171]]
page, applied verbatim to f_h* (admissibility (0) puts f_h* in the
same hypothesis class, with the same exact endpoint and multiplier
data). The shifted Chebyshev basis is T_k(2x + 1), the Chebyshev
polynomials of the first kind in the affine variable t = 2x + 1
carrying [-1, 0] onto [-1, 1]; h* is the exact dyadic polynomial
h*(x) = (n_0 - n_2)/2^40 + (n_1/2^40) t + (2 n_2 / 2^40) t^2 in
that variable. The deformation class is h sin^2(pi x) with h
entire: every member fixes f_C's integer values and integer slopes
exactly.

**Scope.** The kill criterion consumed here is one-sided by design: it asks for
ONE certified point of the slope-faithful family below the certified stage-1
floor, and h* is that point. The bound (a) is an upper enclosure of the deformed
modulus, not its value; no claim is made that osc(E_h*) is small-optimal within
the family, and none is needed. The fence of L177 applies: (a) does not decide
whether f_h* itself embeds in a flow (osc = 0 is not claimed). The natural
strengthening -- that the infimum of osc(E[f_h]) over the slope-faithful
deformation family is exactly 0 -- is stated and deliberately not claimed; it is
the family's open door
([[research/wall/smooth_flow/stage2_annihilation_test_l178/doors/continuity_lemma_strengthening/_index|continuity_lemma_strengthening]]).
Nothing on this page is leverage on the Collatz question itself: it is the
definitive closure of what smooth flow-rigidity of slope-faithful extensions can
see, recorded for the family by the chapter
([[theory/wall/smooth_flow/_index|smooth_flow]]).

**Verification.** `evidence/main.py` re-proves the full
certificate on the shared harness in exact rational arithmetic on
the same interval layer as L171's evidence: the exact endpoint
identities of (0) (symbolic double zeros), the certified open
preconditions for f_h* (subdivided mean-value bounds), a
regression leg (the h = 0 instance of the parametric machinery
reproduces L171's certified pin enclosures), the clock
functional-equation smokes for f_h*, and the kill itself: an
adaptive interval box cover of one full s0-period
[-1/2, f_h*(-1/2)] with per-box mean-value enclosures of E_h*
(certified clock-derivative enclosures via explicit multiplicative
tail-factor lemmas, _proof.md), the cover bound U computed as an
exact Fraction max/min over boxes, the statement's frozen quotable
0.000249547 PROVEN >= U by exact comparison, and the floor and
anchored-unit comparisons (a), (b) as exact endpoint comparisons
against L171's frozen quotables. Both modes run the complete
certificate including the cover; full mode re-runs it at raised
working precision and tighter stop radii.

**Area frame.** [[theory/wall/_index|The wall chapter frames the
annihilation test as the smooth-flow family's closing brick: the
connection modulus deforms below its own floor, read (as
interpretation, not certified) as smooth rigidity of slope-faithful
extensions seeing exactly sign(2^A - 3^m)]].

**Standing.** Proved (see [_proof.md](_proof.md)); the proof is the
certificate, plus the exact algebra of (0) and the framing of (c).
Machine evidence green in quick and full modes (runtimes on the
evidence page). The constructive protocol that CHOSE h* (projection
of an exact annihilating vector field onto quadratic truncations)
is recorded in _proof.md for comprehension; none of its numerics
enters the certificate -- the theorem consumes only the frozen
exact dyadic coefficients. On 2026-10-07 the statement's verdict (c) was
corrected from asserting "smooth-level rigidity of slope-faithful extensions
sees exactly sign(2^A - 3^m) and nothing more" to the certified "the
connection modulus on [-1, 0] is not integer-data content", with the
"nothing more" sentence marked as interpretation: the certificate proves
only that this modulus deforms below L171's floor, and the enumeration of
candidate invariants in _proof.md section (c) is framing (_proof.md "What
is and is not claimed" certifies (0), (a), (b) only); this weakens (c).

## Roadmap

- [x] The kill proved: the explicit quadratic slope-faithful
  deformation f_h* certified at osc(E_h*) <= 0.000249547, strictly
  below L171's floor in both unit conventions -- the connection
  modulus is annihilable, interpolation decoration rather than
  integer-data content.
- [x] Machine evidence green in quick and full modes; the proof is
  the certificate, with the h = 0 regression reproducing L171's pin
  enclosures.
- [x] Recorded at tier 0 by the author.
- [ ]
  [[research/wall/smooth_flow/stage2_annihilation_test_l178/doors/continuity_lemma_strengthening/_index|continuity_lemma_strengthening]]
  -- the family's open door: inf over the slope-faithful deformation family of
  osc(E[f_h]) = 0, stated and deliberately not claimed.

**Next:**

1. The strengthening door: certify higher-degree Chebyshev
   truncations of the exact annihilator (the door records their
   moduli decaying geometrically in the degree) toward inf = 0.
2. Independent fresh-context verification of the family trio -- the
   kill is the smooth-flow chapter's closing verdict and stands at
   author grade.

## Research

Approaches and exploratory work concerning L178 are collected in
[[research/wall/smooth_flow/stage2_annihilation_test_l178/_index|its research collection]].
