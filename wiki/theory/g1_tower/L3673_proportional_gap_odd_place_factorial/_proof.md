---
name: theory/g1_tower/L3673_proportional_gap_odd_place_factorial/_proof
desc: Regularized odd-place source values impose affine congruences with a full-period factorial
  divisor. Proof and scope.
tags: []
sources: []
created: '2026-10-27T19:00:00Z'
updated: '2026-10-27T19:00:00Z'
---

# theory/g1_tower/L3673_proportional_gap_odd_place_factorial/_proof

***

Let $\delta=Q-1$, $g_i=\lceil3(11+i)/10\rceil$,
$S_j=j(j+19)/2$, $T_s=\sum_{i<s}(g_i+d_{i+1})$ and
$F_s=2^{T_s}/a^{S_{s+1}}$. For $0\le s<N$ put

$$f_s(b)=5\ell b(b-1)+sb,\qquad
R_{k,s}(Z)=\sum_{j=0}^{2k}
\Delta^j\binom{f_s(b)}k\bigg|_{b=0}\frac{Z^j}{(1-Z)^{j+1}}.$$

The displayed finite expression is the rational generating function
of the integer-valued polynomial $\binom{f_s(b)}k$.
It defines the function at a $p$-adic unit $Z$; the original geometric
series need not converge there. Its Newton coefficients are integers,
and $1-Z$ a unit implies $R_{k,s}(Z)\in\mathbb Z_p$.
Thus

$$R_s(Z,\delta)=\sum_{k\ge0}\delta^kR_{k,s}(Z),\qquad
\rho_p=-\eta\sum_{s=0}^{N-1}F_s
\bigl(2^{g_s}R_s(8^\ell C,\delta)-R_s(C,\delta)\bigr)$$

are well defined in $\mathbb Z_p$. The clock identities behind this
definition are exact:

$$F_{Nb+s}=F_s C^b Q^{5\ell b(b-1)+sb},\qquad
g_{Nb+s}=g_s+3\ell b.$$

To prove the congruence, use $r=t^{26}/a$, so $r^N=Q$ in
$\mathbb Z_p[t]/(t^{20}-2)$. An omitted coefficient of
$A_U(z)\Theta(z_sz)$ is an integral unit factor times
$(HU)(r^{-k}/z_s)$. Among its own source's $h$ consecutive roots,
at least $n=\lfloor h/N\rfloor$ match $k$ modulo $N$. On each
phase the corresponding factors contain

$$\prod_{i=0}^{n-1}(Q^{b-J+i}-1).$$

The quotient by $F_n(Q)=\prod_{j=1}^n(Q^j-1)$ is a Gaussian
binomial, with an integral Laurent monomial and a sign for backward
blocks. Pointwise divisibility is insufficient for regularization;
we need the following stronger fact. Every coefficient of $\delta^k$
in that quotient is an integer-valued polynomial in the block
parameter $b$, of degree at most $n+2k$.

For large nonnegative $b$, expand the Gaussian binomial as a sum
over increasing $n$-tuples. Each summand is a power of $1+\delta$
whose exponent is a linear sum of the tuple entries. Its $k$th
coefficient is a polynomial of degree $k$ in those entries.
Finite summation over the tuples is polynomial in $b$, of degree
at most $n+2k$. Its values are integers on an integer half-line.
Newton differences based at that half-line are integers, so the
polynomial is integer-valued at every integer. The identity extends
to negative block parameters by the Laurent Gaussian-binomial identity;
the extra sign and power of $Q$ preserve integer-valued Taylor
coefficients. This also follows by applying the Gaussian-binomial
recurrence as a formal Taylor identity in the upper parameter.

All remaining root factors, shifts and quadratic source powers have
the same integer-valued-polynomial property coefficient by coefficient.
Products preserve it. After division by $F_n(Q)$, grouping the
omitted tail by phase and applying the Newton formula therefore
still gives a $p$-integral regularized remainder. There are only
powers of $1-C$ and $1-8^\ell C$ in its geometric denominators.
Removing a finite initial segment preserves this conclusion.
Coefficientwise integral remainders give convergent $\delta$-series,
so this division is valid before infinite regularization.

The combined field source is supported on
$E=\{0,3,8,11,15,16\}$. Its phase blocks have rational
denominators and the same power-basis residues. The five equations
imply $\pi(A_U X_p)=\pi(A_U)\pi(X_p)$ for this source; they do
not imply multiplicativity on the whole field. Projection, and the
canonical denominator $D$ which is a unit at $p$, now give

$$c_0+\rho_pc_1\in F_n(Q)\mathbb Z_p.$$

For odd $p$, the elementary lifting identity is
$v_p(Q^j-1)=e_p+v_p(j)$. Summing over $j$ yields
$v_p(F_n(Q))=ne_p+v_p(n!)$, proving the claim.

For $a=3$, $p=50857$, $\ell=1$, the roots modulo $p,p^2,p^3$
are $15790$, $1980997654$, $105272449506403$. Replacing
$\ell$ by two gives the same tested jets; replacing $\eta$ by
$-\eta$ negates them. At $a=3,p=7,\ell=3$, the exact finite
image orders at $h=209,210,211$ are $14,16,16$, whereas the
proved lower bounds are $6,8,8$. The multiplier-five control at
$p=7,\ell=1,h=69,70,71$ has the same three image orders.
These extra factors are not claimed to have a cofinal formula.

If $\ell=\operatorname{ord}_p(2^{13}/a^{10})$ satisfies the
nonresonance hypotheses, the exponent in

$$D_h^{\rm cyc}=\prod_{j=1}^{\lfloor h/10\rfloor}(a^{10j}-2^{13j})$$

is exactly this factorial exponent. Thus its good-prime part supplies
affine image congruences and an image-index divisor. It is not common
content of the two coefficients. Also
$\log_2D_h^{\rm cyc}=(\log_2a)h^2/20+O(h)$: factor out
$a^{10j}$ and sum the bounded convergent correction
$\sum_j\log_2(1-(2^{13}/a^{10})^j)$.
These are local lower divisibilities, not an upper bound on the
complete image index, nor an identification of $\rho_p$ with $M$.
