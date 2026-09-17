---
name: theory/g0_cycles/L281_degree2_window_engine
desc: |
  L281 (degree-2 window engine): the exact machinery for degree <= 2
  window-response certificates over the 2-branch map -- (T) stepper
  closed form x_i = (3^o 2^(G-sh) u + B)/D making endpoint reads
  mechanical; (R) per-family bar-beating = two lex disjunctions on the
  response polynomial in span{t^2, tS, t, S, 1} over Q[L3]; (G) the
  literal alpha >= 1 normalization is gameable via gamma-cross
  lineality, repaired by the gauge-fixed mean log-slope; (D2-2) guard
  inertness. Proved; map: 2-branch T_c.
tags: []
sources: []
id: L281
statement: |
  For the 2-branch map T_c (odd x -> (3x + c)/2, even x -> x/2,
  c = +-1), template (K, m), atoms a_L = log2 x, a_u = nu2(u(x)) for
  u in U6 = {x, x+1, x-1, x+3, 3x+1, x+2^K}, and gamma_h =
  [x == h mod 2^m], with certificates R = real linear combinations of
  degree <= 2 monomials in the atoms on the quotient by the
  identically-zero products: (T) STEPPER CLOSED FORM -- along the
  K-window from a family seed x_0 = (2^(t+g_off) u + B_0)/D_0
  (D_0 in {1, 3}) every iterate is exactly x_i = (3^(o_i)
  2^(G-sh_i) u + B_i)/D_i with mechanical state rules, so the parity
  word, every nu2 endpoint read (pinned or deep), both gamma classes,
  and a_L(x_i) = (G - sh_i) + (o_i - d3_i) L3 + S + eta_i with
  |eta_i| <= 2|B_i|/(3^(o_i) 2^(G-sh_i) u) are mechanical in
  (B_i, D_i), L3 = log2 3, S = log2 u. (R) ROW SEMANTICS -- over a
  depth-recession family the response Delta(monomial) is exactly a
  polynomial in span{t^2, tS, t, S, 1} with coefficients in Q[L3]
  (S^2 cancels), and "tail at or below the bar B" holds iff the lex
  disjunctions sigma ([c_tS < 0] or [c_tS = 0, c_S <= 0]) and V
  ([c_tt < 0] or [c_tt = 0, c_t < 0] or [c_tt = c_t = 0, c_0 <= B])
  hold, with the constant row strict for bar-beating; pinned-class
  families use the S-only form. (G) GAUGE LEMMA -- at m > 0 the
  identities sum_h gamma_h M = M (every atom M) and sum_h gamma_h = 1
  give the column space nontrivial lineality, so the literal
  coefficient q_aL is not well-defined per certificate and the
  literal normalization alpha >= 1 is GAMEABLE at degree 2 (a
  certificate with q_aL = 1 and negative gamma-cross-a_L weights is
  functionally a sub-unit log-slope and spuriously beats the bar);
  the repair is to gauge-fix (sum_h q_(gamma_h*M) = 0 per atom,
  sum_h q_(gamma_h) = 0), making alpha the well-defined MEAN
  log-slope; at m = 0 the gauge is empty. (D2-2) GUARD INERTNESS --
  for any r_cap, every coefficient vector supported on
  INTO-1-cell-guarded columns {G_(r,E) : r <= r_cap} evaluates to
  zero on every deep member (germ depth t > r_cap) of every recession
  family, because an odd x with nu2(x + c) = t >= 1 heads INTO-1
  chains of odd-step length r >= t; hence fixed-r-cap guarded blocks
  cannot move the binding-face LP value and epsilon-absorption
  requires r-uniform signed generators. [map: 2-branch T_c both
  signs]
status: proved
tier: 1
depends_on: []
created: 2026-07-23T17:55:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L281_degree2_window_engine

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L281_degree2_window_engine/_proof|_proof]]: Proof of L281: the setting and quotient relations; Lemma T (stepper
closed form, by induction -- the step rules are T_c applied to the
form, with pinned/deep read dichotomy and the eta bound); the
pre-registered family basis (10 depth-recession + pinned CRASH_X1
classes); Lemma R (row semantics, by affine-in-S sections and ray
limits); Lemma G (gauge lemma: lineality, the explicit gameability
witness, the gauge-fix repair); Lemma D2-2 (guard inertness via
the inline covariance lemma).

[[theory/g0_cycles/L281_degree2_window_engine/evidence/_index|evidence/]]: Machine evidence for L281: the symbolic engine (Lemma T stepper,
Q[L3] responses) against an independent direct big-int checker --
closed form, reads, gamma pins and eta ratios on grids to w ~ 2^180;
the quotient vanishing battery (56/72 per template); realized vs
symbolic responses (exact for log-free monomials, certified
containment for a_L ones); hand-derived degree-1 rows; the gauge
gameability witness and gauge-fix checks; and the nine-member D2-2
inertness leg. Exit 0 = green.

***

## Significance

The degree-1 window ledger (L167, the MARF no-decrease certificate)
decides linear window certificates by per-family increment rows. This
claim is the degree-2 successor: at degree 2 endpoint VALUES enter
products, not just increments, so the engine must carry exact values
-- that is what the stepper closed form (T) provides in one mechanical
derivation, replacing per-family case analysis. Row semantics (R)
turns "does a quadratic certificate beat the bar on a family's tail"
into two finite lex disjunctions, making the space of degree-2
certificates decidable by a finite branch tree per template. The
gauge lemma (G) is a reusable certificate-hygiene datum beyond this
family of questions: any normalization written on a literal
coefficient is meaningless in the presence of function-level
lineality, and a search run against the literal form will return
pseudo-certificates that a gauge-fixed rerun kills. Guard inertness
(D2-2) rules out a whole genre of would-be absorbers: columns guarded
to bounded-odd-length INTO-1 cells are identically zero on the deep
members that decide recession questions, so nothing bounded in r can
matter -- any signed extension must use r-uniform generators.

