---
name: theory/wall/wallb/d4_d5/L303_valuation_windows/_proof
title: L303 -- proof
desc: |
  Proof of L303: the LTE anchor exclusion with exact K_0 depths,
  the last-letter pairing bound killing the shape at every depth,
  the liminf-recast analysis with the full union honestly left
  undecided, the fenced census/witness second kill, both verdict
  legs (v_p erases sign(c_w); family content is a multiplier
  port), and the design rule any successor must satisfy.
tags: []
sources: []
created: 2026-07-24T03:28:04Z
updated: 2026-10-07T22:12:09Z
---

# L303 -- proof

***

This is a dead-end record: valuation-growth windows cannot be a
measure-relaxed decrease shape, because their validity domain is
provably never small. Throughout, w is a length-m parity word with
window affine data (o, c_w) -- x_m 2^m = q^o x_0 + c_w on w's class
mod 2^m; the recursion is c_w -> q c_w + c 2^i at an odd letter of
index i, c_w unchanged at an even letter. The valuation prime is p,
the family multiplier q.

## (i) The anchor fails the hypothesis from an exact depth

On the all-ones word, each of the m odd letters multiplies by q and
adds c 2^i, giving c_w(1^m) = c (q^m - 2^m)/(q - 2) -- equivalently
(q - 2) c_w(1^m) = c (q^m - 2^m); at c = +1 this is the closed form
used below, and the sign factor is irrelevant to valuations.

For p odd with p not dividing 2q, put d = ord_p(q 2^(-1) mod p) and
C = v_p(q^d - 2^d). Then p | q^m - 2^m iff (q/2)^m == 1 mod p iff
d | m, and the lifting-the-exponent lemma gives
v_p(q^m - 2^m) = C + v_p(m) when d | m. So v_p(c_w(1^m)) grows like
v_p(m) -- logarithmically at best -- while the validity hypothesis
demands v_p >= theta m, linear. The crossing depth is effective:
scan m directly below p^(s*+1), where s* is the least s with
theta p^s > C' + s and theta p^s (p - 1) > 1 (C' the constant after
removing v_p(q - 2)); past that point the per-interval margin
theta p^s - (C' + s) increases with s, which is the induction
certificate. In detail: v_p(c_w(1^m)) is C' + v_p(m) when d | m and
0 otherwise (p | q - 2 forces d = 1), and 0 < theta m is never
valid. On the interval p^s <= m < p^(s+1), v_p(m) <= s and
theta m >= theta p^s, so a valid depth there needs
C' + s >= theta p^s. The margin theta p^s - (C' + s) is positive at
s = s*, and passing from s to s + 1 adds theta p^s (p - 1) - 1,
which is positive at s* and grows with s; so the margin is positive
at every s >= s*, no depth m >= p^(s*) is valid, and the scan below
p^(s*+1) sees every valid depth; K_0 is one more than the largest
valid depth it finds (1 if there is none). The result is an exact
K_0(p, q, theta) per configuration (33 rows over the 11 LTE-valid
pairs times three thetas; K_0(5, 3, 1/4) = 5): the anchor family is
OUTSIDE the validity domain at every depth m >= K_0. The jump words
behave the same way for the opposite reason: 0^m has c_w = 0 (inside
V by the +infinity convention -- it is the descent word), and
0^(m-1)1 has c_w = c 2^(m-1) with v_p = 0.

Exclusion of the climb anchor is FREE for this candidate -- and that
is the tell. A measure-relaxed decrease shape must EAT the killer
families at vanishing density cost, not exclude them by hypothesis;
excluding them moves the whole burden onto the size of the
exceptional set. That size is what dies next.

## (ii) The kill: the validity domain is never small

**Pairing bound.** Pair each word u.[0] with u.[1] (same prefix u of
length m - 1). Their coefficients are c_u and q c_u + c 2^(m-1). If
an odd prime p divided both, it would divide their combination
(q c_u + c 2^(m-1)) - q c_u = c 2^(m-1) -- impossible. So p divides
at most one coefficient per pair, and

#{w : |w| = m, p | c_w} <= 2^(m-1).

Validity at depth m requires v_p(c_w) >= theta m > 0, and v_p is an
integer, so validity implies p | c_w. Hence for EVERY depth m >= 1:

d(V_theta(m)) <= 1/2, so d(E at depth m) >= 1/2,

attained at m = 1, where V(1) is exactly the even numbers (the zero
word). No schedule of (p, theta, m) makes the exceptional set
density 0: the requirement d(E) -> 0 is violated by a factor that
never shrinks, at any depth, for any odd p, any theta > 0. This is
the whole kill -- one pairing, no census, no asymptotics. The
exceptional set has density >= 1/2 at every depth (at m = 1 it is
exactly the odd numbers, an AP-tail), so the candidate never reaches
the density-0 coordinate where the exclusion-ledger robustness
theorem and its corollary speak (clauses (ii)-(iii) of
[[theory/wall/wallb/d4_d5/L204_exclusion_ledger/_index|L204]], a
no-AP-tail theorem; L204 is refuted as stated at its clause (i)), and
no exclusion-ledger figure enters this kill.

The pairing bound is structural for every odd p -- nothing in the
argument reads p beyond oddness, and nothing reads q or c at all
(the machine grid enforces all 18 configs
(p, q, c) in {5, 7, 11} x {3, 5, 9} x {+-1} directly).

