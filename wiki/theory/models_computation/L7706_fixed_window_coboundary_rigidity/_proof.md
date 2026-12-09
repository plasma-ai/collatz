---
name: theory/models_computation/L7706_fixed_window_coboundary_rigidity/_proof
title: "Proof of fixed-window coboundary rigidity"
desc: "Literal integer cylinders force zero cycle sums, and a finite Fourier calculation gives a local coboundary."
tags: []
sources: []
created: 2026-10-27T12:10:11Z
updated: 2026-12-09T08:21:53Z
---

# Proof of fixed-window coboundary rigidity

***

Let b be 2 or 3 and k>=1. For a canonical base-b word of n let

    W_phi(n) = sum of phi over its consecutive length-k windows.

Words shorter than k contribute zero. Arbitrary fixed padding conventions
change this by a uniformly bounded amount. Suppose

    F(n) = W_phi(n) + B(n),  |B(n)| <= C,

where phi is any real weight on the b^k words. B need not be local.
Assume F is weakly nonincreasing on both kinds of halted Collatz edge on
positive ternary units U={n>=1:3 does not divide n}.

**Conclusion 1.** There are a real mu and a function u on words of length
k-1 such that

    phi(d_1...d_k) = mu + u(d_1...d_(k-1)) - u(d_2...d_k).

Consequently F(n)=mu*length_b(n)+O(1) on U, with one uniform O(1).
In fact the weak inequalities for both parity kinds force mu=0.

**Conclusion 2.** F cannot additionally pay a fixed positive amount on
every edge of either parity. No CLT or
normality conjecture is used.

## 1. The finite multiplication graph

The following construction works for coprime integers a,b>=2. Put

    Q=b^k,  N=a*b^(k-1),
    h(x)=phi(floor(Q*x)), 0<=x<1,
    f(x)=h(a*x mod 1)-h(x).

Partition the circle into N half-open intervals I_i=[i/N,(i+1)/N).
The map S(x)=b*x mod 1 sends each I_i onto b successive intervals.
For ell=b*i+t, 0<=t<b, the corresponding branch is

    i -> ell mod N,
    weight f_ell = phi(ell mod Q)-phi(floor(ell/a)).

Its interval has endpoints ell/(a*Q) and (ell+1)/(a*Q).
Thus the stated weight is exactly f on that interval.

The graph is strongly connected: after r steps the possible states from i
are (b^r*i+v) mod N, 0<=v<b^r. Once b^r>=N these include every state.
Every vertex has b incoming and b outgoing arcs, counting multiplicities.
The sum of all arc weights is zero, because each phi value occurs exactly
a times in each of the two terms.

## 2. Literal integer inequalities control every cycle

Here is the needed realization fact. Fix a directed cycle of period p.
Choose a finite graph path starting in a subinterval of [1/b,1) and reaching
that cycle. Such a path exists: a sufficiently small base-b cylinder inside
[1/b,1) maps onto the whole circle after finitely many shifts, after which
strong connectivity supplies the desired entry. The set of real x following
that path and r repetitions of the
cycle contains a nonempty interval of length 1/(N*b^t), where t=rp+O(1).
Endpoints are interpreted one-sidedly if the periodic point is a partition
boundary; an open branch interval, not the boundary point, is used.

Choose a fixed H so that b^H/N exceeds the prescribed integer congruence
modulus plus twice every fixed additive offset in the comparison. With
L=t+H, the interval contains a point n/b^L with n in any prescribed residue
class, and separated from both endpoints by more than the fixed offset
divided by b^L. Increase H once more if necessary to make that separation
strict. The first digit is nonzero, so n is a canonical L-digit integer.
The branch cylinders are nested intervals; this margin keeps every one of
the first t iterates on its prescribed side after replacing a*n by a*n+r0
for a fixed offset r0. Hence

    W_phi(a*n+r0)-W_phi(n) = r*(cycle weight)+O(1),

where the error depends on the fixed path, cycle, k, H and r0, not on r.
The error consists of the initial path, the last H+k digits, and at most
ceil(log_b a)+1 extra leading digits of a*n+r0. These are all bounded in
number. This is ordinary integer realization in a single finite cylinder;
no infinite integer orbit or changing realizer is being asserted.

For b=3, use a=2, offset r0=0 and n=1 mod 3. The actual even edge
2n -> n has two unit endpoints and source >1. Weak descent gives

    W_phi(2n)-W_phi(n) >= -2C.

Therefore no multiplication-graph cycle has negative weight.

For b=2, use a=3, offset r0=2 and n=0 mod 3, n>=1. The actual odd
edge 2n+1 -> 3n+2 has two unit endpoints and source >1. Appending a
binary one changes W_phi(n) by at most one window weight. Weak descent
therefore gives

    W_phi(3n+2)-W_phi(n) <= 2C+max|phi|.

