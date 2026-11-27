---
name: theory/g2_divergence/L8782_mixed_source_cylinder_descent/_proof
title: "Mixed affine paths certify original-source descent: argument"
desc: "Author-recorded argument with literal integer scope, dependency roles and controls."
tags: []
sources: []
created: 2026-10-28T04:07:56Z
updated: 2026-10-28T04:07:56Z
---

# Mixed affine paths certify original-source descent: argument

***

Use [[theory/g2_divergence/L8774_lossless_odd_spine_graph/_index|L8774's literal mixed edges and original-clock composition]].
The root is $(B-1,2)$, with canonical source $4B-5$. The source
conditions ensure an odd core prime to three. Write each current core as
$W=aB-b$, initially $a=b=1$, retaining its exact depth $D$.

For inverse port $h$, put $f=2^{D-h+1}3^h$. After determining
$e=v_3(faB-(fb+1))$ on the original cylinder, update

$$ (a,b,D)\mapsto(fa/3^e,(fb+1)/3^e,e). $$

For a forward edge put $a_1=3^Da$, $b_1=3^Db-1$, require $b_1>0$,
and put $\alpha=v_2(b_1)-1\geq0$. Require

$$M+v_2(a_1)>v_2(b_1).$$

This makes the valuation of $(a_1B-b_1)/2$ exactly $\alpha$ for every
source in the binary guard. Determine its ternary valuation $\beta$ on
the same source cylinder and update

$$ (a,b,D)\mapsto
\left(\frac{a_1}{2^{\alpha+1}3^\beta},
\frac{b_1}{2^{\alpha+1}3^\beta},\alpha+\beta\right). $$

The exact source-cylinder valuation test is as follows. For $L(B)=aB-b$,
write $B=r+3^Kz$. If $v_3(ar-b)<K+v_3(a)$ the valuation is that exact
value everywhere; otherwise it is at least $K+v_3(a)$. Every intermediate
step requires an exact valuation. At its start, the certificate also checks
$v_2(b)=0$, $M+v_2(a)\geq1$, and that $aB-b$ is a ternary unit. These
are finite rational calculations, not probability assumptions.

At the terminal step a lower bound $e\geq e_0$ is permitted. Compute
the coefficient pair by dividing only by $3^{e_0}$. The actual core is
then a further positive ternary division of that expression and is no
larger. In either case require $a,b>0$, $a<1$ and

$$(1-a)2^M>1-b.$$

Since $B\geq2^M$, this gives actual core at most $aB-b<B-1$.
All representatives are positive ordinary integers: each inverse step
is the canonical representative of a positive even predecessor, and
each forward step normalizes a positive literal successor. The tested
divisibilities and valuations make these exactly L8774's edges.

Compose clocks after every edge. If $T^A z=T^C n$ and
$T^a z'=T^b z$, use

$$A'=a+\max(A-b,0),\qquad C'=C+\max(b-A,0).$$

The final canonical representative $m$ has the required core and original
join. Any divergence and cofinal complete H2 properties transfer through
this finite literal equality. No infinite tape or changing integer lift
is selected by the proof.

**Controls.** The formulas use the positive-three constants, in particular
the subtractive inverse constant. Native signed and quinary centers give
different formulas and source guards. The negative value at $B=0$ is only
a calculation of finite binary precision; it is never a claimed output
integer or a divergent positive input. Global guard coverage remains open.
