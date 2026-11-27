---
name: theory/models_computation/pair_trace/L10696_positive_source_density_completion/_proof
desc: "Positive-source completion preserves the original cut, pays its terminal costs, and gives exact coupled density recursions."
tags: []
sources: []
created: 2026-10-28T19:10:00Z
updated: 2026-10-28T19:10:00Z
---

# theory/models_computation/pair_trace/L10696_positive_source_density_completion/_proof

***

This is an author-recorded proof. Put $s=1/4$, $a=(3/2)^s$, $b=2^{-s}$,
$\kappa=(a+b)/2<1$, $L_n=3\cdot2^n$, and
$\mathcal M_n=\{2,5,\ldots,L_n-1\}$. For the actual shortcut orbit of an
ordinary positive integer $j$, write

$$
x_n(j)=T^n(j),\quad \lambda_n(j)=3^{o_n(j)}/2^n,\quad
\theta_n(j)=x_n(j)/\lambda_n(j),\quad w_n(j)=\lambda_n(j)^s.
$$

At an odd step $\theta$ increases by $1/(3\lambda)$; at an even step it stays
fixed. Hence $\theta_n(j)\ge j$. The canonical phase construction of
L7778 gives $0<\theta_n(j)<L_n$ for $j\in\mathcal M_n$. The parity words
are periodic modulo $2^n$, and the affine carry depends only on the word, so

$$
w_n(j+kL_n)=w_n(j),\quad
\theta_n(j+kL_n)=\theta_n(j)+kL_n,\quad
\sum_{j\in\mathcal M_n}w_n(j)=(a+b)^n=2^n\kappa^n.       \tag{1}
$$

These are identities for ordinary integer sources. No changing residue
representative replaces a source whose horizon is being varied.

## Completion with both corrections retained

For an odd positive modulus $q$ and residue $r$, define

$$
A_n^{r,q}(z)=\sum_{j\ge1,\ j\equiv r\ (q),\ \theta_n(j)\le z}w_n(j),
\quad F_n^{r,q}(z)=\sum_{j\ge1,\ j\equiv r\ (q)}
\frac{w_n(j)}{\max(z,\theta_n(j))^2},\qquad z>0.
$$

The first sum is finite and the second converges absolutely, since
$\theta_n(j)\ge j$ and $w_n(j)\le a^n$. Unadorned $A_n,F_n$ use $(r,q)=(2,3)$.
For a fixed original cutoff $M$, sum the first source only over
$i\in\mathcal M_n$, $i\le M$, and put $W_n=\sum_iw_n(i)$ and
$\delta_n=W_n\kappa^n/2^{n+1}$. The finite ordered-pair identity L10429 gives

$$
E_n^{[M]}=\frac92\sum_i w_n(i)F_n(\theta_n(i))-\delta_n-\epsilon_n,
\qquad 0\le\epsilon_n\le2\delta_n.                    \tag{2}
$$

Indeed, every added companion in (1) has center $\theta_n(j)+kL_n>L_n$,
whereas the first source has center below $L_n$. Its total contribution is at
most

$$
\frac92 W_n\frac{2}{L_n^2}\sum_{j\in\mathcal M_n}w_n(j)
=\frac{W_n\kappa^n}{2^n}=2\delta_n,
$$

using $\sum_{k\ge1}k^{-2}\le2$. Before all first-copy births, the first sum
still uses only born sources. The terminal subtraction $\delta_n$ and the
positive completion cost $\epsilon_n$ are distinct and both retained.
For fixed $M$, $W_n\le K_Ma^n$, so these costs decrease geometrically.

A finite companion truncation must intersect $\mathcal M_n$, or stipulate
$M\le Y<L_n$. Without that restriction, the putatively positive finite-law
remainder is negative at $n=1,M=2,Y=8$: its value is
$-9/(128\sqrt2)$. With the restriction, its positive tail is at most
$\frac32(1+3/Y)W_na^n/Y$, by the integral bound for the progression $2\pmod3$.
Thus $Y_n=\lceil n^2a^{2n}\rceil$, eventually below $L_n$, pays this tail
unconditionally. The smaller choice $n^2a^n$ does not pay the retained $W_n$
factor without an additional bound on the first sources.

