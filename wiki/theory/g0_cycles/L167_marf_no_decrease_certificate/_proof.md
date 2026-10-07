---
name: theory/g0_cycles/L167_marf_no_decrease_certificate/_proof
desc: |
  Proof of L167: the four kill families (CLIMB, DESC, JUMP_X1,
  JUMP_X), the recession reduction, the exact Farkas combination
  with weights (1, L3-1, K, K(L3-1)) and right-hand side -L3, the
  K = 1 compound closure via the EVEN3X1 fifth family, the
  adaptive-window Proposition 2, and the robustness annexes.
tags: []
sources: []
created: 2026-07-23T17:20:00Z
updated: 2026-10-07T21:35:04Z
---

# theory/g0_cycles/L167_marf_no_decrease_certificate/_proof

[[theory/g0_cycles/L167_marf_no_decrease_certificate/_index|..]]

***

Throughout, T is the honest 2-branch map T(n) = (3n+1)/2 for n odd,
n/2 for n even; T' is the 3n-1 twin; nu2 is the 2-adic valuation; L3
denotes log2 3. Every sign decision on quantities of the form
a + b L3 (a, b rational) routes through the enclosure
84/53 < L3 < 485/306, proved by the integer comparisons
2^84 < 3^53 and 3^306 < 2^485. In particular L3 > 1.

## Statement

Fix a template tau = (K, m, U): a window length K >= 1, a modulus
exponent m >= 0, and a finite set U of integer linear forms
u(x) = c x + a with c odd >= 1. The MARF class of tau consists of the
potentials

R(x) = alpha log2 x + sum over u in U of beta_u nu2(u(x)) + gamma at
x mod 2^m,

with real alpha, beta_u and a table gamma indexed by Z/2^m. Call R
**delta-valid above n0** if R(T^K(x)) - R(x) <= -delta for every
integer x >= n0 (window starts range over all x >= n0, since every
integer heads an orbit).

**Theorem.** For every template (K, m, U) there is no triple
(R, delta > 0, n0) with R delta-valid above n0. The same holds for
the twin T' with mirrored families. The kill is uniform in n0,
needs no coercivity side condition, and extends to adaptive window
schedules k(x) <= K_max (Proposition 2).

## Setup: increment vectors

Over a window of length K starting at x_0 with parity word p (o odd
steps), only endpoint values of R matter:

Delta R = alpha (log2 x_K - log2 x_0) + sum over u of beta_u D_u +
gamma at (x_K mod 2^m) - gamma at (x_0 mod 2^m),

with D_u = nu2(u(x_K)) - nu2(u(x_0)). Exactly
x_K = (3^o x_0 + c_p) / 2^K with c_p >= 0 an integer determined by p,
so log2 x_K - log2 x_0 = o L3 - K + log2(1 + c_p / (3^o x_0)), and
the correction term is positive and vanishes monotonically as x_0
grows. Each family below lives in a residue class with arbitrarily
large members and only its infimum of Delta R matters, so the limit
coefficient o L3 - K is used exactly, carried symbolically as the
pair (-K, o); no rounding of L3 ever occurs.

**Precision note.** The kill only ever asserts "some window has
Delta R > -delta", and it produces families where the limit
expression is >= 0; members far enough out then have
Delta R > -delta for every fixed delta > 0. This is where
"uniformly in n0" comes from: every family below has members above
every n0.

## Lemmas

**P1 (climb potential is T-covariant).** For odd x with
t = nu2(x+1) >= 2: T(x) is odd and nu2(T(x)+1) = t - 1. Proof:
x + 1 = 2^t u with u odd gives T(x) = (3(x+1) - 2)/2 =
3 * 2^(t-1) u - 1, so T(x) + 1 = 3 * 2^(t-1) u.

**P2 (even potential).** For even x: nu2(T(x)) = nu2(x) - 1.
Immediate.

