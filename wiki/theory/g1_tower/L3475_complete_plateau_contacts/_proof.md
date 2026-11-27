---
name: theory/g1_tower/L3475_complete_plateau_contacts/_proof
desc: Exact complete source clocks, disjoint parity pivots and primitive-minor volume bounds give guarded cubic contact precision.
tags: []
sources: []
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:30:00Z
---

# theory/g1_tower/L3475_complete_plateau_contacts/_proof

***

## Complete source and its bank

Let f_b=floor(sqrt(b)), S_b=sum_(i<b)f_i, d_b=15f_b+3 and m_b=7f_b.
The formal tape concatenates 1^d_b 0 (110)^m_b. Its whole boundary
source, after the fixed filter 1-2X^2, has clocks

    E_0=J_0=0,
    E_(b+1)-E_b=d_(b+1)+2m_b,
    J_(b+1)-J_b=m_b+1,
    h_b=2^(E_b+J_b)/3^E_b (1-(8/9)^(m_b+1)).

Indeed each complete block of the reset series Phi is
2^J_b X^E_b sum_(r=0)^m_b 2^r X^(2r). Multiplication by
1-2X^2 telescopes this finite sum. At X=2/3, Phi_2(2/3)=-27rho
for the one compatible bank, and the filter has value 1/9; hence
H_2(1)=-3rho. Summing the clock recurrences gives

    h_b=2^(36S_b+15f_b+4b) N_(f_b)/3^(29S_b+29f_b+3b+2),
    N_A=3^(14A+2)-2^(21A+3).

All shallow terms are included. The bound h_b<=(16/27)^b gives
H_R(1)<=27/11. The two-adic coefficient valuations increase to infinity.

The formal tape is positional H1. If c_b is the deep-start time,
the inter-deep gap after its exit is G_b=1+21f_b. The next-deep
clearance is 3d_(b+1)-2G_b=3f_b+45(f_(b+1)-f_b)+7, tending to infinity.
Successive deep-start scores 3d_b-2c_b differ by
45(f_(b+1)-f_b)-72f_b-8, eventually negative with divergent negative sum.
Late shallow points are dominated by the next deep start. Inside a deep
run, a pd point of remaining depth r must beat that next start, so
5r is at least its clearance. Deep starts are eventually pd; the maximum
is attained and all late pd depths tend to infinity. This statement
about the formal tape does not assert a positive integer realization.

Long interiors with constant f_b have geometric h_b and rank-one contact
matrices. The [[theory/g1_tower/L3475_complete_plateau_contacts/_local_filter|local geometric filter calculation]]
prices those windows exactly and shows its eventual deficit. The following
compression changes the source coordinates while preserving its complete sum.

## Complete plateau contacts

Define g_A=sum_(b=A^2)^((A+1)^2-1) h_b and G(Y)=sum_A g_A Y^A. The summation
partitions the entire source, so G_2(1)=H_2(1)=-3rho and G_R(1)=H_R(1).
Both regroupings are valid: a_b increases to infinity at two, and the real
series is absolutely convergent. One fixed compatible bank and every prefix
are retained.

Put

    a(k)=24k^3-14k^2+9k,
    b(k)=(116k^3+279k^2+181k+12)/6,
    x_k=2^(36k+4), y_k=3^(29k+3),
    R_k=N_k sum_(t=0)^(2k) x_k^t y_k^(2k-t).

Then g_k=2^a(k) R_k/3^b(k). R_k is odd and not divisible by three: its first
summand is odd, and its last summand is the unique one nonzero modulo three.
The finite geometric sum introduces NO denominator y_k-x_k. Both a and b
are strictly increasing and strictly convex on the relevant nonnegative
indices; in particular a(k)-a(k-1)=72k^2-100k+47.

For n>=1, m=4n and 0<=j<=2n set

    c_(2r)=2(a(m)-a(m-r))-15r,
    c_(2r+1)=c_(2r)+a(m-r)-a(m-r-1),
    W_j=2^c_j 3^b(m-1-j),
    Lambda_n={u in Z^(2n+1):
       sum_j W_j g_(m+r-j)u_j=0 for 0<=r<n}.

Every W_j is an integer. If Q_j=W_j u_j and P=(QG)_<m, every summand of P
is integral because b is increasing. The full coefficient norm is at most

    (1+G_R(1)) sum_j W_j|u_j| <4 N(u).             (2)

**Proved, all orders:** the contact matrix has rank n, Lambda_n has rank n+1,
and its class with u_(2n) odd is nonempty. Indeed the two-valuation of entry
(r,j) is c_j+a(m+r-j). Its minimum is attained exactly at j=2r,2r+1 and is

    mu_r=2a(m)-a(m-r)-15r.

All other entries are at least 15 bits higher. This follows by subtracting
successive columns: the two alternating c increments are Delta a(k) and
Delta a(k)-15, and Delta a(k)-Delta a(k-1)>15 throughout this window.
After dividing row r by 2^mu_r, its reduction is e_(2r)+e_(2r+1).
The odd-column minor is a unit at two. Solving modulo 2^K, then clearing its
odd determinant, supplies the prescribed last class in the saturated integer
kernel. The same observation gives the even-coordinate projection index used
in the dyadic dichotomy below.

