---
name: theory/g2_divergence/b2/L32_class_a_statistics/_proof
title: Proof of L32 (class-A statistics)
desc: |
  Proof of L32 (class-A statistics): three non-rational inputs
  (3^200 < 2^317, e > 2, e^4 < 64), an elementary
  exponential-moment bound on heavy itinerary words, iterated
  branch geometry, and two counting passes -- fixed depth for the
  Terras-type rate exp(-k/200), depth k* ~ 0.35 log2 N for the
  Korec-type dip below s^0.97, with explicit thresholds N1 = 2^73
  and N2(C1).
tags: []
sources: []
created: 2026-07-23T20:10:07Z
updated: 2026-07-23T20:36:25Z
---

# Proof of L32 (class-A statistics)

***

Throughout, S = (X, T, s, pi) is a (2,3) parity system with constants
(C0, C1, C2) as in the statement, and we write a(w) := #{i : w_i = 1}
for the number of 1s in a word w in {0,1}^k. Fix once and for all

- gamma := 11/20 and
- lambda := 3^gamma / 2.

## Fact 0 (non-rational inputs -- all of them)

The proof uses exactly three non-rational facts; every other exponent
comparison below is rational arithmetic.

- **(0a)** log2(3) < 317/200, equivalently 3^200 < 2^317 -- an exact
  integer inequality (machine-certified in `evidence/main.py`).
- **(0b)** log2(e) > 1, equivalently e > 2 -- elementary
  (e = sum 1/k! >= 1 + 1 + 1/2 > 2); used once, in Part (ii)'s final
  display.
- **(0c)** e^4 < 64, equivalently ln(64) > 4 -- from the factorial-tail
  sandwich e < 2.71828183 (machine-certified), since
  2.71828183^4 < 64; used once, in Part (ii)'s explicit-threshold
  remark.

## Fact 1 (contraction rate)

log2(lambda) = gamma log2(3) - 1 < (11/20)(317/200) - 1
= 3487/4000 - 1 = -513/4000 < -1/8 (since 513 * 8 = 4104 > 4000).
Hence lambda < 2^(-1/8) < 1, and for every word w in {0,1}^k with
a(w) <= gamma k:

3^(a(w)) / 2^k <= 3^(gamma k) / 2^k = lambda^k <= 2^(-k/8).

## Fact 2 (few heavy words)

Call w in {0,1}^k **heavy** if a(w) >= gamma k = (0.55) k. Then for
every k >= 1:

#{w in {0,1}^k : w heavy} <= 2^k exp(-k/200).

*Proof (elementary exponential-moment argument; no literature input).*
Map each word w to S(w) := 2 a(w) - k in {-k, ..., k}; heavy means
S(w) >= k/10. For any t > 0, every heavy word satisfies
exp(t(S(w) - k/10)) >= 1, so

#heavy <= sum over ALL w in {0,1}^k of exp(t(S(w) - k/10))
= exp(-tk/10) (e^t + e^(-t))^k = 2^k exp(-tk/10) (cosh t)^k,

where the middle equality is the factorization of the sum over the k
independent bits (each bit contributes e^t if it is a 1, e^(-t) if a
0). Now cosh t <= exp(t^2 / 2) termwise: the power series are
cosh t = sum_m t^(2m) / (2m)! and exp(t^2/2) = sum_m t^(2m) / (2^m m!),
and (2m)! >= 2^m m! because the ratio (m+1)(m+2)...(2m) has m factors,
each >= 2. Taking t = 1/10, the per-step exponent is
t^2/2 - t/10 = 1/200 - 1/100 = -1/200, so
#heavy <= 2^k exp(-k/200), for every k >= 1. QED Fact 2.

(The true exponent is the binomial rate
D(11/20 || 1/2) = 0.0050084... > 1/200, so the room above 1/200 is
thin but real; `evidence/main.py` certifies the count bound itself by
exact integers for a sweep of depths.)

## Fact 3 (iterated branch geometry)

For every x in X and k >= 1:

s(T^k x) <= (3^a / 2^k) s(x) + D_k, where a := a(V_k(x)) and
D_k := C1 k (3/2)^k.

