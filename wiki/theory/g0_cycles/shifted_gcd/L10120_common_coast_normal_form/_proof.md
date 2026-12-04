---
name: theory/g0_cycles/shifted_gcd/L10120_common_coast_normal_form/_proof
title: "Normal form of the common-coast family"
desc: "Integrality classes, the map Psi, shape cycles and passed floors."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T00:00:00Z
---

# Normal form of the common-coast family

***

Fix N, h=N/3^82, k=50005/2^17, R_t and K=50005*3^82+2^17*N as in the
statement. K is odd, has 230 bits and gcd(K,15)=5.

## Integrality classes

For an integer u put X=3^82*u+N. Then

    R_t(u) = 3^(25+t)*X/2^(263+t) + 50005/2^17,

a rational whose denominator is a power of two. So R_t(u) is an integer
if and only if it is a 2-adic integer, that is, if and only if

    2^(263+t) divides 3^(107+t)*X + 2^(246+t)*K,

since 2^17*3^82*R_t(u) + 2^17*N equals (3^(107+t)*X+2^(246+t)*K)/2^(246+t).
K is odd. If v2(X)>246+t the sum has valuation exactly 246+t; if
v2(X)<246+t it has valuation v2(X). Both are below 263+t. So
v2(X)=246+t, and with X=2^(246+t)*Y, Y odd, the condition becomes
3^(107+t)*Y=-K modulo 2^17. These conditions fix X modulo 2^(263+t), and
3 is a unit there, so they fix u modulo 2^(263+t): exactly one class.

## The map Psi

Put Z=2^17*X, so e=v2(Z)=263+t and odd(Z)=Y. On the class above,

    2^17*(3^82*R_t(u)+N) = 3^(107+t)*Y + K = 3^(e-156)*odd(Z) + K = Psi(Z).

Thus the coast is t=v2(Z)-263, determined by u. Since 3 does not divide K,
Z=K modulo 3^107 along any return output, and 3 does not divide Y, so
v3(Psi(Z)-K)=e-156. A cycle u_0,...,u_(m-1) of returns with integer values
gives the integer cycle Z_i=2^17*(3^82*u_i+N) of Psi, each with
v2(Z_i)=263+t_i>=263. Conversely, a positive integer cycle of Psi with all
valuations at least 263 has Z_i=2^17*N modulo 3^82 (as K=2^17*N modulo
3^82), so u_i=(Z_i/2^17-N)/3^82 is an integer, positive because
Z_i>=2^263>2^17*N, and the integrality criterion gives u_(i+1)=R_(t_i)(u_i).
In odd parts the cycle reads 2^(e_(i+1))*Y_(i+1)=3^(e_i-156)*Y_i+K.

The physical construction in the refutation of L10117 has, for each coast
t, a common dyadic cylinder modulo 2^(263+t) on which both physical paths
are ordinary and the return output is integral. That cylinder lies in the
integrality class, which is one class modulo 2^(263+t), so the two
coincide. Every intermediate physical row of the return is therefore forced
by integrality of its output. The output residue u'=50005/2^17 modulo
3^(25+t), including u'=2 modulo 243, is read off the displayed formula.
In a cycle every input is also a preceding output, so the original-source
condition u=2 modulo 243 holds at every boundary. This last assertion is
cyclic: an isolated integral return need not have that residue at its input.
Thus retaining the bridge, coast, appended source word and original-source
congruence adds no independent condition to the fully integral cyclic
system. It does not make consequences of those conditions unusable in an
argument about the closing divisor.

For completeness, the single full-word divisor also supplies integrality
at all rotations. In the Z coordinate its rational cyclic values are
Z_i=K*S_i/D, where D=Q-P is prime to six. If D divides K*S_0, then Z_0 is
an integer. The adjacent affine equation puts each next Z_i in Z[1/2],
while its cyclic expression has denominator dividing the odd number D.
Their intersection is Z, so every Z_i is integral. In the cyclic sum S_i
the term with least power of two has valuation e_i=263+t_i and has odd
coefficient; every other term has larger valuation. Hence v2(Z_i)=e_i.
The return coordinate and the physical rows are then recovered as above.

