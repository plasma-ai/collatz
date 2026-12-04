---
name: theory/g0_cycles/L2851_joint_seam_content_split/_proof
desc: "Ordinary affine recurrences bound the two contents; coprimality separates the forcing factors between them."
tags: []
sources: []
created: 2026-10-27T20:15:00Z
updated: 2026-10-27T20:15:00Z
---

# theory/g0_cycles/L2851_joint_seam_content_split/_proof

***

Use the notation of the statement and the exact equations
$2^{e_i}x_{i+1}=3x_i+d$. Multiplying their ratios gives

$$
2^{2a}=\prod_{i<2t}(3+d/x_i)>3^{2t},
$$

so $D=T-A>0$. Both $D,M$ are odd, and their gcd divides both $2T$
and $2A$, hence is one. Unrolling all $2t$ edges gives

$$
DMx_0=dN(e),\qquad
N(e)=\sum_{j<2t}3^{2t-1-j}2^{e_0+\cdots+e_{j-1}}.
$$

Thus $\gcd(x_0,d)=1$ implies $d\mid DM$, and coprimality of the two
conductors gives $d=d_Dd_M$ and $\gcd(d_D,d_M)=1$.

The height definitions give $h_{i+t}=-h_i$ and
$h_{i+1}=h_i+e_{i+t}-e_i$. Consequently

$$
U_{i+t}=-U_i,\qquad S_{i+t}=S_i,
$$

and the normalized exponent

$$
\alpha_i=e_i+\ell_i-\ell_{i+1}
=\min(e_i+\ell_i,e_{i+t}+r_i)
$$

is positive and $t$-periodic. Its first $t$ terms sum to
$a+h_0+\ell_0-r_0=a$. The two ordinary edge equations therefore give

$$
2^{\alpha_i}U_{i+1}=3U_i+d b_i,\qquad
2^{\alpha_i}S_{i+1}=3S_i+d c_i,
$$

where $b_i=2^{\ell_i}-2^{r_i}$ and $c_i=2^{\ell_i}+2^{r_i}$.
Unrolling these integer recurrences through $t$ edges and using their
different seams gives integer $G_i,F_i$ with

$$MU_i=dG_i,\qquad DS_i=dF_i.$$

The sign absorbed into $G_i$ is irrelevant for divisibility. Since $M$
is coprime to $d_D$ and $D$ to $d_M$, these identities show

$$d_D\mid U_i,\qquad d_M\mid S_i\quad\hbox{for every }i.$$

If $h_i\ne0$, the two summands in $U_i$ have different parity, so
$U_i$ is odd and nonzero, as is $S_i$. If $h_i=0$ and $U_i=0$,
then $x_i=x_{i+t}$. Positivity and oddness make each $e_i$ the exact
valuation of $3x_i+d$, so the map is deterministic. This equality
contradicts primitive period $2t$. Thus every $U_i$ is nonzero.

Not all heights vanish. Otherwise all $b_i$ vanish, the difference
recurrence gives $TU_{i+t}=AU_i$, and antiperiodicity gives $MU_i=0$,
a contradiction. Hence $B_->0$, and at least one cut makes both $U_i,S_i$
odd. Their contents $g_-,g_+$ are positive and odd.

Taking the contents of the two recurrences yields

$$g_-\mid dB_-,\qquad g_+\mid dB_+.$$

Any common divisor of $g_-,g_+$ divides both
$S_i+U_i=2^{\ell_i+1}x_i$ and
$S_i-U_i=2^{r_i+1}x_{i+t}$. It is odd, so it divides every source
value. A common divisor of all source values divides $d$ by an original
edge equation. The hypothesis $\gcd(x_0,d)=1$ therefore gives
$\gcd(g_-,g_+)=1$.

Write $g_-=d_Dk_-$ and $g_+=d_Mk_+$ using the established
divisibilities. Since $d_M\mid g_+$, coprimality gives
$\gcd(k_-,d_M)=1$. Now
$k_-\mid d_MB_-$ implies $k_-\mid B_-$. The same argument gives
$k_+\mid B_+$. This proves all the stated conclusions.

The proof needs ordinary integer values on one connected cycle for its
contents and original-edge divisibilities. Integer $U$ with noninteger
$S$ does not suffice. The argument makes no inference from these contents
to a periodic positive half word.
