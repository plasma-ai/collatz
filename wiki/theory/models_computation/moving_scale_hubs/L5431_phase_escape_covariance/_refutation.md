---
name: theory/models_computation/moving_scale_hubs/L5431_phase_escape_covariance/_refutation
title: "Finite residue cells need not have negative exit covariance \u2014 argument"
desc: "Exact supported fork masses correlate positively with complete upper exits in small dyadic residue cells."
created: "2026-10-26T23:10:49Z"
updated: 2026-10-26T23:13:37Z
---

# Finite residue cells need not have negative exit covariance — argument

[[theory/models_computation/moving_scale_hubs/L5431_phase_escape_covariance/_index|Claim and standing]]

At \(A=128\), the actual lower support has three exiting endpoints
\(41,55,62\). Their first-meeting fork at \(v=47\) has four ordered
pairs: the endpoint 55 approaches through one child and the endpoints 41
and 62 through the other. Thus \(B_K(47)=4\), and \(47\) exits the box
\([1,256)\). No other odd vertex in \([32,64)\) has positive fork mass.
The four exiting odd vertices in that shell are \(41,47,55,63\).
Consequently \((n,m,b,z)=(16,4,4,4)\), giving \(64>16\).
Restricting to residue 2 modulo 3 gives \((5,2,4,4)\) and \(20>8\).

At \(A=1024\), the cell \([32,64)\cap\{v\equiv1\pmod9\}\) has
\((n,m,b,z)=(2,1,2,2)\); its positive mass is \(B_K(55)=2\).
The cell \([128,256)\cap\{v\equiv2\pmod{27}\}\) has
\((3,2,32,32)\), with masses 30 at 137 and 2 at 191, both exiting.
The shared evidence obtains every label by complete finite graph resolution
and every mass by first-hit paths with the specified cutoff. It independently
checks their masked sum against direct fork enumeration.

For any such partition the exact replacement is

\[
W=\sum_C\omega_C\frac{m_Cb_C}{n_C}
   +\sum_C\omega_C\left(z_C-\frac{m_Cb_C}{n_C}\right),
\]

where \(\omega_C\) is constant on the shell. Hence an upper bound may keep
the positive part of the second term; discarding it is unjustified. Both
resulting sums remain open asymptotic obligations. Singleton cells make the
product term equal to \(W\), which is an identity rather than an estimate.
