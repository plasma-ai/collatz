---
name: theory/g1_tower/L3919_finite_prefix_signed_boundary_compiler/_proof
desc: Every finite prefix ending in 10 admits guarded signed-boundary extensions, but the two explicit terminal families cannot pay cofinally below one source.
tags: []
sources: []
created: 2026-10-28T06:40:07Z
updated: 2026-12-09T08:21:53Z
---

# theory/g1_tower/L3919_finite_prefix_signed_boundary_compiler/_proof

***

## Clear the complete earlier conductor

Write Y=n+1 and y+1=(3^sY+C)/2^t. The selected window has depth at least two because q begins with 11. Its M=30 bank is z=64*(y+1)-30. Put a=max(0,t-6), h0=6+a-t. After a inverse evens the exact unshifted state is

```text
2^a*z=2^h0*3^s*Y+p0,
p0=2^h0*C-30*2^a.
```

All terms are integers. Starting the native reference at Y=0, its first even gives 1/2, and subsequent branches keep it at least 1/2. Hence C/2^t>=1/2 and p0>=2^(a+1)>0. Because w ends in 10, C=2^(t-1) mod3, giving p0=2^(a+5) mod3, a unit.

For a positive reference p not divisible by 3 choose j in {0,...,5} so that

```text
p'=(2^(j+1)*p-1)/3
```

is an integer not divisible by 3. Such a j exists: the six powers of 2 exhaust the units mod9; among the three exponents yielding 1 mod3, two avoid 1 mod9. Also p'>0. Applying E^j O to the actual state consumes one factor of 3 and increases its power of 2 by j+1. After s repetitions the state is

```text
X=2^L*Y+p,             L=h0+sum(j+1)>=s,
```

with positive integer unit p. All earlier offsets and conductors have been retained. Let R be the complete reverse word consisting of the a evens and these s padded odd steps.

## Pure terminal head and arbitrary finite extension

Set k=2L+2. Taking k inverse odds gives

```text
U=2^k*(2^L*Y+p+1)/3^k,
Y=-(p+1)*2^(-L) mod3^k.
```

Any finite binary word wq determines one source class modulo 2^(|wq|). To see this directly, compute its native carry C_full and odd count s_full: the class Y=-C_full*3^(-s_full) modulo 2^(|wq|) makes both endpoints integral. Every intermediate then lies both in Z[1/2] by forward evaluation and Z[1/3] by backward evaluation, so it is integral and has the literal prescribed parity. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) All forward branches preserve positivity. Thus this is the full ordinary source class, not merely a formal 2-adic shadow.

Combine that binary class with the displayed ternary guard by CRT. There are arbitrarily large positive representatives Y. Choose

```text
Y>2^k*(p+1)/(3^k-2^(L+k)),          Y>=2.
```

The denominator is positive because 2^(L+k)/3^k=(4/9)*(8/9)^L<1. The quotient defining U is a positive integer times 2^k, so 2<=U<Y. The incoming word is 1^k, followed by the reversal of R, followed by 01010000. Its odd excess is k and its length excess is L+k, giving exactly the stated full price.

## Mixed periodic terminal head

The inverse of 110 is H(X)=(8X-5)/9=-5+(8/9)*(X+5). After r repetitions,

```text
u=8^r*(2^L*Y+p+5)/9^r-5.
```

Impose Y=-(p+5)*2^(-L) mod9^r and combine with the same binary class. Put r=6L+6; then 2^L*(8/9)^r<1 since 2*(8/9)^6=524288/531441<1. Sufficiently large positive Y makes u<n, explicitly

```text
(9^r-2^L*8^r)*Y > 8^r*(p+5)-4*9^r.
```

The integer Q=(2^L*Y+p+5)/9^r is positive, so u=8^rQ-5>0. The repeated inverse steps and the full incoming word (110)^r followed by the transported suffix are literal; integer endpoint/source intersection supplies every intermediate guard. Its price is 2^L*(8/9)^r. Also u+1=8^rQ-4 has valuation exactly two.

## Fixed-source limitation and controls

For a smaller source in the pure family, U=2^kQ<=n with Q>=1, so 2^k<=n. In the mixed family, u=8^rQ-5<n implies 8^r<=n+4. Since k>=2s+2 and r>=6s+6, each construction eventually fails below any fixed n when s grows. This excludes their cofinal use, not an earlier success and not arbitrary mixed words.

For the native (a,c) map, 110 has forward row (a^2*x+(a+2)c)/8 and shifted row (a^2*Z+4c)/8, with Z=(a-2)x+c. Its inverse fixes -(a+2)c/(a^2-8). For 3x+1 this is -5, so positivity excludes the zero Q. For 3x-1 it is +5: the positive cycle 5,7,10 has zero deviation and survives every repetition. For 5x+1 the actual 13-cycle has word 1110000 and native coordinate 40; its zero deviation is likewise retained. The seed-seven admissible zero is not removed. The source bounds use ordinary positive integrality at the stated negative reference and cannot be transferred across these sign changes.
