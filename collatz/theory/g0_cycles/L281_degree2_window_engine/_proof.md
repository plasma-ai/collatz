---
name: theory/g0_cycles/L281_degree2_window_engine/_proof
title: Proof of L281 (degree-2 window engine)
desc: |
  Proof of L281: the setting and quotient relations; Lemma T (stepper
  closed form, by induction -- the step rules are T_c applied to the
  form, with pinned/deep read dichotomy and the eta bound); the
  pre-registered family basis (10 depth-recession + pinned CRASH_X1
  classes); Lemma R (row semantics, by affine-in-S sections and ray
  limits); Lemma G (gauge lemma: lineality, the explicit gameability
  witness, the gauge-fix repair); Lemma D2-2 (guard inertness via
  the inline covariance lemma).
tags: []
sources: []
created: 2026-07-23T18:05:31Z
updated: 2026-07-23T18:05:31Z
---

# Proof of L281 (degree-2 window engine)

***

## Setting

Map: the 2-branch map T_c on positive integers, c = +-1: odd
x -> (3x + c)/2, even x -> x/2. A template is a pair (K, m): K the
window length (K consecutive T_c-steps), m the residue modulus
exponent. Atoms at a point x: a_L(x) = log2 x; a_u(x) = nu2(u(x))
for u in U6 = {x, x+1, x-1, x+3, 3x+1, x+2^K} (the last is the
window-length-tuned observable); gamma_h(x) = [x == h mod 2^m] for
h in {0, ..., 2^m - 1}. A degree-2 certificate is a real linear
combination R of degree <= 2 monomials in the atoms, taken on the
quotient by the identically-zero products below. The response of R
over a K-window is Delta R = R(endpoint) - R(start), determined by
endpoint atom values only.

The question per template, stated for context (the verdicts are not
part of this claim): does any such R with gauge-fixed alpha >= 1
(Lemma G) have sup over realized windows above some n0 of
Delta R < B := K(L3 - 1), L3 := log2 3? At degree 1 the binding
all-ones-face margin equals -K(L3 - 1) (the Farkas value of the
linear system); "no" at a template means degree 2 aliases the linear
bar there. The reading is n0-UNIFORM, as in L167 (the MARF
no-decrease certificate): every committed family has members above
every threshold, and a certificate is refuted only by a violating
FAMILY (a class with unbounded members whose tail stays at or above
the bar), never by finitely many small windows.

## Quotient relations

nu2(x) * nu2(u(x)) = 0 identically for u in {x+1, x-1, x+3, 3x+1}:
if nu2(x) > 0 then x is even, so x +- 1, x + 3 and 3x + 1 are odd.
These four monomials are excluded from the basis (and the engine
additionally computes their responses over every family and asserts
them syntactically zero -- 4 checks per family, so 56 per template at
K = 2 and 72 at K in {4, 8}). gamma_h * gamma_h' collapses to the
gamma table (indicators of the same modulus), so gamma x gamma
monomials are excluded; the degree-2 gamma block is
gamma_h * (a_L or a_u) only. Monomial counts: 31 at m = 0, 63 at
m = 2.

## Lemma T (stepper closed form)

Let a family seed be x_0 = (2^(t + g_off) u + B_0)/D_0 with D_0 in
{1, 3}, B_0 an integer, and u the free part (odd u = 2w + 1, or the
class-progression variable v for pinned-class families, whose fixed
top part is folded into B_0). Then along the K-window (sign c),
every iterate has the EXACT closed form

x_i = (3^(o_i) 2^(G - sh_i) u + B_i) / D_i, with G := t + g_off,

where (o_i, sh_i, B_i, D_i) follow mechanical rules from
(0, 0, B_0, D_0): parity of x_i = parity of B_i (valid while
G - sh_i >= 1); odd step: o -> o + 1, sh -> sh + 1,
B -> (3B + cD)/2, D fixed; even step: sh -> sh + 1, B -> B/2.
Consequently, for G - sh_i large against |B_i| and the reads:

- every nu2 read is mechanical: nu2(c_u x_i + a_u) =
  nu2(c_u B_i + a_u D_i) when that integer is nonzero and its nu2 is
  below G - sh_i (PINNED read), and = G - sh_i when
  c_u B_i + a_u D_i = 0 (DEEP read; legal only for odd free part u,
  since nu2(u) = 0 is needed);
