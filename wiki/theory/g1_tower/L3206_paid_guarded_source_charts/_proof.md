---
name: theory/g1_tower/L3206_paid_guarded_source_charts/_proof
desc: "Author-recorded proof of parity-preserving source charts with the primitive-three guard cost at most eight paired minima, and guarded pairs cost at most seven."
tags: []
sources: []
created: 2026-10-27T09:30:00Z
updated: 2026-10-27T09:30:00Z
---

# theory/g1_tower/L3206_paid_guarded_source_charts/_proof

***

Choose a shortest primitive odd-first vector $w$, then a shortest such
$z$ outside its line. Their maximum cost is $\sigma_2$: an arbitrary
independent pair has one member outside $w$'s line, and neither is shorter
than $w$. Put $k=\det(w,z)\ne0$. By Bezout choose $v$ with
$\det(w,v)=1$; add $w$ if necessary to make $v_1$ even. We can write
$v=z/k+tw$. Adding an even multiple of $w$ keeps this parity and allows
$|t|\le1$. Hence $g(w)\le\sigma_2$ and $g(v)\le2\sigma_2$.

If $w_1\not\equiv0\pmod3$, choose $t_0\in\{-1,0,1\}$ with
$v_1+2t_0w_1\equiv0\pmod3$, and set
$V=(w,2t_0w+v)$. Its column costs are at most $\sigma_2,4\sigma_2$.
If $w_1\equiv0\pmod3$, unimodularity gives $v_1\not\equiv0\pmod3$;
set $V=(w+2v,-2w-3v)$ instead. The costs are at most
$5\sigma_2,8\sigma_2$. Both matrices have determinant one and first
row $(1,0)$ modulo two, with $V_{12}\equiv0\pmod3$.

In the first case the vectors $V(3,1)$ and $V(3,-1)$ cost at most
$7\sigma_2$. In the second, $V(3,1)=w+3v$ and $V(3,2)=-w$ have
the same bound. Each pair is independent, primitive, odd-first and has
first coordinate zero but second coordinate nonzero modulo three.
The restricted minimum is therefore at most $7\sigma_2$, and is at
least $\sigma_2$ by inclusion of admissible sets.

For $B_H=\left(\begin{smallmatrix}1&0\\-\rho&2^H\end{smallmatrix}\right)$,
a primitive odd-first $w$ gives a primitive image
$z=B_Hw=(a,b)$. The extra guard is exactly $3\mid a,3\nmid b$.
It makes $aM+b$ nonzero for every integer $M$. The allowed charts preserve
this guard in both directions, since their upper-right entries are zero
modulo six. The physical frontier congruence is $a\rho+b\equiv0\pmod{2^H}$.

Apply the chart construction to $h_m(B_{H_m}w)/2^{H_m}$. In the new chart
$g_m(c)\le8\sigma_2(m)\|c\|_1$; an earlier chart has
$g_n(c)\ge\eta_n\|c\|_1$. This proves the stated cost bound, including
the full old norm factor $\eta_n$. If $G_{\rm pair}(m)$ is unbounded
arbitrarily late, choose successive endpoints with
$\sigma_2(m)<\eta_n/16$, giving costs below $1/2$. Conversely L3202
gives

$$G_{\rm pair}(n_k)\ge G_{\rm pair}(n_0)
\left(\prod_{j<k}C_{n_j,n_{j+1}}\right)^{-1}.$$

If $G_{\rm pair}(m)\ge c m^\delta$ on a cofinal subsequence,
absorb each already fixed product and $8/\eta_n$ by selecting a sufficiently
late member. The new product can be made at most $m^{-\delta/2}$.
All skipped letters remain in the later cut's coefficient norm. No bound
on the distance between cuts, and no H1 gain theorem, is asserted.
