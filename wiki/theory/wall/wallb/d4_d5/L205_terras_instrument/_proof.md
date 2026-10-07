---
name: theory/wall/wallb/d4_d5/L205_terras_instrument/_proof
title: Proof of L205 (Terras certificate family)
desc: |
  Proof of L205: the per-class validity equivalence via one squared
  big-integer inequality with monotone binding members both signs,
  the exact budget combinatorics, the forcing theorem by per-block
  telescoping with exact constants, the uniform descend-by-k caps at
  q in {5, 9} by integer-walk supermartingales with optional
  stopping, the q = 3 control, and the verbatim twin transport.
tags: []
sources: []
created: 2026-07-24T03:00:00Z
updated: 2026-10-07T20:09:01Z
---

# Proof of L205 (Terras certificate family)

***

Throughout, T = T_{q,c} is the shortcut map, the committed instance is
(3, +1), and for a length-K parity word w the window affine identity
is T^K(x) 2^K = q^o x + c_w on w's residue class mod 2^K, where o =
o(w) is the odd-letter count and c_w is word-determined with
sign(c_w) = c (each odd letter at index i contributes c 2^i times a
power of q). The word<->class bijection at every window length is
elementary (the parity of x determines the first letter and the class
of T(x) mod 2^(K-1) recurses) and is machine-enforced in the evidence.

## (i) The certificate family

**Definitions.** o*_3(K) = max{o <= K : 3^o < 2^K} is well defined
(o = 0 qualifies), and by maximality 3^(o*) < 2^K <= 3^(o*+1) when
o* < K. delta_3(K) = (K - o*_3(K) L_3)/2 is positive exactly because
3^(o*) < 2^K, an integer comparison. The budget is a count:
eps_3(K) = |H_3(K)| / 2^K = 2^-K sum_{j > o*_3(K)} C(K, j), since
words with o(w) = j number C(K, j). The tabulated values -- eps_3(12)
= 397/2048, eps_3(64) = 302210786238405829/2^64, the wobble
eps_3(2) = 1/4 < eps_3(3) = 1/2 -- are direct evaluations; the
non-monotonicity comes from the ceiling in o*: o*_3(K)/K oscillates
under 1/L_3 while the binomial tail threshold moves in integer steps.
That eps_3(K) -> 0 is the weak law for the binomial: the admitted
fraction o/K <= o*_3(K)/K approaches 1/L_3 > 1/2 from below, so the
heavy tail {o(w)/K > o*_3(K)/K} is eventually a
strictly-above-mean tail and its measure tends to 0. (The limit is
cited at prose level; every committed value is exact.)

**Validity equivalence.** Fix an admitted class (o <= o*) with data
(o, c_w), and x in the class. Then

log2 T^K(x) - log2 x <= -delta_3(K)
iff T^K(x)^2 <= 2^(-2 delta) x^2 = 2^(o* L_3 - K) x^2
iff (3^o x + c_w)^2 2^(-2K) <= 3^(o*) 2^(-K) x^2
iff (3^o x + c_w)^2 <= 2^K 3^(o*) x^2,

a single squared big-integer inequality: 2^(-2 delta) =
2^(o* L_3 - K) = 3^(o*) 2^(-K) exactly, so no logarithm is ever
evaluated. At c = +1, c_w >= 0 and the ratio (3^o x + c_w)/x is
decreasing in x, so the inequality at the smallest class member
x >= n0_3(K) covers the whole class tail. At the twin, c_w <= 0 and
the ratio increases in x toward the limit 3^o; the limit inequality
3^(2o) <= 3^(2o*) < 2^K 3^(o*) (the second step is 3^(o*) < 2^K
again) covers the class outright. The committed certificates verify,
for every K = 1..12 and every admitted class, the finite inequality at
the binding member with n0_3(K) = 2^(2K+6) -- and no class fails, so
the threshold never needs a raise. This proves clause (i): for all
x >= n0_3(K) off E_3(K), log2 T^K(x) - log2 x <= -delta_3(K).

## (ii) The bar exhibit

The anchor family x_0 = 2^t (2w + 1) - 1 satisfies nu2(x_i + 1) =
t - i > 0 through i = K whenever t > K, so its parity word is 1^K and
o = K > o*_3(K) (strict because 3^K > 2^K): every member of every
depth-t layer with t > K lies in the heavy class 1^K, which is exactly
one class mod 2^K -- budget share 2^-K of eps_3(K). The escaped
hypothesis is visible in the inequality system: (C1) for this
candidate reads K(L_3 - 1) <= -delta_3(K), refuted by exact signs
(3 > 2 makes the left side positive) -- it never binds because the
CLIMB realization hypothesis (the recession-reduction input, P7 of L167's
proof) fails inside the validity
relaxation, by exclusion. The jump words are not escaped: 0^K and
0^(K-1)1 have o = 0 and o = 1 respectively, both <= o*_3(K) for
K >= 2 (o*_3(K) >= 1 iff 3 < 2^K), so both are admitted and receive
genuine exact decrease by clause (i); their direction inequalities
read 0 <= 0 on (alpha, beta) = (1, 0) and are satisfied. At K = 1,
o*_3(1) = 0 and the word (1) is heavy, so the exhibit is stated for
K >= 2. General-q anchors: the all-ones class mod 2^K is
x == -(q - 2)^(-1) mod 2^K at every odd q (c = +1; -c (q - 2)^(-1)
in general), and the climb log-gain
K(L_q - 1) > 0 by q > 2 -- the exhibit's shape is family-uniform.

