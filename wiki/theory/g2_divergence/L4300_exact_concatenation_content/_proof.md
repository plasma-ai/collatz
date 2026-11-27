---
name: theory/g2_divergence/L4300_exact_concatenation_content/_proof
title: Proof of L4300
desc: |
  Author-recorded proof of L4300, including its hypotheses and scope.
tags: []
sources: []
created: 2026-10-26T11:47:25Z
updated: 2026-10-26T11:47:25Z
---

# Proof of L4300

***

**Verification.** Complete author-recorded argument; no independent whole-statement review is retained.

Use the shifted branches $z\mapsto3z/2$ and $z\mapsto(z+1)/2$.
A word acts by $F_w(z)=(a_wz+e_w)/b_w$, with the data in the statement.
The assumption $O_w\ge1$ makes $A_w$ and $g_w$ coprime to six.
In particular $(k_w,n_w)$ is a primitive integer vector.

Composition gives

\[
(A_{uv},e_{uv})=a_vg_u(k_u,n_u)+b_ug_v(k_v,n_v).
\]

The unimodular matrix with rows $(\alpha,\beta)$, $(-n_u,k_u)$
maps the first primitive vector to $(1,0)$ and the second to $(r,D)$.
After division by $d$, it maps the concatenated vector to

\[
(X,b_uVD),\qquad X=a_vU+b_uVr.
\]

Here $X$ is odd and $\gcd(X,V)=\gcd(a_vU,V)=1$, since
$\gcd(U,V)=1$ and $3\nmid V$. Thus $\gcd(X,b_uV)=1$, giving
$g_{uv}=d\gcd(X,D)$, including $D=0$.

The quotient is coprime to $V$ by the same computation. At any prime
dividing $U$, the concatenated vector divided by $d$ reduces to the
nonzero primitive vector $b_uV(k_v,n_v)$ times a unit. Its two coordinates
cannot both vanish, so the quotient is also coprime to $U$. In particular,
unequal valuations of $g_u,g_v$ contribute exactly their minimum to
$g_{uv}$; further content can arise only at equal valuations and is bounded
by the determinant when it is nonzero.

For powers, affine composition gives

\[
(A_{w^i},e_{w^i})=S_i(a_w,b_w)(A_w,e_w).
\]

The factor $S_i$ is positive, so primitive vectors are unchanged. Apply the
proved formula to $u^i,v^j$ to obtain the last assertion.

The inherited part need not be small. For $u=110,v=101$, the primitive
vectors are $(1,4),(1,6)$, and $D=2$. At $i=j=m$, both component
contents and the concatenation content are $9^m-8^m$, since the new factor
is odd and divides two. Thus distinct cycle points do not remove common
inherited content.

The algebra also holds for the signed zero deposit of $3x-1$, and with
three replaced by five for $5x+1$. It makes no positivity or nonvanishing
claim for their orbit evaluations.
