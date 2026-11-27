---
name: theory/models_computation/L11234_recurrence_jump_source_survival/_proof
title: "Proof of recurrence-jump source survival"
desc: "Finite recurrence jumps supply nonzero quotient directions, with the arithmetic height obligation retained."
tags: []
sources: []
created: 2026-10-29T09:00:00Z
updated: 2026-10-29T09:00:00Z
---

# Proof of recurrence-jump source survival

[[theory/models_computation/L11234_recurrence_jump_source_survival/_index|..]]

***

Write L(n) for the least rational forward-recurrence order on the first
n letters of a word. An order D means a polynomial of degree D, with
nonzero leading coefficient, annihilates every available shift starting
at zero. Zero taps are allowed. Put L(0)=0. The order is nondecreasing
with prefix length.

## The excluded recurrence profile

Suppose an order-l recurrence holds for n letters and fails on the next
one. Any recurrence of the longer prefix has order l'>=n+1-l.
Indeed, if l+l'<=n, substituting the second recurrence in the failed
prediction, interchanging the two finite sums and substituting the first
recurrence back gives the correct next letter. All required indices are
within the earlier prefix, a contradiction. This is the elementary jump
inequality rederived in
[[theory/models_computation/L11233_finite_native_ge_root_credit/_proof|L11233's recurrence-profile argument]].

At a strict jump to J+1, every earlier prefix consequently has
n-L(n)<=J. On each plateau the largest such difference is at its end;
the next jump bounds that difference by its new order minus one. Earlier
new orders are at most J+1. After the specified jump, L(n)>J. Therefore
the following condition cannot occur anywhere:

    L(n)<=J and n-L(n)>=J+1.                         (EX)

The jump itself occurs by prefix length 2J+1: its preceding order is at
most J, so the same jump inequality bounds its length by 2J+1.

## Ranks at every quotient in the chain

Fix 0<=K<=J and N=2J+2-K. If H_K has dependent rows, some nonzero
polynomial Z of degree D<=K-1 annihilates h at positions 0,...,N-1.
A nonzero constant cannot do this since h_0!=0. The prefix of length
n=N+D then has L(n)<=D<=J and n-L(n)>=N>=J+2, contradicting (EX).
Thus H_K has full row rank K. The case K=0 is immediate.

Let v=(lambda^i)_(i<N). Suppose a b+c v=Z(S)h on the first N
positions, with deg Z<=K-1 and (a,c)!=(0,0). Applying qS-p gives

    ((qX-p)Z(X)-aR)(S)h=0

at positions 0,...,N-2. This polynomial is nonzero. If it vanished
identically, degree comparison would give Z=0 and a=0, and the original
relation would then give c=0. Its degree D is at most K; as above a
nonzero constant cannot annihilate h_0. Hence at n=N-1+D we have

    L(n)<=D<=J,  n-L(n)>=N-1>=J+1,

again contradicting (EX). The two new rows are therefore independent
modulo the rows of H_K. In particular u_K=P_K b is nonzero.

This proves more than the survival of one chosen initial value: the
homogeneous direction and the forced direction remain independent in
every quotient. No arithmetic height estimate was used.

## The exact correspondence

Both deletion maps send the row space of H_K into the row space of
H_(K+1). Deleting the last coordinate retains windows 0,...,K-1;
deleting the first retains windows 1,...,K. Consequently projection
after either deletion kills the removed row-space component of b.
The shortened source vector is exactly the source vector used at K+1,
so

    P_(K+1)D_L u_K = u_(K+1).

The original recurrence on that shortened vector gives

    q P_(K+1)D_R u_K = p u_(K+1),

since h itself is the first row of H_(K+1). These are maps between
different quotient spaces, whose dimensions are 2J+2-2K. They do not
define an expanding endomorphism of one projected space. For example,
Euclidean contraction of projection and deletion gives
||u_(K+1)||<=||u_K||/lambda, not an inverse bound.

## Why native infinite paths supply unbounded jump indices

Now fix p=243, q=128, R=115 and one positive ordinary integer source
t_0. Suppose every endpoint is a positive integer and

    q t_(i+1)=p t_i-d_i,  d_i in {8,9}.

Then b_i=230t_i-17, h_i=17-2d_i and b_i>=1+(b_0-1)lambda^i>1.
If the binary word h had bounded recurrence order, an eventual fixed
rational recurrence would generate it. To see this without assuming
stability of a synthesis algorithm, for a fixed order bound L the sets
of recurrence coefficients for longer prefixes are nested nonempty
affine subspaces of Q^L. Their dimensions can drop only finitely many
times, and nested nonempty affine subspaces of equal dimension are
equal. Their intersection is nonempty. That recurrence determines the
next symbol from the previous L symbols. There are finitely many binary
states, so the actual infinite word is eventually periodic.

But eventual periodicity is impossible here. If a period m begins at a
source b_j, put

    D=p^m-q^m,
    A=sum_(r=0)^(m-1) p^(m-1-r) q^r h_(j+r).

Then |RA|<=D and F=D b_j+RA>=D(b_j-1)>0. Repeating the same block gives

    q^(mk) (D b_(j+km)+RA)=p^(mk) F.

All entries are integers and p,q are coprime. Thus q^(mk) divides
the same positive integer F for every k, a contradiction. The minimum
recurrence order is unbounded, and its strict jumps to J+1 give an
unbounded set of admissible J. Every quotient above belongs to this
one unchanged original, rather than to separately chosen lifts.

## The conditional cofinal height consumer

For such a jump J choose 1<=K_J<=J and N_J=2J+2-K_J. Suppose, along
an unbounded set of these J with K_J tending to infinity, the integer
kernel of H_(K_J) is spanned over Q by rows W satisfying

    H_lambda(W)=sum_i |w_i|lambda^i <= C(b_0) rho^K_J,
    0<rho<128,  C(b_0)<infinity.                    (HEIGHT)

At least one spanning row has W(S)b_0!=0 by the proved rank statement.
The exact native conductor of
[[theory/models_computation/L11231_centered_native_filter_price/_index|L11231]]
gives the nonzero integer E_0=W(S)b_0/2 and

    q^K_J divides E_0,
    |E_0| <= ((b_0+1)/2) H_lambda(W)-||W||_1/2.

For sufficiently large K_J, (HEIGHT) makes |E_0|<q^K_J, a
contradiction. This only needs cofinal *jump* horizons. Cofinal
row-space forcing at arbitrary horizons would not give the same
argument. A single useful affordable row at each selected horizon is
also enough; spanning is a sufficient construction, not a necessity.

No word-uniform version of (HEIGHT), or implication from the conjecture
to such a stronger version, is asserted. The proposed application is
conditioned on one actual hypothetical infinite native path. The
coefficient and inverse-lift costs remain those of L11231: lifting
230W to the complete ordinary/complementary identity has weighted norm
at most (243/115)*230 H_lambda(W), and value 2q E_0 with conductor
q^(K_J+1). Every affine denominator and primitive content is still paid
at the same physical original n=36t_0-5. No endpoint is replaced by a
unit and no small real quotient is treated as a small integer lift.

## What the rank conclusion does not pay

There is an exact control preserving the ratio, native residue class,
one ordinary source and strict slope-3/2 positivity. Start t_0=10 and
use t_(i+1)=floor(243t_i/128). Set d_i=243t_i mod128,
h_i=17-2d_i and b_i=230t_i-17. Then h_i is a nonzero odd integer in
[-237,17], the centered recurrence holds, and the orbit grows forever.
Also

    b_(i+1)-(3/2)b_i=(51b_i+115h_i)/128>0

because b_i>=2283. It fails precisely the two-symbol correction
condition d_i in {8,9}.

For every nonzero source evaluation of an integer kernel row, the same
parity and conductor argument gives |E_0|>=q^K. On the other hand
t_i<=10lambda^i implies |E_0|<=1150 H_lambda(W). Therefore

    H_lambda(W)>=128^K/1150.                         (CONTROL)

This excludes C(t_0)rho^K for every rho<128 along all sufficiently
large K, despite survival of the source direction. The correction word
also has unbounded recurrence order: a periodic tail would yield the
same divisibility contradiction, now using |RA|<=237D and b_j>237.
Thus the control has unbounded jump horizons too. It refutes obtaining
(HEIGHT) from surviving quotients, ratio, positivity and residue class
alone. It does not refute a binary estimate.

Nor does a binary jump automatically provide extra primitive minor
content. For

    h=(-1,-1,-1,-1,1,-1,1,-1,-1,1,-1,1,-1,1,1,-1,1)

the order jumps to 9 at prefix length 17. Its H_8 is an 8 by 10
binary matrix whose maximal minors have gcd 128, exactly the generic
binary factor 2^7, not the conductor 128^8. The whole word has the
positive native source

    t_0=524419504646848113393425071598979731.

The evidence reconstructs every endpoint. Any determinant cancellation
beyond the generic binary content is an additional input; jump selection
and a native finite source do not supply it.

The complete 3x-1 cycles through 5 and 17 have ratios 9/8 and
2187/2048 and zero homogeneous expanding coordinate; the 5x+1 cycles
through 13 and 17 have ratio 125/128<1. They fail the native positive
expanding hypotheses used for the cofinal consumer. The ceiling-3/2
control keeps a binary alphabet but has q=2 and lacks the proposed
128-adic height margin. None is excluded by the algebraic rank theorem.
