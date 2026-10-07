---
name: theory/g2_divergence/c1/L106_deviation_cell_derivation/_proof
desc: |
  Proof of L106 (deviation cell derivation): (a) by induction on the
  word length through the affine composite; Lemma A by the negation
  involution in affine vocabulary (four steps: sign-flip constants,
  word transport, state transport, bookkeeping); (b) by solving the
  window inequalities for the unique class; (c) by the geometric-sum
  closed form of the all-odd constant and Lemma A's indicators; (d)
  by exact finite enumeration through (b).
tags: []
sources: []
created: 2026-07-23T20:25:00Z
updated: 2026-10-07T20:39:11Z
---

# theory/g2_divergence/c1/L106_deviation_cell_derivation/_proof

[[theory/g2_divergence/c1/L106_deviation_cell_derivation/_index|..]]

***

Notation as on the claim page: T_{m,b} is the Terras map, classes are
s in [0, 2^l), states are (m^{a_l(s)}, T_{m,b}^l(s)), S^+_l and S^-_l
the state sets, pi_j reduction mod 2^j, Delta(l, j) =
|pi_j(S^-_l)| - |pi_j(S^+_l)|, and C_m(l, a) the set of word
constants. Throughout, "word" means a length-l parity word
w = w_0 w_1 ... w_{l-1}, and the constant of a word with odd steps at
positions i_1 < ... < i_a is c_w = sum_{r=1}^{a} m^{a-r} 2^{i_r}.
Well-definedness of class words: the affine form (established in (a))
gives T^i(x) = (m^{a_i} x + c_i)/2^i, so the parity of the step-i
value depends on x mod 2^{i+1} only; hence the length-l word is a
function of the class s mod 2^l.

## (a) Coding solution formula

Existence and uniqueness of the congruence solution are immediate:
m^a is odd, hence invertible mod 2^l. That the solution's genuine
word is w, by induction on l.

Base l = 1: c_w = [w_0 odd] (the only position contributes 2^0 when
odd). The congruence mod 2 reads s == c_w (mod 2) (m odd), so s is
odd exactly when w_0 is an odd step; either branch of T maps s into
Z.

Induction step: write w = w_0 w' with w' of length l - 1 carrying
a' = a - [w_0 odd] odd steps.

Case w_0 even: every position of w' shifts down by one, so
c_w = 2 c_{w'}. The congruence m^a s == -2 c_{w'} (mod 2^l) forces s
even (m odd). Then s/2 satisfies m^{a'} (s/2) + c_{w'} == 0 (mod
2^{l-1}) with a' = a, and T(s) = s/2 has genuine word w' by
induction.

Case w_0 odd: position 0 contributes m^{a-1} 2^0 and the rest is
2 c_{w'}, so c_w = m^{a-1} + 2 c_{w'}. The congruence mod 2 gives s
odd (the constant is odd since m^{a-1} is odd). T(s) = (ms + 1)/2,
and m^{a-1} (ms + 1) = m^a s + m^{a-1}, so

    m^{a'} T(s) + c_{w'} = (m^a s + c_w)/2 == 0  (mod 2^{l-1}),

i.e. T(s) solves the length-(l - 1) congruence for w'; induction
gives its word.

The state value: composing the branch maps along w is the affine map
x -> (m^a x + c_w)/2^l -- each odd step at position i_r contributes
its rig constant multiplied by the m-powers of the later odd steps
and the 2-powers of all later steps, which is exactly the c_w
expansion -- so u = T^l(s) = (m^a s + c_w)/2^l. Both sides of the
words-to-classes correspondence have 2^l elements and every word is
realized by its congruence solution, so the coding is a bijection.
QED (a)

## Lemma A (boundary law)

For every odd m >= 3, l >= 1, j >= 1, with S := S^+_l minus
{(1,0)}: Delta(l, j) = [ (1,1) not in pi_j(S) ] - [ (1,0) not in
pi_j(S) ].

Write neg for the class involution s -> (2^l - s) mod 2^l. Four
steps, all in the affine vocabulary of (a).

*A1 (sign-flip constants).* The composite of the (m,-1) branch maps
along a word w is x -> (m^a x - c_w)/2^l: in the affine expansion
every odd step contributes linearly in the rig constant b, so b = -1
negates each contribution and hence the total.

