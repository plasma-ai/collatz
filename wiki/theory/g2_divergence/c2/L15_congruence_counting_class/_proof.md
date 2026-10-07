---
name: theory/g2_divergence/c2/L15_congruence_counting_class/_proof
desc: |
  Proof of L15: backward step structure, the level-k residue system,
  word distinctness and sizes, the weighted split-adversary game and
  certificates, the three-step soundness theorem, the level-1
  emptiness theorem, and the computed certificate table.
tags: []
sources: []
created: 2026-07-23T20:15:00Z
updated: 2026-10-07T20:35:16Z
---

# theory/g2_divergence/c2/L15_congruence_counting_class/_proof

[[theory/g2_divergence/c2/L15_congruence_counting_class/_index|..]]

***

Everything is stated for both signs at once. For eps in {+1, -1},
T_eps acts on positive integers by T_eps(n) = n/2 for n even,
(3n + eps)/2 for n odd. The backward tree of a base b >= 1 is
tree_eps(b) = {n >= 1 : T_eps^j(n) = b for some j >= 0}. Counting
functions at level k >= 1: for a in Z/3^k,

f_a(x) = #{n in tree_eps(b) : n <= x, n == a (mod 3^k)}.

A class a is a **unit** class when 3 does not divide a.

## 1. Backward step structure

**Lemma 1.** Let m >= 1.

(a) 2m is a preimage of m under T_eps, and it is the unique even one.

(b) m has an odd preimage iff m == 2 eps (mod 3), in which case it is
unique, equal to u = (2m - eps)/3, and automatically odd.

(c) If m == 0 (mod 3) then m has no odd preimage, and no element of
the doubling chain m, 2m, 4m, ... has one either.

*Proof.* (a) T_eps(2m) = m; an even preimage n satisfies n/2 = m, so
n = 2m. (b) An odd preimage n satisfies (3n + eps)/2 = m, i.e.
n = (2m - eps)/3, which is an integer iff 3 | 2m - eps, iff
2m == eps (mod 3), iff m == 2 eps (mod 3) (multiply by 2, the inverse
of 2 mod 3). When integral, 2m - eps is odd (2m even, eps odd), and an
odd multiple of 3 has odd quotient, so n is odd as required. (c) If
m == 0 (mod 3) then 2m - eps == -eps (mod 3) is not divisible by 3, so
no odd preimage; and 2m == 0 (mod 3), so every element of the doubling
chain is again == 0 (mod 3). QED

(For the record: u >= 1 holds at every available m in both signs --
the smallest available m is 2 at eps = +1, giving u = 1, and 1 at
eps = -1, giving u = 1 -- so availability always produces a positive
odd preimage.)

## 2. The level-k residue system

Fix k >= 1; residues are mod 3^k unless said otherwise.

**Lemma 2.** Let m == a (mod 3^k), m >= 1.

(a) The even preimage 2m lies in class 2a.

(b) If a == 2 eps (mod 3), the odd preimage u = (2m - eps)/3 satisfies
3u == 2a - eps (mod 3^k). Consequently u is determined mod 3^{k-1},
and its class mod 3^k is one of the 3 lifts of that determined class.
Which lift occurs is determined by m mod 3^{k+1} and is not a function
of a.

(c) For k >= 2 all three lifts share one residue mod 3, so the mod-3
fate of the odd child (available, unavailable unit, or dead) is
determined by a; for k = 1 the three lifts are 0, 1, 2 mod 3.

*Proof.* (a) Immediate. (b) 3u = 2m - eps == 2a - eps (mod 3^k) since
3^k | m - a implies 3^k | 2(m - a). Availability makes 2a - eps
divisible by 3, and a congruence 3u == c (mod 3^k) with 3 | c pins u
mod 3^{k-1}, with exactly 3 solutions mod 3^k (the lifts, differing by
multiples of 3^{k-1}). For lift dependence: replacing m by m + 3^k and
m + 2 * 3^k changes u by 2 * 3^{k-1} and 4 * 3^{k-1}, which are
distinct and nonzero mod 3^k, so all three lifts occur as m varies
over a fixed class mod 3^k, and m mod 3^{k+1} determines 2m - eps mod
3^{k+1}, hence u mod 3^k exactly. (c) The lifts differ by multiples of
3^{k-1}; for k >= 2 those are == 0 (mod 3), so the lifts agree mod 3;
for k = 1 they differ by 1 and exhaust Z/3. QED

