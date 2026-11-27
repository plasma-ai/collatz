---
name: research/models_computation/native_source_modules/endpoint_refresh
title: "Native endpoint refresh and its terminal-width price"
desc: "A finite old unit bank imposes full primitive endpoint and conductor at every later cut; its exact limiting price and width obstruction retain the uniform signed cancellation gap."
tags: []
sources: []
created: 2026-10-29T18:14:00Z
updated: 2026-10-29T19:40:49Z
---

# Native endpoint refresh and its terminal-width price

These are author derivations, with exact finite checks and no independent
tier. They continue [the exact inverse and wide-contact construction](inverse_geometry.md). They remove the primitive
odd endpoint from a specified wide contact family. They do not supply
balanced useful height, any seven-interface transfer, or a full target win.

Fix one positive ordinary literal ternary source N. Write

    e_j=x_j mod2, o_j=sum_(i<j)e_i,
    y_j=x_j/3^o_j, f_j=e_j/3^o_(j+1),
    g_j=2^j f_j, t_j=2^j y_j=N+sum_(i<j)g_i.

Under hypothetical divergence, the retained distinct-path argument gives
t_j increasing to a finite L>N. Every source and endpoint below remains
this same N and its literal orbit. The algebra before the use of positivity
also applies to the signed and quinary controls with their actual f,y.
The norm ||A||_2 means sum_j |A_j|2^j. The bounded completion and
the balanced signed lower bound are the author arguments in
[boundary_compactness.md](boundary_compactness.md) and
[dyadic_contact.md](dyadic_contact.md), respectively.

## An old unit bank gives an entire primitive endpoint at every later cut

Fix b>=1. Choose b+1 old positions q_1,...,q_(b+1)>=b+1 such that
the columns (e_(q_i-b),...,e_q_i) form a unit minor over F2. Put
Q=max q_i+1 and append q_(b+2)=Q. Form the square matrix C with columns

    ( f_(q-b),...,f_(q-1), y_q, 2^(Q-q) )^T.

Its last row is zero modulo two on the first b+1 columns and one on
the final column. Its other rows reduce to the chosen parity columns.
Thus C has odd determinant over Z_(2), and every entry of C^(-1)
belongs to Z_(2). This pays the actual old coefficients, not a Smith
profile in place of their units.

For any M>Q and any integer w, set

    c(w)=C^(-1)(-f_(M-b),...,-f_(M-1),1-y_M,w)^T,
    A_(M,w)=1+sum_l c_l(w) X^(M-q_l),
    P_(M,w)=(A_(M,w) E_M) modulo X^(M-b).

Here E_M=sum_(j<M)f_j X^j. The first b matrix rows cancel every
coefficient at M-b,...,M-1. Both degrees are at most M-b-1. The
entire endpoint identity and the last matrix row give

    N A_(M,w)(2)+P_(M,w)(2)=2^M,
    A_(M,w)(2)=U=1+2^(M-Q)w.                       (R1)

In particular U is an odd integer. All polynomial coefficients have
odd denominators. If D is their least common clearing, the complete
original affine pair is

    (D U, D(2^M-N U)).

Its entire gcd is exactly D because gcd(U,2^M)=1. After this refund
the primitive pair is (U,2^M-N U), its value is exactly 2^M, and its
actual conductor is M. There is no odd endpoint factor and no shift
loss in this new pair. Its fully refunded polynomial bill is exactly

    F_M(w)=N||A_(M,w)||_2+||P_(M,w)||_2.            (R2)

No denominator is dropped: the equality of clearing and affine content
is proved using both complete image coordinates in (R1).

## The old finite problem is the exact limiting price

Define c_old(w)=C^(-1)(0,...,0,1,w)^T and

    B_w=sum_l c_old,l(w) X^(Q-q_l),
    R_w=(B_w E_Q) modulo X^(Q-b).

This is exact contact modulo X^Q, of degree at most Q-b-1, with
B_w(2)=w and N B_w(2)+R_w(2)=2^Q. Put
F_old(w)=N||B_w||_2+||R_w||_2. Its primitive conductor can be less
than Q when w is even; its bill divided by its actual dyadic divisor
is nevertheless F_old(w)/2^Q. This old refund is not assigned to the
new pair, whose conductor is exactly M by (R1).