No multiplication-graph cycle has positive weight.

In either case every cycle has weight zero. To see this without a
probabilistic limit theorem, give every arc flow one; this is a strictly
positive circulation of total weight zero. If a cycle had the permitted
strict sign, subtract a sufficiently small positive flow around that cycle.
The residual nonnegative circulation decomposes into directed cycles, all
with that same weak sign. The original circulation would have strict sign,
a contradiction. A finite circulation decomposes by repeatedly subtracting
the minimum flow around an available directed cycle.

Zero cycle sums on a strongly connected graph give a potential G_i with
f_ell=G_i-G_(ell mod N). Define G(x)=G_i on I_i. Then, outside finitely
many partition boundaries,

    h(a*x)-h(x)=G(x)-G(b*x).                         (1)

## 3. Coprimality removes every nonconstant cohomology class

This paragraph provides the all-width argument; a numerical nullspace
calculation is unnecessary. Fourier coefficients use the unit circle.
Since h is constant on intervals of length b^-k,

    hhat(m)=0 whenever m is a nonzero multiple of b^k.

For m!=0 with b not dividing m define the finite sum

    S_h(m)=sum_(j>=0) hhat(b^j*m).

Taking the Fourier coefficient of (1) at b^j*m and summing over j
telescopes on the right to zero: G is a bounded step function, so
Ghat(b^J*m)->0. Coprimality gives

    S_h(m) = [a divides m] * S_h(m/a).              (2)

Repeated division by a ends at an integer not divisible by a. Equation
(2) therefore forces S_h(m)=0 for every m not divisible by b, including
negative m.

For completeness this implies a *local* coboundary, not just a measurable
one. Put mu=int h, h0=h-mu, and let

    P h(x) = (1/b) sum_(d=0..b-1) h((x+d)/b),
    u(x) = -sum_(j=1..k-1) P^j h0(x).

P^k h0=0. The function u depends on only the first k-1 base-b digits.
For r=h0-(u-u composed with S), its Fourier coefficient at m not
divisible by b is S_h(m)=0. At a nonzero multiple of b, direct
cancellation leaves hhat(b^(k-1)*m)=0. Its mean is also zero.
All Fourier coefficients of r vanish. Fourier uniqueness for this step
function can be seen just from the finite discrete Fourier transform on
its b^k equal intervals. Thus h0=u-u composed with S. Reading its
values on those intervals proves Conclusion 1. Telescoping the word sum
leaves mu times its length and two bounded boundary terms.

## 4. Balanced literal parity blocks defeat strict payment

First, the actual chain 2^r -> ... -> 1 forces mu>=0. For odd r>=3,
the unit source 2^r-1 follows r odd steps to 3^r-1, whose word length
exceeds the source length by r*log_b(3/2)+O(1). Weak descent forces
mu<=0. Thus F is bounded on U. The same two kinds of chains already
contradict a fixed positive payment on either parity.

The following balanced-chain argument also proves the required
contradiction directly from the weaker length-plus-boundary conclusion.

For arbitrarily large a choose j=floor(a*log_2(3)); then j>=a and

    1 <= 3^a/2^j < 2,
    a -> infinity,  j-a -> infinity.

Choose any parity word with length j and a odd symbols. Its unique
residue r in [0,2^j) (by the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only) has the literal affine formula

    T^j(2^j*s+r) = 3^a*s+c, 0<=c<3^a.

Choose an integer s>=2 such that x=2^j*s+r is not divisible by three.
All intermediate sources exceed one, since T(m)>=m/2 and x>=2^(j+1).
All states are units once the source is a unit. Put y=T^j(x). Then

    2/3 < y/x < 3.

In particular the endpoint lengths in either fixed base differ by a
uniform constant, while the path contains a odd and j-a even steps.
Conclusion 1 makes F(x)-F(y) uniformly bounded. Paying delta>0 at
every odd step would demand at least delta*a; paying at every even
step would demand at least delta*(j-a). Both tend to infinity. This
proves Conclusion 2.

## Controls and scope

This is an obstruction, not a termination proof. The even multiplication
graph is unchanged for the signed control. In base two the odd image of
\(2n+1\) is \(3n+1\) for the signed map and \(5n+3\) for the quinary map.
Fixed offsets do not change the cycle argument, and the multipliers are
coprime to two. Their literal cycles already obstruct ranks paying either
parity. No sign-specific convergence conclusion follows.

The integer realization in Section 2 tests a universal inequality on one
ordinary positive integer for each finite path. It never identifies those
different integers with one infinite orbit. A maximum over runs is not an
additive window sum; lexicographic coordinates may reset; an automatic
well-founded relation may have ordinal height. None is excluded here.

The [evidence](evidence/_index.md) checks the finite graph indexing and
its exact nullities in the stated small widths.
