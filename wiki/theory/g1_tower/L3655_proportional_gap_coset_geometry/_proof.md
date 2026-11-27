---
name: theory/g1_tower/L3655_proportional_gap_coset_geometry/_proof
desc: Explicit coset minima and the precise Taylor-envelope statement.
tags: []
sources: []
created: 2026-10-27T01:40:00Z
updated: 2026-10-27T01:40:00Z
---

# theory/g1_tower/L3655_proportional_gap_coset_geometry/_proof

***

## The two counterexample families

At $\rho=0$, a polynomial in $\langle2,DX\rangle$ is
$2c+DbX$. Its evaluation has valuation one exactly when $c$ is odd,
so its least norm is two. In $\langle2D,X\rangle$ with $D$ odd,
the analogous least norm is $2D$. Both triangular coefficient
matrices have determinant $2D$, and their constant and linear
Taylor minima are $(1,0)$.

For $D=2^t$, $t\ge3$, and odd $u$, every member of $C_u$ is
$2c+(uc+Db)X$. Again exact valuation one means $c$ odd.
Its profile is $(1,0)$ and index $2D$. At $u=1$ the least norm is
three: the nonzero constant has size at least two and the linear
coefficient is odd; $c=1,b=0$ attains it.

Now put $u=D/2-1$. For odd $c$, $uc\equiv D/2-c\pmod D$.
When $|c|\le D/2$, the least absolute residue has size
$D/2-|c|$. Thus

$$
2|c|+\min_{b\in\mathbb Z}|uc+Db|
   =D/2+|c|\ge D/2+1.
$$

When $|c|>D/2$ the constant coefficient alone exceeds this bound.
The bound is attained at $c=1,b=0$. The indices are powers of two,
so passing to odd saturation does not remove this example.

## What the Taylor envelope actually supplies

For any full-rank $\Lambda$ and $\rho\in\mathbb Z_2$, all the
$o_k$ are finite nonnegative integers. Set

$$
\mathcal L(o)=\{P\in\mathbb Z[X]_{\le n}:
             v_2(P^{[k]}(\rho))\ge o_k\ (0\le k\le n)\}.
$$

The unitriangular Taylor map over $\mathbb Z_2$, reduced modulo
$2^{\max o_k}$, gives

$$
\Lambda\subset\mathcal L(o)\subset
\{P:v_2(P(\rho))\ge o_0\},\qquad
[\mathbb Z^{n+1}:\mathcal L(o)]=2^{\sum_k o_k}.
$$

If $o_0\ge o_1\ge\cdots\ge o_n$ and $r\equiv\rho\pmod{2^{o_0}}$,
then $2^{o_k}(X-r)^k$ form a basis. Their $j$th Taylor
coefficients for $j<k$ have order at least
$o_k+(k-j)o_0\ge o_j$, and their determinant gives exactly the index.
Containment alone does not determine $\Lambda$ or its coset minima.

The envelope is determined by $\rho\bmod2^{\max o_k}$; adding one
bit suffices to determine all exact-order predicates as well. A
modulus based on $o_0$ alone requires an extra hypothesis.
For example $\Lambda=\langle1,16X,X^2\rangle$ at $\rho=0$ has
$o=(0,4,0)$. Although $\rho'=2\equiv0\pmod{2^{o_0+1}}$,
$X^2$ leaves the envelope at $\rho'$: its first Taylor coefficient
is four, not a multiple of sixteen.

If $v_2(P(\rho))=V$ and $r\equiv\rho\pmod{2^{V+1}}$, then
$P(r)$ is a nonzero integer of valuation $V$. Hence
$\|P\|_1\max(1,|r|)^n\ge2^V$. This valid lower bound is not
a theorem that a source-sensitive construction cannot produce a
short member.

The
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|exact evidence]]
checks the residue witness and reconstructs both minimum families
on their stated finite test ranges. The arguments above establish
the families for all their parameters.
