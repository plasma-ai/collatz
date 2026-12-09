---
name: theory/models_computation/L347_automatic_certificate_kills/_proof
desc: |
  Proof of L347: the P1 certificate class and its forced obligations
  (soundness, transpose-avoidance, monotonicity, encoding necessity),
  the threshold-free obligation family and its exact block form, the
  threshold-pumping theorem, the uniform 3-state and 4-state kills at
  every threshold, and the side-condition collapse lemma with its
  divisibility-event bijection.
tags: []
sources: []
created: 2026-07-23T21:23:11Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/L347_automatic_certificate_kills/_proof

[[theory/models_computation/L347_automatic_certificate_kills/_index|..]]

***

Throughout, T is the shortcut map on Z_{>=1}: T(n) = n/2 for even n,
(3n + 1)/2 for odd n; where integer inputs of arbitrary sign are
needed (Lemma C only) T extends to Z by the same formulas. Pairs
(x, y) of nonnegative integers are encoded as synchronized LSB-first
base-2 words over the four-letter alphabet {0, 1, 2, 3}: the letter at
position b is xbit_b + 2 ybit_b, and the shorter tape is padded with
zero bits, so a pair word may be extended by any number of trailing
(0,0) letters (letter 0) without changing the pair it denotes. EQ
denotes the set of diagonal pairs (v, v); its words use only the
diagonal letters 0 = (0,0) and 3 = (1,1).

## 0. The P1 certificate class and its forced obligations

**Definition (P1 certificate).** A P1 certificate at threshold
N0 >= 1 is a padding-stable synchronized 2-tape DFA U — acceptance
invariant under trailing letter-0 padding, so acceptance is a function
of the value pair — satisfying

- (a) descent-seed: D_{>=N0} subseteq U, where
  D_{>=N0} = {(T(n), n) : n >= N0};
- (b) inductivity: U o D_{>=N0} subseteq U, where (x, z) in R o S iff
  there is y with (x, y) in R and (y, z) in S;
- (c) irreflexivity: U cap EQ = empty.

We write U both for the automaton and for the set of value pairs it
accepts. Machine size is counted in COMPLETE-DFA states over the
four-letter alphabet: every state has all four outgoing transitions,
and a dead (sink) state counts. "U has at most N states" always means
"the complete DFA has at most N states".

**Lemma 0.1 (soundness).** If U is a P1 certificate at threshold N0
and every n < N0 reaches the cycle {1, 2} under T (a finite check),
then T has no cycle other than {1, 2}.

*Proof.* Write D = D_{>=N0} and, for k >= 1,
D^k = {(T^k(z), z) : T^l(z) >= N0 for all l in [0, k)}; composition
unrolls to exactly this chain condition. By induction
D^k subseteq U for all k >= 1: the base is (a); for the step,
(x, z) in D^{k+1} means x = T^k(y), y = T(z) with z >= N0 and the
chain of y above N0, so (x, y) in D^k subseteq U and (y, z) in D,
hence (x, z) in U o D subseteq U by (b). Now let C be a cycle of T of
period p >= 1 with C != {1, 2}. If some n0 in C had n0 < N0, its
orbit — which is C forever — would reach the closed cycle {1, 2},
forcing C = {1, 2}. So every element of C is >= N0, and for n in C,
(n, n) in D^p subseteq U, contradicting (c). QED

**Lemma 0.2 (transpose-avoidance).** If U satisfies (a), (b), (c),
then for every z and k >= 1 with T^l(z) >= N0 for all l in [0, k):
(z, T^k(z)) notin U.

*Proof.* Suppose (z, T^k(z)) in U. Set z' = T^{k-1}(z) >= N0; then
T(z') = T^k(z), so (z, z') in U o D subseteq U. Descending induction
gives (z, T^0(z)) = (z, z) in U, contradicting (c). QED

**Corollary 0.3 (forced obligations).** Let U satisfy (a), (b), (c)
at threshold N0. For every z and i < j with T^l(z) >= N0 for all
l in [i, j) (the ancestor level i included; the descendant level j
not required to clear the threshold):

- POS: (T^j(z), T^i(z)) in U — it lies in D^{j-i} applied at T^i(z);
- NEG: (T^i(z), T^j(z)) notin U — Lemma 0.2 at T^i(z).

Moreover every diagonal pair is rejected, by (c). QED

**Lemma 0.4 (threshold monotonicity).** A P1 certificate at threshold
N0 is a P1 certificate at every threshold N0' >= N0.

