---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/prime_character
desc: |
  Weighted precision survives deflation and pays a curved H1 clock's first-image budget; a source-content character gives integer-root escape with its norm still charged.
tags: []
sources: []
created: 2026-10-26T23:56:46Z
updated: 2026-10-27T03:33:22Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/prime_character

***

The target is L527. This construction continues the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/sheared_carry|band and fully priced restart argument]].
It proves weighted precision through deflation, an integer-root test,
and their charged height implications. On a curved H1 clock the
first-image height budget is unconditional; a short nonzero bank
value remains open, including through the proposed character test.
All results here are author-recorded; the finite tests give witnesses,
not minima, an asymptotic supplier or independent verification.

The [primitive-image quotient](primitive_quotient.md) is a separate
escape condition after complete odd division. At rank two it has an
exact two-dimensional norm reduction and does not require the source
character in (1) below to be nonzero. Its source-specific cofinal norm
bound remains open.

## A character after complete source content

Let a be the odd prime 3 or 5 and eta be 1 or -1. In the chart
Y=(a-2)x+eta, retain the original integer Y and the full even-step
source f_x(q)=eta sum_j x^j q^(s_j). Repeated odd ordinals s_j
are retained. Fix n<N, assume the source below degree N is nonzero,
and write

    e=min_(k<N, [f_2]_k!=0) v_a([f_2]_k),   e<n.

Take an integer polynomial A(x,q) with q-degree at most n-e-1,
supported on

    ceil(lambda*l) <= i <= floor(lambda*l+2D),
    0 <= lambda <= log2(a/2).

Require the exact polynomial cancellation equations

    [A f_x]_k=0 in Z[x]   for n<k<N.

Put P=A(2,q), C=[P f_2]_(degree<=n). All coefficients of C
are divisible by a^e. Define the linear character on this
integer kernel by

    chi(A)=[q^n](C/a^e) mod a.                       (1)

If chi(A) is nonzero, the integer pair

    (alpha,beta)=a^n(P(2/a),C(2/a))                  (2)

has a^(e+1) dividing alpha and v_a(beta)=e. Indeed the degree
bound on P gives the first assertion, and after division by a^e
the reduction of beta modulo a is 2^n chi(A). Thus (2) is
nonzero and has no integer root. For its full gcd g,

    v_a(g)=e,  a divides alpha/g,  a does not divide beta/g.

This excludes the exact root at every integer Y, without a
positivity or irrationality heuristic. Common q-factor deflation
is unnecessary: P and C cannot both vanish at 2/a. The constant
image alpha=0 is allowed and obeys the same inequalities.
The character also rules out an identically zero specialization P.

Source content is essential. For the formal word with increasing
odd-run lengths and exactly two even steps after each run,

    f_2(q)=3 sum_j 4^j q^(s_j).

The unnormalized top-coefficient character is identically zero.
For six even steps the content is 2^6-1=63, with 3-order two.
These are H1 clocks after their finite opening. Dividing the source
content and releasing respectively two or three top q-columns
repairs this obstruction. More generally a constant even gap g
has content 2^g-1; for even g its 3-order is 1+v_3(g/2).
The last identity follows from 4=1+3 and the binomial expansion,
or inductively by factoring u^3-1. No fixed number of released
columns covers every such clock. On one fixed infinite source,
the minimum coefficient order is attained and eventually constant.

## The exact price and complete carry lift

Write L=||A||_1 and S_n=sum_(s_j<=n) 2^j(2/a)^(s_j), with
positive terms even when eta=-1. Weighted evaluation gives

    W_A=sum |a_(i,l)|2^i(2/a)^l <= 2^(2D)L,
    |alpha|+|beta| <= W=a^n 2^(2D)L(1+S_n).         (3)

At any compatible integer bank Y, the full source identity and
the cancellation window give 2^N dividing alpha Y+beta. It is
nonzero by (1). Full primitive division therefore yields

    2^(v_2((alpha Y+beta)/g))/(|alpha/g|+|beta/g|)
       >= 2^N odd(g)/W >= 2^N a^e/W.               (4)

Coefficient content and endpoint valuation remain distinct.
In particular no valuation of a single endpoint is substituted
for g. One fixed positive integer bank bounds the left side by Y.

There is an explicit map to the complete rational carry kernel,
not an invocation of rank. Its row is P/g at degree n; it meets
every cancellation equation and its image is (alpha/g,beta/g).
With D_n(P)=sum |P_l|2^l a^(n-l), its lift cost is at most

    D_n(P)/g <= a^n 2^(2D)L/g.                     (5)

