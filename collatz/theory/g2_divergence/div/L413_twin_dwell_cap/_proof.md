---
name: theory/g2_divergence/div/L413_twin_dwell_cap/_proof
desc: |
  The twin (3n-1) dwell cap proved at full L343 strength: the fold
  window (the sign's exact geometry, width 1/4, overlap not gap),
  the chain-avoidance lemma replacing the refuted injectivity
  transposition (the backward chain of the twin cut avoids the fold
  window through law depth -- exact integers to j = 4499, all
  j >= 95 via L328), the twin counting law and linearization, the
  suffix composition, and the corollaries at L343's own constants.
tags: []
sources: []
created: 2026-07-24T17:20:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g2_divergence/div/L413_twin_dwell_cap/_proof

[[theory/g2_divergence/div/L413_twin_dwell_cap/_index|..]]

***

Setting: the twin map T-(x) = (3x - 1)/2 for odd x, x/2 for even x;
odd points in Syracuse form with step x -> (3x - 1)/2^v,
v = v_2(3x - 1); j >= 2, B_j = [2^j, 2^{j+1}); for odd x in B_j the
twin block dwell dwell-_j(x) is the number of odd points (x
included) the T--orbit of x produces in B_j before first leaving it
(possibly infinite). E_min(L) = (L - 1) + floor((L - 1)/2) and
L*(j) = min{L : E_min(L) >= j + 1} = ceil(2(j + 1)/3) + 1, exactly
as on
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]] -- L* is a
map-independent function of j, which is why the twin cap can match
the plus cap's constant. The twin cut is

gamma- = gamma-_j = (2^{j+2} + 1)/3

(the +1/3 integrality point: an integer iff j is odd, and then
3 gamma- - 1 = 2^{j+2} gives v(gamma-) = j + 2). The proof is
L343's proof with exactly one lemma replaced: the plus map's circle
pinning is injective (a width-1/4 GAP between the branch images),
the twin's is 2-to-1 on a width-1/4 OVERLAP window -- so the cut-set
cardinality |S_m| <= m + 1, which the counting law consumes, is
re-earned by CHAIN AVOIDANCE (Theorem T2 below) instead of
injectivity. Everything else transposes sign-blind.

## 1. The fold window (the sign's exact geometry)

The twin block circle map on C_j (= B_j with 2^{j+1} identified to
2^j) is the region-forced map

f(u) = (3u - 1)/2 on R1 = [2^j, gamma-) (letter 1),
f(u) = (3u - 1)/4 on R2 = [gamma-, 2^{j+1}) (letter 2).

**Theorem T1 (fold window).** For every j >= 2:

(i) f(R1) = I1 = [3 2^{j-1} - 1/2, 2^{j+1}) and
f(R2) = I2 = [2^j, 3 2^{j-1} - 1/4); both branches are increasing
affine bijections onto these intervals, I1 union I2 = C_j (no gap),
and

W_j := I1 intersect I2 = [3 2^{j-1} - 1/2, 3 2^{j-1} - 1/4),

of width exactly 1/4.

(ii) Every u in C_j has exactly one f-preimage in C_j if
u is not in W_j, and exactly two (one per branch) if u is in W_j.

(iii) Seam glue: (3 gamma- - 1)/2 = 2^{j+1} and
(3 gamma- - 1)/4 = 2^j exactly, and f^{-1}(seam) = {gamma-}.

(iv) THE SIGN IDENTITY: for s = +-1 the block circle map f_s of
(3n + s)/2 satisfies inf f_s(R1) - sup f_s(R2) = s/4. The plus sign
is a width-1/4 gap (global injectivity: the plus cut set is a chain
that can only die); the minus sign is the width-1/4 overlap W_j (a
fold: the twin cut set is a tree that can only branch). This is the
entire sign-dependence of the finite-branch geometry.

