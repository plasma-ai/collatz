---
name: theory/g1_tower/L3182_coordinate_lift_parity/_refutation
desc: A two-dimensional integer kernel has minimum bit on a half-sum of its primitive coordinate lifts, while both lifts have larger exact valuations.
tags: []
sources: []
created: 2026-10-26T12:16:26Z
updated: 2026-10-26T12:16:26Z
---

# theory/g1_tower/L3182_coordinate_lift_parity/_refutation

***

Take the gap-one word with depths $1,2,1,4,5,6,7,\ldots$. Its eventual
increasing ramp makes it formal H1. The coefficient series begins

$$
f(q)=q+2q^3+4q^4+8q^8+16q^{13}+\cdots.
$$

For $n=3,N=6$ the kernel equations are
$4p_0+2p_1+p_3=0$ and $4p_1+2p_2=0$. The free coordinates are
$p_2,p_3$. Their primitive axis lifts, up to sign, are

$$
A=-1+4q^3,\qquad B=1-2q+4q^2.
$$

The full integer kernel also contains
$P=(A+B)/2=-q+2q^2+2q^3$. For a general kernel polynomial the
degree-six remainder coefficient is $-8p_0-12p_1$, divisible by four;
its quotient has parity $p_1$. The degree-seven coefficient is
$4p_3$, divisible by eight by the kernel equations. All coefficients
of degree at least eight have valuation plus degree greater than eight.
Thus the minimum valuation is eight, and its bit is $p_1\bmod2$.
Both axis lifts miss it.

Direct expansion gives

$$
R_P=12q^6+8q^7-8q^9+16q^{10}+16q^{11}+\cdots,
$$

$$
R_A=8q^6+16q^7-8q^8+32q^{11}+\cdots,
$$

$$
R_B=16q^6+8q^8-16q^9+32q^{10}+\cdots.
$$

At $q=2/3$ their unique lowest-weight terms give exact valuations
eight, nine, and ten. Higher terms cannot change those bits.
Multiplication by $3^n$ leaves the valuations unchanged.

The corresponding original-seed forms, with $Y=M+1$, are:

| Polynomial | Raw form in Y | Full gcd | Primitive form in M | Exact primitive precision |
| --- | --- | ---: | --- | ---: |
| P | 22Y+4 | 2 | 11M+13 | 7 |
| A | 5Y-34 | 1 | 5M-29 | 9 |
| B | 39Y+42 | 3 | 13M+27 | 10 |

The positive root of $A$ is $29/5$, not an admissible positive integer.
The other roots are negative. Their primitive surpluses are respectively
$7-\log_2 24$, $9-\log_2 34$, and $10-\log_2 40$. Hence the
minimum-bit witness has smaller surplus than either excluded axis lift.
