---
name: theory/g2_divergence/b2/L49_two_track_witness/_proof
title: Proof of L49 (two-track witness)
desc: |
  Proof of L49 (two-track witness): the Terras parity-word bijection
  re-proved from scratch, the two-track construction with the order
  isomorphism g(n) = (5n - r)/4, positive density via F-track
  invariance (floor(N/5), no Collatz input), class-A membership at
  (1, 4, 2) with the uniform C2 = 2 word count, the parity-preserving
  matching h for the Ax-P variant at (1, 6, 8), the S_W(m) family at
  (1, 11m, 2) with bad-set density 1 - 1/(2m), and the meta-corollary
  via truth-in-every-member.
tags: []
sources: []
created: 2026-07-23T20:58:19Z
updated: 2026-07-23T20:58:19Z
---

# Proof of L49 (two-track witness)

***

Throughout, A is the class of (2,3) parity systems S = (X, T, s, pi)
with axioms Ax1 (counting: |count(N) - N| <= C0 N^(1/2)), Ax2 (branch
geometry: |s(Tx) - s(x)/2| <= C1 when pi(x) = 0,
|s(Tx) - 3s(x)/2| <= C1 when pi(x) = 1), and Ax3 (itinerary
equidistribution: |count(w, N) - N 2^(-k)| <= C2 N^(1/2) for N >= 4,
1 <= k <= (1/2) log2 N, w in {0,1}^k), exactly as defined on
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] (the one
external input, consumed in part (b)). T0 is the genuine shortcut map
on Z_{>=1}: T0(n) = n/2 for n even, (3n+1)/2 for n odd; its trivial
cycle is {1, 2} (T0(1) = 2, T0(2) = 1). V_k(x) denotes the
k-itinerary (pi(x), pi(Tx), ..., pi(T^{k-1} x)).

All bad sets below are model-internal: B(S) = {x : the T-orbit of x
never contains 1} for the explicit systems here (all of which have
s = id, so s^{-1}(1) = {1}). Nothing in this page asserts anything
about the genuine bad set of T0.

## 0. The Terras parity-word bijection (internal input)

**Lemma T.** For every k >= 1, the first k T0-parities of n depend
only on n mod 2^k, and the induced map V_k : Z/2^k Z -> {0,1}^k is a
bijection. Equivalently: for every w in {0,1}^k the set
{n in Z_{>=1} : first k T0-parities of n = w} is exactly one residue
class r_w mod 2^k.

*Proof.* Induction on k. For k = 1, V_1(n) = n mod 2: the identity on
Z/2Z. For the step, note V_k(n) = (n mod 2, V_{k-1}(T0 n)) and check
that for each parity b in {0,1} and each class c mod 2^(k-1) there is
exactly one class n mod 2^k with n = b mod 2 and T0(n) = c
mod 2^(k-1). If b = 0: n = 2u with T0(n) = u, so u = c mod 2^(k-1),
i.e. n = 2c mod 2^k -- one class. If b = 1: T0(n) = (3n+1)/2 = c
mod 2^(k-1) iff 3n + 1 = 2c mod 2^k iff n = 3^(-1)(2c - 1) mod 2^k
(3 is invertible mod 2^k), and this class is odd since 2c - 1 and
3^(-1) are odd -- one class. So V_k is a bijection composed of the
bijection (b, c) -> class and the inductive V_{k-1}. QED

(Historically this is Terras's 1976 parity-vector theorem; the proof
above keeps the page self-contained. A coarser relative -- two classes
mod 2^(k+1) -- follows from the j = 1 equidistribution form on
[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33]], but
that form would only yield C2 = 4 in step 3 below; the exact one-class
form is what gives C2 = 2.)

## 1. The construction (two tracks)

Partition X := Z_{>=1} = F disjoint-union G with F := 5 Z_{>=1}
(multiples of 5, density 1/5) and G := Z_{>=1} minus F (density 4/5).
Let g : Z_{>=1} -> G be the order isomorphism onto G (g(n) = the n-th
non-multiple of 5). Writing n = 4q + r with r in {1, 2, 3, 4}:

    g(n) = 5q + r = (5n - r)/4,

since the non-multiples of 5 in the block [5q + 1, 5q + 5] are
exactly 5q + 1, ..., 5q + 4. Hence g(n) - 5n/4 = -r/4, so

    |g(n) - 5n/4| <= 1  for all n,          g(1) = 1,  g(2) = 2.

