---
name: theory/g0_cycles/L2816_common_prefix_trace_fold/_proof
desc: "Carry identity, complete integer closure, original-period decrease, decorated inverse and the source-language scope bound."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2816_common_prefix_trace_fold/_proof

For a nonempty positive-exponent word w=(e_0,...,e_(k-1)), let S_i be
the sum of the exponents preceding e_i, and put

\[
 C(w)=\sum_{i=0}^{k-1}3^{k-1-i}2^{S_i},\qquad
 D(w)=2^{\sum_i e_i}-3^k.
\]

Repeated substitution in 2^(e_i) x_(i+1)=3x_i+d gives
D(w)x_0=dC(w) on a closed word. Define C(empty)=0. Concatenation gives

\[
 C(pq)=3^{|q|}C(p)+2^{\sum p}C(q).
\]

All carries of nonempty words are positive odd integers. If D(w) divides
dC(w), every cyclic rotation also has integer anchor. Indeed, if the
first exponent is e and the rotated carry is C', direct expansion gives
2^e C'=3C(w)+D(w). Multiplying by d and using gcd(D(w),2)=1 transfers
the divisibility to C'. These integer anchors are odd because d, C' and
D(w) are odd. The literal rows therefore have exactly the indicated
2-adic exponents. For d>0 and D(w)>0 all anchors are positive. This uses
complete divisibility, including every prime power, not just radicals.

For the three tails in the statement, all lengths are 6 and all totals
are 10, and direct expansion gives

\[
 C(U)=1391,\quad C(V)=2471,\quad C(F)=1931,\qquad
 C(U)+C(V)=2C(F).
\]

Write l=length(P), B=sum(P), t=l+6, R=B+10, a=3^t, b=2^R,
D=b-a and E=b+a. The concatenation identity gives, for every P,

\[
 C(PU)+C(PV)=2C(PF).
\]

The admitted source has determinant b^2-a^2=DE and carry
aC(PU)+bC(PV). Positivity and d>0 force DE>0, hence D>0. Reducing
the full source admission modulo D gives

\[
 D\mid d\bigl(aC(PU)+bC(PV)\bigr)
   \quad\Longrightarrow\quad D\mid 2adC(PF)
   \quad\Longrightarrow\quad D\mid dC(PF),
\]

since gcd(D,2a)=1. The target PF is therefore a complete positive odd
integer cycle at the same forcing, by the rotation argument above.

The two half-boundary values obey

\[
 x=\frac{d(aC(PU)+bC(PV))}{DE},\qquad
 y=\frac{d(bC(PU)+aC(PV))}{DE}.
\]

Consequently

\[
 x+y=\frac{d(C(PU)+C(PV))}{D}=2\frac{dC(PF)}D=2z,
 \qquad y-x=\frac{d(C(PU)-C(PV))}{E}.
\]

These identities prove the mean anchor and the stated inverse. Retaining
the source word and phase reconstructs every source row. The inverse is
asserted only on an admitted source-target pair. There is no assertion
that all other target phases are synchronous averages of source phases.

The target PF contains exponent 1. A positive fixed point at forcing d>0
cannot have exponent 1, since 2x=3x+d would give x=-d. Thus the target is
nonconstant. Its actual period is at most t. The source hypothesis says
that its actual period is 2t, so the original lexicographic rank
(primitive odd period, maximum) strictly decreases, regardless of whether
the target maximum rises. A repeated source presentation would not justify
this comparison.

Finally, the source language has a stronger ordinary obstruction. Since
C(PU)-C(PV)=-1080*2^B, a source with d=1 would satisfy

\[
 0<|y-x|=\frac{1080\,2^B}{3^{l+6}+2^{B+10}}
       <\frac{1080}{1024}<2.
\]

But x and y would be odd integers, whose nonzero difference has absolute
value at least 2. This contradiction excludes this word language without
assuming source primitivity or leastness. It does not exclude an arbitrary
source word, and the common-prefix fold by itself proves no coverage theorem.

For comparison with the multiplier-five controls, the carry polynomial
at multiplier m satisfies

\[
 C_m(U)+C_m(V)-2C_m(F)
 =-8(m-3)(m^3+4m^2+8m+16).
\]

It equals -4496 at m=5, so the displayed fold identity does not transfer
unchanged to 5x+1. Positive 3x-1 and negative 3x+1 controls are outside
the theorem's simultaneous positivity and positive-forcing hypotheses.
