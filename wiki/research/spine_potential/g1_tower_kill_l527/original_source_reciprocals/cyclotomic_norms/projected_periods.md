---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/projected_periods
desc: A quadratic Gaussian-period projection escapes the literal norm bound, with complete source values and primitive content retained.
tags: []
sources: []
created: 2026-10-30T05:18:08Z
updated: 2026-10-30T08:27:36Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/projected_periods

The target is L527 for one unchanged ordinary positive source C=x0+1.
The complete-source identities and real summability are those of
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/summable_sources|the summable-source argument]].
Write a for the complete earlier prefix, b_l>0 for the literal deposits
in a following finite window, B=sum b_l and T_l=v2(b_l). Successive
occupied clocks differ by at least two. The whole window retains
C+a+B at its actual endpoint. All deductions here have author standing.

The attempted supplier first projects the entire tail to a quadratic
field, then takes its full primitive norm. This changes the constructor:
it is not a nonrational component of the old literal dyadic norm. A finite
ordinary source disproves transporting the old bound to this projection.
Every fixed bound on the number of deposits has a qualitative negative
late gain by the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/resonant_sources|bounded-window S-unit argument]].
The required cofinal original-source price remains open when the number
of weighted deposits grows.

## Changing only the conductor

The same obstruction extends to literal full norms at conductor
m=2^s 3^r. Choose e by e=3 modulo 2^s and e=2 modulo 3^r, omitting
any modulus equal to one. The automorphism sigma(zeta)=zeta^e lies in
the decomposition group at both two and three: it is Frobenius on the
unramified factor and arbitrary inertia on the ramified factor. The
extension is abelian, so it fixes every prime over each of these primes.

For a root of unity xi!=1, its two-adic order v2(1-xi) is zero unless
xi has two-power order, in which case it is at most one. Thus the first
nonzero term in sum b_l(zeta^l-zeta^(el)) has uniquely least valuation.
The difference vanishes only if every occupied zeta^l is fixed.
Since gcd(m,e-1)<=2, every such root is rational. For a nonrational
literal tail, the nonzero difference therefore pays the complete
three-power content and source order at two, just as in the dyadic case.
The primitive leading coefficient gives again

    g(J)<=log2(2B),
    g(J)=(v2(J(C))-log2||J||_1)/deg J.

Ramification at three changes the individual normalized valuations, not
the Gauss-content identity: sum over the conjugates of min(h,v3(A)) is
the content order of Norm(3^h X+A). At each fixed prime the difference
has at least v3(A). This is why the entire content is still paid.

The argument does not cover every conductor. For example, 683 is prime,
ord_683(2)=22 and ord_683(3)=31. Their decomposition subgroups intersect
only in the identity. Trial division through 23, 2^11=-1 modulo683,
2^2!=1 and 3^31=1 certify these facts. This defeats that common-automorphism
test, not every possible norm estimate. No degree-682 norm price or H1
supplier is asserted from it. The lower-degree repair below has an actual
complete-price first test.

## A quadratic period with different actions at two and three

Let zeta have order eleven and

    eta=zeta+zeta^3+zeta^4+zeta^5+zeta^9,
    eta'=-1-eta,    eta^2+eta+3=0.

These identities follow by multiplying and reducing modulo
1+z+...+z^10. The same coefficient computation gives
sigma_3(eta)=eta and sigma_2(eta)=eta'. In the quadratic field,
two is inert, since X^2+X+1 is irreducible modulo two, whereas three
splits into the two simple roots zero and minus one modulo three.
The old sigma_3 difference is IDENTICALLY ZERO after projection.
The nontrivial conjugation exchanges the two primes over three, so it
cannot replace sigma_3 in that content argument.