Define S_W = (X, T, s, pi) by s := id and:

- **F-track (scaled copy).** For x = 5n in F: T(5n) := 5 T0(n),
  pi(5n) := n mod 2.
- **G-track (relabeled copy).** For x = g(n) in G:
  T(g(n)) := g(T0(n)), pi(g(n)) := n mod 2.

Both tracks are forward-invariant by construction (T(F) subset F,
T(G) subset G). The G-track carries the genuine trivial cycle:
T(1) = g(T0(1)) = g(2) = 2 and T(2) = g(1) = 1. The F-track carries
the planted cycle {5, 10}: T(5) = 5 T0(1) = 10, T(10) = 5 T0(2) = 5
-- and 1 is not in F.

**Itineraries are genuine parity words.** By induction on i,
T^i(5n) = 5 T0^i(n) and T^i(g(n)) = g(T0^i(n)); hence
pi(T^i(5n)) = T0^i(n) mod 2 and pi(T^i(g(n))) = T0^i(n) mod 2. So on
each track, the k-itinerary of the point indexed by n is exactly the
genuine parity word of n:

    V_k(5n) = V_k(g(n)) = (n mod 2, T0(n) mod 2, ..., T0^{k-1}(n) mod 2).

## 2. Proof of (a): positive density, unconditionally

F is T-invariant and 1 is not in F, so every F-orbit stays in F and
never contains 1: F subset B(S_W). Hence

    #(B(S_W) cap [1, N]) >= #(F cap [1, N]) = floor(N/5)

for every N >= 1, so the lower natural density of B(S_W) is >= 1/5.
For the lower logarithmic density, with H_m := sum_{j <= m} 1/j:

    sum_{5n <= N} 1/(5n) = (1/5) H_{floor(N/5)} >= (1/5) ln(floor(N/5))
                        >= (1/5) (ln(N/5) - ln 2)

(using H_m >= ln m and floor(N/5) >= N/10 for N >= 5), and dividing by
ln N and letting N -> infinity gives lower logarithmic density
>= 1/5. (The evidence certifies the finite instance
sum_{5n <= 10^4} 1/(5n) >= 8/5 by exact rational arithmetic against
the integer-certified bracket e^8 >= 2000, i.e. H_2000 >= 8
>= ln 2000.)

No unproved input enters: the Collatz conjecture is NOT used --
membership of F in B needs only forward invariance, not knowledge of
where G-orbits go. Exactly, B(S_W) = F union g(B0) where B0 is the
genuine bad set of T0; this page makes no claim about g(B0), and (a)
needs only B(S_W) >= F. The planted cycle {5, 10} plays on the
F-track the role {1, 2} plays on the G-track: every F-point whose
genuine orbit reaches 1 reaches the planted cycle instead of 1.

## 3. S_W is a member of A with (C0, C1, C2) = (1, 4, 2)

**Ax1, C0 = 1.** s = id on X = Z_{>=1}: count(N) = N exactly.

**Ax2, C1 = 4.** Four cases.

- x = 5n, n even (pi = 0): T(x) = 5n/2 = x/2 exactly -- error 0.
- x = 5n, n odd (pi = 1): T(x) = 5(3n+1)/2, so
  |T(x) - (3/2) x| = |5(3n+1)/2 - 15n/2| = 5/2.
- x = g(n), n even (pi = 0): using |g(m) - 5m/4| <= 1 twice,
  |g(n/2) - g(n)/2| <= |g(n/2) - 5n/8| + |5n/8 - g(n)/2|
  <= 1 + 1/2 = 3/2.
- x = g(n), n odd (pi = 1):
  |g((3n+1)/2) - (3/2) g(n)| <= |g((3n+1)/2) - (5/4)(3n+1)/2|
  + |(5/4)(3n+1)/2 - (3/2)(5n/4)| + (3/2) |5n/4 - g(n)|
  <= 1 + 5/8 + 3/2 = 25/8.

All four cases are <= 4. (Integer form checked by the evidence:
|8 T(x) - 4x| <= 32 when pi(x) = 0 and |8 T(x) - 12x| <= 32 when
pi(x) = 1, over sweeps of x.)