The engine's QUESTION per template (K, m) is: does any degree <= 2
certificate q with gauge-fixed alpha >= 1 have sup over realized
windows above some n0 of Delta q < B := K(L3 - 1)? The reading is
n0-uniform exactly as in the degree-1 ledger: every committed family
has members above every threshold, and a certificate is refuted only
by a violating family, never by finitely many small windows. This
claim is the ENGINE ONLY -- the closed form, the row semantics, the
gauge normalization, and guard inertness. The per-template verdicts
that the engine's decision layer produces (the branch tree over the
pre-registered family basis with exact Motzkin death certificates,
and the signed r-uniform extension) are separate results and are not
asserted here: the plain-block decision is
[[theory/g0_cycles/L282_degree2_quadratic_alias_verdict/_index|L282]] and
the signed-block decision is
[[theory/g0_cycles/L283_degree2_signed_block_verdict/_index|L283]].

## Conditionality and honesty

Everything here is exact: integers, rationals, polynomials in
L3 = log2 3 with rational coefficients; sign decisions on certified
dyadic enclosures. The bar comparison B = K(L3 - 1) > 0 needs only
L3 > 1. The gauge lemma's gameability direction is WITNESSED (an
explicit ungauged certificate with literal alpha = 1 and functional
log-slope 3/5 beats the bar on every committed family; the gauge
representative of the same function has alpha = 3/5 < 1 and is
rejected); historically the same phenomenon surfaced as float-LP
pseudo-life at (K, m) = (2, 2) that four verified residue-class cuts
progressively exposed as a rescaled low-slope certificate -- the
witness here realizes the mechanism directly and exactly. D2-2's
covariance input (odd x at depth t heads chains with r >= t) is
proved inline in [[theory/g0_cycles/L281_degree2_window_engine/_proof|_proof]];
the claim does not depend on any sibling for it.

Two small corrections carried from the source record: the
quotient-relation vanishing battery is 4 excluded monomials per
family, i.e. 56 checks per template at K = 2 (14 families) and 72 at
K in {4, 8} (18 families) -- the flat "56 per template" phrasing of
the source evidence column was correct only for K = 2 templates; and
the DEEP_XM1 motivational aside's per-unit a_L * a_xm1 response is
(K/2)(L3 - 4), re-derived by hand and certified by the response grid
(the source printed K(L3 - 2)/2; both are negative, so the family's
absorber-killing role is unchanged).

## How to verify

Read [[theory/g0_cycles/L281_degree2_window_engine/_proof|_proof]] for the
four parts and their proofs. Run
[[theory/g0_cycles/L281_degree2_window_engine/evidence/_index|evidence/]]
`main.py` (default = the full grid, ~7 s and 400,293 engine checks;
`--quick` ~1 s on the reduced (2, 0)/(2, 2) grid, 25,105 checks; both
totals are pinned in the transcript): it re-implements the
symbolic engine and an independent direct-orbit checker, and
machine-checks (T) closed form, parity word, every pinned/deep read,
gamma pins and the eta ratio bound on grids up to w ~ 2^180 over the
full pre-registered family basis at (K, m) in {2, 4, 8} x {0, 2};
(quotient) the vanishing battery with the corrected counts; (R) exact
integer equality of realized vs symbolic responses for log-free
monomials and certified-enclosure containment for a_L-involving
monomials, plus hand-derived degree-1 expectations for the core
families; (G) the lineality identities, the explicit gameability
witness against the bar (exact Q[L3] sign decisions), and the gauge
projection's idempotence, function-preservation, and verdict flip;
(D2-2) nine deep members at t in {10, 20, 40}: first-t-steps-odd
covariance, full orbits to 1, r >= t, the c = +1 residual identity
rho = 2^(r+E) - 3^r x > 0, and guarded-column vanishing at
r_cap < t. Exit 0 = all green.

## Standing

Proved, tier 1: survived the residue-verifier pass charged to
refute it, its promotion recorded with the verdicts and polish folds
executed; all four parts re-derived and the evidence green.
The engine stands alone (depends_on empty; the degree-1 ledger L167
is context, not a premise). Downstream, the decision layer this
engine supports is rebuilt as claims of its own: the sixteen-instance
plain-block verdict is
[[theory/g0_cycles/L282_degree2_quadratic_alias_verdict/_index|L282]], and
the signed-block verdict with its gates is
[[theory/g0_cycles/L283_degree2_signed_block_verdict/_index|L283]]. No
record of that verification (revision, scope, verdict) is retained in
this repository; the tier rests on this card's assertion until a
record is filed under `evidence/verify/` or the tier is revised.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim in the Hercher-capstone stratum: the degree-2 window-response
engine -- stepper, response tables, gauge normalization -- the window
arguments run on]].

## Roadmap

Closed -- nothing open; the engine stands alone, and its decision
layers are minted as claims of their own (L282 plain-block, L283
signed-block).

- [x] All four parts (T, R, G, D2-2) proved and machine-checked;
  evidence green (400,293 engine checks on the full grid) against an
  independent direct big-int checker.
- [x] Gauge gameability witnessed exactly and repaired by the
  gauge-fixed mean log-slope; two source-record corrections carried
  and certified (the vanishing-battery counts, the DEEP_XM1 per-unit
  response).
