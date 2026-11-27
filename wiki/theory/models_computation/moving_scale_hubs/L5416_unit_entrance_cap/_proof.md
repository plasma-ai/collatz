---
name: theory/models_computation/moving_scale_hubs/L5416_unit_entrance_cap/_proof
title: "Removing chain multiplicities from the entrance-pair problem: argument"
desc: "Exact argument, quantifiers, and limitations for the claim."
created: "2026-10-26T20:59:22Z"
updated: 2026-10-26T21:08:04Z
---

# Removing chain multiplicities from the entrance-pair problem: argument

***


Write \(D=A/2\), \(H=2A\), \(\sigma=\log_3 2\), and
\(\alpha=2\sigma\). All labels are complete first exits or cycles,
with cycle outcomes killed only when forming upper-exit energies.

## 1. Cap every chain before transport

The
[[theory/models_computation/moving_scale_hubs/L5413_annular_first_dip_energy/_index|annular proof]]
decomposes the compressed odd graph in \([D,H)\) into disjoint chains
and unattached cycles. Each boundary receives at most one chain.
If its odd length is \(\ell_b\), then \(w_A(b)\le\ell_b\).
For every integer \(h\ge1\), at most

\[
M_h=2^h(N/3^h+1)
\]

odd vertices have \(h\) inverse odd steps inside the annulus. A chain
of length \(\ell\) contributes \((\ell-h)_+\) such vertices, so

\[
\sum_b(w_A(b)-h)_+\le M_h.                                      \tag{1}
\]

This includes all finite chain lengths; it is not a horizon truncation.
Put \(s_b=\mathbf1_{\{w_A(b)>0\}}\),
\(t_b=\min(w_A(b),h)\), and \(e_b=(w_A(b)-h)_+\).
Transport them by the same complete selector \(\pi_A\).
If \(W=\sum_a(\sum_{\pi_A(b)=a}s_b)^2\), then pointwise
the transported cap is at most \(h\) times the transported unit count,
and the total transported excess is at most \(M_h\). Therefore

\[
W\le U,\qquad
\sqrt U\le h\sqrt W+M_h,\qquad
U\le2h^2W+2M_h^2.                                               \tag{2}
\]

At \(h=k=\lfloor\log_3N\rfloor\), \(M_k\le2N^\sigma\).
For completeness, write \(N=3^k x\), \(1\le x<3\);
the last inequality follows from
\(x+1\le2x^\sigma\), whose concave right-minus-left side
is nonnegative at both endpoints of \([1,3]\).

## 2. Remove direct upper boundary classes

Each lower boundary lies in \([A/4,A/2)\): it is the halved image of
an even vertex at least \(A/2\). Each direct upper class labels itself,
so an upper group contains at most one such unit class. With its indicator
\(\delta_a\in\{0,1\}\),

\[
W=\sum_a(g_a^-+\delta_a)^2
 \le J+2\,\#\{\text{surviving lower classes}\}
       +\#\{\text{direct classes}\}\le J+3A.
\]

Every positive boundary weight is at least one, giving \(J\le U\).
Substitute this bound for \(W\) in (2) to obtain the first assertion.
All source and boundary multiplicities have now been accounted for explicitly.

## 3. Direct pressure on the unit support

Use the
[[theory/models_computation/moving_scale_hubs/L5400_boxed_predecessor_exit_floor/_index|boxed floor]]
with \(X=(A/2-1)/C_0\), \(C_0=2^{40}\).
The
[[theory/models_computation/moving_scale_hubs/L5414_annular_transport_operator_barrier/_index|supported-entrance construction]]
works for any \(b\equiv2\pmod3\) reaching \(4A\); its Mersenne
specialization is not needed. It gives at least

\[
L=\frac{c(X/b)^{41/64}}{B_0(2+\lfloor\log_2X\rfloor)},\qquad B_0=9330,
\]

distinct fertile odd integers \(v\) with paths to \(b\) below \(A/2\)
and binary mantissas in \([3/2,31/16]\).
Their distinct halving-ray tops \(y<A/2\) lie in
\([3A/8,31A/64]\). If \(y\equiv2\pmod3\), the selected source
\(n=(8y-1)/3\) has the exact first-dip path

\[
n,\ 4y,\ 2y,\ y.
\]

The first three values are in \([A/2,2A)\), \(n\in\mathcal N_A\),
and the last is below \(A/2\). If \(y\equiv1\pmod3\), use \(2y\)
at height \(2A\). Distinct odd \(v\)'s give distinct endpoints within
each height. Before reaching \(b\), all paths remain below the relevant
upper boundary. The assumed reach to \(4A\) makes both groups survive
and assigns each group a single common upper label.

If their cardinalities are \(l_1,l_2\), then \(l_1+l_2\ge L\) and
\(J(A)+J(2A)\ge l_1^2+l_2^2\ge L^2/2\).
This is the stated floor. It counts distinct ordinary starting values,
not inverse words or visits.

The chain cap also applies to the ternary minus control, with residue
classes interchanged. The selected-support pressure uses literal \(3x+1\)
arithmetic and its boxed floor. The analogous returning selected source
for \(5x+1\) is empty, so no boundedness assertion for that map follows.
