---
name: theory/g2_divergence/cyc/L239_corner_reduction_theorem/_proof
title: Proof of L239 (corner reduction theorem)
desc: |
  Complete self-contained proof of Theorem E*: the 2-adic word engine
  (parity-word isometry, branch fixed points, halo law, rigidity)
  proved from scratch, the elementary Cor-5 ceiling derived via the
  climb product identity, the four equivalent word-realization forms
  with the p' + 7 rigidity threshold, the near-return classification
  (t >= 7 forces j = 0), the transcendence-free provenance fence, and
  the twin-gate record on the 3n-1 side.
tags: []
sources: []
created: 2026-07-23T23:20:00Z
updated: 2026-12-09T08:21:53Z
---

# Proof of L239 (corner reduction theorem)

***

## 1. Setting and corner data

Map convention: shortcut map C(n) = (3n+1)/2 for odd n, n/2 for even
n, extended 2-adically to Z_2 (parity decides the branch; both
branches are continuous, so C: Z_2 -> Z_2). The **word** of x in Z_2
is its parity itinerary W(x) = (x mod 2, C(x) mod 2, C^2(x) mod 2,
...), an infinite binary word. For two words u, w, ell(u, w) denotes
the agreement length (the number of leading letters on which they
agree; infinite iff u = w). v2 is the 2-adic valuation.

For a finite word V = v_0 v_1 ... v_{A-1} of length A >= 1 with k
ones, define

c(V) = Sum_{i < A} v_i 3^{sigma_i} 2^i, where sigma_i = #{j > i : v_j = 1},

Delta(V) = 2^A - 3^k (odd), and x_+(V) = c(V)/Delta(V) in Q; when
Delta(V) != 0 this is also a 2-adic integer (odd denominator). V^inf
is the infinite periodic word V V V ....