**Ax3 in the uniform O(1) form, C2 = 2 -- part (c).** Fix k >= 1 and
w in {0,1}^k. By Lemma T and the itinerary identification of step 1,
the points of X with itinerary word w are exactly
{5n : n = r_w mod 2^k} union {g(n) : n = r_w mod 2^k}. Since
5n <= N iff n <= floor(N/5), and since g is an order isomorphism onto
G so that {n : g(n) <= N} = [1, M(N)] with M(N) := N - floor(N/5)
exactly, we get

    count(w, N) = #{n <= floor(N/5) : n = r_w mod 2^k} + #{n <= M(N) : n = r_w mod 2^k}.

A residue class mod 2^k meets an initial interval [1, L] in
L 2^(-k) + delta points with |delta| <= 1 (floor arithmetic). Applying
this to both terms and using floor(N/5) + M(N) = N exactly:

    |count(w, N) - N 2^(-k)| <= 2   for ALL N >= 1, k >= 1, w in {0,1}^k.

No range restriction and no N^(1/2) term. Since 2 <= 2 N^(1/2), Ax3
as stated on L32 holds with C2 = 2; the uniform form is strictly
stronger. This proves (c) and completes membership.

**Conclusion of (b).** S_W is in A with (1, 4, 2), so both derived
statistics of L32 hold verbatim: dbar{sigma > k} <= exp(-k/200) for
every k (hence {sigma = infinity} has upper density
<= inf_k exp(-k/200) = 0, i.e. natural density 0), and almost every
point dips below s^0.97. QED (a), (b), (c).

## 4. Proof of (d): the parity-preserving variant S_W'

The F-track of S_W already satisfies Ax-P: pi(5n) = n mod 2 =
5n mod 2, since 5 is odd. The G-track does not (g is not
parity-preserving: g(6) = 7). Replace g by a parity-preserving block
matching h. For Q >= 0 the source block I_Q := [16Q + 1, 16Q + 16]
has 8 odd and 8 even elements; the target block
J_Q := [20Q + 1, 20Q + 20] minus multiples of 5 has exactly 8 odd
elements {20Q + u : u in U} and 8 even {20Q + v : v in V}, where

    U = (1, 3, 7, 9, 11, 13, 17, 19),   V = (2, 4, 6, 8, 12, 14, 16, 18)

(removing 5, 15 deletes two odds; removing 10, 20 two evens). Define
h : Z_{>=1} -> G by matching j-th odd to j-th odd and j-th even to
j-th even within each block:

    h(16Q + 2j - 1) = 20Q + u_j,   h(16Q + 2j) = 20Q + v_j   (j = 1..8).

Then h is a parity-preserving bijection Z_{>=1} -> G with h(1) = 1,
h(2) = 2, and

    |h(n) - 5n/4| <= 2  for all n:

per block, the odd offsets give |u_j - (5/4)(2j - 1)| <= 3/4 (the
eight values of u_j - (5/4)(2j-1) are -1/4, -3/4, 3/4, 1/4, -1/4,
-3/4, 3/4, 1/4) and the even offsets give |v_j - (5/2) j| <= 2 (the
eight values of v_j - (5/2)j are -1/2, -1, -3/2, -2, -1/2, -1, -3/2,
-2); both patterns repeat in Q exactly.

Define S_W' by the same recipe with h in place of g on the G-track
(F-track unchanged): T(h(n)) := h(T0(n)),
pi(h(n)) := n mod 2 = h(n) mod 2. Ax-P holds on both tracks, and the
itinerary identification of step 1 holds verbatim with h for g.

**Ax1.** Unchanged (s = id): C0 = 1.

**Ax2, C1 = 6.** The same case computation with displacement bound 2
in place of 1: even case <= 2 + 1 = 3; odd case
<= 2 + 5/8 + (3/2)(2) = 45/8 < 6.

**Ax3, C2 = 8 (uniform O(1), generous).** h is not order-preserving
(it transposes within blocks), so the pullback of [1, N] under h is
not an exact initial interval; sandwich it. From |h(n) - 5n/4| <= 2:
h(n) <= N implies n <= (4/5)(N + 2), and n <= (4/5)(N - 2) implies
h(n) <= N. So with L^- := floor((4/5)(N - 2)) and
L^+ := floor((4/5)(N + 2)), for each residue class r mod 2^k:

    #{n <= L^- : n = r} <= #{n : h(n) <= N, n = r} <= #{n <= L^+ : n = r},

