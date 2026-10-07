---
name: theory/models_computation/L139_tie_forcing_theorem/_proof
desc: |
  Proof of L139 (tie-forcing): degrees cannot survive the -1
  self-loop of T, zero degree floods forward through the realized
  digraph, an explicit CRT walk carries the flood from -1 into the
  0-mod-W classes, and the halving cycles there (2 is invertible
  mod the odd part) equalize the constants — forcing exact ties
  with flat 2-adic data. With the corollaries S (strict kill) and
  MS (no per-residue-polynomial MS boundary via L138).
tags: []
sources: []
created: 2026-07-23T17:30:00Z
updated: 2026-10-07T22:41:48Z
---

# theory/models_computation/L139_tie_forcing_theorem/_proof

[[theory/models_computation/L139_tie_forcing_theorem/_index|..]]

***

Statement, conventions, and the definitions of "weakly T-monotone,"
"eventually per-residue polynomial," and "realized edge / realized
digraph" are on the
[[theory/models_computation/L139_tie_forcing_theorem/_index|claim page]].
Throughout, T is the shortcut map, A is weakly T-monotone and
eventually per-residue polynomial with modulus M, threshold N0, and
polynomials P_r, and v_2 is the 2-adic valuation.

## Preliminaries

**Refinement.** Replacing M by any multiple preserves the
eventually per-residue-polynomial form with the same threshold:
each finer class inherits the polynomial of the coarser class
containing it. Fix P = lcm(4, M) = W P' with W = 2^v, v >= 2, P'
odd; all classes below are mod P.

**Pure parity and realized edges.** P is even, so every class s
mod P is pure-parity. For odd s, T sends the members n = s + jP to
class (3s+1)/2 mod P for even j and to (3s+1)/2 + P/2 mod P for odd
j; for even s, to s/2 or s/2 + P/2 likewise. Each of the two image
classes is hit by an infinite AP of members: these are the realized
edges. Along a realized edge s -> s', both n and T(n) tend to
infinity (T(n) >= (n-1)/2), so all sufficiently large instances
have n >= N0 and T(n) >= N0, and weak monotonicity reads as the
polynomial inequality P_s(n) >= P_s'(T(n)) along an infinite AP of
n, with T(n) = (3n+1)/2 (s odd) or n/2 (s even) — an affine image
of n with positive slope.

**Growth comparison.** Write d_s = deg P_s, and P_s = c_s when
d_s = 0. Along any realized edge s -> s':

- (G1) If d_s >= 1 then the leading coefficient of P_s is positive:
  the class s has unbounded members and A takes values in Q_{>=0},
  so a negative leading coefficient would drive values to -infinity.
- (G2) If d_s = 0 then d_s' = 0, and c_s >= c_s': if d_s' >= 1 then
  P_s'(T(n)) tends to +infinity by (G1) while the left side stays
  c_s, contradicting P_s(n) >= P_s'(T(n)) on a tail; the constant
  comparison follows by taking limits along the edge.

(A third free fact — degrees never increase along realized edges —
holds by the same domination argument but is not needed below.)

## Step 1: the -1 self-loop kills the degree at -1

The class s* = -1 mod P is odd (P is even). For n == -1 (mod 2P),
write n = 2Pk - 1: then T(n) = (3(2Pk - 1) + 1)/2 = 3Pk - 1 == -1
(mod P). So s* -> s* is a realized edge — a self-loop whose source
and target carry the SAME polynomial P_{s*}. Suppose
d := d_{s*} >= 1, with leading coefficient L > 0 by (G1). Along the
self-loop's AP, the difference P_{s*}(n) - P_{s*}((3n+1)/2) is a
polynomial in n with leading coefficient L (1 - (3/2)^d) < 0, so it
tends to -infinity — contradicting weak monotonicity, which makes
the difference nonnegative on a tail. Hence P_{s*} is a constant
c_{s*}.