(v) THE j = 2 RECEIPT: gamma-_j in W_j iff j = 2. In integer form
12 gamma- = 4 (2^{j+2} + 1) and 12 W_j = [18 2^j - 6, 18 2^j - 3);
the left inequality 4 (2^{j+2} + 1) >= 18 2^j - 6 reads 2^j <= 5
and the right reads 2 2^j > 7 -- simultaneous exactly at j = 2.

*Proof.* (i)-(iii) are the four endpoint evaluations displayed,
using 3 gamma- - 1 = 2^{j+2} exactly; the overlap and the coverage
are the comparisons 3 2^{j-1} - 1/2 < 3 2^{j-1} - 1/4 and
2^j < 3 2^{j-1} - 1/2 (j >= 2). (ii): a branch-letter preimage of u
exists iff u lies in that branch's image, each branch is injective,
and the candidate preimages (2u + 1)/3 and (4u + 1)/3 land in R1,
R2 respectively exactly when u is in I1, I2 (endpoint arithmetic).
(iv): inf f_s(R1) = (3 2^j + s)/2 and
sup f_s(R2) = (3 2^{j+1} + s)/4; the difference is s/4. (v): the
displayed integer inequalities. The evidence verifies every clause
in exact rational arithmetic for j = 2..64; the general-j
statements are the one-line algebra above. QED

The {5, 7} exception set IS the gamma- in W block: at j = 2, and
only there, the twin cut sits inside its own fold window -- the
backward chain is born branching -- and that block hosts the twin's
in-block cycle 5 -> 7 -> 5 (both odd points of B_2). For j >= 3 the
cut is born outside the window and (T2) stays out to every depth
the counting law consumes.

## 2. Twin transpositions of the sign-blind lemmas

Throughout, x is an odd integer in B_j. These are L343's Lemmas 1,
2, 4, 5 with the sign flipped; each carries its exact twin
inequality.

**Lemma 1- (letter dichotomy).** j >= 2, v = v_2(3x - 1): a v = 1
step lands at (3x - 1)/2 >= 3 2^{j-1} + 1 > 2^j and stays in B_j
iff x < gamma-; a v = 2 step lands below 3 2^{j-1} < 2^{j+1} and
stays iff x > gamma-; a v >= 3 step exits down
((3x - 1)/8 < (3/4) 2^j). The boundary case 3x - 1 = 2^{j+2} forces
x = gamma-, v = j + 2, excluded from v in {1, 2}. Hence while a run
continues the emitted letter is in {1, 2}, equals the REGION
letter, and the run follows f. *Proof:* 3 gamma- - 1 = 2^{j+2}
exactly and the displayed cross-multiplications. QED

**Lemma 2- (integer no-11).** j >= 2: an in-block v = 1 step from
odd x >= 2^j + 1 lands at y = (3x - 1)/2 >= 3 2^{j-1} + 1, and
3y >= 9 2^{j-1} + 3 > 8 2^{j-1} + 1 = 3 gamma-, so y > gamma- --
letter 1 is never followed in-block by letter 1. A run's internal
word w of length m therefore has #2s >= floor(m/2) and
E_w = m + #2s >= E_min(m + 1). (The REAL-LINE no-11 window
[3 2^{j-1} - 1/2, gamma-) is nonempty iff 2^j <= 5, i.e. j = 2 --
but it contains no odd integer, and the integer statement above is
all the counting law consumes. The law's j = 2 exclusion comes from
T1(v), not from here.) QED

