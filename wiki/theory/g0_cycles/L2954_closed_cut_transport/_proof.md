---
name: theory/g0_cycles/L2954_closed_cut_transport/_proof
desc: "Exact scalar and joint cut recurrences retain full contents and the additive closing defect."
tags: []
sources: []
created: 2026-10-27T16:20:00Z
updated: 2026-10-27T16:20:00Z
---

# theory/g0_cycles/L2954_closed_cut_transport/_proof

***

## Rows, cuts and normalization

Let \(\mu\ge3\) and \(c\ne0\) be odd integers, with \(\mu>0\).
All indices are cyclic modulo \(K\), and
\(\mu x_i+c=2^{e_i}x_{i+1}\), \(e_i\ge1\). Put
\(A=\sum e_i\), \(M=2^A\), \(D=M-\mu^K\).
A unit-offset translation at cut \(k\) is the integer \(S_k\) for which
\(T_k(X)=(\mu^KX+cS_k)/M\). Thus \(Dx_k=cS_k\).
All canonical prefixes are forward prefixes of length less than \(K\).
Their coefficients have only dyadic denominators.

For fixed integers \(\lambda_i\), expand
\(L=\sum_i\lambda_i x_i\) at cut \(k\) as
\(L_k(X)=\alpha_kX+\beta_k\). Let \(\ell=L_k(x_k)\), independent of cut.
After any common dyadic clearing, let \(G_k\) be the positive gcd of the
two integral coefficients with all factors of 2 and 3 removed.
This definition is independent of additional dyadic clearing. If
\(\ell\ne0\), no polynomial is identically zero and \(G_k>0\).
Write \(\operatorname{core}_6(n)=|n|/(2^{v_2(n)}3^{v_3(n)})\) for
nonzero integers, and \(N(z)=|z|_\infty|z|_2|z|_3\).

## Scalar recurrence and the closing seam

Set \(\phi_k(X)=(\mu X+c)/2^{e_k}\). Moving the cut past phase \(k\)
changes only that phase's canonical occurrence: its coordinate becomes
\(T_k(X)\) instead of \(X\). Consequently

\[
 L_{k+1}(\phi_k(X))-L_k(X)
 =\lambda_k(T_k(X)-X)
 =\lambda_k(cS_k-DX)/M.
\]

Comparing coefficients gives exactly

\[
 \frac{\mu}{2^{e_k}}\alpha_{k+1}
 =\alpha_k-\frac{\lambda_kD}{M},\qquad
 \frac{c}{2^{e_k}}\alpha_{k+1}+\beta_{k+1}
 =\beta_k+\frac{\lambda_kcS_k}{M}.
\]

The same formula applies at \(k=K-1\); there is no omitted seam.
Composing all transitions gives the divided difference
\(L_k(T_k(X))-L_k(X)=\alpha_k(T_k(X)-X)\).
Its value at the closed source is zero. This identity supplies no strict
height inequality by itself. It is the linear specialization of the
[[theory/g0_cycles/L2951_canonical_cut_fixed_divisors/_index|canonical-cut
construction]], derived here directly.

## Full content and its correct truncation

If the source is ordinary, translation by the integer \(x_k\) gives

\[
 L_k(X)=\ell+\alpha_k(X-x_k).
\]

For any odd prime \(p\), translating a polynomial by a \(p\)-adic integer
preserves its coefficient ideal. Thus its content valuation is
\(g_k(p)=\min(v_p(\ell),v_p(\alpha_k))\), with \(v_p(0)=+\infty\).
When \(p\nmid2\mu\), multiplication by \(2^{e_k}/\mu\) is a unit.
The slope recurrence changes \(\alpha_k\) by a multiple of \(D\), so

\[
 \min(g_k(p),v_p(D))=\min(g_{k+1}(p),v_p(D)).
\]

This proves truncated invariance only. The source-centered formula retains
the missing slope valuation above \(v_p(D)\).