## Step 2: zero degree floods forward

By (G2) applied inductively, every class forward-reachable from s*
in the realized digraph carries a constant polynomial, and the
constants are weakly decreasing along every realized edge between
such classes.

## Step 3: an explicit walk from -1 into the 0-mod-W classes

Let h = 3^{-v} mod 2^v (an odd residue, since 3 is a unit mod 2^v).
By CRT (gcd(P', 2^v) = 1) pick u_0 > 0 with u_0 == 0 (mod P') and
u_0 == h (mod 2^v), and consider the odd integers
u = u_0 + (2^v P') m for m = 0, 1, 2, .... Put n(u) = 2^v u - 1.
Then:

- n(u) == -1 (mod P): n + 1 = 2^v u == 0 (mod 2^v P').
- v_2(n + 1) = v exactly (u is odd), so the first v T-steps from n
  are odd steps: by induction, n_j := T^j(n) = 3^j u 2^{v-j} - 1
  for 0 <= j <= v — for j < v this is odd (even times odd, minus
  one), and T(n_j) = (3^{j+1} u 2^{v-j} - 2)/2 =
  3^{j+1} u 2^{v-j-1} - 1.
- Each n_j sits in a class rho_j mod P independent of m: varying u
  by 2^v P' varies n_j by 3^j 2^{2v-j} P', which is divisible by
  2^v P' = P for j <= v. So each consecutive pair
  rho_j -> rho_{j+1}, j < v, is a realized edge (instances indexed
  by m, tending to infinity, all odd steps).
- The landing class is 0 mod W: n_v = 3^v u - 1 with u == h ==
  3^{-v} (mod 2^v), so 3^v u == 1 (mod 2^v) and n_v == 0 (mod 2^v).

Hence the class a := rho_v == 0 (mod W) is forward-reachable from
s* = -1; by Step 2, a and everything forward-reachable from a carry
constants.

## Step 4: halving cycles among the 0-mod-W classes

The classes == 0 (mod W) are exactly W b for b in Z/P'. For each b,
put b' = 2^{-1} b mod P'. The AP n == 2W b' (mod 2P) realizes the
edge W b -> W b': its members n = 2W (b' + P' k) satisfy n == 0
(mod 2W); the class of n mod P is 2W b' mod P = W b (since
P' | 2b' - b); and n/2 = W (b' + P' k) lies in class W b'. Since
x -> 2^{-1} x is a bijection of Z/P' (P' is odd), every b — in
particular b_0 := a/W mod P' — lies on a purely periodic cycle
b_0 -> b_1 -> ... -> b_{t-1} -> b_0 of these halving edges
(bijections have no tails). Every class W b_i on the cycle is
forward-reachable from a, hence from s*: by Step 2 all carry
constants c_0, ..., c_{t-1}.

## Step 5: constants equalize; the edges are tie families

Step 2 gives c_0 >= c_1 >= ... >= c_{t-1} >= c_0 around the closed
cycle, so all the constants are equal. Every edge of the cycle is
therefore an eventual tie family: for all large instances n of the
edge (both n and n/2 exceed N0 for all but finitely many instances,
since both tend to infinity), A(n) = c_i = c_{i+1} = A(n/2).

## Step 6: the 2-adic data of the tie instances

Instances of the cycle edges satisfy n == 0 (mod 2W) with W = 2^v,
v >= 2: so v_2(n) >= v + 1 >= 3 (in particular n == 0 mod 8), n + 1
is odd (v_2(n+1) = 0), and n/2 == 0 (mod W) (so v_2(n/2) >= 2, n/2
is even, and v_2(n/2 + 1) = 0). This proves the theorem. QED.

## Corollary S (strict kill)

Suppose A: Z_{>=1} -> Q_{>=0} is strictly T-monotone
(A(n) > A(T(n)) for all n >= 2) and eventually per-residue
polynomial. Strict implies weak, so the theorem applies; but every
edge of the forced halving cycle is an eventual tie family
A(n) = A(n/2) = A(T(n)) on infinitely many n >= 2, contradicting
strictness. Hence no strictly T-monotone function
Z_{>=1} -> Q_{>=0} is eventually per-residue polynomial — for any
modulus and any degrees. QED.

## Corollary MS

Let Phi be an MS certificate with values in Q_{>=0} whose boundary
trajectory phi(n) = Phi(S1(n, 0)) is eventually per-residue
polynomial. By
[[theory/models_computation/L138_ms_localization_theorem/_index|L138]]
(localization, forward direction), phi(n) > phi(T(n)) for every
n >= 2 — a strictly T-monotone map Z_{>=1} -> Q_{>=0}. Corollary S
forbids it. Hence no MS certificate with values in Q_{>=0} has an
eventually per-residue-polynomial boundary trajectory. QED.

## Remarks

**No 3-adic input.** Nothing above uses 3-adic structure, primitive
roots, or value-injectivity along halving chains. That is what lets
the argument survive weak monotonicity, where value-injectivity is
unavailable (a weakly monotone A may be constant). The price is a
localized conclusion — exact ties on one halving cycle rather than
global rate collapse — and that localized form, with its flat
2-adic placement, is precisely what the shape kills of
[[theory/models_computation/L140_nonaffine_boundary_empty/_index|L140]]
consume.

**Weakness is essential to the statement, not a defect.** Weakly
T-monotone, eventually per-residue-polynomial maps with nonconstant
classes exist: A(n) = n [3 | n] (that is, A(n) = n when 3 | n, else
0) is weakly T-monotone — T(n) == 0 (mod 3) forces n == 0 (mod 3),
so off the 3-divisible classes A = 0 = A(T(n)); on them, even steps halve n, and
odd steps exit to A = 0. The theorem does not say such maps collapse; it says
their tie sets must contain full halving-cycle families with trivial 2-adic data
— this example ties on every halving step off 3Z, containing full 0-mod-4
families, as predicted. The example also walls the naive strengthening "weak
monotonicity forces all rates to zero" (see the
[[research/models_computation/tie_forcing_theorem_l139/doors/collapse_all_rates/_index|collapse_all_rates]]
door): positive growth survives only in classes the forward flood from the -1
self-loop does not reach (Steps 1 and 2). That is a necessary condition, not a
description of where growth lives: here the class 0 mod 12 carries its own
halving self-loop and grows (A(n) = n there), while the forced tie cycle is the
pair of classes 4, 8 mod 12.

