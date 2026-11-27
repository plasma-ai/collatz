---
name: research/g0_cycles/recursive_denominator_targets/algebra
desc: "Full numerator transport, excess units and strict primitive-rank descent."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T12:21:05Z
---

# research/g0_cycles/recursive_denominator_targets/algebra

***

For a positive exponent word w put K=length(w), A=sum(w),
B_j=sum_(i<j) w_i and

    N(w)=sum_j 3^(K-1-j)2^B_j, D(w)=2^A-3^K,
    Phi(w)=N(w)+D(w), V(w)=(N(w),D(w)).

Empty words have N=D=Phi=0. Direct concatenation gives

    V(uv)=3^length(v)V(u)+2^sum(u)V(v).

If w=u^m and D(u)>0, geometric summation gives

    N(w)=N(u)D(w)/D(u),
    gcd(N(w),D(w))=gcd(N(u),D(u))D(w)/D(u).

The ratio is a positive integer. A root target repeated m times transports
exact gcd equality, including all prime powers. Root reduction is essential:
fewer presented blocks need not decrease a repeated source's primitive rank.
For example the source (122222)^2 in cell (12,22), with gcd 2777,
has primitive rank (5,5). A nonrepeated target of presented rank (10,5)
does not descend it. Repeating the root target (1,1,1,1,1,6) instead
gives primitive rank (5,1). This qualifies the use of presented-exit
censuses; it does not refute their stated target-existence claim.
The right-to-left recursion is

    Phi(cv)=2^c Phi(v)+(2^c-2)3^length(v),
    N(1^r v)=2^r Phi(v)-D(1^r v).

Thus gcd(Phi(v),D) is exactly the target gcd, since D is odd. This test
is not a termination theorem for a search for v.

Place the E=A-K excess units at nondecreasing columns j_e, e=0,...,E-1.
Telescoping the letter contributions 2^c-2 gives

    N(w)+D(w)=2 sum_e 2^(e+j_e)3^(K-1-j_e).

For formal X and 1+X, let Psi_X replace 2,3 in this sum and put
F=X^A-(1+X)^K. With the usual formal numerator, the identity is
N_X+F=X(X-1)Psi_X. At X=2 this is the displayed numeric identity.
Only Psi_X and F are used in the formal obstruction.

For a cyclic split uv, the full gcd divides
N(u)D(v)-N(v)D(u): multiplying N(uv) by D(u) modulo D(uv)
gives minus 2^sum(u) times this determinant. At a prime power where both
sub-conductors are units, the fixed points agree modulo that prime power.
This grants neither subword ordinary closure nor independently chosen divisors.

## Integrality and controls

A word with D>0 and D|N gives one ordinary odd cycle. At a rotation
beginning with a, the next numerator satisfies 2^a N_next=3N+D.
Since D is prime to six, it divides every rotation numerator. All
numerators and integer states are odd, so every valuation is exactly a.
This is the full ordinary source input; rational closure is insufficient.

For a nontrivial ordinary cycle,
2^A=product_i(3+1/x_i)<=4^K, with equality only when all states are 1.
Thus A<2K. Choose a globally least primitive rank (E,b). If a same-total
ordinary target t with fewer blocks is t_0^m, its primitive excess is
E/m. For m>1 this is smaller than E; otherwise the block count is smaller.
Positive exponents and D>0 give positivity; A<2K excludes the trivial
cycle. For repeated sources construct at the root and repeat the target.

The ordinary rank may be refined to (E,b,m), with m the least positive
odd state. This is a well-founded integer rank. An equal-b same-cell
ordinary target whose actual minimum is smaller also descends; a shorter
target root still lowers E first. The
[[theory/g0_cycles/L9056_binary_minimum_descent/_index|binary minimum normalizer]]
proves this additional strict branch on its complete token language.
The target need not stay in that language. For a nonbinary source, a
minimum reduction alone is insufficient unless its target has b_t<=b_w.

If same-total generators satisfy qN(t)=pN(w)+rD with fixed coefficients,
concatenation preserves the identity. If gcd(q,D)=1, ordinary closure
transfers. Writing g=gcd(N,D), delta=D/g gives exactly

    gcd(N(t),D)=g gcd(p,delta).

A unit denominator does not prevent extra cancellation. Positive 3x-1
cycles have D<0, negative 3x+1 cycles have negative states, multiplier
five changes the identities, and positive one lies at A=2K. The checker
reconstructs D*x=cN with each control's native multiplier and forcing c.
The four-run theorem additionally uses the ordinary minimum and the
positive logarithm defect of one complete cycle.

Clearing a rational cycle's denominator delta gives a 3z+delta cycle,
not an ordinary 3z+1 source unless delta=1. No such forcing clear is used
in the ordinary transfer.
