---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/zero_exit_returns
title: "Boundary returns, signed crossings and the closing divisor"
desc: "Exact closing arithmetic excludes two binary word classes; whole-word norms and finite-prime controls isolate the remaining divisor gap."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:48:47Z
---

# Boundary returns, signed crossings and the closing divisor

***

The
[[theory/g0_cycles/shifted_gcd/L2730_global_bound/_index|unrestricted shifted-gcd target]]
G<=2q remains open. The proposed universal finite boundary-return rank
inequality is false: an exact positive ordinary return increases its rank.
The cycle-conditioned closing problem remains open. All results below are
author-recorded at tier zero.

## Complete reductions and the surviving excursion theorem

In cell (delta,d)=(3,5), write S(l,a)=(u,8^l*u-a), in affine slope
order. Physical numerators are n=14U-5; permitted exact exponents satisfy
e=1 modulo three. The
[[theory/g0_cycles/shifted_gcd/L10115_zero_exit_return_reduction/_index|complete zero-exit reduction]]
has a twelve-state component C and two boundaries
B1=S(8,6400640), B2=S(8,10394775). Put H=C union {B1,B2}.
Its 644 covering cylinders, twenty internal rank inequalities and
level-four source reduction remain valid. Its 24 retained boundary
returns are explicitly nonexhaustive tests.

At S(4,0), remove the finite common exponent-one coast. The
[[theory/g0_cycles/shifted_gcd/L10113_zero_offset_tail/_index|ordinary reference-tail reduction]]
and the complete covers force the remaining odd low value
w=873 modulo 131072. Low exponents (4,1,1,7,4) and five high ones
reach B1 with u=(243w+50005)/131072, hence u=2 modulo 243.

[[theory/g0_cycles/shifted_gcd/L10116_centered_boundary_descent/_index|Centering U at 5/21]]
makes every forcing term 5/42. It proves strict decrease of
R(l,a,u)=2^l*u on every positive-length B-to-H excursion whose signed
levels remain at least one. The theorem is uniform in length and
intermediate levels; it includes the exact small ordinary input checks.
Thus a primitive ordinary cycle meeting H must have a boundary excursion
that reaches signed level zero or reverses the original slope order.

## The universal first-return inequality is false

The statement under attack was that every permitted positive ordinary
first return from B1 or B2 to H strictly decreases R. The
[[theory/g0_cycles/shifted_gcd/L10117_universal_boundary_rank/_index|exact counterexample to that statement]]
uses a 102-row bridge

    B1 -> S(4,14760) -> S(10,383499900) -> S(8,23412060)
       -> S(0,-295) -> S(4,0).

Append t common exponent-one rows and the five-row source supplier.
Every t>=0 has a common ordinary dyadic input cylinder. The full B1
return has 107+t rows and scalar map

    R_t(u)=A_t*(u+h)+k,
    A_t=3^(107+t)/2^(263+t),
    h=11839660693375499763094865902530833059878748532867040171455559530/3^82,
    k=50005/2^17.

For t>=160 the B1 output is larger than its positive input. The first
H entry is the preceding row at S(7,771840); it increases R already
for t>=158. The t=160 witness is an exact 267-row ordinary return,
with first H entry at row 266. Its additional congruence
u=731 modulo 1215 gives both the original source supply and reduced
denominator five. Every literal value n/5 exceeds one. The complete
words, large integer input, physical replay and intermediate signatures
are retained with the refutation.

No ordinary closed cycle is constructed. Any finite number of the
expanding returns can be concatenated on a common dyadic cylinder;
an infinite ordinary orbit does not follow. The centered theorem
survives because the bridge crosses its signed-level boundary.

## What the additional complete covers supply

[[theory/g0_cycles/shifted_gcd/L10118_crossing_component_covers/_index|The complete crossing certificates]]
give thirteen ordinary coalescing consumers and a ten-state component D.
The 1111 complete component leaves have 33 edges. Each decreases

    J(l,a,u)=u/((a+5/21)/8^l-5/168).