*A2 (word transport).* For integers x: if x is odd, T_{m,-1}(-x) =
(m(-x) - 1)/2 = -(mx + 1)/2 = -T_{m,+1}(x); if x is even,
T_{m,-1}(-x) = -x/2 = -T_{m,+1}(x). By induction T_{m,-1}^i(-x) =
-T_{m,+1}^i(x) with matching parities at every step. Since class
words are well-defined (head note), the genuine (m,-1)-word of class
neg(s) equals the genuine (m,+1)-word of class s.

*A3 (state transport).* Let 0 < s < 2^l have (+)-state (A, u) =
(m^a, u) with word w. By A2 the class 2^l - s has (m,-1)-word w, so
by A1 its (-)-state value is

    u^- = (m^a (2^l - s) - c_w)/2^l = m^a - (m^a s + c_w)/2^l
        = A - u.

So the (-)-state of neg(s) is phi(A, u) := (A, A - u). The class
s = 0 is all-even in both rigs (state (1, 0)) and neg fixes it.

*A4 (bookkeeping).* A state with A = 1 has a = 0: the all-even word,
realized only by s = 0 (u = s/2^l must be an integer in [0, 1)). So
(1,0) arises in the (+) rig only from s = 0, and (1,1) is never a
(+)-state. Since neg is a bijection pairing the nonzero classes, A3
gives S^-_l = phi(S) union {(1,0)}. phi is an involution and
descends to the involution phi_j on pairs mod 2^j with
phi_j(1,0) = (1,1); involutions are injective, so |pi_j(phi(S))| =
|phi_j(pi_j(S))| = |pi_j(S)| and

    |pi_j(S^-_l)| = |pi_j(S)| + [ (1,0) not in phi_j(pi_j(S)) ]
                  = |pi_j(S)| + [ (1,1) not in pi_j(S) ],
    |pi_j(S^+_l)| = |pi_j(S)| + [ (1,0) not in pi_j(S) ].

Subtract. QED Lemma A

## (b) Backward-window dictionary

(=>) If (m^a, u) is the state of class s with word w, then c_w in
C_m(l, a) by (a), c_w = 2^l u - m^a s == 2^l u (mod m^a), and
0 <= s < 2^l gives 2^l u - c_w = m^a s in [0, 2^l m^a), i.e.
2^l (u - m^a) < c_w <= 2^l u.

(<=) Given such c: by definition of C_m(l, a), c is the constant of
at least one explicit word w with a odd steps -- existence of some
such w is all the direction needs; no uniqueness of the
representation is claimed or used. Set s := (2^l u - c)/m^a, an
integer by the congruence, in [0, 2^l) by the window inequalities.
By (a), the class s has genuine word w and state
(m^a, (m^a s + c)/2^l) = (m^a, u). QED (b)

Remark (window uniqueness, used by the evidence): for fixed c and a,
the two window inequalities pin u to the unique integer congruent to
c 2^{-l} (mod m^a) in the half-open interval [c/2^l, c/2^l + m^a) --
so each word constant produces exactly one state, namely that of its
coding-solution class.

## (c) Column-opening law

Fix j >= 1 and d_j = ord_{2^j}(m).

l < d_j: a state of S has multiplier m^a with a >= 1 (the only
length-l class with a = 0 is s = 0, excluded from S; an all-even
word means s/2^l in Z). m^a == 1 (mod 2^j) iff d_j | a, impossible
for 1 <= a <= l < d_j. So pi_j(S) misses BOTH (1,0) and (1,1) --
each has first component 1, forcing multiplier == 1 (mod 2^j) -- and
Lemma A gives Delta = 1 - 1 = 0.

At l = d_j: multiplier == 1 (mod 2^j) forces d_j | a with
1 <= a <= l = d_j, so a = l: the all-odd word, whose class and state
are unique by (a). Its constant is the geometric sum

    c* = sum_{r=1}^{l} m^{l-r} 2^{r-1} = (m^l - 2^l)/(m - 2),

giving s* = (-c*) m^{-l} mod 2^l and u* = (m^l s* + c*)/2^l as
displayed. Lemma A's indicators then read off u* mod 2^j: if
u* == 0 (mod 2^j), the state (1 mod 2^j, 0 mod 2^j) is present and
(1,1) absent -- the ONLY unit-multiplier state has u == 0 != 1
(mod 2^j) since j >= 1 -- so Delta = +1; symmetrically Delta = -1
for u* == 1; if neither, both are absent and Delta = 0.

