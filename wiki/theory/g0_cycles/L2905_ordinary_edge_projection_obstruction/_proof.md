---
name: theory/g0_cycles/L2905_ordinary_edge_projection_obstruction/_proof
desc: "Two exact positive edge certificates and the resulting obstruction to strict linear feature-potential descent."
tags: []
sources: []
created: 2026-10-26T09:00:00Z
updated: 2026-10-26T09:02:55Z
---

# theory/g0_cycles/L2905_ordinary_edge_projection_obstruction/_proof

For an edge \(x\to y=F(x)\) define its actual boundary
\(\delta_y-\delta_x\), where \(\delta_n\) denotes a unit mass at n.
A positive weighted family has boundary
\(B(n)=\sum_{x\to y}w_{xy}(1_{y=n}-1_{x=n})\).
A cycle has B identically zero. The certificates below instead have nonzero
B while specified linear projections of B vanish.

## The simple certificate

The 22 inputs are

\[
11,25,29,41,65,79,103,127,175,191,247,263,275,295,343,443,
541,721,833,901,931,961.
\]

Their respective exact odd successors are

\[
17,19,11,31,49,119,155,191,263,287,371,395,413,443,515,665,
203,541,625,169,1397,721.
\]

Every input is at least five, odd and prime to three; every successor exceeds
one. For each pair \(3x+1=2^e y\), with e positive and y odd. Both lists
have distinct entries. Direct integer addition, squaring and prime
factorization give

\[
\sum x=\sum y,\qquad \sum x^2=\sum y^2,\qquad \prod x=\prod y.
\]

The lists differ: 17 occurs only on the successor side. The machine-readable
certificate `evidence/assets/simple22.json` records every pair and exponent;
the checker recomputes the equations and balances rather than reading a
cached verdict. These finite equalities are the complete certificate.

## The residue-tagged certificate

The 51 quadruples (x,y,e,w) in `evidence/assets/tagged51.json` have distinct
inputs between 7 and 1885, with every w a positive integer. They obey the
same literal edge relation, and their weights sum to 2099311. The following
integer sums vanish for each indicated parameter:

\[
\begin{aligned}
&\sum w(y^s-x^s)=0 &&(s=1,2),\\
&\sum w(1_{y\equiv r}-1_{x\equiv r})=0 &&(r\bmod12),\\
&\sum w\bigl(v_p(y)1_{y\equiv r}-v_p(x)1_{x\equiv r}\bigr)=0
&&(p\text{ prime},\ r\bmod12).
\end{aligned}
\]

Only primes dividing the finitely many endpoints can contribute; exact trial
division enumerates all of them. The retained checker verifies every sum.
Their actual boundary is not zero: at n=7, outgoing weight 67048 and incoming
weight 14126 give B(7)=-52922. Thus the projected balance is not a circulation.

## Consequence for potentials

For a potential V in the statement, multiply the individual drifts
\(V(y)-V(x)\) by the positive weights in the 51-edge certificate and sum.
All terms vanish by the displayed balances. Although arbitrary prime
coefficients are allowed, only a finite union of prime supports occurs, so
this rearrangement is a finite sum. Its total is zero. If every one of the
51 drifts were strictly negative, their weighted sum would be strictly
negative, a contradiction. Strict decrease on all of D is therefore
impossible for this potential family.

## Exact scope

This argument uses actual positive ordinary 3x+1 edges and preserves literal
offset one. It neither supplies nor rules out nonlinear potentials,
inequalities conditioned on a cycle, additional feature interactions or constraints
retaining each shared integer value. In particular it is not an obstruction
to every use of prime valuations or residue information.

The accepted 3x-1 and 5x+1 cycles are not excluded: the assertion is a failure
of a specified pointwise 3x+1 potential, not a universal no-cycle theorem.
The exact evidence separately closes those controls and the negative 3x+1
cycles. Positivity and integrality are present in the certificate itself;
what is absent is zero boundary on full integer states. The proof is
author-recorded, without an independent tier.
