---
name: theory/g2_divergence/kl/L99_sw_full_package/_proof
title: Proof of L99 (S_W full package)
desc: |
  Proof of L99: per-track conjugacy transports the elementary
  preimage structure of the shortcut map into both tracks of S_W,
  giving BX(+1, K) at every level with index labels (Steps 0-5);
  the engine floors both attractor roots (20 and 4); the variants
  inherit the same proof; the atlas no-go is model existence.
tags: []
sources: []
created: 2026-07-23T20:55:10Z
updated: 2026-07-23T20:55:10Z
---

# Proof of L99 (S_W full package)

***

The argument is self-contained given the exact statements consumed from
L49 (the witness construction and its Ax1-Ax3 verdicts), L96 (the backward
package and the gauge lemma), and L97 (the engine floor). Section 1 restates
each in the form used; everything after is derived here.

## 1. Setting and inputs

**The witness (L49).** Let T0 be the genuine shortcut map on Z+:
T0(n) = n/2 for n even, (3n + 1)/2 for n odd; its trivial cycle is {1, 2}.
Partition Z+ = F union G with F := 5 Z+ and G := Z+ minus 5 Z+, and let
g : Z+ -> G be the order isomorphism onto G: writing n = 4q + r with
r in {1, 2, 3, 4},

    g(n) = 5q + r,

so g(1) = 1, g(2) = 2, and |g(n) - 5n/4| <= 1. The witness
S_W = (Z+, T, s, pi) has s = id and two conjugate tracks:

- F-track: T(5n) = 5 T0(n), pi(5n) = n mod 2;
- G-track: T(g(n)) = g(T0(n)), pi(g(n)) = n mod 2.

Both tracks are forward-invariant. The F-track carries the planted cycle
{5, 10} (T(5) = 5 T0(1) = 10, T(10) = 5 T0(2) = 5); the G-track carries the
true cycle {1, 2}. Call the **index** of x the unique n with x = 5n (F) or
x = g(n) (G). From L49 this proof consumes, at their filed statements: S_W
is a member of class A with constants (C0, C1, C2) = (1, 4, 2) (Ax1 exact
since s = id; Ax2 with C1 = 4; Ax3 in the uniform O(1) form with C2 = 2),
and its model-internal bad set B(S_W) = {x : the T-orbit of x never
contains 1} satisfies #(B cap [1, N]) >= floor(N/5) for all N (F is
T-invariant and 1 is in G, so F is a subset of B), giving lower density
>= 1/5. Variants (also L49): S_W' replaces g by a parity-preserving block
matching h : Z+ -> G (a bijection onto G with h(1) = 1, h(2) = 2,
h(n) = n mod 2, |h(n) - 5n/4| <= 2), yielding constants (1, 6, 8) and Ax-P
(pi(x) = x mod 2 everywhere); S_W(m), for m >= 3, replaces the two tracks
by parity-preserving order isomorphisms phi_G : Z+ -> U_G :=
{x = 1 or 2 mod 4m} and phi_F : Z+ -> U_F := Z+ minus U_G (explicitly
phi_G(2j - 1) = 4m(j - 1) + 1, phi_G(2j) = 4m(j - 1) + 2, and
phi_F((4m - 2) Q + i) = 4m Q + i + 2 for i in [1, 4m - 2]), with constants
(1, 11m, 2), Ax-P, planted cycle {phi_F(1), phi_F(2)}, and bad-set lower
density >= 1 - 1/m.

**The package (L96).** BX(eps, K), for a unit gauge eps (3 does not divide
eps) and a level K in {1, 2, ...} union {infinity}, asserts the existence
of a coherent label family lambda_k : X -> Z/3^k (k <= K; for K = infinity
a Z_3-valued label whose reductions are the lambda_k) such that:

- **BX0 (coherence):** lambda_k mod 3^(k-1) = lambda_(k-1);
- **BX1 (unique even preimage):** every x has exactly one preimage of even
  itinerary type (pi = 0); call it E(x);
- **BX2 (label transport):** lambda_k(E(x)) = 2 lambda_k(x) mod 3^k, and
  for every odd-type z, 2 lambda_k(T(z)) = 3 lambda_k(z) + eps mod 3^k;
- **BX3 (odd-preimage law):** x has an odd-type preimage iff
  lambda_1(x) = 2 eps mod 3 (exact iff, threshold R0 = 0); when it exists
  here it is unique; call it O(x).

L96's gauge lemma (Lemma G) is consumed as: if a member satisfies
BX(+1, K) with labels lambda_k, then for every unit eps it satisfies
BX(eps, K) with the rescaled labels c lambda_k (c the unit with
c = eps mod 3^K, canonically c = eps -- congruence mod 3 alone is
insufficient, since BX2's odd leg pins the gauge mod 3^k at every
level k <= K) -- the gauge eps is pure gauge.

