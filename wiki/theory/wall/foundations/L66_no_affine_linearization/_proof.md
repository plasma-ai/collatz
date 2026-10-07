---
name: theory/wall/foundations/L66_no_affine_linearization/_proof
title: Proof of L66 (no affine linearization)
desc: |
  Proof of L66 (no affine linearization): the isometry and
  subgroup-closure computation for the 3-action; the forced-solution
  linear algebra and entropy obstruction against charts and
  conjugacies; the skew-product slaving congruence and past formula;
  the solenoid coboundary identity with the general abelian
  recipient; and the unlikely-intersection statement with the
  topological erasure and the exact Chernoff/Borel-Cantelli
  density-zero fence.
tags: []
sources: []
created: 2026-07-23T21:35:15Z
updated: 2026-10-07T21:10:00Z
---

# Proof of L66 (no affine linearization)

***

Conventions and orbit bookkeeping as in the statement: C is the
charter map on Z_2; for a C-orbit (n_t), b_t is the parity, a_k / e_k
count odd / even steps t < k, and 2^(e_k) n_k = 3^(a_k) n_0 + rho_k
with rho_0 = 0, rho_{k+1} = rho_k on even steps, rho_{k+1} =
3 rho_k + 2^(e_k) on odd steps; summing the recursion over the
odd-step times t_1 < ... < t_{a_k} < k gives the closed form rho_k =
sum_{i=1}^{a_k} 3^(a_k - i) 2^(e_{t_i}). (R)

## (1) Times-3 is an isometry; configuration sets are cylinders

|3|_2 = 1, so |3x - 3y|_2 = |x - y|_2: multiplication by 3 is an
isometric bijection of Z_2 (inverse: the unit 3^(-1)). An isometry
maps the ball r + 2^k Z_2 onto 3r + 2^k Z_2; iterating, 3^m x lies in
r + 2^k Z_2 iff x lies in 3^(-m) r + 2^k Z_2, with 3^(-m) the inverse
of 3^m mod 2^k. Boolean combinations of cylinders are cylinder
unions, so the entire configuration language of the 3-action --
all Boolean combinations of {x : 3^m x in a prescribed cylinder} --
is the cylinder language of Z_2: finite-level data, and finite-level
data cannot separate what a divergence argument must separate
(L290(4)).

Closure of the 3-semigroup: ord(3 mod 8) = 2, and 3^2 = 1 + 8 has
2-adic valuation v_2(3^2 - 1) = 3; squaring a unit u = 1 + 2^s w with
s >= 2 and w odd gives u^2 = 1 + 2^(s+1) w (1 + 2^(s-1) w) with the
last factor odd, so the valuation climbs by exactly one per squaring:
v_2(3^(2^t) - 1) = t + 2 for t >= 1, hence ord(3 mod 2^k) = 2^(k-2)
for k >= 3. The cyclic subgroup <3> mod 2^k lies inside H_k :=
{u mod 2^k : u == 1 or 3 mod 8}, and |H_k| = 2^(k-2) = |<3> mod 2^k|,
so <3> fills H_k at every level; taking inverse limits,
closure({3^n}) = U := {u in Z_2^* : u == 1 or 3 mod 8}, a clopen
subgroup of index 2 in Z_2^* (Haar measure 1/4 in Z_2).

Orbit closures and invariant sets: for x != 0 write x = 2^v x' with
x' a unit; then closure({3^n x}) = x U. A closed 3-invariant set is a
union of orbit closures; conversely every closed union of cosets x U
(with {0} optional -- it is fixed) is 3-invariant. This lattice is
huge, and no Furstenberg-type dichotomy can hold for the 3-action
alone: an isometry satisfies d(f^n x, f^n y) = d(x, y), so a single
epsilon-net is (n, epsilon)-spanning for every n and h_top = 0.

Saturation collapse: the coset x U is determined by v_2(x) and
x / 2^(v_2(x)) mod 8 -- level-3 residue data on the sphere
2^v Z_2^* (each sphere carries exactly two cosets of U). So the
smallest closed 3-invariant superset of any S is determined by, and
only by, the level-3 residue data of S per sphere (closure adds only
0, when occupied spheres accumulate there): saturating an orbit
closure to gain 3-invariance destroys all information beyond finitely
many residue levels -- the blind channel again. QED (1)

