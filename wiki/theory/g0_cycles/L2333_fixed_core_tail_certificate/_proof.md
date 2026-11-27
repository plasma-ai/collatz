---
name: theory/g0_cycles/L2333_fixed_core_tail_certificate/_proof
desc: "Exact high-event cylinders and a rational minus-map reference give finite bounds on both tail length and height."
tags: []
sources: []
created: 2026-10-26T20:22:00Z
updated: 2026-10-26T20:22:00Z
---

# theory/g0_cycles/L2333_fixed_core_tail_certificate/_proof

***

## Exact cylinders

Unrolling the excursion gives

$$cR=Nv+2^{P+\ell}s. \tag{1}$$

Define $J=(Nv+R)/B$. Equation (1) shows that $J$ is a positive odd
integer, prime to three, and

$$BJ=Nv+R,\qquad R-J=2^{P+\ell-H}s,
\qquad 0<J<R,\qquad J\equiv R\pmod{2^{P+1}}. \tag{2}$$

Conversely take $0<J<R$ with the displayed binary congruence. If
$2^H J\equiv R\pmod N$ and $v=(2^H J-R)/N$ satisfies $0<3v<c$,
then $v$ is odd, $\ell=H+\nu_2(R-J)-P>H$, and
$s=\operatorname{oddpart}(R-J)$ reconstruct the excursion.
To see that the earlier valuations are exact, let $A_i$ be their
partial sums and $R_i$ their partial numerators. The congruence
$Nv-cR\equiv0\pmod{2^{P+H+1}}$, reduced modulo $2^{A_i+1}$,
forces $3^iv-cR_i\equiv0\pmod{2^{A_i}}$ and its quotient odd:
the next summand of the full numerator is an odd multiple of $2^{A_i}$,
while all later summands are divisible by $2^{A_i+1}$.
The first state is negative because $3v<c$, and subsequent normal
states stay negative. This proves the converse, including integrality.

The comparison fails exactly when

$$R<2^H J<R+Ns. \tag{3}$$

Since $J\ge1$ and $s<R/2^{P+1}$, this implies

$$2^H<R\left(1+\frac{N}{2^{P+1}}\right). \tag{4}$$

For the stronger condition $3s\ge c$, the necessary bound is
$2^H<1+3R/2^{P+1}$.
For any fixed prefix (4) bounds the possible heights. At each such height,
the sole possible seed is the least nonnegative residue

$$v\equiv cR\,N^{-1}\pmod{2^{P+H+1}}. \tag{5}$$

The modulus exceeds $c/3$, so this determines at most one seed in the
crossing interval. If admitted, its exact last valuation and output
follow from (1). Thus the finite test covers every $\ell>H$.

## A fixed core with an arbitrary ones tail

Let $r$ be the length of $\gamma$, $E_\gamma$ its exponent sum, and
$\delta=E_\gamma-r$. Pull the positive $3x-1$ fixed point $1$
backwards through $\gamma$, using $x=(2^\alpha x'+1)/3$.
Write the resulting rational as $p/d$, without reduction, where
$d=3^r$. Then $p$ is odd and $p\ge d$. Appended ones leave the
reference value $1$ unchanged. For $m=r+k+1$ and
$P=E_\gamma+k=m+\delta-1$, the reference identity gives

$$R=3^m\frac pd-2^{P+1}. \tag{6}$$

Combine this with (1):

$$3^m(cp-dv)=d2^{P+1}(c+2^{\ell-1}s). \tag{7}$$

The rightmost bracket is odd. Put $E=P+1=m+\delta$. As $cp-dv>0$,

$$\nu_2(cp-dv)=E. \tag{8}$$

If $E<H$, reducing (8) modulo $2^E$ gives $dv\ge2^E-p$.
Equations (1) and (6), with $c<2^H$ and $\ell\ge H+1$, give
$ds<p3^m/2^E$. Therefore $s\le v$ whenever

$$4^{m+\delta}\ge p(2^{m+\delta}+3^m). \tag{9}$$

Choose $m_0\ge r+1$ satisfying (9). Such an integer exists since
$4^m$ eventually dominates both $2^m$ and $3^m$.
The inequality persists: if
$f(m)=2^{m+\delta}-p-p3^m/2^{m+\delta}$, then
$f(m+1)=\tfrac32 f(m)+2^{m+\delta-1}+p/2$.

If $E\ge H$, $h=(p+dv)/B$ is an integer with $1\le h<p$.
Write $e=\nu_2(p-h)$, so $E=H+e$ and
$e\le\lfloor\log_2(p-1)\rfloor$. Dividing (7) yields

$$3^{k+1}\operatorname{oddpart}(p-h)=c+2^{\ell-1}s.$$

Since $k+1=H+e-E_\gamma$ and
$(3/2)^e(p-h)<p^2$, it follows that

$$s<\frac{p^2}{3^{E_\gamma}}(3/2)^H. \tag{10}$$

When $2^H\ge2p$, also $v=(h2^H-p)/d\ge2^H/(2d)$.
Choose $H_0\ge3$ satisfying both

$$2^{H_0}\ge2p,\qquad
3^{E_\gamma}4^{H_0}\ge2dp^2 3^{H_0}. \tag{11}$$

They persist for larger heights and imply $s\le v$. If $p=1$, the
case $E\ge H$ cannot occur because $1\le h<p$ is impossible.

For $p>1$ every failure consequently has

$$m\le M=\max\{m_0-1,\ H_0-1+
\lfloor\log_2(p-1)\rfloor-\delta\}. \tag{12}$$

For $p=1$, take $M=m_0-1$. Enumerating $r+1\le m\le M$ and the
heights bounded by (4), with (5), is the promised finite decision.
No constant independent of $\gamma$ has been proved.
