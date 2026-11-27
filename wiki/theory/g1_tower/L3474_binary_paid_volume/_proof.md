---
name: theory/g1_tower/L3474_binary_paid_volume/_proof
desc: Primitive weighted minors and exact local valuations prove the uniform binary volume bound; a dyadic dichotomy isolates a sufficient open price.
tags: []
sources: []
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:30:00Z
---

# theory/g1_tower/L3474_binary_paid_volume/_proof

***

Put L=log2(3), a=36-29L<0, b=19-18L<0. Let delta_k be any binary tape, D_k=sum_(i<k)delta_i,
q=2^36/3^29, z=2^19/3^18, U=8/9 and v=U^7. Put

    h_k=q^binom(k,2)z^k U^D_k(1-U^(7k+delta_k+1)),
    H(Y)=sum_k h_kY^k,
    m=4n, d=2n+1, r=n+1,
    s_j=mj+floor((j-1)^2/4)-j(j+1)/2,
    w_j=q^s_j z^j v^floor(j/2).

The [[theory/g1_tower/L3473_binary_burst_nonvanishing_coset/_proof|binary source and parity proof]]
gives H_2(1)=-3rho, 0<H_R(1)<1/4 and the row reductions used below.
Let C have entries C_(s,j)=w_j h_(m+s-j), for 0<=s<n and 0<=j<=2n. Define

    d_h(k) = -v3(h_k) = 29 binom(k,2)+32k+2D_(k+1)+2,
    a_w(j) = v2(w_j) = 36s_j+19j+21 floor(j/2),
    den_j = -v3(w_j)+d_h(m-1-j),
    sc_j = w_j 3^den_j,
    Lambda = ker_Q(C diag(3^den)) intersect Z^d,
    N(u) = sum_j sc_j |u_j|,
    Delta = covol_2(diag(sc) Lambda), mu = Delta^(1/r).

All sc_j are positive integers. The den_j are maxima for all coefficients of
P=(QH)_<m and Q_j=sc_j u_j. Thus P,Q are integer polynomials, and

    ||P||_1+||Q||_1 <= (1+H_R(1))N(u) < (5/4)N(u).

In fact sc_j=2^a_w(j) 3^d_h(m-1-j). This form computes the same exact metric
directly, without factoring giant integers to recover their known valuations.

The monotonicity of d_h, together with the explicit form of w, proves that no
smaller truncation index has a larger three-denominator. No column denominator
or later common multiplier is omitted.

## Elementary local-volume formula

Let I range over r-element subsets of the d columns. Rational Pluecker
coordinates for ker(C diag(3^den)) are

    p_I = +/- 3^(-sum_(i in I) den_i) det C_(I^c).

After one common rational scaling these coordinates are coprime integers.
The integer kernel is saturated. The squared weighted covolume is consequently
the sum of their squares times prod_(i in I) sc_i^2. This follows either from
an integer kernel basis and Cauchy--Binet, or from an integer normal form.
Equivalently, with the rational p_I as displayed,

$$
 \Delta=\left(\sum_I\left(p_I\prod_{i\in I}\mathrm{sc}_i\right)^2\right)^{1/2}
          \prod_p\max_I|p_I|_p.
$$

The common scalar cancels by the product formula for a rational number. This
identity uses the exact kernel, not a congruence relaxation.

At infinity the weighted coordinate equals, up to sign,

    prod_all w_j * det [h_(m+s-j)]_(0<=s<n,j in I^c).

Expand each determinant. At three bound each determinant by its largest term.
At two put

    mu_s=36[binom(m+s,2)-s^2-s]+19(m+s)+21s+3D_(m-s-1).

The odd-column minor after dividing row s by 2^mu_s is odd, hence the
local factor is EXACTLY 2^(-sum_s mu_s). At primes >=5 every entry is integral,
so the local factor is <=1. Therefore

$$
 \log_2\Delta\le\sum_j a_w(j)+A_\infty
 +L\left(\sum_j d_h(m-1-j)+A_3\right)-\sum_s\mu_s+R_n,
$$

where

    R_n = log2(n!) + (1/2)log2 binom(2n+1,n),
    A_inf = max_injections sigma sum_s log2 |h_(m+s-sigma(s))|,
    A_3 = max_injections sigma sum_s
              [d_h(m+s-sigma(s))-d_h(m-1-sigma(s))].

This is an upper bound: odd-prime common factors and determinant cancellation
can improve it, and no claim of equality is needed.

## The two assignment bounds

Because U<1 and 0<1-U^(7k+delta_k+1)<1,

    log2 h_k <= a binom(k,2)+bk.

The right side is strictly decreasing for k>=0 and is concave in k. First
choose the n largest columns, j=n+1,...,2n. Among them, pairing increasing row
indices with increasing column indices maximizes the sum: swapping an inversion
decreases sum k^2, while sum k stays fixed and its coefficient a/2 is negative.
Every k is then 3n-1. Thus

    A_inf <= n [a binom(3n-1,2)+b(3n-1)].             (1)

This proves the bound on the majorant assignment. It does NOT assert that the
same permutation maximizes the original bit-dependent h entries.

For x=m-1-j and row s,

    d_h(x+s+1)-d_h(x)
      = (s+1)(29x+29s/2+32)
          +2(D_(x+s+2)-D_(x+1))
      <= (s+1)(29x+29s/2+34).

The latter increases as j decreases, so choose j=0,...,n-1; rearrangement
maximizes it with j=n-1-s. Therefore

    A_3 <= sum_(s=0)^(n-1) (s+1)(29(3n+s)+29s/2+34)
         = 58n^3+(121/2)n^2+(5/2)n.                 (2)

