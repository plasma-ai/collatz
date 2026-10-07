---
name: theory/wall/wallb/d2_d3/L201_threshold_table/_proof
desc: |
  Proof of the door-3 anchor-family threshold: the elementary
  one-sided logarithm bounds, the exact anchor endpoint identity
  and response formula, the three-case contradiction at every
  c/t^p rate with explicit witness-depth arithmetic, and the
  two-sided correction-scale boundary (necessity by the adverse
  upper bound, achievability by the exhibit delta_C).
tags: []
sources: []
created: 2026-07-24T03:20:00Z
updated: 2026-10-07T20:43:14Z
---

# theory/wall/wallb/d2_d3/L201_threshold_table/_proof

***

Throughout, T is the shortcut map at q = 3, t(x) = bit_length(x) - 1,
and the MARF/template conventions are those of the claim page. All
displayed inequalities between rationals are exact; the only
transcendental quantity is L3 = log2 3, handled symbolically with
sign decisions by integer power comparison.

**Lemma E1 (adverse upper bound).** For rational y > 0:
log2(1 + y) < 2y.

*Proof.* ln(1 + y) < y, from e^y > 1 + y; and 1/ln 2 < 2, since
e < 4 gives ln 2 = (1/2) ln 4 > 1/2. Hence
log2(1 + y) = ln(1 + y)/ln 2 < 2y. QED.

**Lemma E2 (adverse lower bound).** For rational y > 0:
log2(1 + y) > y/(1 + y).

*Proof.* ln 2 < 1 (e > 2), so log2(1 + y) > ln(1 + y); and
ln(1 + y) > y/(1 + y) from e^{-z} > 1 - z at z = y/(1 + y). QED.

Both bounding sides are rational at rational y, so every
member-level inequality below is decided by exact rational
comparison, with the bound always on the side that weakens the
certified statement.

## The anchor family, exactly

Fix K >= 2, m >= 0, and a depth t >= K + m + 6. Anchor members are
x_0 == -1 mod 2^t (odd, since t >= 1). For such x_0 the potential
form x + 1 has nu2(x_0 + 1) >= t >= K + 1, and the covariance
nu2(T(x) + 1) = nu2(x + 1) - 1 for odd x with nu2(x + 1) >= 2 gives
parity word 1^K on the window: each of the K steps is the odd
branch. Composing the K odd branches,

2^K x_K = 3^K x_0 + c_K, with c_K = 3^{K-1} + 3^{K-2} 2 + ... +
2^{K-1} = 3^K - 2^K.

The window's log-increment is therefore
log2(x_K) - log2(x_0) = K(L3 - 1) + eps_C(x_0), where
eps_C(x_0) = log2(1 + y_C) and y_C = c_K/(3^K x_0) — rational,
positive, and Theta(2^{-t}) since x_0 >= 2^t - 1 while c_K < 3^K is
a constant of the template. The valuation reads: the potential
coordinate descends the ladder by exactly 1 per step (covariance),
so D_{x+1} = -K; every other form u in U_PRIMARY has u(x_0) and
u(x_K) congruent to u(-1) resp. u(x*) mod a power of 2 exceeding
their fixed valuations, pinning D_u = 0; and both endpoints are
== -1 mod 2^m, so Delta gamma = 0. Summing the three MARF atoms:

Delta R = alpha*K(L3 - 1) - K*B1 + alpha*eps_C(x_0)
        = E_C + alpha*eps_C(x_0), E_C := alpha*K(L3 - 1) - K*B1,

EXACTLY, with the entire member dependence in the correction term.
(The evidence re-verifies word, ladder, increment vector, endpoint
identity, and constancy in (t, w) on all 432 G2 grid entries,
whose largest member is 2^247 + 2^186 - 1 (bit-length 248, below
2^248), at q in {3, 5, 9}.)

## Theorem (i): every rate c/t^p contradicts

Let delta(x) = c/t(x)^p, c > 0 rational, p >= 0 integer, and let R
be any MARF with E_C >= 0. Validity above n0 demands
Delta R <= -delta(x_0) < 0 at every anchor member x_0 >= n0. Three
exact cases.

**Case E_C > 0.** By E1, Delta R >= E_C - |alpha|*2y_C(x_0). Since
y_C = Theta(2^{-t}) -> 0 while E_C is a fixed positive limit
expression, every sufficiently deep member has
|alpha|*2y_C(x_0) < E_C, hence Delta R > 0 > -delta(x_0):
contradiction, above every n0.

**Case E_C = 0, alpha >= 0.** Delta R = alpha*eps_C(x_0) >= 0 at
EVERY member: contradiction outright.