At the first tail coefficient, r=n, column 2n is uniquely least, all other
columns being at least 15 bits above it. The least value increases strictly
at every subsequent tail coefficient. Thus, if nu=v2(u_(2n))<=14,

    v2(Q(1)G_2(1)-P(1)) = E_n+nu,
    E_n=2a(4n)-a(3n)-15n=2424n^3-322n^2+30n.     (3)

This is a nonvanishing class for a genuinely non-affine complete source. It
does not presume the binary class formula at the uncompressed, rank-deficient
windows. It is still a formal-source result, not an actual-H1 selector.

## Cubic volume margin and the open price

Let Delta_n=covol_2(diag(W)Lambda_n), M_n=Delta_n^(1/(n+1)), and L=log2 3.
The same primitive-minor/product-formula argument as the [[theory/g1_tower/L3474_binary_paid_volume/_proof|primitive-minor volume formula]] gives

    log2 Delta_n <= sum_j c_j-sum_r mu_r
       +L(sum_j b(m-1-j)+A_3)+A_inf+R_n,
    R_n=log2(n!)+(1/2)log2 binom(2n+1,n).

The two-local factor is exact, from the odd minor. Other primes except three
only decrease this upper bound, since all entries have denominators powers
of three. No equality or lower covolume estimate is asserted.

Let e(k)=(116k^3-69k^2+61k)/6 be the original E clock at k^2. Since
g_k<=(27/11)2^a(k)/3^e(k), the real logarithmic majorant
ell(k)=a(k)-L e(k) is decreasing and strictly concave for k>=1. Its leading
coefficient is 24-(58/3)L<0; differentiation of the displayed cubic verifies
both assertions, for example using 19/12<L<8/5. The rearrangement bound is

    A_inf <= n ell(3n-1)+n log2(27/11).

Choose the n largest columns, and pair their increasing indices with increasing
row indices; all arguments are then 3n-1. Concavity gives the maximum for this
majorant. At three, convexity of b gives the opposite pairing and the n
smallest columns:

    A_3 = sum_(r=0)^(n-1) b(3n+1+2r)
          -sum_(j=0)^(n-1) b(4n-1-j).

This is also a valid bound obtained directly by expanding each determinant.
Consequently an explicit finite bound is

    log2 Delta_n <= A_n+L B_n+R_n+n log2(27/11),
    A_n=sum_j c_j-sum_r mu_r+n a(3n-1),
    B_n=sum_j b(4n-1-j)+A_3-n e(3n-1).           (4)

These are explicit degree-four polynomials, given as exact sums. Summing the
powers, or splitting the even and odd columns first, gives

    A_n=570n^4+O(n^3), B_n=(6641/6)n^4+O(n^3).

Thus

    E_n-log2 M_n >= Gamma n^3-O(n^2),
    Gamma=1854-(6641/6)log2 3=99.7106721184... .   (5)

Its positivity is exact: 3^5<2^8 implies Gamma>1246/15>83. The finite formulas
and leading coefficients were checked for n=1,...,100. The argument using
finite power sums, not those checks, proves the asymptotic statement.

An explicit sufficient price hypothesis is the following, still **open**:

    For cofinally many n, every nonzero u in Lambda_n with
    v2(u_(2n))>=15 (including u_(2n)=0) has
                 N(u)>M_n 2^(-78n^2).           (S_block)

For completeness, it would suffice. Require the first n even coordinates to
be divisible by 2^K; the sublattice index is 2^(Kn). A Minkowski vector has
N<=sqrt((2n+1)(n+1))2^(Kn/(n+1))M_n. Divide its common power of two. If fewer
than K bits were divided, the row reductions force its last coordinate odd.
Otherwise its primitive norm is at most
sqrt((2n+1)(n+1))2^(-K/(n+1))M_n. Taking K=79n^2(n+1), (S_block) forces a
usable vector in either case. Equation (5), eventually with 80n^3 in place
of Gamma n^3, then gives a full-cost gain at least n^3-O(log n). Under a fixed
rational bank, (3) would yield a nonzero integer of smaller magnitude than
its forced power of two, a contradiction.

This is a conditional consumer, not a proof of (S_block). The actual first
tests n=1,2,3,4 construct guarded vectors but their best certified gains are
-422,-2287,-5318,-8998. Such returned vectors are upper bounds, not an
obstruction. The positive leading volume margin does not make these negative
small-order values positive and does not bound any specified coset by itself.

## Controls and scope

Every positive-integer contradiction still uses one fixed original bank.
Complete block summation does not renew that bank or forgive its prefix.
Only odd common coefficient content can be removed without paying precision;
none is removed in the norm estimates (2),(4). The finite contact tests divide only odd content when reporting gain.

The constant-bank cycles have no strict, unbounded cubic source curvature, so
the compressed class argument does not apply to them. No step declares the
full family uncaptured. The unchanged control Delta(s)=9(s-7)/4096 remains.
Replacing the denominator multiplier by five makes the leading sufficient
margin 1854-(6641/6)log2 5 negative. Sign changes alone cannot create a cycle
contradiction from these formal growing-depth hypotheses.

The original binary class price and arbitrary-H1 selection remain open.
The compression supplies a non-template class and volume estimate,
not an all-orbit supplier. No K strength or independent standing is claimed.
