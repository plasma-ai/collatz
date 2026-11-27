---
name: theory/spine_potential/L11956_uniform_band_moment_consumer/_proof
desc: "Complete author argument for L11956 at its stated scope."
tags: []
sources: []
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:10:00Z
---

# theory/spine_potential/L11956_uniform_band_moment_consumer/_proof

***

Write x_t=T^t(E). Multiplying the exact step identities gives

```text
x_t = E lambda_t(E) product_(i<t, x_i odd)(1+1/(3x_i)).
```

Before a first repeated state, the odd inputs are distinct positive odd
integers. The decreasing factors therefore give, with an absolute C,

```text
product_(i<t, x_i odd)(1+1/(3x_i))
 <= product_(j=0..t-1)(1+1/(6j+3)) <= C(t+1)^(1/6).
```

The last bound follows from log(1+a)<=a and the harmonic sum over odd
integers. The use of t+1 includes t=0. If E belongs to B_K, the uniform
moment bound implies lambda_t(E)^q<=2^K U<=EU. Hence each of the first G
distinct states is at most C U^(1/q) E^(1+1/q) G^(1/6). On the other hand,
G distinct positive integers have maximum at least G. Thus

```text
G^(5/6) <= C U^(1/q) E^(1+1/q).
```

An infinite nonrepeating orbit is impossible. Apply this inequality to
the states before the first repetition to bound its index. Substitution
into the preceding value bound gives the same exponent for the maximum.
Determinism pays the entire eventual cycle: no value after repetition is
new. At q=1/4 the exponent is 6.

For the equivalence, a deterministic nonperiodic orbit in the positive
integers is injective. It eventually leaves each finite set and therefore
tends to infinity. Thus L529 is equivalent to every positive orbit being
eventually periodic. Along a bounded orbit the exact product is at least
one, so lambda_t(E)<=x_t/E is bounded. A finite band then has a finite
all-time moment bound. Conversely, a bound for the one band containing a
hypothetical nonperiodic E gives a uniform-in-time bound on that E's
lambda, contradicting the same distinct-integer argument.

The uniform quantitative hypothesis is sufficient, and is not proved
necessary. In particular this argument does not infer any sum over all
sources from individual excursion bounds. Positivity, integrality and
the one unchanged original E enter in the two counting inequalities;
neither a 2-adic trajectory nor a sequence of changing sources satisfies
them. For the minus map the positive fixed point 1 has an expanding
multiplier, so the premise fails. For the five map the exact free-band
mean grows, so its uniform premise also fails.

**Verification record.** Complete author argument, tier 0. [[research/spine_potential/late_source_green/band_renewal/evidence/_index|The evidence scope]] distinguishes exact finite certificates from floating diagnostics. Neither supplies independent standing or proves an open uniform supplier.
