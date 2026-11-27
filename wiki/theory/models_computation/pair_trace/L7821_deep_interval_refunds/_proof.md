---
name: theory/models_computation/pair_trace/L7821_deep_interval_refunds/_proof
desc: "Proof of L7821 with complete source, interval and standing qualifications."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7821_deep_interval_refunds/_proof

***

## Shifted free donor families

Fix an even \(\ell\ge 2\), and write \(2^\ell  z+1=a3^k\).
For \(1\le j\le k\), put \(u_j=2^ja3^{k-j}-1\) and lift it to
\(y_j=2^{m_j}u_j\in [2^\ell  z,2^{\ell +1}z)\) by the least power of two.
The guarded word \(0^{m_j}1^j0^\ell\) stays below its original source.
Its full affine data are

\[
h_j=\frac{3^j}{2^{m_j+j+\ell}},\qquad
b_j=2^{m_j}(3^j-2^j),\qquad
2^{m_j+j+\ell}z=3^jy_j+b_j.
\]

Keep only first-hit words and sum the disjoint dyadic source families,
including the dyadic family of \(z\). Call this supplier \(R_\ell(z)\).
Put \(s=v_3(2^\ell -1)\). If \(k>s+2\ell\), an odd-block early hit
would imply

\[
a3^{k-i}(2^{i+\ell}-3^i)=2^\ell-1.
\]

Divisibility forces \(i\ge k-s>2\ell\) (also for \(i=k\)), making the
left factor negative. Initial halvings exclude at most one odd part.
The same source-interval estimate as L7820 gives

\[
R_\ell(z)\ge\frac43+
 \frac{k-1}{3\cdot4^\ell}(1-2^{-k})^2.                 \tag{1}
\]

For fixed \(\ell\) this is unbounded in \(k\). Distinct \(j\) are
separated by \(v_2(u_j+1)=j\). Even across different \(\ell\), equal odd
parts would force equal \(j\) and then equal \(2^\ell  z\); thus no
geometric tiling or double counting is hidden here.

## Complete physical-interval supplier

Explore the exact inverse first-hit tree from \(z\) through \(2z\)
inside \([1,Y_z]\), retaining full affine coordinates and the largest
actual intermediate value. Keep a node \(y\) exactly when that maximum
is at most \(y\). A qualifying source \(y\le Y_z\) cannot leave this
interval; exploring the finite set with first-hit guards is complete.
Add the self-source and the exact remaining dyadic tail. Every selected
source is free under every record-only discount, so this defines a paid
supplier. Positive carry gives

\[
0\le R_0(z)-\widehat R_z
 \le\sum_{y>Y_z}\frac{z^2}{y^2}
 \le\frac{z^2}{Y_z}\le\frac1z.                       \tag{2}
\]

Use proportional incoming discount
\(\lambda_z=\max(0,g_z^6-\widehat R_z/A_z)\) when \(A_z>0\), then add
birth one. The removed amount is at most
\(\widehat R_z+(1-g_z^6)A_z\), so L7818 proves Bellman payment and finite
initial charge. The interval is a source census, not an assumed excursion
bound. Coercivity is a separate open limit.

## Finite positive inverse templates

Fix \(q\in\mathbb N_{>0}\). An inverse word has actual source
\(y=(2^mq-b)/3^o\). Retain it only when all its nonempty inverse prefixes
have coefficient \(2^m/3^o<1\). Every retained state is a positive
integer at most \(q\). A repeated state would create a positive cycle
containing \(q\), hence a nonempty inverse return to \(q\) before or at
that repetition. Such a return obeys
\((2^m-3^o)q=b>0\), so its coefficient exceeds one and was blocked.
Determinism also prevents two different retained first-hit paths for the
same source. The tree therefore has at most \(q\) vertices. This uses
positive carry, not the Collatz conjecture.

Take \(K\) greater than every retained odd count. For
\(Z\equiv q\pmod{3^K}\), each retained source is the full expression
\((2^mZ-b)/3^o\); its mod-3 eligibility agrees with that at \(q\).
It is positive for \(Z\ge q\), and lies below \(Z\).
Every blocked next branch has coefficient greater than one; it lies
outside \([1,Z]\) as soon as

\[
Z>\frac{b}{2^m-3^o}.
\]

There are finitely many such thresholds. Beyond their maximum the
retained tree is exactly the complete first-hit inverse tree in \([1,Z]\).
All affine thresholds are imposed; carry-only singletons are not deleted
by approximation. Its mass is the constant
\(M_q=\sum_{\mathrm{template}}(3^o/2^m)^2=U_Z\).

## Arbitrarily deep noncyclic resets

Take \(q=3^r-1\). Its template contains \(r\) all-odd inverse steps
ending at source \(2^r-1\), hence \(M_q\ge(9/4)^r\).
The powers of 4 exhaust the units equal to 1 modulo \(3^K\): elementary
lifting gives \(v_3(4^{3^j}-1)=j+1\), hence order \(3^{K-1}\).
As \(q\equiv -1\pmod 3\), choose even \(\ell\ge 2\) with
\(2^\ell  q\equiv -1\pmod{3^K}\). For arbitrarily large \(k\ge K\), set

\[
Z_k=2^{3^{k-1}-\ell}.
\]

Its exponent is positive and odd. Lifting gives
\(v_3(2^\ell  Z_k+1)=k\), and \(Z_k\equiv q\pmod{3^K}\).
It is a power of two greater than 2, so its odd predecessor and every
nontrivial first-hit source in the template are noncyclic. Beyond the
affine thresholds, \(U_{Z_k}=M_q\). The transplanted all-odd ancestor
\(2^r(Z_k+1)/3^r-1\) sets \(r\) consecutive actual records ending there.

The shifted base sources eventually lie inside \(Y_{Z_k}\), but their
dyadic families are infinite. Use the complete omitted-source bound \(2\),
not a claim that every family member lies inside the interval:

\[
\widehat R_{Z_k}\ge R_\ell(Z_k)-1/Z_k.
\]

For large \(k\), \(1\) makes this exceed \(M_q\). Since
\(A_{Z_k}\le U_{Z_k}-1=M_q-1\), the recurrence has \(W_{Z_k}=1\),
regardless of earlier discount allocation. Each intermediate state in
the fixed finite template is a positive affine function of \(Z_k\).
Its carry factors tend to one, so \(U_{g,Z_k}\to M_q\).
Letting \(r\) vary disproves every uniform positive comparison with
\(U\) or \(U_g\). The original source changes with the family; no
fixed-source coercivity follows.

## Exact first tests and controls

The evidence reconstructs complete templates for \(q=2,8,26,80,242\).
Their source counts are \(2,4,8,9,33\), and their masses are
\(13/4,613/64,130357/4096,235333/4096,
367101832645/1073741824\). Complete noncyclic transplants use powers of
two with exponents \(7,21,9,27,72981\), checking every boundary guard.

A separate actual endpoint \(Z=(3^{131072}-1)/64\) has 207739 bits,
exactly four interval ancestors and \(U_Z=613/64\). The lower bound \(1\)
minus \(1/Z\) exceeds \(U_Z\), forcing an actual reset. Selected complete
guards are checked by the exact odd-run formula. No convergence claim
is made for this particular large integer; noncyclicity belongs to the
power-of-two family proved above.

For \(3x-1\), the cycle \(10\to5\to7\to10\) has inverse-prefix
coefficients \(2/3,4/9,8/9<1\), so the positive-template proof fails
as it must. The limited termination fact also holds for positive carry
with multiplier 5, but supplies no coercivity there. Its ordinary cycle
\(1,3,8,4,2\) remains intact.