- gamma classes are pinned: x_i mod 2^m = B_i D_i^(-1) mod 2^m;
- a_L(x_i) = (G - sh_i) + (o_i - d3_i) L3 + S + eta_i with
  S := log2 u, D_i = 3^(d3_i), and |eta_i| <= 2|B_i| /
  (3^(o_i) 2^(G - sh_i) u); the bound needs the ratio
  z_i := B_i / (3^(o_i) 2^(G - sh_i) u) to satisfy |z_i| <= 1/2,
  which each family's t_min floor (and the pinned-class member floor
  v >= 8 * 3^K) enforces.

*Proof.* Induction on i: the step rules are literally T_c applied to
the closed form. Odd case: (3x + c)/2 = (3A 2^g u + (3B + cD))/(2D)
with A = 3^o, g = G - sh; 3B + cD is even iff B is odd iff x is odd
(D odd, and the u-side term is even while g >= 1). Even case: divide
by 2 (B even). Parity of x_i = parity of B_i D_i^(-1) = parity of
B_i since D_i is odd. Reads: c_u x_i + a_u =
(c_u A 2^g u + (c_u B_i + a_u D_i))/D_i with A and D_i odd, so its
nu2 is decided by whichever side is 2-adically smaller: the pinned
case when the integer c_u B_i + a_u D_i has nu2 below g, the deep
case (nu2 = g exactly) when it vanishes and nu2(u) = 0. The a_L
display is log2 of the closed form: log2 x_i = log2(3^(o_i)
2^(G-sh_i) u / D_i) + log2(1 + z_i), and |log2(1 + z)| <= 2|z| for
|z| <= 1/2. QED.

Lemma T turns the degree-1 ledger's per-family derivations into one
mechanical derivation that carries VALUES, not only increments -- at
degree 2 endpoint values enter products, so this is the load-bearing
upgrade. The evidence re-derives the degree-1 rows of the core
families from hand-computed expectations and matches the engine
coordinate-for-coordinate.

## The pre-registered family basis

Depth-recession seeds (u odd, parameters (t, S), both recessive;
members above every n0): CLIMB x_0 = 2^t u - c (the binding all-ones
face); DESC x_0 = 2^t u (halving face); JUMP_X1 x_0 = 2^K(2^t u - c)
(climb-entry jump); JUMP_X x_0 = 2^(K-1) z with 3z + c = 2^(t+1) u
(deep-x entry); EVEN3X1K x_0 = 2^K z with 3z + c = 2^(t+1) u
(deep-3x+1 entry); JUMP_2K x_0 = 2^(2K)(2^t v - 1) (scale-tuned
deep-x+2^K entry); DEEP_XM1 x_0 = 2^t u + c (deep-x-1 start);
DEEP_XP3 x_0 = 2^t u - 3c (deep-x+3 start, crashing to the
x+1-climb at depth t - 3); DEEP_3X1 x_0 = (2^t u - c)/3 (deep-3x+1
start); CRASH_2K x_0 = 2^t u - 2^K (deep-x+2^K start, crashing
t -> 0 over the all-zeros word).

Pinned-class seeds (size recession only): CRASH_X1(t0, u*):
x_0 = 2^(t0)(u* + 2^M v) - c with t0 in {1, 2, 3, K} n [1, K], two
admissible u* per t0 (chosen so every read of every window state is
pinned), M = 2K + m + 12. The depth cap t0 <= K is STRUCTURAL: by
the covariance lemma inside D2-2 below, an odd x at depth
nu2(x + c) = t heads c-INTO-1 chains of odd-step length r >= t, so
an x+1-crash cannot start deeper than the window. The DEEP_* seeds
realize crash content as endpoint reads: at degree 2 only ENDPOINT
reads matter, so the correct realization of "nu2(x - 1) crashes" is
the deep-START family whose endpoint read drops (DEEP_XM1 runs
t -> t - K with only K/2 odd steps at even K; the response of
a_L * a_xm1 has t-slope (K/2)(L3 - 4) < 0 -- killing constant-level
absorbers the six plain families cannot see).

