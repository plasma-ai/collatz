---
name: research/models_computation/native_source_modules/argument
title: "A complete native source argument with its height gap"
desc: "Nonzero native forms and cofinal unit orders are available; their primitive height, cycle coverage and the seven other consumer transfers remain open."
tags: []
sources: []
created: 2026-10-29T06:00:00Z
updated: 2026-10-29T20:27:53Z
---

# A complete native source argument with its height gap

The objective is a uniform arithmetic tool at one positive ordinary integer,
paying every original endpoint, coefficient, denominator and primitive content.
The native construction below acts directly on a hypothetical divergent
shortcut orbit. Its nonvanishing and cofinal degree selection are proved at
author standing. Its useful height is open. No full divergence or cycle exclusion,
independent verification, or strictly weaker keystone is asserted.

## End-to-end native argument

1. Fix one hypothetical nonperiodic positive integer shortcut orbit from
   (x_0). Put (e_j=x_j mod 2) and (o_j=sum_(i<j)e_i). Both complete
   representations are retained:

   ```text
   2*x_(j+1)=x_j+e_j*((a-1)*x_j+b),
   y_j=x_j/a^o_j,
   2*y_(j+1)=y_j+b*e_j/a^o_(j+1).
   ```

   These identities use every correction and the actual terminal value.
   No endpoint is replaced by a unit. Normalized coefficients retain their
   full odd denominators.

2. For either state sequence (z_j), let (E_M) be its complete correction
   polynomial. The exact identity is (x_0+E_M(2)=2^M z_M).
   [[theory/models_computation/L11171_native_source_modules/_index|L11171
   gives the full source-zero module]], with determinant (X^M(X-2)).
   Its differential has nonzero original value (-2^M), and reducing it by
   the entire source-zero module preserves that value and contact (M-1).
   Complete clearing and polynomial-content division give a primitive
   integral pair with a nonzero value divisible by (2^{M-1}).

3. [[theory/models_computation/L11172_native_unit_hankel_orders/_index|L11172
   gives cofinal unit Hankel orders]] at this same hypothetical source.
   It uses the literal parity sequence modulo two and the fact that eventual
   parity periodicity forces eventual ordinary orbit periodicity. At such
   orders (n), put (M=2n-1). Both reduced module degrees are (n), so
   the useful remainder has degree at most (n-1) and precision (2n-2).
   This proves cofinal existence of useful values, with no adjacent-unit,
   nonzero-head or height assertion.

4. **[GAP 1] Primitive useful height.** A sufficient bound at infinitely many
   such orders is

   ```text
   ||A||1+||P||1 <= C(x0)*2^(n-1)*exp(-epsilon*n),
   epsilon>0, C(x0)<infinity,
   ```

   for an integral polynomial-primitive contact pair with nonzero value.
   This is the precise open statement
   [[theory/models_computation/L11176_native_useful_height/_index|L11176]].
   The evaluation point is two, so coefficients cost up to (2^{n-1}).
   A height estimate from a fixed-ratio construction with evaluation point
   below one cannot be substituted.

5. Conditional on that bound, the complete polynomial bill satisfies

   ```text
   0 < |x0*A(2)+P(2)|
     <= x0*sum |A_i|*2^i + sum |P_i|*2^i
     <= (x0+1)*C(x0)*2^(2n-2)*exp(-epsilon*n).
   ```

   For large selected (n) this is less than its divisor (2^{2n-2}),
   contradicting ordinary integrality. The same contradiction can be written
   after dividing the full original affine content; its two-part reduces the
   guaranteed precision and its odd part refunds ordinary size.

6. The universally quantified hypothetical-divergent-source supplier is
   equivalent to absence of divergent positive ternary orbits: the consumer
   proves one direction, and absence of such orbits makes the conditional
   supplier vacuous. It is therefore not a strictly weaker keystone.
   The tool acting on this equivalent form is a quantitative lift from the
   actual source-value quotient, or an estimate for its completely priced
   inverse Hankel scalar. **[GAP 2]** Nontrivial cycles and admissible
   generation and occurrence on every other forbidden orbit remain separate.