*Proof.* D_{>=N0'} subseteq D_{>=N0}, so (a) holds; (b) holds because
U o D_{>=N0'} subseteq U o D_{>=N0} subseteq U; (c) does not mention
the threshold. QED

Consequently kills propagate downward through thresholds from any
cofinal family: if no certificate with at most N states exists at any
threshold 2^m with m >= m1, then none exists at ANY threshold N0 —
a certificate at N0 would, by Lemma 0.4, be one at the least
2^m >= max(N0, 2^{m1}).

**Lemma 0.5 (encoding necessity).** Fix a threshold 2^m and a finite
obligation set O of POS/NEG words forced by Corollary 0.3. Consider
the constraint system S on complete N-state DFAs over {0,1,2,3} with
start state q0:

- padding-stability: acc(q) = acc(delta(q, 0)) for every reachable
  state q;
- diagonal-death: every state reachable from q0 by letters in {0, 3}
  is rejecting;
- obligations: for each POS word w in O the run from q0 ends
  accepting, for each NEG word rejecting.

If some P1 certificate at threshold 2^m has at most N complete-DFA
states, then S is satisfiable. Hence unsatisfiability of S is a
theorem: no P1 certificate with at most N states exists at threshold
2^m.

*Proof.* Let U be such a certificate with complete DFA M of at most N
states. Restrict M to its reachable part and add fresh dead states —
non-accepting, all transitions to themselves — to reach exactly N
states; acceptance of every word is unchanged, so the resulting
machine M' still recognizes U. Padding-stability of the LANGUAGE
forces acc(q) = acc(delta(q, 0)) at every reachable q (take any word
u reaching q: u and u0 denote the same pair); dead states satisfy the
same equation trivially. A state reachable from q0 by diagonal
letters and accepting would extend to an accepted all-diagonal word
(pad with letter 0 to any length — padding-stability keeps
acceptance), i.e. a pair (v, v) in U, contradicting (c); dead states
reject by construction. The obligation verdicts hold by Corollary
0.3. So M' satisfies S. QED

Every constraint of S is thus necessary for the class; checking only
a SUBSET of the forced obligations (or requiring padding-stability
and diagonal-death only on reachable states, as the exhaustive
enumeration below does) weakens S and can only create more models —
unsatisfiability of the weakened system is still a kill of the whole
class.

## 1. The obligation family and its exact block form

Fix the odd offsets Delta = {1, 3, ..., 79} and depth 25. At
threshold N0 = 2^m consider the starts z = 2^m + delta for delta in
Delta.

**Lemma 1.1 (top-bottom splitting).** For l <= m - 1,

T^l(2^m + delta) = 3^{a_l} 2^{m-l} + T^l(delta),

where a_l is the number of odd steps among the first l steps of
delta's orbit; along the way the parities of T^l(2^m + delta) and
T^l(delta) agree.

*Proof.* Induction on l. l = 0 is trivial. If T^l(delta) is even, the
whole value is even (3^{a_l} 2^{m-l} is even since l < m) and both
sides halve, leaving a_{l+1} = a_l. If T^l(delta) is odd, then
T^{l+1}(2^m + delta) = (3(3^{a_l} 2^{m-l} + T^l(delta)) + 1)/2 =
3^{a_l + 1} 2^{m-(l+1)} + (3 T^l(delta) + 1)/2 =
3^{a_{l+1}} 2^{m-(l+1)} + T^{l+1}(delta). QED

**Lemma 1.2 (chain validity stabilizes).** T^l(2^m + delta) >= 2^m
iff 3^{a_l} 2^{m-l} + T^l(delta) >= 2^m. If 3^{a_l} >= 2^l this holds
for every m >= l + 1; if 3^{a_l} < 2^l it fails for all m past an
exactly computable bound mstab(delta, l) (the least m with
2^{m-l}(2^l - 3^{a_l}) > T^l(delta)). Hence the valid index set

F = {(delta, i, j) : i < j, 3^{a_l} >= 2^l for all l in [i, j)}

is m-independent for all m >= m_stab, the maximum of the finitely
many bounds; for this family m_stab = 25. F is the excursion
structure of the small offsets' orbits: chains live exactly while the
orbit of delta, rescaled to the 2^m line, stays on or above it. Here
|F| = 2587 chain pairs, giving 5174 obligations (POS plus NEG; the
NEG word is the letter-wise transpose l -> ((l and 1) shifted left by
1) + (l shifted right by 1), i.e. the pair word with tapes swapped).

**Lemma 1.3 (block form).** For (delta, i, j) in F let
x = T^j(2^m + delta) and y = T^i(2^m + delta), and let
L = max(bitlen(T^j(delta)), bitlen(T^i(delta))), c = j + L,
t(m) = m - c. Whenever t(m) >= 1, the LSB-first pair word of (x, y)
is exactly

u . 0^{t(m)} . v

where u is the pair word of (T^j(delta), T^i(delta)) up to length L
and v is the pair word of (3^{a_j}, 3^{a_i} 2^{j-i}) read from
position m - j on — u and v both m-independent.

*Proof.* By Lemma 1.1, the x-tape carries the bits of T^j(delta) on
[0, bitlen(T^j(delta))), zeros on [bitlen(T^j(delta)), m - j), and
the bits of 3^{a_j} from position m - j (exactly: since
T^j(delta) < 2^L <= 2^{m-j}, the two summands do not interact);
likewise the y-tape with i, whose top block 3^{a_i} starts at
position m - i = (m - j) + (j - i), i.e. reads as 3^{a_i} 2^{j-i}
from position m - j. Both tapes are zero on [L, m - j), an interval
of length t(m) >= 1, and the blocks below L and above m - j are
composed of m-independent values. QED

The family constant is cmax = max over F of (j + L) = 35, so with
m1(N) = max(m_stab, N + cmax) = N + 35 every family word at every
m >= m1 has zero-run length t(m) = m - c >= m - cmax >= N. For N = 3:
m1 = 38; for N = 4: m1 = 39; at m = m1 the tightest words have
t = N exactly.

The +1 of the map is consumed entirely in u (the exact carries of the
low-block orbit pairs) and in v (the 3^a top patterns); the threshold
enters only through the length of the zero run. This is what the
pumping theorem exploits.

## 2. Theorem P (threshold pumping)

**Theorem P.** Fix N >= 1 and a finite obligation family F' whose
words at threshold 2^m all have the block form
u_r 0^{t_r(m)} v_r of Lemma 1.3 with (u_r, v_r) m-independent,
required verdicts m-independent, and t_r(m) = m - c_r >= N for all
m >= m1. Let Lambda = lcm(1, ..., N). If the constraint system S_m of
Lemma 0.5 (base constraints plus the F'-obligations at threshold 2^m)
is unsatisfiable for complete N-state DFAs at every
m in [m1, m1 + Lambda), then S_m is unsatisfiable at every m >= m1.
Consequently — by Lemma 0.4 and Lemma 0.5 — there is NO P1
certificate with at most N states at ANY threshold.

*Proof.* Suppose M is an N-state machine satisfying S_m for some
m >= m1 + Lambda; we show M satisfies S_{m - Lambda}. Fix an
obligation r and let q_r = delta_M(q0, u_r). The 0-run walk
s_t = delta_M(q_r, 0^t) moves on N states, so among s_0, ..., s_N two
coincide: there are rho_r and pi_r with rho_r + pi_r <= N and
s_{rho_r} = s_{rho_r + pi_r}; hence the walk is eventually periodic
with preperiod rho_r <= N - 1 and period pi_r <= N, and pi_r divides
Lambda. For any t, t' >= N - 1 >= rho_r with t congruent to t'
mod pi_r, s_t = s_{t'}. Take t = t_r(m) - Lambda = t_r(m - Lambda)
and t' = t_r(m): both are >= N - 1 (since m - Lambda >= m1) and they
differ by Lambda, a multiple of pi_r; so s_t = s_{t'}, the runs of M
on u_r 0^{t_r(m - Lambda)} v_r and u_r 0^{t_r(m)} v_r end in the same
state, and M gives the same verdict on obligation r at both
thresholds. The required verdict is the same (F' and its signs are
m-independent), and the base constraints do not mention m. Hence M
satisfies S_{m - Lambda}. Iterating descends from any m >= m1 to some
m* in [m1, m1 + Lambda) with S_{m*} satisfiable — contradicting the
window. For the consequence: a certificate with at most N states at
any threshold N0 is, by Lemma 0.4, a certificate at the least
2^m >= max(N0, 2^{m1}), and Lemma 0.5 turns it into a model of S_m —
contradiction. QED

**Remark 2.1 (the residue subtlety is real).** The theorem requires
the FULL family over a FULL window of Lambda consecutive exponents.
A minimal unsatisfiable core extracted at one exponent kills, by the
pumping argument run upward, only its own residue class mod its
machines' cycle structure — and genuinely fails elsewhere: the
nine-obligation core that kills N = 3 at m = 64 verbatim at every
even sampled exponent up to 200 is SATISFIABLE at m = 33, and hence
at every m congruent to 3 mod 6, with exactly 40 surviving machines.
Partial windows prove nothing; the window discipline of Theorem P is
not an artifact of the proof but forced by the mathematics.

**Remark 2.2 (precision).** Window unsatisfiability at
[m1, m1 + Lambda) gives unsatisfiability at every EXPONENT m >= m1;
the all-threshold statement (every N0 >= 1, not merely thresholds
2^{m} with m >= m1) is then delivered by Lemma 0.4 as in the theorem.
The two quantifiers are distinct and both load-bearing.

## 3. Theorems K3 and K4 (uniform kills)

**Theorem K3.** No P1 certificate with at most 3 complete-DFA states
exists at any threshold N0 >= 1.

*Warrant.* The system S_m over the full family F of section 1 is
unsatisfiable for complete 3-state DFAs at every
m in [38, 44) = [m1(3), m1(3) + lcm(1..3)) — six exponents. By
Theorem P (with Lemma 1.3 supplying the block form and cmax = 35
supplying t >= 3 on the window) this extends to every m >= 38, and by
Lemmas 0.4 and 0.5 to every threshold. The window unsatisfiability
itself is established SOLVER-FREE by exhaustive enumeration: all
3^12 transition tables times 2^3 acceptance sets — 4,251,528 complete
3-state machines, start state fixed, no symmetry reduction — against
the family obligations plus padding-stability and diagonal-death on
reachable states (the weakened, still-necessary system of Lemma 0.5):
zero survivors at each of the six exponents. The kill is robust to
excluding the letter 0 = (0,0) from the diagonal-death closure
(closing only along letter 3): still zero survivors — the full-EQ
irreflexivity convention is not what does the killing. The
enumeration instrument is falsifiable: fed only the nine-obligation
core of Remark 2.1 at m = 33 it finds exactly 40 surviving machines.

**Theorem K4.** No P1 certificate with at most 4 complete-DFA states
exists at any threshold N0 >= 1.

*Warrant.* The system S_m over F is unsatisfiable for complete 4-state DFAs at
every m in [39, 51) = [m1(4), m1(4) + lcm(1..4)) — twelve exponents —
established by SAT solving (two independent solver families in the record of
this claim's construction; the surviving run artifacts are pinned under
evidence/assets/). Theorem P, Lemma 0.4 and Lemma 0.5 extend the twelve verdicts
to every threshold exactly as in K3. No solver-free re-verification of the
twelve window points is part of this page's machine evidence; the evidence page
states exactly what is re-run and what is pinned, and the re-establishment want
lives at the
[[research/models_computation/automatic_certificate_kills_l347/doors/n4_window_reverification/_index|n4_window_reverification]]
door.

These are all-threshold statements obtained from finite compute: no choice of
threshold, however large, admits a P1 certificate with at most 4 states. The
frontier N = 5 (window [40, 100), sixty residues) is open and compute-bound —
see the
[[research/models_computation/automatic_certificate_kills_l347/doors/n5_window/_index|n5_window]]
door.

## 4. Lemma C (side-condition collapse)

Setting. For a parity word w of length k with a odd letters, the
register c_w is defined by the recursion: reading w left to right
from c = 0, an even letter keeps c, an odd letter at position i maps
c to 3c + 2^i. Then 0 <= c_w < 3^a 2^k, and there is a unique residue
s_w mod 2^k such that every integer n congruent to s_w mod 2^k runs
the parity word w for its first k steps and satisfies the register
identity 2^k T^k(n) = 3^a n + c_w. (Induction on k: the parity of
T^l(n) depends only on n mod 2^{l+1}; the identity composes one step
at a time, an even step doubling the modulus and an odd step
contributing its 2^i carry.) In particular 3^a s_w + c_w is congruent
to 0 mod 2^k. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

Fix words (w, k, a) and (w', k', a') — k' = 0 with a' = 0,
c_{w'} = 0 is the degenerate diagonal case — and integer margins
dalpha, dbeta. Put K = k + k', A = a + a', and consider the margin
equation in the unknown Y:

(star) Y (2^K - 3^A) = 3^{a'} c_w + 2^k (3^{a'} dalpha + c_{w'} - 2^{k'} dbeta).

This is the exact compatibility condition for a shared-suffix fooling
configuration: an ACC-side chain running w from ancestor Y to
descendant X = T^k(Y), a REJ-side chain running w' from
Z = X + dalpha to W = T^{k'}(Z) = Y + dbeta (substitute the two
register identities into each other and collect Y). Its side
conditions — the two class congruences and the exact return — do not
need to be imposed:

**Lemma C.** Every INTEGER solution Y of (star) automatically
satisfies

- (i) Y congruent to s_w mod 2^k — so w is the parity word of Y's
  first k steps and X := T^k(Y) = (3^a Y + c_w)/2^k exactly; and
- (ii) with Z := X + dalpha: Z congruent to s_{w'} mod 2^{k'}, and
  T^{k'}(Z) = Y + dbeta exactly.

*Proof.* (i) Reduce (star) mod 2^k: the left side is
-3^A Y mod 2^k and the right side is 3^{a'} c_w mod 2^k, so
Y is congruent to -3^{-a} c_w mod 2^k (3 is invertible mod 2^k). The
register identity forces 3^a s_w + c_w congruent to 0 mod 2^k, i.e.
s_w congruent to -3^{-a} c_w; hence Y congruent to s_w mod 2^k. The
first k parities of an integer's orbit depend only on its class
mod 2^k, so w is Y's parity word and the register identity gives the
formula for X. (ii) Set W' := Y + dbeta. Then

2^{k'} W' - 3^{a'} Z - c_{w'} =
[Y (2^K - 3^A) - 3^{a'} c_w - 2^k (3^{a'} dalpha + c_{w'} - 2^{k'} dbeta)] / 2^k
= 0

by (star). So 3^{a'} Z + c_{w'} = 2^{k'} W', giving Z congruent to
-3^{-a'} c_{w'} congruent to s_{w'} mod 2^{k'}; w' is Z's parity word
and T^{k'}(Z) = W' = Y + dbeta. The case k' = 0 is the degenerate
diagonal reading W = Z. QED

The proof nowhere uses Y > 0: the collapse holds for every integer
solution, with T extended to Z by its defining formulas.

**Corollary C.1 (divisibility-event bijection, no depth bound).**
2^K = 3^A only at K = A = 0, which is excluded (k >= 1), so (star) is
linear in Y with nonzero coefficient: per parameter tuple
(w, w', dalpha, dbeta) there is AT MOST ONE solution, and exactly one
for each divisibility event q | RHS(star), where q = |2^K - 3^A| —
namely Y = RHS/(2^K - 3^A). The shared-suffix fooling population per
scale pair ((k, a), (k', a')) is therefore in bijection with
divisibility events, enumerable by divisibility alone, with NO bound
on the ancestor depth. What remains per solution is a finite list of
domain checks that travel with the lemma: thresholds (ancestor and
intermediates >= N0 on both chains), positivity of the four values,
(dalpha, dbeta) != (0, 0), and non-straddling (the high parts above
the split position genuinely shared). QED

**Corollary C.2 (exact scale pruning).** Every solution obeys
N0 <= Y <= (3^{a'} cmax_w + 2^k (3^{a'} (2^p - 1) + cmax_{w'} +
2^{k'} (2^p - 1))) / q for margins bounded by the split 2^p, with the
sharp register maxima cmax(k, a) = 2^{k-a} (3^a - 2^a) (all odd
steps last). Scale pairs whose bound falls below N0 contribute
nothing — an exact integer criterion, making "the fooling web at
(p, N0) is empty at all scales k, k' <= kmax" a finite theorem. QED

The corollary replaces the heuristic class-congruence cut used in this claim's
construction record by the correct density: the side conditions are free (Lemma
C), and the population is governed by 1/q — at generic scales these coincide, at
near-convergent scales (K, A) close to the continued-fraction line of log2(3)
the 1/q density is polynomially larger. Downstream uses of the enumeration — the
high-threshold census and the deterministic-emptiness program — live at the
[[research/models_computation/automatic_certificate_kills_l347/doors/register_avoidance/_index|register_avoidance]]
door, not in this claim.

## 5. What the three components jointly say

Theorem P converts the infinite threshold ladder into finite windows
per machine size; Theorems K3/K4 execute the windows at N = 3
(solver-free) and N = 4 (SAT, artifacts pinned) and close every threshold
below five states; Lemma C closes the side conditions of the fooling
calculus so that the certificate's OTHER enemy population — the
shared-suffix Nerode obstructions — is exactly enumerable with no
depth bound. The two quantifier upgrades ("at every threshold" from
finite windows; "no depth bound" from divisibility events) are the
content; every constant in them (m1 = N + 35, Lambda = lcm(1..N),
windows [38, 44) and [39, 51), q = |2^K - 3^A|) is re-derived above.