**The engine (L97(i)).** In any class-A member with BX(eps, 2): for every
non-periodic root u0 with unit label (lambda_1(u0) != 0), writing
s~ = s + 2 C1,

    #{z in Anc(u0) : s(z) <= x} >= (1/2) (x / s~(u0))^(1/4)
    for all x >= s~(u0),

where Anc(u0) = {z : T^j(z) = u0 for some j >= 0} is the backward tree.

**The labels of this claim.** For every k >= 1 define the piecewise
conjugacy labels

    lambda_k(5n)   := n mod 3^k    (x = 5n in F),
    lambda_k(g(n)) := n mod 3^k    (x = g(n) in G),

i.e. each point is labeled by its track index mod 3^k, not by its raw
value. For K = infinity read lambda(x) = the index in Z_3 (the canonical
embedding of Z+ into Z_3).

## 2. Proof of (i): full compliance at every level

**Step 0 (tracks are backward-invariant; preimages are conjugate).** F and
G partition Z+, and T maps F to F and G to G by construction. For
preimages: if T(z) = 5y is in F, then z is in F (a z = g(n) in G would
have T(z) = g(T0(n)) in G); hence T^(-1)(5y) = 5 T0^(-1)(y), because T
restricted to F is the conjugate of T0 by n -> 5n. Likewise
T^(-1)(g(m)) = g(T0^(-1)(m)), because g is injective with image G. All
preimage analysis therefore happens per track, through the conjugacies
n -> 5n and n -> g(n), both of which carry index parity to pi and index
mod 3^k to lambda_k by definition.