The fixed-ratio construction
[[theory/models_computation/fixed_source_rigidity/L11283_cofinal_useful_module_pairs/_index|L11283]]
provides the related full-module mechanism for binary carries. The native
identities and finite-field selection above are proved directly. Its
[[theory/models_computation/fixed_source_rigidity/L11284_binary_primitive_remainder_height/_index|open binary height]]
has a different evaluation weight; it is not a premise of the native bound.

## Repairs and their exact outcomes

The full module repairs the formal-nonzero versus evaluated-nonzero problem.
Its remainder can nevertheless have large rational height. Odd normalization
reduces several finite prices, but introduces exact denominators that must
be cleared before any integer-lattice calculation. Saturated contact kernels
impose this integrality before lattice reduction. Coupling both complete
representations enlarges the coefficient space without discarding either
endpoint; it still does not bound the least useful class.

[[theory/models_computation/L11173_native_contact_saturation/_index|L11173
proves exact full-width saturation]]. Once degree (m-1) is allowed and
an internal state is odd, every primitive original congruence modulo (2^m)
has an odd-content contact lift. In particular the nonconstant original
form ((1,2^m-x_0)) reaches value and triangle bill (2^m) when (2^m>x_0).
This is equality at the integer boundary. It neither supplies a strict gain
nor bounds the weighted polynomial lift. The obstruction concerns this
unrestricted-width shortcut; it does not refute a height estimate conditioned
on an infinite divergent source.

The [useful-quotient construction](quotients.md) computes the exact image
of the low-degree integral contact lattice under

```text
Phi(A,B,P)=(G/2^m,(A+B)(2)),
G=x0*(A+B)(2)+P(2).
```

When its Hermite basis is ((g,r),(0,D)), a nonzero useful generator is a
coset of the full value-zero lattice. A prescribed diagonal image lifts a
multiple of ((1,2^m-x_0)). Neither the image index nor this exact
representative pays its coefficient cost. Nearest-plane and finite reduction
give upper bounds for representatives, never certified minima.

[[theory/models_computation/L11175_native_radius_balance/_index|L11175
uses the divergence hypothesis at the real place]]: for (b=1),

```text
t_j=2^j*x_j/a^o_j,
t_(j+1)/t_j=1+e_j/(a*x_j),
log t_j=o(j).
```

The real radius of the normalized state series is exactly two. Its exact
odd denominators give an odd-prime radius whose product with two is at most
one. The real determinant saving and the termwise odd clearing ceiling
cancel to quadratic leading order at critical odd density. A theorem about
the least actual clearing and its content could improve that ceiling;
real subexponential growth alone does not.
For a hypothetical divergent positive ternary source, the
[distinct-path boundary argument](boundary_compactness.md) strengthens the
real normalization to a finite positive limit. Its compact difference
operator does not remove the actual odd denominator or control the
useful inverse direction. The precise paid determinant and directional
first tests leave the same source-price gap open.

[[theory/models_computation/L11174_native_hankel_primitive_price/_index|L11174
gives the complete price of a source-affine Hankel determinant]]. Its raw
precision is (n^2), but both affine coefficients have compulsory content
at least (2^{(n-1)^2}). Rescaling alone leaves at most (2n-1) bits.
Additional determinant valuation is retained and must be paid with the same
coefficients. At a nonzero order the remaining primitive pair is, up to sign,

```text
(p,2^(2n-1)*q-x0*p)/2^c,
p/q = v^t H_n^(-1)v in lowest terms,
v_i=2^(n-1-i), q>0, c=min(v2(p),2n-1).
```

Use (c=2n-1) when (p=0). Its gain is exactly

```text
2n-1+v2(q)-log2(x0*|p|+|2^(2n-1)*q-x0*p|)
    <= -log2 odd(q).
```

The largest local Smith exponent bounds (v_2(q)); the sum of all
determinant exponents does not survive as free precision. At the cofinal
unit orders (q) is odd. This is a selection improvement and an exact
price reduction, not a bound for that denominator or for its signed norm.
**[GAP 3]** A source-conditioned estimate forcing an impossible strict
price remains open in this scalar or inhomogeneous formulation.

## Exact contact, finite prime data and the continuous supplier

The [full-conductor coordinates](full_conductor.md) give a second precise
version of the inverse problem, retaining the complete rational norm
F_d(u,v) at every unit parity order. Let nu_d=min_real_u F_d(u,1),
mu_d=min_odd_u,v F_d(u,v), and sigma_d=F_d(1,0). The
[exact signed-contact argument](dyadic_contact.md) proves, on a hypothetical
literal ternary divergent source with bounded completion L(N),

