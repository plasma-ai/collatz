---
name: theory/wall/smooth_flow/L171_connection_cocycle_nonconstant
desc: |
  L171 (connection cocycle non-constant): on Chamberland's extension
  f_C of the shortcut map T, on the heteroclinic interval [-1, 0]
  (multipliers exactly 1/2 at 0, 3/2 at -1), the connection cocycle
  E = s0 - s1 of the two Koenigs clocks is NOT constant: certified
  osc(E) >= 0.00398479854300 > 3.984e-3 (time units), with the strict
  dip chain E(X_LO) < E(-1/2) < E(X_HI) putting both signs on the
  anchored modulus. Proved; map: shortcut T via f_C.
tags: []
sources: []
id: L171
statement: |
  Map convention: the shortcut map T (T(n) = (3n+1)/2 for odd n,
  n/2 for even; the shared tools package fixes the definition as
  collatz_t). Chamberland's entire extension
  f_C(x) = x + 1/4 - ((2x+1)/4) cos(pi x) satisfies f_C(n) = T(n)
  for every integer n. On [-1, 0] it restricts to an increasing
  real-analytic diffeomorphism fixing exactly the endpoints, with
  multipliers exactly f_C'(0) = 1/2 (attracting) and f_C'(-1) = 3/2
  (repelling) -- the canonical heteroclinic connection between two
  integer fixed points of the extension. Let phi_0 (Koenigs
  linearizer at 0, phi_0'(0) = 1) and phi_1 (Koenigs linearizer at
  -1, phi_1'(-1) = 1) be the canonical linearizations, and let
  s0 = log(-phi_0)/log(1/2) and s1 = log(phi_1)/log(3/2) be the two
  end clocks on (-1, 0), each satisfying s(f_C(x)) = s(x) + 1. The connection cocycle is
  E = s0 - s1, an f_C-invariant continuous function on (-1, 0);
  osc(E) = sup E - inf E is the basepoint-free, normalization-free
  flow obstruction (E is constant iff the two canonical end flows
  agree). Then, all by certified interval arithmetic with exact
  rational interval endpoints, at the exact dyadic pins
  X_HI = -8451/32768 and X_LO = -201409/524288 and the basepoint
  -1/2: (i) PRECONDITIONS: f_C' >= 0.303 > 0 on [-1, 0], and
  f_C(x) > x on (-1, 0), so f_C has no interior fixed points and
  both clocks are defined on all of (-1, 0). (ii) FLOOR: osc(E) >=
  E(X_HI) - E(X_LO) >= 0.00398479854300 > 3.984e-3 > 0 (time
  units): E is NOT constant -- the two canonical end clocks of the
  connection disagree by a fixed positive amount. (iii) DIP CHAIN
  (both signs): E(X_LO) < E(-1/2) < E(X_HI) strictly, with
  certified margins E(-1/2) - E(X_LO) >= 0.00393744645322 >
  3.93e-3 and E(X_HI) - E(-1/2) >= 0.0000473520897855 > 4.7e-5;
  equivalently the anchored modulus in repelling log-multiplier
  units, E_A(x) = log(3/2) (E(-1/2) - E(x)), takes both signs:
  E_A(X_LO) >= 0.00159649715182 > 0 and
  E_A(X_HI) <= -0.0000191996202040 < 0. [map: shortcut T via the
  Chamberland extension f_C]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T22:30:00Z
updated: 2026-10-07T19:56:39Z
---

# theory/wall/smooth_flow/L171_connection_cocycle_nonconstant

[[theory/wall/smooth_flow/_index|..]]

[[theory/wall/smooth_flow/L171_connection_cocycle_nonconstant/_proof|_proof]]: Proof of L171: existence of both Koenigs clocks by telescoped
limits with explicit quadratic tail lemmas on the end segments;
preconditions by the three-zone certificate; the floor and dip
chain by certified interval enclosures of E at three exact dyadic
pins, decided as strict exact-rational endpoint comparisons.

[[theory/wall/smooth_flow/L171_connection_cocycle_nonconstant/evidence/_index|evidence/]]: Machine evidence for L171: the integer-agreement identity f_C = T
on Z, the certified preconditions (inf f_C' >= 0.303, the
three-zone f_C > id certificate), the end-segment tail constants,
the clock enclosures at the three exact dyadic pins with the
functional-equation smokes, and the frozen floor / dip-chain /
both-signs comparisons as exact-rational endpoint checks.

***

**Significance.** The floor certificate of the smooth-flow family: it produces
the one semi-global smooth invariant of the extension data that the local
collapse does not already cap, and proves it nonzero. Local analytic data at
hyperbolic fixed points collapses to the multiplier alone (Koenigs), and for
slope-faithful entire extensions of integer orbit data the multipliers are
pinned to the integer data itself -- so every LOCAL smooth invariant of an
extension is a re-encoding of the exponent data 2^A vs 3^m. The connection
cocycle E lives one level up: it compares the two canonical local clocks ACROSS
the heteroclinic interval, and no local collapse decides it. This page certifies
osc(E) > 3.984e-3 for Chamberland's f_C: the two end flows genuinely disagree,
so the extension carries a nonzero connection modulus -- a real analytic
invariant beyond the multiplier family. What that invariant is worth is decided
by the rest of the family:
[[theory/wall/smooth_flow/L177_flow_embedding_criterion/_index|L177]] converts osc(E) >
0 into the non-existence of any interpolating semiflow for f_C, and
[[theory/wall/smooth_flow/L178_stage2_annihilation_test/_index|L178]] shows the modulus
is annihilable by a slope-faithful deformation -- interpolation decoration, not
integer-data content.

**Literature.** [[../library/chamberland_1996_continuous_extension_real_line/extension_definition|Chamberland's
unnumbered extension definition]] (held-copy printed/PDF pages 1–2) supplies
attribution for the formula f_C. The definition and map/domain conventions
are claims checked; source proofs are not verified. The abstract uses
T: Z -> Z, while the introduction explicitly states agreement on positive
integers. The formula, agreement for every integer, and every analytic fact
used here are re-derived and machine-checked on this page; the source
citation is not a proof dependency.

**Conventions.** The interval is \[-1, 0\]: the heteroclinic connection of the
extension between the integer fixed points 0 (of T: 0 -> 0 through the even
branch, multiplier 1/2) and -1 (of T: -1 -> -1 through the odd branch,
multiplier 3/2). Both Koenigs clocks are normalized by unit derivative of the
linearizer at the fixed point; each clock is an analytic increasing bijection of
(-1, 0) onto R with s(f_C(x)) = s(x) + 1, so E = s0 - s1 is f_C-invariant and
hence 1-periodic in either clock; osc(E) does not depend on any basepoint or
normalization choice. The anchored form E_A(x) = log(3/2)(E(-1/2) - E(x)) reads
the same disagreement in the repelling end's log-multiplier units from the
basepoint -1/2; osc(E) > 0 makes E_A nonzero under ANY convention in which the
modulus vanishes iff the two canonical end clocks agree -- only the both-signs
reading of (iii) consumes the specific anchoring.

**Scope.** The pins X_HI and X_LO are inputs, not claims: any two points with
disjoint certified E-enclosures witness a floor, and these two sit near the
extremes of E over one clock period (their certified s0-clock times from -1/2
are ~ 0.9667 and ~ 0.4625 respectively). The certified floor is a lower bound
for osc(E), not its value (the first door records the two-sided refinement).
Nothing on this page is leverage on the Collatz question itself: the claim is
a rigidity fact about one canonical entire extension of the integer data -- the smooth-flow
family chapter ([[theory/wall/smooth_flow/_index|smooth_flow]]) records what the family
kill makes of it.

**Verification.** `evidence/main.py` re-proves every constant in the statement
on the shared harness in exact rational arithmetic: dyadic-Fraction interval
arithmetic with outward rounding (`evidence/util/interval.py`), certified
elementary enclosures (Machin pi, alternating-series sin/cos on the phase range,
atanh logs), the two telescoped-Koenigs evaluators with explicit tail lemmas
(forward orbit for s0; verified interval-Newton pullback for s1, where strict
containment N(V) inside V proves existence and uniqueness of each backward
step), the three-zone f_C > id certificate, and exact-Fraction endpoint
comparisons against the statement's frozen quotables -- floor-truncated decimals
PROVEN \<= the certified enclosure endpoints, never nearest-rounded displays.
The four symbolic inputs are cos(-pi) = -1, sin(-pi) = 0, cos(0) = 1, sin(0) =
0; everything else is enclosed. Both modes certify the identical claims; full
mode re-runs the whole certificate at raised precision (320 bits, stop radius
2^-96).

**Area frame.** [[theory/wall/_index|The wall chapter frames the oscillation
floor as the smooth-flow family's stage-1 brick: the one semi-global
smooth invariant beyond the multiplier family, certified nonzero]].

**Standing.** Proved (see [_proof.md](_proof.md)). Machine evidence green in
quick (~20 s) and full (~80 s) modes. The proof is the certificate: the
mathematics reduces the statement to finitely many strict interval comparisons,
and the evidence re-runs them from the map definition alone on any reader's
machine.

## Roadmap

- [x] Proved: the preconditions, the certified floor osc(E) >= 0.00398479854300,
  and the both-signs dip chain, all decided as exact-rational endpoint
  comparisons; the proof is the certificate, green in quick and full modes.
- [x] Recorded at tier 0 by the author; the floor is what L177's corollary and
  L178's kill comparison consume.
- [ ]
  [[research/wall/smooth_flow/connection_cocycle_nonconstant_l171/doors/two_sided_oscillation_enclosure/_index|two_sided_oscillation_enclosure]]
  -- dormant: replace the two-pin floor by a two-sided enclosure of osc(E); the
  machinery exists, no consumer demands the upper side.

**Next:**

1. Independent fresh-context verification: the floor is load-bearing for the
   family's conversion (L177) and kill (L178), so its author-grade standing
   propagates to the family verdict.
2. The dormant enclosure door, only if a consumer arrives that needs the upper
   side for the undeformed map.

## Research

Approaches and exploratory work concerning L171 are collected in
[[research/wall/smooth_flow/connection_cocycle_nonconstant_l171/_index|its research collection]].
