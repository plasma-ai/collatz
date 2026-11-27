---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/pricing
desc: "Exact contact price geometry, symmetric-power composition, weighted original-prefix costs and zero-pivot recovery with the cofinal norm estimate open."
tags: []
sources: []
created: 2026-10-28T06:19:35Z
updated: 2026-10-28T06:19:35Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/pricing

***

## The original-bank norm constraint

At a normal contact order n, put z=2/3 and
F_k=sum_(j<=k)f_j z^j. In the weighted coefficient plane K, image
coordinates satisfy u=<x,1>, v=<x,Ft>, with Ft_i=F_(n-i).
Let pi be the orthogonal projection onto K and M the image Gram
matrix. The dual norm of evaluation at the fixed bank Y is

    proj=||pi(Y*1+Ft)||.

Set delta=1/||pi 1||, Ystar=-<pi 1,pi Ft>/||pi 1||^2 and
d=dist(pi Ft,R*pi 1). Image injectivity makes both projected
directions independent. Orthogonal decomposition gives exactly

    proj^2=(Y-Ystar)^2/delta^2+d^2,
    delta^2=det(M)/M22, Ystar=M12/M22, d^2=1/M22.

[[theory/g1_tower/L3890_contact_content_split/_index|The complete root/value geometry]]
gives h=g/proj=A/rho and

    h<=nu<=sqrt(h^2+rho^2/4).

At an actual source g>=2^E, E=2n+J_(n-1), and
proj<=sqrt(n+1)(Y+S_n). Therefore a cofinal upper rate
nu<=3^n 2^J 2^(2n/5+o(n)) would imply

    Y+S_n >= 2^((2-log2(3)-2/5)n-o(n))/sqrt(n+1).

This is the existing integer floor read backwards, not a separate
supplier. A bank-free sufficient condition is the same upper bound
on the second Gauss minimum: at most one of two independent vectors
can be a bank root. Two short independent vectors are not necessary
for one short nonroot.

## Shear is an actual part of the minimum

A/rho<=B does not imply nu<=B. In a root/value basis r,z take

    ||r||^2=10000, <r,z>=10000/3, ||z||^2=10000/9+1,
    r(Y)=0, z(Y)=1.

Then A=100, rho=100, h=1 and nu=3, attained by 3z-r.
Values one and two have a root-direction error at least 100/3;
absolute values at least three have transverse length at least three.
Thus B=2 passes the area/root test and fails the nonroot test.
An integral change of coordinates realizes this on Z^2 with bank Y=1.
It is a geometric counterexample, not an orbit source.

If the root is a shortest lattice vector, Gauss reduction instead gives
h<=nu<=(2/sqrt(3))h. Equality nu=h is still not forced: root (2,0)
and second vector (1,2), with value the second coordinate, give h=2
and nu=sqrt(5).

Finite similarity of areas across several words cannot prove that
arithmetic is irrelevant. The full determinant, odd divisor, root,
projection and shear remain correlated. A source-conditioned joint
estimate is still a possible route to the contradiction.

## Powers of one saturated image

[[theory/g1_tower/L3896_saturated_symmetric_powers/_index|L3896 gives the all-order symmetric-power comparison]]:
the induced polynomial lattice has power-of-two index, its value ideal
is g^e Z, and h<=mu_e<=nu. If the bank root is shortest, mu_e and nu
differ by at most the fixed factor 2/sqrt(3), independently of degree.
No cofinal shortest-root assumption has been established for actual H1.
The result concerns one original image and its metric, not all positive
polynomial certificates.

A useful companion calculation is content(AU^e+BV^e) | e det(U,V)
for primitive integer linear forms U,V and coprime positive A,B.
After homogenizing, the integer directional derivative annihilating
U sends V to plus or minus det(U,V); primitivity of V^(e-1) gives
divisibility by eB det(U,V). Interchange U,V and use gcd(A,B)=1.
For primitive forms obtained from a basis of a power-of-two-index
lattice, the determinant is a power of two. In degree two no odd
content is created. If U(Y)=0 and Q=primitive(AU^2+BV^2), then

    (v2(Q(Y))-log2||Q||_1)/2
      <=v2(V(Y))-log2||V||_1+1/2.

