---
name: theory/wall/adelic/L221_deep_agreement_rigidity/_proof
desc: |
  Proof of L221: R from the halo law (the discrepancy is a nonzero
  integer divisible by 2^ell), R1 by the size contradiction on a
  window, R2 by reading the drift j = D/2^A through both bounds
  (divisibility by 2^t, size below Lambda x_max) with the exact
  count of surviving drifts, and the corner certification by
  rational interval arithmetic (atanh series with tail bounds).
  Includes the worked counterexample showing R2's in-window
  candidate-word hypothesis cannot be dropped.
tags: []
sources: []
created: 2026-07-23T23:00:00Z
updated: 2026-10-07T19:52:53Z
---

# theory/wall/adelic/L221_deep_agreement_rigidity/_proof

[[theory/wall/adelic/L221_deep_agreement_rigidity/_index|..]]

***

Throughout, V is a word of length A with k ones, D = D_d(V, n) =
Delta(V) n - d C(V), and ell = ell(W(n), V^infinity). The halo law
([[theory/wall/adelic/L219_halo_law/_index|L219]]) gives v2(D) = ell for
every integer n, with D = 0 iff n = x_d(V).

## R: valuation rigidity

Let n be an integer with n != x_d(V). Then D = Delta(V) (n -
x_d(V)) != 0, and D is an integer (both Delta(V) n and d C(V) are).
By the halo law v2(D) = ell, so 2^ell divides the nonzero integer
D, hence 2^ell <= |D| = |Delta(V)| |n - x_d(V)|. QED (R).

The reading: agreement is 2-adic smallness of D, but D is a fixed
integer, so 2-adic smallness IS archimedean largeness. The place 2
donates a lower bound on |D| that grows exponentially in the
agreement, with no analytic input.

## R1: window rigidity

Suppose n and x_d(V) both lie in (X_0, x_max) with X_0 >= 0, and
ell >= log2(|Delta(V)| x_max). If n != x_d(V), then by R

2^ell <= |Delta(V)| |n - x_d(V)| < |Delta(V)| x_max,

since two points of (X_0, x_max) are at distance < x_max - X_0 <=
x_max. But 2^ell >= |Delta(V)| x_max by the hypothesis on ell — a
strict contradiction. So D = 0: n = x_d(V), the fixed point is the
integer n, its itinerary is V^infinity (L219, realization), and
T_d^A(n) = n closes an exact cycle whose elements are the orbit of
n. QED (R1).

On a finite integer window this computes exact reach sets. Window
(0, 100), d = -1, V = 11110111000 (A = 11, k = 7, C(V) = 2363 =
17 * 139, Delta = -139, x_d(V) = 17): the threshold is ell >=
ceil(log2(139 * 100)) = 14. For any window integer n != 17 the halo
law factors D = -139 (n - 17) with 139 odd, so the agreement is
v2(n - 17) <= log2(n + 17) < 7 — far below threshold. Hence the
reach set at depth 14 is exactly {17}, and each rotation of V whose
orbit element lies in the window reaches exactly that element (25,
37, 55, 82, 41, 61, 91, 68, 34); the rotation with fixed point 136
sits outside (0, 100), and its reach set at depth 14 is empty
(v2(n - 136) <= 7 for window n).

## R2: near-return classification

Hypotheses: Lambda = A ln 2 - k ln 3 > 0 (so Delta = 2^A - 3^k >
0), x_d(V) in (0, x_max) (the in-window candidate-word hypothesis),
n an integer in (0, x_max) with ell >= A + t.

Since ell >= A, the itinerary of n begins with V (L219, residue
normal form), so A shortcut steps from n follow the word V:
T_d^A(n) = (3^k n + d C(V)) / 2^A. Define the drift j by T_d^A(n) =
n - j; then

j = (Delta(V) n - d C(V)) / 2^A = D / 2^A.

Divisibility: v2(D) = ell >= A + t gives j in 2^t Z. Size: D =
Delta (n - x_d(V)) with both n and x_d(V) in (0, x_max), so |D| <
Delta x_max and

|j| < (Delta / 2^A) x_max = (1 - 3^k/2^A) x_max = (1 -
e^{-Lambda}) x_max < Lambda x_max,

using 1 - e^{-u} < u for u > 0. The surviving drifts are the
multiples of 2^t in the open interval (-Lambda x_max, Lambda
x_max): there are at most 2 Lambda x_max / 2^t + 1 of them (the
count 2 floor(B/2^t) + 1 with B = Lambda x_max). Once t > log2(
Lambda x_max), the interval contains no nonzero multiple of 2^t,
so j = 0, D = 0, and n = x_d(V) closes an exact cycle as in R1.
QED (R2).