Since 5 divides K, five divides one Z_i exactly when it divides all of
them. Moreover 5 divides N, so 5 divides Z_i exactly when it divides u_i.
Consequently a positive Psi-cycle supplies physical 3x+5 cycles whose
reduced literal-unit denominator is either five or one. The denominator
five case requires 5 not to divide Z_i; this is not automatic from
integrality. Both cases belong to the shifted-gcd target. All physical
shifted coordinates are positive integers and all exponents are 1 modulo
three, with exponent four present. After dividing numerator and denominator
by their common factor in {1,5}, the shifted gcd is exactly fourteen:
it is a multiple of fourteen, and the exponent-four row bounds it by
2^4-2=14. Every physical value exceeds one. Either case would therefore
violate the target bound.

## Shape cycles

For Psi_(c,K',e0)(Z)=3^(v2(Z)-c)*odd(Z)+K' on v2(Z)>=e0:

    (2,4,59):  320=2^6*5   -> 3^4*5+59=464=2^4*29  -> 3^2*29+59=320,
    (3,4,95):  128=2^7     -> 3^4+95=176=2^4*11    -> 3*11+95=128,
    (2,3,101): 176=2^4*11  -> 3^2*11+101=200=2^3*25 -> 3*25+101=176.

Each valuation is at least e0>c. So the coupled valuation, a floor above
c, odd intercept and positivity do not exclude cycles; any exclusion must
use the particular constants 156, 263 and K.

## Passed floors

Over coasts {159,160}, with n coasts equal to 160 among m returns,
B=422m+n, A=266m+n and B-A=156m. The exact inequalities 3^266<2^422 and
3^267>2^423 give 423/267<log2(3)<422/266. The continued-fraction
convergents of the irrational log2(3) alternate around it and converge to
it, so infinitely many p/r satisfy log2(3)<p/r<422/266. For such p/r take
j=156/gcd(156,p-r), B=j*p, A=j*r, m=(B-A)/156 and n=A-266m. Then
n=(422A-266B)/156>0 and m-n=(267B-423A)/156>0, and

    0 < Lambda = B*ln2 - A*ln3 = j*(p*ln2 - r*ln3) <= 156*(p*ln2 - r*ln3),

which tends to zero along the convergents. Take any word with these m and
n, for example the mechanical one. Its rational closing values are

    Z_i = K*(S_i/Q)/(1-P/Q) >= K/(1-P/Q) > K/Lambda,

because S_i/Q>=1 at every rotation and 1-P/Q=1-exp(-Lambda)<Lambda.
For a fixed depth r, a depth-r context over {159,160} is one of finitely
many words. The r future coasts fix the 2-adic digits of Z_i to a bounded
depth, and the r past coasts fix its 3-adic digits to a bounded depth,
through the odd-part recurrence. The rational closing values satisfy the
same conditions, their denominators being prime to six. By the Chinese
remainder theorem each context class contains positive integers, so it
has a least one; the finitely many least members are bounded. Once
K/Lambda exceeds that bound, every closing value exceeds the least member
of its class. So fixed-depth floors and the closing size cannot separate
ordinary from rational cycles of this family.

## Exact remaining gap

The open obligation is that Psi has no positive integer cycle with every
valuation at least 263, at unbounded length. A Psi-cycle is a positive
integer 3x+5 cycle made of fixed bridge and source words around common
coasts, possibly with common factor five before reduction. The size
estimates used here give necessary lower bounds on length. Parts three and
four obstruct the stated shape-only and fixed-depth-floor relaxations;
they do not obstruct adaptive depth or a use of the complete cyclic divisor.
No equivalence of this focused problem with the unrestricted shifted-gcd
target, or impossibility of further arithmetic arguments, is asserted.

The sign and multiplier are used through the physical constants 3, 5 and
14 behind N and K. Ordinary integrality is used in the integrality
criterion and in the closing divisibility; the rational closed words of
part four satisfy every local condition there. The held q5, q13, q47,
offset-five/59, sign and multiplier controls are retained in L10115's
evidence.