## (2) No chart makes C multiplicative; no conjugacy makes C affine

(2a) Suppose phi(x) = ux + v (u in Z_2^*, v in Z_2) satisfies
phi(x/2) = alpha phi(x) on 2Z_2 and phi(3x + 1) = beta phi(x) on
1 + 2Z_2 for some alpha, beta in Q_2. Each identity equates two
affine functions on an infinite set, hence identically. The even
branch gives u/2 = alpha u and v = alpha v; u a unit forces
alpha = 1/2, and then v = v/2 forces v = 0. The odd branch gives
3u = beta u and u + v = beta v, so beta = 3 and u = 2v = 0 --
contradicting u in Z_2^*. The +1 is essential and unremovable: each
single branch DOES linearize (the shift x -> x + 1/2 conjugates the
odd branch to y -> 3y, moving the defect wholly into the even branch,
which becomes y -> y/2 + 1/4); never both simultaneously.

(2b) Exact non-commutation defect: for x even, C(3x) = 3x/2 = 3C(x);
for x odd, 3x is odd, so C(3x) = 9x + 1 while 3C(x) = 9x + 3, defect
-2. Hence C commutes with no map x -> 3^m x (m >= 1) on any set
containing an odd point.

(2c) Entropy obstruction. A continuous endomorphism f of (Z_2, +)
satisfies f(n) = n f(1) on Z, hence f(x) = lambda x with lambda =
f(1) by density and continuity; |lambda|_2 <= 1 makes every affine
map x -> lambda x + c 1-Lipschitz. A 1-Lipschitz self-map of a
compact metric space has h_top = 0 (one epsilon-net is
(n, epsilon)-spanning for all n). But h_top(C) = h_top(golden-mean
shift) = log((1 + sqrt 5)/2) > 0 (largest eigenvalue of
((1, 1), (1, 0)); the conjugacy is L30). Topological entropy is a
conjugacy invariant, so no homeomorphism of Z_2 -- affine or not --
conjugates C to an affine map or group endomorphism of Z_2. In
particular (Z_2, +) admits no expanding continuous endomorphism at
all: the defining x2-x3 configuration -- two commuting EXPANDING
ALGEBRAIC endomorphisms of one compact group -- has no Z_2
counterpart, for group-structural reasons, unconditionally. QED (2)

## (3) The two-completion extension is a skew product with slaved fiber

(3a) No continuous extension to Z_3: 3^n -> 0 and 2 * 3^n -> 0 in
Z_3, but C(3^n) = 3^(n+1) + 1 -> 1 while C(2 * 3^n) = 3^n -> 0; a
continuous extension would force 1 = 0 at the common limit. The
natural two-completion object is therefore the skew product on
Z_2 x Z_3, with branch decided by the 2-adic coordinate (which
carries parity continuously): Chat(x, y) = (x/2, y/2) on 2Z_2 x Z_3
and (3x + 1, 3y + 1) on (1 + 2Z_2) x Z_3; it restricts to
(n, n) -> (C(n), C(n)) on the diagonal integers. Fiber maps on Z_3:
y -> y/2 is an isometry (2 is a 3-adic unit); y -> 3y + 1 is a
contraction with ratio 1/3 and fixed point -1/2.

(3b) Slaving congruence. The composed fiber map after k steps is
affine with linear part 3^(a_k)/2^(e_k) (the (a, e, rho) recursion is
parity-driven, identical to the base), so its 3-adic Lipschitz
constant is 3^(-a_k). In (R), modulo 3^j only the last j odd steps
survive (terms with 3-exponent >= j vanish); dividing by the 3-adic
unit 2^(e_k) and writing d_l for the number of even steps in the
window from the (l+1)-th most recent odd step to time k:

