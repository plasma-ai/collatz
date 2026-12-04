---
name: theory/g1_tower/L12485_four_head_circuit_grammar/_proof
desc: "Author-recorded proof of the stated claim, with its exact scope."
tags: []
sources: []
created: 2026-10-29T13:30:00Z
updated: 2026-10-29T13:30:00Z
---

# theory/g1_tower/L12485_four_head_circuit_grammar/_proof

***

Use the shortcut map T(x)=x/2 on even inputs and (3x+1)/2 on
odd inputs, starting from one positive ordinary integer n. Write v_t=x_t+1.
A head is time zero or the time immediately after an even input. At head
tau_b write v_(tau_b)=2^d_b m_b with m_b odd, and L_b=d_b+1. Put

    chi(q)=product_p z_p^v_p(q), w=s chi(3/2),
    Q_b=v_(tau_b)(2/3)^tau_b, c_b=w^tau_b chi(Q_b),
    R_(h_J)=sum_(b<J)c_b(1-w^L_b),
    M(P)=integral log(1+|P|^2), m(P)=integral log|P|,
    d(P)=integral log^-|P|.

All circles have normalized Haar measure. Every head, time power and
endpoint belongs to that unchanged source. The complete derivation and
integer-polynomial Jensen argument are in [[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/ledger|the analytic ledger]].

Put u_b=3^d_b m_b. The complete head equation implies
Q_(b+1)/Q_b=(1+1/u_b)/3. After restarting at a head, write
rho_l=2^l(2/3)^(d_1+...+d_l), rho_0=1. The affine forms for Q_i
are, up to a common positive factor, 3^(-i)(u+s_i), with
s_i=sum_(l<i)rho_l. A balanced relation Q_0 Q_(j+k)=Q_k Q_j
therefore gives (c-a)u=a(a+b), where
a=sum_(l<k)rho_l, b=sum_(k<=l<j)rho_l, c=sum_(j<=l<j+k)rho_l.
This is equation (P2); it includes every intervening depth and toll.

On four consecutive heads the primitive exponent vectors with total
degree at most three and balanced head indices are exactly

    (1,-2,1,0), (0,1,-2,1), (1,-1,-1,1),
    (2,-3,0,1), (1,0,-3,2).                               (P4)

This follows by writing the vector as
(A,D-2A,A-2D,D), requiring positive degree at most three, and cancelling
common integer factors. Coefficients on both sides have been cancelled
first; these are equalities of the complete Qs, with no omitted base
prime factor.

The two three-term quadratic vectors give a one-head ratio repetition.
For the other three, put u=u_0, r=2(2/3)^a, t=2(2/3)^b with
a=d_1,b=d_2. The normalized affine offsets at heads 1,2,3 are

    1, 1+r, 1+r+rt.

For the rectangle, (P2) gives

    u=(1+r)/(rt-1).

Positivity requires a+b<=3. Enumerating those ten exact rational cases
leaves only a=b=1,u=3 as an odd integral positive-source value. The
case a=b=0 has u=1 and source zero. For u=3 the possible initial depths
are d_0=0 or 1, giving ordinary originals 2 or 1 respectively.

For the forward cubic Q_0^2 Q_3=Q_1^3 the source equation is

    [r(1+t)-2]u^2-3u-1=0.                                 (P5)

Its positive leading coefficient requires either a=0 with arbitrary b,
or a=1,b in {0,1,2,3}, or a=2,b in {0,1}. The last six cases have
coefficients

    2, 10/9, 14/27, 10/81, 2/3, 2/27

in front of u^2. The only positive integer root is u=3 at a=b=1.
Their discriminants and exact integer roots are checked without floating
point arithmetic in the retained exact evidence.

The unbounded case a=0,b=D is the important repair test. It becomes

    2^(D+2)u^2=3^D(3u+1).                                 (P6)

As a real equation its positive root tends to infinity with D. It is
therefore a counterexample to extending the quadratic argument by
asserting a nonzero uniform limiting coefficient. But for an integer
root, 3 does not divide 3u+1, so D=2v_3(u). Write D=2h and
u=3^h v with 3 not dividing v. Equation (P6) gives

    2^(2h+2)v^2=3^(h+1)v+1.

It follows that v divides one, hence v=1. Thus

    4^(h+1)=3^(h+1)+1.

This holds only at h=0: for h>=1 the left side is strictly greater.
The remaining u=1 gives source zero. This excludes the entire unbounded
face by integrality, not by a finite search through large D. It is an
example of a higher-multiplicity source constraint that survives the
finite-word scope objection and really does rule out positive originals
for its prescribed local grammar.

The reflected cubic Q_0 Q_3^2=Q_2^3 has equation, with p=1+r,c=rt,

    (2c-p)u^2+(c^2+2cp-2p^2)u-p^3=0.                     (P7)

If 2c<=p every coefficient shown is nonpositive and the constant is
negative. Otherwise the complete finite list is

    a=0,b=0,1,2; a=1,b=0,1,2; a=2,b=0,1;
    a=3,b=0; a=4,b=0.

Exact discriminants again leave u=3 at a=b=1, and u=1 at a=b=0.
For example the former polynomial has coefficients
11/9,46/81,-343/27. All coefficients and roots for the ten cases are in
the exact evidence ledger; the bounds on a,b follow directly from
t>(1+r)/(2r), r<=2, t<=2.

Consequently the three relations involving both ends of these four heads
occur at positive ordinary originals only 1 and 2. Including the shifted
one-head repetition in (P4) also permits original 4, whose next head is
the ordinary source 2. To see completeness for this last assertion, a
fixed even label must solve

    3^a(u+1)=2^(a+1)u.

Positive u>=3 forces a=1,u=3. Its positive integral predecessor at the
previous even input is either 3 or 5, giving originals 1,2,4 after the
possible initial odd run. Thus every relation in (P4) forces a bounded
positive ordinary orbit. This is a local grammar theorem, not L527.