```text
nu_d/4^d-1 >= N/(L(N)(L(N)-N))*(4/9)^d
```

eventually at every unit order. **[GAP 5]** A cofinal upper excess
o((4/9)^d) would contradict this bound. Universally conditioned on
literal divergence this supplier is again L529-equivalent, by the
consumer and vacuity. Its acting tool is an estimate for the exact
unit-offset kernel's real minimizing breakpoint and signed coefficient
mass. No such estimate is proved. Integral-form applications separately
pay the odd-image selection cost: nu<=mu<=theta<=nu+sigma, and
theta<3nu is a sufficient certificate for mu=theta with endpoint image
v=1. A real contradiction does not itself require that rounding step.

Finite coefficient congruences do not preserve this signed excess:
[[theory/models_computation/L12344_dyadic_contact_floor/_index|L12344 constructs positive relaxed rows exactly at the floor]],
with complete denominator payment and actual affine-content refund.
The [fixed-source offset controls](exact_offset.md) also rule out deriving
the desired upper bound solely from positive ordinary states, bounded
completion, actual odd-count normalization and any fixed finite prime
depths. They retain those properties but alter the exact offset +1.
Every exact higher-layer carry equation remains available for a repair;
its elementary integer quantum is divided by the full content D, so it
does not give a unit-sized gap in the refunded norm.

There is also a concrete source-comparison branch.
[[theory/models_computation/L12347_proper_completion_guarded_donor/_index|L12347 supplies a global minimizing divergent completion and a guarded donor]].
Its complete native clocks give the factor 5/6 only under the stated
14-block prefix, modulo-three guard and infinite two-block future.
**[GAP 6]** An arbitrary minimizing source has not been placed in that
cylinder; other classes and later-anchor incoming clocks still need
their own original-paid donors. This does not close the universal
occurrence requirement in GAP 4.

## Source envelopes and primitive endpoint refresh

The [source-envelope argument](inverse_geometry.md) expresses the real
useful price as a finite projective minimum and an exact weighted-median
problem. Both native source lifts and unit-order changes can raise or
lower it. Wide exact contacts approach the full-value floor, but neither
their odd endpoint nor balanced projection is free. Fixed old anchors
with bounded raw endpoint image have an exact alternative: diverging
paid price or bounded primitive conductor.

The [complete endpoint refresh](endpoint_refresh.md) repairs that image
problem for a different family. Actual old parity units produce full
primitive pair (U,2^M-N U), U odd, with conductor M at every later cut.
All clearing is refunded by the entire original gcd, and the polynomial
row is an old contact shifted by M-Q plus a complete source-zero
correction. Its optimized price differs from the old finite price by
at most L(1+J)2^(-M), with the full inverse constant J retained.
Literal ordinary-source parity rank is acquired by an explicit
exponential cut bound. These are author proofs, not a uniform price
supplier. **[GAP 7]** A signed cancellation estimate at near-balanced
width and payment for the two highest coefficients remain unproved.
An old exact floor cannot reach balanced width; the ordinary even-run
ceiling forces b<(1-log_3 2)Q+log_3(N+1). The real near-floor family
and the primitive endpoint family cannot have their separate benefits
combined without proving this missing norm bound.

## Exact tests

The shared [finite evidence](evidence/_index.md) replays seven groups,
324 instances in total. It retains positive sources 27 and 871, the ternary
cycle through 1, the exact (3x-1) cycles through 5 and 17, and the
(5x+1) cycles through 13 and 17 wherever the stated group includes them.
The full module has 56 instances, with 31 normal orders. Normalized
differentials have 35. Saturated two-polynomial contacts have 56, and
coupled contacts 22. The explicit full-width construction has 14.

The useful-quotient test has 78 instances through order 40; 65 have rank-two
images and pass the prescribed-boundary construction. The source-affine
Hankel test has 63 instances, 30 normal and 17 unit. It checks complete
coefficient clearing, forced content, the reduced inverse scalar and local
Smith bounds. These are finite candidate prices, not asymptotic estimates.