n_k = (3^(a_k) n_0 + rho_k) / 2^(e_k) == rho_k 2^(-e_k) ==
sum_{l=0}^{j-1} 3^l 2^(-d_l) (mod 3^j), valid whenever a_k >= j --
with NO dependence on n_0. The 3-adic position of the orbit to
precision 3^(-j) is an explicit window function of the recent past
itinerary alone.

(3c) Past formula and the graph consequence. Fix a two-sided
admissible itinerary and a fiber point y_0 compatible with it
(backward through an even step: y_(t-1) = 2 y_t, always possible;
backward through an odd step: y_(t-1) = (y_t - 1)/3, possible iff
y_t == 1 mod 3, and unique -- both fiber maps are injective). If the
past contains infinitely many odd steps, at times s_1 > s_2 > ...
(all < 0) with c_i = number of even steps in [s_i, 0), then applying
(3b) to windows [-N, 0) pins y_0 mod 3^i for every i, and the
congruences converge (the i-th term has v_3 = i - 1): the compatible
fiber is the SINGLETON Phi(past) = sum_{i >= 1} 3^(i-1) 2^(-c_i) in
Z_3. Checks: the formal all-odd past (a check of the formula only; it
is not admissible, since an odd step is always followed by an even one)
gives sum 3^(i-1) = 1/(1 - 3) = -1/2, the odd branch's fixed point;
every phase of the -7 cycle (itinerary
(10010)^infinity) evaluates to the corresponding cycle value. If the
past has only finitely many odd steps, the congruence chain stops at
a finite level and the compatible set is one 3-adic cylinder --
fibers never carry more than one cylinder of freedom.

Any past with odd-step density liminf >= log2/log6 > 0 -- the
invariant two-sided form of the divergence window class (L31) -- has
infinitely many odd steps, so over the entire relevant base the
invariant object is a GRAPH over the 2-adic/shift coordinate: zero
fiber entropy, no fiber invariant-set freedom. Adjoining Z_3 yields
no second dynamical direction; the rank of the system stays 1.
QED (3)

## (4) Solenoid annihilation: the +1-cocycle is a Z[1/6]-coboundary

Let Sigma_6 = (R x Q_2 x Q_3) / Delta(Z[1/6]) be the 6-solenoid
(Delta the diagonal embedding; Z[1/6] is discrete and cocompact, with
fundamental domain [0, 1) x Z_2 x Z_3; equivalently Sigma_6 is the
inverse limit of R / 6^n Z). Multiplication by any q = +-2^a 3^b is
an automorphism of Sigma_6 (q is a unit of Z[1/6], so it preserves
the lattice), and x2, x3 both have positive entropy there: the adelic
home of both expansions (stated for orientation; not used below).

Write [z] for the class of a rational z. For ANY C-orbit (n_k) in Z
(or any skew-product orbit with rational coordinates), the orbit
algebra gives, in Q, n_k - (3^(a_k)/2^(e_k)) n_0 = rho_k / 2^(e_k),
and by (R) the right side lies in Z[1/6] (in fact in Z[1/2]). Hence
[n_k] = (3^(a_k)/2^(e_k)) [n_0] in Sigma_6: the Collatz orbit in
Sigma_6 IS a bare multiplicative {2,3}-orbit; the +1-cocycle
k -> rho_k/2^(e_k) is a coboundary with values in the quotiented
lattice, and the quotient annihilates exactly the Collatz-specific
data.

Corollary (rigidity-blindness). Given ANY word (b_t) with counts
(a_k, e_k) -- window or not, integer-realizable or not -- the free
sequence q_k [n_0], q_k = 3^(a_k)/2^(e_k), is a well-defined sequence
in Sigma_6 with identical image data (base point [n_0], word
(a_k, e_k)). The Sigma_6-image of a hypothetical divergent orbit is
therefore realized by free multiplicative sequences unconditionally,
with no integrality behind them. A theorem whose hypotheses are
stated in Sigma_6 (invariance, closedness, or measure conditions on
objects built from the image) cannot have a conclusion violated by
divergent orbits but not by the free sequences, since the objects
coincide: no theorem about closed invariant sets, invariant measures,
or orbit closures in Sigma_6 -- Furstenberg/Berend-type in
particular -- can distinguish "a divergent Collatz orbit exists" from
a vacuous truth. The hypotheses of the x2-x3 rigidity tradition
become available exactly where the conjecture's content (integrality
of every n_k) has been erased.

