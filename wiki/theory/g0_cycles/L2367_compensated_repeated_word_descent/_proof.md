---
name: theory/g0_cycles/L2367_compensated_repeated_word_descent/_proof
desc: "Exact argument and scope for L2367."
tags: []
sources: []
created: 2026-10-27T20:45:00Z
updated: 2026-10-27T20:45:00Z
---

# theory/g0_cycles/L2367_compensated_repeated_word_descent/_proof

***

Write B=2^H, c=B-1 and C=B+1. Throughout, X is the dyadic weight of
gamma, Y its ternary weight, D_0=X-Y and M=X^2+Y^2. Since
gcd(D_0,M)=1 and both are prime to six, put
s=D_0/gcd(D_0,fC), m=M/gcd(M,fc).

## Three-letter family

Here X=64B^2, Y=27. Complete composition gives

    S_old=fC(28B+9)/D_0, W_old=fc D_0(28B-9)/M.

For any replacement (a,b,e) of total 2H+6 with the sole flag {2}, put
P'=9+3*2^a+2^(a+b). The complete new coordinates are

    S_new=fC P'/D_0, W_new=-fc D_0 P'/M.

Old ordinariness implies s|28B+9 and m|28B-9. Elimination gives

    64*9^2-27*28^2 = -2^4*3^3*37,
    4096*9^4+729*28^4 = 2^8*3^6*5*509,

so s|37 and m|5*509. A factor 37 in s requires B=1 modulo 37,
hence H=0 modulo 36. A factor 5 in m requires H=3 modulo 4.
A factor 509 requires B=273 modulo 509, hence H=201 modulo 508.
Trial division proves 37 and 509 prime. The orders of 2 are 36 and
508: checking the maximal proper divisor exponents 18,12 and 254,4
suffices, and 2^201=273 modulo 509.

The factor 509 therefore cannot coexist with either 37 or 5.
The standard prefix gives P'=185=5*37; the exceptional one gives
P'=9+3*2^32+2^72, divisible by 509. Both full residuals divide P'.
In the exceptional case H>=201, so all new exponents are positive
and the reversed letter exceeds H. L2368 supplies all ordinary
inverse phases at the unchanged f.

For H>=4 every new literal exponent is at least three. At its maximum
x, the predecessor is at most x, so 8x<=3x+f and x<=f/5. The old word
contains exponent two. Its positive output is (3*input+f)/4>f/4,
so the old maximum exceeds f/4.
At H=3 the least forcing is 13653891641, and the old and new maxima
are 6398489837 and 4966082909. Every other admissible f is an odd
multiple and scales both maxima, preserving the strict inequality.
The old literal word has three largest letters with cyclic gaps 3,5,4,
so it cannot repeat properly; the new largest letter is unique. Both
primitive periods are 12.

## Four-letter family

Now X=512B^2, Y=81, P=212B+27 and V=212B-27. Composition gives

    S_old=fC P/D_0, W_old=fc D_0 V/M.

Again s|P and m|V. The exact resultants are

    512*27^2-81*212^2 = -2^4*3^4*2521,
    512^2*27^4+81^2*212^4 = 2^8*3^8*5^2*17*73*257.

Thus s|2521 and m|25*17*73*257. The following table excludes every
factor except 25. Each modulus is prime by trial division; 2^L=1
modulo that modulus. The required residue is -27/212 in the first
row and +27/212 in the others.

| modulus | L | required B | required B raised to L |
|---|---:|---:|---:|
| 2521 | 1260 | 1082 | 2520 |
| 17 | 8 | 14 | 16 |
| 73 | 9 | 17 | 63 |
| 257 | 16 | 205 | 193 |

No required residue is a power of two, so s=1 and m|25. For H>=7,
the new numerator is

    P'=27+9*2^3+3*2^7+2^13=8675=25*347.

The new complete formulas are S_new=fC P'/D_0 and
W_new=-fc D_0 P'/M. For H=3,4,5,6 one has m=1: V is prime to
five except at H=4, where v5(M)=1 and five already divides c.
The alternative positive prefix (3,3,3,2H) is therefore admissible.
The inverse-grid criterion again supplies all ordinary phases.

All new literal exponents are at least three; the old literal word
contains a two. The same maximum comparison gives new maximum<=f/5
and old maximum>f/4. The old largest exponent occurs three times in a
length-16 word, excluding every proper repetition. The new largest
exponent is unique. Hence both periods are 16 and original rank drops.

## Actual mean and controls

For the four-letter original, normalize w_i=W_i/[f(B-1)] and take
the means of corresponding rows. At its common input and output,

    mean_0=-81V/M,
    mean_1=(65536B^3+12879)/M=v/d, 0<3v<d.

The next letters are 2 and 3, and
3*mean_3-1=-2048B^3 V/M has exact valuation 3H+11. Nevertheless
d>=M/(65536B^3+12879)>3B, because
M-3B(65536B^3+12879)=65536B^4-38637B+6561>0 for B>=8.
Thus this actual mean cannot have d dividing B-1. The old sources also
have all literal exponents at least two. They do not supply forcing-one
members of the unresolved residual.

For odd multiplier p>2 the coefficient 212 becomes 4p^2+16p+128,
Y becomes p^4, and P,V become (4p^2+16p+128)B +/- p^3.
The maximum bound at p=5 is f/(8-5)=f/3, which does not beat the
old lower bound f/4. Ordinariness of a replacement alone does not
separate the maps. Negative forcing and negative cycles do not satisfy
the positive-forcing positive-phase hypotheses.