and both ends equal (4N/5) 2^(-k) up to |L^{+/-} - 4N/5| 2^(-k) + 1
<= (8/5 + 1)/2 + 1 < 4 for k >= 1 (using |L^{+/-} - 4N/5|
<= 8/5 + 1). The F-track term is an exact initial interval as in
step 3 (deviation <= 1), and replacing the exact G-track size
N - floor(N/5) by 4N/5 costs at most |N - floor(N/5) - 4N/5| 2^(-k)
<= 1/2. Total: |count(w, N) - N 2^(-k)| <= 4 + 1 + 1/2 < 8 for all
N, k, w -- still uniform O(1). (The evidence's exhaustive counts
observe maximum deviation 3, comfortably under the stated 8.)

**Cycles and density.** The planted cycle {5, 10} and the true cycle
{1, 2} = {h(1), h(2)} are as before; F subset B(S_W') by the same
invariance argument, so (a) holds; (b) follows from membership.

QED (d).

## 5. Proof of (e): density 1 - 1/(2m)

Fix an integer m >= 3 and work with blocks of length 4m. Partition
X = Z_{>=1} = U_F disjoint-union U_G by

    U_G := {x : x = 1 or 2 (mod 4m)},   U_F := X minus U_G.

Per block [4mQ + 1, 4mQ + 4m], U_G has one odd and one even element
(4mQ + 1 and 4mQ + 2) and U_F has 2m - 1 of each. Both tracks get
explicit parity-preserving order isomorphisms from Z_{>=1}:

- **phi_G : Z_{>=1} -> U_G:** phi_G(2j - 1) := 4m(j - 1) + 1,
  phi_G(2j) := 4m(j - 1) + 2. Strictly increasing, parity-preserving,
  phi_G(1) = 1, phi_G(2) = 2, and |phi_G(n) - 2mn| <= 4m (evaluate
  both parities: phi_G(2j-1) - 2m(2j-1) = 1 - 2m;
  phi_G(2j) - 2m(2j) = 2 - 4m).
- **phi_F : Z_{>=1} -> U_F:** writing n = (4m - 2) Q + i with
  i in [1, 4m - 2]: phi_F(n) := 4mQ + i + 2 (the block's non-U_G
  elements are exactly 4mQ + 3 through 4mQ + 4m, hit in order by
  i = 1..4m-2). Strictly increasing,
  parity-preserving (i and i + 2 agree mod 2), and with
  lambda := 2m/(2m - 1):
  phi_F(n) - lambda n = i + 2 - lambda i = 2 - i/(2m - 1) in [0, 2],
  so |phi_F(n) - lambda n| <= 2.

Define S_W(m): s := id; T(phi_G(n)) := phi_G(T0(n)) and
pi(phi_G(n)) := n mod 2 on the G-track; T(phi_F(n)) := phi_F(T0(n))
and pi(phi_F(n)) := n mod 2 on the F-track. Both tracks are
forward-invariant; the true cycle is {phi_G(1), phi_G(2)} = {1, 2};
the planted cycle is {phi_F(1), phi_F(2)} = {3, 4}, which does not
contain 1. Ax-P holds on both tracks (both matchings preserve
parity), and the itinerary identification of step 1 holds verbatim.

- **Ax1:** exact (s = id, the two tracks partition Z_{>=1}): C0 = 1.
- **Ax2, C1 = 11m:** F-track (scale lambda in (1, 6/5], displacement
  <= 2): even case |phi_F(n/2) - phi_F(n)/2| <= 2 + 1 = 3; odd case
  |phi_F((3n+1)/2) - (3/2) phi_F(n)| <= 2 + lambda/2 + 3 <= 6.
  G-track (scale 2m, displacement <= 4m): even case
  |phi_G(n/2) - phi_G(n)/2| <= 4m + 2m = 6m; odd case
  |phi_G((3n+1)/2) - (3/2) phi_G(n)|
  <= 4m + |m(3n+1) - 3mn| + (3/2)(4m) = 4m + m + 6m = 11m. So
  C1 = 11m covers all cases (generous, not optimized).
- **Ax3, C2 = 2 uniformly (independent of m):** both phi's are order
  isomorphisms onto their tracks, so {n : phi(n) <= N} is an exact
  initial interval, of length L_G(N) := #(U_G cap [1, N]) resp.
  L_F(N) := #(U_F cap [1, N]), with L_G(N) + L_F(N) = N exactly. As
  in step 3, for every k and w: count(w, N) = (L_F(N) + L_G(N)) 2^(-k)
  + delta_1 + delta_2 = N 2^(-k) + delta with |delta| <= 2.

F-track invariance and 1 in U_G give U_F subset B(S_W(m)). Per block
of 4m, U_F has 4m - 2 elements, so #(U_F cap [1, N])
>= (4m - 2) floor(N/4m) >= (1 - 1/(2m)) N - 4m, giving lower natural
density of B(S_W(m)) >= 1 - 1/(2m) >= 1 - 1/m. By membership
(constants (1, 11m, 2)) and L32, the derived statistics hold and
{sigma = infinity} has natural density 0 in S_W(m). QED (e).

## 6. The meta-corollary

Let P be any statement about (2,3) parity systems derivable from
Ax1-Ax3 (or from Ax1-Ax3 + Ax-P). Then P is true in every member of A
(resp. every member satisfying Ax-P) -- in particular in S_W, S_W',
and every S_W(m). Suppose P entailed, for every member S, that B_S is
null in natural or logarithmic density, or even that its lower
density is <= 1 - epsilon0 for some fixed epsilon0 > 0. Taking
S = S_W(m) with 2m > 1/epsilon0 contradicts part (e): B(S_W(m)) has
lower density >= 1 - 1/(2m) > 1 - epsilon0. So no such P exists.
(For the degenerate reading with s^{-1}(1) empty, B_S = X and the
conclusion is vacuously consistent with everything above.)

The quantifier order is essential and honest: for each epsilon some
member beats 1 - epsilon; the family has no single member with
density-1 bad set (each S_W(m) has a positive-density track around
its copy of 1). Consequences: L32's Terras-type and Korec-type
statistics -- and ANY future consequence of these axioms -- are jointly
consistent with a bad set of lower density 1 - epsilon. The
Terras/Everett/Korec counting inputs, as axiomatized, cannot give
d(B) = 0, nor any nontrivial density bound. Scope: this says nothing
about axiom systems capturing Tao-grade inputs or backward-tree
counting (those extensions are treated by claims outside this
folder, where these same witnesses survive them), and nothing about
the genuine bad set. QED.

## 7. Remarks: mechanism, and what kills it

1. **Relabeling-freedom, not pi-freedom.** Nothing in Ax1-Ax3 ties
   T's action to the additive or 2-adic structure of the size labels,
   so genuine dynamics can be conjugated into a sublattice or residue
   class. The ghost of
   [[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]] exploits
   the freedom of pi (constant itinerary on fiat sizes); this witness
   leaves the dynamics genuine on both tracks and exploits only the
   freedom to relabel. Part (d) shows the two loopholes are
   independent: pinning pi to arithmetic parity (Ax-P) leaves the
   relabeling loophole fully open.
2. **Why the discrepancy is O(1) and not a blowup.** Constructions
   that keep pi = genuine parity of the VALUE while rewiring T
   pointwise face word-count blowups (rewired words cost
   Theta_k(2^k log N) discrepancy) or exact-address rigidity.
   Conjugation transports the exact Terras cylinder structure (Lemma
   T) instead of perturbing it: each track contributes one exact
   residue class per word, and an order-isomorphic relabeling turns
   size cutoffs into exact initial intervals. That is the entire
   source of C2 = 2.
3. **What kills the mechanism: 2-adic affine integrality.** In a
   Level-M system
   ([[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33]]:
   branches globally affine on the actual integers), tracks like
   5 Z_{>=1} are not invariant ((3x + b)/2 leaves 5 Z_{>=1}) and no
   in-class relabeling exists -- the dynamics is pinned to the
   arithmetic of the values. For periodic-itinerary divergence this
   pinning is a theorem-grade exclusion
   ([[theory/g2_divergence/b2/L35_periodic_itinerary_rigidity/_index|L35]]);
   for positive-density bad sets it blocks only the construction
   method -- no exclusion theorem is known, and none can be
   sign-blind (the 3n-1 Level-M member is conjectured to have a
   positive-density bad set). The open question -- provably
   positive-density bad set inside Level M, open in both directions --
   is the door q5_level_m_density_bad_set on L35.
