---
name: theory/g0_cycles/L11678_isolated_defect_full_divisor_exclusion/_proof
desc: "The period-31202 mechanical paired word with its isolated four-loop defect has a strict full-divisor certificate."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g0_cycles/L11678_isolated_defect_full_divisor_exclusion/_proof

***

Construct the paired loops literally. Their half counts are
(t,R)=(15601,24727), so the full counts are (31202,49454). Exact
period testing gives primitive length 31202. With H=2^R-3^t and
E=2^R+3^t, the literal carries satisfy C(V)-C(U)=2E and

\[
C(U)+C(V)\equiv\frac{32}{27}
 \bigl(C(U')+4C(V')\bigr)\pmod H,
\]

where U',V' rotate their first three letters to the end. The exact gcd
of H with C(U)+C(V) is 1. The complementary factor is retained by the
displayed carry difference; no proper factor of H is substituted.

The full-word certificate does not require passing through a half modulus.
Take F=sum_i[(i,P_i)] in Z[Z^2/Z(31202,49454)] and multiply by
[(1693,2683)]-1. In the window beginning at 15596, exact cancellation
and clearing give

\[
G=6110,\quad L=25092,\quad
\tau=\frac{138781}{15601},\quad B=12266.
\]

The minimum retained exponent is 24718 and the maximum clock is 40688.
The quotient formula has b=1, alpha=0 and beta=6109. Its integer
phase quotient has 15060 bits, its nonzero Nhat has 39788 bits, and
D has 49440 bits. These values are recomputed from the literal word
by the shared evidence entry point; no saved success result is an input.

For any positive D, r=A/K exceeds log_2 3. If a cleared polynomial
has clock span L, transverse width tau=range(a-rk), and coefficient
norm B, each term is at most 2^(rL+tau) in absolute value. Therefore

\[
|\widehat N|\le B2^{rL+\tau}<2^{39793}<2^{49439}\le D.
\]

The complete clearing and strict integer inequalities are checked. The
raw-binomial quotient theorem proves nonvanishing structurally. Since
ordinary admission would give D|Nhat, it is impossible for this word.
This excludes one specified source, not all words in its surrounding family.
