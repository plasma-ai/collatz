---
name: theory/models_computation/pair_trace/L7818_paid_record_refunds/_proof
desc: "Proof of L7818 with complete source, interval and standing qualifications."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7818_paid_record_refunds/_proof

***

## Exact marked construction

Write \(T(x)=x/2\) for even \(x\), \(T(x)=(3x+1)/2\) for odd
\(x\), and \(h_x(y)=3^o/2^m\) at the first hit of \(x\) from \(y\).
Every word keeps its affine intercept, full parity guard and physical
prefix. Only sources \(y<z\) whose new running record is \(z\) enter
\(A_z\). Each has a unique previous record \(n\), and its old term is
multiplied by \(\kappa_n^2\). Remove \(C'_z\) among those marked terms,
then add the self-source \(z\) with discount one. This gives the stated
finite increasing-order recurrence, with \(0\le q\le 1\).

Positive carry gives \(h_x(y)/x\le 1/y\). The self-source supplies
\(x^{-2}\), so the stated bounds on \(f,\Phi\) and the initial charge
follow. They do not by themselves prove coercivity.

## Bellman payment

At a noncyclic input \(x\), every source first hitting \(x\) extends to
a first hit of \(z=Tx\). Let \(d(x)\) be the sum of the removed source
terms, normalized at \(x\), and \(B(x)\) the exact contribution at \(z\)
of sources whose orbit does not hit \(x\). The first-hit decomposition is

\[
f(z)=g^2(f(x)-d(x))+B(x),
\]

where \(g=1\) for even inputs and \(g=3x/(3x+1)\) otherwise. This
definition remains valid when \(z\) first enters a cycle. A formula in
terms of an unrestricted kernel at \(2z\) needs \(z\) noncyclic; it is
not used here.

Even steps create no new record, so \(d=0\). At an odd step put
\(F=x^2f(x)\) and \(D=x^2d(x)\). Exactly the old record sources at \(z\)
are charged, hence

\[
D=\frac49 C'_z,\qquad F\ge\frac49 A_z,\qquad
\frac{x^2}{g^2}B(x)=\frac49 z^2B(x).
\]

Thus \(C'_z\le R_z+(1-g^6)A_z\), with \(R_z\le z^2B(x)\), implies
\(D\le x^2B/g^2+(1-g^6)F\). This is exactly \(f(z)\ge g^8f(x)\),
or \(g^2\Phi(z)\le\Phi(x)\). The free dyadic sibling sources
\(z,2z,4z,\ldots\) give \(R_z=4/3\), including cycle entry. Any larger
certified sibling supplier may be used instead.

## Exact coercivity criterion

All record terms at \(z\) are terms of \(f(z)\), so
\(W_z/z^2\le f(z)\). Conversely, for a source \(y\) first hitting \(x\),
let \(r\ge x\) be its last running record before that hit, counting its
birth as a record. Its discount is unchanged from \(r\) to \(x\).
Positive carry makes the normalized contribution at \(x\) no greater
than the same source's contribution at \(r\), hence no greater than
\(W_r/r^2\). For every positive integer \(Y\),

\[
f(x)\le Y\sup_{r\ge x}\frac{W_r}{r^2}
           +\sum_{y>Y}y^{-2}
       \le Y\sup_{r\ge x}\frac{W_r}{r^2}+\frac1Y.
\]

First let \(x\) tend to infinity and then \(Y\). This proves the
criterion with the original source measure and no time truncation.

Put \(K=8/(1-2^{-1/40})\), \(B_*=\exp(K/3)\). L6000 gives
\(y\le L_M(y)\le B_*y\) on each distinct prefix. Along a divergent
fixed source Bellman makes \(\Phi(T^M y)/L_M(y)^2\) nonincreasing.
Coercivity contradicts this bounded completion. Conversely L529 gives a
finite maximum for each source; dominated convergence with the bound
\(y^{-2}\) makes \(f(x)\to0\), regardless of the discounts. Thus the
paid limit is target-equivalent, not a weaker keystone.

The discounts are part of the observable, never a replacement of
\(\mu_0(y)=y^{-2}\). All statements have author standing only.
