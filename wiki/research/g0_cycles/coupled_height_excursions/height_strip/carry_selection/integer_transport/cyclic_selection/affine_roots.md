---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/affine_roots
desc: "Integral affine half-roots fix a primitive source and cannot be literal half words; moving the fixed point retains the selection problem."
tags: []
sources: []
created: 2026-10-28T04:55:18Z
updated: 2026-10-28T04:55:18Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/affine_roots

***

For a primitive positive rational unit source word w with totals (2t,2a),
put D=2^a-3^t>0 and M=2^a+3^t. Its affine map and positive-slope square root are

```text
F_w(x)=(3^(2t)*x+rho(w))/2^(2a),
G(x)=(3^t*x+b)/2^a,  b=rho(w)/M=D*x_0.
```

Squaring G proves the identity and uniqueness at the positive square-root
slope. The reduced source denominator f divides D*M. Since gcd(D,M)=1,
b is integral exactly when f divides D, which is the full-U condition
from [[theory/g0_cycles/L2691_modular_transport_conductor/_index|the complete conductor calculation]].

If b=rho(v) for a positive t-word of total a, the affine fixed point of
v is the same x_0. Every cyclic phase of v is an odd numerator divided
by odd D, so all its exponents are exact rational 2-adic valuations.
The deterministic source trajectory would return in t steps, contrary
to primitive period 2t. Thus literalizing the root while keeping the
source fixed point is impossible even at the rational full-U scope.
This observation does not forbid a different shorter cycle.

## Exact decoding and translated roots

The identity rho(v)=3^(t-1)+2^v_0*rho(v_1,...,v_(t-1)) forces
v_0=v2(b-3^(t-1)), because the suffix numerator is odd. Reject a
nonpositive difference or an exhausted positive-exponent budget, and
repeat. The final suffix must equal 1; the unused exponent total is
the final letter. This tests one coefficient exactly without enumerating
all words. Seven complete small coefficient languages verify the decoder.

At every rotation of the seventeen retained primitive source words, the
half-root either is nonintegral or fails this decoder. The missing-U
controls have root denominators 11,24917,1753,59,2741 and 439291 for
L1077. The W1016 and W2337 coefficients are integral but not literal.
A doubled fixed point has the literal root word (2), as it must when
primitivity is absent.

At actual forcing f, changing the root coefficient from f*b to f*b+D*k
moves its fixed point from f*x_0 to f*x_0+k. It no longer squares to the
source map. All 107 supplied strip targets have such a nonzero integral
k; their coefficients are exactly f*rho(v), and the decoder recovers v.
The two complete empty half cells from
[[theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/_index|L2113]]
show that arbitrary translations still do not supply a half word uniformly
in forcing. Selecting a translated root on one admitted ordinary source,
with the original legal strip and t seam, remains open.

The coefficient identity and decoder are elementary author deductions.
No external rational-cycle existence conjecture is used as a premise.
The same fixed-point/primitivity obstruction is generic; it supplies no
special separation from the known negative-forcing or multiplier-five
cycles.
