---
name: research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/radical_rank
desc: |
  Exact radical and symmetry ranks, tensor rigidity, dependent mixed units and the limits of bounded saturation tests.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/radical_rank

***

For a positive integer neighbor pair $B-A=1$, put
$u_j=B^{1/m}-\zeta_m^j A^{1/m}$. Its factors are algebraic integers and
$\prod_j u_j=1$; the product of the other factors is an integral inverse.
Thus the factors are units. Offset $q>1$ gives integral factors supported above
the primes of $q$. For a rational unit pair of reduced common denominator $d$,
they are units away from $d$. If a prime $p\mid d$ does not divide $m$, they
cannot all be integral above $p$: otherwise
$A^{1/m}(1-\zeta_m)=u_1-u_0$ would be integral, whereas it has negative
valuation. The restriction on $p$ matters: for $m=2$, $A=5/4,B=9/4$
give units $(3\pm\sqrt5)/2$ despite nonintegrality of the rational pair.

Siegel's three-factor linear relation follows by eliminating the two radicals.
For prime $m$, its cyclotomic coefficients are units: each
$(1-\zeta_m^a)/(1-\zeta_m)$ is integral, and the inverse follows using
the inverse of $a$ modulo $m$. For $m=3$ the coefficients are roots of
unity; for composite $m$ extra support above divisors of $m$ may be needed.
Scaling both entries by $q$ multiplies all factors by $q^{1/m}$ and leaves
every normalized ratio solution unchanged. In particular the rational
offset-one and cleared offset-$47$ configurations yield identical ratio
solutions. The integral unit construction also applies to the negative-offset
and multiplier-$5$ controls. A consumer must supply the missing orientation
and source information.

## Exact ranks rather than sampled embeddings

[[theory/g0_cycles/unit_support/L7853_cubic_character_rank/_index|L7853 proves the cubic rank calculation]].
Its proof extends as follows. For prime $m$, or for $m=9$, the field
$L_m=\mathbb Q(\zeta_m,p^{1/m}:p\in S)$ has all independent prime-radical
rotations. A proper rotation subgroup would put a nontrivial positive radical
monomial in $\mathbb Q(\zeta_m)$. For prime $m$ its degree is $m$, which
cannot divide $m-1$. For $m=9$, a valuation prime to $3$ forces degree
nine, which cannot divide six; if all valuations are multiples of $3$, the
monomial generates a non-Galois pure cubic field. No such field is a subfield
of the abelian cyclotomic extension. This proves the needed rotation property.

With $s=(A/B)^{1/m}\in(0,1)$, the nonzero Fourier coefficients of
$\log|1-s\zeta_m^t|$ are

\[
 -\frac m2\left(
 \sum_{h\ge1,\ h\equiv b\ (m)}\frac{s^h}{h}
 +\sum_{h\ge1,\ h\equiv-b\ (m)}\frac{s^h}{h}\right)<0.
\]

For primitive valuation directions, each factor family spans $m-1$
nonconstant characters. For prime $m$, pairwise distinct projective directions
make these spans disjoint. For $m=9$, nonzero pairwise distinct directions
modulo $3$ suffice: a common nonzero multiple modulo nine either survives
modulo three, or is three times a common nonzero multiple modulo three.
Thus $k$ integer unit pairs satisfying this hypothesis have factor rank
$k(m-1)$; their product relations give the upper bound. The ratio-coordinate
rank is at least this large even when the offset is not one.

The exact modular tests verify these hypotheses at $m=3,5$ for every retained
fixture, and hence at $m=9$ for the integer unit fixtures. Numerical singular
values are not used as a warrant. After six-symmetry closure, pair rank is
twice coordinate rank. The cubic construction therefore supplies at most
$6k+2$ displayed solutions at pair rank $4k$, compared with $2^{32k+8}$.
In the general disjoint-character case it supplies at most
$km(m-1)(m-2)$ at pair rank at least $2k(m-1)$. The elementary inequality

\[
 km(m-1)(m-2)<2^{16k(m-1)+8}
\]

holds for $k\ge1,m\ge3$, for example using
$\log_2k\le k-1$ and $\log_2m\le m-1$. This rules out that displayed
count comparison under its stated hypothesis, not every support operation.
For distinct consecutive integer pairs the rational ratios are not proper
powers and cannot have proportional rational valuation vectors: a common
primitive valuation vector would express both as integral powers of one
rational number, whereas coprime positive equal powers cannot differ by one.
Their projective reductions are therefore distinct at all but finitely many
primes. Exceptional small-prime dependencies remain possible.

## Products of independent full edge-unit groups

Let $F_i=\mathbb Q(\zeta_3,(B_i/A_i)^{1/3})$. Joint linear independence
of the valuation vectors modulo three is stronger than the preceding pairwise
condition. The prime-radical rotation argument gives compositum degree $3^k$
over $\mathbb Q(\zeta_3)$, hence identifies it with the tensor product.
[[theory/g0_cycles/unit_support/L7852_independent_field_tensor_rigidity/_index|L7852 then confines every product-group solution]]
of $x+y=1$ to a single $F_i$, even when each multiplicative factor is
allowed to range over that field's full unit group. It does not cover the
division closure or the entire compositum's unit group.