General abelian recipient. Suppose a compact abelian group G receives
theta : Z -> G equivariantly, with x -> x/2 and x -> 3x defined
algebraically on the receiving structure. Then 2 and 3 are invertible
on the receiving subgroup, so theta extends to Z[1/6]; every
rho_k/2^(e_k) lands in theta(Z[1/6]), and theta(n_k) =
q_k theta(n_0) + theta(rho_k 2^(-e_k)) with the last term ranging
over the fixed countable subgroup theta(Z[1/6]) -- dense whenever
theta has dense image, reproducing the same erasure modulo closure.
The annihilation is not a defect of one model of the solenoid but of
the abelian-algebraic compactification route as such. QED (4)

## (5) The unlikely-intersection statement; both closing channels fail

(5a) Realizing sets nest to a point. For a finite admissible word w
of length k (bits b_0 ... b_(k-1), counts a_k, e_k, rho_k by (R)),
the set S_w = {x in Z_2 : itinerary of x starts with w} is exactly
one cylinder of level e_k + b_(k-1), contained in the congruence
class x == -3^(-a_k) rho_k (mod 2^(e_k)). Induction on |w| with
b_(-1) := 0: after a 1-bit the next bit is forced to 0 (3(odd) + 1
is even; the golden no-11 constraint), and S_(w0) = S_w with the
level unchanged, e_k + 1 = e_(k+1) + 0; after a 0-bit, on S_w the
value n_k(x) = (3^(a_k) x + rho_k)/2^(e_k) restricted to
x = c + 2^(e_k) u is n_k(c) + 3^(a_k) u, an odd linear coefficient,
so each parity of n_k cuts S_w exactly in half and S_(wb) is one
cylinder of level e_(k+1) + b_k. The congruence display is the orbit
algebra solved for n_0 mod 2^(e_k) (3^(a_k) is a unit). For an
infinite admissible word s, no-11 forces e_k >= (k - 1)/2 ->
infinity, so the S-prefixes nest to the single point x(s) =
pi^(-1)(s) = -lim_k 3^(-a_k) rho_k. Every finite stage meets Z+
unboundedly (every nonempty cylinder does -- L290(3b)): the
intersection is never obstructed at any finite level.

(5b) The statement. Let W = {s in Sigma_GM : liminf_k a_k(s)/k >=
log2/log6}, the one-sided divergence window class (L31). Then,
unconditionally: no divergent positive C-orbit exists iff pi(Z+)
does not meet W. For <=: L31 puts every divergent itinerary in W.
For =>: a positive orbit is convergent, eventually-cyclic, or
divergent (bounded implies eventually periodic -- a bounded set of
positive integers is finite, and the first revisited value starts
the cycle; L29); convergent orbits have tail (100)^infinity, so
liminf = 1/3 < log2/log6 (certificate 2^3 > 6); nontrivial positive
cycles sit strictly below log2/log6 (L31); so pi(n_0) in W forces
the orbit divergent. This is the exact intersection statement a
no-divergence theorem needs: the countable special set pi(Z+) must
avoid the tail-defined set W.