For a certified cap H>=N-v_2(g), the capped carry gain is at
least 2^N odd(g)/(a^n 2^(2D)L). The factor 1+S_n then gives
the forward comparison (4). This establishes the needed cost
for this particular constructed lift. It gives no affordable
inverse for another prescribed family and no bound on the cost
of obtaining A. The original nonlinear moments, normalized
neighbors and projected-minor cosets remain separate families.

For a=3 and N=floor((1+theta)n), (4) has guaranteed logarithmic
margin

    (1+theta-log2 3)n-2D-log2 L-log2(1+S_n)+O(1).   (6)

There is no binomial derivative penalty. Thus D can be a small
positive fraction of n, provided the actual nonzero-character
vector has the charged norm. The homogeneous pigeonhole theorem
does not supply that vector: its short output may lie in ker chi.
Nor does nonzero chi on the whole kernel bound its least such norm.
Already the lattice generated by (1,0),(0,H), with character
chi(u,Hv)=v mod 3, has a unit homogeneous minimum and character
minimum H. This is a counterexample to that general inference,
not to the source-specific estimate below.

## A curved H1 clock and the limit of sublinear restarts

For each integer d>=3 let R_d be the largest power of two at most d,
let r_d=floor(d^2/(4R_d)), and concatenate

    d odd steps, one even step, r_d copies of (odd,even).       (7)

Here d/4-1<=r_d<=d/2. Deep-anchor scores strictly decrease, and
the next deep anchor exceeds all intervening depth-one anchor
scores since 3d-4r_d>=d. The even-exit clearance is
Q_d=3d+1-4r_d>=d+1. The deep anchors are exactly the pd anchors;
within a deep run a point of remaining depth b is pd precisely
when 5b>=Q_d. Thus every pd depth tends to infinity. This proves
formal H1 without asserting an integer realizer.

At the start of the block d=xR, 1<=x<=2 and R a power of two,
let S,J count earlier odd and even steps. Summing the floors gives

    J=R^2(3x^3+4)/36+O(R),
    S=R^2(3x^3+18x^2+4)/36+O(R).                  (8)

The same approximation holds at source points, with O(R) error.
The continuous curve scales by four when R doubles. Its derivative
dJ/dS=x/(4+x) lies between 1/5 and 1/3 and is strictly increasing
inside each dyadic piece. It is affine on no open interval.

Consequently a tail of odd length L can have sublinear affine
oscillation only if L=o(S_0), where S_0 is its starting odd count.
Here is a compactness proof, including tails crossing boundaries.
If S_0/L stays bounded, scale both coordinates by a power of four
so the right endpoint lies in a fixed compact positive interval.
The normalized tail lengths are bounded below. A sequence of affine
fits with error o(L) would converge to an affine fit on a nontrivial
interval of the limiting curve, contradicting its strict curvature
on every dyadic interior. Rounding errors in (8) are O(sqrt(S_0+L))
and disappear under this normalization. The rolling oscillation of
L3345 implies such a fit: N<2n lets two length-n windows cover the
source, so their total oscillation is at most twice the window bound.

But the full-prefix restart debt satisfies

    (log2 3-1)S_0-J_0
       >= (log2 3-4/3)S_0-O(sqrt(S_0)).             (9)

It is linear and positive. The unaugmented local leading gain
N-n log2 3 is O(L), so an L=o(S_0) tail cannot repay (9).
Thus this formal H1 word refutes universal selection by the
sublinear-oscillation sufficient budget alone. This statement
does not bound actual primitive certificates: extra odd content,
smaller actual image height, or a wider-band method can repair it.

## Weighted precision pays the wider band's first-image budget

The same curved clock has a useful global linear-width bound.
At lambda=7/25, (8) gives

    J-lambda S=R^2(3x^3-7x^2+4)/50+O(R).

The polynomial lies between -8/243 and 0 for 1<=x<=2,
with minimum at x=14/9. At the boundary d=2R the odd count
is 25R^2/9+O(R). Therefore the global source oscillation through
that boundary, and hence every rolling oscillation, is at most

    delta <= (8/675)N+O(sqrt(N)).                  (10)

Take n to be the ceiling of four sevenths of that boundary's
odd count, N=floor(7n/4), and D=ceil(n/25). The change of cutoff
by at most two steps does not change (10). The source has e=0.
The band with q-degree at most n-1 has v>=2Dn variables and
at most m=(N-n-1)(2D+delta+2) scalar equations. Thus

    v >= (18/225)n^2+O(n),
    m <= (17/225)n^2+o(n^2),
    v-m >= n^2/225-o(n^2).                        (11)

