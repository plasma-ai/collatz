---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/rooted_h2
title: "A source-rooted consumer for unrestricted shallow pd returns"
desc: |
  A finite pd test and a uniform rooted factorial bound would exclude H2;
  P5 estimates and fixed-point strips do not supply that bound.
tags: []
sources: []
created: 2026-10-27T09:40:00Z
updated: 2026-10-27T22:06:32Z
---

# A source-rooted consumer for unrestricted shallow pd returns

***

**Standing.** Author-recorded mathematics and finite evidence. No
independent review is claimed. The uniform counting estimates and L528 remain
open. The [overview](_index.md) states the complete sketch and its gaps.

The coordinates, complete marginal sets, and band labels are defined in
[the counting constructions](windows_counts.md). All counts deduplicate
ordinary integers; no word multiplicity or independent-residue law is used.

## Source-rooted shallow pd counts

A P5 count theorem does not itself address arbitrary H2 words. For example,
the formal depth-four unit-gap tape has shallow pd anchors of depth four,
positive homogeneous growth `(81/32)^m`, and no P5 block at all. Its
two-adic seed in z coordinates is `-16/49`; it is not an infinite positive
integer counterexample. For every finite m, however,

    z = -16/49 mod 2^(5(m+1))

has a positive integer lift with m literal depth-four blocks and a
depth-four terminal. These lifts are tested for m=3,6,12. Thus purely
formal H2 pattern selection cannot produce P5. An integer-specific bridge
would be extra mathematics; it has not been disproved or supplied.

Here is an alternative consumer in the same integer-incidence frame. It
does not assert such a pattern bridge or a polynomial excursion bound.

### The full pd guard is a finite exact future test

For one positive x set `z_0=x+1`, `d_0=v2(z_0)`. Along its actual orbit,

    z_s <= (3/2)^s z_0,
    2^(3d_s-2s) <= z_0^3 (27/32)^s.

Let H(x) be the least nonnegative h such that

    z_0^3 27^h < 2^(3d_0) 32^h.                          (PD-cut)

It exists because 27<32. For every s>=H(x), the pd inequality is strict:
`3d_s-2s<3d_0`. Thus x is pd iff it passes the finitely many tests
`0<=s<H(x)`. A uniform band horizon can instead use
`2^(3(b+2))27^h<32^h` for x in `[2^b,2^(b+1))`.
No unexamined asymptotic premise is used in this finite certificate.

### Source-rooted finite sets

For ordinary integers N>=1, V>=0 and H>=0 define, now in x coordinates
and with bands b>=0,

    F_(b,V)={x in I_b: x is pd and v2(x+1)<=V},
    P_(b,N,H)={T^h(n) in I_b: 1<=n<=N, 0<=h<=H}.

Both are finite, precisely defined ordinary integer sets. The first has the
complete finite future guard (PD-cut). The second keeps an actual prefix
from a bounded **fixed set of sources**. Repeated visits, different histories,
and mergers are deduplicated. In affine past form each such prefix satisfies

    2^h x = 3^O n + C,

with its ordered deposit and every literal parity guard retained. Arbitrary
inverse histories with an uncontrolled oldest source are not substitutes.

Form their translation counts and factorial moment over `0<=b<=B` exactly
as in the factorial construction; denote them `R_(N,V;B,H)` and `C3_(N,V;B,H)`. Then

    (S_(N,V;B,H))_3 <= C3_(N,V;B,H),

where S counts distinct shallow-pd values reachable from those sources in
those finite prefixes and bands.

**Whole-L528 sufficient condition, proved:**

    For every N,V there is a finite A_(N,V) such that
    C3_(N,V;B,H) <= A_(N,V) for every B,H.                 (RH2)

Indeed the factorial inequality S<=2+C3^(1/3) uniformly bounds the number
of distinct shallow-pd values. A
divergent H2 orbit of one n<=N has infinitely many such values: divergence
rules out a repeated value and H2 gives cofinally many shallow pd times.
This contradicts the bound as B,H increase.

For clarity, finiteness of the **selected count** for every N,V is
equivalent to L528. If the selected count is unbounded for a finite set of
sources, one source has infinitely many distinct shallow-pd values. Its
orbit never repeats; a positive integer orbit with no repeated value tends
to infinity, since each finite initial interval can be visited only finitely
often. This gives a divergent H2 source. Conversely any such source makes
the count unbounded. The larger full translation condition (RH2) is only
sufficient; its necessity is not claimed.

This consumer allows A_(N,V) to depend arbitrarily on N,V. It does not
bound the maximum excursion by a power of the source. It also needs a
**bounded** factorial moment, not just `o(B^3)`: general H2 supplies no
positive density of occupied dyadic bands. Sparse unbounded selected counts
would not contradict that little-o estimate.

The finite check verifies (PD-cut) on eleven literal integer examples. It
then computes distinct shallow-pd sets at V=3 on the complete finite
orbits from sources 1,5,27,603; their cardinalities are 1,4,36,29.
Appending repeated cycle visits does not change these sets. These are
four calibration orbits, not a census and not evidence for (RH2).