Here are explicit failures of stronger assertions. For the ordinary
\(3x+5\) cycle \((19,31,49)\), exponents \((1,1,3)\), \(D=5\), take
\(\lambda=(-12,5,2)\). Then \(\ell=25\), the cut-zero polynomial is
25, the cut-one polynomial is \((5X-55)/4\), and the full contents are
\((25,5,5)\). No denominator prime is present. On the native positive
\(3x-1\) cycle with word \((1,1,1,2,1,1,4)\), \(D=-139\), take
\(\lambda=(57966,-38647,2,0,0,0,0)\). Then \(\ell=139^2\) and the
contents are \((139^2,139,139,139^2,139^2,139^2,139^2)\).
Negating that source gives the negative \(3x+1\) control and value
\(-139^2\). Conversely, on the rational unit cycle through \(19/5\),
\(L=x_0\) has contents \((1,1,1)\): a denominator prime need not
produce a jump for a selected form. In each ordinary example
\(N(\ell/\mathop{\rm lcm}G_k)=1\).

For \(\mu=3\), write \(x_k=n_k/q\) with the common reduced positive
denominator \(q\), which is prime to six. Put \(t=q\ell\in\mathbb Z\).
Evaluating a dyadically cleared cut polynomial at \(n_k/q\) shows
\(G_k\mid t\). Therefore, for \(\ell\ne0\),

\[
 \Gamma=\mathop{\rm lcm}_kG_k\mid\operatorname{core}_6(t),\qquad
 N(\ell/\Gamma)=\frac{\operatorname{core}_6(t)}{q\Gamma}\ge\frac1q.
\]

Every prime-to-six factor is retained. This becomes the ordinary norm
floor when \(q=1\); it is not a ban on a new closed-source height estimate.
For the multiplier-five controls, five remains in \(G_k\). The
unit-substitution invariance is asserted only away from primes dividing
\(2\mu\), so it is not applied at five.

## Joint determinant and adaptive transport

For two fixed forms let their cut rows be \((a_k,b_k)\), \((g_k,h_k)\)
and their values \(\ell_a,\ell_b\). Put \(\delta_k=a_kh_k-b_kg_k\).
Apply the scalar update to both rows. The two added vectors are parallel,
so their quadratic determinant term vanishes. The remaining cross term is
\(D(\lambda_{b,k}\ell_a-\lambda_{a,k}\ell_b)/M\), using
\(cS_k=Dx_k\). Hence

\[
 \frac{\mu}{2^{e_k}}\delta_{k+1}
 =\delta_k+\frac D M
       (\lambda_{b,k}\ell_a-\lambda_{a,k}\ell_b).
\]

Normalization by full cut contents inserts their exact ratios. A change
of row basis inserts its determinant; a nonunimodular index cannot be
dropped. Closed products telescope these ratios, but not the additive term.

More generally choose a possibly different affine certificate
\(Z_k(X)=a_kX+cb_k\), \(a_k\ne0\), at each phase. All primitive gcds,
column clearings and cut divisors are included in \(a_k,b_k\). Direct
substitution gives

\[
 Z_{k+1}(\phi_k(X))=R_kZ_k(X)+cH_k,\quad
 R_k=\frac{\mu a_{k+1}}{2^{e_k}a_k},\quad
 H_k=b_{k+1}+\frac{a_{k+1}}{2^{e_k}}-R_kb_k.
\]

With periodic choices, \(\prod R_k=\mu^K/2^A\), and evaluation on the
closed source gives

\[
 (1-\mu^K/2^A)Z_0(x_0)
 =c\sum_{k=0}^{K-1}\Bigl(\prod_{j=k+1}^{K-1}R_j\Bigr)H_k.
\]

The homogeneous product has norm one for \(\mu=3\), and norm \(5^K\)
for \(\mu=5\). The real contraction does not have a free cross-prime
gain. The additive sum is still a possible source of structure, but no
strict uniform bound is proved here. At minimum, the full costs include
\(|\ell/\Gamma|\le\sum|\lambda_i x_i|/\Gamma\) and
\(|H_k|\le|b_{k+1}|+|a_{k+1}|/2^{e_k}+|R_kb_k|\).

For the pair-difference calibration on the two contexts \((1,3)\), the
successive \((R,H)\) are \((-15/8,3/4)\), \((-3/10,3/5)\).
Their product is \(9/16\), total forcing is \(3/8\), and the closed
unit value is \(6/7\). Literal forcing seven changes it to six, with
norm one. This explicitly charges the seam and forcing.

**Verification record.** Author argument for the identities and scope;
exact executable witnesses test all cuts of the native controls and the
306-state word, including the closing seams. No independent review or
external theorem is a premise. The correlated additive-forcing height
estimate remains open in the research argument.