**Lemma 4- (runs realize arc words).** Let
S_m := {seam} union union_{k=0..m-1} f^{-k}(gamma-) (FULL preimage
sets). If dwell-_j(x) >= L then x avoids S_{L-1} (the seam is the
even point 2^j ~ 2^{j+1}; if f^k(x) = gamma- with k <= L - 2 then
either gamma- is not an integer -- j even -- or the run exits at
step k + 1 <= L - 1 since v(gamma-) = j + 2; both contradict).
Moreover on each connected component (arc) of C_j minus S_{L-1} the
length-(L-1) letter itinerary of f is constant, and x's run word is
its arc's word. *Proof of constancy:* induction on i <= L - 2: an
arc A avoids {gamma-, seam}, so it lies in one region; if f^{i+1}(A)
met gamma- or the seam, the meeting point would pull back into
f^{-(i+1)}(gamma-) resp. f^{-i}(seam) = f^{-(i-1)}(gamma-) (using
T1(iii)), both inside S_{L-1}, excluded; branch maps are affine
increasing, so interval images stay intervals in C_j; the letter
dichotomy (Lemma 1-) identifies intrinsic letters with region
letters. This lemma is
sign-free: the ONLY sign-sensitive ingredient in the whole chain is
the CARDINALITY |S_m| -- the refuted transposition tried to buy
|S_m| <= m + 1 with global injectivity, which is false for the twin
(T1(ii)); Theorem T2 buys it with chain avoidance, true for
j >= 3. QED

**Lemma 5- (twin Terras pinning).** For N >= 1 the map
x mod 2^N -> (parity of T-^i(x))_{i<N} is a bijection
Z/2^N -> {0,1}^N. *Proof:* induction on N as for the plus map: if
x == y mod 2^N the parities agree and T-x == T-y mod 2^{N-1} (the
difference is 3(x - y)/2 or (x - y)/2 -- the additive constant
cancels in every difference), so parity vectors agree; the class
count equals the vector count. A run word w of length m determines
the parity vector of the first E_w T--steps
(1 0^{w_0 - 1} 1 0^{w_1 - 1} ...), so all odd x with dwell >= m + 1
realizing w lie in ONE residue class mod 2^{E_w}. QED

## 3. The backward cut chain and the window-hit price

**Definition (the chain).** v_0 = gamma-; while v_k is not in W_j:

v_{k+1} = (2 v_k + 1)/3 if v_k >= 3 2^{j-1} - 1/4 (branch 1,
letter ell_k = 1),
v_{k+1} = (4 v_k + 1)/3 if v_k < 3 2^{j-1} - 1/2 (branch 2,
letter ell_k = 2).

By T1(ii) this is the unique f-preimage and it lies in C_j. *Chain
integrity to depth K* means v_0, ..., v_K are all defined and
outside W_j; it implies f^{-k}(gamma-) = {v_k} for k <= K + 1,
hence |S_m| <= m + 1 for all m <= K + 2.

**Lemma C (cocycle).** With E_k = ell_0 + ... + ell_{k-1}:
v_k = (2^{E_k}/3^k)(gamma- + Delta_k), where
Delta_k = sum_{i=0}^{k-1} 3^i/2^{E_{i+1}} >= 0. *Proof:* induction;
the step is v_{k+1} = (2^{ell_k} v_k + 1)/3 and
(2^{E_{k+1}}/3^{k+1})(Delta_{k+1} - Delta_k) =
(2^{E_{k+1}}/3^{k+1})(3^k/2^{E_{k+1}}) = 1/3. QED

**Lemma D (distortion).** rho_k := (gamma- + Delta_k)/(2^{j+2}/3)
satisfies rho_0 = 1 + 2^{-j-2} and
1 < rho_k <= (1 + 2^{-j-2})(1 + 2^{-j-1})^k. *Proof:*
rho_{k+1}/rho_k = 1 + (Delta_{k+1} - Delta_k)/(gamma- + Delta_k);
since v_k >= 2^j, Lemma C gives
gamma- + Delta_k >= 2^j 3^k/2^{E_k}, so the increment is
<= (3^k/2^{E_{k+1}}) 2^{E_k}/(3^k 2^j) = 2^{-ell_k - j}
<= 2^{-j-1}. QED

**Theorem P (window-hit price).** Let j >= 3 and suppose the chain
is defined to level k and v_k is in W_j. Then, with q = k + 2 and
||.|| the distance to the nearest integer,