The finite set of positive rational weights admits one integer scaling,
so a distinct infinite pair cannot remain in D forever. It reaches H
or E={(6,186600),(8,23412060)}. Neither E state has a complete global
return treatment. At S(0,-25) and S(3,3130), exact guarded self-returns
(243u+80)/256, u=144 modulo 256, strictly decrease ordinary inputs
and preserve the rational fixed value 80/13.

The absolute-value extension of J is false: the actual crossing
(144,169)->(216,32) increases |J|. Nor can a monotone function of the
B1 low value provide universal whole-return descent, since the explicit
B1 return increases that value. Complete finite covers remain useful
at their stated scope; enlarging them cannot repair a false universal
supplier without a new closing hypothesis.

## Exact cyclic repair and remaining gap

For the explicit family above, set x=u+h and

    L=h+k=K/(2^17*3^82),
    K=1551848006402113504948370330097145984603738386486617026684794267558205.

Then x'=A_t*x+L. The
[[theory/g0_cycles/shifted_gcd/L10119_common_coast_closing_divisor/_index|full cyclic-divisor argument]]
uses one ordinary cycle of m returns, total coast T, and
P=3^(107m+T)<Q=2^(263m+T). At each rotation it requires

    Q-P divides K*S/Q_first,
    S=Q*(1+A_last+A_last*A_previous+...+A_last*...*A_1).

The exact divisor excludes all one- and two-return cycles. A cyclic
rotation and size bound give (1-P/Q)*2^263<=K*m, which the exact
worst-total-coast test excludes for every m<=1000, with arbitrary
nonnegative coast choices. This is a first test of the full-closing
repair, not an arbitrary-length exclusion. The size bound becomes
vacuous for sufficiently large m.

The hardest focused input is nondivisibility of this unbounded cyclic
sum, including all ordinary adjacent values and closing equality.
The [[theory/g0_cycles/shifted_gcd/L10120_common_coast_normal_form/_index|valuation-coupled normal form]]
makes this input exact. Integrality of one return output already fixes
u modulo 2^(263+t), and that class is the physical cylinder, so the
coast and boundary rows add no independent condition. The original-source
congruence is automatic in a cycle, since each input is a preceding
integral output. With
Z=2^17*(3^82*u+N), the family is the single map

    Psi(Z)=3^(v2(Z)-156)*odd(Z)+K,

and the gap is that Psi has no positive integer cycle whose valuations
all stay at least 263. Such a cycle is a positive 3x+5 cycle of a fixed
block shape; its reduced literal-unit denominator is five or one, according
as five does not or does divide the boundary values Z. Shape-only and
fixed-depth-floor relaxations do not exclude it:
Psi with other constants has cycles above its valuation floor, and
positive rational closed words built from convergents of log2(3) pass
every fixed-depth floor. The general size and linear-form estimates give
necessary length bounds; the binary classes below admit stronger exclusions.
The exact divisor, adaptive-depth arithmetic and
cycle-dependent uses of the physical constraints remain open. Identifying
the physical conditions with integrality does not rule out using their
consequences to prove nondivisibility, and does not identify this focused
problem with the general all-cell gap.
The source residue u=2 modulo 243 is already forced by an integral
return output, so adding that residue alone cannot repair the gap.
Other boundary return families still need their own treatment.
S(6,0) and S(8,0) remain open on their full k=1 domains, u=9 modulo
sixteen. The unrestricted all-cell divisor and crossing-free height
problem are separate open links. No finite return census is the target.

## Whole-word arithmetic in the binary coast alphabet

For t=159,160, put a=3^266, b=2^422, alpha=a/b and beta=3a/(2b).
The return maps on Z are A(Z)=alpha Z+K and B(Z)=beta Z+K. For a
word w of length m with n B letters, let c_j count B letters in its
last j positions, and define

    F_w(X)=sum_(j=0)^(m-1) 2^(n-c_j)*3^c_j*X^j,
    H_w(X)=2^n-3^n*X^m,
    P=b^(m-1)*F_w(a/b), D=b^m*H_w(a/b).