**Definition 1 (level-k system).** The level-k backward system
S_eps^k has states Z/3^k; a deterministic even edge a -> 2a with size
scale 2 at every state; and, at every available a (a == 2 eps mod 3),
nondeterministic odd edges a -> b to each of the 3 lifts b (those b
with 3b == 2a - eps mod 3^k), with size scale 2/3 up to an additive
shift (Lemma 4 below). Classes == 0 (mod 3) are **dead**: no odd edge
ever leaves them and the even edge keeps them dead (Lemma 1c).

**Mixed moduli.** The same data defines a system on Z/2^j 3^k: even
edges a -> 2a; odd edges a -> b for the 3 solutions b of
3b == 2a - eps (mod 2^j 3^k) (b is determined mod 2^j since 3 is
invertible there, with 3 lifts mod 3^k), available iff a == 2 eps
(mod 3). The transfer theory of these mixed systems is developed in
L16; the growth soundness theorem below is proved for pure 3^k moduli
only (its anchor step uses that 2 generates the units of Z/3^k, which
fails at mixed moduli -- see the wording pins on the claim page).

## 3. Words, distinctness, sizes

**Definition 2 (words).** A backward word of composition (e, o) from a
tree element n is a sequence of e even steps (n' -> 2n') and o odd
steps (n' -> (2n' - eps)/3, taken only at n' == 2 eps mod 3), in any
order, applied starting at n. Every intermediate element is again in
the tree: its forward T_eps-orbit passes through n and then through b.

**Lemma 3 (distinctness).** The map (source element, word) -> final
element is injective over all sources in the tree and all words of a
fixed composition (e, o).

*Proof.* Let w be the final element of a composition-(e, o) word from
source n. Each backward step inverts one forward step, so
T_eps^{e+o}(w) = n, and the forward orbit of w retraces the word in
reverse. The type of each forward step is determined by the parity of
the element it acts on (even elements halve, odd elements take the odd
step), so w together with the length e + o determines the entire step
sequence, hence the word, and determines the source n = T_eps^{e+o}(w).
Distinct (source, word) pairs of the same composition therefore have
distinct final elements. QED

**Lemma 4 (sizes).** Let w be obtained from n by a word of composition
(e, o), and beta = 2^{e+o} / 3^o. Then w <= beta (n + s) with
s = s(o) = o * 3^{o-1}, independent of e. For eps = +1 the sharper
bound w <= beta n holds.

*Proof.* Write the word's steps in order with scale factors lambda_i
in {2, 2/3} and additive constants delta_i: an even step maps n' to
2n' (delta = 0); an odd step maps n' to (2n' - eps)/3 <=
(2/3) n' + 1/3, so delta_i <= 1/3, and for eps = +1, delta_i < 0.
Composing,

w <= (prod_i lambda_i) n + sum_i delta_i (prod_{j > i} lambda_j)
= beta n + sum over odd steps of (1/3) (tail product).

Each tail product is a product of factors from {2, 2/3}, hence at most
2^{e+o} = beta * 3^o, and there are o odd steps, so the error term is
at most o * (1/3) * beta * 3^o = beta * o * 3^{o-1}. For eps = +1
every delta_i <= 0 and w <= beta n. QED

## 4. The split-adversary game and certificates

The level-k data does not determine which lift an odd child takes
(Lemma 2b: the lift depends on m mod 3^{k+1}, invisible at level k).
The game models that ignorance adversarially: at every odd step the
adversary picks the lift. Reality is one particular play, so every
play-uniform lower bound is sound.

**Definition 3 (game value).** Fix (k, eps) and integer weights
c = (c_a >= 0 : a in Z/3^k). The game value W_c(e', o', a) is defined
by the recurrence

W_c(0, 0, a) = c_a, and
W_c(e', o', a) = [e' > 0] W_c(e' - 1, o', 2a) + [o' > 0 and avail(a)]
min over the 3 lifts b' of W_c(e', o' - 1, b'),

where avail(a) means a == 2 eps (mod 3) and an indicator [P] is 1 when
P holds and 0 otherwise.

**Definition 4 (certificate).** A level-k certificate is a tuple
(k, eps, e, o, c, r) with c as above, c not identically zero and
c_a > 0 for at least one unit class a, r > 1 rational, and

W_c(e, o, a) >= r c_a for every a with c_a > 0.

The nondegeneracy clause is load-bearing: without it the zero tuple is
vacuously a "certificate" for any r. Define gamma*_k = the supremum of
log r / log beta over level-k certificates with beta = 2^{e+o}/3^o > 1
(and gamma*_k = 0 if none exists).