At order 24 the coupled useful-generator polynomial bills exceed (2^{46})
by about 9.10 bits for source 27 and 19.97 bits for 871. The prescribed
boundary bills, after refunding their full original content, exceed it by
about 10.23 and 22.32 bits. At order 40 the corresponding latter excesses
are about 8.19 and 9.45 bits. These upper bounds certify representatives;
they do not prove optimality or a positive asymptotic rate.

For the source-affine determinant at order 24, the full content valuations
are 531 and 529, leaving rescaling-only precisions 45 and 47 from the raw
576. The reduced scalar's odd denominator has respectively 47 and 80 bits.
At order 40 these denominators have 215 and 171 bits and the local Smith
maximum is zero. Decimal values are diagnostic summaries of exact integers;
no proof predicate uses a floating logarithm.

## Controls, integrality and remaining applications

Every prefix belongs to the unchanged ordinary original. Integer endpoint
differences force a periodic parity path to be periodic; this step fails for
arbitrary rational or two-adic endpoints. The signed and quinary cycles
have rational state series and fail the cofinal-unit premise. At their finite
normal orders the complete bills still pay their divisor. The real-place
estimate and the content identities also hold for a hypothetical divergent
quinary path, so they contain no ternary-specific exclusion by themselves.

The following applications of a uniform source tool remain distinct. The
[[research/models_computation/source_jet_filters/argument|source-filter
argument]] states the existing complete interfaces; the native degree and
unit-order results above do not discharge them.

| Consumer | Exact obligation still open |
| --- | --- |
| GE binary clock | An explicit source-paid credit for R_*=bitlen(t^100)-200B+105r at the true unchanged inverse root, across time and switches; an absolute floor is a stronger comparison, not the required target. |
| Three-ratio nonresonance | A useful short row at each required original in the (243/128), (9/8) and (2187/2048) languages, with full native chart denominators and contents. The fixed-ratio evaluation weight differs from the native value two. |
| Mixed-block phase | Cofinal control of the entire cumulative integral of the signed increment, including all intervening shallow blocks, connectors and endpoint prices. |
| Thue reset | A paid estimate for every term and the nonunit endpoint in (2^{T_i}M_i=3^{S_i}M+E_i); special-tape exclusion does not supply arbitrary H1 tapes or their acquisition. |
| Fixed original residue | Exclusion of canonical-residue stabilization from actual H1 arithmetic, or complete epoch prices including outside factors, full carry differences and primitive refunds. |
| Native re-entry | An originally affordable actual donor return or merger after departure from a compact chart; a finite lift or individual height lower bound is insufficient. |
| Common-endpoint tail | A collective population, capped moment or primitive-run estimate uniform across all original sources; per-source constants alone do not supply it. |

For the full conjecture, a construction must conditionally generate and
encounter a nonzero primitive (an+b) at the unchanged forbidden original,
with v2(an+b)>=K and (|an+b|<2^K). **[GAP 4]** Admissible
generation, universal occurrence, mixed-source stabilization and nontrivial
cycle coverage remain open. None follows merely from a useful finite native
module representative.

The [complete multiplier construction](surplus_degree.md) supplies exact
degree elimination and its full source images. Mixing endpoint-one refresh
banks retains a constant-head constraint; a complete zero-image correction
removes it, but the entire balanced useful space still pays more than
14.625 times its divisor at the specified native cut. Free compression
fails there even with arbitrary endpoint and content refunds.

A direct repair uses surplus degree D whenever
3^(D+1)(N+1)<2^M. The complete signed lower bound still holds, leaving
linearly many free multiplier coefficients when D/M is strictly between
1/2 and log_3 2. Seventeen fully paid finite constructions include seven
certified real minima; they supply no cofinal upper rate. The
[first-odd source estimate](first_odd.md) uses the exact native even rule
to strengthen the separation to a source constant times (2/3)^D, or
the reciprocal of the largest actual early odd part. Its complete
head-kernel minimum has the same vanishing-rate requirement as the full
contact price, with every tail coefficient restored in the proof.
The next test is an original-source radial overlap estimate for the high
window columns at this weaker required scale. Nine exact nonrepeating
minima and six head reductions supply finite tests, without a cofinal
upper. Weighted-median dispersion in the
balanced inverse remains another live form. Source-specific estimates also need explicit transfers
to collective or mixed-source consumers; finite local depth and
ordinary-source existence alone do not provide them.
