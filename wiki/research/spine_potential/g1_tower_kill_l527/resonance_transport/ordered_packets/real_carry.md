---
name: research/spine_potential/g1_tower_kill_l527/resonance_transport/ordered_packets/real_carry
desc: "A distinct-prefix reciprocal proof, positive real staircase convergence, and the resulting bounded height correction on actual selected chains."
tags: []
sources: []
created: 2026-10-26T22:15:00Z
updated: 2026-10-26T22:15:00Z
---

# research/spine_potential/g1_tower_kill_l527/resonance_transport/ordered_packets/real_carry

These author-derived deductions use one actual positive integer orbit.
The finite reciprocal estimate is proved here to make the consumer
self-contained. The conclusion controls a real boundary and the
height in the [ordered-chain sketch](_index.md); it supplies neither
a short signed representation nor a linear width bound.

## A uniform reciprocal bound on distinct prefixes

Let x_0,...,x_L be a shortcut orbit segment with all states distinct.
For each integer k>=1 the length-k parity words biject with residues
modulo 2^k. Indeed, after j steps the two lifts of a residue modulo
2^j have endpoints differing by an odd multiplier, so exactly one
lift has each prescribed next parity.

If 1<=n<=2^k and its next k inputs contain a odd states, then the
homogeneous part of T^k(n) is at most 3^a. Each odd step adds 1/2;
discarding even halvings bounds all these contributions by
((3/2)^a-1). Thus T^k(n)<2*3^a. Among the 2^k parity words, those
with a>3k/5 number at most

```
(5/2)^k*(3/2)^(-3k/5) < 2^(39k/40),
3^(3k/5) < 2^(39k/40).                               (1)
```

The exact integer certificates are 5^40<2^55*3^24 and 3^24<2^39.
For indices i<=L-k with x_i<=2^k, the nonexceptional states inject
into their distinct endpoints x_(i+k)<2*3^(3k/5). The exceptional
states are counted by (1). At most k terminal indices remain; if
k>L they already cover the whole segment. Hence

```
#{i:x_i<=2^k} <= k+3*2^(39k/40) <= 4*2^(39k/40).      (2)
```

For the last step k<=2^(39k/40) follows from k=1,2 and induction
using (k+1)/k<=3/2<2^(39/40) for k>=2, with certificate
3^40<2^79. The k=0 bound is immediate by distinctness.
Summing the dyadic shells [2^j,2^(j+1)) for j>=0 in (2) gives

```
sum_(i=0)^L 1/x_i
 <= 4*2^(39/40)/(1-2^(-1/40)) < K_0,
K_0=8/(1-2^(-1/40)).                                  (3)
```

This proof uses integer residue counting and distinct actual endpoints.
It does not apply to changing realizers or a repeated cycle. Its
threshold must lie strictly between 1/2 and log_3 2, an interval
unavailable for multiplier five.

## Two exact products and the real boundary

Let O_t count odd inputs before time t, set a_t=3^O_t/2^t,
y_t=x_t+1 and Y_t=y_t/a_t. The finite identities are

```
Y_n=y_0+sum_(t<n, x_t even) 1/a_t,
Y_n/y_0=product_(t<n, x_t even)(1+1/y_t),
x_n/a_n=x_0*product_(t<n, x_t odd)(1+1/(3x_t)).         (4)
```

They follow directly from the two affine rules. On a divergent orbit
all states are distinct, and (3) implies sum_even 1/y_t<=K_0.
Since log(1+u)<=u, Y_n increases to a positive finite real limit L.
The second coordinate gives the sharper uniform bound

```
x_n/a_n <= x_0*exp(K_0/3).
```

Divergence then implies a_n tends to infinity, so Y_n and x_n/a_n
have the same real limit, with

```
x_0+1 <= L <= x_0*exp(K_0/3).
```

For any finite distinct prefix, x_n+1<=2x_n also gives
1<=Y_n/y_0<=2*x_0*exp(K_0/3)/(x_0+1). These conclusions do not
need H1.

As rational numbers, however, Y_n=2^n y_n/3^O_n tends to zero
in Q_2 because y_n is integral. The positive real limit and zero
2-adic limit are different values in different completions. The
finite identities do not identify them or justify dropping a real
boundary term.

## Height of the selected packet

Start at an actual anchor x_0+1=2^d_0 M_0 and end at a later
selected anchor x_t+1=2^d_r M_r. Use D,K from the selected
stretch identity (1) of the [sketch](_index.md). Here D=O_t and
K=t+d_r-d_0, because G_i counts every letter between the selected
run's exit and the next anchor. Thus

```
Omega=Y_t/y_0=(2^K M_r)/(3^D M_0),
1<=Omega<=2*exp(K_0/3).                               (5)
```

The largest positive coordinate H lies between the bank term
3^D M_0 and the whole sum 2^K M_r. Taking logarithms in (5) proves

```
log2 H=alpha*D+log2 M_0+theta,
0<=theta<=1+K_0/(3 ln 2),  alpha=log2 3.               (6)
```

The difference between the height-priced score and
K-(1+epsilon)log2 M_0-sum log2 A_i-epsilon*alpha*D is
-epsilon*theta, bounded independently of the number of stretches.
The remaining arithmetic loss can still grow with that number;
(6) makes its required form exact without estimating it.
