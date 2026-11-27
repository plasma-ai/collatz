---
name: theory/g1_tower/L3717_ordered_character_corrections/arithmetic_consumer
desc: Separated integer Hankel minors and fixed-source periodic-window divisibility give an explicit growing complete-energy threshold, including the switching parity bit.
tags: []
sources: []
created: 2026-10-27T13:24:00Z
updated: 2026-10-27T20:08:25Z
---

# theory/g1_tower/L3717_ordered_character_corrections/arithmetic_consumer

This is an author-derived proof, without independent verification. It supplies
a quantitative consumer for the
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/_index|ordinary-source H1 sketch]],
not its missing upper estimate. The bounded-energy consumers in
[[theory/g1_tower/L3710_depth_multiplier_criterion/_index|L3710]] and
[[theory/g1_tower/L3712_shared_character_consumers/_index|L3712]]
provide the corresponding rationality interfaces. The estimate below is
proved directly, retaining the fixed source throughout.

## Separated nonzero minors cost complete energy

Let f_t(u) be integer polynomials and F_N=sum_(t<N) s^t f_t(u). Let h
be time-Hardy with parameter coefficients, g=h F_N, and

    E=||h||^2+||g||^2,       integral log|h_0| >= 0.

All circle measures are normalized. The assertion includes bidisk
polynomials with h(0,0)=1, since spatial Jensen gives the displayed
logarithmic normalization. It also includes the stronger condition h_0=1.
Suppose 1<=k_1<...<k_J, k_(j+1)>=2k_j, 2k_J-2<N, and

    Delta_(k_j)(u)=det(f_(i+l)(u))_(0<=i,l<k_j)

is not the zero polynomial for every j. Then

    J <= 4 E^2.                                               (1)

Here the square is the square of the complete energy, not of one norm.

For a coefficient sequence b, let

    A_k(b)=sum_(r<2k-1) m_k(r)||b_r||_2^2,
    m_k(r)=#{(i,l): 0<=i,l<k, i+l=r}.

The filtered-Hankel identity, with algebraic transposes, is

    D_k=T_h H_f T_h^T
       =H_g T_h^T-H_h T_g^T+h_col g_col^T.

It uses only product coefficients through time 2k-2, so it is valid for
g=h F_N under the stated cut condition. The nuclear norm satisfies

    delta_k=(1/k) integral ||D_k||_*
      <= ||h|| sqrt(A_k(g)/k)+||g|| sqrt(A_k(h)/k)
                                      +||h||||g||/k.           (2)

Indeed integral ||T_b||_HS^2<=k||b||^2, and the product nuclear
norm is bounded by the product of Hilbert--Schmidt norms, followed by
Cauchy--Schwarz in the circle parameter. The rank-one term has integrated
norm at most ||h||||g||.

If Delta_k is nonzero, det D_k=h_0^(2k) Delta_k. The logarithmic mean
of a nonzero integer polynomial is nonnegative, by its root factorization
and Jensen. Arithmetic--geometric mean of the singular values, then
parameter Jensen, gives

    0 <= 2 integral log|h_0|+(1/k) integral log|Delta_k|
      <= log delta_k.

Thus delta_k>=1 for every selected minor. For each fixed coefficient
index r, the separated sizes satisfy

    sum_j m_(k_j)(r)/k_j <= 2.                                (3)

To see this, set z=r+1. Terms with k<=z/2 vanish. If the first remaining
k lies between z/2 and z, its contribution is 2-z/k, and the subsequent
geometric tail is at most z/k. If the first k>=z, the entire tail is at
most 2z/k<=2. Also sum_j k_j^(-2)<=4/3. Squaring (2) by the
three-term Cauchy inequality and summing therefore gives

    J <= sum_j delta_(k_j)^2
      <= 16 ||h||^2 ||g||^2 <= 4 E^2,

which proves (1). Every coefficient of g remains charged in E.

## A long gap between minors forces periodic parity

Fix an odd integer a>=3, c in {-1,1}, and a positive integer source n
whose shortcut orbit stays positive. Set

    A=ceil(log_2 a),       H=ceil(log_2(n+1)),
    B(r)=H+(2A+1)2^r+1.                                      (4)

