---
name: theory/models_computation/pair_trace/L7808_odd_record_clock_transfer/_proof
desc: "Proof of L7808 at author standing, with the stated hypotheses and limitations."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7808_odd_record_clock_transfer/_proof

***

## Coercivity without orbit completion

Use \(c(x)=1/2\) or \(3/2\), and \(g(x)=c(x)x/T(x)\).
Positive carry gives \(h_x(y)/x\le1/y\). Thus the series converges,
the self-source gives \(f_a(x)\ge x^{-2}\), and \(f_a(x)\le\zeta(2)\).
Consequently \(\Phi_a=f_a^{-1/4}\le\sqrt{x}\) and
\(\sum_y\Phi_a(y)/y^2\le\zeta(3/2)\).

Every odd step increases the value plus one by at most \(3/2\);
even steps decrease it. Each new maximum plus one is likewise at most
\(3/2\) times the previous maximum plus one. Hence
\[
x+1\le(3/2)^{O_x(y)}(y+1),\qquad
x+1\le m_x(y)+1\le(3/2)^{R_x(y)}(y+1).
\]
For a fixed original source its contribution to \(f_a(x)\) tends to zero
as the reached endpoint tends to infinity. A source not hitting \(x\)
contributes zero. Dominated convergence under \(1/y^2\) proves
\(f_a(x)\to 0\), including bounded and cyclic sources.

## Exact extension, including entry into a cycle

If \(x\) is noncyclic, every source first hitting \(x\) first hits \(z=Tx\)
one step later. An earlier visit to \(z\), followed by \(x\), would make
\(x\) cyclic. The normalized squared clock is multiplied by \(g(x)^2\),
and the selected age increases by exactly \(\rho\). Splitting off sources
that never hit \(x\) proves
\[
f_a(z)=g^2(f_a(x)-d_a(x))+B_a(x).
\]
Even inputs create neither an odd step nor a record, so \(d_a(x)=0\).
For odd noncyclic \(x\), the original sources \(z,2z,4z,\ldots\)
reach \(z\) by pure halvings, with age zero and clocks
\(1,1/2,1/4,\ldots\). Their halving prefixes stay above \(x\).
A later return from \(z\) to \(x\) would make \(x\) cyclic. Therefore
\[
B_a(x)\ge\frac4{3z^2},\qquad
\frac{x^2B_a(x)}{g(x)^2}\ge\frac{16}{27}.
\]
When \(z\) is noncyclic, its self-source and two predecessor basins are
disjoint. The even predecessor \(2z=3x+1\) adds no age, so
\(B_a=z^{-2}+f_a(3x+1)\). For a cyclic successor the unrestricted other
basin may contain earlier visits to \(z\); use the exact \(B_a\) definition.
Rearranging the extension proves the stated Bellman equivalence.

## Harmonic schedules and a sufficient sourcewise test

For \(q_y(j)=A_y/(A_y+j)\), one odd-edge contribution to demand minus
its own slack is
\[
h_x(y)^2q_y(a)
\left(\frac{\rho}{A_y+a+1}-(1-g^6)\right),
\]
where \(\rho\) is zero or one. If \(\rho=1\), it is nonpositive exactly
when \(A_y+a+1\ge\theta(x)=1/(1-g^6)\).
For odd \(x\ge3\), put \(e=1/(3x+1)\le1/10\).
Then \(1-(1-e)^6\ge6e-15e^2\ge(9/2)e\), giving
\(\theta(x)\le x+1\). Thus \(A_y\ge x\) suffices.

This is not necessary for aggregate payment. At the actual noncyclic input 27,
set \(A_{27}=1\) and keep \(A_y=2^y\) otherwise.
Its ancestors are \(27\cdot2^k\): each has odd part divisible by 3 and
no odd predecessor. For the odd clock,
\[
D(27)\le\frac12+\frac1{3\cdot2^{54}}<\frac{16}{27}.
\]
For the record clock only source 27 is charged, giving \(D_R(27)=1/2\).
Bellman holds, while source 27 fails its own threshold:
\[
2<\theta(27)=\frac{304006671424}{21577134943}.
\]
A failed sourcewise sufficient test is therefore not a failed Bellman edge.

## Complete finite envelope

The evidence completes every source \(3\le y<200000\), storing the largest
noncyclic odd value on each completed suffix. Integer bit lengths check that
every such value is strictly below \(2^y\). The largest is \(5734125917\),
first encountered from source 159487; the cache has 317651 distinct states.
Sources 1 and 2 have no noncyclic odd visit. An unfinished path causes failure,
never a convergence verdict.

At a noncyclic odd \(x<2^{200000}\), a contributing source \(y<200000\)
has \(2^y>x\); for \(y\ge200000\) this follows directly.
Every active source self-finances for either clock, and even edges are free.
This proves only the stated finite envelope.

For the record clock, a source is charged exactly when \(y<z\) and its
first exit from \([1,z)\) is \(z\). The only predecessor of \(z\) in
that interval is the odd \(x=(2z-1)/3\). Each membership decision ends
at an exit or an internal repeat after at most \(z-1\) distinct states.
This is not a logarithmic time cutoff.

## Scope and controls

Original labels, clocks, affine coordinates, parity guards and maxima remain
attached to every summand. Sources 19 and 56 at 11 have different maxima 44 and 56:
neither charges \(11\to 17\), but both remain in \(f_R(11)\).
Their geometric overlap is not made disjoint.

For \(3x-1\), \(g>1\) on odd inputs, own slack is negative and positive-carry
domination fails. For \(5x+1\), the dyadic supplier is \(16/75\) and the
squared diagonal is \(3/2\). These controls retain their ordinary cycles and
yield no divergence claim.