Family count: 10 depth-recession + 2 per admissible t0, i.e. 14
families per template at K = 2 and 18 at K in {4, 8}.

## Lemma R (row semantics)

Over a family with parameters (t, S), the response of any
degree <= 2 monomial is EXACTLY a polynomial in
span{t^2, tS, t, S, 1} with coefficients in Q[L3] (degree <= 2 in
L3), plus a correction that vanishes along both rays (t -> inf at
fixed w; w -> inf at fixed t). S^2 cannot occur: both endpoints
carry the same S-slope 1 in a_L, so the S^2 coefficient cancels in
the difference (asserted syntactically by the engine). Write the
certificate's response P(t, S) = c_tt t^2 + c_tS tS + c_t t +
c_S S + c_0 (all coefficients linear in the certificate q). Then
"P <= B on the family's realized tail" (for SOME threshold -- the
n0-uniform reading) holds IFF

sigma: [c_tS < 0] or [c_tS = 0 and c_S <= 0], AND V: [c_tt < 0] or
[c_tt = 0, c_t < 0] or [c_tt = 0, c_t = 0, c_0 <= B],

and bar-BEATING (sup < B) additionally forces the constant-level
row STRICT (c_0 < B), since realized responses approach the limit
c_0 along the ray, so sup >= c_0. For pinned-class families
(S-recession only): [c_S < 0] or [c_S = 0 and c_0 < B].

*Proof.* P is affine in S at fixed t with slope
sigma(t) = c_tS t + c_S, and S is unbounded on every fixed
t-section: necessity of sigma(t) <= 0 for all large t, which is the
sigma disjunction. The S = 0-section value V(t) = c_tt t^2 + c_t t +
c_0 <= B for all large t is the V disjunction. Conversely
sigma <= 0 and V <= B on the tail give P = V + sigma S <= B on the
whole quadrant tail. Corrections vanish along the rays (Lemma T's
eta bound), so limit coefficients inherit the nonstrict
inequalities, and sup >= lim gives the strict constant rows for
bar-beating. QED.

The decision layer over these rows -- the branch tree that is the
product over families of the disjunctions, with DEATH of a branch
certified by an exact Motzkin combination over Q[L3] -- is mechanical
given Lemma R but is a separate result: the plain-block decision is
[[theory/g0_cycles/L282_degree2_quadratic_alias_verdict/_index|L282]] and
the signed-block decision is
[[theory/g0_cycles/L283_degree2_signed_block_verdict/_index|L283]].

## Lemma G (gauge normalization)

The gamma block satisfies the FUNCTION-LEVEL identities
sum_h gamma_h(x) M(x) = M(x) for every atom M, and
sum_h gamma_h(x) = 1 (partition of unity). Hence the column space of
D2(K, m > 0) has nontrivial lineality, and the literal coefficient
q_aL is NOT well-defined per certificate: adding
lambda (sum_h gamma_h a_L - a_L) changes the literal q_aL by -lambda
while leaving the function unchanged. Holding q_aL = 1 while pushing
every per-class gamma_h * a_L weight negative produces a certificate
that is FUNCTIONALLY (1 + g) log2 x + ... with mean g < 0 -- a
sub-unit effective log-slope -- so the literal normalization
alpha >= 1 is GAMEABLE at degree 2. Concretely (the evidence's
witness): at (K, m) = (2, 2), q0 := a_L + sum_h w_h gamma_h a_L with
w_h = -2/5 for every h has literal q_aL = 1 but equals (3/5) a_L as
a function; its response over every committed family is exactly 3/5
of the a_L response, in particular (3/5) K(L3 - 1) < K(L3 - 1) = B
on CLIMB -- it "beats the bar" spuriously. Historically an ungauged
float-LP search at this template returned exactly such pseudo-life,
which four verified residue-class cuts progressively exposed as a
rescaled low-slope certificate rather than mathematics beating the
bar.