Each additional letter of agreement past one period halves the
surviving drift interval — but the correct statement is the exact
count above, which is what the evidence checks.

## The in-window hypothesis cannot be dropped

Take (A, k) = (65, 41), d = +1. Then Delta = 2^65 - 3^41 =
420491770248316829 > 0 and floor(2^65 / Delta) = 87, so (0, 87] is
the zero-slack window for this cell. The gap satisfies 87 Lambda <
1: with x = Delta / 3^41, Lambda = ln(1 + x) < x - x^2/2 + x^3/3,
and the exact rational inequality 87 (x - x^2/2 + x^3/3) < 1 holds
(the value is < 0.99728; note 87 x > 1.003, so the crude bound
Lambda < x does NOT suffice — the quadratic term is needed, and the
lower bound 87 (x - x^2/2) > 0.99722 shows how little room there
is).

Every integer n in [1, 87] agrees with the periodization of its OWN
length-65 itinerary word V_n for at least 65 letters — t = 0 for
free. If R2 held without the in-window hypothesis on x_d(V_n), then
in the stratum k(V_n) = 41 it would force |j| < 87 Lambda < 1,
hence j = 0 and T_+^65(n) = n. That stratum is nonempty: n = 73 is
the unique integer in [1, 87] whose word has exactly 41 ones — and
T_+^65(73) = 80 != 73, drift of absolute size 7. (The other strata
k <= 40 are no counterexample even hypothesis-free: there Delta_k =
2^65 - 3^k is enormous, Lambda_k 87 >> 1, and R2 forces nothing.)

What fails is exactly the size half of the proof: |D| = Delta |n -
x_d(V)| < Delta x_max requires x_d(V) inside the window, and
x_+(V_73) = C(V_73)/Delta ~ 687.17 lies far outside (0, 87]. The
divisibility half survives (j is still an integer), but with the
fixed point expelled, |n - x_d(V)| ~ 614 replaces the window width
and the forced interval is vacuously wide. Minimal drift over the
whole window is 1 (many n), so the failure is not marginal.

## Corner certification

Hypothesis constants: q' = 205632218873398596256, p' =
325919355854421968365 (v2(q') = 5), X_0 = 2^71 - 1, x_max(92) =
5.1825e7 * 92^2 * delta^92 with delta = log2 3 (Simons-de Weger's
Theorem 3(d) ceiling for 91 <= m <= 515619, instantiated at m = 92;
imported as stated hypotheses). To be
certified: 2^26 < Lambda(q') x_max(92) < 2^27, where Lambda(q') =
p' ln 2 - q' ln 3 = ln 2 (p' - q' delta).

Enclosures are exact rationals from the atanh series: ln 2 = 2
atanh(1/3), ln(3/2) = 2 atanh(1/5), ln 3 = ln 2 + ln(3/2), with
atanh(1/q) = sum_{i < J} q^{-(2i+1)}/(2i+1) plus a tail bounded by
q^{-(2J+1)} / ((2J+1)(1 - q^{-2})). With J = 160 terms the tails
are below 3^{-321}, giving relative enclosure widths ~ 10^{-150} —
far more than the ~46 significant digits the sandwich needs (the
product is determined to within the enclosure width times ~2^100).
Dividing enclosures gives delta = ln 3 / ln 2 in a rational
interval; then p' - q' delta ~ 1.284108e-22 (equivalently p'/q' -
delta ~ 6.24468e-43: q' ~ 2.056e20 converts one to the other),
Lambda(q') ~ 8.900755e-23 = 2^{-73.250}, delta^92 by exact rational
powers, x_max(92) ~ 1.106273e30 = 2^{99.804}, and the product

Lambda(q') x_max(92) ~ 2^{26.553}, certified 2^26 < . < 2^27.

By R2, an integer in (X_0, x_max(92)) whose itinerary agrees for
p' + 27 letters with an in-window candidate word of the corner cell
closes an exact cycle: t = 27 gives 2^t > Lambda x_max. All
arithmetic is rational interval arithmetic — no floating point, no
linear forms in logarithms, no transcendence input. The 2-adic
leverage the corner cell itself supplies is exact and tiny:
v2(3^{q'} - 1) = v2(q') + 2 = 7 by the LTE ruler (recorded with the
calibration on
[[theory/wall/adelic/L218_adelic_dichotomy_void/_index|L218]]).