||q log2(3)|| <= (3q - 2) 2^{-(j+2)}.

*Proof.* W_j = [3 2^{j-1}(1 - t), 3 2^{j-1}(1 - t/2)) with
t = 2^{-j}/3. By Lemmas C and D,
v_k = 2^{E_k + j + 2} 3^{-(k+1)} rho_k. Dividing the window
condition by 3 2^{j-1} and taking log2:

A := (E_k + 3) - (k + 2) log2(3) + log2(rho_k) is in
[log2(1 - t), log2(1 - t/2)), a subset of [-a, 0),

with a = -log2(1 - t). Since E_k + 3 is an integer and
b := log2(rho_k) >= 0: ||(k + 2) log2(3)|| <= a + b. With
1/ln(2) < 13/9 (certified: ln 2 = 2 atanh(1/3) >
2 (1/3 + 1/81 + 1/1215 + 1/15309) > 9/13, an exact rational lower
partial sum, all omitted terms positive):

a = ln(1/(1 - t))/ln(2) <= (13/9) t/(1 - t)
<= (13/9)(1/3)(24/23) 2^{-j} = (104/207) 2^{-j}
[t <= 1/24 for j >= 3; ln(1/(1 - t)) <= t/(1 - t)],

b <= (13/9)(2^{-j-2} + k 2^{-j-1}) = (13/36 + (13/18) k) 2^{-j}
[Lemma D; ln(1 + x) <= x],

and 104/207 + 13/36 = 715/828 < 1 with 13/18 < 3/4, so
a + b <= (1 + (3/4) k) 2^{-j} = (3k + 4) 2^{-(j+2)}
= (3q - 2) 2^{-(j+2)}. (The bound is < 1/2 wherever it is used:
3q - 2 <= 3 L*(j) - 2 < 2^{j+1} for every j >= 3.) QED

The price is an Archimedean smallness demand -- (k + 2) log2(3)
within O(k) 2^{-j} of an integer -- created by the 2-adic window
width 1/4 (absolute) against the block width 2^j. The plus map
never pays it: its window is a gap, and a gap-hit merely kills the
chain, shrinking the cut set. Only the minus sign pays.

## 4. Theorem T2 (chain avoidance -- the injectivity repair)

**T2.** For every j >= 3 and every 0 <= k <= L*(j) - 2: v_k is
defined and v_k is not in W_j. Consequently f^{-k}(gamma-) = {v_k}
for k <= L*(j) - 1 and

|S_m| <= m + 1 for all m <= L*(j) - 1

-- exactly the cut-set cardinality the counting law consumes at
L = L*(j).

*Proof.* Two legs, overlapping on 95 <= j <= 4499.

**Leg 1 (3 <= j <= 4499, import-free).** Suppose the chain has a
FIRST window hit at level k <= L*(j) - 2; then it is defined to
level k and Theorem P applies with q = k + 2 <= L*(j) <= 3001. The
evidence refutes every hit by exact integer arithmetic, two ways
whose union covers the range. (a) The j-uniform table: for every
q = 2..3001, with p = floor(q log2 3) read off the binary length
of 3^q, the strict comparisons

3^q 2^{j+2} > 2^p (2^{j+2} + 3q - 2) and
2^{p+1} 2^{j+2} > 3^q (2^{j+2} + 3q - 2)

certify ||q log2 3|| > (3q - 2) 2^{-(j+2)} (log2(1 + t) >= t on
[0, 1] converts each strict comparison into its one-sided distance
bound), and once they hold at one j they hold at every larger j
(the price halves per unit of j while the left side is j-free).
The evidence locates the first such j*(q) and verifies
j*(q) <= j_min(q) + 2 with j_min(q) := min{j >= 3 : L*(j) >= q},
and j*(q) <= 300 -- the sole case needing two steps is the
convergent q = 5, where the price inequality is genuinely FALSE at
j = 4, 5 (Theorem P is an implication, not an equivalence: the
walk shows no hit occurs there). (b) The direct walk: for
3 <= j <= 300 (and in full mode to j = 2000) the chain is walked
in the exact integer form v_k = N_k/3^{k+1} (N_0 = 2^{j+2} + 1;
N' = 2N + 3^{k+1} or 4N + 3^{k+1}; window and branch tests are
exact integer comparisons), asserting in-block and
window-avoidance at every level k <= L*(j) - 2 -- an
implementation independent of (a) and of Theorem P. Every (j, q)
pair with 3 <= j <= 4499 and q <= L*(j) is covered by (b) for
j <= 300 and by (a) for j > 300 >= j*(q); no hit exists.