**Theorem 1 (soundness).** Let (k, eps, e, o, c, r) be a certificate
with beta = 2^{e+o}/3^o > 1, and let b be a positive integer whose
tree contains an element n_0 in some unit class mod 3. (Any b not
divisible by 3 qualifies via n_0 = b itself. If 3 | b the hypothesis
is unsatisfiable: by Lemma 1c, tree_eps(b) is the doubling ray
{2^i b}, entirely == 0 mod 3, and nothing is claimed -- such a ray has
logarithmic counting.) Then there are effective constants C > 0, x_0
(depending on b) with

#(tree_eps(b) cap [1, x]) >= C x^gamma for all x >= x_0, where
gamma = log r / log beta.

Moreover for rationals p/q: gamma >= p/q iff r^q >= beta^p, an exact
integer comparison.

*Proof.* Steps 2-3 use only the axioms (i)-(vii) of the claim page;
Step 1 verifies that the true counting data of tree_eps(b) satisfies
the anchor (vii). This separation is what makes the implication a
derivation IN the axiom class, which is what L16's model semantics
consumes.

**Step 1 (the true tree satisfies the anchor (vii)).** 2 is a
primitive root mod 3^k for every k >= 1: ord_3(2) = 2 = phi(3), and
2^2 = 4 is not 1 mod 9, so by the lifting lemma for odd prime powers
ord_{3^k}(2) = phi(3^k) for all k. Hence the doubling orbit n_0,
2 n_0, 4 n_0, ... meets every unit class mod 3^k within phi(3^k)
steps (n_0 is a unit, and multiplication by the powers of 2 sweeps
the full unit group), and all these elements lie in tree_eps(b)
(Lemma 1a). So f_a(x_1) >= 1 for every unit class a, with
x_1 = n_0 * 2^{phi(3^k)}.

**Step 2 (one round of the game).** Put Phi(x) = sum_a c_a f_a(x) and
let s = s(o) be the size shift of Lemma 4. Claim:

Phi(x) >= r Phi(x/beta - s) for all x >= beta (x_1 + s).

For a single tree element n define N_c(e', o', n) = the c-weighted
count, by the class of the endpoint, of the composition-(e', o') words
from n. Splitting the words by their first step (even words to 2n,
odd words to u(n) when available -- disjoint families) gives the exact
recursion

N_c(0, 0, n) = c_{class(n)}, and
N_c(e', o', n) = [e' > 0] N_c(e' - 1, o', 2n) + [o' > 0 and
avail(class(n))] N_c(e', o' - 1, u(n)).

Induction on e' + o' yields N_c(e', o', n) >= W_c(e', o', class(n)):
the even terms match, and the odd term satisfies
N_c(e', o' - 1, u(n)) >= W_c(e', o' - 1, class(u(n))) >= the min over
the 3 lifts, since class(u(n)) is one of the lifts of class(n)
(Lemma 2b). This per-element induction is the formal content of "the
real splits are one particular play of the adversary game".

Now sum over tree elements n <= x/beta - s. Every counted endpoint w
satisfies w <= beta (n + s) <= x (Lemma 4) and lies in the tree, and
distinct (n, word) pairs give distinct endpoints (Lemma 3), so no
element's weight is counted twice:

Phi(x) >= sum_n N_c(e, o, n)
>= sum_a f_a(x/beta - s) W_c(e, o, a)
>= sum_a f_a(x/beta - s) r c_a = r Phi(x/beta - s),

where the middle line groups the tree elements n <= x/beta - s by
class and the last inequality applies the certificate on classes with
c_a > 0 and drops classes with c_a = 0 (W >= 0 always). This
derivation consumed only (i)-(v) and the certificate.

**Step 3 (iterate).** Let y_0 = beta (x_1 + s) and
y_{t+1} = beta (y_t + s). By Step 2, Phi(y_{t+1}) >= r Phi(y_t) for
all t >= 0, and Phi(y_0) >= r Phi(x_1) >= r c_{a*} >= r, where a* is
a unit class with c_{a*} > 0 (Definition 4) and f_{a*}(x_1) >= 1 by
Step 1. Hence Phi(y_t) >= r^{t+1} for all t. Unrolling the recursion,
y_t = beta^t y_0 + s (beta + ... + beta^t) <= C_1 beta^t with
C_1 = y_0 + s beta/(beta - 1). For x in [y_t, y_{t+1}), monotonicity
of Phi gives Phi(x) >= Phi(y_t) >= r^{t+1}, while
x < y_{t+1} <= C_1 beta^{t+1} bounds t from below by
log(x/C_1)/log beta - 1; combining, Phi(x) >= C_2 x^{log r / log beta}
with effective C_2 > 0. Finally #(tree_eps(b) cap [1, x]) >=
Phi(x) / max_a c_a. The rational comparison: log r / log beta >= p/q
iff q log r >= p log beta iff r^q >= beta^p (all quantities exceed 1).
QED