Constants of record at the corner cell (all certified by
`evidence/main.py`; delta = log2 3 with convergents p_n/q_n as in
[[theory/g2_divergence/cyc/L235_theorem_ba_repaired_pin/_proof|L235's _proof.md]]
section 3, whose continued-fraction layer -- the certified ladder,
Lemma CF1's side alternation, and the consecutive-convergent identity
-- is consumed here):

- q' = q_43 = 205632218873398596256 (odd steps),
- p' = p_43 = 325919355854421968365 (total steps),
- Lambda = Lambda(q') := p' ln 2 - q' ln 3 =
  8.90075522456563914709...e-23, certified enclosure with
  2^-73.2505 <= Lambda < 2^-73.2504 (both power-of-two figures are
  certified brackets; every decimal display of Lambda on this page is
  a rounded display, never exact),
- Delta := Delta at the cell = 2^{p'} - 3^{q'} > 0. The sign is the
  certified fact p' - q' delta > 0 (equivalently Lambda > 0); it also
  follows from side alternation (index 43 is odd, the upper side).
  The sign anchor is a computed fact, not an assumption.
- x_c := 92/Lambda, floor(x_c) = 1033620155580557955671778 ~
  1.0336e24, with certified bracket 2^79.773 <= x_c < 2^79.774.

gcd(p', q') = 1: the consecutive-convergent identity
p_43 q_42 - p_42 q_43 = +-1 exhibits an integer combination equal to
+-1 (re-verified exactly in evidence).

**m = 92 corner cycle.** A cycle of C on Z_{>0} some (equivalently,
every) element n of which satisfies C^{p'}(n) = n, whose period-p'
word has exactly q' ones and exactly 92 maximal one-runs read
cyclically. Because gcd(p', q') = 1, the fundamental period of such a
cycle is exactly p': the minimal period t of the word divides p', the
ones split uniformly (q' = k_t (p'/t) with k_t the ones in one
minimal period), so q'/p' = k_t/t in lowest terms forces t = p'.
One-runs of the cyclic word are the climbs of the orbit, i.e. the
local minima of the cycle, so m = 92 in the local-minima sense as
well.

**Admissible word class.** V_92 := the set of words V in {0,1}^{p'}
with exactly q' ones, exactly 92 cyclic one-runs, and x_+(V) in
(0, x_c) as a rational number. Positivity is automatic (V has ones,
so c(V) > 0, and Delta > 0 at the cell), so the constraint is
x_+(V) < x_c.

## 2. The 2-adic word engine (self-contained)

**Lemma W1 (parity-word isometry).** For y, z in Z_2:
ell(W(y), W(z)) = v2(y - z). In particular W is injective.

*Proof.* If y = z both sides are infinite. Let v = v2(y - z) <
infinity. Claim: for j < v, v2(C^j(y) - C^j(z)) = v - j. Induction:
at j = 0 this is the definition. If v2(C^j(y) - C^j(z)) = v - j >= 1,
then C^j(y) and C^j(z) agree mod 2, so they take the same branch b;
if b = 0 the difference halves, if b = 1 it is multiplied by 3/2 --
in both cases the valuation drops by exactly 1 (3 is a 2-adic unit).
So parities agree at every step j < v, and at j = v the difference
has valuation 0: parities differ. Agreement length is exactly v. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) QED

**Lemma W2 (affine composition).** If x in Z_2 has W(x) starting with
V (length A, k ones), then C^A(x) = (3^k x + c(V))/2^A.

*Proof.* Induction on A. A = 0: c = 0, trivial. Write V = v_0 V',
V' of length A - 1 with k' = k - v_0 ones. One step:
C(x) = (3^{v_0} x + v_0)/2 (both branches in one formula). By
induction on the tail, C^A(x) = (3^{k'} C(x) + c(V'))/2^{A-1} =
(3^k x + v_0 3^{k'} + 2 c(V'))/2^A. It remains to check the
recursion c(V) = v_0 3^{k - v_0} + 2 c(V'): the i = 0 term of c(V)
is v_0 3^{sigma_0} with sigma_0 = k', and for i >= 1 the letter v_i
sits at position i - 1 of V' with the same count of later ones, so
those terms sum to 2 c(V'). QED

**Lemma W3 (branch fixed point).** For any finite word V with
Delta(V) != 0: W(x_+(V)) = V^inf, and C^A(x_+(V)) = x_+(V).

*Proof.* Write x_+ = x_+(V), c = c(V), Delta = Delta(V), and let
rot V = v_1 ... v_{A-1} v_0. Since rotation preserves length and
ones-count, Delta(rot V) = Delta.

(i) *First letter.* Mod 2: c == v_0 (only the i = 0 term is odd
times 2^0) and Delta is odd, so x_+ == v_0 (mod 2): the first parity
letter of x_+ is v_0.

(ii) *One step is one rotation:* C(x_+(V)) = x_+(rot V). Case
v_0 = 0: C(x_+) = x_+/2 = c/(2 Delta); and rot V = V' 0 (V' the
tail), where appending a trailing 0 changes no sigma, so
c(rot V) = c(V') = c/2 (the recursion of Lemma W2 with v_0 = 0).
Case v_0 = 1: C(x_+) = (3 x_+ + 1)/2 = (3c + Delta)/(2 Delta); and
rot V = V' 1, where appending a trailing 1 raises every sigma by one
and adds the term 2^{A-1}: c(rot V) = 3 c(V') + 2^{A-1}. With
c = 3^{k-1} + 2 c(V') (recursion, v_0 = 1) one checks
(3c + Delta)/2 = (3^k + 6 c(V') + 2^A - 3^k)/2 = 3 c(V') + 2^{A-1}.
So in both cases C(x_+(V)) = x_+(rot V).

Iterating (i)-(ii) around the rotation orbit, the parity itinerary of
x_+ reads v_0, v_1, ..., v_{A-1}, then repeats: W(x_+) = V^inf.
Finally 2^A x_+ = 3^k x_+ + c is the definition of x_+, so by Lemma
W2 (applicable since W(x_+) starts with V), C^A(x_+) = x_+. QED

**Lemma W4 (halo law).** For every y in Z_2:
v2(Delta(V) y - c(V)) = ell(W(y), V^inf).

*Proof.* Delta y - c = Delta (y - x_+), and Delta is odd, so
v2(Delta y - c) = v2(y - x_+) = ell(W(y), W(x_+)) =
ell(W(y), V^inf), by Lemmas W1 and W3. QED

**Corollary W5 (rigidity).** For an integer n != x_+(V), with
ell := ell(W(n), V^inf): 2^ell <= |Delta(V)| |n - x_+(V)|.

*Proof.* Delta n - c is a nonzero integer, so
2^{v2(Delta n - c)} <= |Delta n - c|, and Lemma W4 identifies the
exponent. QED

**Corollary W6 (residue form).** An integer n has W(n) starting with
V iff n == x_+(V) (mod 2^A) (congruence in Z_2, i.e.
v2(n - x_+) >= A). At the corner cell, since
Delta == -3^{q'} (mod 2^{p'}),
x_+(V) == -c(V) 3^{-q'} (mod 2^{p'}); write
r_V := (-c(V) 3^{-q'}) mod 2^{p'}, the canonical representative in
[0, 2^{p'}).

*Proof.* W(n) starts with V iff ell(W(n), V^inf) >= A (the first A
letters of V^inf are V), iff v2(n - x_+) >= A by Lemmas W1 and W3.
The cell congruence is Delta = 2^{p'} - 3^{q'}. QED

The engine of this section forces and identifies -- it never
excludes: nothing above constrains which V in V_92 (if any) satisfies
the realization conditions of section 4.

## 3. The elementary ceiling (self-contained)

**Lemma C5 (cycle-minimum ceiling).** Let a cycle of C on Z_{>0} have
m maximal odd-runs read cyclically (equivalently m local minima
n_1, ..., n_m), K odd steps and A total steps in one fundamental
period, and minimum x_min. Then with
Lambda_cycle := A ln 2 - K ln 3:

0 < Lambda_cycle = Sum_{i=1..m} ln(1 + (1 - (2/3)^{k_i})/n_i) < Sum_i 1/n_i
<= m/x_min,

where k_i is the length of the i-th odd-run and n_i the value
entering it. In particular 2^A > 3^K on every positive cycle.

*Proof.* Climb identity: for odd n, C(n) + 1 = (3n+3)/2 =
(3/2)(n + 1); so if n starts a run of k_i consecutive odd steps, the
run output is y_i = (3/2)^{k_i}(n_i + 1) - 1 =
(3/2)^{k_i} (n_i + 1 - (2/3)^{k_i}). The following f_i >= 1 even
steps divide by 2^{f_i}: n_{i+1} = y_i/2^{f_i} (indices cyclic).
Multiplying the m relations n_{i+1}/n_i =
(3/2)^{k_i} 2^{-f_i} (1 + (1 - (2/3)^{k_i})/n_i) around the cycle
gives 1 on the left; taking logarithms, with Sum k_i = K and
Sum f_i = A - K,

Sum_i ln(1 + (1 - (2/3)^{k_i})/n_i) = A ln 2 - K ln 3 = Lambda_cycle.

Each term is positive (k_i >= 1 makes 0 < 1 - (2/3)^{k_i} < 1) and
less than ln(1 + 1/n_i) < 1/n_i; there are m terms, each
n_i >= x_min. QED

Literature provenance: this is the elementary chain Lemma 4 ->
Corollary 5 of J. L. Simons and B. M. M. de Weger, "Theoretical and
computational bounds for m-cycles of the 3n+1-problem", Acta Arith.
117.1 (2005) 51-70 ("Lambda < Sum 1/x_i" over the m local minima,
hence < m/x_min); the derivation above via the climb product identity
is self-contained and consumes no other part of that paper. Both
routes are elementary throughout -- no transcendence input appears.

## 4. Theorem E* (corner reduction at the Cor-5 ceiling; transcendence-free)

**Part I (reduction).** The corner cell carries an m = 92 cycle iff
there exist an integer n in (0, x_c) and a word V in V_92 satisfying
(a) -- equivalently (b); equivalently, iff some word V in V_92
satisfies (c) -- equivalently (d). ((a)/(b) constrain the pair
(n, V); (c)/(d) constrain V alone, each equivalent to the existence
of a witnessing n, namely the displayed residue.)

- (a) C^{p'}(n) = n and W(n) starts with V;
- (b) ell(W(n), V^inf) >= p' + 7;
- (c) the canonical residue x_+(V) mod 2^{p'+7} (an integer in
  [0, 2^{p'+7})) lies in (0, x_c) -- equivalently, bits 80 ... p'+6
  of x_+(V) in Z_2 all vanish and the low 80 bits encode an integer
  in (0, x_c);
- (d) r_V lies in (0, x_c) and C^{p'}(r_V) = r_V.

**Part II (near-return classification at 6.53-bit slack).** For any
integer n in (0, x_c) and V in V_92 with
ell(W(n), V^inf) >= p' + t, t >= 0:

C^{p'}(n) = n - j, j = (Delta n - c(V))/2^{p'} in 2^t Z, |j| <= 91,

j = 0 iff n = x_+(V) is an exact cycle element, and t >= 7 forces
j = 0. Each further letter of agreement halves the surviving drift
count (2^t | j).

**Slack bookkeeping.** The analytic slack of the reduction is
s := log2(Delta x_c) - p' = log2((1 - e^{-Lambda}) 92/Lambda) <
log2 92 = 6.5236... (certified bracket 6.523 < log2 92 < 6.524), and
the rigidity threshold is p' + ceil(s) <= p' + 7.

### Proof

*Part I.* (cycle => (a)): let n = x_min of an m = 92 corner cycle and
V its period-p' word anchored at n. Then C^{p'}(n) = n and W(n)
starts with V by construction; V has q' ones and 92 cyclic one-runs.
W(n) = V^inf (periodicity), so n = x_+(V) by Lemmas W1 and W3
(v2(n - x_+) is infinite). n > 0; and n < x_c by Lemma C5 applied to
the cycle (m = 92 local minima, Lambda_cycle = Lambda at the cell):
Lambda < 92/n. So V in V_92 and n in (0, x_c) as required.

((a) => cycle): C^{p'}(n) = n makes W(n) periodic with period p';
since it starts with V, W(n) = V^inf, so n = x_+(V) by the isometry.
The orbit of n is then a cycle of C on Z_{>0} whose period-p' word V
has q' ones and 92 cyclic one-runs: an m = 92 corner cycle. (Elements
positive: n > 0 and the orbit of a positive integer stays positive.)

((b) => (a)): if n = x_+(V) this is (a) directly (Lemma W3). Suppose
n != x_+(V). By rigidity (Corollary W5),

2^{p'+7} <= 2^ell <= Delta |n - x_+(V)| < Delta x_c

(both n and x_+(V) lie in (0, x_c), so |n - x_+(V)| < x_c). Now

Delta x_c = 2^{p'} (1 - e^{-Lambda}) (92/Lambda) < 2^{p'} * 92 < 2^{p'} * 2^7,

using twice the elementary inequalities of record:
(1 - e^{-Lambda})/Lambda < 1 (from 1 - e^{-x} < x for x > 0) and
92 < 128. (Here 3^{q'} = 2^{p'} e^{-Lambda} by definition of Lambda,
so Delta = 2^{p'}(1 - e^{-Lambda}).) Contradiction: so n = x_+(V),
and (a) holds. ((a) => (b)) is immediate (agreement infinite).

((c) <=> (b)): put r := x_+(V) mod 2^{p'+7}. By Lemmas W1 and W3, an
integer n has ell(W(n), V^inf) >= p' + 7 iff
n == x_+(V) (mod 2^{p'+7}); since x_c < 2^80 < 2^{p'+7} (certified
bracket above), the class of x_+(V) has exactly one member in
[0, 2^{p'+7}), namely r, so an integer in (0, x_c) with that
agreement exists iff r itself lies in (0, x_c). The bit-run phrasing
restates r < x_c < 2^80: bits 80 and above of r vanish and the low 80
bits encode an integer in (0, x_c).

((d) <=> (a)): by Corollary W6, an integer n has W(n) starting with V
iff n == r_V (mod 2^{p'}). If (d): n := r_V satisfies (a). If (a): n
satisfies n == r_V (mod 2^{p'}) and n = x_+(V) < x_c < 2^80 < 2^{p'},
and r_V in [0, 2^{p'}), so r_V = n and (d) holds.

*Part II.* Agreement >= p' means W(n) starts with V (one full
period), so C^{p'}(n) = (3^{q'} n + c(V))/2^{p'} = n - j with
j = (Delta n - c(V))/2^{p'} (Lemma W2). By the halo law (Lemma W4),
v2(Delta n - c) = ell >= p' + t, so j in Z and 2^t | j. Size:
Delta n - c = Delta (n - x_+(V)), so

|j| = Delta |n - x_+(V)| / 2^{p'} < (1 - e^{-Lambda}) x_c < Lambda x_c = 92,

hence |j| <= 91 (j integer). If t >= 7 then 2^7 = 128 divides j and
|j| <= 91 forces j = 0; and j = 0 iff Delta n = c iff n = x_+(V), an
exact cycle element (Lemma W3). Halving: 2^t | j halves the
admissible drift set per letter. QED

**Where each input lands.** The threshold chain (b) uses ONLY the
word engine (section 2), the elementary ceiling (section 3), and the
two elementary inequalities 1 - e^{-x} < x and 92 < 2^7: the identity
Lambda x_c = 92 is definitional, so no enclosure precision enters the
p' + 7 bound at all. The certified arithmetic enters exactly three
places: the cell-level sign Delta > 0 (which orients V_92's
positivity and makes the twin discipline of section 7 explicit), the
numeric display of x_c (its floor, needed to make "(0, x_c)" a
concrete integer range: n <= 1033620155580557955671778), and the
slack display 6.5236.

## 5. Remarks

1. **What this is and is not.** Theorem E* is a REDUCTION, not an
   exclusion: it converts the corner question into a finite
   word-realization statement and proves nothing about the answer.
   Zero wedge points are removed. Depth blindness is structural: an
   interval of length >= 2^79 meets every residue class mod 2^79, so
   every V in V_92 trivially reaches agreement ~79 with some
   in-window integer; the letters between that realization floor
   (~bit 80) and the threshold p' + 7 receive zero constraint from
   2-adic data. The engine forces exactness at deep agreement; it
   supplies no mechanism for producing or refuting the agreement.
2. **General m at the cell.** The same proof runs for the m-run word
   class at the same cell with ceiling x_c(m) = m/Lambda and slack
   log2 m: threshold p' + ceil(log2((1 - e^{-Lambda}) m/Lambda)) <=
   p' + ceil(log2 m). At m = 92 this is p' + 7; any m <= 127 keeps
   the threshold <= p' + 7 for (a)/(b)/(d) and Part II. Form (c)'s
   bit-80 fence needs x_c(m) = m/Lambda < 2^80, which holds exactly
   for m <= 107 (certified bracket 107 < 2^80 Lambda < 108, display
   107.60); at 108 <= m <= 127 the fence moves to bit 81. Which m are
   live at which cells is the wedge's separate row-m analysis, not
   this page's concern (see
   [[theory/g2_divergence/cyc/L237_exact_firing_map/_index|L237]] for the
   all-upper word-class prices).
3. **Optional floor.** Intersecting with a verified convergence floor
   (x_min > X_0 = 2^71 - 1, Barina lineage: D. Barina, J.
   Supercomputing 77 (2021) 2681-2688 published 2^68; 2^71 is the
   lineage's later verified extent) shrinks the window to (X_0, x_c) without
   changing the iff, the slack, or the threshold. The unconditional
   statement above deliberately does not consume it.
4. **The 1-bit sharpening.** Adding the wedge-hybrid window (an upper
   bound X* on the corner minimum sharper than x_c, under a named
   conditional stack) drops the slack from 6.53 bits to ONE bit and
   the near-return drift to j in {-1, 0, +1}; that conditional form
   is the companion claim
   [[theory/g2_divergence/cyc/L240_one_bit_window_form/_index|L240]] (one-bit
   window form), filed with its conditionality ledger.

## 6. Provenance fence (transcendence-free end to end)

**Consumed:** exactly (i) the word engine of section 2 (elementary
2-adic arithmetic, proved above); (ii) the elementary ceiling of
section 3 (SdW 2005 Lemma 4 -> Cor 5, both legs elementary,
re-derived self-contained above); (iii) certified rational arithmetic
(`evidence/main.py`: the Lambda enclosure, the sign p' - q' delta >
0, floor(x_c), the log2 brackets, the CF layer at the cell); (iv) the
elementary inequalities 1 - e^{-x} < x (x > 0) and 92 < 2^7. That is
the complete list.

**NOT consumed** (each item named because the standard routes to a
corner ceiling run through it, and this page's claim of
transcendence-freeness is checkable only against an explicit
exclusion list):

- no Rhin irrationality/linear-forms measure (SdW 2005 Lemma 12 and
  Cor 13 are Rhin-based);
- no LMN and no Matveev two-log bounds; no Yu p-adic bounds;
- no SdW K_1/K_2 ceilings (Lemmas 14/16) and no SdW Thm 3(d) printed
  band -- in particular NOT x_min < 5.1825e7 m^2 delta^m, the
  91..515619 band constant whose derivation runs through the champion
  table on top of the K_2 ceiling (Rhin-based); that band ceiling is
  exactly what x_c replaces here;
- no SdW Lemma 7 constants (c_m, r_m), no Theorem 21' ladder, no
  verified floor (cf. Remark 3).

The banned names above occur on this page only inside this fence
section, as names of NOT-consumed inputs. The larger-ceiling
instantiation of the same engine (threshold p' + 27 at the printed
band's x_max(92) ~ 2^99.8) remains true simultaneously -- thresholds
are monotone in the ceiling; this page replaces the CEILING INPUT,
not the engine.

## 7. Twin gate (Delta < 0 side): SATISFIED

The mirrored reduction -- d = -1 branch: odd step (3n-1)/2, mirrored
composition C^A(x) = (3^k x - c(V))/2^A, branch fixed point
x_d(V) = c(V)/(3^k - 2^A) with Delta(V) < 0 on the twin's realized
cells, mirrored climb identity C(n) - 1 = (3/2)(n - 1) giving the
mirrored ledger Sum_i ln(1 - (1 - (2/3)^{k_i})/n_i) = -|Lambda'| and
the mirrored ceiling x_min < m/|Lambda'| -- is SATISFIED, in the
find-never-exclude discipline, by all three realized 3n-1 cycles
(machine record: `evidence/main.py`, exact integer/Fraction
arithmetic):

| cycle min | (A, K, m) | Delta | c(V) | x_d(V) | j | ledger | mirrored window |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | (1, 1, 1) | -1 | 1 | 1 FOUND | 0 | 3/2 = 3/2^1 exact | \|Lambda'\| = 0.405 < 1/1 |
| 5 | (3, 2, 1) | -1 | 5 | 5 FOUND | 0 | 9/8 = 3^2/2^3 exact | \|Lambda'\| = 0.118 < 1/5 |
| 17 | (11, 7, 2) | -139 | 2363 | 17 FOUND | 0 | (1377/1312)(1107/1088) = 3^7/2^11 exact | \|Lambda'\| = 0.0657 < 2/17 |

Each realized cycle sits INSIDE its mirrored Cor-5 window (margins
2.47x / 1.70x / 1.79x, certified brackets in evidence), satisfies the
residue form of Corollary W6 (mirrored), and is the j = 0 near-return
of its own word (exact orbit closure; agreement checked to A + 40
letters and then closed exactly). Sign duty: the plus-side reduction
consumes Delta > 0 explicitly (positivity of x_+ = c/Delta with
c > 0); the mirrored form consumes Delta < 0. Rigidity forces, it
never excludes: a reduction whose engine could not find the realized
twin cycles would be suspect; this one finds all three exactly.

The mirrored ceiling holds on every positive 3n-1 cycle, although the
plus-side termwise bound does not carry over verbatim
(-ln(1 - a/n) can exceed 1/n). Let a run of k odd steps enter at n
and put a = 1 - (2/3)^k. The run's j-th iterate is
(3/2)^j (n - 1) + 1, an odd integer for every j < k only if
2^k | n - 1; so n > 2^k, or n = 1 and the cycle is the fixed point 1
with k = 1. Either way (2/3)^k >= 1/(2n), and with x = 1/n,
e^{-x} < 1 - x + x^2/2 <= 1 - a x, so -ln(1 - a/n) < 1/n. Summing
over the m runs gives |Lambda'| < Sum_i 1/n_i <= m/x_min. Theorem E*
does not consume this bound (section 6).

## 8. Verification record

`evidence/main.py` certifies fresh (exact integer/Fraction
arithmetic in every decided comparison; floats never enter any
decision): the Machin-like ln 2 / ln 3 enclosures with exact
rational-identity verification, the Lambda enclosure and its
power-of-two bracket, the sign anchor, floor(x_c) and its log2
bracket, the slack bracket for log2 92, the CF layer at the cell
(q_42, q_43, p_43, q_44, a_44 = 37, a_45 = 4, gcd, the
consecutive-convergent identity, side alternation at 43), an
exhaustive word-engine battery (Lemmas W2/W3/W4 and Corollary W6 over
all words of length <= 8, plus the halo law on integer samples),
a Part II near-return battery at toy cells, the Remark 2 fence
bracket 107 < 2^80 Lambda < 108, and the full twin-gate walk of
section 7. Runtime ~0.2 s both modes; exit 0 iff all checks pass.

Grade: **PROVED (reduction only)**. Nothing on this page excludes
any wedge point; the m = 92 corner remains open as the
word-realization statement above.