*Proof.* By Ax2, s(Tx) <= m(x) s(x) + C1 with m(x) = 3/2 if
pi(x) = 1 and m(x) = 1/2 if pi(x) = 0. Unrolling k steps,

s(T^k x) <= (prod_{i<k} m_i) s(x) + C1 sum_{i<k} (prod_{i<j<k} m_j),

where m_i is the multiplier at step i. The full product is
(3/2)^a (1/2)^(k-a) = 3^a / 2^k; each suffix product is at most
(3/2)^(k-1-i) <= (3/2)^k, and there are k summands. QED Fact 3.

## Part (i): Terras-type finite stopping at rate exp(-k/200)

Fix k >= 1 and set R_k := ceil( D_k / (1 - lambda^k) ), finite since
lambda < 1.

**Covering claim.** {x : sigma(x) > k} is contained in
{x : V_k(x) heavy} UNION {x : s(x) <= R_k}.

Indeed, call V_k(x) **light** when a(V_k(x)) <= gamma k. If V_k(x) is
light and s(x) > R_k, then by Facts 1 and 3

s(T^k x) <= lambda^k s(x) + D_k < lambda^k s(x) + (1 - lambda^k) s(x)
= s(x),

using D_k <= (1 - lambda^k) R_k < (1 - lambda^k) s(x); so
sigma(x) <= k. Contrapositive: sigma(x) > k forces V_k(x) non-light or
s(x) <= R_k, and every non-light word (a > gamma k) is heavy
(a >= gamma k).

(Boundary note: "light" and "heavy" overlap at a = gamma k exactly,
which occurs only when 20 | k. The covering needs only that every
non-light word is heavy -- true as stated -- and Facts 1 and 2 are both
valid at equality, so the overlap is harmless: no disjointness is used
anywhere, and a doubly-covered word only wastes bound mass.)

**Counting.** Take any N >= 4^k, so Ax3's depth range covers k. Then:

