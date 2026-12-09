---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/literal_cones/pole_five
desc: "Pole five escapes the full binary literal cone, so any fully admitted literal mixture forces strict primitive-rank descent."
tags: []
sources: []
created: 2026-10-28T23:49:45Z
updated: 2026-12-09T06:46:49Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/literal_cones/pole_five

***

Target: L526 through the primitive-rank consumer. These are author arguments
and exact first tests, not independent verification. No ordinary cycle is
excluded by the finite certificates. The unrestricted ordinary strict-rank
supplier is equivalent to L526; the binary restriction here has unknown strict
strength and no independently confirmed K classification.

## Whole conditional argument

Assume a nontrivial ordinary cycle exists, and choose one with globally least
primitive rank R=(A-K, number of primitive exponents above one). Its odd
word e has K positive letters, total A, D=2^A-3^K>0 and A<2K. Every
phase is an actual positive odd integer. If the least source is binary, put
b=A-K and O=2K-A, its numbers of twos and ones. Both are positive.

With B_i the prefix exponents, W_i=2^B_i, C_i=W_i*x_i, and the twisted
shift Y satisfying Y^K=2^A, the whole source gives

    (Y-3)C=W.

Define E=2^b-1 and

    H=sum_(j=0)^(K-1) 2^(-j-1)Y^j W,
    (Y-2)H=EW,
    Z=2(5-Y)H=6H-2EW,
    Q=4EC-6H.                                      (F1)

The source supplies positive integer Z,Q, with (Y-3)Q=Z. The proof
below supplies a phase j for which (YZ)_j>4Z_j.

[GAP 16: ordinary literal cone] Express Z as a nonnegative rational sum
of literal prefix vectors T(f) with length K, total A, positive exponents
and the entire condition D|rho(f). No rank restriction is imposed on the
individual generators in this premise. At least one term must have f_j>=3,
so that term has strictly fewer than b presented exits and strictly smaller
primitive rank. It is an actual nontrivial ordinary cycle, contradicting
leastness. This closes the consumer, conditional on the stated cone supply.

[GAP 15: nonbinary coverage] If the least source is nonbinary, an ordinary
operation must still produce a smaller original rank, or convert it to the
binary case without increasing that rank. No such uniform operation is held.
The nonbinary native rank trap in [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/literal_mixtures|the full-admission mixture problem and nonbinary guard]] prevents extending
the same-count supplier uniformly in positive forcing.

Together these two suppliers imply L526. The source-to-cone implication in
GAP 16 is not proved. The acting tools are exact cone separation and a complete
residue-path join, now without a prescribed rank filter. This changes the
consumer; it does not establish that the entire supplier is easier than P8,
or that this restricted statement is strictly weaker than L526.

## Positive integral source-paid data

For a positive odd forcing c, replace the source equation by (Y-3)C=cW
and set Q=4EC-6cH. The identity (Y-3)Q=cZ follows from

    (Y-3)H=EW-H.

Every coordinate of 2H is integral: in the finite sum, each numerator
Y^j W at phase i is a power 2^B_(i+j), and B_(i+j)>=i+j. Thus Z,Q
are integral when the actual source C is integral.

Set r_i=2H_i/(EW_i)-1. The binary rows give

    e_i=1: r_next=r_i+1;
    e_i=2: r_next=r_i/2.                            (F2)

The unique cyclic solution has r_i>0: the composed affine map has
coefficient 2^(-b)<1 and a positive translation because O>0. Therefore

    Z_i=EW_i(1+3r_i)>0.

Since D>0, the inverse of Y-3 is the positive operator

    (Y-3)^(-1)=D^(-1) sum_(j=0)^(K-1) 3^(K-1-j)Y^j.

Consequently Q=c(Y-3)^(-1)Z>0. These statements keep the complete source
and its actual forcing; they do not extract a literal component.

## Uniform escape from the binary cone

Multiplying the r ratios around the cycle gives the exact product

    product_(i:e_i=1) (1+1/r_i)=2^b.               (F3)

