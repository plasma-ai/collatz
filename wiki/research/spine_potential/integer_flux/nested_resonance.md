---
name: research/spine_potential/integer_flux/nested_resonance
desc: |
  Nested unique resonances expose the exceptional pair tested by L1541.
tags: []
sources: []
created: 2026-10-26T06:20:00Z
updated: 2026-10-26T06:20:00Z
---

# research/spine_potential/integer_flux/nested_resonance

***

This is an author-side algebraic refinement of the pole attempt, not a
uniform potential estimate. It preserves the ordinary positive integer
arguments which the failed envelope norm discarded.

After suppressing leading ones, a word with two zeros has the form
0 1^j 0 1^k, with pole

\[
\rho_{j,k}=-1+\frac{3^k}{2^{k+1}}
+\frac{3^{j+k}}{2^{j+k+2}}
=-1+\frac{3^k(2^{j+1}+3^j)}{2^{j+k+2}}.
\]

The j=0 case is already a one-zero pole: rho_(0,k)=rho_(k+1). This is
the exact collision F0(F0(-1))=F1(F0(-1))=-1/4, with different word
weights retained. For j>=1 the parenthesized numerator is a 3-adic unit.
Write n+1=3^t u, 3 not dividing u. If k is not t, the valuation of
n-rho_(j,k) is min(k,t). At k=t, put

\[
M=2^{t+1}u-1=3^d v,\quad 3\nmid v,
\qquad e=v_3(2^{d+1}v-1).
\]

Then

\[
v_3(n-\rho_{j,t})=
t+v_3(2^{j+1}M-3^j)
=t+\begin{cases}\min(j,d),&j\ne d,\\d+e,&j=d.\end{cases}
\]

The integers defining M and e are positive; the displayed even-minus-odd
expression cannot vanish. Thus after the unique outer resonance k=t
there is a unique possible inner resonance j=d. Bounding both valuations
independently loses this correlation.

The associated maximal-resonance map is

\[
R(n)=\frac{2^{t+1}(n+1)}{3^t}-2,\qquad t=v_3(n+1).
\]

It has positive even integer values, and the next depth is
v3(R(n)+1)=d. It is also an actual inverse Collatz branch: from R(n),
one even step followed by t odd steps returns to n. Consequently it must
not be modeled as a fresh random residue at every stage.

The other terms of the exact last-zero recurrence have arguments
N_k=2^{k+1}(n+1)/3^k-2. For k<t they are 1 modulo 3, so
H(N_k)=64+aH(2N_k). If k<=t-2, direct valuation gives
v3(2N_k+1)=1. At k=t-1 it gives

\[
2N_{t-1}=3R(n)+2,
\qquad v_3(2N_{t-1}+1)=1+d.
\]

This separates a collection of depth-one terms from the two exceptional
arguments R(n) and 3R(n)+2. It is a concrete possible organization of a
multi-zero estimate. It does not show that their repeated costs contract.
The already proved envelope counterexample still applies, so a bound must
use this particular correlated source, rather than all functions in that
envelope class.

The first exact test, `evidence/main.py`, checks 1100 instances of the
two-zero valuation formula. Its separate diagnostic follows R from every
start 1 through 10000 with a 500-step cap. Starts 1 and 2 reach the fixed
point 2; the other 9998 reach a multiple of 3, where H is exactly 100.
There is no exhausted cap or other cycle in that range. The longest
observed path has 14 steps, starts at 6922, and terminates at 51138, so
ordinary height is not decreasing. None of these finite observations is
a universal termination assertion about R or a proof about T.

The arithmetic test was whether the exceptional pair and the depth-one
terms can be bounded together at unbounded zero count. The continuation
in [[theory/spine_potential/L1541_resonance_pair_noncontraction/_index|L1541]] gives their exact collapse to a depth-one return
equation and an actual-source counterfamily to uniform pair contraction.
The stronger nonuniform estimate remains unproved. Universal termination
of R is neither assumed nor asserted necessary for such a bound.
