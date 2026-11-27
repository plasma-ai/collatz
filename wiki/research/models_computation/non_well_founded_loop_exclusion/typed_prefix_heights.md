---
name: research/models_computation/non_well_founded_loop_exclusion/typed_prefix_heights
desc: "Signed heights over exact integer prefixes permit shrinking margins, but rational and proper rational residue costs are obstructed."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:14:25Z
---

# research/models_computation/non_well_founded_loop_exclusion/typed_prefix_heights

***

The [[research/models_computation/non_well_founded_loop_exclusion/_index|whole-cycle sketch]]
needs an actual contextual interpretation. One way to allow signed values
without losing context closure is to keep the numerical prefix as a type.
This gives a construction distinct from requiring an interpreted state
and all matrix entries to be nonnegative.

## An exact ordinary-integer state

The state is (n,h), where n is a positive integer and h is an arbitrary
real number. Compare two states only when their n coordinates agree,
and then compare their heights. For five freely signed cost functions,
define the digits by

    F(n,h)=(2n,h+f(n)),    T(n,h)=(2n+1,h+t(n)),
    A(n,h)=(3n,h+a(n)),    B(n,h)=(3n+1,h+b(n)),
    C(n,h)=(3n+2,h+c(n)).

Each digit preserves height differences within a type. Let L=(1,0) and
let the terminal R observe h. Prefix states of different numerical values
are incomparable; this is not a total prefix order.

All six carries preserve their numerical type exactly. Their cost
differences must be nonnegative at every positive integer prefix. An
unchanged suffix then preserves each comparison, since it sees the same
numerical input on both sides. The three leading boundaries are

    a(1)>=t(1), b(1)>=f(1)+f(2), c(1)>=f(1)+t(2).

The dynamic terminal comparisons are f(n)>=0 and t(n)-c(n)>=0.
Requiring either to be strictly positive for every n gives a strict step
on every nonterminal integer cycle. The exact same-string loop then
contradicts irreflexivity. No lower bound for h or uniform positive margin
is needed. For example, a proposed margin 1/n^2 is positive at every
finite integer prefix, even though it tends to zero.

The canonical scalar value is

    H(1)=0, H(2n)=H(n)+f(n), H(2n+1)=H(n)+t(n).

Thus the construction measures one actual integer and all its finite
binary prefixes. It is not a comparison of formal cycle numerators.
Its unresolved task is to construct the cost functions and prove every
carry, leading-unit and dynamic inequality.

## Rational costs fail, including a finite residue repair

[[theory/models_computation/non_well_founded_loop_exclusion/L5384_rational_prefix_height_obstruction/_index|L5384]]
proves that rational cost functions give only the zero weak interpretation.
The coefficients may be arbitrary real numbers and the functions need
only be defined at positive integers. The result therefore covers rational
increments with shrinking margins, beyond the finite-state uniform-drop
obstruction.

The proof first removes positive powers of n by the carry inequalities.
It removes constant terms by comparing the binary and ternary heights of
3^k. The remaining costs are O(1/n), so H(floor(2^(k+s))) converges
uniformly. Actual odd comparisons force its right-continuous limit to be
invariant under the irrational shift log2(3/2), hence constant. Consequently

    H(n)=gamma-W(n), W(n)=sum_(j>=0) f(2^j*n).

A nonzero nonnegative rational f gives a positive decaying leading term
for W, incompatible with W(3n+2)>=W(2n+1).

If the proper rational costs also depend on n modulo a fixed integer m,
the same argument shows that both dynamic margins vanish at every prefix
n congruent to -1 modulo m. The key coefficient is the positive sum of
the leading terms along the finite residue orbit -1,-2,-4,... . Thus
adding a finite residue phase to decaying rational costs does not supply
either universally strict parity.

These are author arguments, with no independent review. The limit proof
does not rely on the earlier measure rigidity, reset or Mahler premises.
It excludes these constructions and supplies no Collatz cycle theorem.

## A nondecaying residue height misses every cycle

The restriction to decaying residue costs is substantive. For D>=1,
define V_D(n)=3^(-D)*n^D on multiples of three and zero elsewhere.
Its digit increments V_D(bn+d)-V_D(n) have exact carry and leading
comparisons. Its even margin is positive precisely when the even source
is divisible by three; its odd margin is positive precisely when the
odd source is divisible by three. Thus it is a nonzero weak interpretation.

Every positive cycle avoids multiples of three: an odd step leaves that
set, and neither parity can re-enter it. Consequently this interpretation
has zero margin on every positive cycle. The sign and multiplier matter:
the 5x+1 control step 13 -> 33 violates its numerical weak comparison.

A concrete repair adds proper rational digit costs depending on the
integer prefix modulo three, with any nonnegative multiple of V_D
available to fund their negative margins on transient states.
[[theory/models_computation/non_well_founded_loop_exclusion/L5386_transient_growth_correction_obstruction/_index|L5386 excludes that repair]].
Odd source integers congruent to five modulo six have V_D=0 at both
ends and have dense logarithmic phases. Their comparisons still force
the correction's binary-prefix limit to be constant. The even correction
is nonnegative on both unit residues, and its dyadic-tail asymptotics
then force it to vanish there. Every cycle remains in the zero-margin
region. This author argument covers corrections modulo three, not all
nondecaying finite-residue constructions.

The [[research/models_computation/non_well_founded_loop_exclusion/construction_tests/_index|finite construction tests]]
retain the exact rational and residue scopes, including unresolved
solver cases. Those solver outcomes are not premises of L5384 or L5386.

## Exact checks of what the criterion asks for

On a known positive 3x-1 cycle through 5 or 17, change the odd comparison
to t(n)>=b(n). On a known positive 5x+1 cycle through 13 or 17, use the
five quinary digit costs and compare the binary odd cost with digit 3.
The [[research/models_computation/non_well_founded_loop_exclusion/evidence/_index|literal control loops]]
return to their same canonical strings. Assigning a separate formal cost
to every letter and integer prefix makes the height differences telescope
to zero. Requiring one parity to have margin 1/n^2 instead makes their
sum positive. Every genuine control loop therefore defeats the proposed
conditions, including this shrinking-margin version.

An acyclic calibration permits a negative and unbounded height. Replace
the dynamic rules by R->1R and give every digit constant cost -1. Each
carry is equality. The leading ternary digit has cost -1 and its binary
normal form has one or two digits, so every leading comparison is weak.
The dynamic step decreases height by one while the numerical map
n->3n+1 grows indefinitely. This comparison criterion excludes loops
without imposing termination.

## Remaining construction gap

There is no supplier in the rational class. A replacement would need
costs outside these precise hypotheses, or several coupled height
coordinates. Unbounded arithmetic dependence is not excluded merely by
the constant-limit argument; the final rational leading-term contradiction
would require a new premise. Nor does the finite-residue result prove
that every partially strict scheme fails: a separate argument could seek
to force each nonterminal integer cycle to encounter its strict states.
Neither replacement is constructed here. The whole-target interpretation
problem remains open.