The integer inequality 3^7>2^11 and D>0 give 7A>11K, hence 3b>4O.
If every old-one phase had r_i>=2/3, then (F3) would give

    2^(3b) <= (125/8)^O < 16^O = 2^(4O),

a contradiction. Thus an old-one phase j has r_j<2/3. At precisely that
phase,

    (YZ)_j/Z_j=2*(4+3r_j)/(1+3r_j)>4.            (F4)

Every binary literal prefix vector satisfies (YT)_i<=4T_i at every
phase, including the twisted seam. A nonnegative sum does too. Therefore
any literal decomposition of Z contains a term with (YT)_j>4T_j,
which means f_j>=3. The explicit separator is 4T_j-(YT)_j.

For completeness, these inequalities characterize the full binary literal
cone. Normalize z_0=1 in the cone 2z_i<=(Yz)_i<=4z_i. It is a compact
rational polytope. A vertex has at least K-1 independent active edge bounds;
no edge can have both bounds active. Along those edges the ratios are 2 or4.
The remaining ratio, if any, is a power of two because the total twist is
2^A; its bound places its integer exponent in {1,2}. Thus every vertex
is a binary literal vector. The cone is exactly their rational cone. This
is a geometric fact, with no admission claim at any modulus.

If f has K letters and total A, then A-K=sum(f_i-1)=b. A letter at least
three makes its number of exits at most b-1. A proper power reduces its
primitive first coordinate from b to b/q; otherwise the second coordinate
falls. Hence the component forced by (F4) has strict original primitive
rank. A<2K prevents the target from presenting the ordinary base cycle.

For a general real pole lambda>=4 the same calculation gives

    (YV_lambda)_j>4V_lambda,j at an old one
        exactly when lambda<2+2/r_j.

The source-dependent threshold is max_(old ones)(2+2/r_i). Pole five is
uniformly below it by (F3). Increasing the pole is not automatically safe
for this rank-forcing certificate.

## Complete finite first tests and adaptive repair

For native forcing c, the admission modulus is G=D/gcd(D,c). The retained
thirty binary sources have c=D/gcd(D,rho(e))>1 and G=gcd(D,rho(e)).
There is an exact positive mixture for Z on every one of these thirty
sources. Each component separately pays G; all its phases are positive odd
integers at c; the same coefficients reproduce Q. At least one component
is nonbinary and lowers the original primitive rank. These are the same
thirty source words specified by the pole-eight corpus inputs, not an
ordinary-source sample or a universal theorem.

The twenty-four small cases use complete admitted same-count word sets.
Four of the six larger cases have certificates in the four-power prefix
box. Two cases need a wider construction. For h_i=floor(log2(Z_i/Z_0)),
fix B_0=0, B_K=A and strictly increasing integer prefixes. The initial
box uses h_i-1 through h_i+2. The outer box uses h_i-2 through h_i+3.
An allowance s permits at most s internal coordinates outside the initial
box in each individual target. The natural prefix bounds i<=B_i<=A-K+i
and the full G condition are always imposed. Binary targets are included.

| K,A,G | allowance | admitted words | binary words | exact outcome |
| --- | ---: | ---: | ---: | --- |
| 18,30,91595 | 0 | 69 | 16 | separated |
| 18,30,91595 | 1 | 138 | 20 | separated |
| 18,30,91595 | 2 | 176 | 20 | positive mixture |
| 21,34,200063 | 0 | 117 | 4 | separated |
| 21,34,200063 | 1 | 278 | 5 | positive mixture |

The three negative statements exhaust their finite families and retain
rational separating functionals. The positive statements retain exact
coefficients and complete integer target cycles. Thus even allowing one
prefix to leave the four-power box is insufficient on the first source.
Two coordinate enlargements repair that test. There is no universal
allowance theorem, and none is assumed in GAP 16.

