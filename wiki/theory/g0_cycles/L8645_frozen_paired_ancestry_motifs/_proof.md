---
name: theory/g0_cycles/L8645_frozen_paired_ancestry_motifs/_proof
desc: "A nonzero cleared numerator prices every repetition of a paired motif and excludes short-period zero-debt ancestry."
created: 2026-10-29T15:50:00Z
updated: 2026-10-29T15:50:00Z
---

# theory/g0_cycles/L8645_frozen_paired_ancestry_motifs/_proof

***

## Repeated inverse maps

For $w=(a_0,\ldots,a_{k-1})$, the affine numerator is
$\rho(w)=\sum_{i=0}^{k-1}3^{k-1-i}2^{a_0+\cdots+a_{i-1}}$.
Let $z_\alpha=r_a/D_a$ and $z_\beta=r_b/D_b$ be the two rational
fixed points. Their denominators are nonzero and prime to three.
After $N$ inverse motifs, with $\Delta=A-B$,

$$d_N=e-N\Delta,\qquad
L_N=z_\beta-2^{d_N}z_\alpha+
\left(\frac{2^B}{3^k}\right)^N(L+2^ez_\alpha-z_\beta).$$

Multiply by $D_aD_b$. At nonnegative debt the non-geometric terms
are integers, so ordinary $L_N$ implies $3^{kN}\mid J$ for the
integer $J$ in the statement.

## Original-height bound, resonance and partial motifs

For any binary word, $|D|<4^k$ and
$0<\rho\le4^k-3^k<4^k$. For the specified seed $0<L<2^e/3$, so

$$|J|<16^k(L+2^e+1)\le2^{e+4k+1}.\tag{1}$$

If $J=0$, substitution of the actual seed carry gives

$$2^eD_b(3D_a+17r_a)=D_a(143D_b+17r_b).$$

The first bracket is nonzero. Otherwise $z_\alpha=-3/17$, whose next
native exponent is three, whereas alpha is binary. This native test
applies because the rotated fixed points of every cyclic exponent word
are odd rationals with odd denominators. The right bracket is then
nonzero too. Since $D_a$ is odd, $2^e$ divides the right bracket
$143D_b+17r_b$, whose absolute value is less than
$160\cdot4^k<2^{2k+8}$. Thus resonance
requires $e<2k+8$ and is excluded in the claimed range.

A closed paired word has division count between $3k/2$ and $2k$,
so $\Delta\le k/2$. A length-$r$ paired fragment has division count
at least $3r/2-1$: sum the row inequality
$a\ge3/2+(C_p-C_{p'})/2$ with $C=(0,1,2,1)$.
A partial inverse motif can therefore lower debt by at most $k/2+1$.
A first zero after $N$ full motifs and a partial motif would imply

$$e\le N\Delta+k/2+1,\qquad kN\ge2e-k-2.$$

For $N=0$ this is already impossible in the claimed range. Otherwise,
nonzero $J$ and $3^{kN}\mid J$ yield, using $3>2^{3/2}$,

$$|J|\ge3^{kN}\ge2^{3e-3k/2-3}.$$

At $e\ge3k+8$ this contradicts (1). This proves the result for
every paired motif of the stated length, including a final partial copy.

## Exact changing-form interface and its limitation

Write $J=cL+qQ+r$, with $Q=2^d$ at the current cut. Across one
inverse row $(a,b)$,

$$3J_-=2^bJ+2^{b-a}Q\bigl(c+(3-2^a)q\bigr)+(3-2^b)r-c.$$

At the same cut, a change of motif gives

$$c_1J_2=c_2J_1+Q(c_1q_2-c_2q_1)+(c_1r_2-c_2r_1).$$

Both $c_i$ are units at three. These exact identities do not bound the
valuation or height of the changing forms. The
[[theory/g0_cycles/L8644_mixed_ancestry_packet_prices/_index|one-switch packet]]
exhibits unbounded cancellation while still admitting an original-debt price.
A source may have no sufficiently short repeated motif; applying this
theorem to the entire unknown history gives no useful length hypothesis.

The evidence checks 9187 motif/parameter instances through $k=14$,
566 symbolic row/form identities and 130 symbolic changes. These are
finite adversarial tests of the displayed formulas, not a periodicity
supplier or a proof of arbitrary-switch confinement.