The
[[theory/g0_cycles/shifted_gcd/L10121_common_coast_word_resultant/_index|whole-word resultant argument]]
retains the exact closing value Z_0=K*b*P/D. For D>0, ordinary closure
is equivalent to D|K*P, and integrality then holds at every rotation.
The common divisor g=gcd(D,P) divides Res(F_w,H_w). When gcd(m,n)=1
the resultant is nonzero. After removing its powers of two and three,
call it R*. A sufficient exclusion is D not dividing K*gcd(D,R*).
This is a whole-word condition, not divisibility of separate boundaries.

The exact failures narrow that supplier. The primitive word 0011011
has g=7 although neither zero-run gap nor their product is divisible
by seven. For A^500 B^1001 the norm is larger than D, defeating the
unrestricted norm-size comparison, but gcd(D,R*)=1 excludes that
word. A changed-constant control has a common modular root different
from the actual a/b, so the norm condition is not equivalent to closure.
The primitive word 01011010 has Res(F,H)=0; cancelling its polynomial
gcd 3X^2+2 leaves a nonzero resultant supported at two and three and
excludes this word. Formal cancellation preserves the full rational
closing function and does not shorten the physical word.

The
[[theory/g0_cycles/shifted_gcd/L10122_common_coast_binary_exclusions/_index|mechanical and two-run exclusions]]
settle every coprime-count mechanical word and every A^r B^n,
r,n>=1, at arbitrary length. Mechanical rotations have a unit
commutator defect. For two runs, the full geometric sum gives
g|(b^r-a^r) and g|((3a)^n-(2b)^n). Both exclusions retain the
explicit qualification that they consume the published logarithm
estimate of L328; that theorem is not re-derived here. Arbitrary
switching is not covered by these word classes.

The
[[theory/g0_cycles/shifted_gcd/L10123_common_coast_finite_places/_index|finite-prime controls]]
show why fixed local substitutes cannot finish the argument. A
primitive coprime-count four-run family has actual common divisor
divisible by 7^k at every prescribed depth k. Its real height is too
small for an ordinary cycle. A different construction gives primitive
positive rational two-run cycles integral at every prime in any fixed
finite list, with every real phase exceeding any prescribed floor.
It retains the exact closing equality and exact valuations 422,423;
nonordinary closure follows with the two-run theorem's qualification.
The retained compressed witness avoids denominator primes
2,3,5,7,11,13 and has every Z_i>2^423.

The live next input is a whole-word norm-intersection bound, or a
prime power chosen from the current D that separates K*P at the
actual root a/b. Polynomial factors must first be cancelled when
present, and modular multiplicities must be retained. The first
tests above leave this supplier unrefuted and unproved. A fixed
prime list, a bounded seven-adic valuation, or independent run-gap
tests cannot replace it. The complete boundary polynomial remains
available for a cycle-dependent argument. Other coast alphabets,
other boundary returns and the all-cell target remain open.

## Two-sided arithmetic and local polynomial ranks

The binary closing gap also admits the exact two-sided arithmetic below.
These statements retain ordinary integrality where it is needed; the
positive rational controls only test specific relaxations.

### Two-sided packing and the complete zero carry

The
[[theory/g0_cycles/shifted_gcd/L10124_common_coast_phase_packing/_index|phase-packing theorem]]
fixes a phase from its radius-j context modulo
2^(1+sum future s)*3^(266+sum past(s-156)). Distinct ordinary
phases in one context cannot both lie below that modulus. The exact
finite representative checks give minimum >2^3375. With the explicitly
retained published Rhin/L328 input, an ordinary binary cycle has
period m>2^301 and violates p_w(L)<=3334L for some L; in particular,
at most 1667 pairs of constant runs are excluded. These are necessary
conditions and a specified class exclusion, not a uniform exclusion.
The [[theory/g0_cycles/shifted_gcd/L10128_common_coast_reciprocal_floor/_index|reciprocal packing consumer]]
instead sums all dyadic height bands. With C=2^422*3^266 it gives
sum_i 1/Z_i<=256/(C^3*(C-4)), independently of period. Exact
continued fractions then force m>2^3125 without the published
logarithm estimate. The complexity exclusion retains its own
qualification; neither conclusion excludes arbitrary periods.

