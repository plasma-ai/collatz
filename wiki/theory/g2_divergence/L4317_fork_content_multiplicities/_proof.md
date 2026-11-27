---
name: theory/g2_divergence/L4317_fork_content_multiplicities/_proof
title: 'Complete near-cycle content multiplicities of a fork: proof'
desc: |
  The prime-to-2p content lies between an explicit near-cycle divisor and that divisor times the exit-difference gcd; a positive ternary example needs the surplus.
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:00:00Z
---

# Complete near-cycle content multiplicities of a fork: proof

***

Write $H_t(Z)=(p^{O_t}Z+E_t)/2^t$ and identify an affine form with
its two coefficients. Content means the positive gcd of those coefficients.
All gcds of possibly signed arguments are positive.

For a nonempty word from time $u$ to $v$, let
$D_w=2^{v-u}-p^{O_v-O_u}$ and let $E_w$ be its deposit. Then

$$
2^{v-u}(z_v-z_u)=E_w-D_wz_u.
$$

Since $D_w$ is odd, $g_w=\gcd(D_w,E_w)=\gcd(D_w,z_v-z_u)$.
For a prime $\ell\nmid2p$, the coefficients of a scaled difference
$H_u-H_v$, up to a power of two, are
$D_wp^{O_u}$ and $D_wE_u-2^uE_w$. The factors $2$ and $p$ are
units at $\ell$, so their common valuation is exactly $v_\ell(g_w)$.
This applies to $U$ and $V$ with their stated words and full prefixes;
it removes no odd numerical content.

The evaluated rows are $U(z_0)=2^M\delta_E$ and
$V(z_0)=2^M\delta_O$. Therefore

$$
F(z_0)=2^M(p-1)g\alpha\beta\ne0,
\qquad \gcd(\alpha,\beta)=1.
$$

Suppose $\ell\mid\beta$ and set
$b=v_\ell(\beta)$, $u=v_\ell(\operatorname{content}U)$,
$f=v_\ell(\operatorname{content}F)$, and $k=v_\ell(g)$.
Reduction of the coefficient pair modulo $\ell^b$ gives
$\min(f,b)=\min(u,b)$ because $p\alpha$ is a unit. If $u<b$,
then $f=u$. If $u\ge b$, then $b\le f\le b+k$; the upper bound
uses divisibility of the evaluated integer and the fact that $p-1$
has no odd prime factor. This proves both the truncated formula and
$0\le f-\min(u,b)\le k$. The case $\ell\mid\alpha$ uses $V$.
If $\ell$ divides neither coefficient, evaluation gives $0\le f\le k$.
These disjoint cases prove $J\mid G$ and $G/J\mid g^*$ prime by prime.

The untruncated bound fails on the actual positive bank in the statement:

$$
\begin{aligned}
g&=180,&\alpha&=1166,&\beta&=315,&(g_{w_1},g_{w_2})&=(5,1),\\
U&=(12469331589857280,-4453022092492800),\\
V&=(46152434346394221,3408594591513600),\\
F&=(29079705082206585825,-16650378575866598400).
\end{aligned}
$$

Here $\operatorname{content}F=2025$, so $v_5(F)=2$ while
$v_5(\beta)=v_5(U)=1$. The retained evidence reconstructs the whole
convergent orbit and verifies that all six required cuts are globally pd.
The theorem itself needs only the finite exit and prefix hypotheses.

**Scope.** A large $g_w$ expresses a congruence for a segment's affine
map. It need not encode literal repetition. This bound supplies no useful
occurrence or height estimate for arbitrary divergent H2 histories.
For the quinary control, actual shortcut integers have
$z=3x+1\equiv1\pmod3$; the argument does not assert their divergence.
