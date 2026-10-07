---
name: theory/wall/smooth_flow/L177_flow_embedding_criterion
desc: |
  L177 (flow-embedding criterion): for any real-analytic f on
  [-1, 0] with the connection data (endpoints fixed, multipliers
  exactly 1/2 at 0 and 3/2 at -1, f' > 0, f > id inside), the
  connection cocycle E = s0 - s1 is constant iff f embeds in a
  real-analytic multiplier-faithful flow iff f embeds in a merely
  endpoint-differentiable interpolating semiflow. Corollary with
  L171's certified floor: Chamberland's f_C admits NO interpolating
  semiflow. Proved; map: shortcut T via f_C.
tags: []
sources: []
id: L177
statement: |
  Map convention: the shortcut map T via Chamberland's entire
  extension f_C as in
  [[theory/wall/smooth_flow/L171_connection_cocycle_nonconstant/_index|L171]]
  (the shared tools package fixes the integer map as collatz_t); the
  theorem itself is stated for an arbitrary map with the connection
  data. Let f: [-1, 0] -> [-1, 0] be real analytic with f(0) = 0,
  f(-1) = -1, f'(0) = 1/2, f'(-1) = 3/2, f' > 0 on [-1, 0], and
  f(x) > x on (-1, 0). Let phi_0 (Koenigs linearizer at 0,
  phi_0'(0) = 1) and phi_1 (Koenigs linearizer at -1,
  phi_1'(-1) = 1) be the canonical linearizations, and on (-1, 0)
  set s0 = log(-phi_0)/log(1/2), s1 = log(phi_1)/log(3/2), and
  E = s0 - s1 (the connection cocycle). THE CRITERION -- the
  following are equivalent: (1) E is constant on (-1, 0).
  (2) STRONG EMBEDDING: f embeds in a flow (F^t)_{t in R} of
  self-maps of [-1, 0] -- F^0 = id, F^{s+t} = F^s o F^t, F^1 = f --
  with each F^t real analytic on [-1, 0], (t, x) jointly
  continuous, F^t(0) = 0, F^t(-1) = -1, and the exact multiplier
  laws (F^t)'(0) = 2^(-t), (F^t)'(-1) = (3/2)^t.
  (3) WEAK EMBEDDING: there is a family (F^t)_{t >= 0} of self-maps
  of [-1, 0] with (i) F^0 = id, F^{s+t} = F^s o F^t, F^1 = f;
  (ii) F^t(0) = 0 and F^t(-1) = -1 for every t, each F^t having
  nonzero one-sided derivatives at 0 and at -1; (iii) for at least
  one basepoint x_0 in (-1, 0) the orbit map t -> F^t(x_0) is
  continuous on [0, 1]. No joint continuity, no monotonicity, no
  interior regularity, and no multiplier values are assumed in (3).
  COROLLARY: f_C satisfies the hypotheses, and by the certified
  floor of L171 its cocycle has osc(E) >= 0.00398479854300 >
  3.984e-3 > 0; hence E is not constant and f_C admits no
  interpolating semiflow, even in the weak class (3) -- in
  particular no C^1-at-the-endpoints flow embedding of the
  connection. SCOPE FENCE: the criterion applies verbatim to any
  slope-faithful deformation f_h = f_C + h sin^2(pi x) whose
  preconditions (f_h' > 0, f_h > id inside) are certified -- the
  endpoint values and multipliers are exact for every h -- and
  converts osc(E_h) = 0 into analytic flowability of f_h; but a
  certified SMALLNESS osc(E_h) <= U with U > 0 decides nothing
  about embeddability of f_h itself, and is not claimed to. [map:
  shortcut T via the Chamberland extension f_C]
status: proved
tier: 0
depends_on:
  - L171
created: 2026-07-23T22:40:00Z
updated: 2026-10-07T20:11:40Z
---

# theory/wall/smooth_flow/L177_flow_embedding_criterion

[[theory/wall/smooth_flow/_index|..]]

[[theory/wall/smooth_flow/L177_flow_embedding_criterion/_proof|_proof]]: Proof of L177: commuting-map rigidity at the two hyperbolic
endpoints (Lemmas A and B, self-contained) forces every semiflow
member to shift both Koenigs clocks by constants; rational
additivity plus one continuous orbit map forces E constant
((3) => (1)); conversely a constant E makes the s0-flow analytic
and multiplier-faithful at both ends via the Koenigs germ
((1) => (2)); (2) => (3) is a restriction. Corollary by L171's
certified floor.

[[theory/wall/smooth_flow/L177_flow_embedding_criterion/evidence/_index|evidence/]]: Machine evidence for L177: exact endpoint identities and certified
open preconditions of the hypothesis class for f_C, the
commuting-iterate instances of the rigidity lemmas (clock shift
laws for G = f^k, k = 1..3), the certified canonical-interpolation
failure between the pins, and the corollary's consumed floor
re-proven from scratch. Green: quick ~21 s (15 checks), full
~2 min (27 checks, raised precision).

***

**Significance.** The conversion theorem of the smooth-flow family:
it turns the certified number of
[[theory/wall/smooth_flow/L171_connection_cocycle_nonconstant/_index|L171]]
(osc(E) > 3.984e-3) into a structural non-existence statement --
Chamberland's extension admits no interpolating semiflow at all, not
even one asking only for endpoint fixing, nonzero one-sided endpoint
derivatives, and a single continuous orbit map. The equivalence
identifies E as the complete, basepoint-free, normalization-free
obstruction to interpolating the discrete dynamics of the connection
by continuous time. Its weight comes from where such an invariant
can live at all: at a single hyperbolic fixed point there is never
an obstruction -- the Koenigs linearizer embeds any analytic germ in
the canonical local semiflow phi^(-1)(lambda^t phi), so local smooth
data reduces to the multiplier alone, and for slope-faithful
extensions of integer cycle data the multipliers are the exponent
data: a return map with multiplier 3^m/2^p flows forward on a
neighborhood exactly when the multiplier is attracting, i.e.
exactly when 2^p > 3^m -- cycle-level embeddability is a faithful
transport of the sign of 2^p - 3^m, no more. The first place a
smooth invariant can exceed the multiplier family is a heteroclinic
interval joining TWO fixed points, where the two canonical local
clocks must be compared globally; E is that comparison, and this
criterion proves it is exactly the embedding obstruction. L171 shows
the obstruction is nonzero for f_C;
[[theory/wall/smooth_flow/L178_stage2_annihilation_test/_index|L178]] shows
it is annihilable within the slope-faithful class -- together: the
one genuinely semi-global smooth invariant of the extension is
interpolation decoration, and smooth-level rigidity retains exactly
the sign data.

**Conventions.** Clocks and cocycle as on the
[[theory/wall/smooth_flow/L171_connection_cocycle_nonconstant/_index|L171]]
page: both Koenigs linearizers are normalized to unit derivative at
their fixed points, each clock satisfies s(f(x)) = s(x) + 1, E is
f-invariant, and osc(E) is basepoint- and normalization-free. The
hypothesis class fixes the exact connection data of the extension:
endpoint values and multipliers are those of the integer fixed
points 0 and -1 of T (even branch, multiplier 1/2; odd branch,
multiplier 3/2). "Interpolating semiflow" always means class (3):
the strictly weaker of the two embedding notions, with no assumed
regularity beyond (i)-(iii).

**Scope.** The theorem is an equivalence for the whole hypothesis
class, not a statement about f_C alone; f_C and the certified
deformation members enter through their certified preconditions.
The corollary consumes exactly one certified input -- L171's floor
-- and nothing else about f_C. The fence in the statement is sharp
on both sides: osc(E_h) = 0 for a certified family member would
mean f_h embeds in a real-analytic multiplier-faithful flow (that
is what makes the annihilation program of
[[theory/wall/smooth_flow/L178_stage2_annihilation_test/_index|L178]]
meaningful), while a certified positive-but-small oscillation
leaves embeddability of the deformed map itself undecided -- the
family's kill verdict concerns deformability of the modulus, never
embeddability of the deformed map. Nothing on this page bears on
the Collatz question directly: the criterion is rigidity
bookkeeping for one canonical extension class, and the family
chapter ([[theory/wall/smooth_flow/_index|smooth_flow]]) records what the
kill makes of it.

**Verification.** `evidence/main.py` machine-checks everything in
the statement that is checkable: the hypothesis-class membership of
f_C -- the exact endpoint identities f_C(0) = 0, f_C(-1) = -1,
f_C'(0) = 1/2, f_C'(-1) = 3/2 (exact rational identities through
the four symbolic trigonometric inputs) and the certified
preconditions inf f_C' >= 0.303 and f_C > id inside -- the
commuting-iterate instances of the rigidity lemmas (the clock shift
laws s0(f^k(x)) = s0(x) + k and s1(f^k(x)) = s1(x) + k, the
conclusions of Lemmas A/B at the commuting maps G = f^k with
multipliers 2^(-k), (3/2)^k, as certified enclosure checks), the
mechanism of the corollary (the canonical s0-interpolation advances
the two clocks by certifiably DIFFERENT amounts between the L171
pins -- the multiplier-faithfulness failure the criterion predicts
from osc(E) > 0), and the corollary's consumed floor re-proven from
scratch: E(X_HI) - E(X_LO) >= 0.00398479854300 > 0 as an exact
endpoint comparison of fresh certified enclosures on the same
interval layer as L171's evidence.

**Area frame.** [[theory/wall/_index|The wall chapter frames the criterion
as the smooth-flow family's conversion brick: constancy of the
connection cocycle is exactly flow-embeddability, so L171's floor
kills every interpolating semiflow for f_C]].

**Standing.** Proved (see [_proof.md](_proof.md)); the equivalence is
exact mathematics with one classical citation (Koenigs
linearization), whose analytic extension of the linearizers is used
only in direction (1) => (2); the proof's preliminaries also cite it
for the existence of the two clocks of a general member of the
class, which for f_C L171's tail lemmas re-prove. Machine evidence
green in quick (~21 s) and full (~2 min) modes. The corollary's
dependency chain is mechanical: this criterion plus L171's certified
floor.

## Roadmap

- [x] The criterion proved as an equivalence for the whole
  hypothesis class ((1) iff (2) iff (3)), with one classical
  citation (Koenigs): the clocks' existence for a general member,
  and their analytic extension only in the (1) => (2) direction.
- [x] Corollary delivered: f_C admits no interpolating semiflow,
  even in the weak class (3), consuming exactly L171's certified
  floor; machine evidence green in quick and full modes with the
  floor re-proven from scratch.
- [x] Recorded at tier 0 by the author.

Closed -- nothing open; the equivalence is exact mathematics, the
scope fence is stated in-claim, and the only consumed input is
L171's certified floor.