**Case E_C = 0, alpha < 0.** Now Delta R = -|alpha|*eps_C(x_0) < 0,
and the schedule must still be beaten: the member at depth t
violates as soon as delta(x_0) > |alpha|*eps_C(x_0), which by E1 is
certified by the rational comparison delta(x_0) >= |alpha|*2y_C(x_0).
Witness-depth arithmetic: c_K = 3^K - 2^K < 3^K and x_0 >= 2^t - 1
give y_C = c_K/(3^K x_0) < 1/x_0 <= 2^{1-t}. For
t >= 4p^2 one has 2^{t/2} >= t^p (at p >= 1 raise both sides of
2^{t/(2p)} >= t to the p-th power, true for t/(2p) >= log2 t, which
holds at t >= 4p^2; at p = 0, t^p = 1 <= 2^{t/2} trivially); for
t >= 2*log2(8|alpha|/c) one has 2^{t/2} >= 8|alpha|/c.
Multiplying, 2^t >= (8|alpha|/c) t^p, i.e.
c/t^p >= 8|alpha|*2^{-t} > |alpha|*2*2^{1-t} > |alpha|*2y_C. Hence
every t >= max(4p^2, 2*log2(8|alpha|/c), K + m + 6) is a witness
depth: at the canonical member x_0 = 2^t - 1, t(x_0) = t - 1 <= t,
so delta(x_0) = c/(t - 1)^p >= c/t^p and the comparison holds a
fortiori. Witnesses persist: the comparison only improves
with t (left side polynomial decay, right side exponential), which
the evidence re-checks at t + 60 and at members past 2^180 for all
100 committed grid cells — all CONTRADICTS.

In all three cases the anchor family alone refutes
delta(.)-validity. QED (i).

## Theorem (ii): the boundary is the correction scale

**Necessity.** Work at the cone boundary E_C = 0 with alpha < 0 (the
only case in (i) where the family's responses are strictly negative
and a schedule could conceivably fit under them). If delta is any
schedule the anchor family does not refute, then at every member
delta(x_0) <= |alpha|*eps_C(x_0), and by E1
delta(x_0) < |alpha|*2y_C(x_0) = |alpha|*2c_K/(3^K x_0): pointwise
along the family, delta = O(1/x_0) = O(2^{-t}). Every
polynomial-in-log rate c/t^p eventually exceeds any such bound
(exponential beats polynomial), which is exactly case three of (i).

**Achievability.** Define delta_C(x) := |alpha|*y_C(x)/(1 + y_C(x)).
This is rational at every member, strictly positive, vanishing, and
Theta(1/x). By E2, delta_C(x_0) < |alpha|*eps_C(x_0) at EVERY
member, so the cone-boundary instance — canonically alpha = -1,
B1 = -(L3 - 1) (a limit-expression value, handled symbolically in
Q[L3]), B0 = 0, which satisfies E_C = 0 identically — satisfies
Delta R = -eps_C(x_0) < -delta_C(x_0) at every anchor member: the
anchor face alone no longer refutes. The evidence verifies the
defining identity delta_C = |alpha|*y_C/(1 + y_C) and the strict
sandwich 0 < delta_C < |alpha|*2y_C exactly at every grid member.

**Two-sidedness, honestly.** The scale is a necessary ceiling with
an achievable witness, not a sufficient class: for a constant A
large enough, A*y_C/(1 + y_C) exceeds |alpha|*eps_C at every member
(E1 caps eps_C at 2y_C, so A = 3|alpha| already re-crosses), and
such a schedule dies again by case three's comparison. QED (ii).

## Why this closes only the anchor face

The threshold theorem deliberately quantifies over ONE family. The
schedule cannot touch R's response — the response is affine in
(alpha, B0, B1) with member-independent coefficients plus a
vanishing correction — so a schedule only lowers the bar the
response must clear. On the anchor face the bar can be lowered to
the correction scale and no further; but the DESC family's response
E_D = -K*alpha - K*B0 is EXACT with zero correction, and the two
jump families' responses grow linearly in t with zero correction,
so no positive schedule of any shape survives the full system:
that is the schedule-uniform kill, proved on
[[theory/wall/wallb/d2_d3/L202_schedule_uniform_kill/_index|L202]] via the
cancellation identity E_C + (L3 - 1)E_D = -K*B1 - K(L3 - 1)B0. The
door's escape coordinate — non-constant schedules cannot be
normalized away — is real but never load-bearing: the kill never
needed delta = 1, only delta > 0 pointwise at two exact families.
