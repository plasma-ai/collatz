---
name: theory/g0_cycles/L368_locked_block_exclusion/_proof
desc: |
  The complete proof of L368: letter forcing and the integer
  sandwich, the finite rank-rotation lemma replacing the Poincare
  step, all-rotation coprimality by transport + adjacent swap, the
  mod-8 Catalan endgame, the twin autopsy; then the block circle
  map -- the inverse-collapse lift, Theorem Lambda by crossing
  parity, Theorem E (lock = death), Theorem S (dichotomy), and the
  lock frontier's grade semantics.
tags: []
sources: []
created: 2026-07-23T20:20:00Z
updated: 2026-10-07T20:08:47Z
---

# theory/g0_cycles/L368_locked_block_exclusion/_proof

[[theory/g0_cycles/L368_locked_block_exclusion/_index|..]]

***

## 1. Setting and statement

Syr(x) = (3x+1)/2^{v2(3x+1)} on odd positive integers; B_j = [2^j,
2^{j+1}). Words w = e_0 ... e_{q-1} over {1, 2}; E_0 = 0, the partial sum
E_k = e_0 + ... + e_{k-1}, E = E_q; rho(w) = sum_{k<q} 3^{q-1-k} 2^{E_k}
(odd: the k = 0
term is odd, all others even); D(w) = 2^E - 3^q. Applying w to x_0 gives
x_q 2^E = 3^q x_0 + rho(w), so a q-step closure x_q = x_0 is exactly the
cycle equation

x_0 D(w) = rho(w).  (BS)

The lower Christoffel word of slope t/q (gcd(t, q) = 1) is C[k] = 2 iff
(kt) mod q >= q - t; the intercept-r mechanical word is w_r[k] = 2 iff
(r + kt) mod q >= q - t, with w_0 = C.

**Theorem (single-block exclusion).** For every j >= 1, Syr has no
periodic orbit all of whose points lie in B_j. For j = 0 the unique such
orbit is {1}.

Sections 2-6 prove this with no hypothesis beyond the two branch
formulas. Section 7 onward proves the circle-map companions.

## 2. Letter forcing and the integer sandwich

Let O = {x_0, ..., x_{q-1}} subset B_j (j >= 1, q >= 2, distinct odd
integers) be a Syr-periodic orbit, e_k = v2(3 x_k + 1).

**S1 (letter forcing).** For consecutive in-block points x, x' =
(3x+1)/2^e: 2^e = (3x+1)/x' lies strictly between 3/2 and 6, so e is 1
or 2. If e = 1 then 3x + 1 < 2^{j+2}; if e = 2 then 3x + 1 > 2^{j+2}
(equality would force v2(3x+1) = j + 2 >= 3). So letter-1 points sit
strictly below the cut 3x + 1 = 2^{j+2} and letter-2 points strictly
above; no orbit point sits on the cut (its image would be 1, outside B_j
for j >= 1).

**S2 (integer image sandwich).** With M = 3 * 2^{j-1}: a letter-2 image
satisfies x' <= M - 1 (from x <= 2^{j+1} - 1) and a letter-1 image
satisfies x' >= M + 1 (from x >= 2^j). Every letter-2 image lies strictly
below every letter-1 image, with separation at least 2, and both branches
are strictly increasing.

## 3. The finite rank-rotation lemma and the Christoffel coding

This replaces the classical Poincare rotation step outright: no circle,
no continuity, no rotation number, no lockedness -- a finite
order-combinatorics argument on the orbit itself.

**S3 (rank rotation).** Rank the orbit p_0 < ... < p_{q-1}. By S1 the
letter-1 points are exactly ranks 0..s-1 (s = q - t, t = the number of
letter-2 points) and the letter-2 points ranks s..q-1. By S2 and
monotonicity, the t letter-2 images are the t smallest points in order
(rank n maps to n + t - q) and the s letter-1 images the s largest in
order (rank n maps to n + t): Syr acts on ranks as the rotation n -> n +
t (mod q). Since O is a single orbit of q distinct points, the rotation
is transitive, hence gcd(t, q) = 1. (t = 0 would be a strictly
increasing forever run; t = q strictly decreasing for x > 1; so 1 <= t
<= q - 1.)

**S4 (coding).** The rank-n point carries letter 2 iff n >= q - t, so
starting at rank r_0 the word read off is the intercept-r_0 mechanical
word of slope t/q -- a cyclic rotation of the primitive lower
Christoffel word C, and the q start points give exactly the q rotations.

## 4. All-rotation coprimality

