---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/selection
title: "Short source-avoiding selection and its finite tests"
desc: "The cone and spanning conditions remain open despite exact factor, projection and finite basis repairs."
tags: []
sources: []
created: 2026-10-27T23:16:45Z
updated: 2026-10-28T01:39:26Z
---

# Short source-avoiding selection and its finite tests

***

Use the notation and exact paid bounds of the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/_index|rectangular construction]].

## Two precise selection mechanisms

The spanning supplier asks for $n+1$ rationally independent integral vectors
with $\|r\|_\infty\le3^{4n^2+4n}$, cofinally in $n$. Its larger price
still leaves margin greater than $3n^2$. Rank two then prevents every
member of the family from lying on the source line. The family need not be
a saturated lattice basis. A general paid spanning family with unbounded
actual margin would suffice as well.

A different sufficient condition needs only one vector. If $h$ is its first
nonzero index and $t=q^Mz$, the condition

$$\sum_{k>h}|r_k|t^{k-h}\le |r_h|/2\tag{CONE}$$

gives $Q(z)\ne0$. Since the real partial sums in
$P(z)=\sum r_kt^kS_{M-k}$ lie in $[1,243/115]$, it also gives

$$\left|\frac{P(z)}{Q(z)}\right|\le3\cdot\frac{243}{115}<7.$$

The positive accelerated source has $128\mid b_0$ and $b_0\ge128$, so
$1+b_0\ge129$ and this pair avoids it. The reflected value $1-b_0\le-127$
is avoided too. Cofinal vectors satisfying CONE and the tight coefficient
bound would therefore suffice. This uses only finite real sums, not equality
of infinite values in different fields. Neither uniform selection is proved. The [[theory/models_computation/burst_compression/L4474_real_gap_source_avoidance/_index|explicit real-gap consumer]]
is weaker than CONE and uses a rational bound on the entire real remainder.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/selection_limits|exact cone failure and tested repairs]]
retain that distinction.

## Counterexamples and repairs at their exact scope

[[theory/models_computation/burst_compression/L4472_tight_spanning_bound/_index|L4472 refutes the all-word, all-order tight spanning bound]]:
at $n=3$ and local word $001000000$, every nonzero last coordinate is
divisible by $3^{20}>B_3$. This is a genuine obstruction to a spanning
family inside $B_3$, while leaving cofinal orders and the larger budget open.

A nonzero short polynomial vector can have $P(z)=Q(z)=0$. Explicit Gaussian
examples inside the tight bound occur at $n=16,24,32$. The primitive factor
$bT-a$, with $a=2^{3M+7}$ and $b=3^{2M+5}$, can always be removed from
the normalized polynomial, reducing its norm by at least $b-a$ and preserving
the local equations. This closes the zero-pair failure, but not the source-line
selection. A doubly factored Thue--Morse example tests repeated removal too.

Nor does the tight norm bound alone imply CONE. At $n=3$ and local words
$000000011$ or $100000011$, the vector
$(-729,12257,5399,-55503,45927,0,0)$ is inside that bound but fails CONE.
Its actual quotient still lies between one and three. Other short kernel
vectors supply CONE on these examples.

The crude bound using only $|r_h|\ge1$ would need
$B_nt/(1-t)\le1/2$. Since $\log B_n$ is quadratic while $-\log t$ is
linear in $M$, this pushes $M$ to order $n^2$. The corresponding sufficient
margin has a negative term $-(\log_2 3-3/2)M^2$, and loses at that scale.
It does not rule out control of the *actual* coefficient ratios at $M=8n$.

## Exact finite selection tests

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/evidence/_index|rerunnable evidence]] checks all local words through $n=5$:

| n | Local words | Largest reduced-basis coefficient bit length | Returned full bases outside the tight bound |
| ---: | ---: | ---: | ---: |
| 1 | 8 | 4 | 0 |
| 2 | 64 | 14 | 0 |
| 3 | 512 | 32 | 26 |
| 4 | 4096 | 59 | 2 |
| 5 | 32768 | 93 | 6 |

Every tested full basis meets the repaired bound, and every pattern has a
tight-bound CONE vector. Only the projection counterexample proves failure
of *every* tight spanning family on its input; an algorithm's returned
basis exceeding the bound proves less. All twenty full-basis samples at
$n=4,8,12,16$, in the ramp, center-defect, edge-defect, Thue--Morse and
fixed binary-sample classes, meet even the tight bound. No finite coverage
is promoted to a uniform or cofinal assertion.

The retained larger forms illustrate the gain after every evaluated price:

| Word | M | n | d | Coefficient bits | Primitive height bits | Error valuation | Gain lower bound |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Thue--Morse | 80 | 8 | 12 | 124 | 11022 | 12383 | 1361 |
| Thue--Morse | 160 | 16 | 24 | 538 | 42859 | 47799 | 4940 |
| Thue--Morse | 320 | 24 | 36 | 1245 | 167138 | 180017 | 12879 |
| Thue--Morse | 640 | 32 | 48 | 2252 | 658405 | 682471 | 24066 |
| Thue--Morse | 128 | 16 | 32 | 526 | 28083 | 32120 | 4037 |
| Fixed binary sample | 128 | 16 | 32 | 527 | 28147 | 32119 | 3972 |

The full set contains 59 exact vectors, all satisfying CONE. The input
vectors allow fast replay without rediscovering their kernels. The mathematical
uniform coefficient theorem is proved independently of these samples.
