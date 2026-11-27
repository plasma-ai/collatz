---
name: theory/g1_tower/L3479_paid_common_factor_quotients/_proof
desc: Integral quotient weights, image indices and a coarea recurrence prove a uniform quadratic surplus after imposing and removing a linear number of exact roots.
tags: []
sources: []
created: 2026-10-28T06:21:23Z
updated: 2026-10-28T06:21:23Z
---

# theory/g1_tower/L3479_paid_common_factor_quotients/_proof

***

## Source and notation

Let delta_k be any fixed infinite binary tape, D_k=sum_(i<k)delta_i, and put

    q=2^36/3^29, z=2^19/3^18, U=8/9,
    h_k=q^binom(k,2) z^k U^D_k(1-U^(7k+delta_k+1)),
    H(X)=sum_(k>=0)h_k X^k,
    a(k)=v2(h_k)=18k^2+k+3D_k,
    b(k)=-v3(h_k)=29binom(k,2)+32k+2D_(k+1)+2.

These are the complete source and exact clocks of
[[theory/g1_tower/L3473_binary_burst_nonvanishing_coset/_proof|L3473]].
The series is entire both over the real numbers and over the dyadic field:
log2(h_k)=-(29log2(3)/2-18)k^2+O(k) and a(k)=18k^2+O(k),
uniformly in the tape. The real terms are positive, H_R(1)<1/4, and

    h_(k+1)/h_k < 1/100.                              (1)

For completeness, h_1/h_0<=9z(1-U^9)<1/100. For k>=1 the ratio is at most
z q^k/(1-U^8)<z<1/100, using q<1-U^8. These are rational inequalities.
Also h_0<=17/81, so (1) gives H_R(1)<(100/99)(17/81)<1/4.

Fix n>=1, m=4n and d=2n, and define

    c(j)=36[mj+floor((j-1)^2/4)-j(j+1)/2]
            +19j+21floor(j/2),
    W_j=2^c(j)3^b(m-1-j),
    E=414n^2-10n+3D_(3n)=c(d)+a(3n).

The lattice L consists of coefficient vectors Q_j=W_j u_j, with u_j
integers, degree Q<=d, and (QH)_k=0 for m<=k<5n. Write P=(QH)_(<m).
Each coefficient of P is integral, and its full norm satisfies

    ||Q||_1+||P||_1 < (5/4)||Q||_1.                  (2)

The [[theory/g1_tower/L3474_binary_paid_volume/_proof|paid volume theorem]]
gives rank L=n+1 and, for its Euclidean covolume Delta_0,

    log2 Delta_0 <= A0 n^3+O(n^2),
    A0=72+(1189/6)log2(3).                           (3)

All constants in this proof are uniform over the infinite tape.

## Exact integral quotients

Let K_s be the pairs in L for which (1-X)^s divides both Q and P, and
represent their quotients by Q_s=Q/(1-X)^s. Their coefficient lattice L_s
is exactly

    degree Q_s<=d-s,
    (Q_s)_j in 2^c(j+s)3^b(m-1-j) Z,
    (Q_s H)_k=0 for m-s<=k<5n.                       (4)

For necessity, forward division expresses (Q_s)_j as an integer
combination of Q_i with i<=j. Since b increases, this preserves the
three-divisibility in (4). Backward division gives, for s>=1,

    (Q_s)_j=(-1)^s sum_(i>=j+s) binom(i-j-1,s-1) Q_i.

Since c increases on 0,...,d, this preserves the two-divisibility in (4).
The formal quotient of QH-P has order at least 5n; degree P_s<m-s.

Conversely, let Q_s satisfy (4) and set P_s=(Q_s H)_(<m-s). Its coefficients
are integral term by term. Multiplication by (1-X)^s gives original
coordinate divisibility: in coefficient i, each contributing j=i-l has
j+s>=i and j<=i. Thus c(j+s)>=c(i) and b(m-1-j)>=b(m-1-i).
The product error still has order at least 5n and degree P<m. This recovers
exactly an original pair in K_s, proving both inclusions in (4).

The row count in (4) is n+s and the column count is 2n+1-s. The increments
of a are strictly increasing: its second differences are at least 33.
Hence every square ordered contact minor has a unique least-valuation
term. Indeed, uncrossing two assignments strictly decreases the sum of
the convex clocks, and the column scalings add the same valuation to
every determinant term. Every such minor is nonzero. Consequently

    rank L_s=n+1-2s for 0<=s<=floor(n/2),             (5)