Indeed the raw leading and constant coefficients contribute at least
B||V||_1^2/2. Binary content cancels from the ratio, and
v2(B)<=log2(B). This statement is restricted to the stated root-aligned
pair, not to arbitrary weighted prefix forms.

## One complete weighted-prefix comparison

The exact original odd bank and prefix data are

    M0=162657483236542321863490658886224282742037,
    d0=24, Y0=2^24 M0, original seed=Y0-1,
    N=(0,44,89,135), S=(0,29,59,90),
    B=(0,531441,118768198075142842665,
       73688902321806947242163157824562147).

The ordinary source is generated from that seed through every required
contact coefficient. No continuation is substituted after the displayed
prefix. Put U_i=(3^S_i X+B_i)/g_i, g_i=gcd(3^S_i,B_i).
The complete identities checked are U_i(M0)=2^N_i n_i with n_i
positive odd, and F_(S_i)=2^24 B_i/3^S_i.

For U=U_2,V=U_3,A=6287460002233878942647, the full content of
AU^2+V^2 is t=16*3^47. Its primitive numerator G has value valuation
174 at M0. The full four-pole reciprocal clearing uses poles B_i/3^S_i,
the lcm of all rational residue denominators, then the gcd of every
cleared residue. The maximum primitive residue has 192 bits. The exact
ratio and reciprocal image are recomputed by the evidence; polynomial
height and reciprocal coefficient height are separate quantities.

In the original chart define H(X)=2^48 G(X/2^24). It is primitive and
v2(H(Y0))=222. Write L_i(X)=a_i X+2^24 b_i if U_i=a_i X+b_i.
For their unique rational contact lifts x_2,x_3, the symmetric lift is

    T=(A x_2 tensor x_2+x_3 tensor x_3)/t,
    ||T||^2=(A^2||x_2||^4+2A<x_2,x_3>^2+||x_3||^4)/t^2.

For the image Hermite basis (alpha X+beta,gamma), the coefficients
of H=h2 X^2+h1 X+h0 in its symmetric square are

    a2=h2/alpha^2,
    a1=(h1-2a2 alpha beta)/(alpha gamma),
    a0=(h0-a2 beta^2-a1 beta gamma)/gamma^2.

Their denominator lcm D is the least positive multiplier placing H in
the complete induced lattice. It is a power of two. DH has uniform
precision 2E; H has guaranteed precision 2E-v2(D). Exact source
precision may be larger and is kept separately.

| n | E | v2(D) | guaranteed precision of H | exact precision |
| --- | --- | --- | --- | --- |
| 54 | 122 | 50 | 194 | 222 |
| 55 | 126 | 54 | 198 | 222 |
| 56 | 130 | 126 | 134 | 222 |
| 57 | 132 | 134 | 130 | 222 |

The full affine contraction at the same bank is

    R_Y(X)=(2h2 Y+h1)X+(h1 Y+2h0), R_Y(Y)=2H(Y)>0.

Its coefficient content is 2^110 here, so the primitive value has
valuation 113, not 222. For an affine direction (u,v), its least
positive multiplier into the Hermite image is

    m1=alpha/gcd(alpha,u),
    m=m1*gamma/gcd(gamma,m1*v-(m1*u/alpha)*beta).

Those ray multipliers have valuations 23,25,61,65 at the four cuts.
Every fully lifted affine rate exceeds 2/5. This verifies a failure
of this contraction at full cost; it does not rule out the direct
positive polynomial consumer.

