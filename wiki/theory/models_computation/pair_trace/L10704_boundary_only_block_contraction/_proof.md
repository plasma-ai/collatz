---
name: theory/models_computation/pair_trace/L10704_boundary_only_block_contraction/_proof
desc: "Boundary-only common-cut contraction fails for each of the block lengths three, four and six."
tags: []
sources: []
created: 2026-10-28T20:15:39Z
updated: 2026-10-28T20:15:39Z
---

# theory/models_computation/pair_trace/L10704_boundary_only_block_contraction/_proof

***

Use the full CDF $A_n$, $a,b,\kappa$ and centers of L10696 and L10703.
Let $L_n=3\,2^n$. When $z<L_n$, every new source beyond the old canonical
period and every positive periodic companion has center greater than $z$.
Thus their contribution to this CDF is exactly zero. A payment using only
these fresh-source and periodic-completion boundaries would require
$A_{n+k}(z)\le\kappa^k A_n(z)$ in this domain.

The following exact witnesses refute that inequality for each listed $k$.

| $k$ | $n$ | $z$ | strict lower bound on $A_{n+k}(z)-\kappa^k A_n(z)$ |
| --- | --- | --- | --- |
| 3 | 11 | $2867200/59049$ | $7/100$ |
| 4 | 11 | $8617984/177147$ | $23/100$ |
| 6 | 22 | $151934468096/3486784401$ | $37/100$ |

All three cuts satisfy $z<L_n$. Put $c=3^{1/4}$. At each depth write the
mass as $b^{\text{depth}}P(c)$. For the first two rows the old polynomial
is $3c^4+6c^5+2c^8$. The respective new polynomials are
$8c^6+c^7+2c^{10}$ and $5c^6+4c^7+2c^{11}$.
For the last row the old and new polynomials are $c^{16}$ and $c^{20}$.

These counts are complete finite calculations: enumerate ordinary sources
$j\equiv2\pmod3$ up to $\lfloor z\rfloor$, compute $x,o$, and include
the source precisely when $x2^{\text{depth}}\le z3^o$.
The inequality $\theta(j)\ge j$ excludes every larger source.
The evidence evaluates each weight $(3^o/2^{\text{depth}})^{1/4}$ between
adjacent multiples of $2^{-100}$ using integer fourth powers. Lower new
mass minus the upper bound on $\kappa^k$ times upper old mass is strictly
greater than the displayed rational number in each row.

This refutes each of the three stated block lengths with only the named
boundary payment. It does not refute every block length, an interior signed
corrector, a source-dependent density bound, or L529. Positive carry is an
interior mask exit rather than a missing periodic companion. A quadratic
energy upper-strip estimate is not a CDF payment without an additional proof.
