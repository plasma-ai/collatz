---
name: research/models_computation/integer_geometry_transfers/polynomial
title: "Local polynomial interpolation and its transfer gap"
desc: "Exact congruence obstructions and conditional finite consumers for polynomial cycle-period bounds over the 3-adic integers."
tags: []
sources: []
created: 2026-10-26T08:11:11Z
updated: 2026-10-27T08:36:32Z
---

# Local polynomial interpolation and its transfer gap

The proposed arithmetic operation is to interpolate an exact integer cycle
by a polynomial with 3-adic integer coefficients, apply a local polynomial
period theorem, and close the remaining finite list using the literal
3x+1 equations. Direct interpolation fails at a necessary congruence
condition. Removing the even labels avoids that particular general proof
of failure but still leaves an unproved cycle-specific supplier.
All transfer arguments and finite checks are author-recorded.
[[theory/models_computation/L5122_cycle_polynomial_interpolation_barrier/_index|L5122]]
states the elementary full-cycle interpolation barrier separately from
the proposed application of the source period theorem.

## Source operation and reading scope

T. Pezda, *Polynomial cycles in certain local domains*, Acta Arithmetica
66 (1994), 11–22, DOI 10.4064/aa-66-1-11-22, is the primary source.
The
[[../library/pezda_1994_polynomial_cycles_local_domains/_index|source card records the edition, access terms and partial reading scope]].
The [publisher record](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/66/1/108136/polynomial-cycles-in-certain-local-domains)
identifies the article. The
[journal PDF](https://matwbn.icm.edu.pl/ksiazki/aa/aa66/aa6612.pdf) states in
Theorem 2(ii), print p. 12, that the possible cycle lengths over Z_3
are {1,2,3,4,6,9}. Its setup on p. 11 requires distinct points in Z_3
permuted by one polynomial whose coefficients also lie in Z_3.

The setup and Theorem 2(ii) were inspected in the source PDF as page images
on printed pp. 11–12. The period theorem's proof was not audited; it is
used at its published-source standing in the conditional consumer. The
short proofs of Lemma 1(i), degree reduction, and Lemma 1(iv), cyclic
difference divisibility, were checked on p. 13. The transfer refutations,
affine-change obstruction, and finite enumerations are self-contained.

The concrete interpolation operation is exact: for a finite rational
cycle C in Z_3, compute its unique rational Lagrange polynomial P_C of
degree less than |C|. An interpolant in Z_3[X] exists if and only if all
coefficients of P_C lie in Z_3. Indeed, dividing any prospective
interpolant by the monic product of X-x over x in C leaves a remainder
in Z_3[X]; uniqueness identifies it with P_C. The converse is immediate.
This gives a decisive check on a given cycle, but does not force the
coefficient condition on every hypothetical integer cycle.

## Direct full-cycle sketch

Let C be a positive integer shortcut cycle. The proposed chain is:

1. Find F_C in Z_3[X] with F_C(x)=T(x) for every original x in C [GAP 1].
2. Apply the published period theorem to bound the least period by the list
   {1,2,3,4,6,9} [source statement inspected; proof not audited here].
3. Exhaust all binary words of those lengths. Their only positive integer
   realizations are repetitions of the two phases of {1,2} [exact check].

Step 3 checked 606 words. It gives a complete whole-target consumer of the
period bound, not evidence that step 1 holds. A polynomial over Z[1/2]
would be a stronger sufficient interpolant because Z[1/2] is contained
in Z_3. An arbitrary rational interpolation is insufficient.

## Necessary congruence and an elementary exact barrier

For F in Z_3[X], F(x)-F(y) is divisible by x-y in Z_3. In particular

    v_3(F(x)-F(y)) >= v_3(x-y).

Already on the actual positive trajectory through 3, the labels 5 and 8
agree modulo 3, while their successors 8 and 4 do not. Thus no polynomial
over Z_3 can interpolate those two transitions. Their two-point rational
interpolant has slope -4/3, exposing the forbidden denominator.

More strongly, every hypothetical nontrivial positive integer shortcut
cycle has such a failure modulo 3. To prove this, first observe that it
does not contain 1. If it had no consecutive odd shortcut steps, every
odd-to-odd step would divide 3x+1 by at least 4. Since each odd label x
is then greater than 1, its next odd label is strictly smaller:

    (3x+1)/2^a <= (3x+1)/4 < x.

This cannot hold around a cycle. Hence there is a run of at least two
odd labels. Let y be the odd image of its first odd label, and let z be
the even label ending the run. Such an even label exists because the odd
branch strictly increases every positive value. Both y and z are images
of odd labels, so y=z=2 modulo 3. But T(y)=2 modulo 3, whereas
T(z)=z/2=1 modulo 3. This contradicts the necessary congruence condition.

Conversely {1,2} has polynomial interpolant F(X)=3-X. Therefore, on the
domain of positive integer shortcut cycles, admitting a polynomial
interpolant over Z_3 is equivalent to being the trivial cycle. The even
weaker requirement of a well-defined successor on residues modulo 3 has
the same equivalence. Demanding that every positive integer cycle admit
such an interpolation is exactly the no-cycle target, with no new
supplier supplied by the polynomial theorem. This equivalence is
elementary and does not consume Pezda.

The sign and literal offset enter in the residue 2 of (3x+1)/2 and in
strict descent for x>1. Positive integrality ensures a nontrivial cycle
has all odd labels greater than 1. Positive rational cycles with labels
below 1 do not satisfy that last inference.

## Affine and iterate repairs

An injective affine change h(x)=u*x+v cannot repair a 3-adic expansion.
For a conflicting pair a,b,

    v_3(h(Ta)-h(Tb)) - v_3(h(a)-h(b))
      = v_3(Ta-Tb)-v_3(a-b) < 0.

This holds for every nonzero rational u, whenever the proposed labels are
in Z_3, including non-unit scalings. Moving the first visible conflict
to a higher power of 3 does not remove it.

No fixed iterate repairs global interpolation on all positive integers
either. For each h>=1, take a=5*2^(h-1) and b=8*2^(h-1). Their
difference is divisible by 3, but T^h(a)=8 and T^h(b)=4. This family
was checked for h=1,...,16 and proved by the first h-1 even divisions.
On a finite cycle, taking h equal to its period makes T^h the identity,
but then the local polynomial theorem bounds the period of T^h, not that
of T. In general the latter changes to n/gcd(n,h), so this repair loses
the necessary original-period conclusion.

## Four complete controls

The reconstructed shortcut controls give the following explicit conflicts.
Each row has x=y modulo 3 but distinct successor residues:

| map and cycle | x,y | successors |
| --- | --- | --- |
| 3x-1 through 5 | 7,10 | 10,5 |
| 3x-1 through 17 | 25,82 | 37,41 |
| 5x+1 through 13 | 13,208 | 33,104 |
| 5x+1 through 17 | 43,34 | 108,17 |
| 3x+1 through 19/5 | 19/5,76/5 | 31/5,38/5 |
| 3x+1 through 5/7 | 5/7,20/7 | 11/7,10/7 |

All four integer controls fail the necessary interpolation hypothesis.
Among iterates h=1,...,n on each of the first five rows' cycles, only
h=n preserves congruence modulo 3. This is a finite result for those
cycles, not an asserted general classification of iterate repairs.

## Odd-only repair and its exact consumer

Let U(x)=(3x+1)/2^a on odd positive integers, with the actual valuation a.
One may instead ask for F_C in Z_3[X] interpolating the odd cycle. The
source theorem would then restrict the number r of odd labels to
{1,2,3,4,6,9}.

That weaker endpoint still has a complete consumer. Multiplying the actual
cycle equations gives

    2^A = product_i (3+1/x_i) <= 4^r,

so A<=2r. For each listed r, enumerate every positive exponent vector
(a_0,...,a_(r-1)) of sum at most 2r. There are binomial(2r,r) such
vectors. Their exact cyclic candidate is obtained by starting B=0, A=0
and replacing B by 3B+2^A, then A by A+a_i at each step, and finally
putting x_0=B/(2^A-3^r). Every positive integral candidate is checked
forward with its actual valuations. The counts are:

| r | exponent vectors | positive integral candidates |
| --- | --- | --- |
| 1 | 2 | (2), x=1 |
| 2 | 6 | (2,2), x=1 |
| 3 | 20 | (2,2,2), x=1 |
| 4 | 70 | all 2, x=1 |
| 6 | 924 | all 2, x=1 |
| 9 | 48620 | all 2, x=1 |

Thus the 49642-vector check closes the consumer if the odd-cycle
interpolation supplier is supplied, with the stated published premise.
It is a small finite terminal check, not a bound on the period of an
arbitrary Collatz cycle.

The odd-only transfer is false on general integer trajectories: the single
orbit of 27 contains both 31 and 121; they agree modulo 3, while
U(31)=47 and U(121)=91 do not. A rational three-cycle through 19/5
passes the modulo-3 condition but fails at the next scale: the difference
49/5-31/5 has 3-adic valuation 2, while their successor difference
19/5-49/5 has valuation 1. Restricting to the first residue level loses
a necessary part of polynomial interpolation.

The four integer controls and the second rational cycle give a useful
separation of the hypotheses. Their odd-cycle interpolants are:

| map and start | odd length | Z_3 interpolation result |
| --- | --- | --- |
| 3x-1, 5 | 2 | 12-X |
| 3x-1, 17 | 7 | impossible; 25 and 55 conflict modulo 3 |
| 5x+1, 13 | 3 | (-16381+3544X-39X^2)/700 |
| 5x+1, 17 | 3 | (149899-8380X+129X^2)/1040 |
| 3x+1, 5/7 | 2 | 16/7-X |

The 5x+1 controls satisfy the local polynomial hypothesis. They fail the
literal multiplier-3 calibration used in the consumer; the local period
theorem is entirely consistent with their length-three cycles. The 3x-1
two-cycle fails the literal positive-unit branch equation used by the
consumer. The 5/7 rational cycle satisfies the source's Z_3 domain and
the literal positive-unit 3x+1 equations, but fails original integer
membership. The rational example also shows that a local polynomial
period restriction alone does not identify the original terminal label.

Cycle-specific odd interpolation is not refuted here for hypothetical
nontrivial positive integer 3x+1 cycles. It is unproved, and neither the
source period theorem nor the displayed interpolation operation produces
it. With the published period premise and the finite consumer, the
assertion that every positive integer odd cycle has such an interpolant
is equivalent to the no-cycle target: the reverse implication supplies
only the singleton odd cycle {1}. No strict weakening is claimed.
Merely allowing rational coefficients forfeits the needed coefficient
ring; allowing larger dimension forfeits the stated one-dimensional
period bound. No such repair is retained as a supported route.

## Post-mortem and reopening

The direct full-cycle supplier is an exact reformulation of the target
and is contradicted by the congruence pattern of any hypothetical
counterexample. The odd-only supplier avoids that direct argument but
has no established cycle-specific construction. Interpolation, even at
unbounded polynomial degree, cannot overcome a failed congruence pair.

Reopening requires an explicit arithmetic construction on hypothetical
integer cycles that supplies the required coefficient ring, with a
uniform period bound and faithful recovery of the original cycle.
It must explain why the actual 31/121 conflict does not enter its domain
and why the rational 5/7 cycle and the two positive 5x+1 cycles are
excluded at their named hypotheses. No such construction is in hand.

The [[research/models_computation/odd_cycle_interpolation/_index|odd-cycle interpolation analysis]]
supplies an elementary equivalence without the source period theorem:
[[theory/models_computation/L5920_odd_cycle_nonexpansion_rigidity/_index|L5920]]
shows that nonexpansion on a complete positive integer odd cycle already
forces the singleton (1). Its signed shift identity identifies why
repeated branch exponents require expansion. The linked analysis retains
the higher Newton conditions and tested repairs, including
[[theory/models_computation/L5921_cyclic_label_algebra_not_monogenic/_index|L5921's obstruction to generating the full cyclic label algebra]].
The integer-specific interpolation assertion remains open; these results
do not refute it or establish a general prohibition of nonlinear relabeling.
