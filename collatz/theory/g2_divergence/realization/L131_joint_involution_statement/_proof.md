---
name: theory/g2_divergence/realization/L131_joint_involution_statement/_proof
title: L131 — proof
desc: |
  Proof of L131: the chain-transport lemma (constant negation fixes
  the word, negates the class, transports states through
  phi(A, u) = (A, A - u) away from the all-E fixed point, with the
  2-adic valuation argument), the count identity and one-point
  boundary law, the window-congruence form of the deviation cells
  with the support law, the 12-cell instance table, and the
  column-opening trichotomy prediction leg (m = 3 all-plus
  openings; the m = 5 first-cell flip).
tags: []
sources: []
created: 2026-07-23T21:33:47Z
updated: 2026-07-23T21:33:47Z
---

# L131 — proof

***

One negation involution, three formalisms. The theorem proved on
this page is the chain-coordinate transport (Lemma 1) and its
consequences: the count identity, the one-point boundary law for the
mod-2^j refined counts, the window-congruence form of the deviation
cells, and — as a corollary under the affine identity — the
forward-rig transport. The backward-residue-system formalism is
L16's theorem, consumed as context only; the forward-rig and
mirror-algebra originals are cross-area results cited by id, never
consumed. Everything asserted below is proved here or verified by
`evidence/main.py`.

## 0. Setting

Fix eps in {+1, -1} and the shortcut Terras map

    T_eps(n) = n/2 (n even),    (3n + eps)/2 (n odd).

For depth l >= 1, the parity of the i-th step of the T_eps-orbit of
n depends only on n mod 2^(i+1), so each class s in [0, 2^l) follows
a well-defined parity word w = w_eps(s) in {E, O}^l, and each word
is followed by at most one class (both facts re-proved below via the
chain coding — the congruence side needs neither as input).

**Chain data.** For a word w with a = |w|_O odd steps at 0-indexed
positions i_1 < ... < i_a, define the chain constant

    c_eps(w) = eps * sum_{r=1}^{a} 3^(a-r) 2^(i_r).

Unwinding l steps of T_eps along w gives the exact identity

    T_eps^l(n) = (3^a n + c_eps(w)) / 2^l   whenever n follows w,

by induction on l: appending an E step halves; appending an O step
at position l sends x to (3x + eps)/2, and the accumulated constant
picks up the factor 3 on every earlier O-contribution plus the new
term eps * 2^l — which is exactly the recursion c' = 3c + eps 2^l,
c'(E-append) = c, reproducing the displayed sum. In particular
c_-(w) = -c_+(w) for every word: the sum is sign-homogeneous.

**Coding solution.** n follows w iff every intermediate value has
the prescribed parity, which, unwound the same way, is the single
congruence

    3^a s + c_eps(w) == 0 (mod 2^l),    s = s_eps(w) in [0, 2^l)

(3 is invertible mod 2^l, so the solution class is unique), and the
depth-l value is the exact integer

    u_eps(w) = (3^a s_eps(w) + c_eps(w)) / 2^l = T_eps^l(s_eps(w)).

The **state** of w is the pair (3^a, u_eps(w)); S_eps(l) denotes the
set of states of all 2^l length-l words. Since each word has exactly
one class and each class one word, w <-> s is a bijection at every
depth (evidence check 2 confirms it exhaustively to l = 12).

**Affine identity.** For all t >= 0: n = s + 2^l t follows the same
word as s (parities depend on n mod 2^l step-by-step as above), and

    T_eps^l(s + 2^l t) = (3^a s + c + 3^a 2^l t) / 2^l = 3^a t + u.

This is the definitional sense in which (3^a, u) is the depth-l
coding datum of the class: T_eps^l acts on the fiber s + 2^l Z as
the affine map t -> 3^a t + u.

## 1. The chain transport (Lemma 1)

**Lemma 1.** For every word w of length l:

(a) s_-(w) = (-s_+(w)) mod 2^l — constant negation c -> -c fixes
the word and induces class negation nu_l : s -> (-s) mod 2^l,
wordwise.

(b) If w is not the all-E word, then u_-(w) = 3^a - u_+(w): the
state transports through the involution phi(A, u) = (A, A - u). The
all-E word has c = 0, s = 0, u = 0 in both signs — the fixed point
(1, 0).

(c) The induced map on state sets is phi away from the fixed state:
S_-(l) = phi(S_+(l) \ {(1,0)}) union {(1,0)}. In particular
|S_-(l)| = |S_+(l)| at every l, and the mod-2^j refined counts obey
the boundary law of section 2.

