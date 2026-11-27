---
name: theory/g0_cycles/L2809_delayed_integer_cycle_compiler/_proof
desc: "A prefix-filtering transducer extends compatible signed integer rows, with explicit zero-tail positivity and source inverses."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2809_delayed_integer_cycle_compiler/_proof

***

## Finite extension

Read the first h low bits and retain exactly the input/output pairs matching
that input prefix. Store each remaining input shifted right by h, and its
unshifted output. For every subsequent input bit, discard rows whose next
input bit differs. The remaining next output bits agree: after h+j input
bits have matched, pairwise compatibility forces the first j output bits
to agree. Emit that bit and right-shift both stored coordinates. If no row
remains, emit zero forever, except that the first emitted bit is 1. All
prescribed outputs are odd, so the first-bit rule agrees on every retained
row as well.

There are finitely many states. There are finitely many record subsets;
every signed integer coordinate eventually shifts to 0 or -1. Include the
empty state and a flag for the first output. The h initial prefix states
also form a finite tree. Following input x_i never discards its own row and
emits precisely y_i. Shared input prefixes of length h+j force shared
output prefixes of length j, proving the metric bound. Conversely every
machine of the stated read/write form has this prefix property, so its
prescribed rows necessarily obey the inequality.

For a positive integer input, the input bits eventually become zero. Every
negative prescribed input row is eventually discarded. A remaining positive
row has positive integer output, whose high bits eventually vanish. If
all rows are discarded, all later output bits vanish by construction.
Thus the output is an ordinary nonnegative integer. Its first bit is 1,
so it is positive and odd. This proves positivity globally, not by sampling.

## Prime source and exact delay

Put p=186793,d=13p,K=15,w=(1^12,2,3,7), A=24. With S_i=sum_(j<i)e_j,
the literal fixed point and every subsequent phase are

    C_w=sum_(i=0)^(K-1) 3^(K-1-i) 2^S_i,
    X_0=d C_w/(2^A-3^K),   X_(i+1)=(3X_i+d)/2^e_i.

Here 2^A-3^K=d, so the source is a native integer cycle. Its minimum is
14455403 and maximum 2188171493. The target row Y_i=p z_(i mod 5) uses
z=(211,323,491,743,1121), an exact forcing-13 cycle with word (1,1,1,1,4).
Its rows have native forcing d, actual period 5, and smaller maximum.

The two source phases X_0=14455403 and X_1=22897259 have difference of
valuation 12. The corresponding target difference is 112p, of valuation 4.
Hence h>=8. Checking every pair gives h=8. The prefix construction has 328
reachable output states, excluding the initial prefix tree. Including the
50 identity controls listed on the card still permits h=8 and gives 480
reachable output states. The retained evidence recomputes these finite
facts and all literal valuations.

This map fails global commutation under forcing d already at input 1:
f(U_d(1))=1, whereas U_d(f(1))=303539. Thus global integer positivity and
commutation on the source are distinct properties.

## Inverse information

The unlabelled map is not injective: three source phases lie over each
target phase, and finite machines may have infinite fibres. The original
primitive source word and phase index recover the source by its literal
fixed-point formula. This is a finite decorated inverse on the given cycle,
not a finite-fibre inverse of the global map.

The weighted construction in the research sketch gives a more informative
inverse. Suppose q=3^h,0<c<q and
s=(cX_i+(q-c)X_j)/q has an actually verified transient into the target.
Reverse its actual transient exponents via z->(2^e z-d)/3 to recover s.
For the original source arc i->j, let r be its length, E its exponent sum
and C_arc its carry, so 2^E X_j=3^r X_i+d C_arc. Then

    X_i=[q 2^E s-(q-c)d C_arc]/[c2^E+(q-c)3^r].

The denominator is positive. The original primitive word and forcing then
recover all source phases, whose actual valuations and closure must be
checked. No independently supplied second source value is used. The
target-phase/source-phase decoration still distinguishes the three lifts.
The seven retained inputs pass this inverse and all forward guards; no
uniform existence of such a weight is inferred.
