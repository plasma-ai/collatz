---
name: theory/g0_cycles/L2673_balance_shape_limits/_proof
desc: "Exact prefix-width identity, the rational small-slack counterexample, and unbounded spread without adjacent ones."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2673_balance_shape_limits/_proof

***

For a positive rational unit-forcing cycle define

```text
C_i=sum_(j<i) log2(1+1/(3x_j)).
```

Summing the exact rows gives

```text
S_i-i log2(3)=C_i-log2(x_i/x_0),
C_K=A-K log2(3)>0.
```

For i<j, the difference between C_j-jC_K/K and C_i-iC_K/K
lies between -(j-i)C_K/K and C_K-(j-i)C_K/K. Its absolute
value is at most C_K. Thus the range of C_i-iC_K/K is at most
C_K, while log2(x_i/x_0) has range log2(M/m). Consequently

```text
range(S_i-iA/K) <= log2(M/m)+C_K
                <= log2(M/m)+K/(3m ln2)=B.
```

If the exact range of H_i=S_i-iA/K is below one, put theta=max H_i.
Then 0<=theta-H_i<1, so S_i=floor(iA/K+theta). Include i=0 and
i=K, where H_i=0; hence 0<=theta<1 and the endpoint normalization
holds. This proves the strict-width statement without an integrality
hypothesis on x.

For the displayed (306,485) counterexample, set S_i=floor(485i/306)
for 0<=i<=306 and add one at the eight stated indices. The resulting
positive binary word e has primitive period 306. Its exact rational
states are

```text
x_i=R_rot_i(e)(3)/(2^485-3^306),
R_w(Y)=sum_j 2^(prefix_j(w)) Y^(305-j).
```

The executable certificate reconstructs every state, checks every row
and verifies m>3. Every mechanical intercept is represented by

```text
v_i(h)=floor(((i+1)485+h)/306)-floor((485i+h)/306),
0<=h<306.
```

Their minimum Hamming distance from e is exactly fourteen. The program
uses only exact integer and rational arithmetic to verify

```text
(M/m)^100 < 2^109,       100K < 2m.
```

The first gives log2(M/m)<109/100. The elementary inequality
ln2>2/3 gives K/(3m ln2)<K/(2m)<1/100, proving B<11/10.
For example, ln2>2/3 follows by integrating the strictly convex
function 1/x on [1,2] and comparing with its midpoint value 2/3.
The diagnostic decimal B is approximately 1.04456; that decimal is
not used in the proof. The state denominators are not all one, so
this is a rational counterexample to the geometric inference.

Finally, let e=(12)^n 2^t with t as in the statement. Such a t exists
because increasing it multiplies 2^(3n+2t)/3^(2n+t) by 4/3.
The determinant is positive, so the carry formula gives positive
rational states and exact cyclic rows. There are no adjacent ones,
including across the closing boundary. Each 12 block maps x to
(9x+5)/8, and therefore

```text
x_(2n)=(9/8)^n(x_0+5)-5 > (9/8)^n x_0.
```

The full spread is at least x_(2n)/x_0, so it is unbounded while
the longest consecutive-one core is one. The replay checks n=4,16,64;
the formula proves the assertion for every n>=1. Clearing the common
odd denominator gives changed-forcing integer cycles, which supplies
no ordinary-integer counterexample.