Also D_(k+1)<=k+1, and D>=0 in the two-adic row minima. The required sums are

    sum_j a_w(j) = 264n^3+113n^2-11n,
    sum_s mu_s >= 354n^3-66n^2+4n,
    sum_j d_h(m-1-j) <= (812/3)n^3+88n^2-(77/3)n-1.

Splitting j into even and odd indices proves the first identity. Ordinary sums
of k and k^2 prove the others. Combining (1),(2) gives the uniform bound

$$
 \log_2\Delta\le72n^3+74n^2+2n
 +L\left(\frac{1189}{6}n^3+225n^2-\frac{205}{6}n-1\right)+R_n. \tag{3}
$$

In particular

    log2 mu <= c n^2+O(n),
    c = 72+(1189/6)log2(3) = 386.0867355595757...,
    E_n-log2 mu >= kappa_0 n^2-O(n),
    kappa_0 = 342-(1189/6)log2(3) = 27.9132644404243... .

Every implicit constant is uniform in the infinite binary tape. One can take
any fixed kappa<kappa_0 for all sufficiently large n, in particular kappa=27.
Positivity needs no numerical logarithm: 1189=41*29 and 2^46>3^29 imply
kappa_0>83/3>27. The displayed polynomial (3) is an explicit finite-n bound.

The same leading calculation with multiplier five yields
c_5=72+(1189/6)log2(5)>414, so its volume surplus is negative. This is a failure
of this sufficient cost estimate there, not a universal five-map obstruction.


## Exact error on the guarded class

Put E_n=414n^2-10n+3D_(3n). For u in the paid kernel, the
corresponding coordinates in C are t_j=3^den_j u_j; in particular
their valuations at two agree. Let t belong to this rational contact kernel and have all coordinates in Z_2.
If nu=v2(t_(2n)) is an integer from 0 to 14, then

    v2(Q(1)H_2(1)-P(1)) = E_n+nu.

For k=5n+u, compare every summand with w_(2n)h_(k-2n). For j=2(n-a), a>=1,
The binary parity proof gives a valuation difference at least 36a^2+(72u+15)a >=51. For
j=2(n-b)+1, b>=1, the difference is at least
36(b^2+u(2b-1))-21b >=15. All omitted D differences are nonnegative.
Multiplication by any 2-integral t_j cannot decrease these differences below
the unique final-term valuation plus nu. That term's valuation increases by
36(k-2n)+19+3delta_(k-2n)>0 as k increases. The k=5n coefficient is therefore
the unique least-valuation term of the entire remainder at Y=1.

This proves nonzero error at the actual dyadic value, including for a rational
bank if one were assumed. A nonzero formal polynomial alone would not do this.

## Conditional conversion from volume to a short class

The normalized contact matrix has odd-column minor equal to one modulo two.
Scaling columns by powers of three does not change it. Projection onto the
n+1 even coordinates is an isomorphism Lambda tensor Z_2 -> Z_2^(n+1).
Since Lambda is saturated and its integral points are dense in that module,

    Lambda^(K) = {u in Lambda: u_(2l)=0 mod 2^K, 0<=l<n}
    [Lambda:Lambda^(K)] = 2^(Kn).

Take a shortest nonzero u* in Lambda^(K), and write u*=2^e u' with u' primitive
at two. If e<K, the first n even coordinates of u' are even, so its final even
coordinate is odd. If e>=K, N(u')<=2^(-K)N(u*). In either case u' remains in
Lambda by saturation. This proves the algebraic dichotomy.

Put d=2n+1, r=n+1, c_n=sqrt(dr). Minkowski's first theorem in the real kernel,
followed by ||x||_1<=sqrt(d)||x||_2, gives

    N(u*) <= c_n 2^(Kn/r) mu_n.

Thus either there is a parity-class vector of this size, or a primitive vector
of size at most c_n 2^(-K/r)mu_n. If the latter is in the wider good set of
the exact-error statement above, it also works. Only a bad-class exceptional vector obstructs the
argument.

The following sufficient hypothesis is open:

    (S) For cofinally many n, every nonzero u in Lambda_n with
        v2(u_(2n))>=15, including u_(2n)=0, satisfies
        N(u)>M_n 2^(-26n).

Here M_n=mu_n=Delta_n^(1/(n+1)). The proved volume estimate gives log2 mu_n <= E_n-27n^2 eventually. Choose
K=floor((53/2)n(n+1)). If (S) holds, the bad alternative would have size
at most c_n*2^(-26.5n+1)mu_n < 2^(-26n)mu_n eventually, contradicting (S).
Consequently a good vector has

    log2((5/4)N(u)) <= E_n - (1/2)n^2 + O(log n).

No existence assertion about (S) is hidden in this implication.


For a fixed rational H_2(1)=a/b, aQ(1)-bP(1) would be a nonzero
integer, with valuation E_n+nu+v2(b) and absolute value at most
(|a|+|b|)(5/4)N(u). The cofinal positive gain would contradict this.
Thus rationality forces (S) to fail eventually. This is a one-way
implication: irrationality does not by itself prove (S).

## Content and controls

If the integral pair has common coefficient content g, dividing by g
reduces its error valuation by v2(g). At the original precision the
effective cost is therefore the raw norm divided by the odd part of g.
That effective cost is not a length in the original weighted lattice.
The bound above takes no content credit.

Every actual-orbit application retains one fixed positive integer bank.
Finite positive realizers and rational or dyadic banks do not supply that
orbit. Constant-bank cycles have captured genuinely short forms; the
calibrated growing-depth hypothesis excludes them. The control
Delta(s)=9(s-7)/4096 is unchanged. The displayed comparison with
multiplier five tests the sufficient volume budget only.
