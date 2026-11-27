---
name: research/models_computation/source_arithmetic_tools/mahler/quadratic_lifts
title: "Complete quadratic lifts and partial recurrence images"
desc: "Exact Thue leakage, genuine nonlinear local lifts and a priced partial-image comparison isolate the remaining uniform height problem."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Complete quadratic lifts and partial recurrence images

***

A positive quadratic pencil can supply a useful original value without
choosing a linear source-contact direction. Its unresolved requirement
is sufficient contact after the complete coefficient height and content.
The exact recurrence products, direct quadratic lifts and partial
recurrence images below test distinct parts of that requirement.

## Complete source pencil

Use the source of
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|L11178]],
C(k)=binom(k,2), and define

```text
w_k=q^(-C(k))*r^(-E_k), B_k(X)=27X+35+cH_k,
T_k(X)=w_k B_k(X)/2^(38k+11),
Q_a(P;X)=sum_(i,j) v_i v_j T_(a+i+j)(X), P=sum_i v_i X^i.
```

If both real coefficient matrices of this pencil are positive definite,
every nonzero rational P gives A_P,B_P>0 and hence a useful affine
value A_P M+B_P for every M>0. This implication is elementary; the
uniform positive-matrix criterion remains an explicit premise here.
It is the positivity interface used by L10746, not an independently
reproved external theorem on this page. The finite evidence checks
all reported pair signs directly, and certifies the real norm matrices
used in the volume comparison by exact positive principal minors.
Thus none of the new finite price conclusions depends on importing
an unavailable proof of the uniform criterion.

Each pair is cleared by its least common denominator D and divided
by its complete individual gcd g. Its measured height is
bit_length(|a|+|b|), except in the partial linear-image table, whose
max-coordinate convention is explicitly stated. Under xi=M all
binary valuations evaluate the same fixed original, never changing
finite lifts. Positive parameter approximation incurs its own height;
no local limit pays that cost automatically.

## Recurrence factors and the surviving Thue term

The complete normalized tail has x0=3^(-27), x1=32*3^(-30) and

```text
T_k(xi)=-3^(-7) sum_(t>=0) q^C(t) r^(E_(k+t)-E_k)
 [c0*z0^t*(x0*q^t)^k+c1*z1^t*(x1*q^t)^k].
```

The leading term cancels only if P has both roots x0,x1: the
alternative ratio is not a binary square. The actual first factor is
P_1=32-59*3^27 X+3^57 X^2. Its q-shift products P_m are treated by
[[theory/models_computation/L11194_thue_recurrence_product_leakage/_index|the exact leakage and full-price theorem]].
For actual Thue at start a=1, their normalized contact is 59 for m=1
and 40m+18 for every m>=2. The t=1 modulation survives; already
m=2 has contact 98 although the two constant-tape factors would
cancel it. Repeated factors do not shift the full Thue tail to t=m.

At L=4m+1 the least original denominator is
2^[10C(L)+38L+11+E_L]*3^21. The primitive content g is prime to
6 but has no proved upper bound at other primes. The coefficient
lower bound in L11194 gives a logarithmic paid-ratio upper bound
-80(log_2(3)-1)m^2+O(m)+log_2(g). The last term is essential;
there is no universal unaffordability theorem without controlling it.

The exact finite grid consists of m=0,1,2,3,4,6,8,12 and
starts a=1,2,4,8,12,20,32, on actual Thue and the least common-twist
source M=1895: 112 forms in total. At actual Thue a=1 the complete
margins K-bit_length(|a|+|b|) are respectively
8,11,-101,-304,-602,-1477,-2727,-6351. The first factor gains
three bits; the tested further products lose. Some other grid entries
have odd content 7 or 11, divided in full. No control gives a false
paid exclusion. The table is finite evidence, while the all-m leakage
has the written proof.

## The single quadratic equation really does lift

At N=6,a=12, modular congruence diagonalization of the actual
quadratic source matrix has diagonal valuations
0,88,169,188,207,228. The fixed-1895 least-twist matrix has
0,1,1,1,3,3. After balancing the diagonal powers of two, the seeds
are respectively (0,0,0,1,1,1) and (0,0,1,1,1,3), with a selected
partial derivative of valuation h=1 and h=2. Their values are divisible
by 2^(2h+1). The exact modular change of variables, its odd determinant,
and the remaining precision are checked for the actual forms.

