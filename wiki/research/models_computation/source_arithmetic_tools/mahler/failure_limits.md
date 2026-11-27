---
name: research/models_computation/source_arithmetic_tools/mahler/failure_limits
title: "Exact limits of the tested repairs"
desc: "Resonant components, zero directions and shifted constants identify failed shortcuts while preserving the open source-specific height and parameter problems."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T14:46:46Z
---

# Exact limits of the tested repairs

***

The [[research/models_computation/source_arithmetic_tools/mahler/construction|odd-coset construction]]
is live. The following failures delimit its predecessors and repairs;
none is a refutation of the uniform source-sensitive target.

| Attempt | Exact failure | What would reopen it |
| --- | --- | --- |
| Component count alone for quadratic sums | Theta(q,z)-z*Theta(q,qz)=1, including q=8/9,z=2/3 with positive deposits | Nonresonance and noncancellation, as in L11181 |
| Square-kernel cubic price as a universal obstruction | Rectangular saturated kernels have the quadratic bound L11179 | Already replaced by the rectangular construction |
| First minimum as a nonzero value | L11183 removes joint-zero pairs, but a nonzero pair can still vanish at the fixed source | Prove affordable source contact, a same-sign pair or the actual odd-coset bound |
| Index-two or saturation alone | The graph lattice on L11182's card has arbitrarily expensive odd vectors | Use source coefficient structure beyond volume |
| Finite evaluated argument closure | There are exactly 2^ell distinct arguments at depth ell | A functional or value identity that does not list the orbit |
| Finite regular nonlinear fixed-q recovery | Quadratic 3-poles contradict L11180 | Retain the parameter variable, use degree-one shifts, or find a value-only relation |
| Free source contact in a positive parameter pencil | Positive rational approximants to local roots have growing height | Quantitative contact minus full parameter-height and content cost |
| Positivity, strong log-concavity and two common-twisted components | L11189 has these properties at one fixed positive integer original | An unshared property of the actual source, with the full useful-value price |
| Small formal degree and coefficient height automatically select a useful pair | L11191 supplies identically zero pairs at the same leading height | A specified useful quotient-image selection with paid specialization |
| Ternary membership implies exact backward rows | A retained true-source container vector has four nonzero backward rows | Control their coupled congruence carries and full transport factor |
| An uncleared or single-generator dual estimate | Dyadic denominators change the character; one generator does not control all primal directions | The corrected integral character and a complete small dual frame |
| Repeated recurrence factors remove the full Thue tails | L11194 proves t=1 leakage of valuation 40m+18 for all m>=2 | Modulation-sensitive coefficients or a fully bounded odd-content refund |
| Indefinite local quadratic lifting supplies affordable height | The fixed-positive-integer control has the same local solvability | A source-specific nonlinear selection theorem with the full price |
| A different linear isotropic lattice repairs the same volume estimate | L11195 and eighteen exact pencils bound every such certificate adversely | Exceptional short directions, nonlinear sets or individual odd refunds |

The [[research/models_computation/source_arithmetic_tools/mahler/ternary_container|ternary analysis]]
states the exact uniform estimate still needed. The
[[research/models_computation/source_arithmetic_tools/mahler/quadratic_lifts|quadratic and partial-image analysis]]
keeps the nonlinear alternative and the affordable partial-row witnesses
at their finite scope. No universal cubic price theorem for all primitive
Cramer shapes or all-dimension quadratic impossibility theorem is proved.

## Three-place sizes and a missing residue estimate

For increasing columns j_0,...,j_(n-1), let Delta be the corresponding
minor of A and P_a its reversing assignment product. Put

```text
A=sum_t t*j_(n-1-t), B=sum_t t*j_t,
E_a=sum_t E_(J+t+j_(n-1-t)), E_s=sum_t E_(J+t+j_t),
k_t=J+t+j_(n-1-t),
N_k=(7*2^(5k+28)-51*3^(3k+15))/5.
```

For the actual source set m_k=1; for a common-twist control use its
positive multipliers. The exact binary and ternary assignment minima
give the identity

```text
|Delta|*2^(-v2(Delta))*3^(-v3(Delta))
 = |Delta/P_a| * product_t(N_(k_t)*m_(k_t))
   *3^(8(B-A)+E_s-E_a).
```

Indeed h_k=2^(38k+E_k)N_k/3^(30k+E_k+15). Divide the reversing
product by its binary power, and divide by the aligned product's
ternary power; the displayed exponent is their difference. N_k and
the control multipliers are prime to 6, so the left side is the
entire prime-to-6 integer part, without a content refund. The exact
replay checks 18 minors at n=4,5,6 on the actual Thue source and
the small common-twist control.

This size identity supplies neither simultaneous residues of the
cofactor ratios nor the lower-coordinate weighted Cramer metric in
L11185. A further product-formula application reproduces the same
identity. The missing input is a source-specific residue or
quotient-image estimate. Determinant size alone does not supply it, and the
actual-unit-source estimate is not refuted here.

## Testing a coordinate proxy and separate components