## (iii) The forcing theorem

Fix K and read an orbit in K-blocks with starts x_0, x_K, x_2K, ....
Suppose every block start through index N is >= n0_3(K); classify each
block admitted (G) or exceptional (B) by its start's word.

**Per-block bounds.** An admitted block gives
(3^o s + c_w)^2 <= 2^K 3^(o*) s^2 by clause (i), i.e. block gain <=
-delta_3(K). For an exceptional block, first bound the window
constant: if the odd positions of w are i_1 < ... < i_o, then
i_j <= K - 1 - (o - j) and c_w = sum_j 2^(i_j) 3^(o-j) <=
2^(K-1) sum_{m=0}^{o-1} (3/2)^m = 2^K ((3/2)^o - 1) <= 3^o 2^(K-o),
with equality of the first bound at the word 1^K
(c_w(1^K) = 3^K - 2^K). Hence for a block start s >= n0_3(K) =
2^(2K+6), the block gain is o L_3 - K + log2(1 + c_w/(3^o s)) with
log2(1 + c_w/(3^o s)) <= (2^(K-o)/s)/ln 2 <= 2^(-K-o-6) * (1/ln 2) <
2^(-K-o-4). At o = K this slack is < 2^-(2K+4) = s_K and the gain is
<= K(L_3 - 1) + s_K, the binding case; at o <= K - 1 the drift term
is short of K(L_3 - 1) by (K - o) L_3 > 1 while the slack is < 1, so
the same bound holds with room to spare. (The evidence replays the
telescoped SQUARED form -- exceptional block:
(3^o s + c_w)^2 <= 4 3^(2K) s^2 from c_w <= 3^K and s >= 1 -- which
needs no logarithm at all; the c_w <= 3^o 2^(K-o) bound itself is
machine-enforced on every class at K <= 12.)

**Telescoping.** Summing the per-block log bounds over the first N
blocks gives the committed inequality
log2 x_NK - log2 x_0 <= -delta_3(K) G_N + (K(L_3 - 1) + s_K) B_N.
Multiplying the per-block squared bounds instead gives

x_NK^2 2^(K G_N) 2^(2K B_N) <= x_0^2 3^(o* G_N) (4 3^(2K))^(B_N),

whose log form is the weaker slack-1 inequality
log2 x_NK - log2 x_0 <= -delta_3(K) G_N + (K(L_3 - 1) + 1) B_N,
the form the evidence replays.

