---
name: theory/g2_divergence/pole_excursions/L4602_finite_window_h2_transport/_proof
title: "Finite ordinary windows suffice for H2 transport \u2014 argument"
desc: "Exact proof, controls and limitations of L4602."
tags: []
sources: []
created: 2026-10-26T21:36:42Z
updated: 2026-10-26T21:36:42Z
---

# Finite ordinary windows suffice for H2 transport — argument

***

The depth and H2 conventions are those of
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506, which equates H2 with a cofinal bounded depth envelope]].

For an ordinary positive $y$,
$T^s(y)+1\le(3/2)^s(y+1)$. Therefore

$$
3d_y(s)-2s\le\log_2\big((y+1)^3(27/32)^s\big).
$$

If $(y+1)^3 27^H\le32^H$, all scores at $s\ge H$ are nonpositive.
Thus the entire infinite envelope is determined by a finite ordinary window.
A convenient wholly integer bound is $H=13\operatorname{bitlength}(y+1)$,
since $8\cdot27^{13}<32^{13}$. No analogous real-height cutoff follows
for a purely 2-adic source.

For an affine state $y=ax+b$, put $\delta=b+1-a$. During an output odd
step, input bit one gives $a'=a$, $\delta'=3\delta/2$; input bit zero gives
$a'=3a$, $\delta'=3(\delta-a)/2$. There are at most $K$ input zero steps
on an output all-one interval, by the slope range. They partition it into
at most $K+1$ common-one blocks. Each block with nonzero gap has length at
most $R$, by the nonzero-gap range. There is at most one zero-gap block:
once it is left through an input zero, the gap is negative and stays
negative for the remainder of this output odd run. Consequently at most
$B=K+(K+1)R$ positions lie outside one contiguous common-one block with
zero gap. If no such block occurs, the whole run has length at most $B$.

This reasoning also holds for a run truncated at the window's right edge.
For $0\le s\le H$, write $\ell=\min(d_y(t+s),N-s)$. If $\ell>2B$,
the common-one block starts by position $B$ and ends at or after
$\ell-B$, so the input run starting at relative position $B$ has length
at least $\ell-2B$. For $\ell\le2B$ the same inequality is trivial. Hence

$$
\min(d_y(t+s),N-s)\le d_x(t+s+B)+2B
\le V+\left\lfloor\frac{2(s+B)}3\right\rfloor+2B.       \tag{1}
$$

The last inequality uses the actual input pd condition, even when $s+B$
lies beyond the coefficient window. The stipulated $N$ makes the right side
strictly less than $N-s$ for every $s\le H$. Thus the actual output run
ends inside the window, and $3d_y(t+s)-2s\le3V+8B$. The height cutoff
controls every later score, proving the bound.

For a global finite coefficient list the same run argument gives
$d_y(t)\le d_x(t+B)+2B$, whence $D_y(t)\le D_x(t+B)+6B$.
For cofinal finite windows the proved bound applies directly at their starts.
L4506 gives H2 in either case. If $x$ diverges, the positive finite endpoint
slopes and finite offsets make $y$ unbounded on those cofinal times. A positive
integer orbit with an unbounded subsequence must diverge: a repeated bounded
value would make its tail periodic. This proves divergence transfer.

All windows refer to one original $m$ with $y_t=T^t(m)$. Coefficients may be
unbounded between them, but the output cannot be restarted. The theorem
does not produce these windows or a smaller original source.

The cutoff uses $27<32$. The corresponding quinary factor is $125/32>1$,
so this proof fails there. For $3x-1$, the odd fixed point changes from $-1$
to $1$; the conjugated transport criterion provides no strict positive
contraction on its cycles. Transfer by itself is not a cousin exclusion.
