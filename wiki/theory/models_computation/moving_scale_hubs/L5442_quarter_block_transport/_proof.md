---
name: theory/models_computation/moving_scale_hubs/L5442_quarter_block_transport/_proof
title: "Complete quarter-power transport with low endpoints paid \u2014 proof"
desc: "A capped quarter-power potential isolates a complete high-endpoint budget; all lower endpoints and two initial blocks are controlled."
created: "2026-10-27T03:37:00Z"
updated: 2026-12-09T08:21:53Z
---

# Complete quarter-power transport with low endpoints paid — proof

***

All notation is as in the statement. A source is stopped at its first value
\(\ge H\), or at its first visit to the minimum of its eventual internal cycle
when it does not exit. It visits no state twice before that stop: a repetition
would already have traversed the cycle minimum. Thus the finite graph below
\(H\) absorbs every source within at most \(H\) blocks. Merged integer masses
retain the number of their original sources. At complete absorption,

\[
Q_{\rm final}=H^{1/4}N(R,H)\le Q_0+U,
\qquad Q_0=\sum_{n=1}^{R-1}n^{1/4}\le R^{5/4}.
\]

Write \(\lambda=\log_2 3\). Exact parity coding gives
\(T^k(r+2^kz)=b+3^o z\), with \(0\le r<2^k\) and \(0\le b<3^o\),
where \(o\) is the number of odd inputs. The bound on \(b\) follows with
the coding induction: before the next step a lifted representative has image
less than \(2\cdot3^o\); its even or odd update has image respectively less
than \(3^o\) or \(3^{o+1}\). The \(R\) residues give all words once.
(This parity-vector residue bijection and affine iterate law along residue classes are [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], and [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)
Cycle killing can only decrease the first-block moment, and \(R^3>3^k\), so

\[
Q_1\le\sum_{o=0}^k\binom ko3^{o/4}=(1+3^{1/4})^k<R^{5/4}.
\]

The last inequality follows from \(3^{1/4}<4/3\) and \((7/3)^4<32\).
For a live first image \(v<3^o\), integrality gives \(v+1\le3^o\).
Every value in an own-length block from \(v\) is at most
\((v+1)^\lambda\): iterate
\(T(x)+1\le(3/2)(x+1)\), and use the block length at most \(\log_2v\)
for \(v\ge2\); the value 1 is killed. Therefore

\[
Q_2\le(1+3^{\lambda/4})^k\le(41/16)^k=o(R^{11/8}).
\]

The exact comparisons are \(3^5<2^8\), \(9\cdot16^5<25^5\), and
\(41^8<2^{43}\). The largest possible first image satisfies \(v+1\le3^k\),
so the second block's peak is at most \(R^{\lambda^2}<R^3\). The first
block's peak is at most \(3^k-1\). Neither can exit to \(H\).

For every later block-start value \(v\), the simple-path property gives
\(\sum_{j\ge1}m_j(v)\le R-1\). Put \(d_j(v)=F_j(v)^{1/4}-v^{1/4}\),
where \(F_j\) is 0 for a killed source, \(H\) for an upper exit, and the
actual live endpoint otherwise. Capping never raises a peak. Hence

\[
\begin{aligned}
L_+&=\sum_{j\ge1,v\le B}m_j(v)(d_j(v))_+
 \le R\sum_{v\le B}(v+1)^{\lambda/4}
 \le2R B^{7/5}\le2R^{27/20},\\
L_-&=\sum_{j\ge1,v\le B}m_j(v)(-d_j(v))_+
 \le R\sum_{v\le B}v^{1/4}\le R B^{5/4}\le R^{21/16}.
\end{aligned}
\]

The case \(v=1\) contributes no positive cost; alternatively its one-step
peak is at most \((1+1)^\lambda\). All sums include the complete future,
and no factor proportional to a time cutoff appears on the right.

At each stage split its potential change into the sum over \(v>B\) and over
\(v\le B\). The inequalities \((x+y)_+\le x_++y_+\) and
\(x_+\le(x+y)_++(-y)_+\) give the two inequalities involving \(V_{\rm hi}\).
The first-block cost is \(O(R^{5/4})\), and both low exponents are below
\(11/8<45/32\), proving the stated equivalences at those exponents.

By [[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|L5440]], cofinal \(U=o(R^{45/32})\) gives
\(N(R,R^3)=o(R^{21/32})\) and boundedness. An eventual
\(U=O(R^{11/8})\) gives \(N=O(R^{5/8})\), and its record exponent is
\(3(21/32)/(21/32-5/8)=63\). No upper estimate for \(U\) is proved.

The visit argument and low-endpoint estimate also hold for \(3x-1\). For
\(5x+1\), \(\log_2 5<7/3\) gives low positive cost \(O(R^{67/48})\),
still below \(R^{45/32}\). The low payment alone is therefore not the
separating input. The complete count consumer uses the ternary boxed floor.
