---
name: theory/wall/wallb/d1/L261_cf_ladder/_proof
desc: |
  Proof of L261 (CF ladder): the sign law by formula and the
  profile-uniform floor from rigidity plus odd-denominator
  invertibility, tightness with the positivity qualifier, the
  chained defect certificate by prefix rigidity over rotations, the
  quasi-cycle value cap from the exact window product identity, the
  integer-power certification of the CF convergents of log2 3, the
  per-cell Theorem-Z kills (supply vs demand at the straddling
  rung), and the sign-asymmetry witnesses.
tags: []
sources: []
created: 2026-07-24T02:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/wall/wallb/d1/L261_cf_ladder/_proof

***

Throughout, T(x) = (3x+1)/2 for odd x, x/2 for even x; the parity
word records the parity before each step. From
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]] T1 we use: a
word w of length p with k ones composes to the affine map
A_w(x) = (3^k x + c_w)/2^p with c_w = sum over one-positions j of
3^{(ones strictly after j)} 2^j; length-l words correspond
bijectively to residues mod 2^l (an integer x realizes the first l
letters of w^inf iff x lies in one fixed residue class mod 2^l); and
the periodic core x_w = c_w/(2^p - 3^k) is the unique 2-adic
realizer of w^inf. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)

## Theorem B: sign law and the profile-uniform floor

**(i) Sign law by formula.** c_w is a sum of non-negative terms, so
c_w >= 0, with c_w >= 1 whenever k >= 1 (the leading one-position
contributes at least 1). If w is supercritical then D = 3^k - 2^p is
a positive integer, and x_w = c_w/(2^p - 3^k) = -c_w/D < 0. In
lowest terms the denominator of x_w divides D, and D is odd (an odd
number minus an even one). If w is subcritical (3^k < 2^p) then the
denominator 2^p - 3^k is positive, so x_w = c_w/(2^p - 3^k) >= 0.
This subsumes the fenced census sign theorem of L260 T2: no census
is needed, the sign is read off the formula. Under the negation
conjugacy x -> -x (T on the negative integers is conjugate to the
3n-1 map on the positives), integer supercritical cores become
positive 3n-1 cycle members — the minus sign carries exactly the
supercritical periodic arithmetic.

**(ii) The floor.** Suppose the positive integer x realizes w^R,
i.e. the first pR letters of x's parity word equal w repeated R
times. These are also the first pR letters of w^inf, so by the
words<->residues bijection x == x_w mod 2^{pR} as 2-adic integers:
the difference x - x_w = x + c_w/D has 2-adic valuation >= pR.
Multiplying by the odd unit D: 2^{pR} divides D x + c_w as
integers. But D >= 1, x >= 1, c_w >= 0 give D x + c_w > 0, and a
positive multiple of 2^{pR} is at least 2^{pR}:

D x + c_w >= 2^{pR}.

The constants (D, c_w) depend only on the profile, never on x or R:
the floor is uniform over the entire supercritical class at once.

**Tightness.** The candidates for the minimal witness are the
positive solutions of D x + c_w = m 2^{pR}, m = 1, 2, ...; each m
with D | (m 2^{pR} - c_w) contributes the solution
x = (m 2^{pR} - c_w)/D, and the class of realizers mod 2^{pR} is
exactly these x (D odd makes m -> x a bijection between admissible
m and class members). Equality D x + c_w = 2^{pR} therefore has a
positive integer witness iff (2^{pR} - c_w)/D is a positive
integer, and then that witness is minimal. Divisibility alone is
NOT sufficient: when c_w >= 2^{pR} the quotient is non-positive
even if the division is exact, and the minimal witness sits at some
m >= 2, strictly above the floor. The all-ones word at R = 1 is the
canonical c_w >= 2^{pR} case (there c_w = 3^p - 2^p = D, and for
p >= 2, D > 2^p); a divisor-test instance is w = (0,1,1): D = 1
divides 2^3 - c_w = 8 - 10 = -2 exactly, yet the equality point -2
is negative — the minimal witness is 6, with D x + c_w = 16 = 2^4
strictly above 2^3. At w0 = (110): D = 1, c_w = 5, and
(2^{3R} - 5)/1 is a positive integer for every R >= 1, so the
minimal witness is exactly x = 2^{3R} - 5 — the tight family of
L260 T3, recovered with its constants now read as (D, c_w) = (1, 5).

## Theorem A: the chained defect certificate