The retained finite repair considers 0<=L<=47, 1<=B<=32, and the
least positive A with A=-b_3^2 b_2^(-2)B modulo 3^L and gcd(A,B)=1.
Its complete content and both lift costs are computed. The best
affine pair in this specified set is
(L,A,B)=(46,4243544486961185663216,19); the best tensor pair is
(46,4848485652211891425448,5). At each of the four cuts both best
rates still exceed 2/5. For the tensor the rate uses

    (log2||D T||/2-n log2(3)-J_(n-1))/n.

This is a bounded set of competitors, not an all-weight optimum.
The missing contact link is a simultaneous cofinal estimate of
precision, complete content, binary membership and the full lift.

## Zero-pivot recovery with its cost still open

Let T be the reversed Hankel matrix at any normal cut, including one
with f_n=0. Set T(t)=T+tI. Every leading principal determinant is
monic in t, so elimination works over Q(t). Since det T!=0,

    T(t)^(-1)=adj(T(t))/det(T(t))

is regular at t=0 and specializes to the original inverse. Numerator
degree is at most n-1 and denominator degree at most n. Cancel the
rational expressions before specialization. This is exact coverage
of zero central pivots, not a replacement source or cheap inverse bound.

A legal word has f=(0,0,1,0,0,2) through index five. At n=3,
T has rows (0,1,0), (0,0,1), (2,0,0), with T^3=2I, f_n=0, and

    (T+tI)^(-1)=(t^2 I-tT+T^2)/(t^3+2).

A prescribed filtered base may still be identically singular. Falling
back to full regularized elimination loses the small-boundary advantage.
For max|T_ij|<=F and F>=1, the coarse inverse Frobenius bound is
n*(n-1)^((n-1)/2)*F^(n-1)/|det T| for n>=2. It supplies no useful
normalized rate. Cofinal cheap filtered recovery remains open.

## Executed first tests and their exact limits

A retained growing-depth word has O^(4+floor(log2 j)) followed by
one E for j=1 and two E for j>1. Its finite normal orders in 20<=n<=60
are exactly 29,...,39, and all satisfy the second-minimum target by

    (lambda_2^2)^5 < 3^(10n)*2^(10J+4n).

The deposit cap 2^(m+J+e)<=4*3^m bounds each weighted deposit by four.
The fixed two-even continuation has summable real source. In the
peak-envelope criterion of
[[theory/g1_tower/L3893_formal_inverse_growth/_index|the formal H1 calibration]],
clearance 3d_(j+1)-2e_j>=d_j tends to infinity; a depth-at-most-V
position is overtaken once this exceeds 5V. This is a formal-word
construction, not one positive integer realizing all its prefixes.
Its finite passing cuts neither refute nor prove a cofinal supplier.

Twenty deterministic capped critical random words were tested at n=30.
Their finite second minima pass the same target. There is no tail-law
theorem or argument excluding every exceptional integer seed.

The real least-squares bank Ystar is distinct from the positive bank
on tested cuts. This does not refute convergence to that bank on a
hypothetical actual H1 source. Cyclic controls have no cofinal normal
orders. Finite odd-shift covariance Ystar(shift w)=(3/2)Ystar(w) fails
on the alternating word at n=20, by exact unequal fractions.
An even shift does satisfy Ystar_shift=(Ystar+eta)/2 at every normal
order: f=eta+2f_shift leaves the kernel unchanged and sends Ft to
(Ft-eta*1)/2. The negative real source sum obeys the same covariance,
so this identity does not identify an integer bank. If S_infinity
exists, the valid residual bound is

    |Ystar+S_infinity| <= delta*||pi(Ft-S_infinity*1)||.

Controlling that right side is a missing convergence input.

Projection, symmetric-power and local-content checks include the signed
and quinary charts.
Five retains Y=3x+1; its final linear floor has 2-log2(5)<0. The
positive-three contradiction uses 3^5<2^8 and the one-integer source
price, not a density or a family of realizers. The different original
polynomial families and Delta(s)=9(s-7)/4096 keep their separate scopes.
The source root M=1,Y=8,s=7 remains unchanged.
