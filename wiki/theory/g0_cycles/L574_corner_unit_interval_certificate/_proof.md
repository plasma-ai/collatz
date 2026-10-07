---
name: theory/g0_cycles/L574_corner_unit_interval_certificate/_proof
desc: |
  Proof of L574 (Theorem G and Corollary G2): the exact decomposition
  x = b_t + tail - corr, the certified base sandwich, the staircase
  bound, liveness, the saturation identity, the exhaustive falsehood
  control, subsumption of L573's tail half, and the exact
  anticorrelation fence on the whole route.
tags: []
sources: []
created: 2026-07-29T13:37:02Z
updated: 2026-10-07T19:29:02Z
---

# theory/g0_cycles/L574_corner_unit_interval_certificate/_proof

[[theory/g0_cycles/L574_corner_unit_interval_certificate/_index|..]]

***

Candidate proof, in the statement's notation. The mechanism is L573's
Archimedean engine with the comb structure stripped out: L573's proof
has two engines -- a conductor-prime sieve and a one-cent fractional
separation -- and only the sieve needs the uniform rear comb (it is
what makes S(w) mod p affine in z^r). The separation argument alone,
generalized, is a theorem about the whole cell.

## Theorem G

**1. The exact decomposition.** From the closure identity
x Delta = S(w) (L2) and the crossing-level expansion
S = (3^K - 2^K) + sum_m 2^{m-1} G(s_m), G(s) = 2^s 3^{K-s} - 2^K,
dividing by 3^K:

    x = T [ 1 + sum_{m=1}^{J} 2^{m-1} q^{s_m} - 2^J q^K ]
      = b_t + tail - corr,

    b_t  = T (1 + q^t),
    tail = T sum_{m=2}^{J} 2^{m-1} q^{s_m}  > 0,
    corr = T 2^J q^K  > 0.

This is an identity, not an estimate. (G1) is exactly what makes the
m = 1 term equal T q^t, i.e. what makes the base one of the 25
certified values.

**2. The base is certified off the integers.**
n_t + 1/100 < b_t < n_t + 99/100 for t = 2..26, by a 1200-bit
certified sandwich for T = 1/(e^u - 1), u = A ln2 - K ln3, built from
directed integer series and validated by exponentiating back (never a
library log, never a remembered decimal). The tightest margin over the
25 bases is at t = 20 (fractional part 0.970489 < 99/100).

**3. The perturbations are smaller than the margins.** By (G2),
0 < tail < 1/100. By (G3),
corr = 2^{J+K}/Delta <= 2^{A-90}/Delta = 2^{-90}(1 + T)
< 2^{-90} * 2^{75} = 2^{-15} < 1/100 (using T < 2^74); in the
minimal-excess case J = 91 it is below 2^{164-L}(1+T), i.e. beneath
every bit of any finite fixed point.

**4. Conclusion.** x > b_t - corr > n_t + 1/100 - 2^{-15} > n_t and
x < b_t + tail < n_t + 99/100 + 1/100 = n_t + 1. So
n_t < x < n_t + 1 and x is not an integer.

**5. Liveness.**
x - F = T(q^t + sum_{m>=2} 2^{m-1} q^{s_m} - (2^J - 1) q^K)
> T q^26 - 1 > 2^58 by the exact integer inequality
floor(T) 2^26 > (2^58 + 1) 3^26 (margin ratio 1.0291 -- the single
tight inequality on which "beyond L369's slice" rests); and
x < T(1 + 4/9 + 1/100) < (3/2) T < X* by 3(floor(T)+1) < 2 X*. ∎

The exact (G2), before uniform tail budgeting, already forces s_2>=139:
its first term gives 200 T 2^{s_2}<3^{s_2}; the certified floor bounds
satisfy 200 floor(T) 2^138 >= 3^138 and
200 (floor(T)+1) 2^139 < 3^139. Thus s_2<=138 is impossible. The
threshold is attained within Theorem G: take simple levels s_1=2 and
s_2=139, no other prefinal excess, and a_K=L-1. Then J=2, (G1) and
(G3) hold, and (G2) is exactly the certified s_2=139 inequality.
In particular P_2=150 below is a sufficient 90-term budget, not a
necessary threshold.

