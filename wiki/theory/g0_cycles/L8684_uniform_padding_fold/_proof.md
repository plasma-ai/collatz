---
name: theory/g0_cycles/L8684_uniform_padding_fold/_proof
desc: "One affine chart folds every padding of the actual four-step return, with an exact exceptional factor at 43."
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:30:00Z
---

# theory/g0_cycles/L8684_uniform_padding_fold/_proof

Write $T_e(x)=(3x+1)/2^e$, and read every word in temporal order.
The actual $R_B$ path has states $(1,-1),(3,-1),(2,1),(3,3),(1,-1)$,
physical exponent pairs $(3,1),(1,2),(2,1),(1,5)$, with only the final
edge exchanging sheets. Its oriented map is $(81X+83)/256$.
Prepending $a$ loops $L(X)=(3X+1)/2$ gives the stated $P_a$.
The source hypothesis requires this matching on the original shared values;
a formal list of affine maps alone does not supply it.

For $H=(40X-3)/43$, the conjugated numerator is

$$\frac{40}{43}(3^{a+4}+2^{a+1})
 -\frac3{43}(2^{a+8}-3^{a+4})=3^{a+4}-2^{a+4}.$$

This is exactly the numerator of $(1^{a+3},5)$, which has length $a+4$
and exponent sum $a+8$. Both coefficients therefore agree in
$HP_a=T_{(1^{a+3},5)}H$. One common chart joins any cyclic concatenation.

Transporting $X+1$ across a block injects $258\,2^a$. Consequently

$$C+D=258J,\qquad
J=\sum_{i=0}^{N-1}
3^{\sum_{j>i}(a_j+4)}2^{\sum_{j<i}(a_j+8)+a_i}.$$

The target numerator is $(40C-3D)/43=240J-D$.
Since $D$ is prime to six, source integrality is precisely $D\mid43J$.
Away from 43 this already supplies all target prime powers.
If $b=v_{43}(D)>0$, the source requires $v_{43}(J)\ge b-1$
and the target requires $v_{43}(J)\ge b$. Thus the exact omitted
branch is $v_{43}(J)=b-1$, not an unspecified radical exception.
Equivalently $43\nmid X+1$ on this branch. The congruence of $X+1$
propagates because $P_a(X)+1$ has nonzero linear coefficient modulo 43.

If $43\nmid D$, the target anchor is both in $43^{-1}\mathbb Z$
and has reduced denominator dividing $D$, so is integral. The same
holds directly if $43\mid X+1$. Intermediate target values are dyadic
rationals; their reduced denominators also divide the odd number $D$,
so they are ordinary integers. Positivity follows along the literal
word and $H(X)>1$ for $X\ge5$. The closed integer word has odd values:
$3y_i+1=2^{e_i}y_{i+1}$ implies oddness at every cyclic index. Hence the
exponents are its exact valuations. The target's least period is at
most $k$, strictly below the source's assumed least period $2k$.
This is the strict-period conclusion of
[[theory/g0_cycles/L8678_localized_return_descent/_index|the closed descent consumer]]
after the possible factor 43 has been removed.

Finally $2=3^{27}\pmod{43}$ and $3$ has order 42. Thus
$43\mid D$ iff $27(8N+A)-(4N+A)=212N+26A$ is divisible by 42,
equivalently $A=8N\pmod{21}$.

This theorem does not supply an actual $R_B$ transversal for an arbitrary
integer cycle. A rational source can lie in the omitted valuation branch;
[[research/g0_cycles/shared_integer_values/closed_padding_folds/limits|the exact resonant controls]]
show why clearing its denominator is not a unit-forcing argument.
