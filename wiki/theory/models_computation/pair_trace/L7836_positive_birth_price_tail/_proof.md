---
name: theory/models_computation/pair_trace/L7836_positive_birth_price_tail/_proof
desc: "Complete argument and precise limits for L7836."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7836_positive_birth_price_tail/_proof

***

## Price bound

Use the actual first-record map \(S\), complete physical census, and
reverse equations of L7829. A physical column at \(r\) has at most one
positive future coefficient: \(a_s h_s(r)^2\) at \(s=S(r)\le N\),
where \(a_s=((2s-1)/(2s))^6\). All other future coefficients are
debits. At an outgoing record the objective coefficient is \(r^{-2}\).
Backwards induction therefore gives

\[
0\le p_r\le e_r\le r^{-2}.                                      \tag{1}
\]

For an interior record, use
\(e_r\le a_s h_s(r)^2p_s\le h_s(r)^2/s^2\le r^{-2}\).
The last inequality is the actual affine identity
\(2^m s=3^o r+b\), \(b\ge0\). Cemetery components have zero
future boundary prices. Nonnegativity of the adjoint is the substantive
L7829 input; (1) is not a theorem for arbitrary signed acyclic matrices.

## Uniform tail

Every original birth at \(n\) contributes at most
\(\kappa_n^2\) to the constant at its own next record. All constant
supplier terms are nonnegative, so \((k_z)_+\le b_z^0\).
The last input of a first-record edge is at most \(n\), whence

\[
n<S(n)\le(3n+1)/2,\qquad \kappa_n^2/S(n)^2\le n^{-2}.
\]

In particular \(S(n)>R\) implies \(n>m_R\). Each integer birth
occurs at most once in this sum, giving

\[
\sum_{z>R}p_z(k_z)_+
 \le\sum_{z>R}\frac{b_z^0}{z^2}
 \le\sum_{n>m_R}n^{-2}\le\frac1{m_R}.                         \tag{2}
\]

The constant outgoing cost is bounded by
\(c_{0,N}\le\sum_{m_N<n\le N}n^{-2}\le1/m_N-1/N\).
Since \(t_N\le1/N\), the exact complementary dual
\(E_N=c_{0,N}+\sum_zp_zk_z\) implies

\[
D_N\le\frac1{m_N}+\sum_{z\le R}p_zb_z^0+\frac1{m_R}.          \tag{3}
\]

For fixed \(R\), the finitely many \(b_z^0\) are independent of
\(N\). Thus fixed-price vanishing would make the middle term tend
to zero, and then \(R\to\infty\) would prove the required limit.

## Cycles and scope

Rows and original-source variables separate by eventual-merger component:
each donor eventually hits its row's endpoint. On a cycle-free component
the L7829 hypotheses hold on its finite active portion. Components that
contain a cycle consist entirely of bounded sources. Their paid escape
is at most their unaged escape, tends to zero at each fixed source, and
is dominated by the summable original measure \(\sum_y y^{-2}\).
Summing (2) across the other components still counts each birth once.
This is a mathematical decomposition, not an algorithm for identifying
cycles, and it retains the separate nontrivial-cycle problem.

Neither (1) nor tightness of (2) gives fixed-price vanishing. Dropping
all nonrecord debits leaves an own-record product whose analogue for
\(U(x)=2x+1\), \(z_j=2^j(n+1)-1\), tends to
\(n^6/(n+1)^8>0\). Strict loss therefore does not close this gap.
The source and diagonal controls are retained in the
[[research/spine_potential/reachable_pair_potential/birth_boundary|fixed-source boundary account]].

## Verification

Author-recorded, using L7829 at its stated noncyclic scope and without
independent verification. The shared evidence reconstructs all prices,
primal-dual equality and five cuts of (2)-(3) for the existing FULL
\(N=512\) model. The analytic argument, rather than those finite
checks, supplies the uniform quantifier.