Use either f_t(u)=u^x_t, or the nonnegative depth marking
f_t(u)=u^d_t with d_t=0 exactly on even states. The usual depth
d_t=v2((a-2)x_t+c) has this property when its argument is positive;
the signed fixed state with zero argument is already a bounded orbit.

If Delta_r is nonzero and Delta_(r+1),...,Delta_L vanish identically
for L>=B(r), then the actual orbit is bounded. In fact it enters a
cycle by time at most 2^r, with a period at most 2^r.

First solve over Q(u)

    f_(i+r)=sum_(j<r) q_j f_(i+j)        (0<=i<r).

Let e_i be the residual for arbitrary i. If its first nonzero value were
e_l with l<L, then l>=r. In the leading Hankel matrix of size l+1,
simultaneously replace each original column C_j, j>=r, by

    C_j-sum_(k<r) q_k C_(j-r+k).

The operation is unit triangular. Its upper-right block is zero; its
upper-left determinant is Delta_r. The lower-right block is zero before
its antidiagonal and equal to e_l on that antidiagonal. The determinant
is a sign times Delta_r e_l^(l-r+1), contradicting Delta_(l+1)=0.
Consequently e_i=0 for i<L, giving a finite rational recurrence through
time L+r-1.

Write this as Q(s,u)F(s,u)=P(s,u)+O(s^(L+r)), with deg_s Q<=r
and deg_s P<r, after clearing coefficient denominators. In the original
graph specialize u=-1; in the depth graph specialize u=0. Before doing
so, divide Q and P by the maximal common power of u+1 or u,
respectively, appearing in all coefficients of Q. That power also divides
P, since the f_t are polynomials. The specialized Q is nonzero.
Remove its initial power of s; the specialized P has the same initial
factor by the finite identity. Thus the parity sequence, encoded as +/-1
or as its even indicator, obeys a deterministic recurrence of order at
most r for every time r<=t<L.

There are at most 2^r possible r-tuples. Since L>=r+2^r, two of the
tuples starting at positions 0,...,2^r coincide. The finite recurrence
propagates the equality, so the parity word on [i,L) is p-periodic for
some 0<=i<2^r and 1<=p<=2^r.

For completeness, a periodic parity window of length ell at time i
has a rational two-adic periodic source xi=C_pi/(2^p-a^o). The
denominator is odd. Uniqueness of the compatible source residue for any
finite parity word follows by lifting its source one binary digit at a
time. Therefore

    2^ell divides D=(2^p-a^o)x_i-C_pi.                        (5)

If D=0 the actual p-step affine map fixes x_i, so the orbit is periodic
from i. Otherwise the elementary toll bound |C_pi|<=a^p and positivity
give

    ell <= log_2|D| <= (A+1)p+log_2(x_i+1).

Both branches satisfy x_(t+1)+1 <= (a/2)(x_t+1), since c+2<=a.
Hence

    ell <= H+(A-1)i+(A+1)p.                                 (6)

For ell=L-i, this implies

    L <= H+A i+(A+1)p <= H+(2A+1)2^r < B(r),

a contradiction. Thus D=0, proving the assertion. This is where one
positive ordinary integer, rather than moving finite realizers, enters.

## An explicit growth-rate consumer

Define the integer ladder

    U_1=1,       U_(j+1)=B(2U_j),
    J_n,a(N)=max({j>=1: 2U_j-2<N} union {0}).                  (7)

This increases without bound but at an inverse-tower rate. No claim of a
useful small cutoff is intended.

On an unbounded actual orbit, Delta_1=f_0 is nonzero. Given a selected
nonzero minor at size r, there must be another nonzero minor at a size
in [2r,B(2r)]. Otherwise let R be the largest nonzero size below 2r;
R>=r. All minors R+1 through B(2r) would vanish and B(2r)>=B(R),
so the preceding argument would force a cycle. Induction therefore
provides separated nonzero sizes r_j<=U_j. Applying (1) yields, for
every admissible multiplier at a cut N,

    E_N >= (1/2) sqrt(J_n,a(N)).                             (8)

Let M_N=integral log(1+|F_N|^2). At each spatial parameter take the
time outer factor G_u with |G_u|^2=1+|F_N|^2. The time-Hardy function

    h(s,u)=exp(M_N/2)/G_u(s)

