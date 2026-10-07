---
name: theory/g0_cycles/L371_t_equals_f/_proof
title: Proof of L371 (T = F identity package)
desc: |
  The complete elementary proofs of L371: the exact identity, the
  two-word spectrum, the m >= 2 seal, the m-graded floor with unique
  minimizer, the strip classification with its all-K tail, the
  certificate lemma with corner/spine/q45 instantiation, the closed
  slice, and the floor-motion no-go.
tags: []
sources: []
created: 2026-07-23T17:54:42Z
updated: 2026-10-07T20:21:55Z
---

# Proof of L371 (T = F identity package)

***

Everything below is stated for the Syracuse map
Syr(x) = (3x+1)/2^{v2(3x+1)} on odd positive integers; the 3n-1 twin is the
same algebra with Delta' = 3^K - 2^A > 0 in place of Delta = 2^A - 3^K > 0,
and is treated alongside. The deepest external input is the L328 effective
irrationality measure for log2 3, used once, in the all-K tail of section 6;
every other argument is elementary and self-contained.

## 1. Setting

A **cell** is a pair (K, A), K >= 1, A > K. A **word** is
w = (a_1, ..., a_K), a_i >= 1, sum a_i = A, with partial sums c_0 = 0,
c_j = a_1 + ... + a_j, and **carry sum**

    S(w) = sum_{j=0}^{K-1} 3^{K-1-j} 2^{c_j}.

A Syr-cycle through odd x_1 with K odd points and A halvings realizes the
cell and satisfies x_1 Delta = S(w) for the word w read from x_1
(Boehm-Sontacchi; the cycle equation of
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]]). On the twin the
same identity holds with Delta'. The two constants of the claim:

    T := 1/(2^{delta} - 1),  delta := A - K log2 3;
    F := (3^K - 2^K)/Delta.

**Excess and deviation.** E(w) := S(w) - (3^K - 2^K) and d_j := c_j - j.
The d_j are nondecreasing (increments a_{j+1} - 1 >= 0) with d_0 = 0, and

    E(w) = sum_{j=1}^{K-1} beta_j (2^{d_j} - 1),
    beta_j := 3^{K-1-j} 2^j > 0,

since S at the all-ones prefix (d = 0) telescopes to
sum_j 3^{K-1-j} 2^j = 3^K - 2^K (geometric sum, ratio 2/3). Note beta_j is
strictly decreasing in j and sum_{j=p}^{K-1} beta_j = 2^p 3^{K-p} - 2^K for
any p, exactly.

**Blocks and min-rotation shape.** m(w) = number of cyclic maximal runs of
letters >= 2. For a cycle with x_min > 1, reading the word from the minimum
forces a_1 = 1 and a_K >= 2: (3x+1)/2 > x always while (3x+1)/4 < x for
x > 1, so remaining >= x_min forces a_1 = 1; and a_K = 1 would give
x_1 = (3x_K + 1)/2 > x_K >= x_1. In min-rotation shape the final block ends
at position K and does not wrap.

## 2. Theorem A (the identity, exact form and exact scope)

