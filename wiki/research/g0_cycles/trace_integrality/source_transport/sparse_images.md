---
name: research/g0_cycles/trace_integrality/source_transport/sparse_images
desc: "Exact signed and positive image families, rank counterexamples and the residual ordinary integrality requirement."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/trace_integrality/source_transport/sparse_images

***

## Coefficients, literal words and full denominators

In the full basis of L2646, P is a cyclic shift with wrap factor
2^d, d=gcd(K,A). The source vector has one positive power of two
in every coordinate. A multiplier is useful only if its image has
that form, the inverse basis change gives every positive exponent,
and the odd denominator is a unit at the full source modulus.
For ordinary b=1 that modulus is D, not just its square-free part.

In the coprime basis pi^K=2, single factors pi^j-1 or pi^j+1
cannot send a positive power vector to another such vector when
1<=j<K. A sum of two powers is a power only when they agree; a
positive difference is a power only when the larger is twice the
smaller. This would force P^j*f=f or P^j*f=2f respectively, which
contradicts the cycle's wrap after K/gcd(j,K) shifts. The same
argument applies to their inverses by exchanging source and target.

Products and quotients can escape this obstruction. For example,

```text
e=(1,2,1,3,2,1,3,1,3), v=(2,2,1,2,3,2,2,1,2),
(K,A)=(9,17), b=667, E=167,
Gamma=(1+pi)/(1+pi^3),
c=(2,0,2,1,0,-2,-1,0,1)/3.
```

The maximum decreases from 1919 to 1739, and no source-target phase
alignment lies in L2637's bounded feasible height box. The full
denominator is a unit at D, not merely at E. Thus the signed class
has useful images beyond that particular height construction. It
still does not force an image for every source.

## Cyclotomic inverses and rank

For Q=2^(-t)*P^r of positive degree u=dr-tK, use
Gamma=(I-Q+Q^2)^(-1)=(I+Q)/(I+Q^3). Its exact local power law is
(Qg)_i in {g_i,(Q^2g)_i}. The geometric formula in L2647 includes
all components of the algebra and the full odd denominator.

At d=1 and Q=P, odd K gives only three in the denominator support.
For even K, 6|K gives a unit scalar denominator; otherwise seven
can occur. General d and Q can introduce other bad primes. These
are checked individually, never discarded on parity grounds.

[[theory/g0_cycles/L2647_near_cell_trace_descent/_index|The maximum
theorem]] applies when (A-K*log_2(3))*(K-1)<d. It uses the entire
set of minimum weighted coordinates, so noncoprime ties cause no gap.
The full basis also gives odd-gcd examples such as the d=3, E=5
source on L2646. Restricting tests to even-even totals is unnecessary.

Unconditional signed decrease is false on the changed-forcing domain.
For (K,A)=(8,15), b=26207, the words
e=(1,2,1,2,1,2,1,5) and v=(1,4,1,3,1,1,1,3) have maxima
122731 and 124291. Their full-D-unit signed amplitudes are
(4,0,-4,0,4,0,3,0)/7. An additional coprime period-13 example has
maxima 50741741 and 52491545 at forcing 15182893. The exact rank
condition is therefore essential to the proposed same-period descent.

## Positive and product repairs

Nonnegative amplitudes on at least two shifts give strict convexity
and unconditional maximum decrease for a primitive source. The tested
family (I+Q)^s, 1<=s<=12, removes a common odd coordinate factor
only after checking that factor against the full modulus. In the
complete small census every word image occurs already at s=1.
Single-factor images require the two power exponents in every sum to
differ by one common H, and give the familiar two-level interpolation.

Products of two distinct positive factors allow nonsparse intermediate
vectors. Their tested domain supplies no source beyond single positive
averaging. Products of two cyclotomic inverses similarly permit
nonsparse intermediates. They supply nine sources outside the single
cyclotomic family, but all nine were already admitted by positive
averaging. The identities can telescope; at K=9,d=1,

```text
Phi(T)^(-1)*Phi(T^3)^(-1)=(1+T)/(1+T^9)=(1+T)/3.
```

There are new target operations, but zero new sources relative to the
tested union. Neither finite observation rules out arbitrary products
or ordinary-source admission by a different multiplier.

## Near-count and large-minimum controls

The exact input file evidence/assets/near_sources.json retains three
complete primitive words. All satisfy the count hypothesis; q denotes
the number of states below half their maximum.

| K | A | E | q | Minimum at rational unit forcing |
|---|---|---|---|---|
| 17 | 27 | 71 | 12 | 6669337/71515 |
| 41 | 65 | 19 | 15 | 13552474954596716437/22131145802542991 |
| 306 | 485 | 1 | 174 | Greater than 56582 |

The period-17 word is (1,1,1,2,3,1,2,1,2,2,1,1,1,3,2,1,2).
No member has an image under any tested single cyclotomic inverse,
any positive power through twelve, or any two distinct positive
factors. Periods 17 and 41 also fail all two-inverse products.
Period 306 was not tested against all two-inverse products.

The period-306 rational minimum additionally exceeds
K*(K-1)/(3 ln 2), certified by rational logarithm bounds. Thus even
that sufficient size hypothesis, positivity, count nearness and many
low phases do not imply admission in the tested families. Ordinary
b=1 integrality is absent. The exact remaining distinction is that
every ratio (Hf)_i/f_i must be an integer for the original vector,
not after a freely chosen common scaling b. These controls neither
settle that ordinary implication nor justify ignoring it.
