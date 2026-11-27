---
name: theory/g0_cycles/L10316_ordinary_ascent_envelope/_proof
desc: Integer divisibility limits each ascent run, and the shifted positive-unit recurrence bounds homogeneous gain by shifted height.
tags: []
sources: []
created: 2026-10-28T09:45:22Z
updated: 2026-10-28T09:45:22Z
---

# theory/g0_cycles/L10316_ordinary_ascent_envelope/_proof

***

Put $\alpha=\log_2 3$. At an ordinary odd integer $m$, write
$a=v_2(m+1)$. An exponent-one step satisfies
$m_{i+1}+1=(3/2)(m_i+1)$ and decreases this valuation by one. Thus
at most $a-1$ consecutive exponent-one steps start there. Their peak obeys

$$
\mathrm{peak}+1\le(3/2)^{a-1}(m+1)
\le2\left(\frac{m+1}{2}\right)^\alpha,
$$

where the second inequality uses $2^a\le m+1$. That is a literal
positive-integer input; it fails for a general rational of odd denominator.

Every ordinary exponent-at-least-two step decreases or preserves the
value, since $(3m+1)/4\le m$ for $m\ge1$. Inducting over ascent runs
therefore gives

$$
x_j+1\le2\left(\frac{n+1}{2}\right)^{\alpha^r}.
$$

On every edge,

$$
x_{i+1}+1=\frac3{2^{e_i}}(x_i+1)+1-\frac2{2^{e_i}}
\ge\frac3{2^{e_i}}(x_i+1).
$$

Multiplication and the height envelope prove
$u_j\le((n+1)/2)^{\alpha^r-1}\le n^{\alpha^r-1}$.
For $r\le2$, $\alpha^2<2\alpha$ because $1<\alpha<2$.

For the independent first-run condition, let the first ascent start at
$m\le n$, with length $a\ge1$. It may be truncated at the end of the
prefix, but still $2^{a+1}\mid m+1$, so $n\ge m\ge2^{a+1}-1\ge2^a$.
Every ascent contributes $3/2$ to the gain, and every other step at most
$3/4$. Consequently, if $A\le3a$,

$$
\frac{u_j}{n^2}\le\frac{(3/2)^A}{2^{2a}}
\le(27/32)^a<1.
$$

## Consequences and controls

At a homogeneous record, the last exponent satisfies
$u_{K-1}=\rho2^{e_{K-1}}/3>\rho$, hence $e_{K-1}\ge2$.
Thus a record never splits an ascent run. If an ordinary cycle has at
most two cyclic ascent runs, every prefix within one period obeys the
two-run bound. Longer gains are $\rho^q$ times a within-period gain,
with $\rho<1$. L10315 then forces every record to be flat. This
consequence uses L10315; the envelope itself is elementary and independent.

For $3x-1$, the shifted coordinate is $x-1$, and at descents its
comparison with homogeneous gain reverses. For $5x+1$, the corresponding
shift is $x+1/3$ and the ascent multiplier is $5/2$; neither the integer
valuation bound nor $\alpha<2$ supplies this conclusion. Dividing an
offset-five or offset-59 integer cycle by its offset makes a rational
unit trajectory and loses $2^a\le m+1$. The trivial ordinary cycle has
no ascent runs and satisfies the bound. These are the exact points that
prevent an exclusion of the required controls.