*Proof.* (a) Multiply 3^a s_+ + c_+ == 0 (mod 2^l) by -1:
3^a (-s_+) + (-c_+) == 0, and -c_+ = c_-. The class solving the
minus-sign congruence for the same word is unique mod 2^l, so
s_- == -s_+.

(b) First, only the all-E word has s_+ = 0. Indeed s_+ = 0 iff
c_+ == 0 (mod 2^l); for a word with a >= 1 odd steps the r-th
O-contribution 3^(a-r) 2^(i_r) has exact 2-adic valuation i_r, and
the valuations i_1 < ... < i_a are pairwise distinct, so
v_2(c_+) = i_1 <= l - 1 < l and c_+ != 0 (mod 2^l). For such a word
the representative of the negated class is 2^l - s_+, whence

    u_-(w) = (3^a (2^l - s_+) - c_+) / 2^l = 3^a - (3^a s_+ + c_+) / 2^l = 3^a - u_+(w).

For the all-E word, a = 0 and c_eps = 0 force s = 0 and u = 0 in
both signs.

(c) w -> w is a bijection of words fixing a; by (a) it covers class
negation, and by (b) every state over a nonzero class transports
through phi, which is an involution (A - (A - u) = u) and commutes
with componentwise reduction mod 2^j. The displayed set identity is
(b) read set-wise. QED

**Remark (relation to L16).** Lemma 1 is the depth-graded,
state-level instance of L16's class negation: nu_l is the 2-power
component of the negation transport a -> -a on Z/(2^j 3^k), realized
wordwise on chain data. L16's theorem — the isomorphism of backward
counting data at mixed moduli — is neither consumed nor re-proved
here; the two statements meet at the class map and differ in what
they grade (counting functions there, coding states here).

**Remark (the forward rig).** The affine identity makes the forward
state-machine reading immediate: extending a class s at depth l by
its lift s + b 2^l (b in {0, 1}) sends the state (A, u) to
(A, (Ab + u)/2) when Ab + u is even and to (3A, (3(Ab + u) + eps)/2)
when odd — the two-branch state transducer on (A, u). Lemma 1
therefore transports the entire forward rig: nu_l carries parity
words (3, +1) -> (3, -1) fixing the word, and states through the
same phi away from the fixed point. The forward-side original of
this transport (the negation pairing law on the extension-state rig,
d2_6 = L70, with the conjugation identity T_(m,-b)(-x) = -T_(m,b)(x)
of the involution interface d2s1_3, and the mirror-algebra form
e2_7 = L64) is cited for mechanism priority, not consumed: the
derivation above runs through the mixed congruence only. The
tag-system bridge d1_5 = L42 realizes the same conjugation at the
machine level (plain-text cites; those claims live outside this
area).

## 2. The boundary law