## (iii) The liminf recast, and exactly what it leaves open

The source shape's orbit-level form conditions on
liminf v_p(c_w(word_m(x)))/m >= theta, i.e. membership in the
increasing union O_theta of onset layers O_{theta,M}
(validity at every depth m >= M). Each layer obeys the pairing bound
UNIFORMLY: O_{theta,M} is a subset of V_theta(m) for every m >= M,
so upper density(O_{theta,M}) <= 1/2 for every M. The exact census
sharpens the layer bound wherever computed: validity at depth 44
with theta >= 1/22 forces v_5 >= 2, and the exact count of length-44
words with 25 | c_w is 703693093818, so every layer with M <= 44 has
upper density <= 703693093818/2^44 -- the exact share sitting at the
p^-j heuristic.

What is NOT decided: the natural density of the full union O_theta.
Per-layer upper bounds strictly below 1 do not transfer to an
increasing union (only density-1 limits transfer for free), so
d(O_theta) is open in both directions. The bar verdict does not need
it: the door's burden is the CANDIDATE's exhibit that its
exceptional set has density 0, i.e. d(O_theta) = 1. No such exhibit
exists, every provable bound points the opposite way (layers <= 1/2
uniformly, exact shares ~p^-j at every computed depth -- the
validity side is the small side wherever anything is computable),
and the fixed-depth form is killed outright at every depth by (ii).
The missing limit exchange is an obligation on the candidate's side,
not the kill's. See
[doors/full_union_density/](../../../../../research/wall/wallb/d4_d5/valuation_windows_l303/doors/full_union_density/_index.md).

## (iv) The decrease is false on V itself (fenced second kill)

Independently of size: the validity domain contains entire residue
classes that CLIMB. The exact census DP over states
r = c_w mod p^j (odd-letter transition r -> (q r + c 2^i) mod p^j)
counts N_{p^j}(m, k) = #{w : |w| = m, k odd letters, p^j | c_w}
exactly, and climb-heavy divisible words (q^o > 2^m) exist at once.
Flagship, (q, c) = (3, +1): the word 110011 has o = 4 and
c_w = 3 (3 (3 + 2) + 2^4) + 2^5 = 125 = 5^3 exactly, realized on the
class x == 19 mod 64, so

T^6(x) = (81 x + 125)/64 > x for ALL x > 0

(81 - 64 = 17 > 0 and 125 > 0): a full density-1/64 residue class
inside the 5-adically-deep domain (v_5 = 3) that climbs in one
window. The twin mirror is the same word at c = -1: c_w = -125 on
the class 45 == -19 mod 64. At q = 5 the word 11011011 gives a climb
witness at (p, j) = (7, 2) (o = 6, 5^6 > 2^8). FENCE: these are
finite-depth witnesses (m <= 48, j <= 4); existence of climb-heavy
words with v_p >= theta m for FIXED theta at ALL large m is not
claimed. The bar verdict rests on (ii) alone; this leg shows the
candidate fails independently even where its hypothesis holds.

## The two verdict legs

**Sigma leg -- sigma-blind, proven.** Every odd-letter contribution
to c_w carries exactly one factor c, so c_w^(q,-1) = -c_w^(q,+1) for
every word (induction on the recursion; asserted exhaustively by
machine). Since v_p(-y) = v_p(y), every valuation-window datum --
validity domains, censuses, K_0 depths, witnesses -- is
twin-identical; the DP state tables at c = -1 are the c = +1 tables
under the relabeling r -> -r mod p^j, with identical zero columns.
This answers the magnitude-vs-sign question for valuation windows:
v_p consumes MAGNITUDE ONLY. The sign of the additive term --
sign(c_w) = c, the one sign-variant bit the coefficient has -- is
precisely the bit valuation data erase.

**Family leg -- family-blind.** Every leg above runs verbatim at
q in {5, 9}: the LTE identity, the K_0 table, the pairing bound, the
censuses, and a q = 5 climb witness. Family content enters only
through the constants d = ord_p(q 2^(-1)) and C -- a multiplier
port, the same shape as the drift port of the Tao row
([[theory/wall/wallb/d4_d5/L302_tao_mechanism/_index|L302]]), never a sign
port.

## Why nothing along this line can work (the design rule)

The window coefficient c_w is a WORD function, and word-defined data
carry no sign content (the ledger's transport arguments: L204's sigma
leg, in a row refuted as stated at its clause (i), and L571's sign
leg); its single sign-variant bit is the global factor
sign(c_w) = c, and sign(c_w) alone is a constant -- constant data
are blind. Reading c_w through v_p erases even that bit. So any successor shape must
read sign(c_w) COUPLED to orbit-value/order data, outside the
cylinder + v_2 + |n| transfer grammar. That specification is exactly
what the door's terminal shape demanded -- and the general affine
collapse kills it: residue-alphabet couplings collapse to word data
plus an initial label with c-independent censuses. L249 first filed
that kill and is refuted as stated; its surviving successor, through
the refuted L560, is L571, whose kill of s4/s4b at q = 3 and on the
twin off upper-density-0 sets, on its witnessed closure inventory, is its
clause (v), open there.

**Boundary.** All of this kills the DOOR-4 shape (decrease off a
small exceptional set). The same window in its original conditional
role -- a hypothesis on every putative divergent orbit, no density
claim (gf1's bench, L174/L180) -- makes no claim this row touches;
the two records cite each other and stay separate.
