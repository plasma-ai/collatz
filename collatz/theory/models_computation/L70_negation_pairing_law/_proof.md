---
name: theory/models_computation/L70_negation_pairing_law/_proof
desc: |
  Proof of L70: the bridge identity T_{m,-b}(-x) = -T_{m,b}(x)
  (proved inline), word transport through orbit negation, state
  transport via the affine prefix identity at t = -1, the two
  one-point facts ((1,0) only from s = 0; (1,1) never a (+) state)
  that make the set surgery count exactly, and the descent of phi
  mod 2^j that yields the deviation law.
tags: []
sources: []
created: 2026-07-23T18:05:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/models_computation/L70_negation_pairing_law/_proof

[[theory/models_computation/L70_negation_pairing_law/_index|..]]

***

Setting and notation as on the claim page: shortcut map T_{m,b},
extension state (A, u) = (m^{a_l(s)}, T^l(s)) of the class
s in [0, 2^l), state sets S^+_l and S^-_l, negation
neg_l(s) = (-s) mod 2^l, involution phi(A, u) = (A, A - u).

**Bridge identity.** For every integer x:
T_{m,-b}(-x) = -T_{m,b}(x), and negation preserves parity. For even
x: T_{m,-b}(-x) = -x/2 = -(x/2). For odd x: -x is odd and
m(-x) + (-b) = -(mx + b) is even (m, x, b all odd), so
T_{m,-b}(-x) = -(mx + b)/2 = -T_{m,b}(x). By induction on i,
T_{m,-b}^i(-x) = -T_{m,b}^i(x) for every i >= 0.

**(I) Word transport.** The forced parity word of a class is the
parity word of the T-orbit of any representative (well defined mod
2^l by the affine prefix identity — L491's one-step identity
iterated l times). By the bridge identity and parity
preservation, the orbit parities of -s under (m,-1) equal those of s
under (m,+1); since neg_l(s) is the class of -s, the class-level
words agree. QED (I).

**(II) State transport.** Let s in (0, 2^l) have (m,+1) state
(A, u). The representative 2^l - s of neg_l(s) equals s - 2^l
negated, so by the bridge identity and the affine prefix identity
at t = -1 — valid for every odd m, odd b, and every integer t,
since it is L491's one-step affine identity iterated l times:
T_{m,-1}^l(2^l - s) = -T_{m,+1}^l(s - 2^l) = -(u - A) = A - u.
By (I) the parity words agree, so the odd-step counts agree and the
multiplier component is the same A = m^{a_l(s)} on both sides: the
(m,-1) state of neg_l(s) is (A, A - u) = phi(A, u).

For s = 0: the all-zeros class has an all-even forced word in both
rigs (T(0) = 0), hence state (1, 0) on both sides, and
neg_l(0) = 0; phi(1, 0) = (1, 1) != (1, 0), so s = 0 is genuinely
exceptional for transport. The fixed classes of neg_l are exactly
{0, 2^{l-1}}: s === -s mod 2^l iff 2s === 0 mod 2^l iff
s in {0, 2^{l-1}}. The class 2^{l-1} needs no exception -- the
s != 0 case applies verbatim and relates the two rigs' states AT THE
SAME CLASS through phi. phi is an involution exactly
(phi(phi(A, u)) = (A, A - (A - u)) = (A, u)) and, since it acts
componentwise by subtraction, also after componentwise reduction mod
2^j. QED (II).

**(III) Count identity.** neg_l is a bijection of the classes, so by
(II), S^-_l = phi(S^+_l minus {(1,0)}) union {(1,0)}. Two one-point
facts make the count exact.

- (a) The state (1, 0) arises in the (+) rig ONLY from s = 0: A = 1
  forces a_l(s) = 0, an all-even forced word, so T^l(s) = s / 2^l;
  with 0 <= s < 2^l and u = s/2^l an integer, u = 0 and s = 0.
- (b) (1, 1) is NEVER a (+) state: by the same computation an A = 1
  state has u = s/2^l < 1.

phi is injective; by (b) the phi-preimage (1,1) of (1,0) is not in
S^+_l, so phi(S^+_l minus {(1,0)}) misses (1,0) and has size
|S^+_l| - 1 by (a); the disjoint union with {(1,0)} has size exactly
|S^+_l|. QED (III).

**(IV) Deviation law.** Write S = S^+_l minus {(1,0)} and pi_j for
componentwise reduction mod 2^j. phi descends to an involution phi_j
of reduced pairs with pi_j o phi = phi_j o pi_j, so
|pi_j(phi(S))| = |pi_j(S)|. From the set identity of (III):
|pi_j(S^-_l)| = |pi_j(phi(S)) union {(1,0)}| = |pi_j(S)| +
[(1,0) not in phi_j(pi_j(S))] = |pi_j(S)| + [(1,1) not in pi_j(S)],
using phi_j^{-1}(1,0) = phi_j(1,0) = (1,1). Likewise
|pi_j(S^+_l)| = |pi_j(S)| + [(1,0) not in pi_j(S)] (the s = 0 state
contributes (1,0) exactly when no other state reduces to it).
Subtracting gives Delta(l,j) = [(1,1) not in pi_j(S)] -
[(1,0) not in pi_j(S)] in {-1, 0, +1}. QED (IV).

**Cell tables.** The m = 3 and m = 5 deviation-cell tables on the
claim page are finite machine-checked data (evidence check 4), not
consequences of the law alone; the law explains their shape exactly.
The m = 5 sign flip at (l, j) = (1, 1) is the law in miniature: at
l = 1 the only s != 0 state is (5, 3) === (1, 1) mod 2, so (1,1) is
present and (1,0) absent from pi_1(S), giving Delta = -1; for m = 3
the state is (3, 2) === (1, 0) mod 2, giving Delta = +1. Nothing in
the law is m-specific beyond which reduced pair the early states
happen to hit.

**Dependency discipline.** The proof consumes exactly: L69's
extension-state machine (the state objects of clauses (I) and
(II)), the affine prefix identity in the general odd-m, odd-b,
every-integer-t form it needs — supplied by
[[theory/models_computation/L491_negation_conjugation_transducer/_index|L491]]'s
one-step affine identity by induction on l (L69 records the
instance its own (3, +1) machine uses; its claim of record is
scoped to that rig) — and the inline bridge identity. The
conjugation mechanism and its transducer realization are also
L491's content: this page instantiates that mechanism at the
extension-state level.
