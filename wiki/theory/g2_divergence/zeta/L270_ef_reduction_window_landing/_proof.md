---
name: theory/g2_divergence/zeta/L270_ef_reduction_window_landing/_proof
title: Proof of L270 (EF reduction and truncation error)
desc: |
  Proof of L270: (a) the EF reduction from the halo law -- landing
  mod 2^j equals agreement length >= j, and for j >= A the prefix
  is pinned, giving a partition of the survivor set; (b) the T-EF
  split with the near cutoff and far support by integer size
  bounds, and window atoms identified with cycle elements via the
  itinerary isometry.
tags: []
sources: []
created: 2026-07-23T23:25:00Z
updated: 2026-10-07T20:12:25Z
---

# Proof of L270 (EF reduction and truncation error)

***

**Frame.** As in the statement: T_d on Z_2, itineraries W(y),
branch constants C(V) and Delta(V) = 2^A - 3^k (odd, so invertible
in Z_2), branch fixed points x_d(V) = d C(V)/Delta(V) in Z_2,
agreement length ell, self-agreement
ell*_A(y) = ell(W(y), (W(y)|_A)^infinity) >= A, and the survivor
count S_d(j; A, L) = #{ y in [1, 2^L] : ell*_A(y) >= j }.

Consumed from the _proof.md of
[[theory/g2_divergence/zeta/L438_blind_main_term/_index|L438]]
(self-contained there): the halo law (Lemma P2')
v2(Delta(V) y - d C(V)) = ell(W(y), V^infinity) for every y in Z_2
and V in {0,1}^A, and the itinerary isometry (Lemma I)
v2(y - y') = ell(W(y), W(y')), which makes y |-> W(y) injective on
Z_2. Everything below is elementary given these two.

## 0. Landing = agreement (the dictionary)

Since Delta(V) is odd, Delta(V) (y - x_d(V)) = Delta(V) y - d C(V)
has the same 2-adic valuation as y - x_d(V). The halo law therefore
reads: for every y in Z_2, V in {0,1}^A, j >= 0,

    y == x_d(V) (mod 2^j)   iff   ell(W(y), V^infinity) >= j.

A landing of V at depth j is nothing but a y whose itinerary agrees
with the periodization V^infinity for at least j letters. Note also
that for integer y the quantity Delta(V) y - d C(V) is an INTEGER,
a fact the size bounds in section 2 use.

## 1. Part (a): the EF reduction

**Claim.** For j >= A and every V in {0,1}^A,

    { y in [1, 2^L] : y == x_d(V) (mod 2^j) }
      = { y in [1, 2^L] : W(y)|_A = V and ell*_A(y) >= j },

and these sets over distinct V are disjoint with union the survivor
set.

*Proof.* (containment left-to-right) If y lands on V at depth
j >= A, then by section 0 ell(W(y), V^infinity) >= j >= A, so the
first A letters of W(y) equal the first A letters of V^infinity,
which are V: hence W(y)|_A = V, and then
ell*_A(y) = ell(W(y), V^infinity) >= j.

(right-to-left) If W(y)|_A = V and ell*_A(y) >= j, then
ell(W(y), V^infinity) = ell*_A(y) >= j, so y lands on V by
section 0.

(partition) A given y has exactly one depth-A prefix W(y)|_A, so
the right-hand sets over distinct V are disjoint; their union over
all V in {0,1}^A is exactly { y : ell*_A(y) >= j }, because every y
qualifies under its own prefix or none. Summing cardinalities gives

    S_d(j; A, L) = SUM_{V in {0,1}^A}
                   #{ y in [1, 2^L] : y == x_d(V) (mod 2^j) }.  QED

