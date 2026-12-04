---
name: theory/models_computation/L9634_odd_weight_energy_saturation/_proof
desc: "Exact derivation and scope of the claim."
tags: []
sources: []
created: 2026-10-28T04:05:31Z
updated: 2026-10-28T04:05:31Z
---

# theory/models_computation/L9634_odd_weight_energy_saturation/_proof

***

The full source recurrence is

\[
2^{e_0}\rho_1-3\rho_0=D.
\]

Both rotation numerators are odd. Hence
\(\gcd(\rho_0,\rho_1)=\gcd(D,\rho_0)=g\): the first gcd divides
\(D\), and \(g\) divides \(\rho_1\) because it is odd. Thus
\(r=\rho_0/g\) and \(s=\rho_1/g\) are coprime positive odd integers.
Choose

\[
\widetilde h_1=[(r+2)s^{-1}]_{2r},\qquad
1\le\widetilde h_1<2r,\qquad
\widetilde h_0=(\widetilde h_1s-2)/r.
\]

Both are odd, \(\widetilde h_0\ge-1\), and
\(\widetilde h_0<2s\). Put
\(h_0=\widetilde h_0+8s\), \(h_1=\widetilde h_1+8r\). Then

\[
7\le h_0<10s,\quad 7\le h_1<10r,\quad
h_1s-h_0r=2,\quad d=h_1x_1-h_0x_0=2g/D.
\]

Parse the first odd edge and the complementary nonempty block. Their maps
are \(x_1=\lambda_0x_0+\beta_0\) and
\(x_0=\lambda_1x_1+\beta_1\). The first has
\(\lambda_0=3\beta_0\), and both constants are positive. Since
\(0<d\le2\) and \(h_0\ge7\),

\[
h_0-\lambda_0h_1
=\frac{\beta_0h_0-\lambda_0d}{x_1}>0,
\qquad
h_1-\lambda_1h_0
=\frac{\beta_1h_1+\lambda_1d}{x_0}>0.
\]

Both scaled maps therefore contract. The two-block identity from
[[theory/models_computation/L9633_complete_source_energy_residual/_index|L9633]] gives
\(|p_0-p_1|=(\alpha_0+\alpha_1)d/2\). The fixed points are distinct,
and their open intervals overlap precisely when \(d<2\), or \(g<D\).
At \(g=D\) they touch at an endpoint. The coefficient bounds follow
from the displayed weights.

For the converse, \(g=D\) makes every rotation integral by the same
recurrence. Since original numerators and \(D\) are odd, all these
integers are odd. Any certificate from L9633 would produce a nonzero even
integer of magnitude below two, impossible. This converse covers every
contiguous parsing and every positive odd weight list, not only the explicit
two-block construction.