**The staircase form of (G2).** With
P_i = min{ P : 9000 * 2^{i-1} * 2^P * (floor(T)+1) < 3^P }, each
threshold certifies T * 2^{i-1} q^{P_i} < 1/9000, and the sum over the
at most 90 non-base levels of a J = 91 word is < 90/9000 = 1/100; the
staircase is finite, nondecreasing, P_2 = 150, P_91 = 302, all
<= 400. Hence s_m >= P_m for all m >= 2 implies (G2), and on the
92-block minimal-excess stratum the covered words number at least
25 * C(K - 489, 90) (t in [2,26], s_2 >= 400, block-isolation gaps
>= 2, s_91 <= K - 1) -- a lower bound ~2.5 * 10^1691.

## Corollary G2 (depth 2, outer-box certificate)

A word whose two lowest deviation levels t<t' are both simple has

    x = b_{t,t'} + tail - corr,
    b_{t,t'} = T(1 + q^t + 2q^{t'}),
    tail = T sum_{m>=3} 2^{m-1}q^{s_m},
    corr = T 2^J q^K.

Retaining (G3) gives corr<2^{-15}. The certified census over
2<=t<t'<=400, t<=28 contains 10395 pairs. Every base interval is
decided without straddling an integer; if d_{t,t'} denotes its
certified lower distance from Z, then

    d_{t,t'} > 10^{-4} > 2^{-15}

for all pairs, with the least lower distance at (5,119). Thus the
stated tail condition tail<dist(b_{t,t'},Z) keeps
x=b+tail-corr in the same open unit interval as b: the positive and
negative perturbations are each smaller than the corresponding base
margin. Hence x is nonintegral.

The finite box is not itself a liveness assertion. For every covered
word,

    x-F > floor(T)(q^t+2q^{t'}) - 2^{-15},                 (5)
    x-F < (floor(T)+1)(q^t+2q^{t'}) + 1/2.                (6)

Here (5) drops the positive tail and bounds the correction using
(G3); (6) uses tail<dist(b,Z)<=1/2 and drops the negative correction.
The upper envelope q^t+2q^{t'}<=(7/3)q^t in (6) proves that a live
covered word must have t<=28. The bound t'<=400 is the corollary's
declared finite cut, not a consequence of liveness.

Define LIVE-TESTED and NONLIVE-TESTED by whether the right side of
(5) is >2^58 or the right side of (6) is <=2^58, respectively.
Exact reverse enumeration partitions all 10395 pairs: 9654 are
LIVE-TESTED, 741 are NONLIVE-TESTED, and none is undecided.
In particular (28,400) is NONLIVE-TESTED. These labels have their
literal proved meanings: every covered word at a LIVE-TESTED pair
lies above F+2^58, while every covered word at a NONLIVE-TESTED pair
lies in the cleared bottom slice.

Finally — under the hypothesis J = 91 (the 92-block minimal-excess
word class; for general J the term count 89 must be replaced by a
budget depending on J-2, and the independent verifier's witness
J=1,335,003, s_1=5, s_2=119, s_m=P_m thereafter shows the unfenced
sentence false) —
budgeting each of the 89 remaining terms against the least
certified distance gives the uniform sufficient staircase
P_3=163,...,P_91=313. Therefore every word in the stated outer-box
portion that meets this staircase is excluded, without a conductor
prime or exceptional progressions. ∎

## Kill tests

**Saturation / candidate scaling -- passed by an exact identity.** For
3x + c the closure is x Delta = c S(w), so the base scales to
c T (1 + q^t). At c* = Delta:
b_t(c*) = 3^K (1 + q^t) = 3^K + 2^t 3^{K-t}, an exact integer -- no
unit-interval gap exists and the certificate provably cannot fire at
saturation. At depth 2 the same identity gives
b_{t,t'}(c*) = 3^K + 2^t 3^{K-t} + 2^{t'+1}3^{K-t'}, again an exact
integer. The +1 is consumed at the demand that x = S(w)/Delta be an
integer with the base bounded off Z.

**L5 (real-relaxation barrier).** L5 bars exclusions built solely from
the cycle identity over R, uniformly in k; its row names positional
structure and integrality as reopen conditions. Theorem G is at a
single fixed cell, its deciding step reads the positional data (the
levels s_m against the staircase P_m), and its conclusion is an
integrality statement. Both reopen conditions are consumed.

**L118 (joint-local blindness).** L118(C) demands the closure
congruence be consumed together with the size window. Theorem G
consumes the closure identity x Delta = S(w) itself jointly with the
Archimedean location of b_t.

**L167 (MARF).** No potential, no decrease claim, no adaptive window
schedule; a fixed-cell interval-separation certificate on a
complete-period carry sum is outside the killed class.

**Rename test.** Not the width test (window and floor untouched, no
Theorem 21' inequality); not the floor buy (no starting value
verified); not L369 (disjoint x-range, by step 5); not L371(iv) (its
strip ends near T + 2^{29.96}, inside L369's slice). Honest caveat: it
IS L573's Archimedean half, generalized -- the novelty is the
generalization and the architectural finding, not a second mechanism.

**Falsehood control (non-vacuous).** The certificate, stated exactly
with no thresholds, run over every word of every cell with K <= 8 and
letters <= 6 -- the 2,014,585 words with 2^A - 3^K > 0 (the full cube
has 2,015,538; the 953 nonpositive-Delta words are skipped, where the
certificate's hypotheses are not posed) -- fires on
1003 words and never on a word with integral x. The non-vacuity is
that of the firing count only: the eight positive-Delta words in
this range with integral x are the all-2 words closing at x = 1,
none of which meets the first-letter hypothesis a_1 = 1, so the
zero-false-kill check has no eligible integral input there (both
verification reports under `evidence/verify/` record this). The
inhabited twin cells are untouched: no rotation of the 3x-1 17-cycle
at (7,11), nor (1,2)/(2,1) at x = 5, 7, nor (2) at x = 1, is
certified -- vacuously, since (7,11) and (2,3) have Delta < 0 and the
word (2) has a_1 = 2.

## Subsumption of L573's tail, and where the content lives

Every (SC) word with r >= 150 satisfies the staircase
(max_j (P_{j+2} - 2j) = 150 over the comb levels p_{j+2} = r + jh,
h >= 2), so the conductor prime is uniquely load-bearing on the
44191632 (SC) words with r <= 149 -- by word count, the Archimedean
engine closes almost all of (SC). **By candidate relevance the
architecture inverts
([[theory/g0_cycles/L575_corner_deviation_gap_fence/_index|the repaired L575]]):** a
corner candidate in L229's window satisfies
n+1<2^74<2^A, hence L575's stated fence v_2(n+1)<A; it has
s_2 <= 114 < 139, the exact (G2) threshold, as well as
< 145 <= the tail argument's reach and < 150 <= the uniform
staircase's first step. Thus on the candidate set the prime carries
100% of the content and Theorem G carries none. Both facts are
exact; a reader who keeps only one should keep the second.

## The exact fence on the route

Writing w_low for the truncation of w to its levels below the cut,
b = S(w_low)/Delta and x = S(w)/Delta, so dist(b, Z) and x - b are
both positive multiples of 1/Delta, and x - b >= 1/Delta always. The
certificate is exactly the arithmetic demand

    | S(w_low) mod Delta |  >  S(w) - S(w_low),

the truncated carry sum's residue clearing the truncation error.
Depth-d coverage therefore needs one certified residue per admissible
low pattern -- C(cut, d) of them: 4.0e2, 8.0e4, 1.1e7, 1.1e9, 8.3e10
for d = 1..5 -- while the word count each depth buys shrinks like
K^{-(d-1)}. Word coverage and integer coverage are anticorrelated
along this route, exactly: it empties strata and can never empty the
cell. This is the arithmetic content of the syllable-sieve wall
recorded on
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/recorded_ideation_kills_corner/_index|the
recorded_ideation_kills_corner door]], sharpened: the wall's cost is
not per-word (closed-form strata are free) but the low-pattern count,
which is what the integer metric sees. An instrument indexed by the
window integer n instead of the word's low pattern is the only way to
break the anticorrelation. For a corner-window integer,
n+1<2^74<2^A, so the repaired L575 cell translation applies and the
2-adic index
p_1 = v_2(n Delta - 3^K) = v_2(n + 1) makes that instrument L369's own
floor-adic census -- the pricing of which is
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/window_minimum_sweep/_index|the
window_minimum_sweep lead]].