**Leg 2 (all j >= 95, via L328).** Suppose a first hit at level
k <= L*(j) - 2, q = k + 2 <= L*(j). Theorem P gives
||q log2 3|| <= (3q - 2) 2^{-(j+2)}. The named effective
irrationality measure
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] states
|log2(3) - p/q| > 1/(360 q^{143/10}) for ALL p and ALL q >= 1;
multiplying by q, ||q log2 3|| > 1/(360 q^{133/10}). A hit
therefore forces 2^{j+2} < 360 (3q - 2) q^{133/10} for some
q <= L*(j); the right side increases in q, so it suffices to refute
at q = L*(j), i.e. to verify the 10th-power integer form

(*) 2^{10(j+2)} >= 360^{10} (3 L*(j) - 2)^{10} L*(j)^{133}.

The evidence verifies: (i) (*) at j = 95 (L*(95) = 65) as a single
big-integer comparison -- and that it FAILS at j = 94, so 95 is the
true crossover; (ii) the step certificate
30^{10} 31^{133} < 2^{10} 29^{10} 30^{133}; (iii) L* is
nondecreasing with increments in {0, 1}, and L*(42) = 30, so
L*(j) >= 30 for all j >= 42. Induction on j >= 95: per unit of j
the left side of (*) gains 2^{10} while the right side gains at
most ((3q + 1)/(3q - 2))^{10} ((q + 1)/q)^{133}
<= (30/29)^{10} (31/30)^{133} < 2^{10} (both ratio bounds need only
q >= 30). Hence (*) holds for all j >= 95 and no hit exists. L328's
provenance grade travels with this leg; leg 1 consumes no import,
so for j <= 4499 the theorem is import-free. QED

*Loud scope note.* Nothing is claimed about depths beyond
L*(j) - 2: at exponential depth ~2^j the chain is expected
(three-distance heuristics) to hit the window eventually. The
first-hit census (evidence) tables t_j = the first hitting depth
for j = 2..11: 0, 35, 101, 52, 86, 460, 303, 1487, 1871, 2681 --
every t_j for j >= 3 sits far above the law depth L*(j) - 2, and
t_2 = 0 is T1(v). LAW-DEPTH avoidance is the true and sufficient
form; all-depth avoidance is FALSE.

## 5. The twin counting law, linearization, and the cap

**Lemma 6- (twin counting law).** For j >= 3 and 2 <= L <= L*(j):

N-_j(L) := #{odd x in B_j : dwell-_j(x) >= L (infinite included)}
<= 2^{j - E_min(L)} + L.

*Proof.* By Lemma 4- every counted x avoids S_{L-1} and realizes
its arc's word; by T2, |S_{L-1}| <= L, so there are at most L arcs.
Fix an arc with word w (length L - 1); w is an integer-run word so
no-11 holds and E_w >= E_min(L) (Lemma 2-). By Lemma 5- all counted
x in the arc lie in one residue class mod 2^{E_w}; a class mod 2^E
meets a half-open interval of length ell in at most ell/2^E + 1
points, and the arc lengths sum to 2^j. Summing over arcs:
N-_j(L) <= 2^{j - E_min(L)} + L. QED

**Lemma 7- (twin hover linearization).** At L = L*(j):
E_min(L*) >= j + 1, so N-_j(L*) <= 1/2 + L*, hence by integrality
N-_j(L*(j)) <= L*(j). QED

