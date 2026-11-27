---
name: theory/g1_tower/L3583_monotone_high_price_phase/_refutation
desc: Exact CRT prefixes and certified price maxima exhibit high-price phase renewal on a complete deep pd interval.
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:00:00Z
---

# theory/g1_tower/L3583_monotone_high_price_phase/_refutation

***

The refutation is author-recorded. It uses exact integer computation with
the finite reductions below, not a truncated estimate of an infinite
supremum. Set s=8, p=1/100, beta=8/5 and lambda=161/100. The
[[theory/g1_tower/L3584_signed_binary_energy_transport/_index|signed transport inequality]]
is context for the price corrections; the monotonicity counterexample is
independent of that theorem.

## One original integer and its full incoming run

Given h,L,d,d0, put G=floor(3d/2)-d0, t=3^d0,
q=floor(2^L/3^h), and

```text
r = (2^G-1) * 2^(-(G+d)) mod t.
```

Let m be the largest odd integer at most q congruent to r modulo t.
The following construction is used only when m>0 and G>=1:

```text
x  = 2^d m-1,
B0 = 2^G x+1,
n  = 2^d0 (B0/3^d0)-1,
B1 = 3^d m.                                         (1)
```

The defining congruence makes B0 divisible by 3^d0. Its quotient is odd.
Starting at the single positive integer n, exactly d0 odd steps give
B0-1=2^G x. Exactly G even steps then give the odd integer x, and
exactly d odd steps give B1-1. There is no independently chosen prefix
or dyadic lift.

Suppose x is globally pd. Its score relative to the time of n is
J=3d-2(d0+G), equal to 0 or 1. The scores in the first odd run are
3d0-5u for 0<=u<d0; the intervening even scores are negative. All
scores at or after x are bounded by J. Therefore n is pd, no even
point between the two runs is pd, and the least pd depth through x is

```text
min(d, d0-floor((3d0-J)/5)).                          (2)
```

## Why the finite certificates are exhaustive

For a positive seed x put H=bit_length(x+1), d=v2(x+1), and x_t=T^t(x).
In y=x+1 coordinates each step multiplies y by at most 3/2. The exact
inequality 3^5<2^8 gives alpha=log2(3)<8/5, and hence

```text
3v2(x_t+1)-2t <= 3log2(x+1)+(3alpha-5)t < 3H-t/5.
```

For t>=15(H-d), this is strictly below the initial score 3d. Checking
the shorter prefix proves global pd. Reaching 1 permits the exact 1,2
tail to replace the remaining check. This is a certificate for the given
seed, with no general termination assumption.

For the high-price computation the checker first establishes the integer
inequality 3^200<2^317. At price q/100 with q>317/2, the score scaled
by 100 is strictly below

```text
100(bit_length(M)+1)-(q-317/2)a.                      (3)
```

This follows from E_s(z)<=log2(z+1). The checker evaluates every exponent
until (3) is strictly below the best value found. The bound decreases
thereafter, so every unexamined exponent is excluded, including ties.
Updating the maximizer only at a strict improvement gives the least
maximizing exponent. No counterpart of this tail estimate is claimed at
the low price p=1/100.

## The phase-renewal counterexample

Take

```text
h=256, L=896, d=128, d0=32, G=160.
```

The construction (1) gives a positive integer. The exact orbit of x
reaches 1 in 3836 steps; its largest later score is 379, below the initial
score 384. Thus x is pd, and (2) gives minimum pd depth 13 through x.
The exit clock is N=G+d=288, and d=128>2N/5.

The exhaustive high-price computations give:

| Bank | Phi_lambda | Least maximizing exponent | First excluded tail exponent |
| --- | --- | --- | --- |
| m | 496/25 | 256 | 18887 |
| B0 | 120 | 0 | 26401 |
| B1 | 5648/25 | 128 | 18764 |

Consequently a_lambda(B1)=128>0=a_lambda(B0), refuting the statement.
The [evidence inputs](evidence/assets/witnesses.json) specify the integer
generator and these expected values; the checker reconstructs everything.

There is also a quantitative obstruction to uncharged phase corrections.
Write, in the extended reals,

```text
R = Phi_p(B1)-pd-Phi_lambda(m),
eta_H = R-H(a_lambda(B0))+H(a_lambda(B1)).              (4)
```

At B1 the explicit low-price candidate a=128 yields R>=2048/5. Thus

| Nonnegative correction H(a) | Certified lower bound for eta_H |
| --- | --- |
| (8/5)a | 3072/5 |
| (4/5)a(a+1) | 68096/5 |

Both exceed s+2. Any nondecreasing H increases the charge on this witness.
If a low-price resource is infinite, (4) is still a valid lower-bound
comparison in the extended reals; that would defeat the finiteness input
instead of validating a drift argument.

## A large signed loss with decreasing phase

A complementary input uses h=1024,L=10240,d=1026,d0=128,G=1411.
Its target x reaches 1 in 52843 steps and has largest later score 3073,
below the initial score 3078. Formula (2) gives minimum pd depth 52.
Its exit clock is N=2437, and d=1026>2N/5. Exact values are:

| Bank | Phi_lambda | Least maximizing exponent | First excluded tail exponent |
| --- | --- | --- | --- |
| m | 169009/25 | 1024 | 74306 |
| B0 | 169059/25 | 1024 | 171706 |
| B1 | 8402 | 0 | 73721 |

The low-price candidate a=0 at B1 gives
R>=8402-1026/100-169009/25=81569/50>N/25. This refutes that specified
local loss bound. The linear phase correction has lower bound -351/50
here, which is not an upper bound on eta_H and does not certify a repair.

The negative control h=256,L=2560,d=128,d0=32 is not pd: at time 1335
after x its depth is 1353. The checker rejects it as a pd witness.

## Exact scope

These are finite terminating integer orbits. The examples refute the
stated monotonicity, the tested local bound eta_H<=s+2, and the specified
local bound R<=N/25. They do not refute an unspecified finite allowance
C_s, a bound only on sufficiently late H1 intervals, or a subcritical
accumulated signed loss on one infinite H1 orbit. Low-price finiteness is
unproved. The high-price cutoff proves no assertion about that resource.

The mathematical repair is the
[[research/spine_potential/g1_tower_kill_l527/price_transport/_index|fully charged H1 price-profile argument]],
whose open input must use more than depth and a monotone phase age.