Fix the supercritical profile w0, a phase and an integer X >= 1,
and compare the length-L window word W of a positive integral
T-orbit against the periodic extension of w0 at that phase. Let d
be the number of defects (mismatch positions).

**Run lemma.** Let a defect-free run of length Lambda start at
window position i, where the orbit value is y >= 1 (the orbit is
positive, as Theorem B(ii) needs). The run's letters are Lambda
consecutive letters of w0^inf, i.e. the first Lambda letters of
sigma^r(w0)^inf for the appropriate rotation sigma^r(w0).
Every rotation of w0 has the same ones-count k, hence the same
D = 3^k - 2^p > 0 (rotations of a supercritical word are
supercritical), and its own affine constant c' <= c_max. By Theorem
B(ii) applied to the rotated profile — prefix form: the bijection
argument only uses the first Lambda letters, so it applies verbatim
to a prefix of length Lambda that is not a whole number of blocks —
2^Lambda <= D y + c' <= D X + c_max, using y <= X. Note what is NOT
needed: the run need not be maximal, complete, or interior —
boundary-truncated runs obey the same prefix bound. (A weakened
bit-length form of this lemma loses about p bits of slack per run,
enough to flip Theorem Z kill verdicts; the exact form is the
committed one.)

**Chaining.** The d defects split the window into at most d + 1
maximal defect-free runs, which together cover the L - d non-defect
positions. Multiplying the run lemma over the runs (lengths
Lambda_1 + ... + Lambda_r = L - d, r <= d + 1):

2^{L-d} = prod 2^{Lambda_i} <= (D X + c_max)^r <= (D X + c_max)^{d+1},

the exact integer certificate. Taking log2:
d + 1 >= (L - d)/log2(D X + c_max), i.e. with
lambda = log2(D X + c_max), d >= (L - lambda)/(lambda + 1): defects
accumulate at asymptotic rate at least 1/(lambda + 1) per step —
uniformly over the supercritical class, since (D, c_max) are named
per profile by Theorem B.

## Lemma QC: the quasi-cycle value cap

For one T-step from an odd value x_j: x_{j+1} = (3 x_j + 1)/2, so
2 x_{j+1} = 3 x_j (1 + 1/(3 x_j)); from an even value:
2 x_{j+1} = x_j. Multiplying over an N-step window with O odd steps
gives the exact product identity

x_{s+N} 2^N prod(3 x_j) = x_s 3^O prod(3 x_j + 1)   (odd j).

When every odd point of the window is >= 41, each factor
(3 x_j + 1)/(3 x_j) is <= 124/123, so
x_{s+N} 2^N <= x_s 3^O (124/123)^O. On a subcritical window
3^O <= 2^N, and dividing:

x_{s+N} 123^O <= x_s 124^O.

Value growth on subcritical windows therefore rides only the
(124/123)^O stream — the same stream priced O(log N) on divergent
orbits by L63(ii) (bare id) — so subcritical-pinched stretches have
x values bounded by x_s poly(N): quasi-cycles. Combined with
rigidity, a window word of length N >> log2 x_s pins the anchor
value to one residue class mod 2^N containing at most one integer of
that size: the word determines the anchor outright. The subcritical
hypothesis is necessary: the (110)^R word (supercritical) grows
exponentially with bounded depth, so no unconditional cap exists on
the supercritical side. The mechanical word of Theorem Z is
subcritical on every prefix by construction (its ones-count at N is
e(N), and 3^{e(N)} <= 2^N is the defining bracket), so a
hypothetical realizing orbit is value-capped on every prefix window
(finitely many odd points below 41 shift constants only).

The same identity gives the anchored density floor replayed here for
consumption diligence: bounding each factor 3 x_j + 1 <= (124/123)
(3 x_j) and x_{s+N} >= 1 yields 2^N 123^O <= x_s 372^O (372 = 3 x
124) on every window with odd points >= 41 — an independent
re-derivation of the lock-pinch lane's anchored floor (bare id),
consumed in this claim only as calibration.

## The CF ladder: integer-power certification

