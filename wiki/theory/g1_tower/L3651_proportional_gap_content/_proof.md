---
name: theory/g1_tower/L3651_proportional_gap_content/_proof
desc: Source elimination, a uniform Laurent bound and triangular column operations yield the divisor.
tags: []
sources: []
created: 2026-10-26T23:01:58Z
updated: 2026-10-26T23:01:58Z
---

# theory/g1_tower/L3651_proportional_gap_content/_proof

***

Work in $\mathbb Z[1/2][q,q^{-1}][M]$. Convexity of
$S_m=m(m+19)/2$ gives $\min_{m\in\mathbb Z}S_m=-45$.
Forward expansion of the reset has nonnegative $q$-exponents.
Backward expansion has exponents $S_m-S_t$, $m\le t\le0$,
which are at least $\min(0,S_m)$. Coefficientwise in $M$,

$$\operatorname{ord}_q y_m\ge-45\quad(m\in\mathbb Z).$$

Let $F_k(B)=F_0(\nu^{10k}B)$ and
$U_{l,m}=\bigl(\prod_{k=0}^{l-1}F_k(B)\bigr)y_m$.
Since $Bh_m=\nu^{-10}h_mB$, source annihilation gives

$$U_{l,m}=h_mF_{-1}(B)U_{l-1,m-10}.$$

The twenty linear-factor coefficients of $F_{-1}$ have $q$-orders
$-100,-100,-90,-90,\ldots,-10,-10$. Subtracting
$100(l-1)$ times the shift degree makes selection of all twenty
factors minimal. Their total order is $-1100$, and induction yields

$$\operatorname{ord}_q U_{l,m}\ge10lm-1050l^2-5l-45.$$

Indeed the new constant in the induction is
$45-1100-2100(l-1)$; summation gives $-1050l^2-5l$.

Apply $\prod_{k<l_j}F_k$ to column $j$. Its shift degree is
$20l_j\le j$, and its constant coefficient is one. Each resulting
column is therefore the old column plus a combination of earlier old
columns. The simultaneous transformation is unit triangular and
preserves the determinant. Its entry in row $i$ has order at least

$$10l_j(i+10j)-1050l_j^2-5l_j-45.$$

The chosen $l_j$ are nondecreasing. Rearrangement pairs them with
$i=n-1-j$ for the smallest determinant-term bound. Summing and using
the original polynomial's nonnegative order proves the stated $Q_n$.

Writing $t=j/n$, the constraint $l_j\le j/20$ meets the quadratic
optimum at $t=2/3$. Floors change the sum by $O(n^2)$, hence

$$
\begin{aligned}
\lim_{n\to\infty}Q_n/n^3
&=\int_0^{2/3}(t/2+15t^2/8)\,dt
 +\int_{2/3}^1(1+9t)^2/42\,dt\\
&=331/378.
\end{aligned}
$$

Specializing $q=a/2$ preserves the odd divisor $a^{Q_n}$ after
dyadic denominator clearing. This does not identify any further odd
content. The proof applies to both signs and every odd $a>2$;
the numerical norm comparison is a separate step.

**Verification.** Author-recorded. Exact operator specializations and
negative auxiliary indices are checked by the evidence attached to
the proportional-gap research page; finite checks are not the proof
of the asymptotic coefficient.
