---
name: research/models_computation/odd_cycle_interpolation/repairs
title: "Exact tests of odd-cycle interpolation repairs"
desc: "Switch cancellation, higher Newton orders, growing delay dimension, residue lifts, cross-prime arithmetic, and stable-algebra relabeling at their precise scopes."
tags: []
sources: []
created: 2026-10-27T08:36:32Z
updated: 2026-10-27T08:36:32Z
---

# Exact tests of odd-cycle interpolation repairs

The [[research/models_computation/odd_cycle_interpolation/_index|interpolation sketch]]
requires an integer-specific construction. The results below state what
each proposed repair supplies and the link it still lacks. All proofs
and finite tests are author-recorded. The deterministic entry point
`evidence/main.py` retains exact witnesses, not discovery logs or saved
success output.

## Cancellation at an exponent switch

Let 2^(a_i)x_(i+1)=3x_i+c with c=1 or -1 and x_i in Z_3. For a
shift s put a=a_i, b=a_(i+s), and delta=x_(i+s)-x_i. Subtraction gives

    2^b delta_next = 3 delta + (1-2^(b-a))(3x_i+c).

The factor 3x_i+c is a unit. If a!=b, put epsilon=v_3(2^|b-a|-1).
It is zero when b-a is odd and 1+v_3(b-a) when b-a is even. For the
latter identity, write |b-a|=2h and use 4^h-1: when 3 does not divide
h its valuation is one, and multiplying h by 3 increases the valuation
by one since z^2+z+1 has valuation one for z=1 modulo 3.

If epsilon differs from 1+v_3(delta), then

    v_3(delta_next)=min(epsilon,1+v_3(delta)).

When the valuations agree, cancellation can raise the result. Thus a
formula obtained by adding the preceding agreement-run length to epsilon
at its last switch is false without an additional noncancellation input.
The positive rational cycle

    x=(89,157,259,103)/47,     a=(1,1,3,2)

is an exact counterexample, with all labels above one and A=7<=2r.
For s=2 and i=0, delta=170/47 has valuation zero. The right-hand
terms are 510/47 and -942/47, each of valuation one, but their sum
is -432/47 of valuation three. Division by 8 gives delta_next=-54/47,
also of valuation three. The smaller word (1,2,5), with cycle
(23,149,169)/229, gives valuation two where this truncated rule gives
one. The exact signed shift identity in
[[theory/models_computation/L5920_odd_cycle_nonexpansion_rigidity/_index|L5920]]
survives this cancellation; it does not require each switch to expand.

## Nonexpansion leaves higher Newton conditions

For r=3^k with k>=1, take the exponent word a_i=2i+1,
0<=i<r, and its unique rational cyclic solution. The numerator and
denominator of every label are odd and prime to 3; the solution is
positive since 2^(r^2)>3^r. The literal equations give the prescribed
2-adic valuations because the labels are 2-adic units.

For a nonzero cyclic shift s the exponent differences are 2s or
2(s-r), so epsilon=1+v_3(s) at every phase. The difference recurrence
is delta_(i+1)=alpha_i delta_i+beta_i, where v_3(alpha_i)=1 and
v_3(beta_i)=epsilon. Unroll this recurrence once around the cycle.
The beta term from the last step has valuation epsilon, while preceding
terms have strictly larger valuations. The coefficient of the initial
delta has valuation r, so moving it to the left divides by a unit.
Therefore v_3(delta_i)=1+v_3(s) at every phase. These equalities also
show that all labels are distinct. The successor is an isometry.

Exact Newton coefficients in cyclic order give the following first failures:

| length r | total exponent A | first negative order | valuation |
| --- | --- | --- | --- |
| 3 | 9 | none | all integral |
| 9 | 81 | 3 | -1 |
| 27 | 729 | 4 | -1 |

At r=9 all leading valuations are (0,0,1,-1,-2,-3,-5,-6,-7).
Thus even an isometric rational cycle at a permitted period need not
interpolate on its original nodes. These are not integer countercycles:
A=r^2>2r excludes the premise that all labels are at least one.
The four-way equivalence of L5920 stays on its stated domain.

## Delay vectors: actual interpolation with growing dimension

Set Y_i=(x_i,x_(i-1),...,x_(i-n+1)). For a phase shift s, the vector
difference valuation is min_(0<=j<n) t_(i-j), where
t_i=v_3(x_(i+s)-x_i). The delayed successor is nonexpanding precisely
when this minimum is constant in i for every s. Necessity follows from
cyclic closure, and sufficiency is the definition of nonexpansion in
the maximum norm.