For m = 3: c* = 3^l - 2^l == 3^l (mod 2^l), so the congruence
3^l s == -c* == -3^l (mod 2^l) gives s == -1 (mod 2^l): s* =
2^l - 1 (the class of -1, the odd fixed ray of the +1 rig), and

    u* = (3^l (2^l - 1) + 3^l - 2^l)/2^l = (3^l 2^l - 2^l)/2^l
       = 3^l - 1.

At l = d_j, 3^l == 1 (mod 2^j), so u* == 0 (mod 2^j): every column
opens with Delta = +1. The opening lengths are ord_{2^j}(3) = 1, 2,
2, 4, 8, 16 for j = 1..6, i.e. cells (1,1), (2,2), (2,3), (4,4),
(8,5), (16,6) (columns j = 2, 3 share d_j = 2; the j = 7 opening
sits at l = 32).

For m = 5, l = d_1 = 1: c* = (5 - 2)/3 = 1, s* solves 5s == -1
(mod 2), so s* = 1, u* = (5 + 1)/2 = 3 == 1 (mod 2): Delta(1,1) =
-1. The same state read at j = 2 (where ord_4(5) = 1 as well, since
5 == 1 (mod 4)) has u* = 3 == 3 (mod 4), neither 0 nor 1:
Delta(1, 2) = 0 -- the silent zero of the trichotomy, realized. QED
(c)

## (d) Cell reproduction

By Lemma A, each cell Delta(l, j) is decided by two membership
indicators in pi_j(S); by (a) and (b) the set S is exactly
enumerated by the word constants (each word constant yields one
state, the Remark under (b)), with exact integer arithmetic and no
sampling. Exhaustive enumeration over l <= 20, j <= 7 at m = 3
yields nonzero cells exactly at the 12 listed cells, all +1; the six
non-opening cells (3,2), (3,3), (5,4), (6,4), (9,5), (17,6) are
decided by the same exhaustive window test. The boundary law's two
indicator memberships are additionally re-verified against direct
|pi_j(S^-_l)| - |pi_j(S^+_l)| count differences (both rigs
enumerated independently) on a full range -- see the evidence page
for the exact ranges run. Nothing beyond (a), (b), Lemma A, and
finite exact enumeration is consumed. QED (d)

## The chain-algebra reading

The constants C_m(l, a) are exactly the constants of backward odd-chains: a
length-a backward chain from u with per-step exponents e_r >= 1 composes to m^a
v = 2^{e_1 + ... + e_a} u - c with c = sum_r m^{a-r} 2^{E_r}, E_r the partial
exponent sums -- the same sum shape as C_m(l, a) with l the total exponent (the
chain algebra of [[theory/g2_divergence/c1/L56_anchored_ray_family/_index|L56]], whose
depth-graded family these constants price). The odd-children rotation (L14;
v -> 4v + 1, shifting one step's exponent by 2) at the node of the r-th odd
step inserts two even steps after that step (T^3(4v + 1) = T(v) at
(m, b) = (3, +1)), so it acts on constants by i_s -> i_s + 2 for every
s > r, with l -> l + 2, i.e. c -> c + 3 sum_{s>r} m^{a-s} 2^{i_s}
(= c + sum_{s>r} m^{a-s+1} 2^{i_s} at m = 3); it moves a single index only
at r = a - 1, and the start class and the nodes before step r change with
it: rotations sweep the constant set through residue classes mod m^a; for
m = 3 the sweep is unipotent (4 has order 3^{a-1} mod 3^a). This is the
mechanism by which columns CLOSE: as l - a grows, the window 2^l
(u - m^a) < c <= 2^l u admits sweeps long enough to hit the boundary residues
2^l u == c (mod m^a) for u == 1 (mod 2^j), making (1,1) present and Delta = 0.
In the verified range the closings are decided exactly by the finite window
test; a proved general closing law is the named open item -- see the
[[research/g2_divergence/c1/deviation_cell_derivation_l106/doors/column_closing_law/_index|column_closing_law]]
door.
