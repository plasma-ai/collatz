---
name: theory/g0_cycles/L2550_spaced_conductor_terminal/_proof
desc: "Exact host counts and lifted prime orders exclude conductor-divisor and bounded-degree descents."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2550_spaced_conductor_terminal/_proof

***

Write c(y) for the common reduced odd denominator of a rational cycle.
Every odd-step word of counts (k,a) has c(y) dividing 2^a-3^k, which is
coprime to six. The numerator rotation identities give equal reduced
conductor at every phase.

## Source and conductor-divisor exclusion

The displayed upper mechanical word has determinant and conductor
D=1738366812781=39409*44110909. Its minimum numerator, maximum numerator,
and smallest sorted gap numerator, all over D, are respectively

    490121922519007, 957367052583053, 11888133931008.

Exact reconstruction checks all 29 distinct odd numerators, their literal
edges and seam, primality of the two factors, and gcd(N_0,D)=1. These data
prove the stated spacing and primitive period.

If c(y)|D, write its odd phases Y_i/D with positive odd integers Y_i. The
literal product identity gives

    3^k < 2^a = product_i (3+D/Y_i) <= (3+D)^k.

For 1<=k<=29, exact enumeration of these finite bounds finds only the
following pairs at which a prime of D divides 2^a-3^k:

| prime | k | a |
|---|---:|---:|
| 39409 | 9 | 354 |
| 39409 | 18 | 708 |
| 39409 | 27 | 1062 |
| 39409 | 29 | 46 |
| 44110909 | 29 | 46 |

At the first three pairs, some Y_i<=D/(2^(354/9)-3)<3; the exact inequality
is 2^354*3^9>(D+9)^9. The odd minimum must be one. The retained checker
iterates Y -> oddpart(3Y+D) from one and finds no return in 27 steps.
At (29,46),
[[theory/g0_cycles/L2549_balanced_word_minimax/_index|the minimax theorem]]
excludes a smaller maximum among all words of those counts.

For c(y)=1, let a0=bit_length(3^k). For every 1<=k<=29 the exact inequality

    2^a0 * 387^k > (3*387+1)^k

forces the odd cycle minimum below 387. All odd integers 1 through 385 are
checked to reach one. This excludes a nontrivial ordinary cycle in this
period range. These cases exhaust all lower primitive ranks. The proof
compares primitive targets to the original 29-phase source.

## Polynomial conductor and prime-square thresholds

Source phases lie in D^(-1) Z. A degree-d polynomial with dyadic integer
coefficients evaluates into D^(-d) Z[1/2]. If its value is a cyclic phase,
its odd denominator therefore divides D^d. For d=0 the conductor is one.

Put p=39409 and q=44110909. The verified orders and nonzero order lifts are

| prime ell | r=ord_ell(2) | (2^r-1)/ell modulo ell |
|---|---:|---:|
| p | 9852 | 37114 |
| q | 44110908 | 20713313 |

The nonzero lift implies ord_(ell^2)(2)=r*ell by binomial expansion modulo
ell^2. For every 1<=k<=29 and each ell, the checker finds and verifies
0<=a1<r with 2^a1=3^k modulo ell. Put

    3^k*2^(-a1) = 1+ell*mu (mod ell^2),
    lambda = (2^r-1)/ell (mod ell),
    t = mu/lambda (mod ell), 0<=t<ell,
    a2 = a1+r*t.

This is the unique exponent residue modulo r*ell giving square divisibility.
Every a2 is positive; thus it is the least positive such exponent. The exact
minimum of a2/k over all 58 cases is 4226000. Consequently a squared prime
p or q in a target conductor with k<=29 forces a/k>=4226000.

If a cyclic polynomial output has conductor dividing D^d but not D, it has
such a squared prime. Positivity and the literal return identity also give

    2^a <= (3+D^d)^k <= (D+3)^(d*k) < 2^(41*d*k),

because D+3<2^41. Hence a/k<41*d. This contradicts the square-host lower
bound whenever d<=floor(4226000/41)=103073. If the conductor divides D,
the preceding exclusion already applies. This proves the polynomial clause.

The finite order, congruence and comparison checks use exact integers.
Discrete logarithms are checked against their defining equations and complete
order intervals. The cyclic discrepancy proof, conductor intersection and
inequalities supply the universal deductions; finite tests do not replace them.
There is no assertion about arbitrary polynomial degree or about an
ordinary-only selector, whose input conductor would be one.
