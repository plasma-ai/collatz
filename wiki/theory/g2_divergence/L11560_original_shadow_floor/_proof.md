---
name: theory/g2_divergence/L11560_original_shadow_floor/_proof
title: "An original minimum floor bounds an early rational shadow"
desc: "Complete author argument with ordinary guards and original-source scope."
tags: []
sources: []
created: 2026-10-29T16:00:00Z
updated: 2026-10-29T16:00:00Z
---

# An original minimum floor bounds an early rational shadow

***

For the positive shortcut map T(x)=(3x+1)/2 on odd x and x/2 on
even x, put d(x)=v2(x+1), J9(x)=(x+1)^9/2^(8d(x)), and
D(x)=sup_(h>=0)(3d(T^h x)-2h). A source is paid when its ORIGINAL J9 is smaller.
All clocks and gains in this argument start at the stated positive integers.
S denotes the divergent positive ordinary starts with cofinally bounded D.
Author-recorded proof; no independent verification or whole-target conclusion.

At an actual G cut write X=x+1,Y=y+1. If d(y)=R then
Y=2^R u with u positive odd, and X=(36Y+76)/17. The original AA formula
and guard are as in the statement; no source is selected again at this cut.

PROVED, with exact constants. Near Y=0 the input shadows the positive rational
native value59/17, while the formal source shadow is-1. The numerator map
p -> (3p+17)/2 on odd p, p/2 on even p has this exact31-cycle:

    59,97,154,77,124,62,31,55,91,145,226,113,178,89,142,71,
    115,181,280,140,70,35,61,100,50,25,46,23,43,73,118.

It has18 odd steps and multiplier lambda=3^18/2^31<1. Its shifted fixed
point is z*=76/17. If a positive ordinary G pair has source depth R>=31h,
the input follows h copies of this rational parity word and

    X_after = z*+lambda^h (X-z*),
    v2(X_after)>=2.                                  (RS)

Proof of the actual guard: X-z*=(36/17)2^R u has valuation R+2. After j
steps, its difference from the rational shadow has valuation R+2-j, so its
parity agrees through31h steps; at the endpoint that difference is still
divisible by4, as is z*. The rational values are comparison points only; the
entire actual input and source remain the fixed positive integers.

For the first AA cut t=14,s=6, R>=62 therefore gives

    T^76(n)+1 = alpha N+beta,
    alpha=3^46/2^76<1/8, beta<76/17<5,
    d(T^76(n))>=2.

Here d(n)=3 and N is much larger than64. Thus T^76(n)+1<N/2 and

    J9(T^76(n))/J9(n) <=2^8 (1/2)^9=1/2<1.

The complete-minimum premise rules this out. In particular, at THAT early
cut a hypothetical complete AA minimum must have source depth<=61. The
R=64,128,256,512 fixtures explicitly drop below the original forward floor
by input clock76. This repair uses minimality mathematically; it does not
dismiss those counterexamples as a generic lack of correlation.

At a later G cut, the same original floor only yields the price-dependent
condition

    R>=31h  implies  z*+lambda^h(X-z*) > N/2,         (MF)

for this original AA n. As X grows above its original N, more shadow cycles
are affordable. Using merely X<=(3/2)^t N in(MF) bounds R by a multiple of t
whose leading coefficient is31 log(3/2)/log(1/lambda), about7.34; the full-D
discount needs control at coefficient2/3, not7.34. So this worst-case repair
does not yield cofinally bounded D for the same source.

The [[research/g2_original_source_carry/forced_outputs/evidence/_index|local exact evidence]] replays the
integer guards, prices and finite obligations. Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/forced_outputs/evidence/main.py
```

The [[research/g2_original_source_carry/forced_outputs/_index|whole-source sketch]] identifies the missing arbitrary-H2
acquisition and same-source infinite continuation. Finite evidence does not
discharge those hypotheses.
