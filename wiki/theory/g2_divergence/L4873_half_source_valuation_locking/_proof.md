---
name: theory/g2_divergence/L4873_half_source_valuation_locking/_proof
title: "Shifted-carry locking and bounded-lag divergence"
desc: "Exact carry transitions bound the delay before a common odd run; a positive-cycle contraction separately transfers divergence."
tags: []
sources: []
created: 2026-10-27T21:15:00Z
updated: 2026-10-27T21:15:00Z
---

# Shifted-carry locking and bounded-lag divergence

***

The statement is [[theory/g2_divergence/L4873_half_source_valuation_locking/_index|L4873]].
All clocks refer to the same ordinary sources n and h=(n-1)/2.

## Exact shifted recurrence

At a pair clock write X=X_t, Y=Y_t, a=a_t, p=3^max(a,0),
q=3^max(-a,0), b=qX-pY and c=b+q-p. If f=X mod 2 and
e=Y mod 2, then f=(b+e) mod 2 and

    a'=a+f-e,   k=f+min(a,0)-min(a',0) in {0,1},
    b'=(3^k b+q'f-p'e)/2,
    c'=(3^k c+q'(1-f)-p'(1-e))/2.                 (1)

These follow by substituting the actual shortcut branches. In particular
c is an integer, and on a common odd step a'=a and c'=3c/2.
Initially X_0=3h+2, a_0=1, so c_0=0.

If c=0 then b=p-q is even, since p and q are odd. During an output
odd run the input is therefore odd too, and (1) keeps c zero. This is
an exact locking state, not a bounded-error approximation.

## Complete envelope transfer

Fix a tail cut t>=t0 and any output odd run of length d starting at
u>=t. Along this run a changes by f-1. There are at most 2K input
zero steps, since a is nonincreasing and stays in [-K,K]. These zeros
separate at most 2K+1 common odd segments. A segment beginning with
nonzero c has length at most v2(c)<=H: each common odd step reduces
its valuation by one, and all intermediate carries must remain integers.
The nonzero carry cannot become zero on such a segment.

Put M=(2K+1)H+2K. If d>M, a zero shifted carry must be reached
at some v=u+delta with 0<=delta<=M; otherwise the preceding segment
count would bound the entire run by M. Locking then forces an input
odd run of length at least d-delta starting at pair clock v. Hence

    D_n(t+1) >= 3(d-delta)-2(v-t)
               = 3d-2(u-t)-5delta.

If d<=M, the output score is at most 3M<=D_n(t+1)+5M, since
D_n is nonnegative. Taking the supremum over the ENTIRE future proves

    D_h(t) <= D_n(t+1)+5M.                         (2)

The proof applies also to a cut inside a run: d is then its remaining
length. Thus no replacement of a complete envelope by a finite window
is involved. The same shifted quiet subsequence transfers H2.

## Bounded lag transfers divergence separately

Suppose X tends to infinity but Y is bounded. A positive ordinary
bounded orbit is eventually periodic. Let its cycle have length l and
p odd steps. Its affine equation is

    (2^l-3^p)Y=C,   C>0,

so 3^p/2^l<1. The carry is positive because a positive cycle must
contain an odd step. Put W_t=X_t/3^a_t. The exact update is

    W_(t+1)=(3^e/2)W_t+f/(2*3^a_(t+1)).           (3)

The forcing is bounded by 3^K/2. Across each output cycle (3) has
multiplier 3^p/2^l<1 and a bounded nonnegative additive term. Therefore
W, then X, is bounded, a contradiction. So Y is unbounded. An
ordinary positive deterministic orbit that does not tend to infinity
visits a finite set infinitely often, repeats a value, and is bounded.
Consequently Y tends to infinity. This is where ordinary integrality,
rather than a rational or 2-adic realization, is essential.

## Price and finite-state comparisons

If the proposed price R_t=|b_t|/3^|a_t|<n holds on this tail, then

    |c_t| <= |b_t|+|q_t-p_t| < (n+1)3^K.

For nonzero integral c_t it supplies
H=floor(log_2((n+1)3^K-1)). The loss in (2) is thus
O(K log n+K^2). Proving a source-dependent uniform valuation bound
directly would also suffice; neither supplier is proved here.

For comparison, a finite set of N actual states (a,B),
B=X-3^aY, gives D_h(t)<=D_n(t+1)+5N. In a long output odd run
two of its first N+1 states repeat. The lag is nonincreasing there,
so the intervening input bits are all odd. At fixed a the common-odd
map is B'=(3B+1-3^a)/2. A repeated value must be its fixed point
B=3^a-1, which is exactly c=0. Locking within N steps proves the
bound by the same full-supremum argument. A finite positive slope set
and bounded intercepts also transfer divergence directly. This
comparison needs actual state finiteness; bounded lag alone does not
supply the required repeated state.

## Controls and remaining input

The native 3x-1 cycle 5,7,10 has multiplier 9/8. Its cycle equation
has negative carry, so the contracting-cycle step in (3) is unavailable.
Positive 5x+1 cycles do contract, but no valuation or price supplier
for divergent quinary pairs is established. The conditional mechanism
therefore supplies no convergence conclusion for that control.

The tempting bound v2(c_t)<=v2(n+1) already fails at n=167,t=21:
(X,Y,a,c)=(577,593,0,-16), and 4>3. Every input value up to this
cut is at least the same n. The stronger proposed bound
v2(c_t)<=v2(n+1)+2K also has a whole-prefix counterexample in the
[[theory/g2_divergence/L4874_half_source_normalized_price/analysis|source-price analysis]].
These controls refute those suppliers, not the conditional theorem or
a bound depending on the full ordinary original.