At a sufficient radius at a minimum, the phase equals its least
representative rho and its nonnegative integer carry h is zero. The
[[theory/g0_cycles/shifted_gcd/L10125_common_coast_cyclic_carries/_index|complete carry identities]]
retain every adjacent and closing row. If the original closed value is
K*S/D, the carry intercept is C=(K*S-D*rho)/M, with
gcd(D,C)=gcd(D,K*S), including all prime powers. Increasing the radius
preserves that gcd too. Thus the window does not supply a second
divisibility obstruction. The actual zero-return equality C=0 remains
open, as does the proposed implication forcing a second low phase.
At the full period radius j=m-1, the
[[theory/g0_cycles/shifted_gcd/L10130_period_radius_closing_residue/_index|canonical closing-residue identity]]
gives M=2PQ/3^w_0 and KS/M<2^-189. Every phase of a hypothetical
ordinary cycle is already a zero source there. For any closed word,
C=-((-KS M^(-1)) mod D) lies in (-D,0]. Thus the nonpositive
sign is uniform at this period-dependent radius, but strict negativity
is exactly the original D not dividing KS, with all multiplicities.

Pointwise carry descent fails on positive ordinary edges. A fixed sign
for the full carry at a minimum fails on explicit complete rational
cycles, including a control that jumps from positive to negative as
the radius grows without reaching zero. These controls do not refute
an ordinary zero-source return theorem.

### The exact restriction on local polynomial certificates

The
[[theory/g0_cycles/shifted_gcd/L10126_common_coast_polynomial_ranks/_index|universal-context construction]]
inserts a finite context-covering prefix into complete high rational
cycles while preserving all required valuations at any fixed finite
prime set. It shows that every polynomial potential on a fixed full
context graph that is nonincreasing on all sufficiently large ordinary
edges must be the same constant at every context. This includes
polynomial functions of the carry coordinate and retains the original
physical-source condition u=2 modulo 243.

The obstruction is unconditional and does not apply a rational cycle
as an ordinary counterexample. Polynomial inequalities true on an
unbounded arithmetic progression have the corresponding eventual
real sign; a complete high rational cycle containing every edge then
forces equality. A certificate restricted to states genuinely reachable
from an ordinary zero source need not contain those progressions and
remains outside the obstruction. The finite zero-source tests through
radius five have no outgoing zero edge, but do not construct such a
restriction at every radius. A finer zero has old carry t_j in
rho_(j+1)=rho_j+M_j*t_j, usually positive. Old zero-source exclusion
cannot therefore be used as an induction hypothesis for the new source.

The [[theory/g0_cycles/shifted_gcd/L10129_projected_zero_source_ranks/_index|projection obstruction]]
also rules out keeping only a fixed coarse context plus the information
that an edge originated at zero at some finer radius. Such projections
are unbounded on every coarse edge, so polynomial nonincrease again
forces a constant. A projected edge does not preserve the extra future
input needed for an edge in the full fine graph. Actual reachability
at the retained radius remains outside this result.

### Selected-root refinement and its unresolved correlation

