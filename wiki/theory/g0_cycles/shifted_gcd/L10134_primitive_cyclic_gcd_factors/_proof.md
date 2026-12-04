---
name: theory/g0_cycles/shifted_gcd/L10134_primitive_cyclic_gcd_factors/_proof
desc: "Geometric factorization, primitive realization, and exact removal by a single unit defect."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:48:47Z
---

# theory/g0_cycles/shifted_gcd/L10134_primitive_cyclic_gcd_factors/_proof

## Normalization

For exponents e_i in {1,3}, put V=(x+1)/6. The literal-unit row
x_next=(3x+1)/2^e becomes V_next=(3V+t_e)/2^e, where t_1=0 and
t_3=1. Composing the word gives V_0=N/D and 6N=W+D, where W is
the literal affine numerator. The cyclic identity in
[[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|L2731]]
gives the common reduced denominator d and shifted gcd G=6 when
H=2 and d is prime to three. Every displayed rational phase has odd
reduced numerator, so each prescribed exponent is the exact valuation.

## A first exponential common factor


**Standing: proved; disproves the subexponential-gcd supplier.**

In H=2, M=3, let P=(3,1,1), Q=(1,3,1). Their V-maps are

    P(V)=(27V+9)/32,       Q(V)=(27V+6)/32.

For the cyclic word P^r Q^r, put a=27^r, b=32^r. Direct composition
gives

    D=b^2-a^2,
    N=((b-a)/5)*(9a+6b).

Since gcd(a,b)=1, gcd(a+b,9a+6b)=1. Also 5 divides 9a+6b and
b-a because a=b mod5. Therefore

    gcd(D,N)=b-a,        d=a+b.

The exponent word is primitive: among its cyclic spacings between
successive 3 letters there is exactly one spacing two and one spacing
four; all others are three. A nontrivial word power would repeat these
unique spacings. It follows also from exact valuations that the rational
cycle has this least period, not merely that its spelling is primitive.

At the P/Q boundaries V stays between 6/5 and 9/5. Every internal
phase has V>=23/40, hence x=6V-1>=49/20. These are actual positive
literal-unit cycles with minimum greater than one. They have d=q and
G=6. At r=1 this is the denominator-59 clearing already retained
among the controls. As r tends to infinity,

    log gcd(D,N)/log D -> 1/2.

Thus primitivity alone already fails to imply log gcd=o(log D).
This first family does not refute every fixed exponent saving. The next
construction does.

## Two periodic schedules with a primitive combined word

**Standing: proved; refutes every uniform fixed power saving in D.**

Use two consecutive P/Q triples as one block. Let

    A=27^2=729,       B=32^2=1024.

Select P in the first triple when x=1, otherwise Q, and similarly use
y for the second triple. The four six-letter block maps are exactly

    V -> (A*V+c(x,y))/B,
    c(x,y)=354+81*x+96*y.                         (1)

For distinct coprime odd integers p,q>=3 set m=pq and, cyclically,

    x_j=1 if p divides j, else 0,
    y_j=1 if q divides j, else 0,       0<=j<m.

These p,q are schedule periods, not the rational denominator. The full
physical exponent word has length 6m, E=10m, H=2 and s=2m.
Its closing data are

    D=B^m-A^m,
    N=sum_(j=0)^(m-1) A^(m-1-j)*B^j*c(x_j,y_j).

For a periodic coefficient sequence of period r dividing m, its cyclic
sum has the geometric factor D/(B^r-A^r). Applying this separately to
the constant, x and y parts in (1), define

    D_p=B^p-A^p,       D_q=B^q-A^q,
    L=lcm(D_p,D_q)=D_p*D_q/(B-A),
    F=D/L.

The gcd identity for powers of coprime A,B proves the displayed lcm
formula. Since each of the three sums is divisible by F,

    F divides gcd(D,N),         d=D/gcd(D,N)<=L.    (2)

This argument preserves every prime-power multiplicity. It does not
require F and L to be coprime. In fact the exact residual equality is

    gcd(D,N)=F*gcd(L,N/F).

An independent short expression at phase zero is

    V_0=354/(B-A) + 81*A^(p-1)/D_p + 96*A^(q-1)/D_q.

It equals the complete physical-word numerator in the script.

### Primitivity and ordinary rational realization

The word has one 3 letter in every aligned triple, in its first or
second position, and never in its third. Any word period not divisible
by three would, by repeated translation, place a 3 in all three residue
classes, a contradiction. A physical period is therefore three times
a period of the interlaced binary sequence

    x_0,y_0,x_1,y_1,...,x_(m-1),y_(m-1).

An even period 2t requires both p|t and q|t, so t>=m. An odd period
would exchange the two parities. Its repetitions would give equal
numbers of ones at even and odd positions, whereas these numbers are
q and p, which differ. Thus the least physical period is 6pq.

Every block in (1) contracts with multiplier A/B and fixed point in
[6/5,9/5], because its intercept lies between 354 and 531, and B-A=295.
The cyclic block boundary values are in that interval: a value below
all fixed points increases on every block, and a value above all fixed
points decreases, precluding closure outside the interval. Each internal
triple maps this boundary interval into itself at its endpoint, and its
internal minimum is at least 23/40. Thus x=6V-1>=49/20 throughout.

The usual literal affine numerator W is odd and D is odd and prime to
three. The identity 6N=W+D gives actual literal-unit rational closure.
Every reduced numerator is odd, so its displayed valuation is exact.
There is one common reduced odd denominator; these are not freely
chosen real paths or a collection of locally compatible words.

