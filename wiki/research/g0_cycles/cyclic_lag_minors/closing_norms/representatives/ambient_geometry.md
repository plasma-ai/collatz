---
name: research/g0_cycles/cyclic_lag_minors/closing_norms/representatives/ambient_geometry
desc: "The charged Euclidean covering threshold fails for the full real quotient, without excluding discrete or source-conditioned selection."
tags: []
sources: []
created: 2026-10-29T09:30:00Z
updated: 2026-10-29T09:30:00Z
---

# research/g0_cycles/cyclic_lag_minors/closing_norms/representatives/ambient_geometry

***

Let O=Z[beta], beta^K=2, gamma=beta^A-mu, gcd(A,K)=1 and
D=|Norm gamma|>0. In the real embedding use the real conjugates and
sqrt(2) times the real and imaginary parts at one conjugate of each
complex pair. The discriminant of the power basis is

    Delta=K^K 2^(K-1).

This follows by multiplying K beta_j^(K-1) over the K roots. The
covolumes of O and gamma O are sqrt(Delta) and D sqrt(Delta).
The power-basis order is the actual lattice; no maximal-order index
has been dropped.

For the embedding vector v of F, arithmetic-geometric mean gives

    |Norm F| <= (||v||/sqrt(K))^K.

There are K squared-modulus terms, with each complex modulus counted
twice. The same inequality holds with fixed positive weights of product
one, provided the two coordinates of each complex pair have equal weights.
Such a weighting has determinant one and preserves the covolume.

A strict Euclidean radius sqrt(K) D^(1/K) suffices for |Norm F|<D.
Its ball volume divided by the covolume of gamma O is

    V_K / 2^((K-1)/2),

where V_K is the unit K-ball volume. This is below one for K>=6:
use V_6=pi^3/6 and V_7=16pi^3/105, and then the ratio at K+2 divided
by the ratio at K is pi/(K+2)<1. Thus translates of this ball cannot
cover the entire real quotient. Equivalently, integrating their indicator
functions over a fundamental cell gives mean coverage below one.

This excludes only a uniform covering-radius argument at that sufficient
threshold for the whole real quotient and a fixed system of these weights.
Even the D discrete classes of O/gamma O are a smaller set and may behave
differently. Actual word targets, source-varying weights, native-divisibility
gains and product-shaped regions also remain outside the conclusion.
This is not an obstruction to every selected determinant or minor.

[[research/g0_cycles/cyclic_lag_minors/closing_norms/representatives/finite_tests|The exact finite embedding proposals]]
fail their long-source thresholds, but do not prove this broader selection
impossible. A source-conditioned joint size estimate remains open.
