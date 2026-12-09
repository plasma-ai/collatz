---
name: theory/g0_cycles/L168_face_b_idempotent_types/_proof
desc: |
  Proof of L168: the window affine action (Lemma 1, both maps), the
  exact idempotency characterization (Lemma 2), the all-ones anchor
  and its multiplicity bound for kappa >= 4 with the level-3
  boundary failure (Lemma 3), the refutation of the orbit-uniform
  strengthening (Corollary 4), the exact twin mirror, and the E2
  measurement record with its null model.
tags: []
sources: []
created: 2026-07-23T18:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/g0_cycles/L168_face_b_idempotent_types/_proof

[[theory/g0_cycles/L168_face_b_idempotent_types/_index|..]]

***

## Setting

T is the honest 2-branch map T(n) = (3n+1)/2 for n odd, n/2 for n
even; T' is the 3n-1 twin, T'(n) = (3n-1)/2 for n odd, n/2 for n
even. A **window** is a parity word w of length L over T (or T'),
realized on exactly one residue class mod 2^L with canonical
representative r in [0, 2^L). The **orbit of n0** is the pre-cycle
segment: iterates to the first hit of 1 under T, or to the first
entry into one of the three known twin cycles (least members 1, 5,
17) under T'. Restricting to the pre-cycle segment makes the start
values of a single orbit pairwise distinct, so "distinct starts"
and "distinct start values" agree — the dedup discipline every
multiplicity count below uses.

The object constrained here is the restated **Face-B hypothesis**:

> No idempotent run-type with per-realization drift >= 0 is
> realized with unbounded multiplicity within a single integer
> orbit.

(The stronger "realized by infinitely many integer inputs" form is
already false: the progressions n = -1 mod 2^{k+m} realize climb
types at arbitrarily many inputs.) A convergent orbit is finite, so
its multiplicities are trivially finite; the hypothesis has force
only against a hypothetical divergent orbit, which would have to
realize some such type infinitely often. This page formalizes the
types exactly, proves what is provable about their within-orbit
multiplicities, and measures the rest.

## Lemma 1 (window affine action; both maps)

**(a)** For every x = r + q\*2^L in the class of w:
T^L(x) = 3^o q + d, where o is the number of odd steps in w and
d = T^L(r) in Z>=0.

**(b)** The squared word ww is realized on the class of
r2 = r + q0\*2^L mod 2^{2L}, where q0 = 3^{-o}(r - d) mod 2^L is
canonical in [0, 2^L); its affine data is (2L, 2o, r2, d2) with
e := (3^o q0 + d - r)/2^L in Z>=0 and d2 = 3^o e + d.

*Proof.* (a) Single step: for the odd class, T(r + 2q) = 3q + T(r);
for the even class, T(r + 2q) = q + T(r). Composition: given
T^{L1}(r1 + q\*2^{L1}) = 3^{o1} q + d1 and a continuation word
realized on the class r' mod 2^{L2}, the continuation constraint
3^{o1} q + d1 = r' mod 2^{L2} pins q = q\* mod 2^{L2} (3 is a unit
mod 2^{L2}); the composite class is r1 + q\* 2^{L1} mod 2^{L1+L2},
and substituting q = q\* + p\*2^{L2} gives the composite affine
form with multiplier 3^{o1+o2} and offset the composite endpoint.
Induction over the word. (This parity-vector residue bijection and affine iterate law along residue classes are [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], and [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) (b) is (a)'s composition of w with itself:
the pinned continuation solution is q\* = q0, and e is the integer
quotient appearing in the substitution. Integrality: the numerator
3^o q0 + d - r is 0 mod 2^L by the choice of q0; nonnegativity:
the numerator exceeds -2^L and is divisible by 2^L. The same
computation holds verbatim for T' (the odd step is 3q + T'(r) with
its own offset). Mechanical validation: seeded random windows from
live orbits, both maps — extraction against direct dynamics from r
(parity word and endpoint), shortcut squaring against an
independent symbolic-composition path (compose F(x) =
(3^o x + C)/2^L with itself via C' = C(3^o + 2^L)) and against
2L-step direct dynamics from r2 (evidence, checks 2). QED

## Run-types

**Definition.** For L >= kappa >= 3, the **run-type at level
kappa** of a window with data (L, o, r, d) is

type_kappa(w) = (r mod 2^kappa, 3^o mod 2^kappa, d mod 2^kappa, [3^o > 2^L])

with the drift flag an exact integer compare (3^o > 2^L iff
L < bitlength(3^o)). The window is **idempotent at level kappa**
iff type_kappa(ww) = type_kappa(w).

**Structural caveat (part of the result).** type_kappa is NOT a
monoid morphism: the d-component composes only with
2^{L+kappa}-precision inputs. This is exactly the "per-realization
drift bookkeeping is the hard part" phenomenon: the congruence
class of the endpoint at fixed precision does not determine the
endpoint class of a composite. Idempotency is therefore defined at
the exact-window level; type-level statements aggregate idempotent
windows by type. As a finer proxy for semigroup idempotency the
miner also records squaring-stability depth (type(w^{2^j}) =
type(w) for j <= 3).

## Lemma 2 (idempotency characterization)

For L >= kappa >= 3: w is idempotent at level kappa iff
2^{kappa-2} | o AND e = 0 mod 2^kappa, with e as in Lemma 1(b).
The two clauses are independent.

*Proof.* r-component: r2 = r mod 2^L and L >= kappa, so it is
automatic. Multiplier: 3^{2o} = 3^o mod 2^kappa iff 3^o = 1 mod
2^kappa (3^o is a unit) iff ord(3 mod 2^kappa) | o, and
ord(3 mod 2^kappa) = 2^{kappa-2} — the standard 2-adic fact,
recomputed honestly by iteration in the evidence rather than
inherited (check 1). Offset: d2 - d = 3^o e with 3^o a unit mod
2^kappa, so d2 = d mod 2^kappa iff e = 0 mod 2^kappa, with no help
from the multiplier clause. Drift flag: squaring preserves the
exact sign (3^o = 2^L is impossible for L >= 1: left side odd).
Independence: random live windows realize the mult-clause-only and
e-clause-only patterns (evidence, check 3); the anchors below
realize both clauses at once. QED

## Lemma 3 (all-ones anchor; the climb type; kappa >= 4)

Fix kappa >= 4 and let L range over multiples of 2^{kappa-2}. The
all-odd word of length L has r = 2^L - 1 and d = e = 3^L - 1; it is
idempotent at level kappa iff 2^{kappa-2} | L, and its asymptotic
drift is positive for every L (3^L > 2^L exactly). Let
**epsilon_kappa** denote its type (2^kappa - 1, 1, 0, +) at the
anchor length L = 2^{kappa-2}. Then in orbit(2^b - 1) with b >= L —
whose iterates satisfy x_i = 3^i 2^{b-i} - 1 for i <= b — the
windows (i, L) for i = 0..b-L are all all-odd, each has
x_i mod 2^L = 2^L - 1 and realized drift positive, and all carry
the type epsilon_kappa at pairwise-distinct start values. Hence

mult(epsilon_kappa; orbit(2^b - 1)) >= b - 2^{kappa-2} + 1.

The climb-entry predecessor family 2(2^b - 1) (one even step, then
the climb) satisfies the same bound. Twin mirror: the all-odd
T'-word has r = 1, d = T'^L(1) = 1, e = 0 (the e-clause is vacuous
— the -1 constant moves the binding clause); it is idempotent iff
2^{kappa-2} | L; its type is (1, 1, 1, +); and orbit'(2^b + 1)
realizes it at >= b - L + 1 distinct starts.

*Proof.* T(2^L - 1 + 2^L q) has odd argument at every step of the
all-odd word, and d = T^L(2^L - 1) = 3^L - 1 by the closed form
x_i = 3^i 2^{L-i} - 1; the squaring data gives q0 = 2^L - 1 and
e = 3^L - 1 by substitution; idempotency follows from Lemma 2 —
both clauses reduce to 3^L = 1 mod 2^kappa, i.e. 2^{kappa-2} | L.
**Sharpness (LTE).** By the lifting-the-exponent lemma,
nu2(3^L - 1) = nu2(3 - 1) + nu2(3 + 1) + nu2(L) - 1 = nu2(L) + 2
for even L, so at L = 2^{kappa-2} the valuation is exactly kappa:
the anchor is idempotent at level kappa and NOT at level kappa + 1
— the level hierarchy is strict. For kappa >= 5 the level-(kappa+1)
statement is read at the type itself (2^{kappa-2} >= kappa + 1
keeps it in the run-type domain L >= kappa); at kappa = 4 the
level-5 type sits below the domain floor on the length-4 window,
and the failure reads off the Lemma 2 clauses directly —
nu2(e) = 4 < 5 and 8 does not divide o = 4 (raw evaluation agrees:
type_5(w) = (15, 17, 16, +) != (31, 1, 0, +) = type_5(ww)). The orbit
claims are the closed
form plus 3^L > 2^L. Twin: T'(1) = 1 and x_i = 3^i 2^{b-i} + 1.
Mechanical validation: evidence checks 5–7. QED

**The level-3 boundary.** At kappa = 3 the anchor length
2^{kappa-2} = 2 lies below the type domain's floor L >= kappa, and
the anchor claim fails in substance, not merely formally: the
all-odd word of length 2 (class r = 3 mod 4, data L = 2, o = 2,
d = 8, e = 8) satisfies Lemma 2's divisibility predicate
(2 | o, 2^3 | e), yet evaluating the type formula at kappa = 3
gives type_3(w) = (3, 1, 0, +) != (7, 1, 0, +) = type_3(ww): the
r-component argument of Lemma 2 needs L >= kappa, and at L = 2 the
squared class genuinely moves mod 2^3. For kappa >= 4 the anchor
length 2^{kappa-2} >= kappa clears the floor (evidence, check 4).
Everything in Lemma 3 and Corollary 4 is therefore quantified over
kappa >= 4.

## Corollary 4 (the orbit-uniform strengthening is FALSE)

For every kappa >= 4 and every bound B there is a single orbit —
n0 = 2^b - 1 with b = B + 2^{kappa-2} — in which the FIXED
nonneg-drift idempotent type epsilon_kappa has within-orbit
multiplicity > B. Hence any strengthening of the restated Face-B
hypothesis asserting an orbit-UNIFORM bound on the within-orbit
multiplicity of a fixed type is false: the progression geometry
n = -1 mod 2^{k+m} that pre-falsified the "infinitely many integer
inputs" form transports intact into single-orbit statistics. The
single-orbit restatement survives only because these orbits are
finite; a proof of it must derive per-orbit finiteness from
convergence itself — non-uniformly — not from a combinatorial
bound on the type. QED (Lemma 3)

## The measurement record (E2)

The lemmas bound one direction; the measurements locate everything
else. The protocol: per orbit (pre-cycle segment only), mine all
windows (i, L) with L in [kappa, L_max], L_max = 40 at kappa in
{4, 6} and 104 at kappa = 8; filter on ord(3 mod 2^kappa) | o with
o > 0; keep occurrences with asymptotic-positive or
realized-nonneg drift; keep level-kappa idempotents (the Lemma 2
test, exact); the multiplicity of a type is the number of distinct
start values hosting a realized-nonneg occurrence. Window lengths
are capped; no statement is made about longer windows. The null
model is the exact-rational i.i.d.-parity expectation of the raw
asymptotic-positive count with the e-condition modeled uniform mod
2^kappa — the e-uniformity is a HEURISTIC, tested rather than
assumed.

**Structured families — the lemma regime is exact.** At kappa in
{6, 8}, the measured maximal multiplicity EQUALS the Lemma 3 bound
b - L + 1 at every start size for the all-ones family 2^b - 1, the
climb-entry predecessor 2(2^b - 1), and the twin climb 2^b + 1:
at kappa = 6, counts 17/49/113/241/497 at b = 32/64/128/256/512;
at kappa = 8, counts 0/1/65/193/449 — including the honest b = 32
edge where the bound is vacuous and the measured count is 0. The
evidence re-certifies the all-ones family at both kappa values
across all five b, the predecessor at kappa = 6 with b in
{64, 512}, and the twin at kappa = 6 with b in {32, 64, 128}
(checks 6–7); the remaining cells of the grid — predecessor and
twin at kappa = 8, twin at b in {256, 512} — are author-recorded
measured equality at the same bound, not re-certified by the
evidence. Beyond the engineered climb, these orbits contribute zero
extra occurrences at kappa >= 6. At kappa = 4 the
same type collects strictly more than the bound (191 > 125 at
b = 128, 340 > 253 at b = 256): level 4 is too coarse to isolate
the climb, so the informative regime is kappa >= 6 (check 9).

**Random orbits are null-consistent.** Across seeded random odd
starts (b in {64, 128, 256}), the per-orbit maximal multiplicity
of any fixed type at kappa = 6 has median <= 1 and maximum 2, and
every type attaining 2 is epsilon_6 itself — even in random
orbits, the only concentrating direction observed is the climb
type. Aggregate branch-A counts at b = 64 sit within a factor 2 of
the exact null (check 10). At kappa = 4 the e-uniformity heuristic
FAILS (measured roughly twice the null): the e-condition carries
real 2-adic structure at coarse levels; the null is empirically
valid only for kappa >= 6 at these window ranges.

**Squaring stability.** Level-kappa idempotency is a good,
imperfect proxy for semigroup idempotency: in the source
measurement sweep, 90.1% of idempotent occurrences were stable
to depth 2 and 99.5% of those to depth 3; the anchor type is fully
depth-3 stable (re-verified: check 5). The descent-entry control
family (4^j - 1)/3 — an odd start whose single triple step lands
on 2^{2j-1}, a pure halving tail — has zero idempotent
nonneg-drift occurrences at every level tested (check 8).

## Order vs congruence

Both clauses of the Lemma 2 characterization — and all three non-drift type
components — are congruence-only objects, and the twin results show them
sign-blind: the 3n-1 climb produces the exact mirror statistics ((1, 1, 1, +)
with the same multiplicities, twin randoms matching their null). ALL
discriminating power in this experiment sits in the order/positivity data: the
drift flags (exact 3^o vs 2^L, x_{i+L} vs x_i) and the finiteness/convergence of
the orbit itself. Consequence: any Face-B argument consuming only the congruence
skeleton of the run-type semigroup applies verbatim to 3n-1 and cannot reach a
sign-sensitive conclusion; the load-bearing step must consume order clauses. The
[[research/g0_cycles/face_b_idempotent_types_l168/doors/congruence_skeleton/_index|congruence_skeleton]]
door records this as a walled direction.

## Grades

Lemmas 1–3 and Corollary 4 are proved above and mechanically
validated by the evidence; the multiplicity EQUALITIES beyond the
lemma's >= bound, the null-consistency of random orbits, the
squaring-stability rates, and the level-4 coarseness are exact
measurements on the stated finite samples — they document the
landscape and carry no claim weight beyond it. The anchor family
here is the same all-ones geometry that kills the MARF certificate
class in [[theory/g0_cycles/L167_marf_no_decrease_certificate/_index|L167]]
via the climb-entry jump: one wall, seen from two sides — there as
the unboundedness that no finite-template potential absorbs, here
as the unbounded-multiplicity witness constraining Face B.