Here d is prime to three, so L2731 gives rational denominator q_den=d
and G=6. Also d cannot equal one: then an integral V at a block boundary
would lie in [6/5,9/5], which contains no integer. As d is odd and prime
to three, d>=5. Consequently all these cycles satisfy the WIN. Their
purpose is to test the stronger proposed supplier.

Take, for example, consecutive odd p,q tending to infinity. Then

    log L=O(p+q),       log D ~ pq*log B,
    log F/log D -> 1,
    log gcd(D,N)/log D -> 1,
    log d/log D -> 0.

Therefore for every fixed c>0 and constant C>0 there are primitive
literal positive cycles of minimum at least 49/20 with d<C*D^c.
No assertion that d>=D^c, or gcd(D,N)<=D^(1-c), holds uniformly on
the stated cycle domain. The same conclusion holds with a fixed
multiplicative constant. This is an infinite construction, not an
extrapolation from the following finite tests.

| periods p,q | physical period | bits(D) | bits(gcd(D,N)) | bits(d) | log gcd/log D |
| --- | --- | --- | --- | --- | --- |
| 3,5 | 90 | 150 | 80 | 71 | 0.52758 |
| 5,7 | 210 | 350 | 239 | 112 | 0.68182 |
| 11,13 | 858 | 1430 | 1199 | 232 | 0.83794 |
| 31,33 | 6138 | 10230 | 9599 | 632 | 0.93824 |

All table words were checked with exact closure, odd numerators, common
denominator, primitivity, minimum and shifted gcd. Logarithms in the
last column are descriptive only. In these four tests the gcd equals F;
that extra equality is not asserted for all p,q.

### Exact factor removal and its limitation

The failed step was to expect primitivity to remove the algebraic
degeneracies responsible for large gcd. A sum of several smaller-period
sources can have full least period while preserving a large common
geometric factor. This is stronger than the repeated-word control and
than an unbounded valuation at a fixed prime.

The repair must recognize the coefficient decomposition, not only the
least word period. Removing its exact factor leaves the smaller divisor
L and the full residual numerator N/F. This is a useful reduction on
this family; it does not classify arbitrary words or prove their
residual divisor is incomplete.

For a concrete test outside this exact factor class, toggle the first
triple at one position j. The new numerator is

    N'=N +/- 81*A^(m-1-j)*B^j.

The added term is a {2,3}-unit times a sign, while F is prime to six.
Since F|N,

    gcd(F,N')=1,
    gcd(D,N')=gcd(L,N'),
    d'=D/gcd(D,N')>=F.

Indeed F>(B-A)^2*B^(pq-p-q-1)>3, since the smaller schedule period
is at least three and the larger at least five: bound the
numerator B^(pq)-A^(pq) below by B^(pq-1)*(B-A) and the two
denominator factors above by B^(p+q). Thus this perturbation cannot
violate the WIN either. The sign always toggles a legitimate P/Q block,
so positivity, exact rows and closing realization remain available.
The script checks four different toggle positions in each displayed
family. This refutes the potential objection that the structural gcd
is automatically stable under a local perturbation; it also supplies
an exact, unbounded class exclusion without a logarithm estimate.

The open repair is now precise: arbitrary allowed words need a
decomposition or a divisor argument that handles their residual
coefficient sum after every genuine common factor. No such theorem
is supplied here. Two or more perturbations give a sum of units,
not one unit, so the last coprimality argument cannot be iterated
without further work.

## Transport to the focused full-closing map

**Standing: proved for rational controls; full ordinary closure remains
open.**

The construction also applies to the common-coast constants. Let a=3^266, b=2^422,
alpha=a/b, beta=3a/(2b), and keep the positive constant
K=1551848006402113504948370330097145984603738386486617026684794267558205.
The maps are A_0(Z)=alpha*Z+K and B_0(Z)=beta*Z+K.

Their two-letter blocks AB and BA have common numerator/denominator

    a2=3a^2,       b2=2b^2,

and raw intercepts, before multiplication by K,

    S_AB=b*(3a+2b),       S_BA=2b*(a+b),
    S_AB-S_BA=a*b.

Using two of these blocks independently gives the exact counterpart
of (1), with U=a2^2, V=b2^2, constant coefficient
S_BA*(a2+b2), and changes a2*a*b and b2*a*b. The same periodic
schedule proof gives

    (V^(pq)-U^(pq))/lcm(V^p-U^p,V^q-U^q) | gcd(D,S).

The combined binary return word is primitive. Any odd period is
impossible since half its letters are B, and an odd period cannot have
that frequency. After dividing a possible even period by two, the
interlaced-schedule argument above applies. Exact phase valuations
identify its letters and hence its least rational return period.

The exact tests use the actual K, verify every phase, its valuation
422 or 423 and the closing row, at return lengths 60 and 140.
The gcd bit ratios are approximately 0.53330 and 0.68569; the
asymptotic ratio again tends to one. A single AB/BA toggle removes
the displayed raw structural factor. With K included, any remaining
common factor from that structural part is bounded by gcd(F,K);
do not silently call the full gcd coprime when only the raw gcd is.

These controls **do not satisfy the ordinary floor**. From
alpha<4/5 and beta<6/5, an AB or BA block has multiplier below 24/25
and normalized intercept at most 11/5. Thus its closed boundary
values satisfy Z/K<=55, and all intermediate values satisfy Z/K<67.
Since 67K<2^422, every phase is below its ordinary valuation floor.
The script verifies this too. Hence a supplier explicitly restricted
to the high ordinary-phase domain has not been refuted by this
transport. The full original-source obligation in GAP R1 is retained.

## Verification scope

The argument is author-recorded. The adjacent checker replays the stated finite controls with exact integers and rationals. It supplies neither independent review nor an ordinary countercycle for the common-coast map. No sign-independent or multiplier-independent cycle exclusion is asserted.
