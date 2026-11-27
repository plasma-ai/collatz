---
name: theory/g0_cycles/L1143_decorated_denominator_family/_proof
desc: "A primitive two-period decoration gives nonintegral rational cycles with large numerator divisors and sublinear forcing-height cost."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# theory/g0_cycles/L1143_decorated_denominator_family/_proof

***

Put \(\beta_d=\beta_0=1\). All decorated gaps are positive and
their sum is \(ad\). The number of odd steps is \(bd\).
The map at block entrance \(j\) is

\[
x_{j+1}=\frac{Yx_j+c}{X2^{\beta_{j+1}-\beta_j}}.
\]

Write \(y_j=2^{\beta_j}x_j\). Then
\(Xy_{j+1}=Yy_j+c2^{\beta_j}\). Solving this periodic affine
recurrence, and summing the two geometric marker progressions, gives

\[
\frac{\rho(W)}{F_d}=
\frac c2\left(\frac1{X-Y}
+\frac{Y^{2p-1}}{F_{2p}}
+\frac{XY^{2s-2}}{F_{2s}}\right).                 \tag{1}
\]

For example, the even markers contribute
\(\sum_{h=0}^{s-1}X^{2ph}Y^{d-1-2ph}
=Y^{2p-1}F_d/F_{2p}\); the odd markers give the third term.
The baseline contribution is \(F_d/(X-Y)\).

The marker sequence has least period \(d\). An odd shift would
exchange its even and odd marker counts, which are \(s\) and
\(p\), and these differ. A period \(2h\) requires both \(p\mid h\)
and \(s\mid h\). For the decorated gap sequence \(E\), the
nonzero sequence \(E_{i+b}-E_i\) is supported only at indices
\(i=b-1\pmod b\). It is not identically zero, since a nonconstant
periodic marker sequence cannot have zero second difference.
Any period of \(E\) must preserve this nonempty support and hence
be a multiple of \(b\). After dividing by \(b\), it is a period
of \(\beta_{j+1}-\beta_j\). Thus \(\beta_{j+h}-\beta_j\) is
constant; its cyclic sum makes the constant zero. The least gap
period is \(bd\). A binary period induces a gap period, proving
primitivity of \(W\).

Since \(\gcd(X,Y)=1\), the Euclidean algorithm on the exponents
gives \(\gcd(F_{2p},F_{2s})=F_2\). If (1) were integral,
clearing denominators and reducing modulo \(F_{2p}\) would imply

\[
F_{2p}\mid cY^{2p-1}F_{2s},\qquad F_{2p}/F_2\mid c.
\]

But the base numerator bound gives \(0<c<X^2\), whereas
\(F_{2p}/F_2\ge X^2+Y^2>X^2\). This is impossible. The same
reduction for a reduced fraction gives \(F_{2p}/F_2\mid c q_W\).

Formula (1) shows that the reduced denominator divides \(2L\).
It is odd, since it divides \(F_d\), and therefore divides \(L\).
Both \(F_{2p}\) and \(F_{2s}\) divide \(F_d\), so \(G\) is
an integer and divides \(\rho(W)\). Moreover

\[
G=\frac{F_dF_2}{F_{2p}F_{2s}}
>F_dX^{-2p-2s},\qquad G>X^{d-2p-2s}.
\]

For the second inequality use
\(F_d/F_{2p}>X^{d-2p}\), \(F_{2s}<X^{2s}\) and \(F_2>1\).
No lower bound such as \(F_d>X^d/2\) is assumed.

The positive periodic solution for \(y_j\) is a weighted average
of forcing values \(c\) and \(2c\), divided by \(X-Y\).
Its coordinates lie between \(c/(X-Y)\) and \(2c/(X-Y)\).
All internal shortcut states are therefore bounded by a constant
depending only on the base. Multiplication by the odd denominator
\(q_W\) preserves parity and gives the integer map with forcing
\(q_W\). Since \(q_W\le L<X^{2p+2s}\), its largest state has
binary height at most \(2a(p+s)+O_{\rm base}(1)\).

With \(p=r,s=r+1\), the ratio of that height to \(K=2br(r+1)\)
tends to zero. This refutes an extension of a positive linear
extinction-height lower bound to arbitrary positive forcing. It
does not refute a statement that uses literal unit forcing.
