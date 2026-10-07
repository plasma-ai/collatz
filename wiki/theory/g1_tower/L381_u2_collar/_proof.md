---
name: theory/g1_tower/L381_u2_collar/_proof
desc: |
  Proof of L381: the window dictionary and exact carry ledger, LEMMA
  SEP and THEOREM PW-2 with the certified constant c*, COROLLARY K5
  and COROLLARY R, LEMMA LOCK's determinism regime, the
  Baker-Davenport amplifier behind FC3, the auxiliary planks
  (3-power transport, integrality clause, drift quantum, THEOREM B,
  phase separation, pigeonhole collapse, the carry rigidity lemmas),
  and the cofactor collapse with the 3^Z relation lattice.
tags: []
sources: []
created: 2026-07-23T23:05:00Z
updated: 2026-10-07T20:20:36Z
---

# theory/g1_tower/L381_u2_collar/_proof

[[theory/g1_tower/L381_u2_collar/_index|..]]

***

Everything below is elementary: classical continued fraction facts
(the best-approximation law and ||q_k alpha|| < 1/q_{k+1}), exact
integer ledgers, and the certified CF data of L3 consumed from
[[theory/g1_tower/L376_no_u1_return_pw/_index|L376]]. No transcendence
input appears anywhere below the fence.

## 1. Conventions, the dictionary, and the carry ledger