Repair: GAUGE-FIX the lineality -- impose
sum_h q_(gamma_h * M) = 0 for every atom M and sum_h q_(gamma_h) = 0
as equality rows. Every certificate has a unique gauge
representative (shift the class-means into the linear block:
q_M -> q_M + mean_h(q_(gamma_h * M)), q_(gamma_h * M) ->
q_(gamma_h * M) - mean; the projection is idempotent and preserves
the function since the shifted-off part is exactly a lineality
element). Alpha is then the well-defined MEAN log-slope, and
alpha >= 1 is the honest degree-2 reading of the unit-log-slope
normalization: the witness q0's gauge representative has
alpha = 3/5 < 1 and is rejected. At m = 0 the gauge is empty and the
question is unchanged. QED.

## Lemma D2-2 (guard inertness)

*Covariance lemma (inline).* For odd x with t := nu2(x + c) >= 2,
T_c(x) = (3x + c)/2 is odd with nu2(T_c(x) + c) = t - 1. Indeed
3x + c = 3(x + c) - 2c has nu2 = 1 (the first term has nu2 = t >= 2,
the second nu2 = 1), so T_c(x) is odd; and T_c(x) + c =
(3x + 3c)/2 = 3(x + c)/2 has nu2 = t - 1. Hence a depth-t odd member
starts with t consecutive odd values x_0, ..., x_(t-1) (depth
decrements to 1; at depth 1 the next value may be even), so any
c-INTO-1 chain it heads has odd-step length r >= t.

*Lemma.* Fix any r_cap and any coefficient vector on
INTO-1-cell-guarded margin columns {G_(r,E) : r <= r_cap} (columns
that vanish off chains of odd-length r <= r_cap). On every deep
member of every recession family (germ depth t > r_cap), every
guarded column evaluates to zero, so the guarded block contributes
ZERO to every recession-level constraint: no fixed-r-cap guarded
system can move the binding-face LP value, and epsilon-absorption
requires r-UNIFORM signed generators.

*Proof.* By the covariance lemma, a deep member at depth t > r_cap
heads chains with r >= t > r_cap; the guard kills the column there.
QED.

## Machine check

`evidence/main.py` re-implements the engine (state stepper, family
catalog, monomial responses over Q[L3], certified dyadic log2
enclosures with sign decisions on an escalation ladder) and an
INDEPENDENT direct checker (raw big-int windows: the map, nu2, mod,
and interval log2 re-implemented without the stepper's state
algebra), and verifies, per template (K, m) in {2, 4, 8} x {0, 2}
and both signs where stated:

- Lemma T: exact closed-form equality x_i D_i = 3^(o_i)
  2^(G-sh_i) u + B_i at every window state of every family across a
  (t, w) grid with w up to ~2^180; parity word, every pinned read
  (value and validity margin), every deep read, gamma pins, and the
  eta ratio |z_i| <= 1/2, all exact.
- Quotient battery: the four excluded products vanish identically on
  realized members, and their symbolic responses are syntactically
  zero over every family (56 checks at K = 2, 72 at K in {4, 8}).
- Lemma R: S^2 cancellation asserted syntactically for every
  monomial; realized vs symbolic responses -- EXACT integer equality
  for log-free monomials, certified-enclosure containment with the
  explicit propagated eta bound for a_L-involving monomials; the
  hand-derived degree-1 expectations of the core families (CLIMB,
  DESC, JUMP_X1) match the engine coordinate-for-coordinate.
- Lemma G: partition-of-unity and absorption identities on realized
  members; the witness q0 -- literal alpha = 1, response = 3/5 of
  the a_L response on every family (exact), spurious bar-beat on
  CLIMB decided in Q[L3]; the gauge projection -- idempotent,
  function-preserving (responses invariant family-by-family), gauged
  alpha = 3/5 < 1 rejected; m = 0 basis carries no gamma monomials.
- Lemma D2-2: nine deep members (t in {10, 20, 40}, three per
  depth), first t iterates odd (covariance realized), full honest
  orbits to 1, r >= t at every member (margins r - t up to ~170),
  the c = +1 residual identity rho = 2^(r+E) - 3^r x > 0 en route,
  and guarded-column vanishing at r_cap in {5, t - 1}.

Exit 0 = all green; the default run covers all six templates, both
signs, with w up to ~2^180 (~7 s, 400,293 engine checks); `--quick`
covers the K = 2 templates on a reduced grid (~1 s, 25,105 checks).