**P3-family (CLIMB).** For t >= K + m + 6 and w >= 0, the start
x_0 = 2^t (2w+1) - 1 has parity word 1^K, with
x_i = -1 mod 2^(t-i) and nu2(x_i + 1) = t - i. Its increment vector
is constant in (t, w): o = K (limit log coefficient K(L3 - 1) > 0),
D at x+1 equals -K, D_u = 0 for every other u in U_PRIMARY (u(x_i)
is congruent to u(-1) mod 2^(t-i), and u(-1) = a - c is nonzero with
fixed nu2; nu2(x_i) = 0), and both endpoints lie in class -1 mod
2^m, so the gamma increment vanishes.

**P4-family (DESC).** x_0 = 2^t (2w+1) with t >= K + m + 6: parity
word 0^K, o = 0 (limit log coefficient -K), D at x equals -K, every
other D_u = 0, both endpoints in class 0 mod 2^m.

**P5-family (JUMP_X1; the climb-entry jump).** x_0 =
2^K (2^t (2w+1) - 1): K even steps ending at x_K = 2^t (2w+1) - 1,
which is t deep in the climb potential while nu2(x_0 + 1) = 0. The
increment vector equals a base plus (t - t_min) times the unit
vector at the x+1 coordinate: the nu2(x+1) coordinate jumps by t,
every other coordinate is constant in t, and the endpoint classes
are constant for t > m. This is the unbounded upward jump of
trailing-ones potentials entering a deep climb.

**P6-family (JUMP_X).** Choose z odd with 3z + 1 = 2^(t+1) w~ (w~
odd; z = -inv(3) mod 2^(t+1), so every U_PRIMARY read at z is
2-adically pinned), and set x_0 = 2^(K-1) z: K-1 even steps, then
one odd step ending at x_K = 2^t w~, t deep in nu2(x) from
nu2(x_0) = K - 1. Realized direction: the unit vector at x, for
K >= 2 and also for K = 1 when 3x+1 is not observed (see the K = 1
section for the coupled case).

**P7 (recession reduction).** If a family v_base + s d (s ranging
over the naturals) of increment vectors is realized by windows with
arbitrarily large starts, then any R delta-valid above any n0
satisfies both (c, v_base) <= -delta and (c, d) <= 0, where
c = (alpha, beta, gamma) acts on increment vectors as in the Setup.
Proof: every member is realized above n0, so
(c, v_base) + s (c, d) <= -delta for all s; divide by s and let s
grow for the direction inequality; take s = 0 for the base.

## The kill at fixed K

Fix (K, m, U) with K >= 2 and U containing x and x+1 (smaller U:
drop the unused rows; general finite U: see the genericity section).
Suppose R is delta-valid above n0; normalize delta = 1. Writing C1
for the CLIMB base inequality, C2 for DESC base, C3 for the JUMP_X1
direction, C4 for the JUMP_X direction (all supplied by P7):

C1: alpha K(L3 - 1) - K beta at x+1 <= -1. C2: -K alpha - K beta at
x <= -1. C3: beta at x+1 <= 0. C4: beta at x <= 0.

Gamma terms cancel: the gamma increment is zero on CLIMB and DESC,
and directions carry no gamma. Take the nonnegative combination
1 (C1) + (L3 - 1) (C2) + K (C3) + K(L3 - 1) (C4): every variable's
coefficient cancels exactly -- alpha: K(L3-1) - K(L3-1); beta at
x+1: -K + K; beta at x: -K(L3-1) + K(L3-1) -- leaving
0 <= -1 - (L3 - 1) = -L3 < 0, a contradiction. The weights are
positive since L3 > 84/53 > 1, certified by the enclosure. QED.

The machine evidence re-derives this certificate at every grid cell
from live orbit members: the family vectors are recomputed from
fresh windows, the cancellation is redone per coordinate (including
all 2^m gamma columns), and the sign checks route through the
enclosure.

## General finite U: genericity, correctly scoped

