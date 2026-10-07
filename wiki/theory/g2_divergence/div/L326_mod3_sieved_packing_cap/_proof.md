---
name: theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_proof
desc: |
  Proof of L326: the sieve step (one factor <= 10/9, the rest
  dominated by coprime-3 odds m_i >= 3i+1), the integral bracket
  giving the 1/9 log rate, the >= 41 window form, the five
  corollaries, and exact rational certification of every displayed
  constant.
tags: []
sources: []
created: 2026-07-23T23:20:00Z
updated: 2026-10-07T20:21:41Z
---

# theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_proof

***

Throughout, (x_j)_{j<k} are the odd points of a positive T-orbit in
Syracuse form, pairwise distinct, and P_k = prod_{j<k} (1 + 1/(3 x_j)).
All conventions are those of
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]],
whose mod-3 lemma (clause (b): at most one odd point of the orbit --
necessarily the first -- is divisible by 3) is the only imported
result.

## 1. The coprime-3 odd scale

Let m_0 = 1, m_1 = 5, m_2 = 7, m_3 = 11, ... be the increasing list of
all positive odd integers coprime to 3. They are the integers
congruent to 1 or 5 mod 6, so the gaps alternate 4, 2 from m_0 = 1,
and by induction

- m_i = 3i + 1 for even i, m_i = 3i + 2 for odd i; in particular
  **m_i >= 3i + 1 for all i >= 0**.

Similarly let m'_0 = 41, m'_1 = 43, m'_2 = 47, ... list the odd
integers coprime to 3 that are >= 41. Since 41 == 5 and 43 == 1
(mod 6), the gaps alternate 2, 4 from 41, and

- m'_i = 3i + 41 for even i, m'_i = 3i + 40 for odd i; in particular
  **m'_i >= 3i + 40 for all i >= 0**.

## 2. The global cap

**Sieve step.** By the mod-3 lemma at most one of the k values x_j is
divisible by 3; being a positive odd multiple of 3 it is >= 3, so its
factor is <= 1 + 1/(3*3) = 10/9. The remaining >= k-1 values are
pairwise distinct odd integers coprime to 3; sorted increasingly, the
t-th of them is >= m_t (the t-th smallest member of the coprime-3
scale). Since the factor 1 + 1/(3x) is decreasing in x,

ln P_k <= ln(10/9) + sum_{i<k} ln(1 + 1/(3 m_i))
<= ln(10/9) + sum_{i<k} 1/(3(3i+1)),

using ln(1+t) <= t and m_i >= 3i+1. (Extending the sum from k-1 terms
to k terms, and covering the no-3-multiple case where the 10/9 factor
is simply absent, only enlarges the right side.)

**Integral bracket.** The i = 0 term is 1/3; for i >= 1,
1/(3i+1) <= integral over [i-1, i] of dt/(3t+1). Hence

sum_{i<k} 1/(3i+1) <= 1 + integral_0^{k-1} dt/(3t+1)
= 1 + (1/3) ln(3k-2),

and therefore

**ln P_k <= ln(10/9) + (1/3)(1 + (1/3) ln(3k-2))
= ln(10/9) + 1/3 + (1/9) ln(3k-2),**

i.e. P_k <= (10/9) e^{1/3} (3k-2)^{1/9}. QED (global cap)

**Display constant.** e^{1/3} < 1396/1000 = 349/250 iff
e < (349/250)^3 = 42508549/15625000 = 2.72054...; with the certified
rational bracket e < 2232105163/821145600 (partial factorial sum to
12 plus the tail bound sum_{n>=13} 1/n! < 1/(12! * 12); the bracket
is 2.71828182846...) the cube comparison is an exact integer
cross-multiplication. Then (10/9)(1396/1000) = 1745/1125 =
1.55111... < 1552/1000, giving the displayed
P_k < (1552/1000)(3k-2)^{1/9}.

## 3. The window form (>= 41)

Let the window hold O pairwise distinct odd values, all >= 41, at
most one divisible by 3, with dividend Q_w = prod (1 + 1/(3 x)). An
odd multiple of 3 that is >= 41 is >= 45, so its factor is
<= 1 + 1/135 = 136/135. The remaining values are distinct coprime-3
odds >= 41, dominated by the m'_i scale, so as in Section 2

ln Q_w <= ln(136/135) + sum_{i<O} 1/(3(3i+40))
<= ln(136/135) + (1/3)(1/40 + integral_0^{O-1} dt/(3t+40))
= ln(136/135) + 1/120 + (1/9) ln((3O+37)/40),

i.e. **Q_w <= (136/135) e^{1/120} ((3O+37)/40)^{1/9}**. QED (window
form)

## 4. Corollaries

**(i) Renormalized growth.** By L325's identity y_p = x_0 P_p
(clause (c)), on divergent orbits (distinct values)
y_p <= x_0 (10/9) e^{1/3} (3p-2)^{1/9} = O(p^{1/9}).

**(ii) Banking rate.** By L325(c), sum_{j<p} 1/x_j <= (18/5) ln P_p.
With the global cap,

sum_{j<p} 1/x_j <= (18/5)(ln(10/9) + 1/3) + (2/5) ln(3p-2).

