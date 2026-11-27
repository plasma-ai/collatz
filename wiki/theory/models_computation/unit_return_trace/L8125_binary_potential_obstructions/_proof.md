---
name: theory/models_computation/unit_return_trace/L8125_binary_potential_obstructions/_proof
title: "Obstructions to fixed binary-window and moment potentials — proof"
desc: "Exact cyclic-word ranks and a positive rational dependence rule out the specified globally monotone potentials."
created: 2026-10-27T16:48:27Z
updated: 2026-10-27T16:48:27Z
---

# Obstructions to fixed binary-window and moment potentials — proof

***

The attempted potential uses the fact that multiplication by the **whole**
threshold \(Q_i=2^{a_i}\) shifts a finite binary word. This property fails
for threshold 10. For \(h\ge1\), let \(F_h(n)\) count every nonzero
length-\(h\) binary window of \(n\), padded with zeroes in both directions.
It is a vector with \(2^h-1\) entries and

\[
 F_h(2^a n)=F_h(n).
\]

For real weights \(w\), write \(W(n)=w\cdot F_h(n)\). A dyadic unit
cycle would satisfy

\[
 \sum_i\bigl(W(3x_i+1)-W(x_i)\bigr)=0.                    \tag{13.1}
\]

A globally nonincreasing such potential, with a strict step on every
nonterminal cycle, would supply the missing sign for this proposed
carry-boundary evaluation. This is a concrete attempted sufficient
condition, not a necessary property of every possible trace separator.

Exact transitions refute a strict one-step version: the exact transitions
\(25\to19\), \(1489\to1117\), and \(2849\to2137\) have identical window
vectors on both ends for lengths 4, 6 and 7 respectively. A stronger
argument disposes of the weak monotonicity repair in a specified
range.

**Finite-window obstruction, with exact finite certificates.** For every
\(1\le h\le10\), if

\[
 W(3n+1)\le W(n)\quad\hbox{for every positive odd integer }n,
\]

then \(W(n)=0\) for every positive integer \(n\). The same holds with
the inequality reversed. This is an obstruction to the named potential
class, not a proof or refutation of the cycle conjecture.

**Reduction to finite integer linear algebra.** Fix an odd \(N\ge h\),
put \(M=2^N-1\), and let \(C_h(a)\) count windows cyclically in the
length-\(N\) word for \(1\le a<M\). Rotate the word so that it is odd,
which changes neither cyclic count vector. Repeat this word \(k\) times:

\[
 n_k=a\frac{2^{Nk}-1}{M}.
\]

If \(3a=b+tM\), where \(1\le b<M\) and \(t\in\{0,1,2\}\), then

\[
 3n_k+1=b\frac{2^{Nk}-1}{M}+t2^{Nk}+(1-t).
\]

The additions or subtractions at the two ends alter only a bounded number
of digits, independent of \(k\): the repeated nonzero word \(b\) is not
the all-ones word. Therefore

\[
 W(3n_k+1)-W(n_k)
   =k\,w\cdot(C_h(3a\bmod M)-C_h(a))+O(1).                \tag{13.2}
\]

Global monotonicity forces each slope in (13.2) to be nonpositive.
Because \(N\) is odd, multiplication by three permutes the nonzero residues
modulo \(M\). The slopes telescope on each permutation cycle, so every
one must be zero.

Every cyclic count difference is a circulation on the binary de Bruijn
graph of order \(h-1\). Remove the all-zero loop, whose weight is zero.
The graph stays connected; its circulation space has dimension
\((2^h-1)-2^{h-1}+1=2^{h-1}\). Exact elimination modulo the prime
1,000,003 certifies that the displayed differences span this entire space
for \(h=1,\ldots,10\), taking \(N=2h+1\). The certified ranks are

\[
 1,2,4,8,16,32,64,128,256,512.
\]

The saved witnesses name the integer words furnishing independent rows;
no floating-point rank is used. A full rank modulo a prime is a lower bound
for rational rank, and the circulation-space dimension is the matching
upper bound. Finally every padded finite word \(F_h(n)\) is a closed walk
from the zero vertex back to itself, hence is in that space. A weight
annihilating the space has \(W(n)=0\). This proves the claim at exactly the
displayed range of window lengths. No assertion for all \(h\) is inferred
from the finite ranks.

### Repair with ordinary height moments: also false in the tested class

To leave the bounded-window class, normalize to the odd part of \(n\) and
add four functions of all its occupied bit positions \(S(n)\):

\[
 \max S(n),\quad \sum_{j\in S(n)}j,\quad
 \sum_{j\in S(n)}j^2,\quad
 \sum_{i<j,\ i,j\in S(n)}(j-i).                            \tag{13.3}
\]

These retain ordinary height and distances between arbitrarily separated
bits. The tested class is an arbitrary real linear combination of (13.3)
and length-four window counts. It still admits **no nonzero globally
monotone potential**.

An explicit positive dependence proves this. For every odd
\(3\le n\le4095\), form the 19-coordinate vector
\(\Delta_n=F(n_{\rm next})-F(n)\), including the four moments. Start with
weight 1 on all 2,047 vectors, and add the positive rational weights in
`assets/height_weights.json` in the shared evidence to twelve of them. Their weighted sum is
exactly zero. A separately implemented pure-integer verifier clears the common denominator
43,960, checks every sum and positivity, and certifies rank 12 modulo
1,000,003. Floating-point optimization only found the proposed witness;
it is not the warrant for its use.

The space of functions represented by these features has dimension 12:
the window part has dimension 8, and the four moments are independent
modulo that part. For the latter assertion, evaluate a putative relation
on \(1+2^k\) and \(1+2^k+2^\ell\), with both gaps larger than four.
Window vectors are constant as the gaps vary. The quadratic coefficient
must vanish; variation in \(k,\ell\) then kills the other three moment
coefficients. Thus the rank-12 differences span the function space.
If all potential differences had one sign, the positive zero-sum witness
would force each to be zero; the full rank would force the potential itself
to vanish identically. This proves failure of this particular nonlocal
moment repair, rather than merely finding a bad choice of coefficients.

### Controls and scope of the carry attempt

On the dyadic production-five cycles the corresponding sums for
\(5n+1\) are exactly zero; they are also zero for \(3n-1\) on both sign
cycles. On the rational fixtures, after inputs 5 and 7 respectively, the
zero identities are for \(3n+d\), not for \(3n+1\). On threshold 10 the
production-three unit sum is instead
\(F(155)-F(31)\ne0\): actual dyadic division takes 103 to 155, whereas
the extra odd divisor five in threshold 10 takes it to 31. All these vector
identities, including (13.3), were checked exactly.

Thus this repair did use full dyadic thresholds and ordinary finite binary
words, rather than just evenness or 2-adic classes. It failed at the proposed
global sign of its boundary energy. The obstruction does not cover
profile-dependent weights, nonlinear observables, windows whose width
grows with height, or genuinely height-dependent corrections.

## Verification standing

Author-recorded mathematics. All exact finite checks are rerunnable from the retained evidence. They are not independent review; no unexamined paper is used as a premise.
