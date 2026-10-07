---
name: theory/models_computation/L491_negation_conjugation_transducer/_proof
desc: |
  Proof of L491: the two-branch conjugation computation and its
  orbit induction, the one-step affine identity giving class
  descent, the relation identity through the class bijection,
  transducer correctness by the two's-complement carry argument,
  and the counting argument for the fusion principle with its
  one-sided and two-sided cases.
tags: []
sources: []
created: 2026-07-23T18:05:00Z
updated: 2026-10-07T19:56:18Z
---

# theory/models_computation/L491_negation_conjugation_transducer/_proof

[[theory/models_computation/L491_negation_conjugation_transducer/_index|..]]

***

Notation as on the claim page: T = T_{m,b}, words are LSB-first,
neg_l(s) = (2^l - s) mod 2^l.

**Step 1 (conjugation).** parity(-x) = parity(x) is clear. If x is
even: T_{m,-b}(-x) = -x/2 = -(x/2) = -T_{m,b}(x). If x is odd, -x is
odd and m(-x) + (-b) = -(mx + b) is even (m, x, b all odd), so
T_{m,-b}(-x) = -(mx + b)/2 = -T_{m,b}(x). Induction on l transports
the identity along orbits (negation preserves parity at every step),
giving word_l^{(m,-b)}(-x) = word_l^{(m,b)}(x) for every l. QED (i).

**Step 2 (class descent).** For any rig (m, b) and any integers s, t:
T(s + 2^l t) = T(s) + m^{parity(s)} 2^{l-1} t -- for even s both
sides halve; for odd s, (m(s + 2^l t) + b)/2 = (ms + b)/2 +
m 2^{l-1} t. By induction the first l parities of s + 2^l t equal
those of s: word_l is a class function mod 2^l, so R_l^{(m,b)} is the
graph of a function on Z/2^l and |R_l| = 2^l. (Only this one-step
form is used; the full prefix identity with the accumulated
multiplier is L69's, proved there for the rig (3, +1) only.)

**Step 3 (relation identity).** By Steps 1-2, for every class s:
word_l^{(m,-b)}(neg_l(s)) = word_l^{(m,b)}(s), since neg_l(s) is the
class of -s. As neg_l is a bijection of Z/2^l, mapping the class
coordinate of R_l^{(m,b)} by neg_l yields exactly R_l^{(m,-b)}.

**Step 4 (transducer correctness).** Two's complement:
(2^l - s) mod 2^l = ((~s) + 1) mod 2^l on l bits. Adding 1 to ~s
LSB-first propagates a carry through the low 1-run of ~s -- which is
the low 0-run of s -- and stops at the first 0 of ~s, i.e. at the
lowest 1 of s. The output therefore copies the bits of s up to and
including its lowest 1 and flips every bit above; for s = 0 there is
no 1 and the output is all zeros (-0 = 0). That is exactly the A/B
automaton displayed: A copies until it reads the first 1 (emitting it
unchanged, moving to B), B flips. QED (ii).

**Step 5 (fusion).** Psi_l has full domain on the left (every
reachable sigma_l-state is sigma_l(s) for some s) and full range on
the right (every reachable sigma'_l-state is sigma'_l(s') for some
s', and s' = neg_l(s) for s = neg_l(s'), neg_l being an involution).
If Psi_l is right-unique it is therefore a surjective function from
the left reachable set onto the right one, giving
#states^{(m,b)}_l >= #states^{(m,-b)}_l; if its converse is also
right-unique the function is injective (two left states sharing an
image would both be determined by it), hence a bijection, and the
counts coincide. Nothing reverses: equality of counts is compatible
with Psi_l failing right-uniqueness (the evidence carries an explicit
four-class synthetic witness). QED (iii).