Let c_err=C^(-1)(-f_(M-b),...,-f_(M-1),-y_M,0)^T and form A_err,P_err
by the same new-cut formula, including the constant head coefficient
one. Then A_err(2)=1 and N A_err(2)+P_err(2)=0, and coefficientwise

    (A_(M,w),P_(M,w))
       =X^(M-Q)(B_w,R_w)+(A_err,P_err).             (R3)

This includes the full correction polynomial, not only its image.
The error is independent of w. Let H=C^(-1) and

    J=sum_l t_(q_l-b) 2^(-q_l)
          [sum_(s=0)^(b-1) 2^(b-s)|H_(l,s)|+|H_(l,b)|].

All old prices are explicit. The entire convolution triangle bill gives

    F_err <= t_(M-b)+sum_l 2^(M-q_l)|c_err,l|t_(q_l-b)
          <= t_M(1+J) <= L(1+J).                  (R4)

The last inequality is conditional on the bounded positive completion.
The finite inequality with t_M holds on every positive literal prefix.
Consequently, uniformly in every real or integer w,

    |F_M(w)/2^M-F_old(w)/2^Q| <= L(1+J)2^(-M).     (R5)

Taking the two integer minima preserves the same error. Each minimum
is exact: its objective is convex and piecewise linear in w, and it
is attained at an integer neighbor of a coefficient-zero breakpoint.
Thus a fixed old bank removes the odd-image problem at an exponentially
small price error, but it inherits its old finite price. Unless that
price is one, merely waiting does not make it approach one.

This construction is different from projecting a full-value near-floor
row and hoping that the original odd endpoint disappears. It imposes
the two primitive images first and optimizes the actual integer parameter.

## A fixed primitive head cannot pay the growing-width repair

For any real exact contact of degree at most M-b-1 with value 2^M,
write a_j=2^j A_j, U=sum a_j, Vminus=sum max(-a_j,0), and
Delta=t_M-t_(b+1). The full endpoint is sum_j a_j t_(M-j), so

    2^M <= t_M U+Delta Vminus,
    F-2^M >= 2N Vminus.

Whenever Delta>0 this proves

    F/2^M >= 1+(2N/Delta) max(0,1-t_M U/2^M).      (R6)

In particular choosing U=1 instead of the free integer head in (R1)
has a positive limiting surcharge at fixed b, and its surcharge tends
to infinity when b tends to infinity. The entire original endpoint has
been paid; this failure is an actual signed coefficient cost.

More generally,

    |1-t_M U/2^M| <= Delta F/(N 2^M).              (R7)

Thus a bounded-price family with b tending to infinity must have
U/2^M tending to 1/L. The head is a coefficient of a form at unchanged
N, not a new source. This necessary selection is not a sufficient norm
bound, and rounding a slope without paying C^(-1) does not prove it.

## Literal finite-rank acquisition at one ordinary source

Let H0=ceil(log2(N+1)) and

    Q_b=3*2^(b-1)+3b+H0+2.

If the b-row binary window matrix with columns
(e_j,...,e_(j+b-1)), 1<=j<=Q_b-b, has rank less than b, the actual
orbit is already periodic from some s<=b. In particular every
hypothetical divergent source acquires b independent columns by Q_b.

Here is the integer-source proof. A row relation with last nonzero
coefficient at ell<=b-1 extends e_1,... by a linear recurrence of
order ell over F2. The finite companion map has preperiod at most ell:
after ell steps its stable image is reached and the map is invertible
there. Its period is at most 2^ell. The retained prefix is therefore
periodic from s<=b with some p<=2^(b-1), through at least Q_b-b.
For ell=0 it is zero, with s=p=1.

Let a period contain r odd inputs and have full affine numerator B,
so its map is (3^r x+B)/2^p. Put

    C0=(2^p-3^r)x_s-B.

If k complete repetitions are retained, ordinary integrality implies
2^(kp) divides C0. Also

    |C0| <= 2*3^p(x_s+1),
    x_s+1 <= (3/2)^s(N+1).

If C0 were nonzero, a periodic segment of length h would satisfy

    h < (1+log2 3)p+1+log2(x_s+1)
      < 3p+s+H0+1.

