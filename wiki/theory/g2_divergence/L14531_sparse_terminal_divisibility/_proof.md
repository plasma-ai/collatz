---
name: theory/g2_divergence/L14531_sparse_terminal_divisibility/_proof
desc: |
  Bound reversed polynomials at the real and 2-adic places.
  Compare two widths, preserve a leading term through cancellation,
  then apply a fixed-dimensional estimate of Evertse.
tags: []
sources: []
created: 2026-12-24T03:30:08Z
updated: 2026-12-24T03:30:08Z
---

# theory/g2_divergence/L14531_sparse_terminal_divisibility/_proof

***

Use the notation of [[theory/g2_divergence/L14531_sparse_terminal_divisibility/_index|L14531]].
Only the last section needs the external estimate.

## 1. Uniform separation and the shift bound

Write $e_i=M_i\bmod8$. Iterating $8M_{i+1}=9M_i-e_i$
backwards and summing the geometric tail gives
$$
 C=M_0-\frac19\sum_{h\ge0}(8/9)^h e_h\ge M_0-7\ge1,\qquad
 M_i=C\lambda^i+\frac19\sum_{h\ge0}(8/9)^h e_{i+h}.
$$
The second term lies in $[0,7]$.

Uniformly over the allowed $P$,
$$
 |P(\lambda)|\asymp\lambda^J,\qquad
 v_2(P(\lambda))=-3J+O(1),
$$
where $v_2(2)=1$. Indeed, reverse the coefficients to form
$Q(z)=z^JP(1/z)$. Its constant coefficient is nonzero.
The coefficient lists padded by zeros form a compact set
in the product topology. Each coordinate ranges over finitely
many integers, and any coordinatewise limit still has a nonzero
first entry and total mass at most sixteen, hence finite support.
Evaluation at $8/9$ is continuous both over the reals and over
the 2-adics. In either absolute value the tail from index $s$
is at most $16|8/9|^s$ in that absolute value.
No such polynomial has root $8/9$. A nonconstant one would
need a constant coefficient divisible by eight and a leading
coefficient divisible by nine, already costing seventeen.
Thus both absolute values of $Q(8/9)$ are bounded away from
zero and bounded above. Use $P(\lambda)=\lambda^J Q(8/9)$.
The same argument applies to every nonempty selection of
nonzero terms, using its own degree.

Now $B_n=C\lambda^n P(\lambda)+O(1)$ with absolute error
at most $7\cdot16+16$. The main term has magnitude comparable
to $C\lambda^{n+J}$. In particular $B_n\ne0$ for all large
$n$ uniformly. Divisibility then implies
$9^n\le |B_n|\ll_{M_0}\lambda^{n+J}$. Since
$9^n/\lambda^n=8^n$, this gives the first bound.

## 2. Comparing two widths

Fix $D$. For each sufficiently large width counted on the card,
choose one witness $P_n,c_n$, of degree $J_n$. Write
$B_n=9^nk_n$ using that witness. By Section 1,
$$
 J_n=\beta n+O(1),\qquad 1\le|k_n|\ll1,\qquad
 CP_n(\lambda)=8^nk_n+O(\lambda^{-n}).
$$
Here the constants depend only on $M_0,D$. For two such widths
$n,m=n+h$ with $h>0$ subtract to obtain
$$
 F=k_nP_m(\lambda)-8^hk_mP_n(\lambda),\qquad
 |F|\ll 8^h\lambda^{-n}.
$$

There is a fixed $H$ depending only on $M_0,D$ such that
for $h>H$ no vanishing subsum contains the degree $J_m$
term from the first polynomial. Indeed the part from that
polynomial alone has valuation $-3J_m+O(1)$ by Section 1
and the bound on $k_n$. It cannot vanish. Any nonempty part
from the second side has valuation at least $3h-3J_n$.
Cancellation would imply
$3(J_m-J_n+h)\le O(1)$, whereas $J_m-J_n=\beta h+O(1)$.

## 3. Counting widths

Fix $R>1$ and suppose $m\le Rn$, $h>H$. Remove nonempty
vanishing subsums successively, keeping the terms separate.
The leading term identified in Section 2 survives and has
magnitude $\gg\lambda^{J_m}\gg8^m$. The remaining sum $F$
has no nonempty vanishing subsum.

Multiply every remaining term by $A=8^{\max(J_m,J_n)}$
to obtain integers $x_1,\ldots,x_s$, $1\le s\le32$. Write
$U=\max_i|x_i|$. Then $\log U\le K_R n$ for a fixed $K_R>0$,
since both degrees and $h$ are $O_R(n)$. Each
$|x_i||x_i|_2|x_i|_3$ is bounded independently of $n,m$,
since its part prime to six comes only from a coefficient
and a bounded $k_n$ or $k_m$.

For $s\ge2$ apply
[[../library/evertse_1984_sums_of_s_units/theorem_2|Evertse's Theorem 2, (13) and (14)]]
over $\mathbb Q$ with $S=\{\infty,2,3\}$, $T=\{\infty\}$.
For each $\varepsilon>0$ use the positive constant reading
of (14) at each of the finitely many arities. It gives
$$
 \left(\prod_{i=1}^s |x_i||x_i|_2|x_i|_3\right)|AF|
 \gg_\varepsilon U^{1-\varepsilon}.
$$
After division by $A$ the surviving term therefore gives
$$
 |F|\gg_\varepsilon 8^m\exp(-\varepsilon K_R n).
$$
For $s=1$ the same bound follows directly. But
$8^h\lambda^{-n}=8^m9^{-n}$. Choose
$\varepsilon K_R<\log9$ to contradict Section 2 for large $n$.

Consequently for each fixed $R$ every sufficiently late interval
$[N,RN]$ contains at most $\lfloor H\rfloor+1$ eligible widths.
The starting threshold may depend on $R$, but $H$ does not.
Cover the range up to $X$ by successive such intervals above
the threshold. Dividing the count by $\log X$ and taking the
upper limit gives at most $(\lfloor H\rfloor+1)/\log R$.
Let $R$ tend to infinity.