(5c) Topological channel fails. pi(Z+) is dense in Sigma_GM (Z+ is
dense in Z_2 -- every cylinder's defining congruence class contains
positive integers -- and pi is a homeomorphism). W is dense: for any
finite admissible word w, the point w(10)^infinity (glue with a 0 if
w ends in 1) has a_k/k -> 1/2 >= log2/log6 and lies in W inside w's
cylinder. W has empty interior: w(100)^infinity has a_k/k -> 1/3 <
log2/log6 (2^3 > 6), a non-W point in the same cylinder. Hence
closure(pi(Z+)) = closure(W) = Sigma_GM: passing to closed sets
erases BOTH constraints, and any rigidity statement quantifying over
closed invariant sets can see neither the special set nor the window.
The non-closedness is structural, not an artifact: W is a liminf
(tail) condition and pi(Z+) a countable dense trace; L290(4)'s pair
(X, X') exhibits the same erasure at the level of complete
finite-level data.

(5d) Measure channel gives null, never empty. Let D_k be the Haar
measure of the union of S_w over admissible words w of length k with
a_k(w)/k >= log2/log6. With beta = 23/60 < log2/log6 (integer
certificate 2^60 > 6^23), the theta-window is contained in the
beta-window, and Chernoff at z = 2 gives D_k <= 2^(-beta k) F_k with
F_k := sum over all admissible w of length k of 2^(a(w)) 2^(-e(w))
(each Haar(S_w) = 2^(-L(w)) <= 2^(-e(w)), and each in-window word
has 2^(a(w)) >= 2^(beta k)). Splitting F_k by last bit into
(P_k, Q_k): appending 0 multiplies a word's weight by 1/2, appending
1 (allowed only after 0) by 2, so P_(k+1) = (P_k + Q_k)/2,
Q_(k+1) = 2 P_k, (P_1, Q_1) = (1/2, 2) -- the transfer matrix
M = ((1/2, 1/2), (2, 0)). The vector v = (1, 781/500) satisfies
M v <= mu v componentwise for mu = 1281/1000 exactly:
(1 + 781/500)/2 = 1281/1000, and 2 <= mu * 781/500 iff
1000000 <= 1000461. Since (P_1, Q_1) <= (1000/781) v componentwise
(1/2 <= 1000/781; 2 = (1000/781)(781/500) exactly), induction
through the order-preserving nonnegative matrix M gives F_k =
P_k + Q_k <= (2562/781) mu^(k-1) < 3 mu^k for all k. Summability:
mu < 2^beta iff mu^60 < 2^23 iff 1281^60 < 2^23 * 10^180
(integer-checked). Borel-Cantelli in exact form: the pullbacks E_k
of the level-k beta-proxy unions have Haar(E_k) <=
C (mu 2^(-beta))^k summable, and pi^(-1)(W) is contained in
limsup E_k (a point of W has a_k/k > beta for all large k), so
Haar(pi^(-1)(W)) = 0.

The fence, precisely: the window set is Haar-null yet dense, and
pi(Z+) is countable (null for every atomless measure) yet dense.
First-moment and counting arguments therefore close at "the
divergence candidates have density zero" -- and can never reach
emptiness: whether a measure-zero dense set meets a countable dense
set is independent of all measure data. The channel's terminal point
is density-zero, not vacancy. (Atomic invariant measures on Sigma_GM
are periodic-orbit measures, i.e. cycles -- a different objective's
territory, out of scope here.)

(5e) Conjunction collapse. Membership of pi(n_0) in W for a positive
integer n_0 is verbatim the existence of a divergent orbit ((5b));
there is no intermediate object. Any decisive form of the
intersection statement must consume tail data (the liminf) AND trace
positivity (n_0 in Z+) simultaneously; each alone is provably
insufficient: (5c) and (5d) here, and L290's witnesses -- the pair
(X, X') for finite-level hypotheses, and nu_7 (the C-invariant
measure of the -7 cycle, odd-mass 2/5 inside the window by
2^5 < 6^2, periodic hence zero-entropy, with empty positive trace)
for measure hypotheses that do not consume trace positivity. QED (5)

## Where the failure is, and is not

None of the above says the x2-x3 rigidity theorems are weak: on
their home turf (R/Z, Sigma_6) they are available and strong. The
failure is a complementarity. Every compact abelian home of BOTH
expansions contains Z[1/6] densely-divisibly and therefore
trivializes the +1-cocycle (clause (4)); every home that keeps the
cocycle (Z_2, Z_2 x Z_3) provably supports only one expanding
direction, and it is non-algebraic (clauses (1)-(3)). Clauses (1c),
(5a), (5c) are the rigidity-side faces of the finite-level blindness
wall L290: the configuration language, the saturation of orbit
closures, and the level-k realizing sets are all finite-level
objects; decisive input must consume tails -- liminf data, full
languages, trace positivity. What a repair must build is recorded on
the doors.
