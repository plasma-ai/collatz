---
name: research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets
desc: "Literal source-pair and doubled-period packets, a bounded changed-clock exclusion, and the unresolved ordinary cyclic-source covering theorem."
tags: []
sources: []
created: 2026-10-28T17:30:58Z
updated: 2026-10-28T19:20:12Z
---

# research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets

[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/_index|..]]

[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/_index|carry_selection/]]: Source-conditioned carry selection with exact identity scope, rational hard instances, divisor-return tests and separate ordinary closure and support gaps.

[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/evidence/_index|evidence/]]: Self-contained exact packet, conductor, support and control witnesses, with full bounded clock enumeration and integer descent checks.

***

The target remains L526, exclusion of nontrivial positive ordinary cycles.
The retained results are conditional constructors and one finite-domain
exclusion. They do not produce a nontrivial ordinary cyclic source or a
universal smaller target. Prime support is fixed from one actual source;
ordinary paths and native-offset cycles are first tests, not substitutes.

## End-to-end argument

1. If a nontrivial positive ordinary cycle exists, choose one of least
   largest odd state M. Freeze its actual states, exponent word and prime
   support S. Every state is at least 5, since 1 and 3 reach the trivial cycle.
2. The anchored candidates and five tiles of the
   [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/_index|half-state construction]]
   remain available. [[theory/g0_cycles/nonlinear_supported_generation/L9111_dyadic_packet_peak_transfer/_index|L9111 adds two dyadic packets]]
   with literal endpoint matching and strict maximum certificates, including
   one whose target has twice the primitive period of its base word.
3. **[GAP 1]** Force a compatible closed selection of such packets, or a
   justified extension, on this actual ordinary cyclic source. Boundary
   values must be odd integers; target values must be positive and the
   full target maximum strictly below M. Repeated source traversals are
   allowed. None of these existence conditions follows from the packet list.
4. Conditional on that selection, forward Z[1/2] and backward Z[1/3]
   propagation prove integral intermediates. Oddness gives exact exponents;
   closure pays the full conductor. A boundary above 1 excludes the trivial
   target. Its primitive cycle has smaller maximum, contradicting M.
5. **[GAP 2, supported construction]** Pay every target input, successor
   and factor on the original S. This is unnecessary for step 4 once an
   ordinary closed target is actually supplied, but remains required for
   a source-supported construction. Literal window counterexamples show
   that matching alone does not pay support.

Maximum is the rank in this argument. A doubled period does not decrease
primitive length or formal character rank. All held results are at author
standing. The unrestricted supplier in step 3 is equivalent to L526 by
well-ordering and vacuity; no strictly weaker keystone is asserted.

## Whole-period matching and the traversal qualification

For a word w of length l and exponent sum A, write
T_w(x)=(3^l x+C_w)/2^A and D=2^A-3^l. For v in the same class,

    Q C_v=C_w+c D, Q=2^j,                               (1)

is equivalent to the whole-period affine matching identity with
boundary H(x)=(x+c)/Q. Since D is odd, (1) gives D|C_v iff D|C_w.
Rotated carries satisfy 2^(b_i) C_next=3 C_current+D; positivity of
carries and D, and oddness, then give literal ordinary target states
when the source is ordinary. Equation (1) does not supply v.

A closed packet walk can traverse the source m times before its boundary
returns. Its class is then (ml,mA), with source word w repeated m times.
A one-traversal census does not test that possibility or varying dyadic
depths. A binomial count divided by D is not a proved distribution law
for the correlated carry combinations used here.

The rational word (1,1,2,2,2) has states (283,431,653,493,373)/13,
all exceeding 5. At every phase, none of the 35 carry forms of class
(5,8) satisfies (1) for j=1,2,3 and |c|<2^j. Thus positivity alone
does not force this bounded one-traversal construction. Scaling its
numerators by 588009157 gives a native cycle with offset 7644119041,
which equals 1 modulo 2^20*3^6. Ordinary local valuations and closing
congruences hold there, but the literal ordinary edge error is
-7644119040. This demonstrates the missing equality, not an integer cycle.

## Paying the extra doubled conductor

Put E=2^A+3^l. A doubled target has conductor D E. For words a,b each
of class (l,A),

    C_(ab)=3^l C_a+2^A C_b,
    E|C_(ab) iff C_a=C_b mod E.                         (2)

Cancellation of E need not make the word a repeated base period. The
primitive word (1,1,1,1,1,1,2,5,1,1,1,4) has a native offset-295 cycle
starting at 601 and primitive odd period 12, with E=1753 paid. The
evidence reconstructs its complete cycle. This repairs the restriction
to one source traversal, but does not pay the remaining D.

The stronger matching condition

    Q C_v=E(p C_w+s D), H(x)=(p x+s)/Q                 (3)

gives T_v(H(x))=H(T_(ww)(x)). If D|C_w for an ordinary cyclic source,
coprimality of Q and D E gives D E|C_v. This is the precise use of
whole-source integrality. There is still no theorem forcing v.

L9111's example has w=(1,1,1,1,1,1,5,2), H(x)=(5x-3)/8,
D=1631, E=14753 and a primitive length-16 target. A balanced rotation
of that target splits into carry values 10489 and 39995, differing by
2E. Its whole identity pays the extra factor and its peak certificate
is uniform. An ordinary window beginning at 1050700159 verifies all
rows and endpoints, but is open and introduces the unpaid prime
656687599. The closed source for w is 8225/1631, not an integer.
These facts keep the constructor separate from the universal supplier.

