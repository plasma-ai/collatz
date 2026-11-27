---
name: theory/models_computation/pair_trace/L7819_refund_cap_obstructions/_proof
desc: "Proof of L7819 with complete source, interval and standing qualifications."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7819_refund_cap_obstructions/_proof

***

## Constant caps below the mandatory coefficient

Both \(U\) and \(U_g\) have birth one at every positive integer; their
record-edge coefficients are respectively \(\kappa_n^2\) and
\(g_z^6\kappa_n^2\). A superscript \(^{(>8)}\) restricts only the births
to original labels greater than eight.

Every genuine record target is \(z\equiv 2\pmod 3\). It has the mandatory
odd parent \(x=(2z-1)/3<z\), with squared clock \(9/4\). Thus
\(A_z\ge 9/4\). Elsewhere \(W_z=U_z=1\).
For \(C<9/4\) no genuine target clips. Set \(\alpha =1-4C/9\),
\(d=4C/9\). Inductively, using the mandatory parent and the nonnegativity
of every other term,

\[
W_z-\alpha U_z
 =\sum_{S(n)=z}\kappa_n^2(W_n-\alpha U_n)+1-C-\alpha
 \ge\frac94d+1-C-\alpha=d.
\]

The upper bound follows by induction or \(q\le 1\). In particular the
dyadic paid cap \(4/3\) preserves \((11/27)U_z+16/27\).

## Complete-source critical failure

At \(27\to41\) the only old record source is 27, arriving with mass
\(9/4\). Any constant cap at least \(9/4\) removes it entirely, so
\(D(27)=1\). All ancestors of 27 are dyadic multiples, with no new
records before their first hit; hence \(F(27)=4/3\).
The actual orbit of 41 reaches 1, so the unrestricted sibling decomposition
is legitimate here. Put

\[
\Gamma_{82}=\sum_{y\text{ first hits }82}h_{82}(y)^2.
\]

Since every discount is at most one, the full Bellman supplier is at most

\[
\frac49+\frac{\Gamma_{82}}9+
 \frac43\left(1-\left(\frac{81}{82}\right)^6\right).
\]

The evidence completes all sources \(y\le 65536\), finding 3811 first-hit
sources. Positive carry bounds the omitted sum by
\(82^2/65536=1681/16384\). Exact rational addition gives
\(\Gamma_{82}<41/10\) and the displayed supplier \(<993/1000<1\).
For the strict sign alone,\(40\cdot81^6>37\cdot82^6\) makes the own-slack
term less than \(1/10\), while the first two terms are less than \(9/10\).
The fully reconstructed census, not a decimal approximation, supplies
this finite upper bound. The evidence also verifies the odd edge and
completion, so no convergence premise is assumed for the witness.

## Certified dyadic own slack

Every \(x\) has record-free ancestors \(x,2x,4x,\ldots\), giving
\(F(x)\ge 4/3\). Thus \(C_z=4/3+3(1-g_z^6)\) is paid. For \(z\ge 11\),

\[
C_z\le C_* =\frac{702043663}{340139712}<\frac94,
\qquad\alpha_*=1-\frac49 C_*
              =\frac{63270689}{765314352}>0.
\]

Apply the preceding induction to births \(y>8\). At \(z\le 8\) this
kernel is zero; at \(z>8\) the same mandatory-parent estimate applies.
This proves \(W_z\ge\alpha_*U_z^{(>8)}+1-\alpha_*\).

## Full charged-source slack

The stronger recurrence \(W_z=1+\max(0,g_z^6A_z-4/3)\) is paid by
L7818. Put \(a_*=(9/4)(21/22)^6\), \(d=(4/3)/a_*\) and
\(\alpha =1-d=501606803/2315685267\). At \(z\le 8\), \(U_g^{(>8)}=0\);
at larger targets the mandatory coefficient is at least \(a_*\).
Using \(\max(0,t)\ge t\) gives

\[
W_z-\alpha U_{g,z}^{(>8)}
 \ge a_*d+1-\frac43-\alpha=d.
\]

For each original source-record path, the product of the record-final
carry factors is a subproduct of all odd-step carry factors, each in
\((0,1)\). With the same \(K\) as L6000,

\[
\prod_{\text{record finals}}g
 \ge\prod_{\text{all odd inputs}}g
 =\frac{y}{L_\tau(y)}\ge\exp(-K/3).
\]

Taking sixth powers and summing positive source terms proves
\(U_g^{(>8)}\ge\exp(-2K)U^{(>8)}\). These comparisons isolate the
unaged boundary left by the two repairs. They do not imply divergence or
refute another allocation, harmonic schedule, or nonlocal potential.
