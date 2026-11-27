---
name: theory/g0_cycles/L1_cycle_bijection/_proof
desc: |
  Proof of L1 (cycle bijection) from the single fact that a map
  restricted to its cycle has unique preimages inside the cycle.
tags: []
sources: []
created: 2026-07-23T16:35:50Z
updated: 2026-11-11T03:04:35Z
---

# theory/g0_cycles/L1_cycle_bijection/_proof

***

**Claim.** With C(x) = x/2 (x even), 3x + 1 (x odd) and T(x) = x/2 (x even),
(3x+1)/2 (x odd) on the positive integers, and
Phi(Gamma) = Gamma \ D, D = {3u + 1 : u in Gamma odd},
Psi(Gamma) = Gamma union E, E = {3u + 1 : u in Gamma odd}:
Phi maps C-cycles to T-cycles and Psi maps T-cycles to C-cycles, mutually
inverse; corresponding cycles have the same odd elements; lengths correspond
as p and p - w (w = number of odd elements); the trivial cycles
{1, 4, 2} and {1, 2} correspond; nontrivial-cycle exclusion and constant lower
bounds on odd-element counts transfer verbatim between the two maps.

Throughout, a cycle of a map f is a finite nonempty set Gamma on which f
restricts to a cyclic permutation. The restriction f|Gamma is then a
bijection Gamma -> Gamma, so **every element of a cycle has exactly one
f-preimage inside the cycle** -- the only fact used below.

**(1) Phi(Gamma_C) is a T-cycle of length p - w with the same odd
elements.** Let Gamma_C = {x_0, x_1, ..., x_{p-1}} in C-orbit order
(x_{i+1} = C(x_i), indices mod p), and let w be the number of odd elements.
Every element of D is even and lies in Gamma_C (D is the set of C-images of
the odd elements), and |D| = w because u -> 3u + 1 is injective. Set
Gamma' := Gamma_C \ D.

*Gamma' is nonempty and contains every odd element of Gamma_C.* Elements of
D are even, so odd elements survive the deletion. Some element of Gamma_C is
odd: otherwise C halves every element, so x_0 = C^p(x_0) = x_0 / 2^p, forcing
p = 0, absurd.

*T maps Gamma' into Gamma'.* Let x in Gamma'.

- x even: T(x) = x/2 = C(x) in Gamma_C. Suppose x/2 in D, i.e.
  x/2 = 3u + 1 = C(u) for some odd u in Gamma_C. Then x/2 has two distinct
  C-preimages in Gamma_C -- the even x and the odd u -- contradicting unique
  preimage. So T(x) in Gamma'.
- x odd: 3x + 1 = C(x) in Gamma_C is even, and
  T(x) = (3x+1)/2 = C(3x+1) in Gamma_C. Suppose T(x) in D, i.e.
  T(x) = 3u + 1 = C(u) for some odd u in Gamma_C. Then T(x) has two distinct
  C-preimages in Gamma_C -- the even 3x + 1 and the odd u -- contradiction.
  So T(x) in Gamma'.

*T cyclically permutes Gamma'.* Walk the C-cycle from any survivor
x_i in Gamma': if x_i is even, its C-successor x_{i+1} = T(x_i) is the next
element of the C-order and lies in Gamma' (shown above); if x_i is odd, its
C-successor x_{i+1} = 3x_i + 1 lies in D (dropped) and the element after it,
x_{i+2} = C(3x_i + 1) = T(x_i), lies in Gamma' (shown above). So the
T-successor of a survivor is the next survivor in C-order; one loop of the
C-cycle traverses all p - w survivors and returns to the start. Hence Gamma'
is a single T-cycle of length p - w, with the same odd elements (only even
elements were dropped).

**(2) Psi(Gamma_T) is a C-cycle of length p' + w' with the same odd
elements.** Let Gamma_T = {y_0, ..., y_{p'-1}} in T-orbit order, w' the
number of odd elements, E = {3u + 1 : u in Gamma_T odd}, |E| = w'
(injectivity of u -> 3u + 1).

*E and Gamma_T are disjoint.* If 3u + 1 in Gamma_T for some odd
u in Gamma_T: 3u + 1 is even, so T(3u + 1) = (3u+1)/2 = T(u), while
u != 3u + 1; two elements of Gamma_T with the same T-image contradict unique
preimage.

*C cyclically permutes Gamma_T union E.* For y in Gamma_T even:
C(y) = y/2 = T(y) in Gamma_T. For y in Gamma_T odd: C(y) = 3y + 1 in E. For
z = 3u + 1 in E (u in Gamma_T odd): z is even and
C(z) = (3u+1)/2 = T(u) in Gamma_T. So the C-walk follows the T-order of
Gamma_T, detouring through the unique inserted element after each odd one: a
single loop of length p' + w' covering Gamma_T union E exactly. The odd
elements are unchanged (every element of E is even).

**(3) Mutually inverse.** Both maps preserve the odd elements exactly.
Applying Psi after Phi re-adds
E' = {3u + 1 : u odd in Phi(Gamma_C)} = {3u + 1 : u odd in Gamma_C} = D,
recovering Gamma_C (D is a subset of Gamma_C by step (1)). Applying Phi
after Psi removes
D' = {3u + 1 : u odd in Psi(Gamma_T)} = {3u + 1 : u odd in Gamma_T} = E,
recovering Gamma_T (E was disjoint from Gamma_T by step (2)). Hence both
composites are the identity, and Phi, Psi are mutually inverse bijections.

**(4) Trivial corresponds to trivial.**
Phi({1, 4, 2}) = {1, 4, 2} \ {4} = {1, 2}, and
Psi({1, 2}) = {1, 2} union {4} = {1, 4, 2}. By bijectivity, every other
C-cycle corresponds to a T-cycle other than {1, 2} and conversely; so
nontrivial corresponds to nontrivial, "no nontrivial T-cycles iff no
nontrivial C-cycles" follows, and for every constant B, every nontrivial
T-cycle has at least B odd elements iff every nontrivial C-cycle does
(corresponding cycles have identical odd elements). QED

## Remarks

1. The identical-odd-elements property is what makes odd-element-count
   bounds convention-independent while total lengths are not: a C-cycle of
   length p with w odd elements corresponds to a T-cycle of length p - w.
   Statements counted in cycle *length* must name their map.
2. Nothing above uses positivity beyond the elements being nonzero. With
   'cyclic permutation' read strictly (one cycle covering the set), the
   construction and steps (1)-(3) work verbatim for cycles on the negative
   integers; the machine evidence checks the bridge on the three negative
   cycles (through -1, -5, -17) as well as on the trivial positive one.