If a one-variable slice F has v2(F)>=k>2h and v2(F')=h, changing
the selected coordinate by 2^(k-h) toggles its kth bit when needed.
The quadratic error has valuation at least 2(k-h)>k, and the derivative
valuation stays h. Repeating proves a genuine local lift of the single
quadratic equation. It does not impose the stronger radical equation
Tv=0. Both the actual source and the positive-integer control admit it.

Retained centered lifts and improvements inside their isotropic
residue lines have the following complete primitive prices.

| Normalized precision | Actual direct margin | Actual line margin | Control direct margin | Control line margin |
| --- | --- | --- | --- | --- |
| 64 | -803 | -676 | -643 | -243 |
| 128 | -869 | -734 | -719 | -617 |
| 256 | -997 | -815 | -849 | -708 |
| 512 | -1252 | -982 | -1097 | -881 |
| 1024 | -1757 | -1321 | -1615 | -1214 |

For the line repair, divide the common power of two out of a lift,
normalize one odd coordinate to one modulo its adjusted modulus,
and use Z*w+2^K Z^N. Every vector of that lattice remains isotropic
modulo 2^K. The retained vectors were found by weighted reduction;
the checker evaluates them directly without reduction. Neither chart
pays in this grid. An additional exact box search checks all 1908
canonical primitive vectors for (N,bound)=(4,2),(6,1), each at true
a=1, true a=12 and control a=12. Their best full prices are retained,
with no claim of an unbounded search.

Local isotropy alone is therefore insufficient: the fixed positive
integer has it and cannot satisfy a contradictory paid integer
inequality. The missing theorem is a source-specific nonlinear
selection bound for complete height, or a measured adequate content
refund. Other nonlinear charts are not ruled out.

## Why a different linear isotropic lattice does not repair the same estimate

For a nonsingular symmetric dyadic matrix T, put e=v2(det T).
The [[theory/models_computation/L11195_quadratic_congruence_lattice_price/_index|quadratic-congruence index bound]]
gives, for every full-rank L on which Q is divisible by 2^K,
log_2[Z^N:L]>=[N(K-1)-e]/2. For the positive real norm G=A+B,
the common-denominator Minkowski score, even after dropping its
positive dimension constant, is at most

```text
1+[e-log_2(det G)]/N-Dlog_2(3),
D=max(0,-min v3 of all rational pencil coefficients).
```

For N=4,8,12,16,24,32 at each of actual a=1, actual a=12 and
control a=12, exact determinants and local pivots give
2^(N+e)<det(G)*3^(ND). Thus this score is negative in all eighteen
cases, for every K and every full-rank quadratic-congruence lattice.
It includes the radical lattice and larger isotropic lattices.

This is a limit of that sufficient volume estimate. It is not a lower
bound for the actual first minimum, a nonlinear root set, an individually
refunded pair, or untested dimensions. It decides against changing only
the linear sublattice while retaining the same certificate.

## Partial recurrence rows preserve useful width

At (n,d,J)=(12,20,28), split h_k=h_(0,k)+h_(1,k). Let Gamma_s
be Gamma with s further rows

```text
sum_j q^(tj) h_(0,J+t+j) lambda_j=0, 0<=t<s.
```

The existing full rows then cancel the second component too. For
the actual source the row-dependent polynomial
sum_j r^E_(J+t+j)lambda_j X^j has roots q^t z0 and q^t z1.
For the common-twist control each of its own multipliers is retained.
Both sources use the original W metric and the entire pair
(27U,35U+cV), with all denominator clearing and individual content.

The retained integral vectors have the following complete margins.
Here K=nu+11+v2(D)-v2(g) and H=bit_length(max(|a|,|b|)).
The two entries are selected independent full image pairs; their
preimages are independent modulo the joint-zero kernel of that map.

| s | Kernel rank | Actual K-H | Control K-H |
| --- | --- | --- | --- |
| 0 | 9 | 736,740 | first (1,-1895); second 0 |
| 1 | 8 | 503,503 | -237,-242 |
| 2 | 7 | 221,225 | -689,-690 |
| 3 | 6 | -122,-125 | -1259,-1261 |
| 4 | 5 | -576,-574 | -2029,-2029 |
| 5 | 4 | -1212,-1215 | -3147,-3147 |
| 6 | 3 | -2219,-2221 | -4964,-4960 |
| 7 | 2 | -4146,-4147 | -8516,-8519 |
| 8 | 1 | -9751 | -19026 |

The full image rank is two through s=7 and one at s=8. For s>0,
these are witnesses in a submodule of Gamma, not a claimed basis of
Gamma's whole quotient image. The actual witnesses escape the
ternary container. For the control, eight retained s=0 directions
are zero forms and all s>=1 retained rows escape but fail their
full prices. The control's nonzero original values satisfy their
integer lower bound directly.

The 90 full vectors are retained and checked against every combined
and added row. Two partial recurrence rows leave affordable independent
images in this instance. At s>=3 the displayed generated witnesses
lose their budget; this is not a lower bound on all vectors of Gamma_s.
The next live question is a uniform weighted nonzero quotient-image
or ternary-escape bound using the actual unit numerator. Mere rank,
local solvability and separate factorization do not supply it.

The [[research/models_computation/source_arithmetic_tools/mahler/evidence/_index|portable evidence]]
reconstructs all complete pairs without the lattice discovery search.
All results are author-recorded. The seven native transfers, full reset
endpoint, arbitrary H1 tapes and growing original prices remain open.