The whole residue join splits the prefix positions into two halves and
matches sum_i 3^(K-1-i)2^B_i modulo G, retaining the seam, the boundary
prefix order and the total allowance. It is an exact construction tool.
The ordinary source supplies one zero-residue path, but no argument yet
transports that zero to the required cone or to one nonbinary path.

## Why integral cofactors and positive smoothing do not supply the cone

A precise relaxation fails even when the shadow comes from a literal binary
word. Take e=(1,2,2)^4, K=12,A=20,D=517135,E=255, at forcing c=1.
Its rational source states are rotations of (23/5,37/5,29/5); it is not an
ordinary source and its presentation is not primitive. Nevertheless both
Z and Q in (F1) are positive integers: multiplication by E clears the source's
odd denominator. None of the complete 75582 positive same-count words has
D|rho. Hence a paid positive cofactor plus literal binary source shape
cannot replace the actual ordinary source and its primitive qualification.
This does not refute GAP 16, which keeps both hypotheses.

More generally, writing q=D/gcd(D,rho(e)), the odd-denominator obstruction
of Q=4EC-6H at c=1 vanishes exactly when q|E. The filter can therefore
lose the source's missing integrality. Its whole ordinary source equation
must remain available before filtering; integrality of the output is not
a substitute for it.

The expansion in old source rotations is

    V_lambda=(lambda/2-2^b)W
        +sum_(j=1)^(K-1) (lambda-2)/2^(j+1) Y^jW.  (F5)

For lambda>=2^(b+1) all coefficients are nonnegative. Such a vector is
inside the binary cone and cannot satisfy (F4). Positive smoothing can
repair coefficient signs only by losing this certified escape: every
nonnegative old-rotation mixture obeys every binary facet.

As an exact first test, at K=17,A=27 the coefficient vector of V_5 is
outside the nonnegative orthant through three applications of
S=E(Y-2)^(-1). Four applications make every coefficient positive; the
least is 6309394008153/2097152. This creates an old-rotation mixture, not
a forced nonbinary component. A flow supported only on the old binary
edges has the same limitation, even if all its closing residues are paid.

## Remaining obligation and post-mortem

The rank conclusion in the binary consumer no longer needs to be imposed
on every generator: the uniform pole-five escape proves it for a component
of any admitted mixture. The ordinary literal-cone supplier is still open.
The finite repairs establish no source-to-cone theorem and no case of L526.

The attempted arithmetic proof using only a paid cofactor fails at the
literal repeated rational control. The attempted positivity repair by
increasing the pole or smoothing into old rotations destroys the exact
facet violation that forces strictness. A fixed rounding allowance fails
at the displayed complete sources. These failures do not forbid a whole
ordinary-source construction with variable, coupled prefix changes.

The construction keeps every row of the actual source and uses coupled
integer return corrections while selecting literal prefixes. The complete
residue join supplies exact finite tests and separating functionals; pure
cyclic source span fails in the companion argument.
What is missing is a source-forced crossing of the full-residue cone,
not another finite census or an inference from an integral average.
Nonbinary ordinary coverage remains a separate obligation; the existing
native nonbinary empty strict cone rules out its forcing-uniform version.
No implication to another recognized external open problem is known.

The 3x-1 controls have negative forcing and determinant; the 5x+1 cycles
change the multiplier and have exponents above two. The binary count
inequality and positive inverse used here therefore do not exclude them.
All four native controls are replayed as actual positive integer cycles;
the positive base cycle and the three negative3x+1 cycles are also checked
with their actual signs, outside the nontrivial positive-source hypotheses.

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/literal_cones/evidence/_index|portable author replay]] checks the thirty
native mixtures, complete finite separators, rational-source mask, smoothing
guard and native controls using exact integer and rational arithmetic.
The general binary-cone escape is proved above; finite tests do not prove
the ordinary supplier. L10815 records the conditional consumer.

[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/literal_cones/source_modules|Complete source-module failures and signed return corrections]]
continue the arithmetic construction, retaining the unproved ordinary
source-conditioned selection step.