**Attempted supplier and failure point.** Deleting the source guard revives
the arbitrary inverse-history problem. Keeping it gives the exact elementary
bound `|P_(b,N,H)|<=N(H+1)`, with no bound uniform in H. The shallow-pd
future language is much larger than P5 and has no established shrinking
absolute band count. Thus neither the P5 word exponents nor its subquadratic
consumer supplies (RH2). A bound for the source-rooted floor/carry
operator is needed. The replacement consumer is proved in
[[theory/g2_divergence/L4954_rooted_shallow_pd_consumer/_index|L4954]],
but its whole-H2 supplier is **open**.

## Failure of the P5 strip for shallow pd returns

The attempted H2 extension of
[[theory/g2_divergence/L4953_p5_displacement_rigidity/_index|L4953's P5 strip 8/11<=h<=4]]
fails on an ordinary positive finite example with complete pd guards.
Allow the depth word `(1,2,2,2)`, still with one even step after each odd
run. Its complete affine state is

    J=11, O=7, E=4930,
    f(z)=(2187z+4930)/2048,
    M=2187/2048>1, h=4930/139>35.                     (H2-test)

The starting value z=4090 follows this word to z'=4370. The x coordinates
are 4089 and 4369. Both are pd with `v2(x+1)=1`, verified using the exact
finite cut (PD-cut), not a bounded look-ahead without a tail proof.
There are also checked completions

    z=16378 -> 17492, pd endpoint depths (1,2),
    z=8186  -> 8744,  pd endpoint depths (1,3).

Thus the proposed assertion that a growing pd-to-pd segment with bounded
endpoint depth has the P5 fixed-point strip [8/11,4] is **false**. The
counterexample uses only depths one and two within its displayed segment.
This does not refute L528, the rooted consumer (RH2), or every possible
larger/adaptive strip. It prevents transport of the P5 strip to arbitrary
H2 without new hypotheses. The source-rooted H2 counting bound (RH2)
remains a separate **open** supplier.

The controls explain the scope further. At q=3,c=-1 the fixed-point
parameters lie in [-4,-8/11]; the actual positive fixed anchor z=4 is
retained. At q=5,c=1 they lie in [8/109,4/17], and matched-multiplier
rigidity still holds. Therefore the elementary rigidity itself is not
the missing ternary exclusion hypothesis. No quinary conclusion is drawn.

## Signed, quinary, and integer controls

For odd multiplier q and sign c, in `z=(q-2)x+c` the blocks are

    f_(q,c,d)(z)=q^d z/2^(d+1)+c/2,
    g_(q,c,d)(z)=2^d(2z-c)/q^d.

Replace 3 by q and deposits by their signed counterparts in (FH) and
(6H). The combinatorial moment and separated-band identities survive.
They contain no sign-sensitive exclusion by themselves.

Explicitly, `G_i=2^(J_i)q^(O_i)` and

    D_i=2^(J_i+L_i)a_(f,i)-c 2^(J_i)E_i
        -q^(O_i+K_i)p_(0,i)-c q^(O_i)C_i
       =G_i(a_i-p_i).

For 3x-1, the positive cycle `5->7->10->5` has z=4 at its depth-two
anchor and `f_2(4)=g_2(4)=4`. It has arbitrarily long P5 histories, but
does not meet every sufficiently large band. The P5 occupancy premise and
strict inverse descent used for MP both fail there. In the rooted consumer
the finite cycle gives only finitely many distinct values, however often
it is traversed. Nothing proved here excludes it.

For 5x+1, retain the lattice `z=3x+1=1 mod3`. The P5 block multipliers
25/8 and 125/16 permit skipping dyadic bands, so L1016's original occupancy
premise cannot be imported. The positive cycle
`13->33->83->208->104->52->26->13` is replayed exactly; it is not a P5
unit-gap cycle. The finite pd certificate specifically consumes
`3^3<2^5`; the corresponding inequality at multiplier five is false.
Thus even this part of the whole-H2 construction is not a base-free
quinary exclusion theorem.

The equation itself also has a nonzero quinary control: take
`(a,p)=(2236,2188),(26236,26188),(50236,50188)`, all at t=48.
Each pair lies in one ordinary band. Each a has a genuine depth-two
forward block ending at depth two; each p has a genuine depth-three past.
All four endpoint types stay in the lattice `z=1 mod3`. The two equations
(6H) are checked exactly. These are short histories, not an assertion that
the pairs pass the growing L1016 windows. They prevent any unsupported
claim that the generic collision equation is itself ternary exclusion.

Ordinary integrality is used at each decisive place: real band membership;
one integer per completed cylinder; the integer product formula for s;
the same integer a=p in the zero fibre; one fixed initial anchor in the
window extension; and a fixed finite set of positive sources in (RH2).
Neither word multiplicities, independent Haar residues, rational seeds,
nor a family whose source grows with its window can replace these objects.

## Unbounded pd-segment deposits

[[theory/g2_divergence/L4972_unbounded_shallow_pd_centers/_index|L4972 constructs ordinary growing pd-to-pd segments with endpoint depths at most three and unbounded affine centers]]. Equal full depth counts can also have unbounded inverse-deposit variation. A strip depending only on the endpoint-depth bound therefore cannot extend the P5 common-interval construction. The sources vary in the counterfamily, so this does not refute a source-dependent bound or the fixed-source rooted consumer.
