---
name: theory/g0_cycles/L1090_full_tail_head_nonvanishing/_proof
title: "Actual full-tail heads cannot vanish: proof"
desc: "Proof of the stated claim, with its exact scope and inputs."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# Actual full-tail heads cannot vanish: proof

***

Let T be the shortcut 3x+1 map, extended by odd-numerator parity
to rationals with odd denominator. An anchored word has length A, K odd
positions `0=q_0<...<q_(K-1)<A`, and conductor
`Delta=2^A-3^K`. Its actual rational periodic point is
`n=rho/Delta`, where `rho=sum 3^(K-1-i)2^q_i`. Composition proves this
formula; parity is literal: a wrong branch introduces a factor two in the
reduced denominator which no subsequent branch can remove before a return.
Let y_i be its odd entries. All have 2-adic valuation zero.

The same construction is summarized in
[[research/g0_cycles/integer_cycle_divisibility/norm_presentations|the word
arithmetic and norm presentation]], independently of any convergence premise.

## Coprime coordinates

Keep q_0=0, q_K=A, C_i=floor(Ai/K), C_K=A, r_i=Ai mod K and
the actual odd rational entries y_i. Put

    a_(r_i)=2^(q_i-C_i),       v_(r_i)=a_(r_i)y_i.

On level coordinates define

    (Mv)_0=v_(K-1)/2,        (Mv)_r=v_(r-1), r>0.

Then M^K=1/2. In word coordinates the weighted forward shift is

    (Uv)_i=2^(C_(i+1)-C_i) v_(i+1),

with the cyclic convention at K. One has U=M^(-A) and

    (U-3)v=a.

Indeed this is just `2^(q_(i+1)-q_i)y_(i+1)=3y_i+1`, multiplied
by `2^(q_i-C_i)`. Thus U commutes with M. For any power of two S
clearing a, set

    b=2S(1-M)a,       x=2S(1-M)v.

Take `S=2^(-min_i(q_i-C_i))`, which clears
a itself and makes x integral whenever the original y_i are integers.
Commutation gives `(U-3)x=b`.

In word order write b_i and x_i and let

    I=sum_(i=0)^(K-1) b_i 3^(K-1-i)2^C_i,       Q=I/Delta.

The cyclic recurrence has a unique solution because Delta is nonzero.
Consequently its starting value is exactly x_0=Q. For every cut j,

    B_j=(3Q+b_0)3^j + sum_(i=1)^j b_i3^(j-i)2^C_i
       =2^C_(j+1) x_(j+1),

where at j=K-1 the right side is `2^A Q`. This identity uses the
actual Q, not an arbitrary proposed integer quotient. It is the missing
link between the head and tail equations.

For A=7,K=4,q=(0,1,5,6), b=(1,-6,4,2), the actual Q is 79/47. Its
head at j=1 is 288/47, not zero. The false local choice Q=1 removes this
orbit identity and fails the full tail equation.

## An all-cell construction

Let g=gcd(A,K), a=A/g and k=K/g. For the target range K<A<2K one has
k>=2. Choose any integers h,u with

    1<=h<K,       Ah-Ku=g,        equivalently ah-ku=1.

If k=1, take h=1,u=a-1. If k>=2, the possible h are h_0+t k, where h_0 is the inverse of a modulo k
in 1,...,k-1 and 0<=t<g. There is at least one with gcd(h,K)=1:
the residue h_0 is already prime to k, and for each prime dividing g
but not k one can choose t to avoid its single forbidden residue.
The Chinese remainder theorem supplies all these choices simultaneously.

Use word coordinates throughout, with the same U, C, a_i and v_i as
above. Define

    M=2^u U^(-h),       b=2S(1-M)a,       x=2S(1-M)v.

Here U^K=2^A and M^K=2^(-g). The formula in coordinates is especially
simple. For j=i-h mod K,

    (Mv)_i=v_j/2   if r_i=0,
    (Mv)_i=v_j     otherwise.

There are exactly g seam positions with r_i=0. This follows from
`Ah=Ku+g` and the floor identity for C_i-C_j, with A included when
the index wraps. In the coprime case it is the level predecessor defined
above. There is no identification of the g different odd positions at
the same level.

Again U commutes with M, `(U-3)x=b`, and the complete head identity
above holds. A fixed odd offset d changes the source equation to
`(U-3)v=d a` and the transformed one to `(U-3)x=d b`; it does not
change the linear-algebra calculation.

## Nonvanishing from the same actual orbit

Let j=i-h mod K. Let ell_i be the actual positive number of shortcut
steps from the odd position j to i, following h odd-to-odd transitions:

    ell_i=q_i-q_j + A*1_(i<h).

Direct substitution, without a norm or a quotient argument, gives

    x_i=2S 2^(q_i-C_i) [y_i-2^(u-ell_i)y_j].

Both y_i and y_j have 2-adic valuation zero: their reduced numerator
and denominator are odd. Thus x_i=0 would first imply ell_i=u and then
y_i=y_j. A repeated state in a deterministic periodic orbit has the
same ratio of total steps to odd steps as the whole orbit. In detail,
if the least shortcut period has P steps and O odd steps, then

    A=tP, K=tO, ell_i=sP, h=sO

for positive integers s,t. Hence `Ah-K ell_i=0`. But ell_i=u would
give `Ah-Ku=0`, contradicting g>0.

Therefore every x_i, Q, and B_j is nonzero. This proof does **not**
require coprimality, a primitive word, positive y_i, or denominator
one. It uses the actual periodic orbit, its actual integer parity
itinerary, and the nonzero winding difference Ah-Ku=g. It is valid
also for the negative and odd-offset controls. It is not a theorem
about arbitrary choices of Q in a partial endpoint equation.