**Sharpness of the flat-v_2 placement.** On odd steps,
v_2(T(n) + 1) = v_2(n + 1) - 1 exactly (T(n) + 1 = 3(n+1)/2), so
tie families on odd steps are harmless to lexicographic secondaries
built on v_2(n+1): the secondary can strictly drop there. The
theorem forces ties where the v_2 data is flat
(v_2(n+1) = 0 = v_2(n/2+1)), where such a secondary would have to
strictly decrease from a value to itself — that is the content
doing the killing in
[[theory/models_computation/L140_nonaffine_boundary_empty/_index|L140]].

**Where the sign enters.** The mechanism consumes the sign of the
additive constant once, in Step 1: the odd self-loop of T sits at
the class -1 mod P (3(-1) + 1 = -2, halved: -1). For the 3n-1 rig's
shortcut T'(n) = (3n-1)/2 the odd self-loop sits at +1 mod P
(3(1) - 1 = 2, halved: 1), and the identical argument runs with +1
in place of -1 — the impossibility conclusion holds for both signs,
as it must, since the 3n-1 rig has immortal encoding orbits and its
MS class is empty outright
([[theory/models_computation/L138_ms_localization_theorem/_index|L138]],
D' corollary). The evidence's sign probe verifies which AP carries
the self-loop under each sign.