**Necessity of j >= A.** For j < A a landing pins only j letters of
agreement, not the depth-A prefix, so one y can land on several V
and the right side over-counts. Hand witness (d = -1, A = 2,
j = 1): for V = (1, 0), k = 1, C = 1, Delta = 4 - 3 = 1,
x_{-1}(V) = -1; for V' = (1, 1), k = 2, C = 3 + 2 = 5,
Delta = 4 - 9 = -5, x_{-1}(V') = 1. Take y = 5, whose shortcut
orbit is 5 -> 7 -> 10 -> 5 with itinerary W(5) = (1, 1, 0, ...).
Then v2(1*5 - (-1)*1) = v2(6) = 1 and v2(-5*5 - (-1)*5) =
v2(-20) = 2, so y = 5 lands on BOTH V and V' at j = 1, while it is
one survivor (ell*_2(5) = 2 under its prefix V'). Indeed at j = 1
the left side is 2^L (every y has ell*_A >= A > j) while the right
side is about 2 * 2^L (each of the four V is a residue class
mod 2). A full-scale witness where the failure is not merely a
small-j artifact: at (A, L) = (11, 7) the right side strictly
over-counts for every j in {8, 9, 10} (machine leg,
`evidence/main.py`); equality resumes at j = 11 = A.

## 2. Part (b): the T-EF decomposition

Partition {0,1}^A by the location of x_d(V) as a rational number
(Delta(V) odd, so x_d(V) in Q with odd denominator): WINDOW ATOM if
x_d(V) is an integer in [1, 2^L]; NEAR if |x_d(V)| <= 2^{L+1} and
not a window atom; FAR if |x_d(V)| > 2^{L+1}. For j > L with
j >= A, grouping part (a)'s partition by this trichotomy defines
N_d^{win} (landings on window atoms), G_d (landings on near V), and
F_d (landings on far V), and S = N + G + F is immediate. The
content is in the three lemmas.

**(i) Window atoms: one landing each, and atoms = cycle elements.**
Let x = x_d(V) be an integer in [1, 2^L]. It lands on V at every j
(v2(x - x) is infinite). Conversely a landing y in [1, 2^L] has
y - x an integer with |y - x| <= 2^L - 1 < 2^j (using j > L)
divisible by 2^j, hence y = x: exactly one landing.

Window atoms are exactly the realized positive cycle elements of
period dividing A in the window. If x = x_d(V) is an integer, the
halo law at y = x gives ell(W(x), V^infinity) infinite, i.e.
W(x) = V^infinity; then W(T_d^A(x)) is the A-shift of V^infinity,
which is V^infinity again, so by injectivity of the itinerary map
(Lemma I) T_d^A(x) = x -- a positive integer periodic point, i.e.
an element of a realized positive T_d-cycle of period dividing A.
Conversely a cycle element y in [1, 2^L] of period p | A has
A-periodic itinerary, so W(y) = V^infinity for V = W(y)|_A, the
halo law gives v2(Delta(V) y - d C(V)) infinite, hence
Delta(V) y = d C(V) exactly and y = x_d(V) is a window atom.
Finally V |-> x_d(V) is injective (x_d(V) = x_d(V') forces
V^infinity = V'^infinity), so counting atoms as words or as points
agrees:

    N_d^{win}(A, L) = #{ elements of realized positive T_d-cycles
                         of period dividing A in [1, 2^L] }.

(The census-certified values of this count, under the hypotheses
A <= L and 2^L >= 136, are part (c) of
[[theory/g2_divergence/zeta/L440_truncated_explicit_formula/_index|L440]]:
N_{-1} = 1[1|A] + 3[3|A] + 11[11|A], N_{+1} = 2[2|A].)

**(ii) Near cutoff.** Let V be near and y in [1, 2^L] a landing
with y != x_d(V). Then Delta(V) y - d C(V) = Delta(V) (y - x_d(V))
is a NONZERO integer (zero would force y = x_d(V)) divisible by
2^j, so

    2^j <= |Delta(V)| |y - x_d(V)|
        <= |Delta(V)| (|y| + |x_d(V)|)
        <= |Delta(V)| (2^L + 2^{L+1}) = 3 |Delta(V)| 2^L.

Hence each near V stops contributing to G_d once
2^j > 3 |Delta(V)| 2^L, and G_d(j; A, L) = 0 outright once 2^j
exceeds 3 * 2^L * max over near V of |Delta(V)|. The crude bound
|Delta(V)| = |2^A - 3^k| < 3^A (both 2^A and 3^k lie in (0, 3^A])
gives the parameter-only form: G_d = 0 whenever 2^j >= 3^{A+1} 2^L.

Two remarks. First, near V include integer fixed points OUTSIDE
[1, 2^L] with |x| <= 2^{L+1} -- negative cycle elements (the
mirror twin's positive cycles, via T_{-d}(-n) = -T_d(n)) and window
exits just above 2^L; they die at this cutoff like every other near
word, which is why no twin data contaminates the deep range.
Second, the per-word constant 3 |Delta| 2^L can exceed the
deep-range threshold 2^{L+1} 3^A of L440's j* by a factor of at
most 3/2 (attained as |Delta| -> 3^A), so (ii) recovers j* only up
to one letter; the collapse AT j* itself is L440 part (c), whose
direct size bound consumes the hypothesis A <= L. Neither statement
subsumes the other: (ii) is per-word and hypothesis-free, L440(c)
is sharper at the threshold under A <= L.

**(iii) Far support.** First a size bound on the branch constant:
for V with ones at positions i_1 < ... < i_k (and C = 0 when
k = 0), the t-th one contributes 3^{k-t} 2^{i_t}, and
i_t <= A - 1 - (k - t) since the k - t larger ones occupy distinct
positions above i_t. Substituting s = k - t,

    C(V) <= SUM_{s=0}^{k-1} 3^s 2^{A-1-s}
          = 2^A ((3/2)^k - 1) < 2^{A-k} 3^k <= 2^A 3^k.

Now let V be far: 2^{L+1} < |x_d(V)| = C(V)/|Delta(V)|, so

    |Delta(A, k)| = |2^A - 3^k| < C(V)/2^{L+1} < 3^k 2^{A-L-1}

(the crude form C < 2^A 3^k suffices; the derivation actually gives
the sharper 3^k 2^{A-k-L-1}, not needed here). Far words therefore
exist only on cells (A, k) whose Delta is that small relative to
3^k -- the near-critical cells |2^A/3^k - 1| < 2^{A-L-1}, i.e. the
continued-fraction convergent territory of log2 3 once A - L - 1 is
negative enough to make the condition binding. If no k in
{0, ..., A} satisfies the inequality, there is no far word and
F_d == 0 identically at every
j. That emptiness holds for every A <= 12 at L = 16 (both signs;
checked exactly, and F_d == 0 re-verified by direct count, in
`evidence/main.py`).

## 3. What is NOT proved here

Two bounds are open, and the statement claims neither:

1. Any bound on G_d in L < j < the cutoff beyond the per-word kill in (ii). The
   measured behavior is a sharp collapse of S_d(j) to N_d^{win} by j ~ A + L;
   proving it is an equidistribution statement about { x_d(V) mod 2^j } -- the
   door
   [[research/g2_divergence/zeta/ef_reduction_window_landing_l270/doors/sharp_g_collapse/_index|sharp_g_collapse]].
2. Any bound on F_d when near-critical cells activate (A large relative to L).
   Its support is confined to the near-critical cells of log2 3, Diophantine
   territory -- the door
   [[research/g2_divergence/zeta/ef_reduction_window_landing_l270/doors/f_bound_deep_regime/_index|f_bound_deep_regime]].
