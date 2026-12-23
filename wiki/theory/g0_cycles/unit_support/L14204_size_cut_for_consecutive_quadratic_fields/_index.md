---
name: theory/g0_cycles/unit_support/L14204_size_cut_for_consecutive_quadratic_fields
desc: |
  If two positive odd starts give the same ordered pair of
  quadratic fields on consecutive odd departures, their first
  gaps agree. The smaller 9x is below 2^42 at gap one, below
  2^71 at gap two and below C(3+2^a)^17 at any gap a.
tags: []
sources: []
id: L14204
statement: |
  For positive odd integers x put a(x)=v_2(3x+1),
  Sx=(3x+1)/2^(a(x)) and D(x)=Q(sqrt(3x(3x+1))).
  Use [u] for the class of a positive rational modulo rational
  squares. Equality of the ordered pairs (D(x),D(Sx)) for two
  starts is equivalent to equality of the ordered triples
  ([x],[Sx],[S^2 x]) and forces both corresponding gaps
  a(x),a(Sx) to agree. There is an absolute C>0 such that if
  positive odd x<x' give the same ordered pair, then with
  a=a(x) and h=3+2^a one has 9x<C h^17. In addition 9x<2^42
  if a=1 and 9x<2^71 if a=2. No restriction modulo three is
  imposed on either start. [map: positive odd return S]
status: proved
tier: 0
depends_on: []
created: 2026-12-22T23:03:05Z
updated: 2026-12-22T23:10:33Z
---

# theory/g0_cycles/unit_support/L14204_size_cut_for_consecutive_quadratic_fields

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L14204_size_cut_for_consecutive_quadratic_fields/_proof|_proof]]: Recover the gaps and the three square classes from Pell
identities. Divisibility gives cubic separation. Short
polynomial tests and Hermite interpolation exclude all
larger inputs above each cut.

[[theory/g0_cycles/unit_support/L14204_size_cut_for_consecutive_quadratic_fields/evidence/_index|evidence/]]: Exact checks of eight polynomial tests, the Hermite
coefficients and 15 joins, and the two determinant
identities for the uniform bound.

***

**Two consecutive quadratic fields determine the odd start
among starts at or above the stated size cut.** The cut uses the
actual number of halvings in the first odd return.

## Statement

For each positive odd integer $x$ define
$$
 a(x)=v_2(3x+1),\qquad Sx=\frac{3x+1}{2^{a(x)}},\qquad
 D(x)=\mathbb Q\big(\sqrt{3x(3x+1)}\big).
$$
Write $[u]$ for the class of a positive rational modulo rational
squares. Two starts have the same ordered pair $(D(x),D(Sx))$
if and only if they have the same ordered triple
$([x],[Sx],[S^2x])$. Either equality forces both gaps
$a(x),a(Sx)$ to agree with their counterparts.

There is an absolute $C>0$ such that for any two positive odd
integers $x<x'$ giving the same pair, with $a=a(x)$ and
$h=3+2^a$,
$$
 9x<Ch^{17},\qquad
 9x<2^{42}\ \text{if }a=1,\qquad
 9x<2^{71}\ \text{if }a=2.
$$
The starts can be divisible by three and need not lie on one orbit.

## What it does not give

The bound applies to the smaller $9x$. When that input is
below the cut, the proof gives no upper bound on $9x'$.
It supplies no numerical value for $C$ and leaves open whether
the pair ever repeats. It gives no upper bound on the number
of different pairs a cycle can use.

## Comparison

The [[theory/g0_cycles/unit_support/L14036_odd_prime_support_by_pell_indices/_proof|odd Pell indices and square identities in L14036]]
are used there to count prime divisors on a least lap. The
parity argument also works at starts divisible by three.
[[theory/g0_cycles/unit_support/L10642_matched_exponent_one_separation/_index|L10642]]
treats matched Pell factors at incoming exponent one, and
[[theory/g0_cycles/unit_support/L10643_proportional_junction_finite_bound/_index|L10643]]
bounds parameters for proportional factors. Their statements
use a core greater than one and odd indices prime to three.
For middle sites $y,y'$ one has $\gcd(y,y')\le\min(y,y')$.
An upper estimate on that divisor alone therefore does not
give the required upper estimate on the smaller site.

Here the divided differences act directly on three square
roots of products at the two actual starts. The common first
gap supplies a divisor in the cubic lower bound on the larger
input. Integer polynomials and then Hermite interpolation
exclude successive ranges above it. This gives the two
numerical cuts and the uniform exponent 17 without an estimate
for logarithmic forms. This comparison concerns the scope of
the indicated results. It makes no priority claim.

## Standing

Proved, tier 0, recorded by Plasma AI. A working argument on
consecutive square classes supplied the two numerical cuts.
A separate derivation supplied the exponent 17 by reducing
the minors and changing the Hermite multiplicities. An Astra
reader distinct from the writers of those arguments and the
author of this card checked both derivations and replayed the
finite tables. The author derived the field reduction, the
integer tests and the overlaps for all degrees and recomputed
the tables. These paper readings and arithmetic checks carry
no formal or independent verification record.

**Dependency roles.** The proof derives the Pell identities
and the interpolation bounds here. The three earlier results
serve as comparisons only. No cycle count, finite descent
check or logarithmic estimate enters the proof.

## How to verify

Check the use of the actual gap at both inputs in (2) of the
[[theory/g0_cycles/unit_support/L14204_size_cut_for_consecutive_quadratic_fields/_proof|proof]].
Verify the coefficient estimates, the induction in increments
of three and the extra factor at the zero node in the uniform
argument. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/unit_support/L14204_size_cut_for_consecutive_quadratic_fields/evidence/main.py
~~~

The [[theory/g0_cycles/unit_support/L14204_size_cut_for_consecutive_quadratic_fields/evidence/_index|exact checks]]
cover the finite coefficients, determinants and joins. The
proof supplies the uniform estimates and covers the unbounded
degrees.

## Roadmap

The size cuts are proved. Excluding the remaining pairs is a
separate question related to
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_separation|separation of integral Pell junctions]].
