---
name: theory/spine_potential/L10507_ge_short_nonroot_forms/_proof
title: "Linear-height residual forms with nonzero rational evaluation \u2014 proof"
desc: "Pigeonhole supply and licensed root division give short nonroot forms; on a fixed hypothetical survivor their images eventually span exactly one line."
tags: []
sources: []
created: 2026-10-28T22:50:00Z
updated: 2026-10-28T22:50:00Z
---

# Linear-height residual forms with nonzero rational evaluation — proof

***

Use $p=243,q=128,R=115$, $\rho=p/q$ and $\sigma=q/p$.
Put $d=2s$ and $h=2s+1$. Map the $(h+1)^{d+1}$ vectors in
$\{0,\ldots,h\}^{d+1}$ to their $s$ integer digit residuals.
There are at most $((d+1)h+1)^s=(h^2+1)^s$ images, while
$(h+1)^{2s+1}>(h^2+1)^s$. Subtract two distinct vectors with the
same image. This gives a nonzero integral fitted $P$ with $H(P)\le h$.

## Licensed removal of rational roots

If $P(\rho)=0$, write $P=(qX-p)Q$ in $\mathbb Z[X]$.
Solving from the constant coefficient gives

$$
Q_i=-\frac1p\sum_{j=0}^i c_j\sigma^{i-j},
\qquad H(Q)<\frac{H(P)}R.
$$

The fitted equations imply $q r_{j+1}(Q)=p r_j(Q)$ for $0\le j<s$.
As the residuals are integers and $p,q$ are coprime, $q^s\mid r_0(Q)$.
Write $E(Q)=\max(\sum Q_i^+,\sum Q_i^-)$.
If $E(Q)<q^s$, then $r_0(Q)=0$, and $Q$ fits $s+1$ residuals.
Here the condition follows from

$$
E(Q)<\frac{2s(2s+1)}{115}<128^s\qquad(s\ge1).
$$

For example the second inequality holds at $s=1$, and the ratio of
its polynomial numerator at successive integers is at most $10/3<128$.
Further divisions lower the degree and height and increase the fit,
so they satisfy the same sufficient bound. The sum of degree and
fit remains at most $3s$, retaining the original prefix throughout.
After $k$ divisions the nonzero quotient has degree at most $2s-k$,
fits $s+k$ residuals, and has height at most $h$; if $k>0$ its
height is strictly below $h/R^k$. Degree or strict height contraction
forces termination at a nonroot. Padding and primitive normalization
preserve membership in the original box. This proves the first clause.

## Complete coefficient price

For a fixed real source bound $B>0$, define

$$
U(B,d,s,h)=\frac{Bh}{q^s}\sum_{i=0}^d\rho^i
               +\frac{(d+1)h}{p^s}.
$$

It bounds $(B|P(\rho)|+\sigma^s E(P))/q^s$ for every form in
the degree and height box. Under one licensed division,

$$
U(B,d-1,s+1,h/R)\le \frac{U(B,d,s,h)}{Rp},
$$

because $\sum_{i<d}\rho^i\le\rho^{-1}\sum_{i\le d}\rho^i$.
This concerns the full coefficient envelope. Smallness obtained only
by cancellation at $\rho$ does not license a cheap quotient.

For one hypothetical source set $B=y_0+1$. Then

$$
U(B,2s,s,2s+1)
\le B(2s+1)\frac{\rho}{\rho-1}
          \left(\frac{59049}{2097152}\right)^s
       +\frac{(2s+1)^2}{243^s}\longrightarrow0.
$$

[[theory/spine_potential/L10500_ge_terminal_shadow_rank/_index|The terminal-shadow bound]]
and ordinary divisibility give $|Y_0|<q^s$ and $q^s\mid Y_0$ for
every form in this box when $s$ is sufficiently large. Thus $Y_0=0$.
By [[theory/spine_potential/L10506_ge_source_pencil/_index|the pencil identity]],
all their images lie on $Ny_0+RS=0$. The first clause supplies an
image with $N\ne0$, so their rational span is exactly that line.
Since $\gcd(y_0,R)=1$, each nonzero such $N$ is divisible by $R$.

The bounded set is not a lattice. This proves a necessary structure
of a hypothetical survivor, not a contradiction. It gives no source
nonvanishing certificate. The fixed $B$ is essential.

## Unreduced formal pairs and controls

With the reversal at declared degree $2s$, the supplied form gives
$H(B_{\rm pol})\le2s+1$, $H(A)\le2s(2s+1)$ and
$B_{\rm pol}F-A=0\pmod{z^{3s}}$. On the hypothetical source,

$$
\frac{A(\sigma)}{B_{\rm pol}(\sigma)}=-\frac{p y_0}{R},
\qquad B_{\rm pol}(\sigma)\ne0.
$$

No bound after removing arbitrary common polynomial factors is asserted.
The degrees are unbounded, so this is not a finite-family rationality
argument. Constants $y=0,-1$ admit nonroot zero forms $1,X-1$;
positivity and the specified coset are absent there. The decaying
factor uses $p^2<q^3$, which fails for $(p,q)=(3125,128)$ and $(3,2)$.