Partition U into P1 (forms c(x+1)), P0 (forms c x), and the rest.
On CLIMB, D_u = -K exactly for u in P1, and the JUMP_X1 direction is
the sum of unit vectors over P1, so C1 and C3 hold with beta at x+1
replaced by B1 = sum of beta_u over P1; similarly C2 and C4 with
B0 = sum over P0. Remaining observables have D_u = 0 on both killer
windows once t exceeds a constant of U -- their values on the
windows are 2-adically pinned away from 0 -- provided the jump
targets are chosen 2-adically generic relative to U, which excludes
finitely many classes (the forms' roots and their at most K-step
preimages).

**Scoping.** The genericity argument holds for U whose forms' roots
and preimages are scale-independent of the window length. It fails
for window-length-tuned forms such as u = c(x + 2^K): on JUMP_X1
every legal start has u(x_0) = c 2^K 2^t (2w+1), so the read is
t-deep on the entire family -- the exclusion region contains every
legal jump target and no generic target exists; the linear program
then loses C3 for such U: JUMP_X1 realizes e_(x+1) - e_u in place
of e_(x+1) (D_u = -(K + t)), so C3 weakens to B1 - Bt <= 0, with Bt
the sum of beta_u over the forms c(x + 2^K) (all read alike). The
theorem nevertheless survives for scale-tuned forms via a per-form
family augmentation, an even-entry fifth family in the style of
EVEN3X1 below: x_0 = 2^K y with y = 2^K (2^(T-K) s - 1), s odd and
T > 2K + m. Its K steps are even (nu2(x_0) = 2K) and end at y;
u(x_0) = c 2^K (2^T s - 2^K + 1) has depth K and u(y) = c 2^T s has
depth T, so D_u = T - K grows with T, while nu2(x) falls from 2K to
K, the other U_PRIMARY reads are 0 at both even endpoints, and the
endpoint classes are fixed (x_0 = -2^(2K) mod 2^(K+T),
y = -2^K mod 2^T). P7 then gives C5: Bt <= 0, and C5 plus the
weakened C3 restores B1 <= 0; the combination closes as before with
C5 weighted K (1 in the K = 1 compound). The four standard families
and EVEN3X1 read the c(x + 2^K) forms at constant depth once
t > 2K. The fifth family needs the remaining forms of U not to
vanish 2-adically at -2^(2K) or -2^K, a finite exclusion like the
genericity one (a form vanishing there is itself tuned to the window
length); U_PRIMARY meets it at every K >= 1. For
U_PRIMARY = {x, x+1, x-1, x+3, 3x+1} and K >= 2 the standard
constructions are already generic (mechanically verified).

## K = 1: the shifted-observable coupling and the compound closure

For odd x, nu2(3x+1) = nu2(T(x)) + 1: the observable 3x+1 is the
one-step-shifted nu2(x) reading. At K = 1 the deep-nu2(x) entry is
an odd step whose start is therefore deep in 3x+1: the realized
JUMP_X direction is e_x - e_(3x+1), not pure e_x. Shifted potentials
nu2(u(T^j(x))) are linear-form observables in disguise, and window
length 1 aligns them.

With U = {x, x+1} the coupling is absent (3x+1 unobserved) and the
standard 4-family certificate applies verbatim.

With U = U_PRIMARY the kill closes with a compound certificate. The
**EVEN3X1 family** -- one even step x_0 = 2z to z, where
3z + 1 = 2^(t+1) w~ with w~ odd, so z = -inv(3) mod 2^(t+1) and
every other U_PRIMARY read at z is pinned constant from depth 4 on
-- realizes the direction +e_(3x+1). The combination

1 (C1) + (L3 - 1) (C2) + 1 (C3) + (L3 - 1) (e_x - e_(3x+1)
recession) + (L3 - 1) (e_(3x+1) recession)

cancels per coordinate -- alpha: (L3-1) - (L3-1); beta at x+1:
-1 + 1; beta at x: -(L3-1) + (L3-1); beta at 3x+1:
-(L3-1) + (L3-1) -- with right-hand side -1 - (L3-1) = -L3 < 0. QED.