Partition the complete deposits into B0, B+ and B- according as l
is zero, a nonzero quadratic residue, or a nonresidue modulo eleven.
The normalized relative trace is

    alpha=a+B0+(eta B+ + eta' B-)/5=u+v eta,
    u=a+B0-B-/5,    v=(B+-B-)/5.

Set h=max(v3(denominator(u)),v3(denominator(v))), D=5*3^h,
A=Du and V=Dv. Clear this whole denominator, including five, and put

    H(X)=(DX+A)^2-(DX+A)V+3V^2,
    c=gcd(all coefficients of H),    J=H/c.             (1)

When V!=0 the discriminant is -11V^2 and J is positive at every real
X. There is no exceptional original root to discard. Its full ternary
content is

    v3(c)=min(h,v3(A^2-AV+3V^2)).                       (2)

If h>0, at least one of A,V is a ternary unit. If the constant coefficient
is divisible by three, 2A-V is a unit modulo three. Hence the linear
coefficient has order exactly h, proving (2); h=0 follows from the
leading coefficient. The remaining factor of c is one of 1,5,25.

The projection weight differs from one by a two-adic unit at every
nonzero residue l modulo eleven. In the integral basis 1,eta, the
coefficient of eta in each such difference is also a unit. Thus the
first altered deposit cannot cancel with any later deposit, and V!=0
whenever there is an altered deposit. The complete original value has

    v2(J(C))=2T_l,                                    (3)

where l is that first altered index. Indeed the true completed source
value has order greater than the last deposit clock. Subtract it from
C+alpha. The first difference has order T_l; inertness makes its norm
order twice T_l. The clearing and the full content are odd.

### An exact escape from the old bound

Take x0=2^64-1, C=2^64, and the single even block with zero-based index
18 in its actual orbit. Its complete earlier mass and deposit are

    a=58806060794451349845812739426541165871104/3^95,
    b=43556142965880123323311949751266331066368/3^96.

Here l=96 is a quadratic residue modulo eleven, u=a, v=b/5,
T_l=135 and c=243. Reconstructing every coefficient of (1) gives

    [2^v2(J(C))/||J||_1]/(2b)^2
      =40483766022843281411184472189571654752207506882090305742200116101065766026718820758174775041
       /16660887083395618987187880489573948643751591220331042216661204305051289866756088820804684556
      >1.                                             (4)

Therefore g(J)>log2(2b) for this projected family. Its actual gain is
approximately -15.516 bits: (4) escapes the specific previous bound,
not the fixed-integer ceiling and not the cofinal selection problem.
The source is one finite ordinary witness, not an infinite H1 orbit.

## Shifted projections keep the original constant

Define P_j=5 if j=0 modulo eleven, eta on the residue class, and eta'
on the nonresidue class. For each t modulo eleven use

    w_t(l)=P_(t+l)/P_t,
    alpha_t=a+sum b_l w_t(l).                           (5)

The denominator is nonzero and w_t(0)=1. For t!=0 its inverse introduces
only three, because Norm(eta)=Norm(eta')=3. At t=0 it introduces five.
Clear the least common denominator of BOTH rational coordinates in (5)
and divide the gcd of all three norm coefficients. Every denominator
and the complete old a are retained.

Each changed weight differs from one by a two-adic unit with unit eta
coefficient; this follows by checking the nine possible pairs among
5,eta,eta'. Thus the first changed clock again gives (3), and the form
is positive definite. If no weight changes, the form is just a power
of the original positive affine prefix. The finite evidence tests all
eleven shifts and full content, rather than choosing a convenient shift
after measuring only its value.

This repairs the fixed residue pattern without supplying its price.
For example, fixed-sign quadratic positivity removes the root question,
but it does not bound the three-adic cancellation in the ENTIRE earlier
prefix and changed tail. Real mass bounds alone control neither that
content nor the primitive leading coefficient in the useful direction.

## Whole-target implication and remaining gap

H1 supplies the unchanged positive integer C and a divergent orbit.
The real source has finite sum S and moving tail masses tend uniformly
to zero. The projected constructions retain a, all b_l, full clearing,
content, and a nonzero original value. To close the sketch they must
supply cofinal complete forms with g(J) tending to infinity. The ordinary
integer inequality g(J)<=log2 C would then contradict that one source.

[GAP 6-E-P] No such cofinal complete-price bound has been obtained for
period shifts on growing windows. For each fixed bound K on the number
of deposits, all nonrational shifted-period forms have gains tending
uniformly to minus infinity at late starting cuts, including arbitrary
independent norm-one unit factors. The proof uses fixed-length S-unit
finiteness and the complete primitive content. Rational forms remain
affine squares; no growing-K uniformity is asserted.

The whole-H1 supplier, including its existence
quantifier, is target-equivalent by the implication just given and the
vacuous converse. No strictly weaker K or independent standing is claimed.
The acting tool is the exact quadratic norm and its full original-prefix
ternary content, coupled to the first altered binary clock.

The variable norm-one phase repair is analyzed in
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/unit_phases|unit phases and their exact content formulas]].
The six-term S-unit equation rules out every positive exponent, including
the one possible resonance. The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/simultaneous_digits|two-direction growing construction]]
instead forces ternary and binary digits together while exposing the
full denominator and content price that remains open.

The signed fixed source C=0 has no positive deposit here and remains
captured; it is excluded from the V!=0 hypothesis. No reciprocal estimate
is applied to repeated cycles. Changing the multiplier to five changes
the denominators and Frobenius actions, so the ternary content calculation
is not a quinary price theorem. The source-seven root remains
9(M-7)/4096. All finite realizers remain separate witnesses.
