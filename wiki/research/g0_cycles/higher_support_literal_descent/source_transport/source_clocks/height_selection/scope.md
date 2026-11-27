---
name: research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/scope
desc: "Exact certificate-class distinctions, conditional domain limits, factor overlap, and the failed rounding shortcut."
created: 2026-10-28T21:01:12Z
updated: 2026-10-28T21:01:12Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/scope

***

## Polynomial reach does not classify literal constructors

[[theory/g0_cycles/L10594_polynomial_source_reach/_index|L10594]] proves
R[x]=Z[1/(6q)] and degree-at-most-d reach q^(-d)R, where R=Z[1/6].
The q5-to-q25 quadratic example in its proof cannot be affine, even using
every source phase. A fixed original exponent clock has additional count
and positive-word restrictions. Ternary coefficients or fixed signs restrict
reach further. Radical conductor containment is necessary for the stated
polynomial class, not a selector or an equality with all those subclasses.

For 5x+1 the appropriate base ring is Z[1/10]. The ordinary source
(13,33,83) has rational band (61,77,97)/3, word(2,2,3). Its first phase
is a constant in Z[1/6], although its conductor does not divide one.
Thus that multiplier-three coefficient ring cannot serve as a control's
ordinary-integrality test.

Only negative p-adic valuations have to be common across source phases.
Word(1,1,3) has 7-adic valuations(0,0,2). Replacing this by equality of
all valuations would be a false premise even though the ring conclusion
survives with its correct proof.

## A rule's definition domain is not its guarantee domain

The predicate D|C(e) is defined from any rational word; x=floor(x) is
defined on any rational phase. A source-conditioned construction may use
those tests and have its descent guarantee only for ordinary sources.
Its computability on rational inputs does not extend that guarantee there.
For example, the word rule sending the 5x+1 class115 to133 and fixing
every other class is everywhere defined but has strict descent only on its
stated source. This is a logical counterexample to domain extension, not
a proposed unit-source supplier.

A finite search over lower primitive periods plus smaller maxima in the
same(K,A) slice omits equal-period targets with different total exponent.
Finite caps on a target total exponent remain finite caps. Rational or
native terminal classes in such a search therefore refute only a total
supplier on that tested domain and target scope; they do not supply a
nontrivial ordinary positive unit source or refute its intended supplier.

## Termwise transport and overlapping factors

The direct finite termwise comparison enumerates every primitive cyclic
class with3<=K<=9 and 3^K<2^A<4^K. It normalizes the entire multiset
of staircase terms modulo D by all possible unit scalars sending one term
to one. No nonrotation classes share a normalized multiset. This is a
finite classification of scalar termwise matches, not of additive circuits.
An empty small exponent box alone does not prove even that finite
classification: differences between two matched terms can lie in a doubled
box. No unbounded determinant-intersection or all-transport theorem follows
from a finite lattice census, including a census through K=120.

For d equal-count blocks(k,a) of carries c_j, let delta=2^a-3^k and
E=(2^(da)-3^(dk))/delta. Direct composition gives

    C=sum_j 3^(k(d-1-j))2^(ja)c_j.

Modulo delta this is a unit times sum c_j; modulo E it is a unit times
sum zeta^j c_j, zeta=2^a*3^(-k). But

    gcd(delta,E)=gcd(delta,d),

because E is congruent to d*3^(k(d-1)) modulo delta. After E cancellation,
the remaining condition is delta | C/E. Testing delta|C and E|C
separately loses overlapping prime powers. The existing example
(k,a,d)=(3,5,5) has delta5,E3841105 and full determinant19205525.
For balanced halves, c_0-c_1=Et and ordinary full-source admission give
delta | c_1+3^k t. A half-exclusion using0<|t|<delta remains
conditional on that bound; no universal logarithmic lower bound is
imported here. These identities do not force a proper admitted subslice.

## Rounding and its tested repairs

For nearest-integer rounding with dyadic scale, the correct phase-dependent
tolerance is

    |lambda_i-2^h_i*y_i/x_i| <= 2^h_i/(2x_i),

with the appropriate half-open endpoint. On the ordinary multiplier-five
control, x=83,h=2,y=27,lambda=109/83 has output error1/4 but
scale error1/83>1/166. Omitting2^h is false. A relative bound on
clock scales supplies no lower error bound for every nonrotation pair.
Writing intervals around a target also does not prove that a source-first
algorithm must have been supplied that target.

Independent nearest-odd rounding of the 5x+1 band(61,77,97)/3 gives
(21,25,33), all rounded valuations one. Closing those valuations gives
the negative fixed point-1/3. Positivity fails, even though every rounded
seed is an ordinary odd integer. Floor/ceiling variants and finite repeated
reclosure retain their sign, repetition and cap failures in the exact code.

A correlated graph instead puts nearby odd integers at each band phase
and keeps only actual edges, including the seam. The tested neighborhoods
use nearest-odd rounding of Q*2^t*y_i with |t|<=d, plus offsets2j,
|j|<=W; scopes(W,d)=(0,0),(1,0),(4,0),(1,1),(4,1),(4,2).
All vertices satisfy the stronger original maximum guard. Dyadic scaling
repairs the multiplier-five example to(17,43,27). These neighborhoods
still give no target on the five nonleast offset59 and fourteen nonleast
offset233 inputs. That failure motivated the full-D height join; it does
not prohibit wider or different correlated rounding.

The positive synchronous transport and common scalar rounding failures
remain in the parent source-clock pages. They exclude their stated closed
classes, not arbitrary signed heights or ordinary-specific source rules.
