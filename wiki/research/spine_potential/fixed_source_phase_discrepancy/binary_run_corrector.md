---
name: research/spine_potential/fixed_source_phase_discrepancy/binary_run_corrector
desc: "A bounded binary primitive cancels actual odd runs exactly, but an ordinary four-step burst refutes using it alone to pay even resets."
tags: []
sources: []
created: 2026-10-27T17:02:00Z
updated: 2026-10-27T17:02:00Z
---

# research/spine_potential/fixed_source_phase_discrepancy/binary_run_corrector

***

[[theory/models_computation/pair_trace/L7768_binary_odd_run_primitive/_index|L7768]]
constructs a bounded function on positive odd cores with

$$
V_r(3n)-V_r(n)=B_n(r)-\mu_{\epsilon(n)}(r),\qquad
\mu_\epsilon(r)=1+r/2+\epsilon r^2+\frac{r^3}{2(1-r)}.
$$

The proof is self-contained. Its finite cyclic estimate first gives
$r<1/2$; an exact Gauss-sum calculation extends uniform convergence
to $r<1/\sqrt2$, including $\|V_{1/2}\|_\infty<5/2$.
Thus the borderline radius has a genuine bounded primitive. No
Haar-typicality assumption replaces an ordinary source.

## Actual transitions

Write $x+1=2^k n$ with $n$ odd, put $a=\log(3/2)$, and define

$$
\mathcal P_r(x)=k\mu_{\epsilon(n)}(r)-V_r(n).
$$

This potential is bounded below by $-\|V_r\|_\infty$.
On an odd step, $k'=k-1$, $n'=3n$, and $\epsilon(n')=\epsilon(n)$,
so

$$
\Delta\mathcal P_r=-B_n(r),\qquad
\Delta s+a\Delta\mathcal P_r=a(1-B_n(r))\le0.
$$

On an even step $k=0$ and

$$
k'=v_2(n+1)-1,\qquad n'=\frac{n+1}{2^{k'+1}},\qquad
\Delta\mathcal P_r=k'\mu_{\epsilon(n')}(r)+V_r(n)-V_r(n').
\tag{E}
$$

The corrected even increment is $-\log2+a$ times the last expression.
The bounded primitive controls only its last two terms; $k'$ is
unbounded. Summing these formulas retains both the original
$\mathcal P_r(m)$ and terminal $\mathcal P_r(x_H)$, every odd
payment and every even reset.

## A local supplier fails

For $K\equiv5\pmod6$, $K\ge11$, the ordinary positive integer

$$
m_K=\frac{2^{K+3}-13}{9}
$$

has live four-step word $1101$ and states
$x_2=2^{K+1}-2$, $x_3=2^K-1$, $x_4=3\cdot2^{K-1}-1$.
Its coefficient at time four is $27/16$. The initial shifted
valuation is two with odd core $(2^{K+1}-1)/9\equiv7\pmod8$;
the endpoint has valuation $K-1$ and core three.

At $r=1/2$, $\mu_0=11/8$, $\mu_1=13/8$.
Using $\|V_{1/2}\|_\infty<5/2$ gives

$$
\mathcal P_{1/2}(x_4)-\mathcal P_{1/2}(m_K)
>\frac{11K-77}{8}.
$$

For $K=11$, $m_K=1819$, and rational logarithm enclosures give

$$
\log(27/16)+\log(3/2)\frac{44}{8}-\log5>1.
$$

Thus the proposed four-step inequality with $G=a\mathcal P_{1/2}$
and clock $\log5$ is false, despite its global lower bound.
The $r=1/3$ version also fails on this source, with certified residual
greater than $27/10$. This is a failure of the complete local supplier,
not of the bounded odd-run theorem.

## Weighted repair and remaining gap

For an arbitrary weighting within a multiplication run,

$$
\sum_{j<K}w_j(B_{3^j n}(r)-\mu_\epsilon(r))
=w_{K-1}V_r(3^K n)-w_0V_r(n)
+\sum_{j=1}^{K-1}(w_{j-1}-w_j)V_r(3^j n).
$$

The final term costs total variation. The full dual weights are
arbitrary nonnegative vectors, and the
[[theory/models_computation/pair_trace/L7767_interval_dual_obstruction/_index|interval counterexample]]
prevents simply imposing monotonicity. The missing input is **open**:
pay this variation and the signed resets (E) from further actual
integer carry structure.

Adding a bounded truncation of $V_r$ to the
[[research/spine_potential/fixed_source_phase_discrepancy/paid_corrector|paid finite construction]]
is legitimate with its explicit tail or finite range. On the eight
declared tests at $r=1/3$ and $r=1/2$, the retained candidate
certificates use zero coefficient on the depth-ten primitive.
The observed finite improvement comes from the two bounded binary
logarithms, not from a demonstrated primitive gain.

For $3x-1$, shifting by minus one gives the same odd multiplication
but an even reset with $y-1$ in place of $y+1$. The cycle retains its
positive coefficient gain after state potentials telescope.
For $5x+1$, loss of fair-reference decay already prevents the intended
homogeneous consumer. Neither control is suppressed by the odd-run identity.