But the available segment has length at least Q_b-b-s+1, which is
larger. Therefore C0=0 and x_(s+p)=x_s, an actual ordinary cycle.
No rational periodic lift, density or moving source is substituted.

The same proof with Q_b=4*2^(b-1)+4b+H0+2 handles multiplier five.
For 3x-1 the absolute affine bound also holds. Its cycle conclusion
allows the 5 and 17 controls, and the quinary conclusion allows the
13 and 17 controls. This acquisition lemma excludes no nonperiodic
orbit by itself.

The literal offset is essential. For any K>=2 and H>=1, start at
N=2^K-1. At each odd step choose b_j from {1,1+2^K 3^H} so that
x_(j+1)=(3x_j+b_j)/2 remains -1 modulo 2^K. Exactly one choice works.
This single positive ordinary path increases without bound, has constant
odd parity and t_infinity<=N+1+2^K 3^H. Every odd offset is 1 modulo
2^K 3^H, but the exact +1 rule fails. Its b-row rank is one. Thus the
native acquisition result uses more than any fixed such local profile.

For endpoint refresh apply this lemma with b+1 rows: Q_(b+1) acquires
the old b+1 columns and their extra final column. It is an exponential
bound in b, not a linear-width acquisition theorem.

## Quantitative wide contacts, and the remaining width gap

The preceding bound also makes the full-value construction in
[the exact inverse and wide-contact construction](inverse_geometry.md) quantitative. Its old weighted matrix G has
entries g_(q_l-b+s). At old cuts q_l<=Q_b, clearing by 3^o_(Q_b)
and the integer determinant bound give

    Gamma_b <= b^2 L (b-1)! 6^(b Q_b).              (R8)

This deliberately loose bound includes all inverse coefficients. It
does not replace the actual J or Gamma in any finite price certificate.

Partition [T,2T) into disjoint b-term blocks. One block has terminal
maximum at most sum_(j>=T)g_j/floor(T/b). Choose
b=floor((log2 log T)/2) for sufficiently large T. Then Q_b=O_N(sqrt(log T)),
log Gamma_b=O_N(sqrt(log T)log log T)=o(log T), and at that block's cut M,

    W/Z-1 <= M^(-1+o(1)).                          (R9)

These are cofinal full-value contacts of degree M-b-1. Their constant
head is one and their coefficients are in Z_(2); hence the cleared head
and its original gcd are odd, so their primitive conductor is at least M.
Their odd endpoint remains uncontrolled. The separately refreshed family
(R1) instead fixes that endpoint to one, but retains its old finite price.
Combining these two families without a new norm estimate is invalid.
The block-selection proof does not acquire a unit balanced cut and does
not make b a positive fraction of M.

There is a precise obstruction to transporting an old exact floor into
balanced width. If F_old(w)=2^Q, all its head and tail coefficients are
nonnegative. A positive head coefficient then forces b consecutive zero
parities in its high contact window. A b-even block starting at k with
k+b<=Q has x_k>=2^b. The ordinary ceiling x_k+1<=(3/2)^k(N+1) implies

    2^Q < 3^(Q-b)(N+1),
    b < (1-log_3 2)Q+log_3(N+1).                  (R10)

Since Q<M, this prevents exact old-floor refresh from reaching
b/M near 1/2. Its asymptotic maximum is below 1-log_3 2, about 0.369.
It rules out that floor shortcut, not a signed near-floor old row.

When every b-window of the old contact is nonzero, the same complete
signed-mass argument as in [dyadic_contact.md](dyadic_contact.md) applies. Put
r_j=sum_(k=Q-b)^(Q-1)g_(k-j) over the old head's allowed degrees.
The full signed estimate gives

    F_old(w)/2^Q-1 >= 2N min r_j/(L max r_j)
                    >= N/(L(L-N))*(2/3)^Q.        (R11)

The last step uses at least one odd input per window,
g_i>= (1/3)(2/3)^i >= (1/2)(2/3)^Q, and max r_j<=L-N.
Consequently an error in (R5) that is o((2/3)^M) cannot erase this
old excess into the contradictory o((2/3)^M) new upper bound.
At near-balanced width a useful repair must exploit signed cancellation
between the old row and the whole zero correction at that scale. A small
perturbation estimate alone cannot do it. No uniform such cancellation
bound has been proved.

