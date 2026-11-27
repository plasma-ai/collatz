---
name: research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/recovery_lattice
title: "Recovery lattices, residual renewal and native denominator resets"
desc: "Exact native divisibility constrains recovery; complete finite tests and a fixed-lattice obstruction leave supported affine denominator resets as the live forcing input."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# Recovery lattices, residual renewal and native denominator resets

This is an author-recorded investigation of the acquisition gap in the
[[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/_index|whole-L528 AF sketch]].
The fixed original is still
(133734320049626216811,308396621495008988467), paid at71 on
n=59718906902231428199135911. The body constants remain
C_a=1,C_v=2,c=1/2,C_J=1,eta=15/16, with4Jstar<X. No new initial
reservoir is selected for a later horizon.

## Native powers cannot be optimized independently

[[theory/g2_divergence/L12996_recovery_lattice_closure/_index|L12996 gives the exact recovery lattice]].
An old near triple M=uP,N=vQ,D=M-N produces a small complement
z=beta D from an old large value beta M. A different recovery m/d
uses its own native powers and an actual divisor d of the incoming
numerator core. With d1=d/gcd(d,D), common-native product L and
relative recovered value w=Dm/(dM), the two orientations satisfy

    w=1+kL/(d1M), or w=kL/(d1M)-N/M.

If0<w<=B and w!=1, then

    (PQ/L)d1 >= Q/((B+1)u).

Writing epsilon=uvD/M and delta=D/M, the right side is also
(1-delta)D/((B+1)epsilon). A strongly discounted old comparison
therefore demands substantial loss of common native powers or divisor
content beyond its remainder. This is a coupling constraint, not a
proof that all choices fail.

The explicit remainder6469705075 has old powers2^51,3^61 and
coefficients27052180247671169,479. At118 a different paid recovery
uses d=23, powers2^58,3^20, and coefficients631685,52217396953817;
another uses d=5, powers3^40,2^20, and coefficients2917,33821020263737737.
Both pay at140. They give concrete crossed-power escapes from the
same-power inverse obstruction. Their fixed-basis source and coefficient
support tests fail, so they are not complete affine AF blocks.

For fixed powers P,Q and a chosen d, the positive solutions are an
arithmetic progression: u=u0+kQ, v=v0+kP, where
u0=d P^(-1) modulo Q and v0=(u0P-d)/Q. Positivity, the size window,
u v price, actual incoming divisibility and terminal leading all restrict
the same k. Prime availability gives no bound on the first eligible k.
Changing powers changes this progression and succeeds finitely as above.

## Complete first test of residual renewal

The proposed repair recovers two large values from the same small carrier
and takes their positive difference as a new, smaller carrier. It permits
both endpoints to change. The five exact prefix inputs and complete
checker are retained with L12996; no discovery output is required.

The grid is71,104,109,112,118,140,148,149. A common superset has42403
colored primitive tuples. Its height bound dominates2 a_max^2 X at
each tested recovery cut, and its necessary price inequality uses the
minimum X over those cuts. Each candidate is rechecked at its own cut
with both leadings, complete Jstar, exponent15/16, next-grid-cut body,
and separate outgoing numerator and affine coefficient support.
The recovery domain permits d=1 and repeated originals. Its body-paid
counts do not assert strict source consumption or freshness; the negative
contraction tests therefore also cover those more restrictive choices.

The fixed affine basis is q0=q_(56,60), qb=q_(14,18), with
(qb-q0)/q0=-G/(2^42 U0), U0=13529602054643933915219999 and
G=70582147481. For every output q, its weight(q-q0)/(qb-q0)
must have numerator and denominator support from U0 and actual observed
pair differences; the denominator may also use the fixed factor11.
Output-numerator support is a separate condition.

| Carrier remainder | Paid recovery occurrences | Different from old large | Recovery has both support tests | Entire prefix has both support tests |
| --- | ---: | ---: | ---: | --- |
| 5 | 6 | 0 | 6 | yes |
| 1 | 4 | 0 | 4 | no |
| 37 | 5 | 1 | 4 | no |
| 15149 | 3 | 0 | 3 | no |
| 6469705075 | 13 | 10 | 0 | no |

These are occurrences at specified cuts, not distinct ratios. All31
recoveries use d dividing the old remainder; none consumes any initial
U0 factor or raises both native powers while changing the old large
value. None differs from the old large value by less than the small
carrier. No two paid recoveries on consecutive grid cuts differ by
less than that carrier either. Thus neither residual-renewal test
produces even a contracted value in this finite domain.

The support distinction prevents an erroneous extension claim. The
remainder1 and remainder37 prefixes fail coefficient support at109.
The remainder15149 prefix fails both support tests at112. The large
remainder prefix also has source/coefficient failures. Only the
remainder5 prefix satisfies both support conditions throughout, and
its recoveries merely restore the old endpoint. Addition of supported
expressions does not preserve multiplicative support.

These are exact finite failures. They do not cover all cuts, all actual
return bases or all positive sources, and do not give an H2 exit.

## The replacement has a structural failure

L12996 proves that a strict residual contraction from two recoveries
decreases the positive integer numerator core. More generally, recovery
and positive-difference closure preserves a lower bound on both native
valuations and an upper divisibility bound on the nonnative denominator.
It therefore remains in one fixed rational lattice. On a source with
bounded X_t/P_t, the value body leaves finitely many such originals,
and three-map fixed-row expiry eliminates them all after finite time.
Variable block lengths and growing nonnative prime support do not fix
this particular closure.

Native denominator resets escape its hypothesis. The successful
[[theory/g2_divergence/L12993_paid_affine_return_blocks/_index|L12993 schedules]]
have consecutive changes in(v2,v3)

    qA/q0=(-23,+6), qB/qA=(+15,-14),
    qC/qB=(+15,-8), qD/qB=(+25,-20).

They pass full source support, price, both current leadings and terminal
payment with the same root. Thus the closure obstruction cannot be
promoted to an obstruction to all affine operations. This is an already
tested repair, not a proposed relaxation with no finite witness.

## Open link and next attack

From a fixed paid prefix on the least divergent positive H2 source,
select an observed return basis, supported affine coefficient, incoming
divisor and native pair so that a denominator reset also satisfies the
complete approximation price and the next-cut body. If this is impossible,
derive an actual descent or a smaller positive divergent H2 source.
An empty bank or an exhausted core is not such an exit.

The first test of this joint affine repair succeeds in L12993. The open
task is to force its repeated acquisition using shallow full-pd anchors
and their whole-future inequality, with global leastness of the same n.
Neither the modular inverse progression nor the lattice constraint
currently connects those hypotheses to the needed coefficient. Wider
observed-return bases are permitted; the two-return finite producer is
not claimed necessary. This forcing step remains target-equivalent AF.

The lattice algebra works for other native pairs as algebra. Its expiry
application specifically uses32/27 for three; native five gives32/125.
The positive-integer completion input and actual dividends must remain
attached to one source. Formal bounded-defect H2 controls, rational
original values and varying finite lifts do not provide that input.