**The dichotomy.** If additionally liminf B_N / N < p*_3(K) =
delta_3(K) / (K(L_3 - 1) + s_K + delta_3(K)), fix p' < p*_3(K) with
B_N <= p' N for infinitely many N. Along those N, with
G_N = N - B_N, the right side is at most
N (p' (K(L_3 - 1) + s_K + delta_3(K)) - delta_3(K)) < 0 linearly in N,
so log2 x_NK -> -infinity along that subsequence -- impossible for a
positive integer orbit.
Hence every orbit either attains a value below n0_3(K) or carries
exceptional-block frequency liminf B_N/N >= p*_3(K). The display
bracket for p*_3(8): with K = 8, o* = 5, p* is a Möbius function of
L_3 alone, strictly decreasing in it, so rational enclosures of L_3
by integer power comparison (3^b vs 2^a at consecutive convergent
scales) convert to the committed rational bracket
[615915520/77288201481, 615956480/77288111369].

**The classical reading.** Letting K -> infinity in the dichotomy
(o*_3(K)/K -> 1/L_3, so admitted words have odd-step share
approaching 1/L_3 and exceptional blocks force the share up) recovers
"divergent orbits have upper odd-step density >= 1/L_3" -- Terras-era
classical, and not claimed as novelty; the per-K exact statements
above are the committed form.
The union over K of the admitted-class complements gives, for each K,
a set of density >= 1 - eps_3(K) on which T^K(x) < x directly (the
log2 decrease at one window); since eps_3(K) -> 0, this re-derives
Terras's theorem -- the set of x with finite stopping time has density
1 -- constructively, one exact window at a time.

## (iv) The two-leg verdict

**K1 leg, sub-leg 1 (budget explosion).** At q in {5, 9},
1/L_q < 1/2, so the admitted threshold o*_q(K)/K < 1/L_q sits strictly
below the binomial mean 1/2: the heavy tail is a below-the-mean tail
and eps_q(K) -> 1. Committed exact values: o*_5(12) = 5 gives
eps_5(12) = 2^-12 sum_{j>5} C(12, j) = 2510/4096 = 1255/2048;
eps_5(48) = 118759443140415/140737488355328; o*_9(12) = 3 gives
eps_9(12) = 3797/4096. A schedule "budget -> 0" is impossible for this
family at q in {5, 9}.

**K1 leg, sub-leg 2 (uniform descend-by-k cap).** At (q, +1), descent
of n within j steps requires q^(o_j) < 2^j: x_j = (q^(o_j) n + c_w) /
2^j with c_w >= 0, so q^(o_j) >= 2^j forces x_j >= n, no exceptions.
Parity prefixes of length j are exactly uniform over classes mod 2^j
(the bijection), so D_k = density of {n : descends within k steps} is
EXACTLY the word probability P(exists j <= k : q^(o_j) < 2^j),
computable by an exact lattice DP. At q = 5: 5^13 > 2^30 gives
5 > 2^(30/13), so 5^o < 2^j implies 2^(30 o/13) < 2^j, i.e. the
INTEGER walk W_j = 30 o_j - 13 j satisfies W_j <= -1. W has iid steps
+17 (odd letter) and -13 (even letter), probability 1/2 each. For
u in (0, 1) with (u^17 + u^-13)/2 <= 1 -- for u = 983/1000 this is the
cleared-denominator big-integer inequality 983^30 + 1000^30 <=
2 * 1000^17 * 983^13, which holds -- the process M_j = u^(W_j) is a
nonnegative supermartingale. An even first letter descends at step 1
(contributing the 1/2); an odd first letter puts W_1 = +17, and
optional stopping at min(tau, k) with tau the hitting time of
(-infinity, -1] gives P(W hits <= -1 by step k | first letter odd) <=
u^(17+1) = u^18 -- overshoot only helps since u < 1 and W_tau <= -1
makes M_tau >= u^-1. Hence for EVERY k:
D_k <= (1 + u^18)/2 = (1 + (983/1000)^18)/2 < 87/100, the last step
the integer inequality 100 * 983^18 < 74 * 1000^18. Uniformity in k is
the point: no horizon rescues the schedule. Same scheme at q = 9:
9^12 > 2^38 gives steps +13/-6, u = 459/500 satisfies 459^19 +
500^19 <= 2 * 500^13 * 459^6, and the cap is (1 + u^14)/2 < 2/3 (via
3 * 459^14 < 500^14). The exact DP cross-check confirms the caps
dominate the finite-k truth: D_12 = 193/256 and D_24 =
6601963/8388608 at q = 5 (under the cap), versus D_12 = 1935/2048 at
q = 3 (already heading to 1).

**Kill force.** Suppose a q in {5, 9} family of decrease certificates
valid off exceptional sets E_K with budgets eps_K -> 0, whose decrease
implies below-start descent on the valid set (as log2-decrease does:
log2 T^K(x) < log2 x is T^K(x) < x). Then D_K >= 1 - eps_K -> 1,
contradicting the uniform cap. No such schedule exists. The measure
half of the program provably fails at q in {5, 9}: dead in both the
construction (sub-leg 1) and the conclusion (sub-leg 2).

**What is NOT proved here (the named open face).** The infinite-time
form -- {n : no T_5-iterate is ever below n} has positive lower
density -- does not follow: the descend-by-k sets are increasing
finite unions of residue classes with densities <= cap < 1, but an
increasing union of sets of density <= c need not have upper density
<= c; only density-1 limits transfer for free (which is why the q = 3
re-derivation in (iii), whose finite-stage densities tend to 1, IS
clean). The uniform finite-k cap carries the full kill force; the
infinite-form refinement is the door.

**Control.** At q = 3 the natural unit walk (from 9 > 8) has steps
+1/-2 and NO u in (0, 1) satisfies (u + u^-2)/2 <= 1: by AM-GM
u + u^-2 >= 2 sqrt(u^-1) > 2 on (0, 1) (and the exact grid
check confirms it at every rational u = i/2000). The supermartingale
certificate exists exactly on the positive-drift side: sign(L_q - 2) =
sign(q - 4), with 3 < 4 < 5 <= 9. The walk reads only the multiplier
-- the twin (3, -1) has the identical walk -- so this leg is
sign-blind and family-discriminating simultaneously.

**SIGMA leg.** Every component transports verbatim to (3, -1): the
heavy set H is o-defined, hence literally identical (machine-asserted
by rebuilding twin certificates and comparing exceptional word sets);
the budgets are counts of the same words; twin validity holds at the
same n0 by the limit decision in (i); the descend walk and its
supermartingale read only the multiplier; the forcing telescoping
never touches the sign (the crude exceptional bound uses |c_w| <=
q^K both signs). And no sigma-variant reader exists for ANY
word-defined budget: word inventories are (q, c)-independent, so every
word-defined exceptional-set datum is c-free by construction.
SIGMA-BLIND, proven -- the row stays live as instrument and bar
exhibit, and the completion hunt moves to shapes whose exceptional
sets are not word-defined.
