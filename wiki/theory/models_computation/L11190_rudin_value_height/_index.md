---
name: theory/models_computation/L11190_rudin_value_height
title: "Explicit quadratic Rudin value bounds"
desc: "A six-monomial polynomial certificate gives uniform quadratic dyadic value bounds at three binary ratios, with complete source prices."
tags: []
sources: []
id: L11190
statement: |
  Let r_n=(-1)^popcount(n & (n>>1)), s_n=(-1)^n*r_n, and
  R(z)=sum r_n*z^n, S(z)=sum s_n*z^n. Fix beta=q/p in (0,1),
  q=2^a with integer a>=1 and p odd. Put C=149614943796412416.
  For every nonzero P in Z[X,Y] of total degree at most two,
  put H=||P||_1.
  For every t=2^k, k>=0, satisfying
  (q^48/p^42)^t>C*H/(p-q)^2, one has
  v2(P(R(beta),S(beta)))<48*a*t, with values taken in Q_2.
  In particular, for (q,p)=(128,243),(8,9),(2048,2187), no
  nonzero rational polynomial of total degree at most two
  vanishes at (R(beta),S(beta)).
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T09:24:48Z
---

# Explicit quadratic Rudin value bounds

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11190_rudin_value_height/_proof|_proof]]: A six-monomial certificate proves the quadratic value bound; the linear calibration retains original charts, endpoints and primitive content.

***

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md)
derives the transfer, selects a nonzero determinant for every
coefficient vector, clears every denominator and proves its real and
dyadic bounds. Its finite polynomial certificates are retained with
the executable evidence. No lifting theorem is assumed.

**Conventions.** The norm is the sum of the absolute integer
coefficients, and v2(0)=infinity. The polynomial degree and the
certificate are fixed; H and the propagation depth are unrestricted.
For each displayed ratio q^48>p^42, so a sufficiently large power
of two t always satisfies the inequality. The certificate does not
give a positive margin at q/p=2/3.

**Source use.** The proof retains the complete native chart constants,
finite affine endpoints and the entire coefficient content. On a
prescribed Rudin block tape it constructs a nonzero primitive affine
form at one unchanged ordinary original and gives an explicit prefix
bound using the linear calibration. Linear independence and structured
linear-source exclusion are recorded as L1568; this card's theorem is
the quadratic value estimate. A nonzero filter may still collect to the zero value polynomial;
the hypothesis P!=0 is essential. The
[[research/models_computation/source_arithmetic_tools/mahler/applications|application interfaces]]
retain arbitrary-word acquisition and all other orbit classes as open.

**How to verify.** From the repository root run

```sh
uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part rudin_values
```

The finite check verifies the two exact polynomial certificates,
their integer thresholds, direct modular value tests and complete
chart/content examples. The infinite and all-coefficient conclusions
use the written determinant proof.

## Roadmap

The stated value bounds are closed at author standing. A
[[research/models_computation/source_arithmetic_tools/mahler/functional_system|transfer to the branching quadratic Thue source]]
and a representation of arbitrary native binary tapes remain open.