The homogeneous pigeonhole bound supplies a nonzero A of polynomial
norm, using B=(J+2)^18 for all sufficiently large n. It does not
assert chi(A)!=0.

The source norm is bounded independently of N. At every source
point j<=s/2: on a whole block the increment inequality
1+r_d<=(d+r_d)/2 holds, and the intervening points preserve it.
There is at most one source term at each s. Since
sqrt(8)/3<19/20, this proves S_n<=20.

There is more available precision than the raw q-cutoff N.
L3345's backwards-division argument retains
v2(P_l)>=ceil(lambda*(l+r)) after r common q-factors are removed.
With E the number of source terms below N, set

    gamma=min({0,E-lambda*N} union {j-lambda*s_j:s_j<N}).

Every remaining tail term has valuation at least
(1+lambda)N+lambda*r+gamma. Terms with s_j>=N use j>=E;
the others use j-lambda*s_j>=gamma. This is a convergent tail
estimate using the full source, not division of a geometric series
at q=2/3. On (7), (10) gives gamma>=-(8/675)N-o(n), so

    V >= (1498/675)n-o(n).                         (12)

The universal derivative bound
binom(n,r)/6^r<=(7/6)^n permits any r, and hence the ordinary
image height is at most (7/2)^n 2^(2D) times a polynomial in n.
Consequently the homogeneous first image has guaranteed margin

    V-log2 W >= (1498/675-log2(7/2)-2/25)n-o(n)
              > (413/1350)n-o(n),                 (13)

where 7^6<2^17 gives log2(7/2)<11/6. Its exact alternative is
still F(Y)=0 or Y>=2^V/W. Thus the curved clock does not obstruct
the first-image height budget once weighted precision is retained.
The argument works on its complete original prefix, with no restart
and no sublinear-width assertion. The remaining obstruction is the
bank value, not the positive margin in (13).

## The character supplier that remains open

Define Xi_n to be the least ||A||_1 among the exact band kernel
vectors with chi(A)!=0, or infinity when none exists. If
log2 Xi_n=o(n) cofinally at these orders, (6) gives

    margin >= (167/100-log2 3)n-o(n)
           > (7/100)n-o(n),                       (14)

using 3^5<2^8. The original bank and every earlier source term are
retained; no restart or moving-bank constant is hidden. This uses
only the unweighted precision N and already suffices if the character
minimum is controlled; (12) can improve it. It does not prove that
minimum bound or exclude the clock. The homogeneous image in (13)
need not belong to this nonzero character class.
The norm Xi_n is a sufficient, stronger charge: (4) also permits
selected rows with log2(||A||_1/odd(g(A)))=o(n), even when their
unscaled norms grow faster. All useful odd image content is retained.
More sharply, (12) permits a positive exponential rate. It is enough
to find character rows with

    log2(||A||_1/odd(g(A))) <= n/2+o(n)             (15)

cofinally in these bands. Since such rows need no q-deflation,
their remaining margin is greater than (53/1350)n-o(n), using
log2 3<8/5. The exact permitted rate is any constant below
1498/675-log2 3-2/25. No proof of (15) is supplied; requiring
a subexponential norm is optional and stronger than necessary.

## Jump orders and the exact integer-lift obstruction

The finite-field existence question has an elementary answer on the
full Pade space. Put epsilon_k=[f_2]_k/3^e modulo three and
d=n-e. Apply
[[theory/g1_tower/L3346_linear_complexity_jump_escape/_index|the nonsingular Hankel jump theorem]]
to the shifted sequence epsilon_(e+1),epsilon_(e+2),.... At
every jump value d of its linear complexity, if N-e<=2d, the
rows (epsilon_k,...,epsilon_(k-d+1)), n<=k<N, are independent.
Thus the top-coefficient character survives on the full degree
d-1 Pade kernel, and its window matrix has full row rank.
If the sequence is not eventually periodic, these orders are unbounded.
This conclusion does not prescribe the band or an integer coefficient norm.

Positive source content must be removed before specializing the
polynomial matrix. For a=3 and e>=1, every nonempty even run
below the cutoff has length divisible by h=2*3^(e-1). Set

    G_e(x)=1+x+...+x^(h-1).

An even run of length g contributes x^J(1+...+x^(g-1)) to
one q-coefficient, so G_e divides the entire truncated f_x in
Z[x,q]. Also v_3(G_e(2))=e. Dividing by G_e changes none
of the exact polynomial cancellation kernels, even after reduction
modulo three: multiplication by its nonzero reduction is injective.
The divided source specializes at x=2 to a nonzero scalar multiple
of epsilon. For e=0 use G_e=1. At multiplier five replace h
by 4*5^(e-1); the same proof follows from the order of 2 modulo
five and v_5(2^h-1)=e. The sign eta has no effect on these facts.
All image heights still use the original source and complete content.