## 5. The level-1 emptiness theorem

**Theorem 2 (gamma*_1 = 0).** No level-1 certificate exists, for
either sign.

*Proof.* Suppose (1, eps, e, o, c, r) is a certificate, r > 1.

(1) First, c_0 = 0. The class 0 is never available (2 eps == +-2 is
1 or 2 mod 3, never 0) and the even edge fixes it (2 * 0 = 0), so
W_c(e', o', 0) = c_0 when o' = 0 and 0 when o' >= 1 (once e' is
exhausted, both recurrence terms vanish). If c_0 > 0 the certificate
inequality at a = 0 reads c_0 >= r c_0 (o = 0) or 0 >= r c_0
(o >= 1); either way r > 1 forces c_0 = 0. (This step is where a
first version of the argument broke: a word ENDING on the dead class
still collects its weight, so c_0 must be eliminated by the
inequality at a = 0 itself, not by pretending dead-class weight never
accrues.)

(2) With c_0 = 0, at k = 1 the three lifts of any available class are
ALL of Z/3 (Lemma 2c), so the adversary's min includes b' = 0, whose
value W_c(e', o' - 1, 0) is 0 (when o' - 1 >= 1) or c_0 = 0 (when
o' - 1 = 0). The odd term therefore contributes 0 everywhere and W_c
collapses to even-only chains: for o >= 1, induction gives
W_c(e, o, a) = W_c(0, o, 2^e a) = 0 for every a; for o = 0,
W_c(e, 0, a) = c_{2^e a}.

If o >= 1: the certificate inequality forces 0 >= r c_a at every a
with c_a > 0 -- so c == 0, contradicting Definition 4.

If o = 0: beta > 1 forces e >= 1. On the units {1, 2} of Z/3,
multiplication by 2^e either fixes both (2^e == 1 mod 3) or swaps
them (2^e == 2 mod 3). Fixed case: c_a >= r c_a forces c_1 = c_2 = 0.
Swapped case: c_2 >= r c_1 and c_1 >= r c_2 chain to c_1 >= r^2 c_1,
forcing c_1 = c_2 = 0 again. Either way no unit class carries
positive weight -- contradicting Definition 4. QED

Level-1 congruence data therefore certifies no polynomial growth at
all. The mechanism is visible in Lemma 2c: only at k = 1 does the
adversary control the mod-3 fate of the odd child; from k = 2 on, the
three lifts share their mod-3 residue and the adversary steers only
the finer 3-adic layer. Machine cross-check (`evidence/main.py`):
exhaustive search over c in [0, 3]^3 and e, o <= 6 attains max
min-ratio exactly r = 1.

## 6. Computed certificates (exact; machine-verified)

Certificates are found by Bellman iteration on the weight vector: seed
c = the unit-class indicator, iterate c <- W_c(e, o, .) restricted to
units and normalized by the gcd, 30 rounds, then set
r = min over {a : c_a > 0} of W_c(e, o, a)/c_a as an exact Fraction
and re-verify W_c(e, o, a) >= r c_a term by term. Search space
e <= 14, o <= 9, certified exponents truncated to denominator 10^4.
Results (both signs give identical certified r at every level -- the
L16 isomorphism observed end to end):

| k | certified gamma >= | witness (e, o) |
| --- | --- | --- |
| 1 | 0 (provably no certificate; Theorem 2) | -- |
| 2 | 283/1000 | (12, 3) |
| 3 | 3881/10000 | (14, 5) |
| 4 | 1093/2500 | (14, 5) |

The k = 2 row certifies, unconditionally: the backward tree of every
base b with 3 not dividing b contains at least C x^{0.283} integers up
to x, both signs. The caps bind at k = 3, 4, so the rows are lower
bounds on gamma*_k, not estimates of it; the shipped witnesses carry
c_a > 0 at every unit class (stronger than Definition 4 requires, and
asserted in the evidence so the hypothesis stays checked as the search
grows). Comparison point (cited, not re-derived here):
Krasikov--Lagarias 2003
([[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1|Theorem 6.1]])
certify x^0.84 at level 3^11 (k = 11; their Table 2 gives 0.81683 at
k = 9) with a richer window schema; that schema is formalized inside
this class as L58, where trivial windows reproduce exactly the
certificates above and genuine windows extend the ladder.
