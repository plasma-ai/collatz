---
name: theory/models_computation/pair_trace/L10719_periodic_approximant_plane_criterion/_proof
desc: "A complete two-place determinant bound and connected rational planes give an elementary conditional exclusion criterion."
tags: []
sources: []
created: 2026-10-29T08:20:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/pair_trace/L10719_periodic_approximant_plane_criterion/_proof

***

## Affine and source identities

Let $e_n=T^n(m)\bmod2$, $o_n=\sum_{j<n}e_j$ and
$P_n=3^{o_n}$. The integer carry $C_n$ is defined by

$$
2^n x_n=P_n m+C_n,\qquad s_n=C_n/P_n,\qquad
\lambda_n=P_n/2^n.
$$

It follows directly from the branch recurrence that $s_n$ is nonnegative
and nondecreasing. The present hypothesis is $s_n\to S<\infty$;
finiteness is not inferred here from divergence.

For $U,V$ as in the statement put $d=A-B$ and $r=C/d$. The integer d is
odd. Solving the periodic affine equation at the end of U gives

$$
r=\frac{-C_U(3^b-2^c)-2^uC_V}{3^a(3^b-2^c)}.
$$

This rational number is integral at two and has the 2-adic parity tape
$UV^\infty$. Indeed each finite word W determines the unique residue
$-C_W(3^{o(W)})^{-1}\pmod {2^{|W|}}$; the displayed periodic solution
has those residues for its repeated prefixes. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) Agreement through L with
the actual tape of m therefore gives

$$
2^L\mid md-C.                                             \tag{1}
$$

The ordinary source m in (1) is fixed for every row. The rational r is
an approximant, not a replacement ordinary source.

With $q=2^c/3^b$ the real sum of the periodic continuation is $-r$ and

$$
-r=s_{u+c}+\frac{q}{1-q}(s_{u+c}-s_u).                    \tag{2}
$$

Thus if $c\to\infty$ and $q\to0$, then $r\to-S$ in the real topology.
Equation (1) gives $r\to m$ at two, since $L\ge u+c\ge c$ and d is odd.

For quantitative use let $R_L=\lambda_L(S-s_L)$ and let $R'_L$ be the
real tail of the periodic continuation, normalized by the same prefix
coefficient. Both are nonnegative, and their shared prefix gives

$$
|Sd+C|\le \frac{d(R_L+R'_L)}{\lambda_L}.
                                                               \tag{3}
$$

All terms in (3), including the periodic tail, are retained.

## Determinant divisibility and real bound

The determinant of the three whole integer rows is an integer. Replace
its third column by $m(A-B)-C$. This changes only its sign. In every
expansion term, the second-column entry in row i is divisible by
$2^{c_i}$ and the new third-column entry in a different row j is
divisible by $2^{L_j}$. Thus $2^K$ divides the determinant.

In the original matrix the first-column entry in row i is divisible by
$3^{a_i+b_i}$ and the second-column entry in a different row j by
$3^{a_j}$. The remaining entry is integral, so $3^J$ also divides it.
The two divisors are coprime. Hence a nonzero determinant has absolute
value at least $2^K3^J$.

Over the reals replace the third column by $E=S(A-B)+C$. This leaves
the determinant unchanged. Expansion, with $A_i,B_i>0$, bounds its
absolute value by the stated Bnd. The strict inequality forces zero.
No step requires S to be algebraic.

The argument uses the whole rows. Dividing a row by a common divisor
requires dividing both its determinant and its arithmetic precision
payments. Proportional deduplication in the finite evidence does not
alter the whole rows used for the inequality.

## Connected-plane exclusion

Suppose the sequence in the statement exists. Consecutive zero
determinants and the independent shared pair put all sufficiently late
rows on one rational plane. Choose a nonzero rational normal
$(\alpha,\beta,\gamma)$. Division of its relation by A gives

$$
\alpha+\beta q+\gamma r(1-q)=0.                         \tag{4}
$$

If $\gamma=0$, the real limit $q\to0$ forces $\alpha=0$, and then
$\beta=0$, a contradiction. Thus $\gamma\ne0$. Equations (2) and (4)
give $S=\alpha/\gamma$ at the real place. At two, $q\to0$ and
$r\to m$, so (4) gives $m=-\alpha/\gamma$. These are equalities to
the same rational ratio, and imply $m+S=0$. This contradicts $m>0$ and
$S\ge0$.

The same induction applies to any ordering of certified triples in which
each new triple shares two independent points with the existing plane.
One shared point does not suffice. The theorem does not supply the
triples, their connectivity, or the finite real centre on an arbitrary
orbit. Its universal quantifier is over sequences satisfying those
explicit hypotheses.