## Repairs that fail their first tests

A symmetric version would seek C_a=C_w+E t and C_b=C_w-E t, t>0.
It gives C_(ab)=E(C_w-D t), hence target start x-t for a cyclic source.
Every carry is odd and nonzero modulo 3, so 6 divides t. At a positive
source minimum m and r=2^(A/l)>3, the product equation gives

    m<=1/(r-3),
    C_w/E=m(r^l-3^l)/(r^l+3^l)<=l/(r+3)<l/6.

The middle inequality follows from tanh(lu)<=l tanh(u),
u=log(r/3)/2. Positivity of C_b requires t<C_w/E. Thus this
minimum-based symmetric repair requires l>36. It is a minimum-rank
alternative, not a premise of the maximum proof. The general dyadic
repair (3) avoids its midpoint requirement.

The optional `evidence/produce.py` retains the exact finite first tests:

* Fixed-depth half blocks: length at most 5, sum at most 16, depths
  1 through 3 and odd offsets of magnitude below 2^j. There are 107,
  403 and 1011 identities. On classes (3,5),(5,8),(7,12),(7,13),(8,13),
  the directed phase-graph census finds only one cover, in (7,13) at
  depth 2 and winding 1. It checks all simple graph cycles, including
  multiple source traversals, within this bounded language.
* Source-pair carry combinations (C_i +/- C_k)/2^j, j=1,2,3: strict
  rational maximum descent occurs for 1/7,16/66,17/99,91/504 cyclic
  representatives in classes (5,8),(7,12),(8,13),(10,16). These are
  correlated rational carry tests, not accepted ordinary-cycle counts.
* For every binary source word of lengths 2 through 10, H=(5x+s)/4,
  s,t in {-1,1}, and same-clock positive target words, there are just
  two entry-valid matching identities at each length, on constant
  source words. None has the required uniform peak decrease.
* In the tested base classes (2,3),(3,5),(4,7),(5,8),(6,10),(7,12),
  complete doubled-word enumeration first finds genuinely primitive
  doubled targets at (6,10): 24 words, two cycles. At
  (7,12) it finds 112 words, eight cycles. These counts include words
  not splittable into equal-sum halves at their initial phase.
* Symmetric carry triples are absent for all classes l=3,...,15,
  A=ceil(l log_2 3), at every phase. The search decodes carry membership
  exactly and does not claim an all-length obstruction. The narrower
  minimum-phase tests below l=37 add nothing to the necessary bound.
* Literal translation triples x-t,x,x+t, for t=6,12,18,24 and odd
  t<x<200001 with 3 not dividing x, give no equal-clock endpoint swap
  in 128 odd steps, stopping when two trajectories merge. The domain
  contains 266648 starts; it is an ordinary-window test, not a cycle theorem.
* After paying E by balanced carry pairs, the dyadic search with
  j=1,2,3, odd 1<=p<2Q and odd |s|<Q finds 0,4,22,22 uniform peak
  packets at base classes (7,12),(8,13),(9,15),(10,16). The counts
  include distinct phases and boundary parameters. The explicit
  L9111 packet, not the count, is the useful construction.

The exact short changed-clock repair is ruled out by
[[theory/g0_cycles/nonlinear_supported_generation/L9112_bounded_changed_clock_exclusion/_index|L9112's height exclusion]].
With total source and target exponent at most 40, depths at most 3
and bounded offsets, every forced positive source value is below
25944094. Direct integer descent puts that entire interval in the
basin of 1. Longer blocks or larger offsets are outside the theorem;
their existence still would not supply a closed selector.

## Prior-art boundary and open-problem relation

[[research/g0_cycles/synchronous_mixing/_index|Positive synchronous mixing]]
is rigid on adjacent-exponent primitive words. Allowing signed or affine
coefficients changes the reconstruction question but does not supply
the target. [[research/g0_cycles/affine_reconstruction/_index|The denominator-divisibility characterization]]
already records that distinction. Its denominator-2617 rational sink
has no smaller nontrivial target of denominator dividing 2617 at any
period. Its minimum is below 5: it refutes an unqualified positive
rational supplier, not one restricted to sources with all states at
least 5. The dyadic packets make no novelty claim against general affine
reconstruction and do not establish nonlinear supported acceptance.

Let S assert that every nontrivial positive ordinary cycle has another
such cycle with smaller maximum. Then full Collatz implies L526, and
L526 is equivalent to S: one direction is vacuous; the other contradicts
a least maximum. S is not shown to imply full Collatz, since divergent
orbits remain unexcluded. The recognized positive-cycle obstruction to
Collatz is stated in the introduction of
[[../library/lagarias_1990_rational_cycles/_index|Lagarias's published rational-cycle account]].
The equivalence with S is elementary here and is not attributed to the
paper. No implication to another recognized open problem is known for
the restricted carry-collision or support selector.

The live continuation is to use full ordinary source divisibility jointly
with (2)-(3) to force compatible closed coverage with peak descent.
It has a first-tested local constructor but lacks the existence theorem.
The supported version additionally owes every target prime on S.


The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/_index|source-conditioned carry selection]] separates functional
clock identities from pointwise matches, proves whole-cycle splice and
rational-cover obstructions, and tests paid divisor returns. Its ordinary
joint-selection and frozen-support obligations remain open.
