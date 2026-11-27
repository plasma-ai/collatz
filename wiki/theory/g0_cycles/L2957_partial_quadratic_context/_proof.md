---
name: theory/g0_cycles/L2957_partial_quadratic_context/_proof
desc: "A partially cancelled quadratic has an exact eight-step ordinary-context exclusion through 1470."
tags: []
sources: []
created: 2026-10-27T16:20:00Z
updated: 2026-10-27T16:20:00Z
---

# theory/g0_cycles/L2957_partial_quadratic_context/_proof

***

## The literal path and the cancellation

Index the designated label by zero. Use the eight exponents from phase
\(-1\) through phase 6,
\((2,1,1,1,1,1,2,1)\), and \(m=x_0\). Every row is
\(3x_i+c=2^{e_i}x_{i+1}\), with \(c\ne0\) odd. Successive substitution
expresses each label as \(\alpha_i m+c\beta_i\). In particular

\[
 x_{-1}=(4m-c)/3,\quad x_2=(9m+5c)/4,\quad
 x_4=(81m+65c)/16.
\]

Multiplying these expressions gives

\[
 Q=x_{-1}x_4-3x_0x_2=-c(m+65c)/48.
\]

The quadratic coefficient has cancelled, while the source term remains.
Complete seed cancellation and its constant-ring norm floor do not
prohibit this partial cancellation.

## The full ordinary class

The past row requires \(m\equiv c\pmod3\). The seven future rows have
translation \(3^7m+2123c=2^8x_7\). Requiring an odd final label is
equivalent to \(m\equiv-65c\pmod{512}\), since \(c\) is odd.
Conversely, these congruences give integral odd labels on every row,
with the specified exact valuations, by backward substitution from the
last row and the one past row. Therefore
\(1536\mid m+65c\), and \(Q/c\) is an integer multiple of 32.

At \(c=1\), the full designated class is \(m=1471+1536t\).
For \(t\ge0\) every label is positive, and these are exactly its
positive designated values. The congruence also supplies the norm
certificate: \(v_2(Q)\ge5\), \(v_3(Q)\ge0\), so on an ordinary
positive source

\[
 0<N(Q)\le\frac{m+65}{1536}<1\qquad(1\le m<1471),
\]

which contradicts integrality. Its nonzero assertion uses \(c=1,m>0\).
For instance at \(c=-1,m=65\), the value vanishes; the sign control is
not excluded. The sharp endpoint 1471 is an actual ordinary open
realization of the same context.

## All forcing and degree charges

On an open affine path, a homogeneous quadratic with its leading source
coefficient cancelled has form \(c(am+cb)\). If a unit rational source
with common denominator \(q\) is literally cleared, all labels and the
forcing scale by \(q\). Thus the raw \(Q\) scales by \(q^2\).
The displayed identity and congruences separately justify that \(Q/c\)
is integral; its clearing scales by \(q\), not by one. It is invalid to
replace the quadratic charge by an uncharged affine expression. Every
nonzero ordinary cleared value retains norm at least one.

**Verification record.** Author algebra and exact arithmetic reconstruct
the eight rows, full class, nonzero unit range and forcing controls
\(c=1,5,7,59,-1\). The broader declared 26-label quadratic census is
recorded in the research evidence; it is not needed for the displayed
identity. There is no independent review and no uniform closed-source
selection theorem.
