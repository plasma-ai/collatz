---
name: theory/models_computation/sparse_transport/L8064_balanced_pair_finite_height_bound/_proof
title: "L8064: Arbitrary balanced pairs have a finite-height quadratic-log bound \u2014 proof"
desc: "The binary alphabet gives a nonvanishing and finite-recurrence certificate, yielding a stopped cost bound through an explicit source-height ceiling."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T15:40:31Z
---

# L8064: Arbitrary balanced pairs have a finite-height quadratic-log bound — proof

***

[[theory/models_computation/sparse_transport/L8060_mixed_renewal_source_diagonal/_index|L8060 supplies the exact A phases and original-weight diagonal]]; [[theory/models_computation/sparse_transport/L8061_marked_progression_full_transport/_index|L8061 supplies P*, the section height bound and the full-source comparison]].

Keep P*, its initial r0=9 phase, and the
actual A returns. At later sections z=8^r u use

    G_r(z) = (3^(2r+1) z + 2^(3r))/2^(3r+3).

Group two phases in either order (10,9) or (9,10). Put

    A=3^40=12157665459056928801,
    B=2^63=9223372036854775808,
    d=3^19=1162261467,
    c_0=8d+2^33=17888026328,
    q=B/A.

Both orders have multiplier A/B. At a pair boundary write z=2^27 y.
If epsilon=0 denotes (10,9), and epsilon=1 denotes (9,10), direct
composition gives the single equation

    B y_(i+1)=A y_i+c_0+d epsilon_i.              (12.1)

All these y are positive integers as long as the next pair starts at reserve
9 or 10. In the precision calculation, a successful pair includes this
admissible endpoint. A pair ending outside that set is charged to the final
possibly incomplete pair, even if both of its phases have finished; its
cost is still at most 21 states. Conversely, the complete original constructor realizes every
finite binary word, with all intervening literal guards, by taking the
reserves [9], followed by its ordered pairs, followed by a terminal reserve
9. This last reserve is a finite witness condition, not a restriction on an
unspecified infinite tail. Its full original progression has modulus

    Delta_L=3*2^(146+63L).                         (12.2)

The initial P* source still has weight alpha_n=4/R^2. In particular the
binary choice has not changed source measure or discarded a least atom.

For L successful pairs let F_L(X)=sum_(i<L) epsilon_i X^i. Summing (12.1)
gives

    beta(y)=-A[(A-B)y+c_0]/[d(A-B)],
    F_L(q)-beta(y_0)
       =(A/d) q^L [y_L+c_0/(A-B)].               (12.3)

The denominators on the right, apart from the displayed power of q, are
odd. Hence its 2-adic valuation is at least 63L. If an actual positive
integer followed pairs forever, its binary series F would satisfy

    F(q)=beta(y_0)<0 in Q_2.                     (12.4)

This does not identify its real and 2-adic sums: the real binary series is
nonnegative, whereas (12.4) is a possible rational 2-adic value whose
exclusion is the problem. The initial marker and companion remain those
of P*. Using L8061's section-height formula, z_0+2<n+8, and the unreduced fraction

    beta(y)=-3^21[(A-B)y+c_0]/(A-B),

its rational height K=max(|numerator|,denominator) satisfies the convenient
bound

    K<2^102 R.                                   (12.5)

Indeed 3^21<2^34, A-B<2^64, c_0<2^35, so K<2^98(y+1);
y+1<=z_0+1<n+7<=7R. Reducing the fraction only improves this bound.

Standing: (12.1)--(12.5) are proved for the complete original sources.
They reduce the varying binary pair problem to a concrete arithmetic
selector. They do not make every mixed continuation pair-balanced.

## A uniform finite-height selector with effective lifetime

The short-form construction can be re-derived without a source theorem.
For r>=1 set D=2r, J=3r+1, H=4r+3, and

    S_r=(2r+1)(2r+2)(4r+3).

For every binary prefix of length at least J there are integer polynomials
P,Q, Q nonzero, of degree at most D, such that

    Q F-P=O(X^J),
    ||Q||_1 <= (2r+1)(4r+3),
    ||P||_1+||Q||_1 <= S_r.                       (13.1)

Here the order condition uses just the given prefix. To prove it, send each
vector in {0,...,H}^(D+1) to its r convolution coefficients at indices
D+1,...,D+r. There are at most [(D+1)H+1]^r<=H^(2r)
possible outputs and more input vectors. The difference of two equal-output
vectors supplies Q; P is the degree-D truncation. This also proves both
displayed norm bounds. This is the same elementary short-form mechanism
recorded in the existing short-form discussion, used here with binary
coefficients and the new original-source identity.

### The small-coefficient nonvanishing lemma

Suppose ||Q||_1<B. First Q(q) is nonzero: after removing a power of X,
its nonzero constant coefficient has absolute value below B, whereas a
polynomial vanishing at B/A must have constant coefficient divisible by B.
For every k>D, the coefficient c_k of QF-P satisfies |c_k|<B. If the first
nonzero such coefficient is at k, then

    v2(c_k q^k)=63k+v2(c_k)<63(k+1).

All subsequent evaluated terms have valuation at least 63(k+1). Thus the
remainder is nonzero with this exact valuation. This works for every
binary continuation, not just the tested words. If the formal remainder
is identically zero, F=P/Q as a formal series; its real series converges
at 0<q<1, so P(q)/Q(q)>=0. That also excludes (12.4).