**Twin at K = 1.** For U = U_PRIMARY: the twin's shifted reading is
nu2(3x-1) (for odd x, 3x - 1 = 2 T'(x)), which is not an observable
of U_PRIMARY, so the twin JUMP_X direction is uncoupled (pure e_x,
mechanically certified) and the standard 4-family certificate
applies verbatim. For U containing the legal form 3x - 1 the twin
has its own shifted-read coupling (nu2(3x-1) = nu2(T'(x)) + 1), and
the 4-family witness set is defeated there (e.g. the candidate
alpha = -3, beta_x = 4, beta_{x+3} = 4, beta_{3x-1} = 4); the kill
is the MIRRORED compound family EVEN3X1 (start 2z with
3z - 1 = 2^{t+1} * odd) — the mirror image of the primary side's
compound closure, per the theorem's mirrored-families clause.

## Proposition 2 (adaptive window length)

Suppose instead of fixed K the certificate may choose, for each
x >= n0, some window length k(x) <= K_max with
R(T^(k(x))(x)) - R(x) <= -delta (amortized descent). This is no
longer a linear program over one template, but the kill goes
through by a sign dichotomy on B1 = sum of beta_u over P1, B0 = sum
over P0, and B31 = sum of beta_u over the shifted forms c(3x+1) in
U:

- **B1 > 0:** start at the climb-entry predecessor
  x_0 = 2 (2^t (2w+1) - 1). For every k <= K_max the k-window from
  x_0 ends inside the climb at trailing-ones depth t - k + 1, so
  Delta R(k) = B1 (t - k + 1) + terms bounded uniformly in t. As t
  grows, every choice k <= K_max gives Delta R(k) -> +infinity:
  dead. This is the climb-entry jump in its native,
  amortization-proof form.
- **B1 <= 0 and alpha >= 0:** start deep inside CLIMB:
  Delta R(k) = k (alpha (L3 - 1) - B1) >= 0 > -delta for every k:
  dead.
- **B0 > 0:** the start must dodge the shifted read that shadows
  every odd entry into deep nu2(x) one step earlier (the K = 1
  coupling). Sub-dichotomy on B31:
  - **B31 <= 0:** start at the DESC-entry predecessor z itself (odd,
    3z + 1 = 2^(t+1) w~ as in the JUMP_X construction). Every
    k <= K_max ends at the even point 2^(t-k+1) w~, so
    Delta R(k) = B0 (t - k + 1) - B31 (t + 1) + alpha (L3 - k) +
    terms bounded uniformly in t, which tends to +infinity since
    B0 > 0 and -B31 >= 0: dead.
  - **B31 > 0:** start one even step higher, x_0 = 2z (the EVEN3X1
    start). The window k = 1 ends at z, deep in 3x+1:
    Delta R(1) = B31 (t + 1) + bounded terms tends to +infinity;
    every k >= 2 passes the DESC entry:
    Delta R(k) = B0 (t - k + 1) + bounded terms tends to +infinity:
    dead.
- **B0 <= 0 and alpha < 0:** start deep inside DESC:
  Delta R(k) = -k (alpha + B0) > 0: dead.

Reads outside the x, x+1, 3x+1 classes are pinned constants from
depth 4 on for U_PRIMARY, and for general finite U for t past a
constant of U under the genericity scoping above; gamma endpoint
classes are fixed for t large. Neither sub-case of the third case
consumes a sign of alpha or B1, so the four cases cover all
candidates over (alpha, B0, B1, B31). QED.

**Status.** Proposition 2 is a prose-level argument on top of the
mechanized fixed-K kill: the four sign cases stand as analysis and
are not themselves mechanized (the evidence mechanizes the coupling
identity and the EVEN3X1 direction it consumes). Consumers should
cite it as prose, not as a certificate.

## Annexes (robustness: no nearby escape)

- **A. Coercivity.** The patched validity notion is delta-decrease
  AND coercivity; the theorem kills decrease alone, hence the
  conjunction a fortiori. Margin exploration (floating-point,
  evidence-layer only, no claim content) locates the binding face at
  the deep climb window: with alpha >= 1 imposed, the best
  normalized candidate overshoots by exactly K(L3 - 1) at every
  tested template.
- **B. Cutoff observables.** min(nu2(u(x)), c) is a function of
  x mod 2^(c+1), absorbed into gamma at m >= c + 1 -- covered by the
  m sweep; no escape.
- **C. Rescaled potentials phi(nu2(u)), phi increasing.** Sublinear
  phi: the climb window's phi contribution vanishes while
  alpha K(L3 - 1) stays; kill unchanged. Superlinear phi: with
  beta < 0 coercivity fails (R tends to -infinity along the deep
  classes), and the jump direction forces beta <= 0; so beta = 0.
  No escape.
- **D. Lexicographic stacks.** A lex-valid stack's top component
  needs (c_1, v) <= 0 on all realized vectors; CLIMB and DESC force
  alpha_1 = 0 (both signs), the jump directions force the potential
  blocks to 0, and crash pairs (deep-start families with in-window
  crashes, e.g. nu2(x-1) falling from t >= 2 to 0 in one odd step
  via 3(x-1) + 2) force every other beta to 0 from both sides; a
  pure-gamma top needs gamma non-increasing along the mod-2^m
  projection digraph, which is strongly connected (mechanized for
  m in {0, 2, 4}, both maps), so gamma_1 is constant and the top is
  trivial; induct down the stack. Prose-level annex: the crash
  families sit outside the committed certificate set, like
  Proposition 2.
- **E. The 3n-1 twin (sign validation).** Everything mirrors under
  negation (the twin's climb runs on x = +1 mod 2^t with potential
  nu2(x-1)); mirrored certificates verified at (K, m) = (8, 2) and
  (12, 4) and at K = 1. Stated honestly: the class cannot certify
  the twin's conjectured behavior either -- descent into the
  {1, 5, 17} basins above n0 = 17 (itself an open conjecture,
  verified computationally) is also killed as a certificate target,
  since the kill is uniform in n0 and blind to the sign of the
  additive constant. The theorem is
  an expressiveness death of the certificate language (finitely many
  nu2-of-linear-form atoms cannot absorb the climb-entry jump), not
  a sign statement about Collatz truth.

## Order/positivity versus congruence-only clauses

The mod-2^K congruence relaxation of the cycle system is satisfiable
for both signs, so integer refutations must consume order or
positivity somewhere. The MARF format's clause inventory:
congruence-only clauses are the gamma table and every nu2(u(x))
atom (functions of x through 2-adic data alone);
order/positivity-consuming clauses are the alpha log2 x term (the
Archimedean magnitude of a positive integer ordered by size), the
decrease-over-a-well-order semantics of delta-validity itself, and
the coercivity side condition. The theorem sharpens this into a
statement about the class: the congruence-only sub-class (alpha = 0)
dies immediately -- CLIMB forces B1 >= 1/K > 0 against the jump's
B1 <= 0 -- and the full class dies because the available congruence
atoms cannot shield the single order-consuming atom from the
climb-entry jump, in both signs of alpha. Surviving formats need
richer order-coupled atoms, not more congruence data (see the doors).

## Mechanical confirmation

The evidence re-derives all 32 certificates from live orbit members:
21 grid cells (K in {2, 3, 4, 6, 8, 10, 12} times m in {0, 2, 4},
honest map, U_PRIMARY), 3 cells at K = 1 with U = {x, x+1}, 3
compound cells at K = 1 with U_PRIMARY, 3 twin cells at K = 1, and
the twin spot checks (8, 2) and (12, 4). Family vectors are computed
from fresh windows (starts beyond 2^200 in full mode, far above any
conceivable n0), constancy and direction claims are checked per
coordinate, the Farkas cancellation is redone exactly in Q[L3], and
every sign routes through the integer-power enclosure. Mutations
(corrupted family data, wrong weights, dropped rows, flipped signs)
are verified to break the checker.