**Step 1 (preimage structure of T0).** For m in Z+: the even solutions of
T0(n) = m are exactly n = 2m; an odd solution satisfies (3n + 1)/2 = m,
i.e. n = (2m - 1)/3, which is a positive integer iff 2m = 1 mod 3, i.e.
iff m = 2 mod 3, and is then automatically odd (m = 3j + 2 gives
n = 2j + 1). So T0^(-1)(m) = {2m} union, exactly when m = 2 mod 3, the
single odd element (2m - 1)/3. (This is elementary; it is also the content
of L96's Theorem M+(a) for the genuine map.)

**Step 2 (BX1).** The even-type preimages of x are the preimages z with
pi(z) = 0, i.e. even index. On F: the preimages of x = 5y are 5n with
n in T0^(-1)(y), and by Step 1 the unique even element of T0^(-1)(y) is
2y; so E(5y) = 5 * 2y = 10y, unique. On G identically: E(g(m)) = g(2m),
unique. BX1 holds. Note E(x) = 2x in raw values on F but NOT on G:
g(2m) != 2 g(m) in general (g(6) = 7 while 2 g(3) = 6); only Ax2's window
survives raw-value reading, exactly as the class package prescribes.

**Step 3 (BX0, BX2).** BX0: (n mod 3^k) mod 3^(k-1) = n mod 3^(k-1) --
coherence is inherited from the integers. BX2, even leg: E doubles the
index (Step 2), so lambda_k(E(x)) = 2 lambda_k(x) mod 3^k on both tracks.
BX2, odd forward leg: let z be odd-type with index n (odd); then T(z) has
index T0(n) = (3n + 1)/2, and as integers 2 T0(n) = 3n + 1; reducing mod
3^k gives 2 lambda_k(T(z)) = 3 lambda_k(z) + 1 mod 3^k. Both legs hold at
EVERY level k -- the identities are integer identities in the index, no
truncation enters -- with eps = +1.

**Step 4 (BX3).** Odd-type preimages of x = 5y are the elements 5n with n
odd and T0(n) = y; by Step 1 such n exists iff y = 2 mod 3, is then unique
and equals (2y - 1)/3. And y = 2 mod 3 is exactly lambda_1(5y) = 2 = 2 eps
with eps = +1. Identically on G. BX3 holds with the iff exact (R0 = 0) on
both tracks, and O(5n) = 5 (2n - 1)/3, O(g(n)) = g((2n - 1)/3), each
defined exactly at index = 2 mod 3.

**Step 5 (all levels, and the gauge).** Steps 2-4 never truncated the
level: the family {lambda_k} is coherent (Step 3) and each axiom holds at
every finite k, so BX(+1, K) holds for every finite K and -- taking the
inverse limit of the labels, i.e. the index embedded in Z_3 -- for
K = infinity. The gauge lemma (L96) converts eps = +1 into every unit eps
with labels c lambda_k. QED (i).

## 3. Proof of (ii): both attractors carry the engine floor

C1 = 4 for S_W, so s~ = s + 8. **Root 20 = 5 * 4:**
T(20) = 5 T0(4) = 5 * 2 = 10 lies on the planted cycle {5, 10}; 20 is not
in {5, 10}, and a periodic point lies on its own cycle, so 20 is
non-periodic (its forward orbit is 10, 5, 10, 5, ... and never returns to
20); lambda_1(20) = 4 mod 3 = 1 != 0, so 20 is unit-label. The engine
(L97(i); hypotheses: class A + BX(eps, 2) -- S_W has BX(+1, infinity) by
(i) -- + non-periodic unit-label root) gives the floor with
s~(20) = 28:

    #{z in Anc(20) : z <= x} >= (1/2) (x/28)^(1/4)    (x >= 28).

Every z in Anc(20) reaches 20 and then 10, so Anc(20) lies inside the
basin of the planted cycle {5, 10}. **Root 4 = g(4):**
T(4) = g(T0(4)) = g(2) = 2 lies on the true cycle {1, 2}; 4 is off-cycle
(orbit 2, 1, 2, ...), lambda_1(4) = 1 != 0, s~(4) = 12; the same engine
gives

    #{z in Anc(4) : z <= x} >= (1/2) (x/12)^(1/4)    (x >= 12),

and Anc(4) lies inside the basin of {1, 2}. QED (ii).

## 4. Proof of (iii): the variants

**S_W' (parity-preserving).** The proof of (i) used ONLY these properties
of g: it is an injection with image G = complement of F,
T(g(n)) = g(T0(n)), and pi(g(n)) = n mod 2. The block matching h of L49(d)
has all three (with the same F-track), so S_W' satisfies BX(+1, K) for all
K with labels lambda_k(h(n)) = n mod 3^k on the h-track (F-track labels
unchanged) -- and S_W' additionally satisfies Ax-P.

**S_W(m).** Both tracks of S_W(m) are conjugacies: phi_F and phi_G are
order isomorphisms onto their tracks with T(phi(n)) = phi(T0(n)) and
pi(phi(n)) = n mod 2. The same proof applies verbatim, giving
S_W(m) |= BX(+1, K) for all K with labels = index mod 3^k through
phi_F/phi_G. The constants are those of L49(e): C1(m) = 11m, so the engine
applies with s~ = s + 22m; e.g. for m = 3 the planted cycle is
{phi_F(1), phi_F(2)} = {3, 4} with off-cycle unit-label root
phi_F(4) = 6 (T(6) = phi_F(T0(4)) = phi_F(2) = 4; lambda_1(6) = 4 mod 3
= 1). QED (iii).

## 5. Proof of (iv): the atlas consequence

Conjunction of: L49 (S_W is in class A with (1, 4, 2), Ax3 in the uniform
O(1) form, and #(B(S_W) cap [1, N]) >= floor(N/5) via T-invariance of F
and 1 not in F); part (i) (BX(eps, K) at all levels, all unit eps); part
(ii) (both attractors floored). The no-go is the standard model-existence
argument: any statement phi derivable from Ax1-Ax3 + BX(eps, K) holds in
every member satisfying those axioms, in particular in S_W; but "the bad
set is empty", "the bad set has density 0", and "there is exactly one
attractor" all FAIL in S_W. For the 1 - 1/m form, run the same argument in
S_W(m) (class A with Ax-P by L49(e), BX at all levels by (iii), bad-set
lower density >= 1 - 1/m). QED (iv).

Scope: (iv) is a meta-statement about derivability, plus model-internal
facts about S_W; nothing here concerns the genuine bad set.

## 6. Why the labels cannot be raw residues

The identity labeling mu_k(x) := x mod 3^k does NOT satisfy BX2 for S_W:

    mu_1(E(g(3))) = mu_1(g(6)) = 7 mod 3 = 1,   but
    2 mu_1(g(3)) = 2 * (3 mod 3) = 0.

Raw residues also misread BX3: the O-enabled points of the F-track are
{5y : y = 2 mod 3} = {x : x = 10 mod 15}, which is not a union of classes
mod 3. The existential quantifier over label families in the package is
therefore doing real work: BX is a structural (conjugacy-invariant)
package, not an arithmetic-residue package -- which is exactly why it can
hold in a member whose raw values are rearranged.

## 7. Machine verification

`evidence/main.py` re-verifies every finite leg of the above in exact
integer arithmetic: the order isomorphism g and its displacement bound;
track invariance of all preimages and the E/O formulas with the BX3 iff
(exhaustively over both tracks up to the run bound); the BX2 transport
laws at levels k <= 5; the two raw-label failures of section 6; the root
facts and the BFS ancestry floors of section 3 in cleared-denominator
integer form; the h-track laws and Ax-P for S_W'; and the m = 3 instance
of section 4 end to end (order isomorphisms, planted cycle, BX1/BX3).