**Theorem A.** At every cell, either sign (Delta or Delta' positive):
(i) T = 3^K/Delta exactly; (ii) F = T(1 - (2/3)^K) exactly;
(iii) T - F = 2^K/Delta > 0 -- T and F are never equal;
(iv) 3^K = sum_{i >= 0} 3^{K-1-i} 2^i while
3^K - 2^K = sum_{i=0}^{K-1} 3^{K-1-i} 2^i, so the gap (iii) is exactly the
tail sum_{i >= K} 3^{K-1-i} 2^i of the geometric carry: T is the carry sum
of the infinite all-ones word, F of its K-step truncation.

*Proof.* (i) 2^{delta} = 2^A/3^K, so 1/(2^{delta} - 1) = 3^K/(2^A - 3^K).
(ii), (iii): divide. (iv): geometric series with ratio 2/3. QED

Structural reading: T is the unique solution of 2^A T = 3^K (T + 1) -- the
fixed point of the cell's affine cycle map with virtual carry S = 3^K, a
single +1 amplified by the full 3^K; F is the fixed point with the minimal
realizable carry S = 3^K - 2^K (the m <= 1 extremal word: K-1 ones then one
giant letter). On the twin, T' = 3^K/Delta' and F' = (3^K - 2^K)/Delta'
satisfy the same three identities with Delta'.

## 3. Theorem S (the two-word spectrum)

**Theorem S.** At every cell: the word sums S(w) <= 3^K are exactly
S0 = 3^K - 2^K (unique word 1^{K-1}(A-K+1)) and S1 = 3^K - 2^{K-1} (unique
word 1^{K-2} 2 (A-K), requiring K >= 2, A >= K + 1); S = 3^K is never
attained; and the next value above is 3^K + 2^{K-2} (K >= 3, A >= K + 2).
Equivalently: E(w) takes no value in (0, 2^{K-1}), none in
(2^{K-1}, 5*2^{K-2}), and never the value 2^K.

*Proof.* Let t = min{ j >= 1 : d_j >= 1 } (t = K if w is all ones before the
last letter, i.e. d_j = 0 for j <= K-1, giving E = 0, the unique S0 word).
For t <= K - 1, monotonicity of d gives d_j >= 1 for all j >= t, so

    E >= sum_{j=t}^{K-1} beta_j = 2^t 3^{K-t} - 2^K =: G(t),

with equality iff d_j = 1 exactly for j in [t, K-1] -- one word for each t,
namely 1^{t-1} 2 1^{K-1-t} (a_K = A - K), feasible iff A >= K + 1. G is
strictly decreasing in t, so the smallest positive E is G(K-1) = 2^{K-1}
(t = K - 1: word 1^{K-2} 2 (A-K), the S1 word, unique). Any E > 2^{K-1}
has either t <= K - 2, giving E >= G(K-2) = 5*2^{K-2}, or t = K - 1 with
d_{K-1} >= 2, giving E >= beta_{K-1}(2^2 - 1) = 3*2^{K-1} > 5*2^{K-2}; in
both cases E >= 5*2^{K-2}. Since 2^{K-1} < 2^K < 5*2^{K-2}, the value
E = 2^K is unattained: S = 3^K never occurs, and no cycle element ever
equals T. QED

(The three completions of the same fact: no S(w) is divisible by 3 -- each
term of S is 3^{K-1-j} 2^{c_j} and the j = K-1 term is a pure power of 2 --
so S = 3^K also dies mod 3; this is the Z_3 reading, alongside the
Archimedean gap and the 2-adic pin below.)

## 4. Theorem B (the m >= 2 seal)

**Theorem B.** Let a cycle with x_min > 1 realize the cell (either sign)
with min-rotation word w, m = m(w). If m >= 2 then

    S(w) >= 3^K + 2^{K-2},  hence  x_min >= T + 2^{K-2}/Delta > T,

and the bound is attained by the word 1^{K-3} 2 1 (A-K), any K >= 4,
A >= K + 2. If m <= 1, the sharp bound is Lemma F's S >= 3^K - 2^K,
attained at the extremal word -- i.e. at F < T.

*Proof.* Let p be the first position with a_p >= 2. Then d_j >= 1 for
j >= p, so E >= G(p) = 2^p 3^{K-p} - 2^K as in section 3. With m >= 2: the
final block ends at K and does not wrap (min-rotation shape), and a second
block must end at a position <= K - 2 (separated from the final block by at
least one letter 1); hence p <= K - 2, and G decreasing gives
E >= G(K-2) = (5/4) 2^K. So S = 3^K - 2^K + E >= 3^K + 2^{K-2}, and dividing
by Delta gives the x_min form. Tightness: the named word has
E = 3*2^{K-2} + 2^{K-1} = (5/4) 2^K exactly. QED

**Necessity of m >= 2 (the strip is genuinely inhabited).** The hypothesis
cannot be dropped, on either sign: the trivial cycle (x = 1, cell (1,2),
Delta = 1) sits at x = 1 = F exactly; the twin 5-cycle (5 -> 7 -> 5, cell
(2,3), Delta' = 1, word (1,2), m = 1) sits at x_min = 5 = F' exactly -- the
Lemma-F extremal word is *realized* by an integer cycle on the twin; and the
twin 17-cycle (cell (7,11), Delta' = 139, word (1,1,1,2,1,1,4), m = 2,
S = 2363) obeys the strict bound with headroom: x_min = 17 >
T' + 2^5/139 = 15.96. The exact scope of "T = F" is therefore: the two
constants bound the same integers from below iff the m <= 1 stratum is
empty -- and the m <= 1 stratum is exactly where the known cycles of the
sign-flipped family live.

## 5. Theorem C (the exact m-graded floor)

**Theorem C.** Fix a cell (K, A) and m >= 2. Min-rotation words with exactly
m cyclic blocks exist iff K >= 2m and A >= K + m, and then

    min { S(w) : min-rotation word, m(w) = m } = 3^K - 2^K + E*(m, K),
    E*(m, K) = 3^{2m} 2^{K-2m+2} - 5*2^{K+m} + 2^K,

with unique minimizer w* = 1^{K-2m+1} (2 1)^{m-1} (A-K-m+2). Equivalently,
any cycle at the cell with m >= 2 blocks has
x_min >= T + (3^{2m} 2^{K-2m+2} - 5*2^{K+m})/Delta, which is
T + 2^{K-2}/Delta at m = 2 (Theorem B) and grows by a factor ~9/4 per block.

*Proof.* Existence scope: m blocks need m letters >= 2
(A - K = sum(a_i - 1) >= m), and in min-rotation shape m runs plus m
separators fit inside K positions (a_1 = 1, final run ending at K), so
K >= 2m; the witness w* realizes both bounds.

Lower bound. Order the runs R_1 < ... < R_m (R_m ends at K). Between
consecutive runs lies at least one separator and each run occupies at least
one position, so the l-th run from the end (l = 1..m-1) ends at position
<= K - 2l. Each completed run contributes >= +1 to the nondecreasing
deviation d, so for every l and every j >= K - 2l: d_j >= m - l. Hence
d_j >= d*_j := max(0, m - ceil((K-j)/2)) pointwise, and since every
beta_j > 0 and 2^x is increasing,

    E(w) >= sum_j beta_j (2^{d*_j} - 1) = E*(m, K),

with equality iff d = d* on j <= K - 1, which determines c_0..c_{K-1} and
hence the word uniquely (a_K = A - c_{K-1}): the witness w*. Closed form:
d* = r exactly on the pair {K - 2(m-r), K - 2(m-r) + 1} for r = 1..m-1,
each pair contributing (2^r - 1)(beta_{K-2(m-r)} + beta_{K-2(m-r)+1}) =
(2^r - 1) * 5 * 3^{2(m-r)-2} 2^{K-2(m-r)}; summing the two geometric
series over r gives E* = 2^K [ 9 (9/4)^{m-1} - 10 * 2^{m-1} + 1 ]
= 3^{2m} 2^{K-2m+2} - 5*2^{K+m} + 2^K. QED

**2-adic transfer.** For any cycle minimum with min-rotation word w,
v2(x_min + 1) = s_1(w), the length of w's initial all-ones run (realizer
bridge: x == 2^{s_1} - 1 mod 2^{s_1+1}). An m-block word's first run of
letters >= 2 ends by K - 2(m-1), so v2(x_min + 1) = s_1 <= K - 2m + 2, and
conversely a minimum with zero-run depth r has m <= (K - r + 2)/2: the
Archimedean m-grading of the floor and the 2-adic depth ceiling at the pin
-1 are the same grading -- each extra descent block costs exactly two
letters of maximal 2-adic depth.

**Rung-existence bound (free).** Any m-block cycle at (K, A) needs
m <= min(A - K, floor(K/2)).

## 6. The strip classification (closure route 1: size/congruence)

**Reduction R1 (spectrum).** A cycle element x in [F, T] forces
|Delta| x = S(w) in {S0, S1}: x <= T means S <= 3^K, and Theorem S leaves
only the two values (x = T itself is unattainable).

**Criterion (census form).** If Delta > 2^K then [F, T] contains at most
one integer, namely floor(3^K/Delta), and contains one iff
3^K mod Delta <= 2^K (the strip has width 2^K/Delta < 1). Deciding this at
the corner is hopeless -- Delta has ~10^{20} digits -- which is exactly why
the seal (route 2) and the certificates (route 3) matter; at small cells it
is a two-line check.

**Reduction R2 (forward A-reduction).** For the forward sign, only
A = A_min(K) := bitlen(3^K) can carry a strip candidate: for larger A,
Delta = 2^A - 3^K > 3^K > S1, S0, so Delta divides neither candidate with a
positive quotient... i.e. no positive integer x.

**Reduction R3 (twin A-reduction).** For the twin, only A = K (candidate
x = 1 at every K, realized: the twin 1-cycle and its K-fold repetitions),
A = K - 1 (degenerate: S1 = Delta' identically, so x = 1 is a formal
candidate at every K but its forced word must have letter sum K, not K - 1
-- never realized), and A = A_min - 1 (size-filtered divisibility) can carry
a candidate.

**Reduction R4 (orbit gate).** Each surviving candidate x is settled by
simulating its forced orbit: x is a cycle element iff its Syr- (resp.
twin-) orbit returns to x through the cell's (K, A) profile.

**Result (sweep, K <= 10^5, both signs).** The strip [F, T] contains a
cycle element exactly at: forward (1,2) x = 1 = F (trivial cycle, E = 0
word) and (2,4) x = 1 (doubled trivial, E = 2^{K-1} word); twin (1,1)
x = 1 = F', (K,K) x = 1 for all K (repetition family), and (2,3) x = 5 = F'
(the 5-cycle realizing the extremal word) and x = 7 (realizing the S1
word). The A-reductions were validated exhaustively for K <= 60 over all A.

**All-K tail (the single consumption).** Beyond any sweep bound: a forward
candidate at A_min forces Delta < 2^{A-K+1}, i.e.
||K log2 3|| < ~2^{2-K} (and the twin cases force the same up to one unit
of A). Against L328's effective measure |log2 3 - p/q| > 1/(360 q^{14.3})
for all p and all q >= 1, this integerizes to

    2^{10(K-2)} <= 360^{10} K^{133},

whose failure set is exactly 1 <= K <= 98: crossover K* = 99. The K <= 10^5
sweep covers the finite set with three orders of margin, so the
classification is complete for all K. (Redundant closures of the same tail
exist via Ellison's 1970/71 lower bound and via a best-approximation
argument through the CF denominator q_54; the L328 route is the one this
claim consumes.)

## 7. The certificate lemma and the corner ledger kill (closure route 3)

**Lemma C1.** Let p be a prime with p | Delta = 2^A - 3^K. If an integer S
has S mod p != 0, then Delta does not divide S, so no integer x satisfies
x Delta = S. For the strip candidates S = 3^K - 2^{K-g} (g = 0, 1),
reducing 3^K == 2^A (mod p) gives: p | S iff 2^{A-K+g} == 1 (mod p) iff
ord_p(2) | A - K + g.

*Proof.* p | Delta | S would force p | S; and
3^K - 2^{K-g} == 2^{K-g}(2^{A-K+g} - 1) (mod p) with p odd (Delta is odd).
QED

Two remarks. (i) One prime certifies the whole spine tower: Delta | Delta_j
:= 2^{jA} - 3^{jK} (factor Delta_j = Delta * Phi_j,
Phi_j = sum_{i<j} 2^{A(j-1-i)} 3^{Ki}), so p | Delta_j for every j >= 1.
(ii) The lemma turns each kill into an artifact verifiable in microseconds:
three modular exponentiations against printed residues -- no size
reasoning, no enumeration, no high precision.

**The corner instantiation.** At the corner cell
(K, A) = (205632218873398596256, 325919355854421968365) -- the 43rd
CF convergent of log2 3:

- p = 17218217 is prime; 2^A == 3^K == 5853653 (mod p), i.e. p | Delta;
  ord_p(2) = 40609, itself prime. It is the only prime below 2 * 10^7
  dividing the corner Delta.
- Strip kill: S0 mod p = 10992628 != 0 and S1 mod p = 17032249 != 0. With
  R1 this is a complete, size-free proof that no cycle element of the
  corner cell lies in [F, T]. Order form: 40609 divides neither
  A - K (residue 21174) nor A - K + 1 (21175).
- Closed slice: the slice argument (section 8) reduces (T, T + H*],
  H* = T((2/3)^{b1} - 2(2/3)^K) with b1 = 74, to the single endpoint
  candidate with forced word (1^{73}, 2, 1^{K-75}, A-K) and forced
  numerator S_end = 3^K - 2^{K+1} + 3^{K-74} 2^{74}; and
  S_end mod p = 13945886 != 0. Hence (T, T + H*] is cycle-free at the
  corner: no cycle element in [F, T + 2^{29.96}].
- Spine propagation: p | Delta_j automatically; at (jK, jA) for j = 2..8
  (with per-j window parameters b1_j = 73, 72, 72, 71, 71, 71, 71) all
  candidate residues are nonzero. Any further j is three modexps away.
- The q45 cell (K45, A45) = (31150961018190238869556,
  49373105075258054570781) -- the 45th convergent, ladder
  q45 = 149 q43 + 4 q42 with partial quotients a44 = 37, a45 = 4 -- has
  determinant prime 9343 (the only one below 2 * 10^7), killing all three
  candidates: residues 4702, 3547, 7704 (b1 = 82).

## 8. The closed slice (T, T + H*]

Let b1 := floor(log2(2T + 1)), i.e. 2^{b1} <= 2T + 1 < 2^{b1+1} (an exact
rational comparison; b1 = 74 at the corner, 73..71 along the spine to
j = 8, 82 at q45), assume K >= b1 + 2, and set
H* := T((2/3)^{b1} - 2(2/3)^K) > 0. The bookkeeping identity -- an
algebraic consequence of T = 3^K/Delta, exact for any b1 -- makes the
window's E-image exact:

    2^K + Delta H* = 3^{K-b1} 2^{b1} - 2^K = G(b1).

**Lemma (slice reduction).** Any cycle element x in (T, T + H*] is the
endpoint x = T + H* itself, with forced word 1^{b1-1} 2 1^{K-1-b1} (A-K)
and forced numerator S_end = 3^K - 2^{K+1} + 3^{K-b1} 2^{b1}.

*Proof.* Write E := Delta x - (3^K - 2^K); then x in (T, T + H*] puts E in
(2^K, G(b1)]. Two constraints meet on t := v2(E). (a) The 2-adic bridge:
E = 2^A x + 2^K - 3^K(x + 1), and since x is odd with
v2(x + 1) <= b1 < K < A (because x + 1 <= 2T + 1 < 2^{b1+1}), the three
terms have 2-valuations A, K, and v2(x + 1) < K, so t = v2(x + 1) <= b1.
(b) The word geometry of section 3: if E is a word value, its first
deviation index is t (the j = t term of E's expansion carries valuation
exactly t, later terms more), and E >= G(t); with E <= G(b1) and G
strictly decreasing this forces t >= b1. So t = b1 and
G(b1) <= E <= G(b1): E = G(b1) exactly, which by the equality analysis of
section 3 (d_j = 1 exactly on [b1, K-1]) forces the word and the numerator
S_end = (3^K - 2^K) + G(b1). QED

The open slice (T, T + H*) is therefore cycle-free outright -- constraints
(a) and (b) are contradictory there (t > b1 and t <= b1) -- and the
endpoint dies by its residue at the cell's determinant prime (section 7).
Together with the strip kill: no cycle element in [F, T + H*] at the
corner, the spine cells j <= 8, and the q45 cell. The evidence certifies
every b1 by exact rational log enclosures and cross-checks the lemma by
direct enumeration at small cells, so no clause of this section rests on
floating-point evaluation.

## 9. Theorem D (floor motion never closes a cell)

**Theorem D.** At any cell with Lambda := delta ln 2 > 0, and any
width-lemma ceiling of the L183-lineage shape X* = C/(Lambda - ws) with
C >= 1, 0 <= ws < Lambda:

    T = 1/(e^{Lambda} - 1) < 1/Lambda <= 1/(Lambda - ws) <= X*.

*Proof.* e^y - 1 > y for y > 0. QED

Fused windows are therefore nonempty in the reals at every cell and every
rung: Lemma-F-shape floors can never meet Theorem-21'-shape ceilings (the
residual ratio X*/T exceeds C). Floor-side purchases -- including the
entire m-grading of Theorem C -- cannot close any cell; closure must come
from the ceiling side or from non-width instruments. T is
floor-motion-invariant: by Theorem A(iv) it is already the tail-completed
floor.

## 10. What the proof consumes

Sections 1-5, 7, 8, 9 and the R1-R4 reductions with the K <= 10^5 sweep are
elementary, self-contained, and machine-checked in exact arithmetic
(`evidence/main.py`); they consume no other claim beyond L2's cycle
equation (section 1). The all-K tail of
section 6 consumes the L328 irrationality measure (out-of-area; the
crossover arithmetic is re-verified exactly in the evidence). The realized
cycles quoted in section 4 are re-simulated, not imported. Nothing here
consumes any window statement, any block-count closure, or any recorded
composition; in particular the corner bound x_min > T + 2^56, obtainable by
composing the strip machinery with a recorded-only slice exclusion, is not
part of this claim.