**Proposition (S7).** For q >= 2, gcd(t, q) = 1, D = 2^{q+t} - 3^q, and
w ANY rotation of C: gcd(rho(w), |D|) = 1.

*(a) Transport.* The affine form F_w(x) = (3^{|w|} x + rho(w))/2^{E_w}
composes along concatenation, giving rho(uv) = 3^{|v|} rho(u) + 2^{E_u}
rho(v), and two lines of algebra yield, for any split w = uv,

2^{E_u} rho(vu) = 3^{|u|} rho(uv) + D rho(u),

D being rotation-invariant. Consequence (spread): a prime l dividing |D|
is neither 2 nor 3 (D is odd; D = 2^{q+t} mod 3, nonzero), so if l
divides rho of one rotation it divides rho of every rotation.

*(b) Intercept shift = adjacent swap.* w_r and w_{r+1} differ in exactly
two positions, the residues q - t - 1 and q - 1 of (r + kt) mod q, which
sit at adjacent positions k_1, k_1 + 1 with k_1 = t^{-1}(q - t - 1 - r)
mod q; the swap is 12 -> 21, and choosing r* = q - t - 1 puts it at
positions (0, 1), non-wrapping. The intercept family is the rotation
class (S4), so both words are rotations of C.

*(c) Smooth difference.* If w and w~ agree except (w[k], w[k+1]) =
(1, 2) vs (2, 1), all partial sums agree except E_{k+1}, one larger in
w~, so rho(w) - rho(w~) = -3^{q-k-2} 2^{E_k + 1}.

*(d) Endgame.* If l divides gcd(rho(w), |D|) for one rotation, by (a) it
divides rho of both members of the adjacent-swap pair from (b) with the
swap at (0, 1), so by (c) at k = 0 l divides 3^{q-2} 2^{E_0 + 1} =
2 * 3^{q-2}, forcing l in {2, 3} -- excluded. QED

## 5. The endgame and the theorem

