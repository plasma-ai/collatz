---
name: theory/g2_divergence/L4565_full_price_depth_obstruction/_proof
title: "Affordable full inverse words with unbounded depth-potential gain \u2014 proof"
desc: "Complete author-recorded argument with exact hypotheses and remaining scope."
tags: []
sources: []
created: 2026-10-27T01:30:50Z
updated: 2026-10-27T01:30:50Z
---

# Affordable full inverse words with unbounded depth-potential gain — proof

***

This proves [[theory/g2_divergence/L4565_full_price_depth_obstruction/_index|the displayed claim]] at author standing.

Write a=6/5, R=3/2,

    Phi(D,d)=a^D (1+R^d)/2,  g(x)=3^{v_3(x+1)}.

Inverse letters are E:x->2x and O:x->(2x-1)/3, the latter only when it is
an ordinary positive odd integer. Prices multiply by 2 and 2/3,
respectively. The exact full-depth recurrences are

    E:(D,d)->(max(0,D-2),0),
    O:(D,d)->(max(3d+3,D-2),d+1).

The following is a complete original-source word, not merely the slope of
its middle block. It stays at D>15, never exceeds its starting price, and
ends at a strict price below one. Nevertheless its cubic-price potential
gain is unbounded.

Fix theta=9/10. For each integer r>=10 choose the largest integer e>=0 with

    lambda=2^{e+1}(2/3)^{r+4} <= theta.                    (1)

Then theta/2<lambda<=theta. Choose a positive odd K satisfying

    v_3(2^{K+11}-(3^10-2^11))=r+10.                      (2)

Such K exist at arbitrarily large heights. Indeed, 2 generates the units
modulo 3^m, with order 2*3^{m-1}. The target in (2) is 1 modulo 3, so the
exponent K+11 is even. Lift its unique exponent class to modulus 3^{r+10},
then choose either lift which fails at the next modulus. Adding the full
next-modulus exponent period makes K as large as desired and keeps it odd.
The elementary order assertion follows by lifting v_3(4^{3^j}-1)=j+1.

The identity

    2^11(2^K+1) = [2^{K+11}-(3^10-2^11)] + 3^10

shows v_3(2^K+1)=10. Thus

    h=(2^K+1)/3^10,   u=5184h-1
                      =64(2^K+1)/729-1

are ordinary positive integers, h is odd and prime to three, and
v_3(2048h-1)=r. Six literal odd forward steps take u to 2^K. Consequently
d(u)=6, g(u)=81 and its FULL envelope is D(u)=18. Here K>=2 ensures
D(2^K)=0; the subsequent orbit reaches the positive 1,2 cycle.

Starting at u with price one, take the inverse word

    O^4 E O^r E^e.                                       (3)

Its first four odd inverse steps reach 1024h-1, with (D,d)=(30,10)
and content one. The even step reaches 2048h-2, with (D,d)=(28,0)
and content 3^r. The following j odd inverse steps have states

    (max(3j,28-2j),j),   0<=j<=r.

Their minimum D is 18. The full odd block ends at

    v=2^r(2048h-1)/3^r-1,

with (D,d)=(3r,r), content one. The e final even inverse steps end at

    m=2^e v,   (D(m),d(m))=(3r-2e,0).                    (4)

Every edge is literal and all vertices converge through u to a power of
two. No conjectural orbit fact is used to compute any envelope.

The inequality (3/2)^5<2^3 and (1) imply

    5e < 3r+7,   hence D(m) > (9r-14)/5 > 15.

Thus the final even block also stays in the high-depth forest. The price
after the first E is 32/81. It then decreases on O^r and increases only
up to lambda on E^e. All prefix prices are at most one. The final price
return to (theta/2,theta] therefore hides no expensive excursion.

The original source completion cost is exact:

    K_m(r+e+5) = lambda(u+1),
    m+1 = lambda(u+1) - [2^e(1+(2/3)^r)-1].              (5)

Every earlier forward completion cost is no larger, by monotonicity of K.
This is a source-paid finite word. The cap in (5) varies with u; it is NOT
a fixed cap along a cofinal one-source family.

The complete-word gain of lambda^3 Phi(D,d)g is at least

    (theta/2)^3 a^{D(m)-18} / [81(1+R^6)/2] -> infinity. (6)

The final content is at least one. This proves the failure without having
to select a favorable final ternary residue. It also defeats multiplying
the potential by any fixed real power of the complete price, because the
endpoint price stays in the fixed positive compact interval (theta/2,theta].

Adding a fixed real power of ordinary height does not repair the example.
For each r choose K larger within its allowed exponent class. Equation (5)
then puts (m+1)/(u+1) between theta/4 and one. Its fixed positive or negative
power is bounded away from zero, whereas (6) diverges. A positive correction
with uniform upper and lower bounds cannot repair it either. These are
specific exclusions for this depth potential; they do not classify all
source-sensitive functions or all arithmetic selection methods.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/completion_budget/staggered_exits/evidence/_index|evidence owner]] identifies the finite checks and their limits.