and a nonzero original pair has common multiplicity at most floor(n/2).
When rank L_s>=2, evaluation Q_s -> (Q_s(1),P_s(1)) has rank two: its
kernel is carried bijectively by division by 1-X to L_(s+1), of rank two
less (or zero at the endpoint).

## Content and precision

Put

    E_s=E+a(3n+s)-a(3n),
    g_s=b(2n+s-1), f_s=g_s-b(2n-1),
    C_s=2^c(s)3^f_s.

Both Q_s and P_s have every coefficient divisible by C_s. The assertion
at two follows from (4) and a(k)>=0. The Q_s coefficients have the stronger
three-divisibility g_s. For coefficient k of P_s, each contributing term
has three-valuation at least b(m-1-j)-b(k-j). For fixed j this is minimized
by the largest k, namely m-s-1. At that k it is a sum of s increasing
increments of b, minimized by the largest j, namely 2n-s. The minimum is
exactly f_s. Here the second differences of b are at least 27.

There is also a coefficientwise precision bound. The clock comparison in
[[theory/g1_tower/L3474_binary_paid_volume/_proof|L3474's error calculation]]
gives, for k>=5n and 0<=i<=d,

    c(i)+a(k-i) >= c(d)+a(k-d).

Apply this with k replaced by k+s and i=j+s in (4). It gives directly

    v2((Q_s H-P_s)_k) >= E+a(k+s-2n)-a(3n).          (6)

Thus the integral pair (Q_s^*,P_s^*)=(Q_s,P_s)/C_s has error divisible
by 2^E_s^*, where E_s^*=E_s-c(s). Divisibility includes the possibility
of zero error; no nonvanishing assertion enters this step.

For an original pair of full norm S, division by (1-X)^s has full norm
at most binom(m-1,s)S. To see this, the sum of absolute forward-division
coefficients for a polynomial of degree at most M is at most binom(M,s);
take M=m-1 for P and the smaller degree for Q. Hence division and removal
of C_s improve the certified precision-minus-log-norm by at least

    a(3n+s)-a(3n)+f_s log2(3)-log2 binom(m-1,s).     (7)

Only known content is removed. Extra common content is neither assumed
absent nor used without paying its two-adic precision cost.

## Evaluated images and coarea

Write Delta_s for the Euclidean covolume of L_s in its real span.
For rank L_s>=2 the evaluation image Gamma_s is a rank-two sublattice
of Z^2. If (q,p) belongs to this image, then

    2^c(s) divides q, p-H_2(1)q = 0 modulo 2^E_s,
    3^g_s divides q, 3^f_s divides p.

H_2(1) is dyadically integral. Choose any integer representative modulo
2^E_s. Subtracting that multiple of the first coordinate from the second
in a two-by-two image determinant proves divisibility by 2^(c(s)+E_s).
The two three-divisibilities prove divisibility by 3^(g_s+f_s). Therefore

    det Gamma_s >= 2^(c(s)+E_s)3^(g_s+f_s).          (8)

Real absolute convergence and the contacts in (4) give

    |Q_s(1)H_R(1)-P_s(1)|
       <=(100/99)sum_j |(Q_s)_j|h_(5n-j)
       <=(100/99)h_(3n+s)||Q_s||_1.                 (9)

After shearing the second evaluation by H_R(1) times the first, the two
linear functionals have Euclidean norms at most sqrt(2n+1-s) and
(100/99)sqrt(2n+1-s)h_(3n+s). Restriction to the real contact space
cannot enlarge these bounds. Its two-dimensional Jacobian is at most
(100/99)(2n+1-s)h_(3n+s).

For clarity, the coarea identity used here is elementary. Extend a basis
of the saturated evaluation kernel by two lifts of a basis of Gamma_s.
Orthogonally project those lifts off the kernel. The lattice volume is
the kernel volume times the projected parallelogram area; evaluation
multiplies that area by its Jacobian. Thus the kernel covolume equals
Delta_s times the Jacobian divided by det Gamma_s.

One further division by 1-X carries this kernel to L_(s+1). Its cumulative
sum matrix on degree 2n-s coefficients has Frobenius norm at most 2n-s,
so the Euclidean operator norm is at most that value. The kernel rank is
n-1-2s. Whenever this rank is positive, (8) and (9) prove

    Delta_(s+1) <= Delta_s (100/99)(2n+1-s)h_(3n+s)
       (2n-s)^(n-1-2s)
       / [2^(c(s)+E_s)3^(g_s+f_s)].                 (10)

This uses the full exact lattice (4), not a selected short set of rows.

## A uniform quadratic surplus

Put c0=(29/2)log2(3), gamma=c0-18, so A0=72+(41/3)c0. For s=theta n,
with 0<=theta<1/2 in any fixed compact interval, the leading coefficients
of the quadratic expressions in (10) are

    E_s:                    414+108theta+18theta^2,
    c(s):                   144theta-9theta^2,
    log2 h_(3n+s):          -gamma(3+theta)^2,
    (g_s+f_s)log2(3):        c0[2(2+theta)^2-4].

The remainder in each of these expressions is O(n), uniformly in the tape.
The other logarithms in (10) are O(n log n) per step. Summing (10) from
zero to s=floor(theta n), and using (3), gives

    log2 Delta_s <= F(theta)n^3+O(n^2 log n),
    F(theta)=A0-(252+13c0)theta
                 -(72+7c0)theta^2-(c0-3)theta^3.    (11)

For example, the negative quadratic part of a single logarithmic step is
-(252+13c0)n^2-(144+14c0)ns-(3c0-9)s^2; summing yields (11).

In a rank-r Euclidean lattice of covolume Delta, there is a nonzero vector
of length at most a constant times sqrt(r)Delta^(1/r). This follows by
putting a ball of volume greater than Delta into one fundamental domain:
two congruent points give a lattice difference. Apply this to a half-ball,
and use that the unit ball contains a cube of side 2/sqrt(r). Passing to
the ambient coefficient one-norm costs at most sqrt(2n+1-s). Thus the
logarithmic overhead here is O(log n). This argument applies in the real
span of L_s and requires no full-dimensional ambient lattice assumption.

Take r=n+1-2s. Using (2) for the quotient pair and then dividing by C_s,
there is a nonzero integral pair with full norm S_s^* and

    E_s^*-log2 S_s^* >= G(theta)n^2-O(n log n),
    G(theta)=414+(108+4c0)theta+(18+c0)theta^2
                 -F(theta)/(1-2theta).             (12)

At theta=1/5,

    G(1/5)=(91143-3853c0)/225 > 2524/225 > 11,

because the exact integer inequality 3^29<2^46 gives c0<23. The uniform
error in (12) is eventually less than (G(1/5)-10)n^2. This proves the
claimed gain of at least 10n^2, uniformly over every infinite binary tape.

## Terminal evaluation and the remaining error

Remove any additional common power (1-X)^t from this pair, without needing
to remove further coefficient content. The total multiplicity is at most
floor(n/2) by (5). The full division cost is at most 2^(m-1), not that
factor repeated at each step. Formula (6), applied at total multiplicity
s+t before the fixed division by C_s, gives at least the old precision.
The resulting gain is therefore at least 10n^2-4n, and hence at least
9n^2 for all sufficiently large n.

At the terminal pair (Q',P'), the two evaluations are not both zero.
If Q'(1)=0, its integer P'(1) is divisible by the full certified power
2^E' but has absolute value at most the full norm S'<2^E'. Therefore it
would be zero too, a contradiction. Consequently Q'(1) is nonzero.

This does not prove Q'(1)H_2(1)-P'(1) is nonzero. The pair can have nonzero
evaluation on the bank line. For an original positive integer bank
H_2(1)=-3M, the sufficient real certificate remains

    3|Q'(1)| > (100/99)sum_j |Q'_j|h_(5n-j).         (13)

Then (9) and H_R(1)>0 show -3M Q'(1)-P'(1) is a nonzero integer.
A cofinal full-cost surplus contradicts its forced dyadic divisibility
for each fixed M. The proof above has not supplied (13).

The construction uses formal binary tapes to define its lattices. An
actual-orbit application must retain one original positive integer M;
finite positive realizers or a changing rational bank do not suffice.
No supplier for arbitrary actual H1 follows. The factor and content
identities apply to cyclic controls as well, with no claim of an escaping
short error. Full-family gcd one still allows short-family capture in the
3x+1, 3x-1 and 5x+1 controls, and Delta(s)=9(s-7)/4096 is unchanged.
Replacing three by five already makes the initial sufficient volume
surplus negative, as calculated in L3474; the binary cofinal conclusion
cannot be transferred on the basis of the factor identities alone.
