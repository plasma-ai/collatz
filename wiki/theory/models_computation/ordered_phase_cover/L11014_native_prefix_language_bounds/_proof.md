---
name: theory/models_computation/ordered_phase_cover/L11014_native_prefix_language_bounds/_proof
desc: "Complete author argument with original-unit integrality and exact limits."
tags: []
sources: []
created: 2026-10-29T08:05:00Z
updated: 2026-10-29T08:05:00Z
---

# theory/models_computation/ordered_phase_cover/L11014_native_prefix_language_bounds/_proof

***

Write alpha=log_2(3), rho=alpha-1, t=A-r and delta=A-r alpha.
For a primitive ordinary source put h=min x_i>=3, M=max x_i,
D=2^A-3^r and x_i=C_i/D. Every native equation uses input one.
In the band M<=3h+1,
[[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|the correlated band theorem]]
supplies coprime (r,A), q_i=iA mod r, b_i=1+[q_i>=r-t], and one
common set J subset {1,...,t-1}, with k_i=1_J(q_i) and
native letters a_i=b_i+k_i-k_(i+1). These hypotheses are not imposed
on arbitrary-height sources.

## Native-prefix separation

For any odd multiplier m and odd offset c, equal first n exponents
with total V give

    m^n(x-x')=2^V(x_n-x'_n).

Distinct odd integer inputs therefore differ by a nonzero multiple of
2^(V+1). If the next exponents differ, their exact difference valuation
is V+min(a,a'). The proof is subtraction of the two next affine equations;
the terms of unequal two-adic valuation cannot cancel.

For distinct phases of a complete positive rational profile, the strict
inequality |C_i-C_j| < D*2^(V+1) contradicts ordinary integrality. Equality
of phases instead contradicts the distinct-phase hypothesis. It cannot be
reported as nonintegrality without that hypothesis. For example (2,2) has D=7 and C=(7,7), an integral repeated terminal
profile; it refutes a nonintegrality test that includes zero differences.

Native controls were reconstructed from their own multiplier and offset:
3x-1 has (5,7) and (17,25,37,55,41,61,91); 5x+1 has (13,33,83) and
(17,43,27); the terminal 3x+1 phase is 1. The exact valuation identity
holds and the exclusion never fires on them. Both complete 306-phase
witnesses still pass every native-prefix pair inequality: their gcds are 1 and 929,
their proper denominators are D and D/929, and no phase was rounded.

## Signatures and visits

Every length-n native factor has total exponent at least floor(nA/r)-1.
Since M-h is even while 3h+1-h=2h+1 is odd, M-h<=2h. Thus when
2^floor(nA/r)>2h, all r cyclic factors are distinct.

The b-signature and eligibility signature change only at the ranks

    -jt mod r, -1<=j<=n;
    1-it mod r, 0<=i<=n.

There are at most 2n+3 arcs. Visits of q,q+t,...,q+nt to [0,t) count
crossings of multiples of r by q-t,q,...,q+nt, so there are at most
ceil((n+1)t/r). Hence

    r <= (2n+3)*2^ceil((n+1)t/r).

Counting independent labels at repeated ranks is an upper bound, not an
exact language when n>=r. This distinction matters for wording: the
r=3,n=3 automaton gives 8 relaxed prefixes while the actual common-J
cyclic language has 6. That cell survives and is settled by the height
tree. Every excluded finite cell uses the bound in a sound direction.

## Height and the nonconvergent tail

The original unit equation gives

    delta=sum_i log_2(1+1/(3x_i)) < sum_i 1/(3 x_i ln 2).

Normalized ranks [t,r) have u>3h/2; ranks [2t-r,t) have u>9h/8;
the other ranks have u>=h. Therefore, with no floating point in the
consumed inequality,

    h < H = (4t+5r)/(27 delta ln 2).

The three rank groups have sizes 2t-r, r-t and r-t. Their bounds follow
by following one b=1 edge from rank q-t to q>=t, and one b=2 edge
from q+r-t>=t to q in [2t-r,t). Consequently the reciprocal-height
sum is at most ((2t-r)+(8/9)(r-t)+(2/3)(r-t))/h.
The positive offset is essential in u_next=(3u+2^-k)/2^b>3u/2^b.
The minus-sign (5,7) control has 7/5<3/2 and fails that positive-offset
lower bound, as it should.

The band spacing h>=r-1 and h>=3 imply delta<1, so A=ceil(r alpha).
If A/r is not a continued-fraction convergent of alpha, the elementary
convergent criterion |alpha-A/r|<1/(2r^2) implies delta>=1/(2r).
(The criterion follows by placing a reduced fraction between consecutive
convergents and using their determinant one.) For r>=2^37 use the
outward rational inequalities alpha>1.5849, t/r<0.585 and ln(2)>0.69.
They give H<0.8r^2. With L=log_2 r, choose
n=ceil((2L+2)/alpha), so 2^floor(nA/r)>2h. Then

    n <= 1.26191 L+2.26191,
    log_2(count) <= log_2(2.52382 L+7.52382)+0.73822 L+2.909.

At L=37 the logarithm's argument is less than 101, and
101^4<2^27, so the right side is below 36.97314<37. Its derivative
is below 0.777 for L>=37, using ln(2)>2/3. Thus it remains smaller
than L. No nonconvergent band source with r>=2^37 exists. To check the
rational constants directly, sum the first 32 terms of
2*sum_(j>=0) 1/((2j+1)b^(2j+1)), with b=2 for ln(3) and b=3
for ln(2). The remaining tail is at most
2*b^(-65)/(65*(1-b^(-2))). Ratios of these rational enclosures give
1.5849<alpha<1.584963 and ln(2)>0.69; also
alpha-1+2^(-37)<0.585. No finite-period exclusion or
irrationality-measure premise is used here.

## Scope of the consumer

The distinct-factor conclusion uses one ordinary integer vector and positive
odd spacing. The height estimate uses the positive offset at the displayed
strict successor inequality; it fails on the native negative-offset control.
The pair identity alone is valid for the controls and both long rational
witnesses, and excludes neither. The remaining upper convergents are not
excluded by this statement.