For an integer neighbor pair, the full unit rank of $F_i$ is two. Its six
embeddings form three conjugate pairs, so unit logarithms lie in the plane
with coordinate sum zero. This group is discrete: bounded values at all
embeddings bound the coefficients of the monic minimal polynomial, leaving
only finitely many algebraic integers. The logarithm kernel is finite by the
same argument. A discrete subgroup of a real plane is finitely generated of
rank at most two; the two displayed independent ratio units give the opposite
bound. No fundamental-unit computation is claimed.

Conditional on the proposed counting consumer, a single full edge-unit group
has at most $2^{40}$ solutions. The tensor lemma gives at most $k2^{40}$
for their product group, whose complete solution family has pair rank $4k$.
For $k\ge2$, $k2^{40}<2^{32k+8}$. Thus per-edge saturation followed by
multiplicative products cannot repair that counting implementation under joint
independence. This conditional comparison does not import the unreconstructed
consumer into any proved claim.

Exact joint cubic ranks for the fixtures R47,Q47,T1,M5,M17,F13,F17,F1 are
$4,4,1,2,7,3,3,2$, equal to their numbers of edges. The full-unit assertion
applies to the integer unit fixtures; rational rank alone does not make the
R47/Q47 ratios units. Searching two-edge boxes with four ratio exponents in
$[-2,2]$ and six torsion factors checks $3750$ elements for each of
M5,F13,F17,R47. Each box has fourteen solutions, none mixed.

## Dependent mixed units and a finite saturation test

Take pair parameters $1,2,3,8$. The equalities $\Phi(1,2)=3$ and
$\Phi(2,3)=8$ give dependent triples. All four cubic fields lie in
$K=\mathbb Q(\zeta_3,2^{1/3},3^{1/3})$, of degree eighteen, and their
directions are the four lines of $\mathbb F_3^2$. The coordinate rank is
eight, by the disjoint-character proof. The polynomial identity of
[[theory/g0_cycles/unit_support/L7850_integral_completion/_index|L7850 constructs mixed solutions explicitly]].
The independence hypothesis of the tensor lemma fails here.

In the exact basis $\theta_1^i\theta_2^j\zeta^h$ with
$0\le i,j<3$, $0\le h<2$, the ratio-generator box with eight exponents
in $[-1,1]$ and six torsion factors has $39366$ distinct elements.
Exactly sixty-two ordered solutions have both coordinates in it. They are
closed under all six symmetries: twenty-six are single-field or cyclotomic,
and thirty-six are mixed, eighteen from each completed triple. The exact
exponent labels are retained. Their nonzero logarithmic components on several
disjoint character lines prove that the mixed entries do not secretly belong
to a single edge field.

The pair rank is sixteen and the proposed threshold $2^{136}$. Thus this
example refutes dependent-field rigidity but supplies no count contradiction.
It is not an ordinary multiplier-$3$ orbit and uses only the universal support.

Replacing each edge's two ratios by two of its three unit factors enlarges
its lattice by index three modulo torsion: with $u_0u_1u_2=1$,

\[
 e_0=u_0/u_1,\qquad e_1=u_1/u_2=u_0u_1^2.
\]

The exponent matrix has determinant three. Across the four character spaces
the index is $3^4$, and all these factors belong to $K$. To make the finite
test nested, take the union of the original ratio box with the factor box
having exponents in $[-1,1]$. Their intersection has $486$ elements, so
the union has $78246$. It has the same sixty-two solutions, all in the
original ratio lattice. This is not a full saturation or exceptional-unit
classification. The full unit rank of $K$ is eight: its nine conjugate pairs
give the upper bound eight by logarithmic discreteness, and the displayed
directions give the lower bound. The displayed group therefore has finite
index, but that fact alone adds no quantitative supplier.

The rational word $(1,1,4)$ is a second dependent test. Its offset-$37$
clearing has rows $3\cdot19+37=2\cdot47$,
$3\cdot47+37=2\cdot89$, $3\cdot89+37=16\cdot19$.
The three ratios multiply to $(4/3)^3$, giving cubic rank two. The six-ratio
exponent box $[-1,1]$, with torsion, has $4374$ elements and twenty solutions,
none mixed. This finite negative test is not a rigidity theorem.

The alternative Hesse product on those three radicals equals
$\rho_1+\rho_2+\rho_3-4$ in the real phase. Its exact value is
$11948/238431=(2^2\cdot29\cdot103)/(3\cdot19\cdot47\cdot89)$,
which leaks primes $29,103$. The nonreal phases have conjugate product
$2763096442288/56849341761$, with numerator
$2^4\cdot7^2\cdot13\cdot37^2\cdot198031$ and denominator
$3^2\cdot19^2\cdot47^2\cdot89^2$. That repair also leaks primes.
It does not exclude more favorable dependent configurations of an ordinary
source.