This normalization is necessary. For a constant even gap two,
f_x has the factor x+1 and its unnormalized matrix at x=-1
is zero modulo three. At gap six the factor has multiplicity three
at that point modulo three, although the specialized source has
3-order two. Scalar content division and polynomial root jets
are different operations. Factoring G_e before specializing repairs
this interface exactly.

After writing A_l=x^ceil(lambda*l) Atilde_l, let T(x) be the
normalized polynomial window matrix over F_3[x]. Its polynomial
kernel is a saturated free module. A column-reduced minimal basis
with degrees nu_i has full column rank at every point: its quotient
in the free ambient module is torsion-free, hence free. At a jump
order the full row rank just proved ensures that evaluation at
x=2 spans the specialized Pade kernel. By the predictable-degree
property, vectors of degree at most w evaluate to the span of the
basis columns with nu_i<=w. The bound w=2D-1 fits every band
column. Thus all nu_i<=2D-1 is a sufficient band-lift condition.
It is stronger than necessary: only a column combination with nonzero
character is needed. Neither its eventual degree nor its integer
height is proved here.

Reduction of the integer coefficient matrix need not preserve rank.
There is an exact replacement for that sufficient condition. Let M
be the full integer coefficient matrix of the permitted band, r its
rational rank, and c any integer row representing chi modulo three.
Let Delta_j denote the positive gcd of the j by j minors, with
Delta_0=1 and Delta_(r+1)([M;c])=0 when the augmented rank is r.
Then

    Delta_(r+1)([M;c])/Delta_r(M)
      = gcd{c z : z in ker_Z M}.                      (16)

To prove this, choose a unimodular column basis adapted to the
primitive integer kernel. It changes M to [B,0], with B of
full column rank r, and c to [c_1,c_2]. Every nonzero maximal
augmented minor is a maximal minor of B times one entry of c_2.
Taking gcds gives (16). Thus chi survives on the integer kernel
exactly when the right side is not divisible by three. This keeps
the complete specialized determinantal content. It provides no
ordinary norm bound for a vector attaining a nonzero character.

## A budget at every curved-clock scale

[[theory/g1_tower/L3347_uniform_curved_band_budget/_index|A uniform prefix estimate pays the curved-clock budget without a phase restriction]].
For every sufficiently large n, take N=floor(9n/5) and
D=ceil(17n/200), still with lambda=7/25 and q-degree at most
n-1. Its global oscillation is at most (2/85)N+O(sqrt N).
The count surplus is n^2/8500-o(n^2) and the weighted precision
is at least (4806/2125)n-o(n). The homogeneous vector has
polynomial norm, while a nonzero-character vector satisfying
log2(||A||_1/odd(g(A)))<=n/2+o(n) would have margin greater
than (113/17000)n-o(n). Its existence remains an explicit premise.

The curved source has infinitely many nonzero epsilon entries and
arbitrarily long zero runs, so it is not eventually periodic.
Consequently the jump theorem supplies cofinal full-space character
orders inside this all-scale budget. Compatibility between jump
orders and the first-image margin is therefore resolved on this
clock. The permitted-band lift and its norm remain open, as does
the selection problem for arbitrary H1.

## Rigid source tails remain a separate case

H1 gives arbitrarily long zero runs in every content-normalized
source sequence. If such a sequence is eventually periodic, it
must be eventually zero. Repeatedly restarting beyond the finitely
many minimal-content positions therefore leaves one exact residual
case: the 3-orders of nonzero source coefficients tend to infinity.
For multiplier three this means that, for every E, all sufficiently
late even-run lengths are divisible by 2*3^(E-1).

Formal H1 alone does not exclude this case. Index runs by j>=0,
put k_j=floor(log_3(j+1)), and take g_j=2*3^k_j even steps
after d_j=4g_j odd steps. All nonzero source coefficients have
3-order k_j+1. The deep-anchor scores tend to minus infinity,
since elapsed time is quadratic in j whereas d_j is linear.
Every even point is dominated by the next deep anchor, and a
present-dominated point of remaining odd depth b must satisfy
5b>=3d_(j+1)-2g_j>=10g_j. Thus all late present-dominated
depths tend to infinity. This proves formal H1, without an integer
realizer. It is not a counterexample to L527.

