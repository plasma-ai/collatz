---
name: theory/models_computation/L11884_integral_native_gram_floor/_proof
desc: "An integral augmented Gram gives a source-sensitive lower bound for the last primitive native kernel direction."
tags: []
sources: []
created: 2026-10-29T22:46:01Z
updated: 2026-10-30T01:53:42Z
---

# theory/models_computation/L11884_integral_native_gram_floor/_proof

***

Retain N=m+n digits of 8g_(j+1)=9g_j+e_j, e_j in {0,...,K}, and all N+1
integer states. Put f_j=g_(j+1)-g_j, delta_j=e_(j+1)-e_j,
Q_(i,j)=delta_(i+j) (i<m,j<n), V=row_Q(Q), Lambda=ker(Q) intersect Z^n,
and pi the orthogonal projection onto ker Q. Iteration of
8f_(j+1)=9f_j+delta_j gives

    f_j = sum_(i<m) a_i delta_(i+j) mod 8^m,
    a_i = -8^i 9^(-i-1) mod 8^m,  0<=a_i<8^m.

Thus z=(f-Q^T a)/8^m is an ordinary integer vector and pi z=pi f/8^m.
For every integer kernel vector c,

    <c,f>=<c,pi f> in 8^m Z.

If pi f is nonzero, a complete family has a nonzero pairing, whose vector has
height at least max(8^m/||pi f||_1,8^m/||f||_1) and Euclidean norm at least
8^m/||pi f||_2. Projection need not decrease the L1 norm; keep both bounds.
This proves the finite dual-price statement.

The finite projection floor is the native specialization of the integer lattice-image obstruction recorded as L9444. The argument below is retained for self-containment; the native augmented determinant identity and innovation formula are additional statements.

Let A be an integer basis of the saturated row lattice V intersect Z^n,
with the empty determinant equal to one. Complementary primitive Pluecker
coordinates give det(AA^T)=det(Lambda)^2: the primitive orthogonal lattices
have the same covolume. One proof takes the integer wedge of a primitive row basis: its coordinates have gcd one, and its Hodge dual is the primitive wedge of the orthogonal integer kernel, up to sign. Equal Euclidean wedge norms give the equality. If pi f is nonzero, Cauchy--Binet gives

    1 <= det Gram([A;z^T])
       = det(Lambda)^2 ||pi f||_2^2 / 8^(2m).

Consequently the Gram source floor is valid, and

    det(Lambda) ||f||_2 < 8^m  ==>  f in V.                  (G)

For any independent maximal subset A0 of the original Q rows,
det(Lambda)^2 <= det(A0 A0^T). For a rational source of fixed odd denominator
D the integral floor loses a factor D. A formal 2-adic source does not give
an ordinary integral z or an Archimedean positive Gram determinant.

The growth estimate and scale joins require the following qualifications.

1. For digits through K, use g_j+K <= (g_0+K)r^j, r=9/8, and
   ||f^(n)||_2^2 <= (g_0+K)^2(r^(2n)-1)/17. The expression g_0+1 is
   binary-specific: g_0=1,e_0=7,g_1=2 contradicts that bound for K=7.
2. Meeting every [x,A x) does NOT force consecutive good integers m<m'
   to satisfy m'<A m. The set {2^j} meets every [x,2x), yet m'=2m.
   With n(m)=ceil(A m) this loses the strict stitching overlap. Require
   the actual overlaps, a gap factor A'<A, or n(m)=ceil(A m)+1. The last
   repair works because interval-hitting implies m'<=A m (let x decrease
   to m from above). The all-sufficiently-large-scales corollary is intact.

Corrected consumer: if det(Lambda_(m,ceil(A m))) <= C D^m eventually,
A>1 and D r^A<8, then (G) puts f in V at all large scales on an eternal
source. Consecutive integer scales overlap strictly. The rowspace part of
L11880 stitches a rational digit-difference series, hence eventual periodicity,
contradicting positivity and unbounded divisibility of a period increment.

Uniqueness of a real row-space root requires
pi(r^j)_(j<n) != 0. An affine vector equation can have zero, one, or all real
solutions. No uniqueness assertion is needed or supplied in that generality.

## Fixed-width augmented determinant identity

On the SAME n columns put F_m=(f_(i+j))_(0<=i<=m,j<n) and Z_m=[Q_m;z_m^T].
The native row identity delta^(i)=8 f^(i+1)-9 f^(i) transforms F_m to
[f^(0);Q_m] with determinant 8^m. Passing to [Q_m;z_m] divides the last
row by 8^m after subtracting the integer row combination Q_m^T a.
Consequently their total transformation has determinant of absolute value one,
and

    det Gram(Z_m) = det Gram(F_m).                         (AUG)

This uses all m+1 rows; if dependent both determinants vanish. It does not
replace the saturated row lattice in (G) with an unsaturated one.

The compatible residue representatives obey:

    z_(m+1)=(z_m-sum_(i<=m)c_i delta^(i))/8,
    c_i=(a_i^(m+1)-a_i^m)/8^m in {0,...,7}, a_m^m=0,c_m=7.

For independent augmented rows it gives the exact fixed-width ratio

    det Gram(Z_(m+1))/det Gram(Z_m)
      = dist(delta^(m),span(Q_m,z_m))^2/64.                (INNOV)

Changing n between the Grams invalidates this ratio. Binarity only bounds the
squared distance by n, giving n/64; proportional widths eventually lose this
contraction. Positivity/integrality alone does not force successive augmented
Grams to equal one. The eight-digit originals 1 and 137 check (AUG) and the
octal identity; 20 specified binary originals check (AUG) at their
unchanged sources. None is an affordable long eternal source.

A new arithmetic bound on the original increment Hankel determinants or on
these innovation products could still be useful. The displayed recurrences
alone merely expose the missing bound. No universal impossibility for lattice
methods, and no binary source exclusion in the Gram-rich class, is proved.