At n=12,d=20,J=28 a retained actual Thue direction has
|U|>||W lambda||, while a retained small common-twist direction
has full primitive pair (1,-1895), up to sign. Yet
|lambda_0|/||W lambda|| is strictly smaller for the actual direction.
Thus a smaller bottom coordinate does not distinguish the controlled
zero-value direction in this test. This does not refute every possible
coordinate inequality; the full U functional remains necessary for
the proposed slab test.

For both small and smooth common twists, nine supplied independent
directions are retained at these parameters. The first eight have
primitive pair (1,-1895), up to sign, and the ninth has nonzero value
at 1895. These are exact supplied directions, not certified shortest
vectors or successive minima.

One attempted repair separately cancels

```text
q^(tj) r^E_(J+t+j) z_s^(J+t+j) m_(J+t+j),
t=0,...,n-1, s=0,1.
```

At d=ceil(5n/3), J=floor(12n/5), this 2n-row matrix has full
column rank for n=4,6,8,10 on both the actual Thue source and the
small common-twist control. Widening to d=2n leaves a one-dimensional
kernel in each tested case. Its primitive original forms have positive
coefficient pairs, but fail the complete height budget:

| n | J | Original valuation, both sources | Actual height | Small-twist height |
| --- | --- | --- | --- | --- |
| 4 | 9 | 2741 | 3074 | 4560 |
| 6 | 14 | 5814 | 7327 | 10481 |
| 8 | 19 | 10016 | 13901 | 19414 |
| 10 | 24 | 15351 | 23267 | 31732 |

Height is the bit length of max(|a|,|b|), after the full denominator
and individual gcd. The retained vectors, exact ranks and complete
value checks are in
[[research/models_computation/source_arithmetic_tools/mahler/evidence/_index|the evidence]].
These finite failures do not rule out every wider structured
construction. A repair still needs a uniform useful image bound
distinguishing the actual source from the common-twist control.

## Fixed-weight shift escape

Keep a cancellation vector and its weights mu fixed, but replace the
heads by H_(J+s+j). Write Lambda_s=sum_j mu_j*(S-H_(J+s+j)).
The first n row cancellations give Lambda_s=Lambda_0 for 0<=s<=n.
The first possible escape is

```text
Lambda_n-Lambda_(n+1)=q^binom(J+n,2)*A_n*lambda.
```

Here A_n is the n-th row, not the cubic integer used in L11179.
The two retained exact zero vectors at (n,d,J)=(4,6,7) and
(8,16,14) have nonzero first escape. But U remains zero. Their
shifted original forms are constants; clearing denominators and
dividing the entire individual gcd gives (a,b)=(0,-1), with
valuation zero. The finite evidence replays all these identities.
Thus shifting cannot repair an arbitrary short coefficient-nonzero row.

For U nonzero, shifting by n+1 changes the odd-denominator upper bound
to 3^[8(binom(J+n,2)+nd)+O(J+n+d)]. Its additional quadratic
coefficient is h*(beta+1/2+c), greater than the available G_odd at
c=5/3,beta=12/5. This upper-bound method provides no paid shift
repair; it is not a lower bound forbidding all possible refinements.

## Weighted Padé and positive parameter tests

The decimated weighted function is D(q^4,r*q*z0^2), not the
unweighted Thue generating function. Finite square Padé tests through
order 12 include negative fully paid margins. Integer coefficients
and a scalar equation f(z)=A(z)/B(z)+C(z)f(z^d), used by classical
real reciprocal-integer Mahler interfaces, are absent here: the
quadratic 3-poles rule out that scalar equation. Nonzero unweighted
Hankel determinants alone do not control weighted coefficient height.
These finite failures are not an asymptotic impossibility theorem.

A nonpositive leading coefficient in the displayed m-component
upper bound likewise defeats only that sufficient estimate. In
particular it does not exclude every periodic tape, a sharper
content calculation, or a different approximant. Period length
alone is not a proved obstruction here.

The full positive two-geometric parameter pencil of L10750 retains
its positive-root guard and its bounded-order content classifications.
Its local projective roots have positive rational approximants with
arbitrarily high contact, at increasing height. A contact bound that
does not charge this height is false. Under a hypothetical positive
integer original, a fixed-order algebraic root estimate still charges
degree times parameter height. No saving uniform in order and shifts
has been proved. Late-start native pencil tests distinguish constant
and Thue tapes but do not refute the full parameter optimization.

These are separate missing inputs. The source-specific inhomogeneous
odd-coset bound and the
[[research/models_computation/source_arithmetic_tools/mahler/contact|affordable contact supplier]]
remain open. The
[[research/models_computation/source_arithmetic_tools/mahler/operator_limits|complete-price operator and subsum tests]]
rule out only their stated shortcuts. The positive-integer profile
control requires arithmetic beyond local valuations, and the
[[theory/models_computation/L11185_weighted_odd_dual_distance/_index|full weighted dual criterion]]
keeps the metric omitted by a scalar flag-residue shortcut. The full
parameter and two-variable nonlinear problems remain open.