has finite norms, integral log|h_0|=0, and complete energy exp(M_N).
Using it in (8) gives, whenever J_n,a(N)>0,

    M_N >= (1/2)log J_n,a(N)-log 2.                          (9)

Consequently any of the following cofinal bounds on one actual source
forces boundedness:

- complete normalized energies E_N=o(sqrt(J_n,a(N)));
- for example, E_N=O(J_n,a(N)^(1/3));
- logarithmic masses M_N <= (1/2-epsilon)log J_n,a(N)+O(1)
  for some fixed epsilon>0.

Bounded orbits admit their usual constant-energy periodic multiplier and
satisfy these conditions. Thus these are whole-target consumers, not
strictly weaker keystones. They allow unbounded numerical thresholds,
unlike the consumer for unrestricted parity words. The source bitlength
H is fixed throughout (7); substituting a growing realizer bitlength does
not yield the same conclusion.

The argument retains a and the toll sign and is consistent with all
positive signed and quinary cycles. It supplies no factor distinguishing
three from five, and no H1 upper bound of any of these rates. The missing
source-dependent estimate remains the open link of the ordinary-source H1 sketch.

The [switching ladder comparison](switching_ladder.md) gives the
distinct-prefix form for switching marks, a sharper cutoff, and an
explicit loss of at most one ladder level relative to the exponent
graph. It retains the same asymptotic supplier threshold.

## Common-character and switching extension

For the Bohr graph `B_N=sum s^t chi((a-2)x_t+c)`, each finite Hankel
determinant is an integer Laurent polynomial in finitely many prime
parameters. Clear its monomial and iterate one-variable Jensen on leading
coefficients to obtain nonnegative logarithmic mean. Place every prefix
on the same product torus over all primes. The filtered-Hankel proof of
(1) is dimension-free and applies verbatim. It accepts the logarithmic
normalization of the [ordered cone](_proof.md).

For the ternary mark `chi(x_t+1)`, specializing every odd prime to one
gives the depth mark `u_2^d_t`. Every nonzero depth minor is consequently
a nonzero Bohr minor. This is only a nonvanishing argument; it does not
compare Haar norms with a measure-zero slice. The ladder in (7) therefore
applies to the Bohr graph.

For switching marks `z_t=(a-2)x_t+c` at odd states and `(a-2)x_t` at
even states, suppose the marks stay positive. Put `k_t=v2(z_t)>=1`.
When `k_t>1`, the next state has the same parity and `k_(t+1)=k_t-1`;
when `k_t=1`, parity switches. Indeed, for odd x,
`(a-2)x+c` differs from `ax+c` by `2x`, which is two modulo four.
Thus `k_t>1` means the next state is odd and `z_(t+1)=a z_t/2`;
`k_t=1` means it is even and `z_(t+1)=a z_t/2-c`. For even x,
`k_t=v2(x)`: if greater than one, the next state is even and
`z_(t+1)=z_t/2`; if equal to one, it is odd and
`z_(t+1)=z_t/2+c`. In each same-parity case the valuation drops by
one, and in each switched case the new positive mark is even.

Divide every graph coefficient by `u_2`, specialize odd primes to one,
and then specialize `u_2=0`. The coefficient becomes `e_t=1_(k_t=1)`.
Its original parity satisfies `epsilon_(t+1)=epsilon_t XOR e_t`. In the
finite recurrence extraction, before each parameter specialization divide
the common maximal power of the parameter minus its target from all
coefficients of Q and P. The finite product identity justifies the
division and leaves a nonzero specialized denominator. This gives a
binary recurrence of order at most r. Its r-bit state and the current
parity have at most `2^(r+1)` possibilities. One extra parity bit is
necessary; the binary sequence e alone need not have the original period.

The repeated combined state yields a periodic parity window, to which (6)
applies. Thus a safe switching replacement for (4) is

    B_sw(r)=H+(2A+1)2^(r+1)+1.

Using `U_1=1`, `U_(j+1)=B_sw(2U_j)` defines `J_sw(N)` and proves
`E_N>=(1/2)sqrt(J_sw(N))` on an unbounded ordinary source, exactly as
in (7)--(8). The signed fixed state with zero mark is bounded and is
handled directly. Positive signed and quinary cycles admit their periodic
multipliers, so this consumer is consistent with both controls. It does
not provide a ternary H1 supplier.