- heavy-itinerary mass: sum over heavy w of count(w, N)
  <= (#heavy words)(N 2^(-k) + C2 N^(1/2))
  <= exp(-k/200) N + 2^k exp(-k/200) C2 N^(1/2), by Fact 2 and Ax3;
- small-size mass: #{x : s(x) <= R_k} <= R_k + C0 R_k^(1/2) by Ax1 --
  a constant depending only on k, C0, C1.

Divide by N and let N -> infinity with k fixed: the N^(1/2) term and
the constant vanish, giving dbar({sigma > k}) <= exp(-k/200).

Since {sigma = infinity} is contained in {sigma > k} for every k,
dbar({sigma = infinity}) <= inf_k exp(-k/200) = 0. By Ax1 the whole
space has density 1 along the size filtration, so the complement
{sigma < infinity} has natural density 1. QED (i).

## Part (ii): Korec-type a.e. dip below s^0.97

Fix theta = 0.97. For N >= 16 set k* = k*(N) := ceil((7/20) log2 N).
Then k* <= (1/2) log2 N once 0.15 log2 N >= 1, i.e. for all N >= 2^7,
so Ax3 applies at depth k*.

Take any x in the shell N^(1/2) < s(x) <= N whose itinerary V_{k*}(x)
is light. By Facts 1 and 3:

s(T^{k*} x) <= 2^(-k*/8) s(x) + C1 k* (3/2)^{k*}.

We bound each term by (1/2) s(x)^theta.

**First term (strict, with explicit threshold N1 = 2^73).** From
k* >= (7/20) log2 N we get 2^(-k*/8) <= N^(-7/160). Since s(x) <= N,
s(x)^(theta - 1) = s(x)^(-3/100) >= N^(-3/100). The exponent gap is
7/160 - 3/100 = 35/800 - 24/800 = 11/800, so
2^(-k*/8) s(x) <= N^(-11/800) s(x)^theta, and the factor N^(-11/800)
is < 1/2 as soon as N^11 > 2^800. At N1 := 2^73 this reads
2^803 > 2^800 -- strict. So for N >= N1, the first term is
STRICTLY less than (1/2) s(x)^theta.

**Second term (explicit threshold N2 = N2(C1)).** The ceiling gives
k* <= (7/20) log2 N + 1, so by (0a)
(log2(3/2) = log2(3) - 1 < 117/200):

(3/2)^{k*} <= 2^{k* (117/200)} <= 2^{117/200} N^{(7/20)(117/200)}
<= 2 N^{819/4000},

and k* <= log2(2N). Hence
C1 k* (3/2)^{k*} <= 2 C1 log2(2N) N^{819/4000}. Against
s(x)^theta > N^{theta/2} = N^{0.485} = N^{1940/4000} on the shell, the
required inequality 2 C1 log2(2N) N^{819/4000} <= (1/2) N^{1940/4000}
is exactly log2(2N) <= N^{1121/4000} / (4 C1). Since
log2(2N) N^{-1121/4000} -> 0, such an N2 exists; explicitly, ANY
N2 >= 32 satisfying log2(2 N2) <= N2^{1121/4000} / (4 C1) works,
because t(N) := log2(2N) N^{-1121/4000} is decreasing on N >= 32: its
logarithmic derivative is negative once (1121/4000) ln(2N) > 1, and at
N >= 32, ln(2N) >= ln(64) > 4 by (0c), with
(1121/4000) * 4 = 4484/4000 > 1. (No absorption of the ceiling factor
into the exponent slack is attempted -- with slack 1/4000 alone that
would need N >= 2^2340; the explicit-factor form avoids it.)

**The dip.** For N >= N0 := max(N1, N2): every x in the shell
N^(1/2) < s(x) <= N with light k*-itinerary has
s(T^{k*} x) < s(x)^theta (the first bound strict, the second <=;
their sum is < s(x)^theta), hence x is NOT in E. So E-points of size
<= N are either small (s <= N^(1/2)) or heavy at depth k*:

#(E cap {s <= N}) <= #{s <= N^(1/2)} + (heavy mass at depth k*)
<= (N^(1/2) + C0 N^(1/4)) + exp(-k*/200) N + 2^{k*} exp(-k*/200) C2 N^(1/2),

by Ax1 on the small ball and Fact 2 + Ax3 on the heavy mass.

**Exponent bookkeeping (rational, via (0b)).** From
k* >= (7/20) log2 N: exp(-k*/200) <= exp(-(7/4000) log2 N)
= N^(-(7/4000) log2 e) <= N^(-7/4000), since log2(e) > 1. And
2^{k*} <= 2 N^{7/20}. Dropping exp(-k*/200) <= 1 in the last term:

#(E cap {s <= N}) <= N^(1/2) + C0 N^(1/4) + N^(1 - 7/4000)
+ 2 C2 N^(7/20 + 1/2).

All four exponents are < 1 (the largest is 1 - 7/4000 = 0.99825), so
#(E cap {s <= N}) / N -> 0, i.e. E has natural density 0. QED (ii).

## Remarks

- **Where Ax3's depth restriction is load-bearing.** Part (i) uses Ax3
  only at fixed depth; part (ii) at depth k* ~ 0.35 log2 N, inside the
  (1/2) log2 N range with room to spare. The restriction is what kills
  the strongest attack on the theorem: a member trying to allocate the
  full C2 N^(1/2) slack to every heavy word gains only
  o(N) at fixed depth, and at depth k* the allocation is capped by
  2^{k*} <= 2 N^{7/20}, giving slack mass <= 2 C2 N^{0.85} = o(N). See
  the walled door `doors/c2_slack_allocation/`.
- **Constants are not optimized.** exp(-k/200) can be pushed toward the
  binomial rate D(11/20 || 1/2) ~ 0.0050084, gamma toward 1/2 (with
  theta correspondingly closer to log 3 / log 4 ~ 0.7924), and theta
  = 0.97 is far from sharp. The claim's content is that the axioms
  suffice for statements of this shape, not the constants; sharpening
  is the dormant door `doors/sharper_constants/`.
- **sigma dips below the start size, not to a fixed target.** sigma is
  the size-stopping time (first k with s(T^k x) < s(x)); nothing here
  concerns reaching a fixed point or cycle, and the exceptional
  (density-0) sets are exactly where the area's witnesses put their
  planted structure.
