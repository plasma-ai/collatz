---
name: theory/models_computation/pair_trace/L10713_framed_hankel_recurrence/_proof
desc: "Condensation, overlapping invertible minors and a terminal native counterexample locate the frame."
tags: []
sources: []
created: 2026-10-29T04:08:12Z
updated: 2026-10-29T04:08:12Z
---

# theory/models_computation/pair_trace/L10713_framed_hankel_recurrence/_proof

***

## Condensation and descent

For Hankel determinants the identity

$$
D_{r+1}(k)D_{r-1}(k+2)
=D_r(k)D_r(k+2)-D_r(k+1)^2
\tag{1}
$$

holds whenever all displayed endpoints exist. To derive it, take the
interior $(r-1)$ by $(r-1)$ block of the $(r+1)$ by $(r+1)$ matrix.
When it is invertible, eliminate that block: the remaining two by two Schur
complement has diagonal terms proportional to the two principal $r$-minors
and off-diagonal terms proportional to the two equal Hankel $r$-minors.
The two by two determinant formula gives (1). Multiplying out denominators
makes this a polynomial identity in the endpoints, so it holds also on the
singular locus. The case $r=1$ is the two by two determinant formula.

Suppose at a stage $D_{r+1}(k)=0$ for $a\leq k<a+L$.
Equation (1) says
$D_r(k)D_r(k+2)=D_r(k+1)^2$ throughout that range.
If any of the interior entries $D_r(a+1),\ldots,D_r(a+L)$ is nonzero,
its two neighbors are nonzero. Iteration in both directions makes every
$D_r(a),\ldots,D_r(a+L+1)$ nonzero.
Otherwise all $L$ interior entries vanish; replace $(a,r)$ by $(a+1,r-1)$.
Starting at $(0,M)$, this descent must stop at or before $r=1$, since
$D_1(k)=x_k>0$. Hence $a=M-r$ at its stopping point.

At this point the first invertible $r$ by $r$ Hankel block determines unique
coefficients $f_0,\ldots,f_{r-1}$ with $f_r=1$ satisfying the first $r$
recurrence equations. The zero $(r+1)$-minor at that start gives the next
equation. The next invertible $r$-block shares $r$ valid equations with this
relation, so its unique coefficients agree. Repeating through the $L$ zero
$(r+1)$-minors gives equations indexed $0\leq i<L+r$.
Finally $f_0\ne0$: otherwise those first $r$ equations give a nontrivial
linear dependence of the columns of $D_r(a+1)$, which is invertible.
These equations use exactly the stated frame. With rational endpoints their
unique coefficients are rational, so multiplication by a common denominator
makes them integral without destroying properness.

## The missing terminal endpoint is real

The native shortcut words `110` and `101` have common ratio $9/8$ and
respective carries $5$ and $7$. Six copies of `110` followed by `101` have
the ordinary positive source $m=1572859$ and block endpoints

$$
(1572859,1769467,1990651,2239483,
 2519419,2834347,3188641,3587222).
$$

Their four by four Hankel determinants at starts zero and one vanish.
There is no proper recurrence of order at most three on all eight endpoints.
Indeed the first seven terms are
$x_j=(m+5)(9/8)^j-5$. For each proposed order $r\leq3$, two of its
early equations force its polynomial to vanish at both $1$ and $9/8$.
At the last equation the changed carry adds exactly $1/4$ to the last
endpoint compared with that two-root sequence. It therefore forces the
leading coefficient to be zero, contradicting properness.

The theorem instead gives $r=2,a=1$, with coefficient row $(9,-17,8)$
on $x_1,\ldots,x_6$. No relation at $x_7$ is asserted. This disproves
the stronger inference from consecutive zero minors to one proper
recurrence spanning every old endpoint.

## Source-priced consequence for a two-carry history

Suppose additionally that $Qx_{i+1}=Px_i+C_i$, where $P>Q\geq2$ are
coprime integers, $x_0=m$ is a fixed positive integer, and the carries lie
in a fixed two-element set of positive integers. Put
$A=P/Q$ and $S=C_{\max}/(P-Q)$; induction gives
$x_j+S\leq A^j(m+S)$.
Applying the proper recurrence to $Qx_{i+1}-Px_i$ gives the same proper
order-$r$ recurrence on the carry interval of length
$K=L+2r-1$ beginning at $a$.

If $K\geq2^r+r$, its first $2^r+1$ length-$r$ states include a repeated
state. Their distance is a period $p\leq2^r$. The nonzero leading and
constant coefficients determine a succeeding and preceding entry uniquely;
hence equality propagates in both directions wherever the finite interval
permits. The whole carry interval has this period.

Let $R=\lfloor K/p\rfloor$. On its first $Rp$ carries, write the repeated
block map as $(P^px+C_V)/Q^p$, and put
$g=\gcd(C_V,P^p-Q^p)$, $b=C_V/g$, $d=(P^p-Q^p)/g$.
The positive integer $dx_a+b$ satisfies
$Q^{Rp}\mid dx_a+b$, by the repeated affine identity and coprimality.
Moreover $b/d\leq S$, so

$$
Q^{Rp}\leq dx_a+b\leq P^pA^a(m+S).
$$

Since $Rp>K-p$, this implies the convenient weak bound

$$
K\leq p(1+\log_Q P)+a\log_Q A+\log_Q(m+S).
\tag{2}
$$

If the state threshold is not reached, the other alternative is
$K<2^r+r$. For a Hankel run starting at original block $k$, use
$a=k+M-r$ in (2). This pays each fixed-order zero run. For growing $r$,
the exponential state threshold can be too large, leaving an open supplier
problem rather than a bound for arbitrary integer histories.

The condensation and overlap arguments above are self-contained. Number-wall
terminology does not import a general frame theorem as a premise.
