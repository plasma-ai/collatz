---
name: theory/models_computation/L9543_elementary_record_rate/_proof
desc: "Shifted integer growth pays twice the even-step loss and gives an unconditional but nonmatching discounted-kernel estimate."
tags: []
sources: []
created: 2026-10-28T05:32:03Z
updated: 2026-10-28T05:32:03Z
---

# theory/models_computation/L9543_elementary_record_rate/_proof

Author-recorded proof.

Write $u=x+1$. An odd shortcut step gives $u'=3u/2$. At an even positive
integer $x$, one has $u\ge3$ and
$u'=(u+1)/2\le2u/3$. If $E_m$ counts even inputs among the first $m$
steps, then

$$x_m+1\le(x_0+1)(3/2)^{m-2E_m}.$$

An unbounded integer orbit has infinitely many strict records. If
$\tau_i\le\log_2(R_i)/\alpha$ eventually, the last inequality implies

$$2\alpha E_{\tau_i}
\le\log_2(x_0+1)+\alpha\tau_i-\log_2(R_i+1)
<\log_2(x_0+1).$$

Hence the total number of even inputs would be finite. An infinite
all-odd positive integer tail is impossible: after $j$ consecutive odd
steps, $x_j+1=3^j(x_0+1)/2^j$, so integrality would require
$2^j\mid x_0+1$ for arbitrarily large $j$. This proves the boundary
case, and every smaller positive $C$ is included. It does not rule out
sublinear, unbounded numbers of even steps, or a liminf rate equal to
$\alpha$ without the eventual cutoff inequality.

For the kernel, put $r=r_\beta$. Ignoring even losses gives
$y+1\le(x+1)(3/2)^m$ on every summand. Since $\beta=(3/2)^{-r}$,

$$\beta^m\le\left(\frac{x+1}{y+1}\right)^r.$$

Each positive source occurs at most once in the strict sub-$y$ tree.
Consequently, for $s>r+1$,

$$K_{\beta,s}(y)
\le(y+1)^{-r}\sum_{x\ge1}\frac{(x+1)^r}{x^s}
\le2^r\zeta(s-r)(y+1)^{-r}.$$

The ratio $\log_2(1/\beta)/r=\alpha$ is exact. Thus this argument
provides no improvement at the rate needed by a logarithmic depth bound
with $C>1/\alpha$.

The exclusion uses the integrality of one fixed positive starting value
in the all-odd-tail argument. Neither density nor a different source at
each record suffices. The coefficient-three shifted identity is specific
to this map. Known cycles for $3x-1$ and $5x+1$ remain bounded and do not
contradict a statement about unbounded record sequences.