## First tests and the exact remaining implication

The inverse_geometry part of the [portable evidence](evidence/_index.md)
reconstructs all the domains below, including the entire coefficient rows,
old inverses, new original pairs and actual primitive prices. It reads
only the declared exact rectangular certificates; other rows are generated
afresh. No output cache is used and every check survives python -O.

The rectangular triangle program has 139 exact rational row and dual
certificates, 118 of them certifying its exact triangle minimum. The
other 21 retain a certified interval. It is not the full norm minimum.
At N=63728127,M=192, widths b=24,48,72 give actual row/full-value
prices about 1.068,1.216,1.584, but their primitive odd values have
102,198,315 bits. Real-width improvement alone does not pay an endpoint.

The endpoint refresh has 211 exact cases, including all four cycle
controls and six bounded-offset spaces. Every retained new primitive
pair has odd head, value exactly 2^M, conductor M and clearing equal
to entire affine content. At the distinct native prefix N=63728127,
M=192,b=1,Q=98, the old price is exactly one and the new price obeys

    2^(-166) < F_M/2^M-1 < 2^(-165).

Its degree is 190. It is a fully paid example, not balanced contact.
At the same source M=96,b=16, the later bank Q=65 has price between
3.77 and 3.78; fixing its head to one costs more than 10^12 times
the divisor. The primitive endpoint repair alone does not make it cheap.

For every old unit balanced order d, take b=d-1, Q=2d and M=2d+2.
The bank spans the entire old balanced head space. The new contact has
degree d+2, one above the new balanced degree d+1. Seventy exact cases
test the actual old-row/zero-correction cancellation; 29 prices decrease.
They are not monotone. At N=871,d=4 the price falls from about 5146.7
to 763.3, while at N=63728127,d=32 it rises from about 3.3265 to
7.042. At the latter source d=40 it remains above 15.37. All full
primitive bills are retained. Neither a useful cofinal rate nor free
removal of the two highest coefficients follows.

The final projection test optimizes every integer w in the old bank's
head progression before projecting; it is not restricted to the wide
minimizer. All 56 eligible cases preserve the exact primitive original
pair and conductor. At N=63728127,M=96,b=16,Q=65, the wide minimum
is between 3.77 and 3.78, whereas the best balanced price over the
entire progression is between 14.626 and 14.627. The wide price at
that balanced-optimal parameter is between 514 and 515. This precisely
locates a failure of free degree compression even after endpoint refund
and after optimizing the full permitted head progression. It does not
exclude another source-conditioned cofinal choice.

The rank acquisition check covers 1072 literal original/rank cases,
including 61 actual early-cycle conclusions, and acquires 18 specified
refresh banks. Its separate fixed-source bounded-offset control has
rank one. These computations check finite instances of the proofs;
none is an independent review or a conjecture-level inference.

The repaired end-to-end route is now: acquire actual old units at the
same source; impose both primitive images using (R1); keep the full
zero correction (R3); and seek a cofinal signed price saving at
near-balanced width. [GAP] The final signed cancellation and degree
compression have no useful upper bound. The quantitative acquisition
and endpoint construction are proved, but their rates do not close it.
A universal contradictory divergence-conditioned bound would remain
L529-equivalent, not a strictly weaker K. Its acting tool is the exact
piecewise-linear integer selector coupled to the old contact and whole
source-zero correction, including their actual coefficient units.

The [complete multiplier and surplus-degree argument](surplus_degree.md)
resolves the algebraic elimination and exposes the constant-head restriction
on joint refreshed banks. It retains the full balanced price obstruction
and develops a direct wider-degree supplier, so compression need not be
an intermediate step. Its useful cofinal signed upper remains open.

GE_bin root credit, all three languages, arbitrary acquired H1, the
growing reset sum and nonunit endpoint, fixed-u0 stabilization, paid
native re-entry, common-endpoint tails, and nontrivial cycles retain
their separate open suppliers in [the complete application interfaces](argument.md#controls-integrality-and-remaining-applications). This beta=2 contact
construction is not silently transferred to any of them.
