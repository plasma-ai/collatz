---
name: theory/g2_divergence/L4694_word_determined_original_acquisition/_proof
title: Inverse integrality and payment of the original cylinder
desc: The coefficient's ternary valuation fixes inverse integrality, while a decreasing exact size ratio proves payment on the complete entrance cylinder.
tags: []
sources: []
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:40:00Z
---

# Inverse integrality and payment of the original cylinder

***

For a word w define E(empty)=0 and

    E(w epsilon)=3^epsilon E(w)+(1-epsilon)2^|w|.
    F_w(z)+1=(3^O(w)(z+1)+E(w))/2^|w|.

This follows from the shifted one-step identity
2(Tz+1)=3^epsilon(z+1)+(1-epsilon).

## The integrality horizon

Start with the positive integer target g(T^t n) from the statement.
Inverse even and odd steps are z -> 2z and z -> (2z-1)/3.
Starting with an integer, their rational denominators can only involve
three. After j odd inverse steps, the coefficient of n+1 is

    (A/2^k) 3^(o-j) 2^e

for an integer e determined by the intervening inverse steps. For
j<=o+v3(A) this coefficient is 3-integral. The intermediate point is
therefore 3-integral exactly when its constant term is 3-integral,
independently of n. Applying this at every inverse step proves the
all-or-none dichotomy. The formula for m+1 follows by multiplying the
homogeneous factors through the full inverse word.

If an odd inverse z'=(2z-1)/3 is an integer, then 3z'+1=2z is even,
so z' is odd and T(z')=z. Doubling produces an even preimage. Every
legal integer inverse of a positive integer is positive. Thus no formal
word is substituted for an actual forward orbit.

This is an integrality statement only. For example take u=11, v=110,
g(x)+1=(x+1)/2-4 and n=7 modulo8. The inverse source is m=n-4.
The literal words and positivity hold throughout this cylinder, but

| n | m | J9(n) | J9(m) |
| --- | --- | --- | --- |
| 7 | 3 | 8 | 4 |
| 15 | 11 | 16 | 78732 |
| 23 | 19 | 157464 | 7812500 |

Even the subcylinder n=7 modulo16 has fixed input depth three and changes
from paid to unpaid. Its size ratio increases with n. A least-member
price check needs its own monotonicity and depth hypotheses. Beyond the
horizon, the one-odd inverse of target n already depends on n modulo3.

## The complete P entrance

Let I=110, P=11110110111011011110 and v=1111101110. Direct binary
division gives the P I^6 cylinder and the source progression

    n=239810488431+2^38 j,                         j>=0,
    m=315606836895+(1379997*2^18)j
     =(1379997n+696813)/2^20,
    1379997=631*3^7.

The least residues have words P I^6 and v. Their progression steps
preserve respectively all 38 and all 10 bits. In particular both are
positive integers, d(n)=4 and d(m)=5. Affine composition gives

    F_v((1379997n+696813)/2^20)=631(F_P(n)+5)/1024-5.

Both coefficients agree, so this is the claimed identity between the
actual endpoints at clocks 10 and 20. The inverse uses eight odd
letters, below the fifteen-odd-letter input horizon.

Furthermore

    (m+1)/(n+1)=(1379997+365392/(n+1))/2^20.

The ratio decreases with n and is less than 131607/100000 at the least
member. Consequently

    J9(m)/J9(n) < (131607/100000)^9 / 256 < 463/10000.

These strict comparisons are integer power comparisons. Since 2^38 is
coprime to 81, this same progression covers every class modulo81, with
no hidden ternary restriction.

## Continuation and scope

For Q=P W8 W8, where W_r=I^r0, the Q I^6 cylinder is contained in the
P I^6 cylinder. The same source follows a further fifty bits

    11011011011011110101110011100101101101111010111001

and satisfies T^60(m)=1893(T^70(n)+5)/1024-13. This is an endpoint of
the same excursion graph, with no new original or price.

If the entire future after P is in the stated U(r,e) language, the
endpoint T^10(m)=631(T^20(n)+5)/1024-5 satisfies
[[theory/g2_divergence/L4689_paid_excursion_atlases/_index|L4689's complete depth-four excursion theorem]].
It bounds every output odd run by five and transfers divergence.
Thus every subsequent full D is at most 15. A finite prefix changes
neither divergence nor H2. The source contradicts a J9-minimum in
DIV intersect H2 under this whole-language hypothesis only.

The proof uses one ordinary positive original to make every inverse
point integral and positive. The finite-word identity changes for both
3x-1 and 5x+1; the general integrality argument alone makes no assertion
of descent or divergence for either map. The native signed deposit has
opposite sign, and the quinary homogeneous factor differs. No control
cycle is excluded. All conclusions here are author-recorded.