Map T(x) = (3x+1)/2 at odd x, x/2 at even x; positive orbits. Anchor
= odd point x with y = x + 1 = 2^d m, depth d = v_2(x+1) >= 1,
mantissa m odd. Window A -> B between anchors: N steps, O odd steps,
E = N - O even steps, nu = N + d_B - d_A, ratio u = m_B/m_A = b/a in
lowest terms (a, b odd; m_A = a s, m_B = b s with s = gcd(m_A, m_B)),
beta_u = log2 u. L3 = log2 3; p_k/q_k its CF convergents,
theta_k = ||q_k L3||; the fence level is K = 217 (a_j <= 55 for
j <= 217 and q_217 ~ 1.31e106 > 10^100 — L376's certified ladder).

**LEMMA D2 (dictionary).** In y-coordinates the odd step is exact
(y -> 3y/2) and the even step is y -> (y/2)(1 + 1/y). Telescoping
over the window: P := prod over even steps (1 + 1/y_i) =
2^nu m_B / (3^O m_A), and with Lambda := ln P:

- (i) Lambda = nu ln2 - O ln3 + ln u, and Lambda > 0 iff E >= 1
  (P is a product of E factors, each > 1);
- (ii) Lambda <= E ln(1 + 1/Y_min) < E/Y_min, where Y_min is the
  least even-step value in the window;
- (iii) E = 0 iff the window sits inside A's forced cascade, and
  then u = 3^O and nu = 0 exactly: from an anchor of depth d the
  first d steps are forced odd (y_j = 3^j 2^{d-j} m, odd iff j = d),
  so an all-odd window is an initial cascade segment landing at
  mantissa 3^O m, depth d - O; conversely E = 0 forces P = 1;
- (iv) the carry ledger: expanding the same telescoping additively,
  2^{N + d_B} m_B = 3^O 2^{d_A} m_A + E_int with E_int = sum over
  even-step positions i of 3^{(number of odd steps after i)} 2^i,
  every term strictly positive; the earliest even step sits at
  position d_A (the cascade end), so v_2(E_int) = d_A exactly.
  Dividing by 2^{d_A}: with c' := E_int / 2^{d_A} (odd) and E >= 1,
  2^nu m_B = 3^O m_A + c'. The gcd lock: s | c' and
  c' = s (2^nu b - 3^O a) >= s.

*Proof.* (i)-(ii): telescoping plus each factor of P lying in
(1, 1 + 1/Y_min]. (iii): as displayed. (iv): each even step at
position i maps y -> (y + 1)/2; unwinding the affine recursion, the
+1 injected at position i is multiplied by 3 once per later odd step
and the whole identity is cleared of denominators by 2^N; positivity
is term-by-term; the valuation is the single minimal 2-power. The
gcd lock is s | m_A, s | m_B. QED.

## 2. LEMMA SEP (at most one exception per CF level)

**LEMMA SEP.** Let alpha be irrational with convergents p_k/q_k and
theta_k = ||q_k alpha||. For every real beta and every level k, at
most one integer O in [0, q_{k+1}) satisfies
||O alpha - beta|| < theta_k / 2.

*Proof.* If O_1 != O_2 both satisfied it, the triangle inequality
for distance-to-nearest-integer gives ||(O_1 - O_2) alpha|| <=
||O_1 alpha - beta|| + ||O_2 alpha - beta|| < theta_k, with
0 < |O_1 - O_2| < q_{k+1} — contradicting the best-approximation
law min { ||n alpha|| : 1 <= n < q_{k+1} } = theta_k. QED.

## 3. THEOREM PW-2 (the universal inhomogeneous fence for L3)

**THEOREM PW-2.** For every real beta there is a set EXC(beta) of
integers, at most one per window [0, q_{k+1}) — hence at most 217
members below q_217 — such that every integer O in [1, q_217)
outside EXC(beta) satisfies O ||O L3 - beta|| >= c* > 1/114, where
c* := min over k <= 216 of q_k theta_k / 2 = 1/112.789 (attained at
level k = 13, the a_14 = 55 slot — the same binding slot as L376's
kappa staircase).

*Proof.* Every O in [1, q_217) lies in [q_k, q_{k+1}) for exactly
one k <= 216. Define the level-k exception as the (by LEMMA SEP
unique, if any) integer of [0, q_{k+1}) with ||O L3 - beta|| <
theta_k/2, and EXC(beta) as the union over k <= 216. If O in
[q_k, q_{k+1}) is not the level-k exception then
||O L3 - beta|| >= theta_k/2, so O ||O L3 - beta|| >=
q_k theta_k/2 >= c*. An O that is exceptional at some higher level
j > k is sub-threshold at its own level too (theta_j < theta_k, so
the threshold only grows as the level drops), so the per-level
accounting misses nothing. For the constant: theta_k >
1/(q_{k+1} + q_k) and q_{k+1} + q_k <= (a_{k+1} + 2) q_k give
q_k theta_k > 1/(a_{k+1} + 2) >= 1/57 for k + 1 <= 217 (fence data:
a_j <= 55), hence c* > 1/114; the exact value 1/112.789 is a
certified bracket minimum over the 217 levels (evidence check 2).
QED.

**The beta = 0 instance.** At beta = 0 the exceptional set is empty
on O >= 1: min { ||O L3|| : 1 <= O < q_{k+1} } = theta_k, never
< theta_k/2 — L376's fenced measure is the empty-exception instance
of PW-2, at its sharper dedicated constant 57.

## 4. COROLLARY K5 and COROLLARY R

**COROLLARY K5 (off-fiber kill).** An anchor pair with E >= 1,
mantissa ratio u (any u: any height, 3-smooth or not), O < q_217,
O outside EXC(beta_u), and all even-step values >= Y is impossible
once Y >= 114 O E / ln2.

*Proof.* By D2(i), Lambda/ln2 = nu - (O L3 - beta_u) with
Lambda > 0, so Lambda/ln2 >= ||O L3 - beta_u|| > 1/(114 O) by PW-2.
Against D2(ii), Lambda < E/Y. Hence Y < 114 O E / ln2. QED.
(Benchmark O = E = 10^6: the floor is 47.2 bits.)

**COROLLARY R (per-ratio scale rigidity).** Any pair above the K5
floor (Y >= 114 O E/ln2) has D_u(O) := ||O L3 - beta_u|| <=
Lambda/ln2 <= E/(Y ln2) <= 1/(114 O), i.e. O D_u(O) <= 1/114 < c*:
the pair's O IS its own level's unique exception. Hence, below the
q_217 fence, the set of scales O at which a fixed ratio u is
realizable by any above-floor pair has at most one member per CF
level — at most 217 scales in a range of ~1.31e106. For u = 1 the
set is empty (that is L376's theorem). For u = 3^k the D = 0 scale
O = k is arithmetically exceptional, but every E >= 1 pair there
dies outright (sec 7.1: Lambda >= ln2), and the E = 0 stratum at
O = k is exactly the classified in-cascade family of D2(iii) — the
one inhabited resonance, and it is not a return. QED.

## 5. LEMMA LOCK (the 2-adic mantissa lock-in)

**LEMMA LOCK.** Window A -> B with E >= 1, ledger
2^nu m_B = 3^O m_A + c' (D2(iv); nu >= 1 since odd + odd is even,
c' odd). Then:

- (i) c' == -3^O m_A (mod 2^nu): the carry's residue class is
  determined by (nu, O, m_A);
- (ii) c' = 3^O m_A (P - 1), and c' < 2^nu is equivalent to the
  exact integer inequality E_int (m_B - 1) < 3^O y_A;
- (iii) in the regime 2 E m_B <= X_f, where X_f <= Y_min and
  E <= X_f: c' < 2^nu holds, so c' is the UNIQUE positive integer
  below 2^nu in its residue class, and m_B = (3^O m_A + c')/2^nu is
  a function of (nu, O, m_A) — arrivals with m_B <= X_f/(2E) have
  zero carry freedom.

*Proof.* (i) is the ledger read mod 2^nu. (ii): from
P = 2^nu m_B/(3^O m_A), c' = 3^O m_A (P - 1) = 2^nu m_B (1 - 1/P),
so c' < 2^nu iff m_B (P - 1) < P; clearing to integers via
P = 2^nu m_B/(3^O m_A) and c = 2^{d_A} c' gives
E_int (m_B - 1) < 3^O y_A. (iii): P <= (1 + 1/X_f)^E <= 1 + 2E/X_f
for E <= X_f (binomial with doubling tail), so
m_B (P - 1) <= 2 E m_B / X_f <= 1 < P and c' < 2^nu by (ii); a
residue class mod 2^nu contains exactly one positive integer below
2^nu. QED.

The two halves of the pinch: Archimedean drift is quantized and
side-fixed (secs 4 and 7.3-7.5), and 2-adically a drifting orbit
has zero carry freedom at every in-regime arrival — a free-drift
orbit is a single deterministic thread through the (nu, O, m)
ledger there. Twin honesty: (i)-(ii) are ledger facts and transport
to y = x - 1 with the carry sign flipped; the direction of the
pinch is the +1 datum.

## 6. LEMMA BD (the Baker-Davenport amplifier behind FC3)

**LEMMA BD.** Let alpha have convergents p_k/q_k, and let dlo be a
certified lower bound on ||q_k beta||. Then for all integers nu and
all 1 <= O <= M: |nu - O alpha + beta| >= (dlo - M/q_{k+1}) / q_k.

*Proof.* q_k (nu - O alpha + beta) = K - O theta + phi with
theta = q_k alpha - p_k, phi = q_k beta - m (m the nearest integer,
|phi| = ||q_k beta|| <= 1/2), and K = q_k nu - O p_k + m an integer.
|O theta| <= M ||q_k alpha|| < M/q_{k+1}. If K = 0 the modulus is
>= |phi| - M/q_{k+1} >= dlo - M/q_{k+1}; if K != 0 it is
>= 1 - |phi| - M/q_{k+1} >= 1/2 - M/q_{k+1}, which is >= the same
bound since dlo <= 1/2. QED.

With alpha = L3, beta = beta_u this lower-bounds D_u(O) for every
O <= M at one exact evaluation per level, each level k buying the
range M ~ q_{k+1}/4 — the same exponential-fence-per-linear-computation
shape as the
homogeneous law. FC3 is its execution:
certified per-(ratio, decade) floors D_u(O) >= 1/(kappa_eff O)
through O <= 10^105 for all 226 non-3-smooth odd coprime ratios of
height <= 33 (evidence check 8 re-derives the battery, all 226
ratios under `--full`, for decades through O <= 10^104; quality
numbers on [[theory/g1_tower/L381_u2_collar/collar_map|collar_map]]). The
amplifier self-reports resonance: at u = 3^j the values
||q_k beta_u|| collapse to ~ j/q_{k+1} scale and no level is
usable — the 3-smooth ratios are exactly the C2 clause (sec 7.1).

## 7. Auxiliary planks

### 7.1 C2 — resonant transport (the 3-power ratios)

Since a, b are odd, u is 3-smooth iff u = 3^k, k != 0 (no 2-part
survives lowest terms). Then Lambda = nu ln2 - (O - k) ln3, a
homogeneous form in shifted coordinates. If O = k: Lambda = nu ln2
with nu >= 1, so Lambda >= ln2 and the pair dies for
E < (X_f + 1) ln2 — a hard kill with no Diophantine input. If
O != k: L376's fenced measure gives |nu - (O - k) L3| >
1/(57 |O - k|) for |O - k| < q_217, hence
X_f + 1 < 57 |O - k| E / ln2. The full u = 1 fence transports to
every 3-power ratio with O shifted by k.

### 7.2 Clause I — the integrality-gcd collar (every ratio, no fence)

From D2(iv), c' >= s, so Lambda = ln(1 + c'/(3^O m_A)) >=
ln(1 + 1/(3^O a)) > 1/(3^O a + 1). Against D2(ii): an anchor pair
with E >= 1, reduced denominator a, and all even-step values >= Y
is impossible once Y >= E (3^O a + 1). No Diophantine input, no
fence, all ratios simultaneously; the floor is priced by the
REDUCED height. Its reach is logarithmic in the floor
(O <~ log_3), so the collar uses it only as the small-O floor.

### 7.3 LEMMA Q — the PW drift quantum

If all even-step values >= Y >= 114 O E / ln2 with O < q_217, every
anchor pair has either u = 1 (dead by L376 at half this floor) or
|log2 u| > 1/(114 O). *Proof:* |log2 u| >= ||O L3|| - Lambda/ln2 >
1/(57 O) - E/(Y ln2) >= 1/(114 O), using the beta = 0 measure and
D2. QED. Since |log2 u| >= log2((m+2)/m) ~ 2/(m ln2) automatically
for any mantissa motion, the quantum bites exactly when m >~ 329 O.

### 7.4 THEOREM PS and THEOREM BM (phase separation; pigeonhole collapse)

**THEOREM PS.** For an anchor pair with 1 <= O < q_217, E even
steps, all even-step values >= X_f >= 1:
dist(log2 u, Z) > 1/(57 O) - E/((X_f + 1) ln2). *Proof:* for any
integer j, log2 u - j = Lambda/ln2 - (nu - j) + ... rearranging
D2(i), |log2 u - j| >= ||O L3|| - Lambda/ln2; apply the beta = 0
measure and D2(ii). QED. Signed refinement: Lambda > 0 places the
phase increment on the UPPER side of the rotation increment
O L3 (mod 1) by exactly the harmonic dust — the anchor phase
sequence is a rotation orbit with one-sided, floored drift. The
u = 1 case is L376's theorem in E-form; beyond the fence the same
statement holds with
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]'s unfenced
measure, ||O L3|| > 1/(360 O^{133/10}) in place of 1/(57 O).

**THEOREM BM.** If an orbit has values -> infinity and infinitely
many anchors carry mantissa m <= m0, then some single odd m* <= m0
recurs at infinitely many anchors; every pair of m*-anchors is a
u = 1 pair and L376 applies with the composite window totals.
Consequence on any tail with all even values >= 2^F: consecutive
m*-anchor gaps obey 57 O E >= (2^F + 1) ln2, so
N >= 2 sqrt(O E) > 2^{F/2 - 2.18} — same-mantissa revisit gaps grow
exponentially in the floor, at Dirichlet cost. The bounded-mantissa
branch of the u != 1 face thus collapses to u = 1 by pigeonhole;
whether deep-top forces the bounded-mantissa hypothesis is (t1),
which is separate and not discharged here.

### 7.5 Carry rigidity: LEMMA E1 and LEMMA G+1

**LEMMA E1.** E = 1 forces E_int to be a single term, so
c' = 3^{(number of odd steps after the even step)} is a pure
3-power and s = gcd(m_A, m_B) divides a 3-power: single-even hops
cannot share mantissa factors outside 3-powers.

**LEMMA G+1.** On deep-to-deep single hops the hop identity
([[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]] THEOREM U at
v = 1) reads m' 2^{d'+1} = 3^d m + 1: the carry is exactly 1, so
s = 1 and H(u) = max(m, m') — maximal height. The +1's own
arithmetic (gcd(m, 3^d m + 1) = 1) pushes every single-hop pair to
the top of the height spectrum; combined with COROLLARY R, every
realized above-floor single hop is an automatic fiber point. This
is why the residual is a dynamics question.

### 7.6 THEOREM B — no height-uniform floor

For every O >= 1 and every H >= 3 there exist odd coprime p, q with
max(p, q) <= 2H + 1 and an integer nu with
|O L3 - nu - log2(p/q)| <= c/(q' H) for some q' <= H, c an absolute
constant — so inf over heights of D_u(O) = 0 at every O, and no floor
D_u(O) >= f(O) > 0 uniform over unbounded heights exists for any f. *Proof:*
Dirichlet at denominator budget H applied to R := 3^O / 2^{floor(O L3)} in
[1, 2) gives p' <= 2H + 1, q' <= H with |R - p'/q'| <= 1/(q'(H + 1)); divide out
the 2-parts (one of p', q' is odd; the other's 2-part is absorbed into nu) to
reach odd coprime (p, q) of height <= 2H + 1; convert to log distance (|log2
x - log2 y| <= |x - y|/ln2 on [1, 2)). QED. PW-2 localizes this loss: the fence
holds at every height off a fiber of at most one scale per CF level — the wall
is not "the fence dies" but "every O is SOME ratio's exceptional scale" (THEOREM
B manufactures the ratio at height ~ sqrt-of-scale). See
[[research/g1_tower/u2_collar_l381/doors/height_uniform_fence/_index|doors/height_uniform_fence]].

## 8. The cofactor collapse and the 3^Z relation lattice

**Cofactor collapse.** P = 2^nu b/(3^O a): the window form depends
only on the cell (nu, O, a, b) — the common factor s cancels. Two
rigidity consequences:

**LEMMA U (one realizer per word and class).** Fix a window parity
word W (determining N, O, E, the even-step positions, hence E_int
and d_A), an arrival depth d_B, and a class (a, b). Then nu and
D := 2^nu b - 3^O a are determined, and an event with this data
exists only if D >= 1, D | c'_W := E_int/2^{d_A}, and
s := c'_W / D is odd — in which case the starting anchor is forced:
y_A = 2^{d_A} a c'_W / D. At most one realizer per (word, d_B,
class); an acyclic orbit visits it at most once.

**LEMMA EQ (equal-delta classification).** Two cells have equal
window forms iff 2^{nu_1} b_1 3^{O_2} a_2 = 2^{nu_2} b_2 3^{O_1} a_1;
reading the integer equation adically: the 2-adic valuation forces
nu_1 = nu_2 (all other factors odd); the 3-adic valuation fixes
O_1 - O_2; the (2,3)-free parts force the 3-free parts of the
classes to agree (coprimality in lowest terms). Hence equal window
forms hold iff u_1/u_2 = 3^t with nu_1 = nu_2 and O_1 - O_2 = t:
cross-class coincidences live exactly on the 3^Z lattice — there
are no accidental equal-delta pairs outside it.

**LEMMA R2 (same-class repulsion).** Two events in the same class
(a, b) with distinct cells have |delta_1 - delta_2| =
|(nu_1 - nu_2) ln2 - (O_1 - O_2) ln3| — the inhomogeneous term
cancels — so below the fence: O_1 = O_2 forces the gap >= ln2, and
O_1 != O_2 forces it > ln2/(57 |O_1 - O_2|) by the beta = 0
measure. Consequence (one-per-class law): on a stretch with all
values >= X_f and events limited to O <= Omega, E <= Ebar, if
X_f + 1 > 57 Ebar Omega / ln2 then no ratio class hosts two events
with distinct cells (each event's delta lies in (0, Ebar/(X_f+1)],
and two distinct same-class cells would need |Delta O| > Omega).

## 9. What the evidence checks

`evidence/main.py` re-derives: the certified CF ladder and fence
data (check 1); the c* bracket, its value 1/112.789, its binding
level k = 13, and c* > 1/114 (check 2); LEMMA SEP and the PW-2
fence exhaustively on low levels for a battery of targets including
beta = 0, u = 3, and the small-height census ratios, with borderline
cases decided in exact brackets (check 3); the exception census —
beta = 0 empty, u = 3 exactly O = 1 per level, fiber occupancy for
the census ratios (check 4); the dictionary, ledger, valuation,
gcd lock, and E = 0 classification on harvested T-orbit windows,
with a corrupted-ledger negative control (check 5); K5/R/Q on the
harvest — the engine inequality, fiber membership of every
above-floor u != 1 pair, zero LEMMA Q violations (check 6); LOCK's
four legs with the fake-address teeth (check 7); the BD amplifier —
floor-vs-scan consistency at small M, full per-(ratio, decade)
coverage through 10^104 (decades j <= 104), resonant self-report at
u = 3^k (check 8);
the equal-delta lattice by exhaustive small-cell classification
(check 9); and the K5 benchmark bracket 47.2 bits (check 10).