Write pi_j for componentwise reduction mod 2^j and
S' = S_+(l) \ {(1, 0)}. Since phi commutes with pi_j and is
injective on reduced pairs, Lemma 1(c) gives
pi_j(S_-(l)) = phi(pi_j(S')) union {(1, 0)} and
pi_j(S_+(l)) = pi_j(S') union {(1, 0)}, whence, with
Delta(l, j) = |pi_j(S_-(l))| - |pi_j(S_+(l))|:

    Delta(l, j) = [(1,0) in pi_j(S')] - [(1,1) in pi_j(S')]

(the new point (1, 0) is already present in phi(pi_j(S')) iff its
phi-preimage (1, 1) lies in pi_j(S'), and symmetrically on the plus
side). Delta(l, j) in {-1, 0, +1}: the refined counts of the two
signs deviate by at most the one point at the negation fixed point.
Equivalently Delta = [(1,1) not in pi_j(S')] - [(1,0) not in
pi_j(S')], the form in which the law is re-proved for general
multipliers on the L106 page.

## 3. Deviation cells as window congruences

The two membership tests in the boundary law are congruence and
window conditions on chain data (a, c) alone — no orbit is ever
iterated:

- **Multiplier condition.** (A, u) reduces to multiplier 1 mod 2^j
  iff 3^a == 1 (mod 2^j) iff ord_{2^j}(3) | a. A state of S' has
  a >= 1, so a >= ord_{2^j}(3), and since a <= l this forces
  l >= ord_{2^j}(3): the **support law** — no deviation cell in
  column j below l = ord_{2^j}(3). The thresholds are 1, 2, 2, 4,
  8, 16, 32, 64 for j = 1..8 (direct computation, evidence check
  1), so columns j = 7, 8 are empty below l = 32 and l = 64.
- **Window condition.** u == r (mod 2^j), for r in {0, 1}, is the
  level-2^(l+j) congruence 3^a s + c == r 2^l (mod 2^(l+j)) on the
  chain data, with s = (-c 3^(-a)) mod 2^l. This is the exact
  congruence-plus-window shape of the backward dictionary proved on
  L106 (cited for shape; its general-multiplier form is that page's
  theorem).

So, with brackets ranging over words of length l with a >= 1 and
ord_{2^j}(3) | a:

    Delta(l, j) = [exists w with u == 0 (mod 2^j)] - [exists w with u == 1 (mod 2^j)].

## 4. The instance table

`evidence/main.py` derives the deviation table c2-natively — prefix
recursion on chain data (a, c), classes through the mixed
congruence, never through orbit iteration, each sign solved
independently — and checks every layer: the ord table, the
word <-> class bijection, the chain transport of Lemma 1
exhaustively per word to l = 12, the count identity and the
set-level involution at every l <= 22, the count prefix
|S_+(l)| = 2, 4, 7, 12, 21, 38 (l = 1..6), the boundary law at
every (l, j), and the support law at every cell.

**Result.** On l <= 22, j <= 8 the deviation set is exactly the 12
cells

    (1,1) (2,2) (2,3) (3,2) (3,3) (4,4) (5,4) (6,4) (8,5) (9,5) (16,6) (17,6),

every Delta = +1, no cells in columns j = 7, 8 (forced by the
support law in this range). The same table is derived independently
in the two cross-area formalisms — the forward state machine to
l = 24 (d2_6 = L70's plane) and the mirror algebra to l = 18
(e2_7 = L64's plane) — so three formalisms derive one instance
table; the joint statement's cross-formalism content is
extensionally confirmed on the tested range, and the count identity
holds at every level.

## 5. The prediction leg

The column-opening trichotomy — proved for every odd multiplier
m >= 3 on the L106 page — states: in column j, the first level at
which the multiplier condition can hold is l = ord_{2^j}(m), where
the unique qualifying state is the all-O word's state (m^l, u*)
with u* determined in closed form; Delta at the opening is +1 if
u* == 0 (mod 2^j), -1 if u* == 1 (mod 2^j), and 0 otherwise — the
trichotomy's silent branch is real.

- **m = 3.** u* = 3^l - 1 == 0 (mod 2^j) at every opening (the all-O
  chain telescopes), so every column opens with Delta = +1 —
  matching all six column openings visible in the 12-cell table
  ((1,1), (2,2), (2,3) at ord = 1, 2, 2; (4,4), (8,5), (16,6) at
  ord = 4, 8, 16; evidence check 6).
- **m = 5.** ord_2(5) = 1, and the length-1 all-O word has
  c_+ = 1, s_+ = 1, u* = (5 + 1)/2 = 3. At j = 1: u* == 1 (mod 2),
  so Delta(1, 1) = -1 — the first-cell sign flip of the (5, ±1)
  rigs, derived from the backward dictionary rather than observed.
  At j = 2: ord_4(5) = 1 and u* = 3 is neither 0 nor 1 (mod 4) —
  the silent branch: no (1, 2) cell. Evidence check 7 corroborates
  both by running the m = 5 chain recursion to l = 10.

This is the joint statement's showcase cross-formalism prediction: a
backward-window computation determining a forward state-count sign.

## 6. Scope and honesty

- The claim concerns the depth-l coding data of the (3, ±1) rigs at
  finite levels — all l, exact arithmetic. It asserts nothing about
  orbits, cycles, divergence, or density, and it upgrades nothing in
  the density-barrier chain (L88, L89, L113); its value is the
  negation vocabulary made theorem-shaped across formalisms and the
  three-way independent confirmation of the instance table.
- Proved here: Lemma 1, the boundary law, the window-congruence
  form, and the forward-rig transport as a corollary under the
  affine identity. Cited, never consumed: L16 (backward counting
  isomorphism, context), L70/d2_6 and d2s1_3 (forward-side
  originals), L64/e2_7 (mirror algebra), L42/d1_5 (tag-system
  bridge) — the last four live outside this area and carry their
  own standing on their own pages.
- The m = 5 material is the L106 trichotomy's prediction plus the
  machine corroboration of evidence check 7; the full m = 5 cell
  table is not derived here (see the general-m door).
- The 12-cell table is an exhaustive computation on l <= 22, j <= 8,
  not a for-all-l theorem; what is theorem-grade at every l is the
  count identity, the boundary law (|Delta| <= 1), the support law,
  and the column-opening signs.