The least delay for the seven controls is respectively 1,2,1,1,6,1,1
in the order (3x+1 at 1,19/5,5/7; 3x-1 at 5,17; 5x+1 at 13,17).
Subtract x_0 from every coordinate and divide by 3^e, where e is the
minimum valuation of a difference between distinct original labels
(take e=0 for a singleton). The resulting integral tuples at these
least delays are pairwise distinct modulo 3.

Residue separation supplies a polynomial, not just a norm test. For
each pair i!=j choose a coordinate l(i,j) at which the difference is a
unit, and define

    E_i(Y)=product_(j!=i)
      (Y_l(i,j)-Y_(j,l(i,j))) /
      (Y_(i,l(i,j))-Y_(j,l(i,j))).

Its coefficients are integral and E_i(Y_j) is the Kronecker delta.
The vector polynomial sum_i Y_(i+1)E_i interpolates the cycle.
The checker constructs the factors and evaluates every cardinal product
and every successor on the seven controls.

This repair has no useful scalar period conclusion at unrestricted
dimension. For r>=3 choose the least even b with 2^(r-1+b)>3^r and
take (1,...,1,b). Its positive rational cycle starts at

    x_0=(3^r-2^r)/(2^(r-1+b)-3^r).

All labels are odd rationals with denominator prime to 3, and their
residue pattern is one 1 and r-1 copies of 2. The cycle is primitive:
a smaller period of its labels would repeat their actual exponent word,
whereas that word has exactly one exceptional letter. At delay n<r-1,
at least two tuples have only residue 2. Their next tuples do not all
agree, since one reaches the unique marker. Residue functionality already
fails. At n=r-1 all tuples are distinct modulo 3, and the cardinal
construction works. Thus the least dimension is exactly r-1.

The family has A<=2r. If r is odd, the even choice b=r+1 gives
2^(2r)>3^r. If r is even, r>=4 and the even choice b=r gives
2^(2r-1)>3^r. Minimality gives the claimed inequality in either case.
At r=5 its minimum label is 211/13>1. The executable checks lengths
3 through 12, including the actual cardinal maps at delay r-1.

Independently, arbitrary periods r<=3^n occur for integral polynomial
maps on Z_3^n by choosing r distinct residue vectors and using the
same cardinal products. A general dimension-dependent theorem cannot
exclude the length-r example at dimension r-1. An integer-specific
bound on necessary dimension, or a restriction on the constructed
polynomials, is missing. The rational family does not refute such an
integer-only bound.

## Integer-valued polynomials lose the period bound

For every r>=2 the rational polynomial

    F_r(X)=X+1-r*binomial(X-1,r-1)

sends 1 to 2 to ... to r to 1. Binomial polynomials take integer values
at every integer, including negative integers. Since ordinary integers
are dense in Z_3 and F_r is continuous as a Q_3 polynomial, it maps
Z_3 into Z_3. Thus allowing integer-valued polynomials, instead of
integral coefficients, admits arbitrary periods. The checker evaluates
periods 5,7,10,27 and exhibits nonintegral Newton coefficients.

Likewise (X^3-X)/3 is integer-valued on Z_3 but sends 0,3 to 0,8,
expanding a pair. Analyticity and preservation of Z_3 alone do not
supply nonexpansion. The elementary argument applies to maps separately
known to be nonexpanding, not to every analytic Z_3-valued map.

## Integer trajectory lifts do not give integer closure

Let a rational odd cycle have denominator q coprime to 6, exponent sum
A, and initial label x_0. For any N choose a positive integer n with

    n=x_0 modulo 2^(A+1)*3^N,

using the inverse of q modulo that modulus. After i prescribed steps,
its difference from the rational cycle is exactly

    3^i*(n-x_0)/2^(a_0+...+a_(i-1)).

Its 2-adic valuation is at least one through the endpoint. Consequently
each proposed image is odd, so each prescribed exponent is the actual
valuation in the integer trajectory. The difference has 3-adic
valuation at least N at every phase. The segment closes modulo 3^N,
but exact closure would force n=x_0 through the affine return equation.

For the 19/5 cycle and N=3 this gives the actual integer trajectory

    695 -> 1043 -> 1565 -> 587.

The endpoint difference is -108, divisible by 27. The pair 1043,1565
has difference valuation 2 and its successors 1565,587 have valuation
1. The checker repeats this at N=3,...,8; the proof works at every
N>=3. Arbitrarily fine modular closure, even on genuine positive integer
segments, cannot replace one fixed integer cycle. Their inverse-limit
cycle has rational initial value 19/5.

## Ordinary denominator arithmetic and pair spacing

For a word (a_i), set S=0,A=0 and replace S by 3S+2^A and A by
A+a_i at each step. The return map and exact cycle equation are

    U_word(x)=(3^r*x+S)/2^A,
    D=2^A-3^r,     D*x_0=S.

