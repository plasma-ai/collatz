---
name: theory/models_computation/pair_trace/L6020_high_clock_unequal_join/_proof
desc: "Exact word carries, the incoming modulus nine, and prefix clock bounds prove the unequal-count join family."
tags: []
sources: []
created: 2026-10-26T22:10:27Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/pair_trace/L6020_high_clock_unequal_join/_proof

***

For a binary word \(b\) of length \(m\), with \(p\) ones, write
\[
 T_b(s)=\frac{3^p s+C_b}{2^m}.
\]
Appending a zero leaves its carry unchanged; appending a one at
position \(i\), numbered from zero, replaces \(C\) by \(3C+2^i\).
The parity word of an integer through length \(m\) is uniquely
determined by its residue modulo \(2^m\). Consequently, if \(s,x\)
are positive integers and \(3^p s+C_b=2^m x\), then \(b\) is
the actual word of \(s\). This also follows by induction on the first
bit: the congruence modulo two forces that bit, after which the
remaining congruence is divided by two. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

For \(w=1^k00\) and \(v=1101^{k-1}01\), the recurrence gives
\[
 C_w=3^k-2^k,\qquad
 C_v=13\cdot3^k-2^{k+2}.
\]
Thus, at the actual endpoint \(x=T^{k+2}(n)\),
\[
 2^{k+4}x-C_v
 =4(3^k n+C_w)-C_v
 =3^k(4n-9)=3^{k+2}z.                         \tag{1}
\]
The hypothesis \(9\mid n\) makes \(z\) integral. The actual word
\(w\) implies \(n\geq2^k-1\geq15\), so \(0<z<n\).
Equation (1) therefore verifies the whole head \(v\), including
all its intermediate parities.

To expose the incoming guard, first use the shorter head
\(b=1^{k-1}01\). Its carry is \(3^k-2^{k-1}\), and its source
into \(x\) is \(y=(n-1)/2\). Prepending \(110\), whose carry is
five, asks for
\[
 z=\frac{8y-5}{9}=\frac{4n-9}{9}.
\]
Its full additional guard is \(9\mid n\); integrality of the shorter
head alone does not discharge it.

For \(w\), the clocks first rise through the odd run and then fall
to \(3^k/2^{k+2}>1\). For \(b\), the only possible low point
after its odd run is \(3^{k-1}/2^k>1\); its last odd step raises
the clock. The incoming \(110\) has successive clocks
\(3/2,9/4,9/8\), so every prefix of \(v=110b\) is also
noncontracting. The endpoint clock ratio is
\[
 \frac{3^{k+2}/2^{k+4}}{3^k/2^{k+2}}=\frac94.
\]

For existence, set
\[
 r_k=2^k\begin{cases}1&k\text{ even},\\3&k\text{ odd}\end{cases}-1.
\]
Exactly the integers \(n=r_k+2^{k+2}j\), \(j\geq0\), have the
initial word \(w\). Indeed after the first \(k\) odds, two zeros
require \(3^k(n+1)/2^k\equiv1\pmod4\).
Since \(2^{k+2}\) is invertible modulo nine, exactly one class of
\(j\) modulo nine makes \(9\mid n\). This supplies the family
for every \(k\), while \(3^k/2^{k+2}\) tends to infinity.

The physical source height is explicit:
\[
 L_N(n)=\frac{x}{3^k/2^N}=n+1-(2/3)^k,\qquad
 \frac94 z=n-\frac94.
\]
Thus a fixed upper bound on \(L_N(n)\) bounds both \(n\) and \(k\)
in this family. Unbounded clocks across growing starts do not
supply the all-horizon bound for one original start.

For example, \(n=63,z=27,x=182,N=8,M=10\).
The head from 27 includes its actual visits to 31 and 47.
This is a gain for 63, not an earlier gain for 27.

## Controls

For the same word shapes in the map \(ax+1\), direct summation of
the carries gives
\[
 (a-2)(4C_w(a)-C_v(a))
 =-a^{k+2}-(a-3)2^{k+2}.                       \tag{2}
\]
At \(a=5\) the right side is nonzero modulo five. Hence the
replacement fails even its first factor of the full \(5^{k+2}\)
conductor. At \(3x-1\), these finite word identities do not exclude
the cycle \(5,7,10\); no global convergence conclusion is drawn.