For the display: the alternating-series bound
ln(1+t) <= t - t^2/2 + t^3/3 at t = 1/9 gives
ln(10/9) <= 1/9 - 1/162 + 1/2187 = 461/4374, and
(18/5)(461/4374 + 1/3) = (18/5)(1919/4374) = 1919/1215 =
1.57942... < 1581/1000. Hence
**sum_{j<p} 1/x_j < 1581/1000 + (2/5) ln(3p-2)**: any DIV-face
realization must bank its infinite reciprocal sum at rate
<= (2/5) ln forever.

**(iii) Corridor exponent 8/9.** Let p >= 2. The p distinct odd
values contain >= p-1 coprime-3 odds, whose largest is >= m_{p-2} >=
3p-5; hence max_{j<p} x_j >= 3p-5. At an argmax time j the clock
ratio satisfies R_j = x_j / y_j (L325's conventions y_j = x_j/R_j),
and y_j = x_0 P_j <= x_0 (10/9) e^{1/3} (3p-2)^{1/9} for every
j < p by the global cap and monotonicity of P. Therefore

max_{j<p} R_j >= (3p-5) / (x_0 (10/9) e^{1/3} (3p-2)^{1/9}),

which grows like a constant times p^{8/9}/x_0; numerically the
constant tends to 3^{8/9}/((10/9) e^{1/3}) = 1.713... > 1.7, giving
the display max R_j > 1.7 p^{8/9}/x_0 for all large p.

**(iv) Ninth-power peak law.** Let a window have all odd values
>= 41, at most one divisible by 3, dividend Q_w >= r, and peak
M = max value. All values lie among the odd integers of [41, M] with
at most one 3-multiple, so the count obeys **O <= (M-32)/3**: the
coprime-3 odds in [41, M] are the integers == 1 or 5 (mod 6) there,
numbering floor((M-43)/6) + floor((M-41)/6) + 2 <= (M-35)/3 for odd
M >= 43, and adding the single possible 3-multiple gives
O <= (M-35)/3 + 1 = (M-32)/3 (checked exhaustively for all odd M in
the evidence; at M = 41 the count is 1 <= 3). Then
3O + 37 <= M + 5, and the window form gives

r^9 <= Q_w^9 <= (136/135)^9 e^{3/40} (M+5)/40,

i.e. **M >= 40 (135/136)^9 e^{-3/40} r^9 - 5**. For the display
constant: e^{3/40} < 1078/1000 = 539/500 iff e^3 < (539/500)^40,
an exact integer comparison against the cubed rational e-bracket
(e^{3/40} = 1.0778841... -- the comparison is tight; the looser
bracket 1079/1000 does NOT support the display). Then
40 (135/136)^9 (1000/1078) = 34.72... >= 347/10, giving
**M >= (347/10) r^9 - 5**. Exact extremal exhibit: accumulating
factors over the sieved scale 45, m'_0, m'_1, ... (the value-minimal
admissible window), the first peak reaching dividend 2 is
**M = 18775**; over the unsieved odd scale 41, 43, 45, ... it is
2571 -- a 7.3x lift, and 18775 is within 5.7 percent of the law's
floor (347/10) 2^9 - 5 = 17761.4.

**(v) Doubling price and the orbit-realizability cap.** Monotone
accumulation over the value-minimal admissible multiset (one
3-multiple, 45, plus the coprime-3 odds >= 41 in increasing order)
reaches dividend 2 first at exactly **O* = 6247** values; without the
3-multiple (coprime-3 odds >= 41 only) at exactly **6676**. Any
window of fewer distinct odd values >= 41 with at most one 3-multiple
has dividend < 2, because its value multiset is dominated by the
extremal one. Against this, the unsieved packing over ALL odds >= 41
reaches dividend 2 at 1266 values -- a 4.93x price lift from the
sieve. SEPARATELY: the extremal admissible packing of exactly 1266
values has dividend 1.67637... <= 1687/1000 < 2 (exact rational
computation, reproduced in the evidence), so **1266
orbit-realizable values >= 41 never reach dividend 2**: the unsieved
packing price is unreachable by actual orbit windows. (Orbit windows
away from the first odd point have NO 3-multiple by the mod-3 lemma,
so their price is the larger 6676; the 6247 form covers windows
containing the first odd point.)

## 5. Certification inventory

Every displayed constant reduces to one of these exact rational
facts, each an integer cross-multiplication (machine-checked in
[evidence/](evidence/)):

1. e-bracket: e < 2232105163/821145600 (partial factorial sum to 12
   + tail 1/(12! * 12)); also e > the partial sum, used nowhere.
2. e^{1/3} < 1396/1000: cube comparison against (1).
3. (10/9)(1396/1000) < 1552/1000.
4. e^{3/40} < 1078/1000: 40th-power comparison of e^3 (cube of (1))
   against (539/500)^40.
5. ln(10/9) <= 461/4374 (alternating series, t = 1/9) and
   (18/5)(461/4374 + 1/3) < 1581/1000.
6. 40 (135/136)^9 (1000/1078) >= 347/10.
7. m_i >= 3i+1, m'_i >= 3i+40 (closed forms in Section 1).
8. The extremal minima 1266 / 6247 / 6676 / 2571 / 18775 and the
   1266-value dividend cap <= 1687/1000: monotone accumulation over
   the respective scales, exact Fractions.
