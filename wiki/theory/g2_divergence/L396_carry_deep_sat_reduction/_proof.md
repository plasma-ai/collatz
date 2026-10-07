---
name: theory/g2_divergence/L396_carry_deep_sat_reduction/_proof
desc: |
  Proof of L396's asserted part: the depth split is exhaustive by
  propositional logic, and (F1) ramp density follows from L325's
  W-tame definition (finitely many 0-tame odd-point arrivals from
  x_0's time, so R_p > 1 eventually) and the count e_p >= 2p - n1_p.
tags: []
sources: []
created: 2026-10-07T21:51:13Z
updated: 2026-10-07T22:06:45Z
---

# theory/g2_divergence/L396_carry_deep_sat_reduction/_proof

[[theory/g2_divergence/L396_carry_deep_sat_reduction/_index|..]]

***

Notation is that of
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]]:
T(x) = (3x+1)/2 for odd x and x/2 for even x on Z_{>=1}; the odd
points of a positive T-orbit are its successive odd values
x_0, x_1, ..., with x_{j+1} = (3x_j + 1)/2^{v_j}, e_p = sum_{j<p} v_j
and R_p = 3^p/2^{e_p}. On the T-clock, for a base time s_0 < k,
N = k - s_0, O_k is the number of odd steps in [s_0, k), and k is
W-tame iff 3^{O_k} <= 2^{N+W}. A CARRY realization is a divergent
positive T-orbit with, for every W, only finitely many W-tame times.
The one premise consumed is this definition from L325(e); none of
L325's conclusions is used.

## The depth split

Whatever nonnegative integer depth is attached to each time of an
orbit, the depths of a given CARRY realization are either unbounded
or all <= D for some D; so the realization is a CARRY-DEEP
realization or a CARRY-SAT(D) realization, and if neither kind
exists, no CARRY realization exists. This is propositional logic and
asserts nothing about either branch. QED (depth split)

## (F1) ramp density

**The base time is immaterial.** Let b < a be two base times and,
for k > a, write O^b_k, N^b and O^a_k, N^a for the counts from each
base; with n = a - b and o the number of odd steps in [b, a),
0 <= o <= n, we have O^b_k = o + O^a_k and N^b = n + N^a. If k is
W-tame from a, then
3^{O^b_k} = 3^o 3^{O^a_k} <= 2^{2o} 2^{N^a + W} = 2^{N^b + W + 2o - n},
so k is (W + 2o - n)-tame from b. If k is W-tame from b, then
3^{O^a_k} <= 3^{O^b_k} <= 2^{N^b + W} = 2^{N^a + W + n}, so k is
(W + n)-tame from a. W-tameness is monotone in W, and only finitely
many k lie at or below a, so "finitely many W-tame times for every
W" holds from one base exactly when it holds from the other. If W
ranges over positive integers only, a 0-tame time is 1-tame, so
finitely many 1-tame times gives finitely many 0-tame times. Fix
then a CARRY realization and take the base s_0 = t_0, the T-clock
time of x_0; it has only finitely many 0-tame times from t_0.

**Odd points exist forever.** A divergent orbit has infinitely many
odd values: past its last odd value it would only halve, hence
decrease, and stay bounded. So x_p and v_p >= 1 exist for every p.

**Arrival times.** From x_j the orbit takes one odd step to
(3x_j + 1)/2 and then v_j - 1 even steps (halvings), reaching the odd
value x_{j+1}. So x_p is reached at time k_p = t_0 + e_p, the window
[t_0, k_p) has N = e_p, and its odd steps are those at x_0, ...,
x_{p-1}, so O_{k_p} = p. Hence, for p >= 1,

    k_p is 0-tame  iff  3^p <= 2^{e_p}  iff  R_p <= 1.

**R_p > 1 eventually.** Since every v_j >= 1, e_p is strictly
increasing, so the times k_p (p >= 1) are distinct and all exceed
t_0. Only finitely many of them are 0-tame, so there is p_0 >= 1 with
R_p > 1, that is 2^{e_p} < 3^p, that is e_p < p log2 3, for every
p >= p_0.

**The count.** Let n1_p = #{j < p : v_j = 1}. Every other j < p has
v_j >= 2, so

    e_p = sum_{j<p} v_j >= n1_p + 2(p - n1_p) = 2p - n1_p.

**Conclusion.** For p >= p_0, 2p - n1_p <= e_p < p log2 3, so

    n1_p/p > 2 - log2 3 (about 0.415).

In particular n1_p/p >= 2 - log2 3 at all large p, a fortiori
cofinally. QED (F1)

The open part of the statement ((F2), (F3), the survivor-class
reading and the census value D(6) = 6) is not proved here.
