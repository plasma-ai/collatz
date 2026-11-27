---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/priced_bank
title: Exact price and image quality in a rank-two bank
desc: A literal source-27 bank admits exact weighted-polygon counts, a sharp price-per-precision asymptotic and a fully charged positive-image lift; varying-bank supply remains open.
tags: []
sources: []
created: 2026-10-27T15:31:26Z
updated: 2026-10-27T15:31:26Z
---

# Exact price and image quality in a rank-two bank

***

This is a finite interface between source-sensitive image counting and a
coefficient lattice whose original price must be paid. It does not identify
this lattice with the Abel cone or establish a cofinal supplier. All results
below are author-recorded; every numerical certificate is reconstructed by
`evidence/util/priced_bank.py` through the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|shared evidence entry point]].

## Literal source and full lattice

Use z=x+1. The ternary shortcut becomes z'=3z/2 when z is even and
z'=(z+1)/2 when z is odd. Starting at z=28 gives

`28,42,63,32,48,72,108,162,243,122,183,92`.

With four columns and the two rows beginning at times 6 and 7, the
constraint matrix has rows

`(108,162,243,122), (162,243,122,183)`.

Its saturated integer kernel has basis

`K0=(-3,2,0,0), K1=(-61,61,0,-27)`.

Both rows vanish under the constraints; the constraints have rank two and
the kernel basis has maximal-minor gcd one, proving saturation. Write
`q=c0 K0+c1 K1`. With original weights rho=(8,4,2,1), its price is

$$H(c)=8|3c_0+61c_1|+4|2c_0+61c_1|+27|c_1|. \tag{1}$$

Let `2^t z_t=a_t z+b_t` be the literal affine prefixes. Evaluating
`sum_(j=0)^3 rho_j q_j (a_(8+j),b_(8+j))` gives the image matrix

$$\begin{pmatrix}-34992&-13504\\-710775&-301820\end{pmatrix}.$$

Its row Hermite basis is `(2187,358604),(0,440320)`, and its absolute
determinant is `962979840=2^11*5*3^7*43`. These are original-prefix
coordinates. Passing from z=n+1 to n sends `(A,Bz)` to `(A,A+Bz)`.

Put `u=97c0+1973c1`. At z=28 the selected evaluation is

$$28A+B_z=-2048\cdot5u. \tag{2}$$

The specified genuine class is c1 odd, and selected nonzero means u!=0.
In this class A is odd, so the full image gcd is odd. After removing it,
the exact precision remains `11+v2(u)`. Neither the full integer lattice
nor its price may be replaced by odd saturation when the optimization
imposes a price ceiling.

## Weighted-polygon count

Up to simultaneous sign set v=c1>0 odd. The price ball (1) is exactly

$$v\le\frac{3H}{325},\qquad
\max\left(\frac{-H-705v}{32},\frac{-H-217v}{16}\right)
\le c_0\le\frac{H-759v}{32}. \tag{3}$$

These inequalities follow by splitting the absolute values at
`3c0+61v=0` and `2c0+61v=0`. The lower boundary changes at v=H/271.
Requiring at least s extra bits means
`c0=t v mod q`, where `q=2^s`, `t=-1973*97^(-1) mod q`.

Define the odd-index floor sum

$$O(V;m,a,b)=\sum_{\substack{1\le v\le V\\v\ {\rm odd}}}
\left\lfloor\frac{av+b}{m}\right\rfloor.$$

Substitution v=2j+1 reduces it to the Euclidean floor sum used in
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/image_count|the image-wedge count]].
Let `V=floor(3H/325)` and `W=min(V,floor(H/271))`. Counting c0 in its
congruence class in (3) gives

$$\begin{aligned}
C(H,s)={}&O(V;32q,-759-32t,H)\\
 &-O(W;32q,-705-32t,-H-1)\\
 &-O(V;16q,-217-16t,-H-1)\\
 &+O(W;16q,-217-16t,-H-1)-Z(H,V), \tag{4}
\end{aligned}$$

where `Z(H,V)=floor((min(floor(H/10519),floor(V/97))+1)/2)`.
This subtracts exactly the source-zero line

`(c0,c1)=(-1973k,97k)`, k positive odd, of price 10519k.

Binary search in H, followed by a count restricted to v<=v0, recovers
a global minimum at each threshold s. The 408 direct checks include
the zero line's exact entry prices. Selected minima are:

| Extra-bit threshold s | Minimum original price |
| ---: | ---: |
| 0 | 119 |
| 12 | 4713 |
| 24 | 4613623 |
| 128 | 93573334790029755046752428832074267679 |

These optimize price at a precision threshold, not primitive image quality.

## Sharp price asymptotic for this fixed bank

For all real coefficients,

$$H(c)\ge\frac{542}{1971}|u|. \tag{5}$$

To check the dual certificate put L1=3c0+61c1 and L2=2c0+61c1. Then

$$-u=\frac{-15768L_1-2635L_2+53217c_1}{542}.$$

The three absolute coefficients are bounded by 1971/542 times the
price weights 8,4,27. Equality holds on the real ray L2=0, c1>0.
Conversely, set u=-2^s and choose positive odd v in the required residue
class modulo 97 within 194 of `2^(s+1)/1971`. Then
`c0=(-2^s-1973v)/97` is integral and differs by a bounded amount from
the equality ray. Its price is `(542/1971)2^s+O(1)`. Hence

$$\frac{\min\{H(c):c_1\ {\rm odd},\ u\ne0,\ 2^s\mid u\}}{2^s}
\longrightarrow\frac{542}{1971}.$$

This comparison is for one fixed bank. It says nothing uniform about a
sequence of changing banks.

## Joint price, content and image quality

For an image `(A,Bz)` of odd content g, define original-n quality as

$$\frac{2^{11+v_2(u)}g}{|A|+|A+B_z|}.$$

All 20750 genuine nonzero coefficient pairs up to simultaneous sign with
H<=10519 are enumerated exactly. These are pairs, not distinct projective
rays. The maximum original-n quality is 32768/1997, attained at
`(c0,c1)=(-1565,73)`, price 9199, g=1215, primitive image `(2367,1627)`,
precision 16. At budget 4713 the optimum is 8388608/626945; the price-119
minimum has quality 65536/14939. Thus minimizing price is a different
objective from maximizing primitive image quality under a price ceiling.

There is also a fully charged positive-image lift:

`(A,Bn)=(75,23)`, `(A,Bz)=(75,-52)`, precision 11,
`(c0,c1)=(-9700,461)`, image content 156735, price 55163.

Its quality is 1024/49, and its coefficient price is part of the certificate.
In the odd-local genuine class, the image condition is exactly A odd and
`27A+Bn=0 mod 2048`. The inverse image of the positive image quadrant is
a real cone for this rank-two map; no assertion identifies it with the Abel
partial-sum cone. Among positive A and nonnegative Bn in this arithmetic
class, (75,23) has globally minimum height 98, checked by direct exhaustion
below that height. Its gain respects the fixed-source bound 27.

For a primitive coefficient pair, its image content divides the matrix
index: apply the adjugate and use Bezout on the two coefficients. This gives
a concrete continuation: stratify odd image divisors and exact precision,
and count the intersections of the price polygon with image-height bounds.
The exhaustive joint test above is the first test of that objective.
Extending it to changing cofinal banks, with the same original source and
actual H2 alignment, is open. A free preimage lift or a cone identification
would not discharge those obligations.
