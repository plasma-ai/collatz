---
name: theory/models_computation/fixed_source_rigidity/L11303_proper_short_span_obstruction/_proof
title: "L11303: proof"
desc: "A primitive quotient certificate refutes a word-only spanning-or-monotonicity alternative; a five-term row still works at all three native ratios."
tags: []
sources: []
created: "2026-10-29T16:00:00Z"
updated: 2026-10-29T16:12:35Z
---

# L11303: proof

***

## Explicit word and primitive quotient

Let f(X)=X^9+X^6-X^4-X-1. Its binary order-nine recurrence has exactly
these six binary length-27 outputs from binary initial states:

    000000000000000000000000000
    000001010000111000111111001
    001000001010000111000111111
    010000010100001110001111110
    100000101000011100011111100
    100100000101000011100011111

Use the following48 zero-based channel indices:

    3,1,4,5,0,4,4,2,5,2,1,4,4,1,0,4,
    0,4,4,5,1,2,4,4,5,5,3,1,5,4,2,2,
    1,5,5,5,5,0,5,1,0,2,4,1,4,0,2,5.

Define e_(48a+b) to be bit a of channel b and retain1293=3k digits,
k=431,d=k+1=432,R=2k=862. The full word and the primitive quotient
vector are inputs in the owning evidence's assets/interleaved_word.json.
All relevant recurrence identities are recomputed exactly.

Let H_(r,j)=e_(r+j), 0<=r<=R,0<=j<k, and let C be its first d rows.
Exact rational elimination gives rank C=k. Divide the integer nullspace
generator of C^t by the gcd of all its coefficients, obtaining m_0.
The retained vector is checked against a fresh computation and satisfies

    C^t m_0=0, gcd(m_0)=1,
    ||m_0||_1>2^948>8*4^431=2^865.                 (1)

This uses the primitive vector, never the much larger unreduced multiplier.

## Reduction proves the entire short span

The interleaved word satisfies F=f(X^48), a monic degree-d recurrence
of norm5. Reducing X^a modulo f for a=0,...,17 gives remainder norms

    1,1,1,1,1,1,1,1,1,4,4,4,5,5,8,7,7,8.

For j<=862, write j=48a+b. The remainder of X^j modulo F is X^b times
that remainder with X replaced by X^48. There is no coefficient overlap.
Consequently every integer polynomial Lambda of degree at most R obeys

    ||rem_F Lambda||_1 <=8 ||Lambda||_1.             (2)

The recurrence on the entire word expresses every row of H as its
remainder combination of the first d rows. Thus if Lambda is a window
relation, its remainder is in ker_Z C^t=Z m_0. Equations(1),(2) imply
that any relation of norm at most4^431 has zero remainder.

Conversely X^j F for0<=j<=430 are431 independent window relations,
each of norm5. They span all multiples FQ of degree at most862.
Hence the short span is exactly this431-dimensional space; H has rank431
because C does, so its full863-row kernel has dimension432.

## A monotone state vector cannot repair that span

There is a real root a of f in(1,9/8): f(1)=-1 and
f(9/8)=159314761/134217728>0. Then t=a^(1/48)>1 is a root of F.
Every row of the short span annihilates the positive strictly increasing
vector(t^r)_(r=0)^R. In particular none is positive on every such vector.
Equivalently it has no nonzero member of the cone

    Phi=mu_0 y0+sum_(r=1)^R mu_r(y_r-y_(r-1)), mu_r>=0,
    lambda_r=mu_r-mu_(r+1), mu_(R+1)=0.

Every nonzero row of that cone is positive on(t^r). The comparison vector
is not asserted to satisfy the native affine recurrence. This is the
precise information missing from the false word-only alternative.

## Actual native recurrence repairs the example

For each native rho the exact integer comparison gives

    rho^431 |F(rho)|>5=||F||_1.                      (3)

To apply the terminal identity to a finite realization, complete its
digit word arbitrarily in binary and evolve the real recurrence beyond
the last retained endpoint. This does not assert further integrality.
Writing theta=lim y_j rho^(-j), the nonnegative carries give theta>=y0>=1
and0<=theta rho^j-y_j<=1. The k zero convolutions give

    Phi=theta F(rho)-rho^(-k) sum lambda_r
                               (theta rho^(r+k)-y_(r+k)).

Equation(3) makes Phi nonzero. On an infinite positive ordinary path,
the positive and negative integral masses of F,2 and3, also satisfy
the separate small-mass criterion because all three native q are at
least8. The q=2 control fails that particular criterion.

For each native chart the evidence realizes the entire word once at a
positive ordinary original and evaluates F, padded to degree R, there.
The table records the complete content refund:

| Ratio | Ambient K | v2(gcd) | Guaranteed K after refund | Actual valuation |
| --- | ---: | ---: | ---: | ---: |
| 9/8 | 3880 | 1290 | 2590 | 3881 |
| 243/128 | 9053 | 3010 | 6043 | 9053 |
| 2187/2048 | 14230 | 4730 | 9500 | 14230 |

The shorter support has contact beyond k, accounting for the larger
actual valuations. Each finite price is at least its divisor floor.
The originals differ between ratios and words; none is an infinite
survivor or a counterexample to a fixed-original eventual bound.

## Related smaller obstructions

A simpler failure of universal4^k spanning uses a repeated binary period
of length d=k+1. Grouping a relation by its residues modulo d maps it to
the rank-one kernel of the d-by-k cyclic window section. Its primitive
cofactor vector m forces norm at least||m||_1 on any nonzero grouped
relation. A full spanning set must contain one, since padded m is itself
a relation. For the retained k=96 period the cofactor gcd is1 and

    ||m||_1=14562742505334735656474987342986732952495637254628672407081
           >4^96.

The period and all primitive cofactors, including a second k=128 example
with gcd5, are retained under assets/periods.json. Both have the useful
norm-two row delta_d-delta_0, so their expensive spanning direction is
unnecessary for useful value.

Even unrestricted monotone-cone existence at R=2k fails at k=5 for
word100101011011111. Its five-window separator v=(3,6,7,5,3) has positive
strictly increasing row values8,10,11,13,14,15,16,17,18,21,24. Dotting
any nonzero nonnegative combination of the initial row and successive
differences with v is positive. No such combination can vanish. Yet
lambda=-delta_0-delta_1+delta_8 has norm3 and actual value A y0+B.
At9/8 and243/128, A,B>0; at2187/2048, A<0 and A+B<0, by exact rational
calculation. It is nonzero for every y0>=1. The evidence also retains
same-original larger-horizon cone repairs.

These examples refute precisely finite word-only replacements. They do
not refute every exponential base, a source-sensitive useful-row bound,
or a conditional inverse theorem on a hypothetical native infinite path.
