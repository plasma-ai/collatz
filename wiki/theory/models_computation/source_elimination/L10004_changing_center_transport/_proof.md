---
name: theory/models_computation/source_elimination/L10004_changing_center_transport/_proof
desc: "A finite floor crossing gives positive carry within O(b log A), using bounded rational heights throughout that native phase; successor-center bounds keep the original exponent."
tags: []
sources: []
created: "2026-10-28T10:00:00Z"
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/source_elimination/L10004_changing_center_transport/_proof

***

## Rational separation with all hypotheses retained

Let z=P/Q be a nonzero rational 2-adic unit in lowest terms and let
A>=3 be an integer with z!=3^A. Put H(z)=max(|P|,Q).
Yu (1999), Theorem 1 gives

    v2(3^A/z-1) < C_Y log3 max(log H(z),log2) log A,
    C_Y < 1.1*10^9.                                      (1)

Here use K=Q(zeta_3), d=2 and the inert prime 2O_K, with ramification
index 1 and residue degree 2. The parameters of its displays
(1.2), (1.4), (1.6), (1.9), (1.10) are q=3, u=1, kappa=2,
theta=2, n=2, omega_3(2)=1, alpha_1=3, alpha_2=z,
b_1=A, b_2=-1 and B=A. Both inputs have prime valuation zero,
and the form is nonzero by hypothesis. There is no
multiplicative-independence hypothesis. A negative z is also allowed.
The modified heights are log3 and max(log H(z),log2).

The constant in the printed theorem is bounded by

    29*(1/9)*(128e)^2*81*16*(4+log6)/(2log2)^3 < 1.1*10^9.

The bare e is Euler's number. The rational upper and lower bounds used
to check this inequality are retained in the evidence of
[[theory/models_computation/source_elimination/L10000_center_family_shadow_bound/_index|L10000, which gives the same specialization for the initial family]].
This proof uses the published theorem as an external premise; its full
proof has not been independently re-derived here.
Set D(A)=2^31 log A. The strict inequality
1.1*10^9*(10987/10000)^2<2^31, with log3<10987/10000,
absorbs two factors of log3 below.

## The negative-carry phase after crossing

Since A=2 modulo 4, Y=3^A is 9 modulo 16 and x0 has four initial
O letters. Subject to these letters, S_t<=(2^t-16)/81 for t>=4;
taking only E maximizes each later summand. Consequently b>=10.
The first floor crossing is an E, since an O multiplies a negative
w=1+c/2^t by 3/2 and cannot make it positive. Thus c_b<0.
Constants are odd from clock 1 onward, so the floor inequality at b
is strict and

    w_b>=2^(-b)>0.

While c remains negative, 0<w<1. The O law is w->3w/2 and the
E law is w->(w+1)/2>=w. If q=o_t-o_b counts later O letters,
(3/2)^q<2^b. Since 3^7>2^11,

    q<7b/4.                                             (2)

A positive integer orbit cannot have finitely many remaining O
letters: an all-E tail would divide a fixed positive integer by
arbitrarily large powers of 2. Infinitely many O letters contradict
(2). Therefore c eventually becomes positive, proving existence of tau.

Until then an E leaves c fixed and an O which leaves c negative
satisfies |c_(t+1)|<3|c_t|. Hence

    |c_t|<=|c_b|*3^q<2^b*3^q<3^(b+q),
    o_t<=b+q<11b/4<3b.

The positive rational unit z_t=-c_t/3^(o_t) therefore has
H(z_t)<3^(3b), independently of the elapsed number of E letters.
At an odd checkpoint while c_t<0,

    3^A/z_t-1=2^t*x_t/(-c_t),

which is nonzero because x_t>0, and has valuation exactly t because
x_t and c_t are odd. Apply (1) to obtain t<3D(A)b. The O which
first makes c positive occurs at t=tau-1, proving the claimed bound.

If an O at t leaves c negative, then 2^t<3|c_t|. With (2) and
3^5<2^8 this gives

    t<b+(q+1)log2(3)<(19b+8)/5<4b,

because b>=10. This proves the late-O assertion. Finally
C=3c_(tau-1)+2^(tau-1) is positive and below 2^(tau-1).

## Actual successor centers, with the unchanged exponent

For every t, triangle inequality in the affine recurrence gives
|c_t|<=11*3^t-2^t. At s>=1 the constants are odd. Thus the
rationals

    z_O=-(c_s+2^s)/3^(o_s),   z_E=-c_s/3^(o_s)

are nonzero units of height at most 11*3^s. The length k of a
complete native O run is v2(x_s+1); for an E run it is v2(x_s).
The corresponding form in (1) has valuation s+k, and is nonzero
because x_s+1>0 or x_s>0. Thus

    s+k<D(A)(s+3).                                      (3)

At an actual odd checkpoint s>=1, let k be its complete odd-run
length and put r_k=-(3^k-2^k)/(3^k-2^(k+1)). This center has native
word (O^kE) repeated. The k=1 center is 1; if x_s=1 then the
original has already arrived home. Otherwise define the pullback

    z_(s,k)=(2^s*r_k-c_s)/3^(o_s).

This is a nonzero rational unit with H(z_(s,k))<=11*3^(s+k).
Indeed the unreduced numerator is
-2^s*(3^k-2^k)-(3^k-2^(k+1))*c_s. Its absolute value is at most
3^k*(2^s+|c_s|)<=11*3^(s+k), and the denominator has magnitude
at most 3^(s+k). Its numerator is odd.

If e is the absolute exit clock from this actual shadow, parity-vector
bijectivity (the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only) and (1) give

    e=v2(3^A/z_(s,k)-1)
      <D(A)(s+k+3)<D(A)^2(s+3)+3D(A).                    (4)

At the exit take the first actual odd point s'. If the exit is even,
use (3) for that E run. A coarse bound is
s'+4<2D(A)^3(s+4). This controls every fixed finite number of
changes. It is increasing, not a decreasing bank; no uniform bound
on the number of changes follows. The first center at s=0 is
handled separately by L10000.

## Original price, controls and the remaining gap

For an L5511 original, if tau<N-1 then the positive integer C has
rho(C)<=C+1<R, since R>2^(N-1). This is affordability only. The
positive original with C=109 in L10002 has no grammar capture at
that time, by L10003. A hypothetical bound 2^b<=A^32 would imply
tau<2^39*(log A)^2+1<N/70 for A>=2^60; the evidence checks
the endpoint and derivative inequalities. That hypothesis remains open.

For native 3x-1 the cycle through 5, written with Y=9,c0=-4, keeps
c negative forever. Its O law is w->3w/2-1, so the sign used above
does not survive this control. For native 5x+1 the positive cycle
through 13, written with Y=25,c0=-12, first has positive c at
clock 190. Positive carry is therefore compatible with nontrivial
positive cycles. Neither control licenses a universal payment conclusion.

After c becomes positive, w>1 and an E decreases w. The odd-count
bound (2) no longer follows. Extending the height argument past tau,
or deriving grammar capture from affordability of C, is unproved.