The continued fraction of L3 = log2 3 is computed exactly by the
classical tail recurrence log_u v = m + log_{v/u^m} u with
m = floor(log_u v), carrying the pair (v, u) as exact rationals and
extracting each floor by integer power comparison ((un/ud)^m <=
vn/vd iff un^m vd <= vn ud^m). Ten terms yield
CF(L3) = [1; 1, 1, 2, 2, 3, 1, 5, 2, 23] and the convergents 1/1,
2/1, 3/2, 8/5, 19/12, 65/41, 84/53, 485/306, 1054/665, 24727/15601;
every floor extraction in the computation is an integer comparison,
so each convergent is certified, and nothing beyond the tenth is
claimed. Convergents of any irrational alternate around it, so the
supercritical rungs (h_i/q_i < L3, i.e. 3^{q_i} > 2^{h_i}) are
every other convergent: (1,1) and (3,2) with D = 1, (19,12) with
D = 3^12 - 2^19 = 7153, (84,53) with D = 3^53 - 2^84 (a 76-bit
integer), (1054,665) with D = 3^665 - 2^1054 (a 1040-bit integer).
The committed enclosure 84/53 < L3 < 485/306 is certified directly:
3^53 > 2^84 and 3^306 < 2^485. Rung 0 is the all-ones word, whose
core is 1/(2-3) = -1 and whose Theorem-B floor is
x >= (2^R - c)/D-form x >= 2^R - 1: the climb anchor family
x == -1 mod 2^t is rung 0 of this ladder read through Theorem B,
and the (110)/(-5) machinery is rung 1. At a near-critical rung,
|h_i - q_i L3| ~ 1/q_{i+1} gives D = 3^{q_i} - 2^{h_i} =
2^{h_i}(2^{q_i L3 - h_i} - 1) ~ 2^{h_i} (q_i L3 - h_i) ln 2, which
is exponentially smaller than 3^{q_i}: the floor charges a full
h_i bits per sustained block while the profile's density sits
within ~1/(h_i q_{i+1}) of critical.

## Theorem Z: per-cell kills

Each cell (rung (p, k), window length L, value scale b0) is an
arithmetic certificate. Compute the mechanical word W to length L
exactly (the bracket e(n) by integer powers); for the rung's
Christoffel profile, count defects d_phi of W[:L] at every phase
phi, with the rotated constant c_phi. If some phase has

2^{L - d_phi} > (D 2^{b0} + c_phi)^{d_phi + 1},

then by Theorem A (contrapositive) no positive integral T-orbit
whose window word equals W[:L] can have all run-start values
<= 2^{b0}: the cell is a kill. The certified kill cells are exactly those in the
statement. The mechanism, recorded as data: near the straddling
rung the mechanical word is itself near-periodic — three-distance
telescoping bounds its defect supply against the rung profile by
O(L^2/(p_k p_{k+1})), and the observed counts track L^2/(2 * 84 *
485) within a factor of two at rung (84,53) — while the Theorem-A
demand at value scale b0 is (L - d)/log2(D 2^{b0} + c), linear in L
once L >> b0 + log2 D. At the coarse rungs (3,2) and (19,12) the
mechanical word sits a positive density gap away, its defect supply
is linear in L, and the certificate never fires: the kills live
exactly at the near-critical rungs, which is what "the kill consumes
the CF structure" means. The all-scale statement is not delivered
by these cells: on this route it would need the supply bound at
every scale against a rung with q_{k-1} on the order of b0 — rung
availability beyond the certified ladder (R-a) plus a
uniform-intercept timing lemma (R-b). The tail-level sentence is
proved by L362 (bare id), and the values form at every scale and
intercept (the leg G2'-Z) is carried by L583 (bare id), where (R-a)
and (R-b) dissolve rather than being proved.

## Sign asymmetry

For a subcritical word, D' = 2^p - 3^k > 0 and the core
c_w/D' is >= 0: no positivity obstruction exists. At the (8,5)
Christoffel word the core is 842/13 and the minimal realizing class
member is x_0 = 242; one block later x_8 = (3^5 * 242 + 842)/2^8 =
233 < 242 — sustaining a subcritical profile costs value DESCENT at
the density-gap rate (3^k/2^p)^R per block (exactly, up to the
bounded c_w/x correction), not largeness. The floor's applicability
is literally the sign of 3^k - 2^p: supercritical cores are
negative (floor), subcritical cores non-negative (descent). The
wall's pinch bounds the density deficit only from above (L304 (ii)),
so the word class it tolerates includes supercritical words (BL4's
(110)^R, L304 (iii)), and its subcritical part lives on the side the
floor cannot read. That asymmetry, not any limitation of the
certificates, is why faces F1 and F2 stay open; and F3 (G2'-Z) is
the price of extending the per-scale kills to all scales.