On any such rigid tail the normalized source modulo any fixed
power of three is a polynomial. Hence a fixed-precision recurrence
ladder has only finitely many complexity jumps. A growing precision
and its affordable integer lift are required if this mechanism is
to cover that case. Each fixed restart has a fixed prefix price;
an unbounded sequence of restarts does not have a uniform fixed
price. Exclusion of a general integer-realized rigid tail remains open.
The [primitive-image alternative](primitive_quotient.md) uses rational
Hankel jumps and the full odd saturation instead. It removes this
fixed-precision existence obstruction while retaining band rank,
direction cost and full-prefix selection as open inputs.

The particular rigid clock above does admit a fully priced repetition
exclusion. At the beginning of level E, run j=3^E-1, the exact earlier
counts are

    S_0=2(9^E-1), J_0=(9^E-1)/2, t_0=S_0+J_0.

That level has h=2*3^E identical blocks, with g=2*3^E even steps
after d=4g odd steps. Put a=3^d, b=2^(d+g),
c=2^d(2^g-1), and D=a-b>0. One block sends the chart bank Y
to (aY+c)/b, so iteration gives the exact identity

    a^h(DY_start+c)=b^h(DY_end+c).                         (17)

At an integer realization, the positive form DY_start+c therefore
has valuation at least h(d+g). Write the full original prefix as
2^t_0 Y_start=3^S_0 Y_0+E_0, with E_0>=0. Its pullback is

    F(Y_0)=D(3^S_0 Y_0+E_0)+c 2^t_0>0,
    v2(F(Y_0))>=t_0+h(d+g)=(45*9^E-5)/2.                  (18)

This pays the moving prefix. To bound its norm, every even source
index satisfies j<=s_j/4, and at odd ordinal s there are at most s
even steps. Hence the full real source is bounded by
sum_(s>=1) s(2^(5/4)/3)^s<infinity. Thus E_0/3^S_0 is
bounded independently of E. Also t_0=5S_0/4 and 2^5<3^4 give
2^t_0<=3^S_0. Since log2(a+b+c)=O(3^E),

    log2 ||F||_1 <= (log2 3)S_0+O(3^E),
    v2(F(Y_0))-log2 ||F||_1
       >= (45/2-2 log2 3)9^E-O(3^E) -> infinity.           (19)

For one fixed positive integer Y_0, this contradicts
2^v2(F(Y_0))<=Y_0||F||_1. It excludes this rigid word only;
irregular rigid tails need not contain its profitable repetitions.
The count formulas and repeated-block identity are recomputed at
E=1,2,3 by the retained driver. No finite table supplies (19).

## Tests, controls and the remaining supplier

The exact driver computes kernel bases, divides complete source
content, and recomputes every selected primitive image. On the
curved clock its first three nonzero-character witnesses are:

| n | N | D | Primitive pair | Guaranteed primitive precision |
| --- | --- | --- | --- | --- |
| 12 | 21 | 6 | (38313,47992) | 26 |
| 16 | 28 | 8 | (2075823,1827784) | 36 |
| 24 | 42 | 10 | (-119297390037555,-149356831605416) | 53 |

Their norm margins are positive. These finite D are not the
asymptotic choice D=ceil(n/25); no minimum or rate is inferred.
The driver also tests the Thue, dense-filler and alternating-density
clocks, and the constant-gap repairs at gaps two and six.

At ordinary seed 27 it returns (4785453,225044) with precision
27. Its gain remains below the actual bank Y=28. At seed seven
the tested eventual image is a root direction and has no nonzero
character. Keep the separate original seed test
Delta(s)=9(s-7)/4096, with odd bank M=1. For 3x-1 the actual
positive cycles at seeds 5 and 17 have no false character escape.
The multiplier-five seed-one cycle is tested in Y=3x+1, including
Y=1 modulo 3. Formula (6) cannot pay the multiplier-five height
because log2 5>2. The algebraic character test transports to both
controls. The weighted curved budget also fails at multiplier five:
1498/675-2/25<9/4<log2 5, using 5^4>2^9, even before any
deflation penalty. The useful displayed height gains are specific
to multiplier three.

The exact open input is an affordable nonzero-character vector in
the coupled source kernel, or another affordable bank-value escape,
not rank alone and not the homogeneous first minimum. On arbitrary
H1 one must also select bands, or fully priced alternatives, with a
positive weighted-precision budget. The curved clock kills the
sublinear-only selection claim and has the proved wider-band
first-image repair (13). Neither its finite
character witnesses nor the general lattice counterexample decides
the actual source-specific cofinal minimum. L527 remains open.

Run the self-contained retained checks with
`uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/evidence/prime_character.py`.
The derivations above, not numerical optimization or cached output,
supply the all-order scopes.
