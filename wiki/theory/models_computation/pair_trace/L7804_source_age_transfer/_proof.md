---
name: theory/models_computation/pair_trace/L7804_source_age_transfer/_proof
desc: "Proof of L7804: Source-dependent first-hit ages give unconditional coercivity and an exact renewal demand for the trace Bellman inequality."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7804_source_age_transfer/_proof

***

## Coercivity without an orbit-growth hypothesis

Let \(\tau_x(y)\) and \(h_x(y)\) denote first-hit ages and clocks.
The source comparison \(h_x(y)/x\le1/y\), and the self-source
\((y,\tau,h)=(x,0,1)\), give
\(x^{-2}\le f_q(x)\le\zeta(2)\).
For each fixed source \(y\), its first-hit age tends to infinity as
the visited endpoint tends to infinity: only finitely many endpoints are
visited in a bounded time. Thus its summand tends to zero, whether that
source's orbit is bounded or divergent. Domination by \(y^{-2}\)
allows summation, giving \(f_q(x)\to0\). Consequently
\(\Phi_q=f_q^{-1/4}\) is coercive and \(\Phi_q(x)\le\sqrt{x}\),
with initial charge at most \(\zeta(3/2)\).

The age weights are inside an observable evaluated against the original
trace; they do not alter its initial weights \(\mu_0(y)=y^{-2}\).
Their use does not by itself give a Bellman inequality.

For the explicit choice \(A_y=2^y\), put
\(b=\log_{3/2}(x+1)\) and
\(Y=\lfloor\tfrac12\log_2 b\rfloor\).
Since \(T^t(y)+1\le(3/2)^t(y+1)\), for sufficiently large \(x\)
and \(y\le Y\) any hit has \(\tau\ge b/2\), while
\(A_y\le\sqrt b\). Therefore

\[
f_A(x)\le\frac{2\zeta(2)}{\sqrt b}+\frac1Y.                \tag{1}
\]

This yields slow coercivity \(\Phi_A(x)\gg(\log\log x)^{1/4}\).
No polynomial excursion rate is assumed.

## Exact source transfer

For a noncyclic input \(x\) and \(z=Tx\), every source hitting
\(x\) first hits \(z\) exactly one step later. An earlier visit
to \(z\) followed by a visit to \(x\) would make \(x\) cyclic.
Its clock becomes \(c(x)h_x(y)\), and its age weight loses exactly

\[
\Delta q_y(t)=\frac{A_y}{(A_y+t)(A_y+t+1)}.
\]

The other sources at \(z\) are disjoint from these sources. Their
normalized contribution \(B_A(x)\) includes the source \(z\) at
age zero, since \(z\) cannot reach a noncyclic predecessor \(x\).
This proves

\[
f_A(z)=g(x)^2(f_A(x)-d_A(x))+B_A(x),\qquad B_A(x)\ge z^{-2}. \tag{2}
\]

All sums converge by the same \(y^{-2}\) comparison. Since
\(\Phi_A=f_A^{-1/4}\), the trace inequality
\(g^2\Phi_A(z)\le\Phi_A(x)\) is precisely
\(f_A(z)\ge g^8 f_A(x)\). Substitution in (2) gives the asserted
demand.

If \(x=2z\) and \(z\not\equiv2\pmod3\), there is no other
predecessor of \(z\); its only new source is \(z\) itself.
Thus \(B_A=z^{-2}=4/x^2\) and the demand is \(D_A(x)\le4\).
If \(x\) is odd and \(z\) is noncyclic, the other predecessor
is the actual integer \(v=3x+1\). Its first-hit basin is disjoint
from that of \(x\), and
\(B_A(x)=z^{-2}+f_A(v)-d_A(v)\).

At endpoint 11, the separate sources 19 and 56 have age 4 and clocks
\(9/16\) and \(3/16\), and retain the distinct age scales
\(2^{19}\) and \(2^{56}\). At endpoint 4616 the sources 27 and 82
have age 45, clocks \(3^{33}/2^{45}\) and \(3^{32}/2^{45}\),
and scales \(2^{27}\), \(2^{82}\). No source is replaced by its
partner or by a residue average.

## What the demand would supply

If it held at all noncyclic inputs, a hypothetical divergent source would
obey \(\Phi_A(x_m)/L_m(y)^2\le\Phi_A(y)/y^2\). Finite completion
from L6000 and coercivity contradict this. This preserves the separate
possibility of positive cycles. The specific demand is sufficient for
L529, but necessity for the choice \(A_y=2^y\) is not proved.