Ordinary integrality requires D|S. At each prime p dividing D the
return multiplier is 1 modulo p, and the translation S/2^A must vanish
to the full required prime-power order. This restates the integer
divisibility; it supplies no estimate. Since v_3(D)=0, it is absent
from the 3-adic shift ledger. Scaling all labels by D does not fix
coefficient integrality: the coefficient of degree k in D*F(Y/D)
is D^(1-k) times the old coefficient, a 3-adic unit multiple.

The actual control equations give (D,S)=(5,19) for 19/5 and (7,5)
for 5/7. Their return translations modulo D are 2 and 6. For the
3x-1 seven-cycle, using its actual negative offset gives
(D,S)=(-139,-2363), with complete denominator cancellation. The two
5x+1 three-cycles have D=3 and S divisible by 3. Their multiplier
must remain 5 in this calibration.

Bounded 3-adic precision does not determine the ordinary denominator.
Replace the last letter of (1,1,3) by 3+2*3^(N-1). The cyclic
labels agree with the original ones modulo 3^N, but their reduced
denominators for N=1,2,3,4 are respectively 101,2021,8388581,
576460752303423461, instead of 5. The shift-one agreement count
remains one. These exact tests do not prove independence of all-scale
local data from every global arithmetic constraint.

There is also a necessary pair-spacing divisibility. If two phases
agree in their preceding L exponents and in a forward block of total
exponent B, then for integer labels their current difference is divisible
by 3^L and 2^B. The backward equations give the first divisibility;
the forward equations give the second because 3 and 2 are coprime.
For a rational cycle with common denominator q coprime to 6 the same
statement holds for q times the difference. The strongest tested divisor
3^L*2^B and the scaled span are (3,30) for 19/5, (1,6) for 5/7,
(1,2) for 3x-1 through 5, and (9,74) for 3x-1 through 17.
No size contradiction follows. A global span or covering estimate that
beats these divisors is missing.

These two arithmetic gaps belong to a cross-prime Diophantine approach:
one would need a rule connecting an expansion deficit to a missing
factor of D, or a height estimate making a required pair divisor exceed
the span. Their stated first tests provide identities and examples, not
such estimates.

## Cyclic algebras and the scope of nonlinear relabeling

Let X=(x_i) in Q_3^r and sigma be cyclic shift. Adjoining all phases
gives a stable full-rank algebra A=Z_3[X,sigma X,...]. If A were
generated over Z_3 by Y, then sigma Y=F(Y) for an integral polynomial,
and its coordinates would give a faithful period-r labeling. The
[[theory/models_computation/L5921_cyclic_label_algebra_not_monogenic/_index|exact 19/5 algebra]]
has no such generator. Its integral closure is Z_3^r, which is
generated by one element precisely for r<=3. The full residue
itineraries of the rational words (1,1,3,2) and (1,1,1,1,4) already
generate the full split algebras at lengths four and five.

The smaller stable algebra generated by Y=(0,1,3,4) does give an
integral polynomial cycle for the length-four word. Its original labels
cannot be recovered by an integral polynomial, although a finite bijection
still remembers the period. Thus whole-algebra failure is not failure of
all faithful nonlinear relabelings. The unsupplied step is a uniform
integer-specific selection rule at unknown period; the displayed success
only constructs one of the already permitted periods.

## Other changes and the remaining link

Affine changes and coprime iterates preserve the scalar obstruction by
L5920. A noncoprime iterate can lose all the period information: U^7 on
the native 3x-1 seven-cycle is the identity polynomial. This is checked
explicitly, without drawing a bound on the original period from it.

At p>=5 the literal multiplier 3 is a unit, so the equal-exponent
contraction disappears. This by itself supplies no coefficient theorem.
Exact tests give integral interpolants at p=5 for the rational words
(2,2,3,2,1,3), (2,2,2,4,2,2,2,2), (2,2,2,2,1,2,2,2), and at
p=7 for (1,4,3,1,1,1,3,4), (1,4,2,4,2,1,1,3,1,2),
(4,1,1,4,1,2,4,1,1,4,4,1). The integer 3x-1 seven-cycle fails
at both primes. These rational examples and the negative-offset control
neither prove nor refute a positive integer 3x+1 supplier at another
prime. A relation between its higher differences and original integer
closure remains absent.

Closure supplies a signed valuation deficit where the original plan
wanted cancellation. The tested enlargements produce either an explicit
counterexample to their local premise or an actual map whose period
conclusion no longer excludes the input. None supplies the ordinary
integer implication D|S to coefficient-integral interpolation. This
is a broken link with no concrete supported next construction in this
frame, not a proof that every possible repair is impossible.
