---
name: theory/g0_cycles/L2711_full_u_height_divisor/_proof
desc: "The gcd of nonzero half heights forces a divisor of every integer U coordinate and restricts crossing heights."
tags: []
sources: []
created: 2026-10-28T02:53:09Z
updated: 2026-10-28T02:53:09Z
---

# theory/g0_cycles/L2711_full_u_height_divisor/_proof

***

Put alpha_i=e_i-ell_(i+1)+ell_i. The exact normalized equation is

```text
2^alpha_i U_(i+1)=3U_i+epsilon_i,
epsilon_i=2^ell_i-2^r_i,
U_(i+t)=-U_i,    sum_(j=i)^(i+t-1)alpha_j=a.
```

Each nonzero epsilon_i is plus or minus 2^H_i-1, divisible by
K=2^g-1; a zero epsilon has the same divisibility. Unrolling a half
period at any phase gives -M U_i as an integer weighted sum of the
epsilon_j. Hence K divides M U_i. Since U_i is an integer,
K/gcd(K,M) divides U_i.

No U_i vanishes. If P_i=Q_i, their exact dyadic valuations force
h_i=0 and x_i=x_(i+t); determinism then contradicts primitivity.
At a sign crossing the forcing opposes U_i, so h_i and U_i have
the same sign and 3*abs(U_i)<2^H_i-1. The positive integer
abs(U_i) is at least K0, proving the crossing bound. A nonzero
antiperiodic sequence must cross. For H_i in {0,H}, put
k=2^H-1 and d=gcd(k,M); then 3k/d<k, so d>3.

## Exact scope and controls

The divisor is necessary, not an exclusion of every nonconstant
profile. For example take

```text
e=(1,1,1,3,1,5,1,1,2,1,1,1,3,1,3,1,2,9,
   1,1,1,1,3,3,1,1,2,1,1,1,1,1,3,1,2,1).
```

It is primitive with (t,a)=(18,32), D=3907546807 and
M=4682387785. Its height gcd is two, K0=3, and its first-half U is

```text
(15,-9,-45,-99,-45,-75,-9,-21,-39,-33,-57,-93,-147,-57,-87,-33,-51,-39).
```

All U are integral multiples of three. Its reduced denominator is D
and its minimum is 171389801/D<1. It lacks ordinary S and size,
so it is not a counterexample to the full ordinary-source target.
A second retained word has height gcd three and maximum height nine;
it is likewise a full-U rational witness with minimum below one.

At actual forcing f the same argument gives the divisor
fK/gcd(fK,M) of the actual integer difference fU, and a crossing
requires 3*abs(fU)+f<f*2^H. The forcing-one integer hypothesis
cannot be supplied by this scaling. In particular the ordinary-S
near-sources with U denominators 11, 24917 and 1753 fail the
premise. The multiplier-three and positive-forcing crossing bound
is kept explicit. The comparison cycles used in the evidence have
no primitive even-even antecedent; their absence is not a global
sign or multiplier separation theorem.

For constant H, the corresponding divisibility is already present in
[[theory/g0_cycles/L1082_constant_magnitude_twisted_graph_exclusion/_index|the constant-height analysis]];
the assertion here uses the gcd of a varying profile.