## Exact residue and scale recursion

Put

$$
e(r,q)=(2^{-1}r\bmod q,q),\qquad
o(r,q)=(2^{-1}(3r+1)\bmod3q,3q).
$$

Even original sources map bijectively to the positive sources in $e$;
odd original sources map bijectively to the positive sources in $o$.
The latter residue is $2$ modulo 3, so it contains no inadmissible image below 2.
The exact identities are

$$
A_{n+1}^{r,q}(z)=bA_n^e(z/2)+aA_n^o(3z/2),             \tag{3}
$$
$$
F_{n+1}^{r,q}(z)=\frac b4F_n^e(z/2)+\frac{9a}4F_n^o(3z/2). \tag{4}
$$

For a finite original cutoff $X$, the image cutoffs are respectively
$\lfloor X/2\rfloor$ and $\lfloor(3X+1)/2\rfloor$, in their image residues.
They are not equal. The normalized scale $t=z/q$ becomes $t/2$ in BOTH
children. The initial phases and these coupled scales are part of the data.

The exact smooth modes are $\bar A_n=\kappa^nz/q$ and
$\bar F_n=2\kappa^n/(qz)$. Both
$\Delta_n=A_n-\bar A_n$ and $G_n=z^2(F_n-\bar F_n)$ obey

$$
D_{n+1}^{r,q}(z)=bD_n^e(z/2)+aD_n^o(3z/2).             \tag{5}
$$

If $r^*\in\{1,\ldots,q\}$ represents $r$, the initial datum is the signed
lattice error $\Delta_0=\#\{k\ge0:r^*+kq\le z\}-z/q$, between
$-r^*/q$ and $1-r^*/q$. Integrating each atom proves

$$
F_n(z)=2\int_z^\infty A_n(u)\frac{du}{u^3},\qquad
G_n(z)=2z^2\int_z^\infty\Delta_n(u)\frac{du}{u^3}.      \tag{6}
$$

There is no terminal term at infinity: at each fixed depth, (1) gives a
linear mean and bounded periodic error. This exchanges no limits in depth.

## Conditional consumer and its scope

At each depth, including possibly infinite suprema,

$$
\sup_z\frac{A_n(z)}z\le\sup_z zF_n(z)
\le2\sup_z\frac{A_n(z)}z.                             \tag{7}
$$

The first inequality keeps the inner atoms; the second integrates a bound
$A_n(u)\le Cu$ in (6). For a fixed canonical $m$ its own atom gives
$h_n(m)=w_n(m)/\theta_n(m)\le A_n(\theta_n(m))/\theta_n(m)$.
L10427 proves that bounded $h_n(m)$ implies a bounded ordinary orbit.
Every positive orbit has a first odd output in $2\pmod3$, so a finite
uniform root bound in (7) excludes divergence without L6000 or cycle exclusion.
A source-dependent bound only at each fixed source's actual centers also
suffices for this direct consumer.

For the stronger uniform weak bound $zF_n(z)\le C$, (2) gives
$0\le E_n^{[M]}\le(9/2)C\sum_i h_n(i)\le(9/2)C^2K_M$.
L10692 converts this into bounded corrected parity currents and the
triangular supplier. The finitely many birth horizons cause no difficulty.

The converse from no divergence to these global norms is not proved.
For the time supplier one only has the qualified sandwich: universal
corrected STA implies L529, while L529 together with exclusion of nontrivial
positive cycles implies corrected STA, using the held finite-source envelope
after the sources reach $\{1,2\}$. An equivalence conditional on cycle
exclusion is not an unconditional equivalence or a ban on new estimates.

For $3x-1$, the cycle $5,7,10$ has multiplier $(9/8)^k$ after $3k$ steps and
atom $h_{3k}(5)=(9/8)^{5k/4}/5$; positive carry and $\theta\ge j$ fail.
For $5x+1$, the canonical progression is $3\pmod5$ and its asymptotic density
is $\kappa_5^n/5$, where $\kappa_5\ge(\sqrt5/2)^s>1$ by AM--GM.
Its uniform root norm is impossible regardless of whether a five-map orbit
diverges. These controls separate the proposed supplier from a formal identity.