The
[[theory/g0_cycles/shifted_gcd/L10127_common_coast_discrepancy_norms/_index|discrepancy norm and selected-root identities]]
compute the exact two- and three-adic parts of the whole resultant for
coprime counts. The remaining norm is bounded by
3^Delta*m^(m/2), where Delta is the span of m*c_j-n*j. The retained
large two-run norm still exceeds D, refuting the unrestricted size
inequality. It does not rule out sharper estimates on other words.
The [[theory/g0_cycles/shifted_gcd/L10131_single_swap_norm_bound/_index|single-transposition norm bound]]
has R*<12^m at every length, and mechanical words have R*=1.
The comparison KR*<D for these classes retains the qualified L328
input. An upper bound larger than D is not a lower bound on the
actual norm; it cannot justify abandoning all norm-size arguments.
The same claim proves that the coprime-count power-basis quotient
by the closing element is exactly Z[1/6]/(D), without a
maximal-order assumption. This change of coordinates gives no
additional divisibility condition, but does not prohibit further
whole-word arguments in those coordinates.

An exact change of variable modulo the full D transforms F(a/b) into
a sum of distinct positive monomials at the actual selected root.
Splitting it by the current reversed letter preserves the full gcd.
Refining to pair sums is false modulo seven and forty-nine: the pair
relations leave a possibly nonzero weighted correlation. The full
boundary polynomial vanishes, but its transition terms need not.
Controlling that correlation requires additional whole-word structure.

The live consumer remains exclusion of every nonnegative ordinary
carry cycle containing zero, equivalently full nondivisibility for every
positive-closing binary word. The norm-intersection and selected-root
formulations retain the actual K, every prime-power multiplicity and
the entire boundary equation. None of the local failures is a general
prohibition on a global arithmetic proof. The other coast alphabets,
other boundary returns and all-cell target remain separate obligations.

## Primitive structural factors and full-radius extensions

[[theory/g0_cycles/shifted_gcd/L10134_primitive_cyclic_gcd_factors/_index|The primitive two-schedule construction]]
shows that log gcd(D,N)/log D can tend to one even in positive
literal-unit cycles with minimum greater than one. Its transport uses
the actual common-coast slopes and K but fails their ordinary floor.
This refutes an unrestricted power-saving supplier, while retaining
the possibility of a divisor argument on the actual ordinary domain.
One allowed unit defect removes the displayed structural factor;
multiple defects and arbitrary words require new residual control.

[[theory/g0_cycles/shifted_gcd/L10135_periodic_zero_source_extension/_index|The full-radius periodic extension]] retains
the extra future input and computes its precise residue and matching
length. It excludes constant-context zero edges at every radius,
without excluding arbitrary switching. The zero closing residue
is still equivalent to D|K*S. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/cyclic_sum_factors|repaired cyclic-sum sketch]] gives
the exact failure points, the source qualification for the S-unit
connection and the completed single-defect and periodic first tests.

## Function-field control and its unresolved repair

The [[theory/g0_cycles/shifted_gcd/L10133_function_field_shifted_gcd_control/_index|Frobenius countercycles]]
refute the direct polynomial-degree analogue: in characteristic p=2,3,
A=t^(p+1)+1, B=t^p and the primitive word (1^(p^2-1),p+1)
give denominator one and shifted gcd of degree p^2+p>deg B.
The literal shift x+1 instead requires A=B+1; then equal degrees
eliminate positive-degree cycles for a reason with no integer transfer.
The repair requiring a nonzero denominator derivative and period prime
to the characteristic passes its stated finite tests, but both its
universal theorem and any implication back to 2 and 3 remain open.

## Controls and integrality

The physical exponent checks use the actual multiplier three and offset
five. The q5, q13, q47, offset-five/59, sign and multiplier controls
retain their exact rows. The denominator-13 fixed values survive the
guarded covers. The ordinary prefix
169->32->48->72->108->162->243 remains nonclosed. No conclusion is
transferred unchanged to a sign- or multiplier-changed map.

Each cylinder uses one common ordinary input for both physical paths.
The finite ranks use ordinary integer well-foundedness. The cyclic
divisor uses one complete ordinary closing sequence. Neither a positive
rational fixed point nor a compatible 2-adic infinite word supplies it.

Even the full shifted-gcd inequality would give only the named
all-phase exclusion q<M and minimum greater than one, where G>=2M>2q.
The further bridge from every hypothetical integer cycle to that class
or to a valid residual certificate remains open.