Assemble, for an in-block orbit with q >= 2: the word w is a rotation of
C with gcd(t, q) = 1 (S3-S4); x_0 D = rho(w) (BS); x_0 >= 1 and rho > 0
force D >= 1 (the +1's first entry); integrality plus gcd(rho, D) = 1
(S7) force D = 1; and D = 1 means 2^{q+t} = 3^q + 1 with q + t >= 3, so
8 divides 3^q + 1 -- impossible, since 3^q mod 8 is 1 or 3 (the +1's
second entry). No q >= 2 orbit exists. For q = 1, x(2^e - 3) = 1 forces
x = 1, e = 2: the trivial cycle, in B_0. QED

## 6. Twin rigidity

Run the identical machinery on the twin T'(x) = (3x-1)/2^{v2(3x-1)}. S1
holds with cut 3x - 1 = 2^{j+2}; S2 holds for integers with the same
separation for j >= 2 (the twin's REAL block map is 2-to-1 on a
width-1/4 overlap window, but that window contains no integer, so the
integer sandwich survives); S3, S4, S7 are sign-blind. The cycle
equation flips sign: x_0 D = -rho(w), so positivity forces D <= -1, the
other Catalan branch 2^{q+t} = 3^q - 1: its solutions are exactly
(q, t) = (1, 0) (the fixed point {1}) and (2, 1) (the word (1, 2)) --
for q >= 3, 2^a = 3^q - 1 needs a >= 4, so 16 divides 3^q - 1, so 4
divides q, so 5 divides 3^4 - 1 divides 3^q - 1: impossible. At (2, 1):
x_0 = rho((1, 2))/1 = 5, x_1 = 7.

**Corollary (twin rigidity).** The only in-block cycles of 3n - 1 on
positive odds are {1} (in B_0) and {5, 7} (in B_2).

The mechanism does not merely fail on the twin -- it computes the twin's
inventory exactly; the whole +-1 asymmetry concentrates in the
Diophantine dichotomy 2^{q+t} - 3^q = +1 (empty for q >= 2) versus -1
(exactly the twin word).

## 7. The block circle map and the inverse-collapse lift

Fix j >= 2. B_j glued at 2^{j+1} == 2^j is the circle C_j with
circumference P = 2^j; s = 2^j the seam; gamma = (2^{j+2} - 1)/3; the
block map is f(x) = (3x+1)/2 on [s, gamma), (3x+1)/4 on [gamma,
2^{j+1}). Elementary exact facts (all re-verified by machine): each
branch is strictly increasing; the branch images are [g_R, 2^{j+1}) and
[s, g_L) with g_L = 3 * 2^{j-1} + 1/4, g_R = 3 * 2^{j-1} + 1/2 -- f is
injective with image C_j minus the half-open gap G = [g_L, g_R) of
length 1/4; (3 gamma + 1)/2 = 2^{j+1}, (3 gamma + 1)/4 = s, f(s) = g_R;
the unique f-preimage of s is gamma; s < gamma < g_L < g_R < 2^{j+1}.

**The inverse-collapse map** h: C_j -> C_j is (4y-1)/3 on [s, g_L), the
constant s on [g_L, g_R], and (2y-1)/3 on (g_R, 2^{j+1}). Its explicit
lift H: R -> R (same formulas on the fundamental domain, the flat piece
at value 2^{j+1}, extended by H(y + kP) = H(y) + kP) is continuous,
nondecreasing, degree one: the three gluing identities (4 g_L - 1)/3 =
2^{j+1}, (2 g_R - 1)/3 + 2^j = 2^{j+1}, H(2^{j+1}-) = gamma + 2^j are
exact rational identities.

**Lemma H2.** h(f(x)) = x for every x; f(h(y)) = y off G and = g_R on G;
h(s) = gamma, h(g_R) = s.

**Lemma H3 (denominator separation).** Every backchain point gamma_{-k}
(gamma_0 = gamma, gamma_{-(k+1)} = the unique f-preimage) lies in
Z[1/3], while g_L and g_R have reduced denominators 4 and 2. No
backchain point ever equals g_L or g_R: the chain dies exactly when
some gamma_{-k} lies in the OPEN gap (g_L, g_R).

The backchain is the h-orbit of the seam (s -> gamma_0 -> gamma_{-1} ->
...), and exactly one of three behaviors occurs: DEATH (some point in
the open gap; the h-orbit of s becomes periodic of period kd + 2, all
points distinct), PERIODIC (gamma is f-periodic -- empty, by Theorem S
below), or FREE (infinite, all points distinct).

## 8. Theorem Lambda

**Lemma M (the +1 product identity).** On any genuine f-periodic orbit
of period q with letters e_i, exactly prod(3 + 1/y_i) = 2^E, and since
every y_i > 0 each factor strictly exceeds 3: 2^E > 3^q. Every genuine
cycle is attracting for f and repelling for h. (On 3n - 1 the identity
reads prod(3 - 1/y_i) = 2^E < 3^q: the sign flips.)

**Lemma G (genuineness transfer, case FREE).** An h-periodic point y of
minimal period q has its whole orbit interior to the two open affine
pieces (a periodic orbit through the collapse would put s on a periodic
h-orbit, impossible when the h-orbit of s is injective); then f^q(y) =
y, letters read off the pieces, and (h^q)'(y) = 2^{E}/3^q > 1 by Lemma
M.

**Lemma P (crossing parity, case FREE).** h has no periodic points.
*Proof.* Suppose h^{q_0}(y_0) = y_0; lift and set the displacement
d(t) = H^{q_0}(t) - t - p_0 P, continuous, P-periodic, vanishing at t_0.
At every zero, the
projected point is h-periodic, so by Lemma G the lift is affine near t
with slope (2^E/3^q)^{q_0/q} > 1: every zero is a strict up-crossing,
hence isolated. List the zeros in one period z_1 < ... < z_n, z_{n+1} =
z_1 + P: on (z_i, z_{i+1}), d is positive just right of z_i and
negative just left of z_{i+1} with no zero between -- contradicting the
intermediate value theorem. QED

**Theorem Lambda.** If the backchain is infinite and aperiodic, f has no
genuine periodic orbit (its points would be h-periodic via Lemma H2).

**Corollary Lambda-rho.** In the free case the rotation number of h
exists (Fekete superadditivity on m_n = min(H^n - id), proved inline;
M_n <= m_n + P) and is irrational: rho = p/q would force a zero of
H^q - id - pP, i.e. an h-periodic point, contradicting Lemma P. The
"phantom rational" caveat of the recorded trichotomy is void.

## 9. Theorem E: lock = death

Assume death at depth kd, gap cycle of period q = kd + 2. The q cuts
({s} and the chain points) partition C_j into q open arcs; f is affine
and increasing on each arc, maps each arc into exactly one arc, and the
induced arc map is a single q-cycle (if a cut z were interior to f(A),
its preimage h(z) -- again a cut -- would be interior to the arc A; the
successor of the [s]-arc is the arc of the dead point). Then f^q maps
each arc into itself with affine slope 3^q/2^{E_A} < 1 (integers 2^{E} =
3^q impossible): a strict contraction with one fixed point z in the
closure.

z is not the left cut: cuts are never f-periodic under death (a period
would either repeat two chain points -- precluding death -- or walk g_R
back onto the chain, impossible by unique preimages and denominator
separation). z is not the right cut b (the phantom of the recorded
per-block caveat): the gap cycle passes through the dead point, interior
to the flat piece, so H^q is CONSTANT near (the lift of) b; for y < b
close, w = f^q(y) satisfies h^q(w) = b yet h^q(f^q(y)) = y, forcing y =
b -- contradiction. So z is interior: a genuine periodic point, with
exactly one orbit point per arc (minimal period exactly q), attracting
with multiplier 3^q/2^E < 1. Uniqueness: any genuine periodic point
lies in some open arc and is fixed by an iterate of that arc's strict
contraction, hence equals its fixed point. QED

In h-language the gap cycle's q points are strict down-crossings and the
genuine cycle's q points strict up-crossings, alternating around the
circle -- the parity ledger balanced at death blocks, one-sided at free
blocks; this alternation is machine-checked exactly at every lock
through j = 13 in evidence.

## 10. Theorem S: the dichotomy

**Theorem S.** For every j >= 2, gamma is not f-periodic. *Proof.* The
forward orbit of gamma begins gamma -> s -> g_R. From g_R = (3 * 2^j +
1)/2 onward write points as reduced fractions a/2^m, a odd, m >= 1: for
either branch, f(a/2^m) = (3a + 2^m)/2^{m+e} with 3a + 2^m odd -- the
reduced denominator is an exact power of 2 with strictly increasing
exponent. But gamma has odd denominator (1 or 3), and neither s nor g_R
is gamma. The orbit never returns. QED

Consequently the backchain never repeats and never hits the seam: the
recorded trichotomy is a proven DICHOTOMY. Combining Lambda, E, S: **f
has a genuine periodic orbit if and only if the backchain dies, in which
case the orbit is unique and attracting.** Honesty note carried from the
derivation of record: Theorem S itself is sign-blind (3a - 2^m is odd
too); the sign-sensitive content lives in Lambda/E via Lemma M and the
gap-versus-overlap asymmetry -- on the twin the branch images OVERLAP in
a width-1/4 window (no continuous inverse exists) and the product
identity flips, so every twin displacement zero would cross downward and
parity forbids nothing: exactly as it must be, since the twin realizes
{5, 7}.

## 11. The real form and the second route to exclusion

S2-S4 apply verbatim to rational periodic orbits of f (the sandwich
holds for reals with separation 1/4), so every genuine periodic orbit of
f at every block is Christoffel-coded with x_r = rho_r/D and D > 0; by
S7 and D odd, 3 not dividing D, D >= 5 unless |D| = 1 (excluded at
j >= 2, where the D = 1 shape (q, t) = (1, 1) would be the fixed point
1, not in any B_j). Hence **no genuine periodic orbit of f_j contains an
integer**: if one point were an integer, D would divide rho_r --
contradiction. Since an in-block integer cycle is a genuine f-orbit (the
integer Syr-step equals f while the run stays in-block, with the same
letters), this re-derives the exclusion at every block j >= 2 from the
real dynamics -- and it discharges, at the real-dynamics level and at
every block, the "no integer cycle point" hypotheses that locked-block
corollaries elsewhere carry.

## 12. The lock frontier and its grade semantics

The frontier is bookkeeping of record about which blocks are DEATH; the
theorem consumes none of it. Recorded certificates, with (k*, p) the
death index and slope and q = k* + 1 the period: j = 17 (314,322;
183,868), j = 18 (1,568,443; 917,483), j = 19 (739,596; 432,637), j =
20 (3,894,296; 2,278,019), j = 23 (1,867,828; 1,092,610) at
exact-integer grade -- the grade certifies the CYCLE half (the
Christoffel system of the locked cycle verified in exact integers:
rho/D in-block, letter-faithful, closing in exactly q steps); the death
half of those locks is interval grade. j = 24: interval grade (q =
72,788,200, p = 42,578,369; zero letter mismatches over 72.8M letters).
j = 25: honest negative -- no backchain death within 2.5e8 steps, the
deepest recorded backchain survival; no claim either way. j = 21/22
(parameters k* = 12,793,477 / 11,476,598) were run but never credited:
progress lines only, no PASS record -- they remain uncredited. Locks
j <= 13 are re-derived exactly in evidence here (backchain death, arc
census, cycle rebuild); the deeper exact certificates require compiled
big-integer arithmetic to re-run step-for-step and are corroborated
here at the recorded parameters instead.