This proves a nonvanishing certificate that was absent from the generic
order/height argument. Its coefficient ceiling is a real restriction.

### Finite original words: no appeal to an unknown infinite tail

Suppose an actual original has L successful pairs, L>=J, and write
beta=-U/V with U,V>0 and V odd. Form the integer

    I=A^D [U Q(q)+V P(q)].

Equations (12.3) and (13.1) imply

    v2(I)>=63J if I is nonzero,
    |I|<=K A^D S_r<K 2^(128r) S_r.               (13.2)

Consequently if

    K S_r < 2^(61r+63),                           (13.3)

then I=0. In that case Q(q)F_L(q)-P(q) has valuation at least 63L.
The small-coefficient lemma applied to this finite polynomial shows that
all its coefficients at indices D+1,...,L-1 must vanish: any first nonzero
one there would have valuation below 63L.

Remove a common initial power X^s from Q and P. Such a power divides P
because its coefficients are the initial coefficients of QF. Put D'=D-s.
The binary prefix now obeys the rational linear recurrence specified by
Q/X^s, with nonzero constant coefficient, through index L-s-1. There are
two ways to finish this argument. A finite-state pigeonhole argument gives
an exponential bound. The sharper repair uses the literal alphabet identity
a_j^2-a_j=0 as follows.

Extend this rational recurrence indefinitely, without initially assuming
its later values are binary. For indices j>=1 its value a_j is an output
of a D'-dimensional rational companion system. The sequence a_j^2-a_j is
therefore an output of the direct sum of its symmetric square and itself,
a rational linear system of dimension

    M(D')=D'(D'+1)/2+D'=D'(D'+3)/2.

The characteristic polynomial of this finite-dimensional system supplies
a monic forward recurrence of order at most M(D'). Its first M(D') outputs
being zero forces every later output to be zero. Thus if the known prefix
contains a_1,...,a_(M(D')), the rational extension is binary forever. Since
s+M(D-s)<=M(D), it is sufficient that

    L >= D(D+3)/2+1.                             (13.4)

The extension's formal generating function is P/Q. Its real binary series
converges at 0<q<1 and makes P(q)/Q(q) nonnegative, contradicting I=0 and
beta<0. If D'=0, the homogeneous recurrence forces a zero tail and the
same conclusion follows directly. No actual orbit after the given finite
prefix is assumed in this extension argument. The elementary polynomial
identity of the binary alphabet is essential to this improvement.

Thus (13.3) and ||Q||_1<B give the proved uniform bound

    L < 2r^2+3r+1.                               (13.5)

The recurrence argument is needed: merely observing that the first
nonzero coefficient must eventually appear would not bound this finite
prefix. Also, a binary recurrence modulo 2 is insufficient; this uses the
exact integral equations (13.1).

### A concrete source range and a positive transport bound

Let r_*=2^30-1=1073741823. Then

    (2r_*+1)(4r_*+3)<2^63=B.

For every r>=1, S_r<2^(r+7). For r=1,2,3,4 this is a direct check;
for r>=4, writing t=r-4 gives

    2S_r-S_(r+1)=16t^3+180t^2+578t+384>0.

For each original define r(R) as the least positive integer with

    R<=2^(60r(R)-46).                            (13.6)

By (12.5), K<2^(60r(R)+56), which implies (13.3). Provided

    R<=2^(60r_*-46)=2^64424509334,                (13.7)

the coefficient ceiling also holds. Start at Q clock 23, follow the
initial phase, then either pair order whenever the actual successive
reserves and A guards match it. Stop at the first mismatch or failed guard,
and retain the actual positive exit. A completed successful pair has 21 Q
states. A failed last pair adds at most another pair's length. Equations
(13.5)--(13.6) give the deliberately loose bound

    tau_pair(n)<=50(r(R)+1)^2=O((log R)^2)        (13.8)

throughout (13.7). Explicitly the initial ten states, fewer than
2r^2+3r+1 successful pairs and one possibly incomplete last pair cost
at most 10+21(2r^2+3r+2)<=50(r+1)^2.

This is a uniform theorem about all binary pair continuations in the
stated source range, proved without enumerating those continuations or
the integers in that range. It is not a statement for arbitrarily large
sources. In particular it must not be reported as a global polynomial burst-time supplier.

The resulting occupation on originals satisfying (13.7) obeys, for p=1,2,

    sum alpha_n^p tau_pair(n)
       <=50*4^p sum_(R>=1) R^(-2p)(r(R)+1)^2
       <infinity.                                (13.9)

Decoded A paths are disjoint, so this also bounds their squared ell2
occupation by the p=2 sum. Source atoms above (13.7) are retained unchanged
at the entry; they are not covered by this bound. The total positive
transport G_pair is in ell1. With c_pair consisting of the unchanged
large-source entries and the actual exits of the transported sources,

    b*-c_pair=(I-L)G_pair,
    ||w_N(c)||_2<=M||w_N(c_pair)||_2+B_pair.       (13.10)

The original-source comparison is L8061.
Thus (13.9) constructs another controlled piece of the positive transport.
The full residual in (13.10) remains C-equivalent and unestimated. A tiny
but fixed tail mass cannot be dropped from an N->infinity energy estimate.

Removing the explicit source ceiling and paying the positive exits remain open.


## Verification scope

This is a complete author argument for the stated scope. Exact finite tests check the displayed identities and retained witnesses; they do not extrapolate to unproved continuations. No independent verification tier is claimed.