**Theorem (the twin dwell cap, full L343 strength).** For every
j >= 2 and every odd x in B_j:

dwell-_j(x) <= 2 L*(j) - 1, or dwell-_j(x) is infinite and the
T--orbit of x enters a cycle whose odd points all lie in B_j (an
in-block cycle).

*Proof.* j = 2: the odd points of B_2 are {5, 7}, which form the
twin in-block cycle 5 -> 7 -> 5 -- every odd point of the block is
in the periodic branch, and there is nothing to bound. j >= 3:
suppose m = dwell-_j(x) is finite with m >= 2 L*, L* = L*(j), run
points x_0 = x, ..., x_{m-1}. If x_a = x_b (a < b) the orbit from
x_a is purely periodic inside B_j and never leaves, contradicting m
finite; so the points are pairwise distinct. For 0 <= i <= m - L*
the tail from x_i exits exactly when the run does (orbit
determinism), so dwell-_j(x_i) = m - i >= L*. That exhibits
m - L* + 1 >= L* + 1 distinct odd points with dwell >= L*, i.e.
N-_j(L*) >= L* + 1, contradicting Lemma 7-. If dwell is infinite
the orbit stays in the finite set of odd points of B_j forever,
hence repeats, hence enters an in-block cycle. QED

The suffix composition is verbatim L343's; the constant is the SAME
2 L*(j) - 1 because L* is map-independent and the counting law was
re-earned at full strength. Unlike the plus side, the periodic
branch is INHABITED: {5, 7} at j = 2.

## 6. Corollaries (the control instrument cashed)

**Corollary A- (per-run cap on distinct-values orbits).** Every
j-run (j >= 2) of a positive T--orbit with pairwise distinct values
has dwell <= 2 L*(j) - 1 <= (4/3)(j + 1) + 4 -- D-_j = O(j), the
same display as L343. (Distinct values exclude the cycle branch; at
j = 2 a distinct-values orbit has NO odd point in B_2 at all, since
both odd points are cycle points.)

**Corollary B- (per-block hover ledger).** On distinct-values twin
orbits the hover runs (dwell >= L*) in B_j satisfy
sum_k m_k <= L* + (L* - 1) R <= L*(j)^2, same proof as L343
Corollary B (suffix points of all hover runs are globally distinct
and counted by N-_j(L*) <= L*).

**Corollary C- (twin hover mass at the SAME constants).** For every
positive T--orbit with pairwise distinct values:

sum_{hover runs} dwell 2^{-j(run)} <= sum_{j>=2} L*(j)^2 2^{-j}
= K2 = 787/98 < 9, and
sum_{j>=2} L*(j)(2 L*(j) - 1) 2^{-j} = K1 = 1385/98 < 15,

with the SAME certified constants as
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]] -- the
series depend only on the map-independent L*, and the exact
partial-sum-plus-tail certification is L343's, consumed by
citation, not re-proved here.

**Corollary D- (run-mass shape, twin side).** On distinct-values
twin orbits total run mass obeys
sum_runs dwell 2^{-j(run)} <= sum_{j>=2} (2 L*(j) - 1) R_j 2^{-j}
with R_j the entry count into B_j (group runs by block and apply
Corollary A- run by run) -- the same reduction shape as L343's
Corollary D. (The plus-side cashing of that shape through the
run-mass identity is L343/L330 territory; no twin analogue of
L330(a) is claimed here.)

**Corollary E (in-block twin cycle sparsity).** For every j >= 3
the number of odd points of B_j lying on in-block T--cycles is at
most N-_j(L*) <= L*(j) = O(j) -- unconditionally, every block.
(Cycle points have infinite dwell and are counted by the law.
Census: the actual count is 0 for 3 <= j <= 18 in this corpus's
evidence range; the {5, 7} block j = 2 is outside the law's scope
and has 2.)
