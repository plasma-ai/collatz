---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/source_quotient/local_tests
title: "Local head and tail certificates and their simultaneous failure"
desc: "Explicit paid coprime vectors defeat both local sufficient tests while an exact companion repairs them."
tags: []
sources: []
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T15:00:00Z
---

# Local head and tail certificates and their simultaneous failure

***

[[theory/models_computation/burst_compression/L4493_source_quotient_interface/_index|L4493]]
proves a sufficient three-adic head inequality with all earlier truncated
rows retained. The first step below the live row gains its full threshold;
later steps only need to increase valuation, by at least three. Requiring
that same threshold at every later step would be false and is unnecessary.

At full support, choose an integral $T$ supported on $0,\ldots,2n-1$
killing rows $0,\ldots,n$ and a short $U$ killing rows $1,\ldots,n$.
Let $p(X)=3^{2M+5}X-2^{3M+7}$ and
$r=\operatorname{primitive}(pT+2^e3^fU)$. The $pT$ component has
zero source pair. It can dominate both tropical coordinate tests,
although the actual nonzero pair has the same ratio as $U$.

| Thue-Morse order | $e$ | $f$ | Primitive bits | Tail excess / threshold | Head excess / threshold |
| ---: | ---: | ---: | ---: | --- | --- |
| 6 | 318 | 192 | 687 | 319 / 316 | 197 / 195 |
| 9 | 471 | 278 | 1069 | 474 / 469 | 294 / 291 |
| 12 | 630 | 378 | 1518 | 628 / 622 | 390 / 387 |

All three vectors are paid and have nonzero pair, with ratio valuations
$-10297,-22644,-39795$. Their Padé polynomials are coprime: reductions
modulo 101 and 1009 preserve the denominator degree and have gcd degree
zero. Neither scalar primitivity nor passing one of the two tropical
tests is automatic. The companions $U$ have 64, 157 and 289 bits and
pass both tests, so enlarging by this explicit direction repairs each
finite failure. Choosing it uniformly from an arbitrary plane is open.

The polynomial leading-coefficient shortcut is also limited. For a
relation $R$, the head excess bound
$\delta\le2d+v_3(\operatorname{lc}g)$ holds when
$v_3(\operatorname{lc}g)\le1$. The consecutive-column head determinant
for local word $1001101000$ at $n=5$ has leading coefficient $-3$.
For $0010111010011001$ at $n=8$, it has degree 114, tropical degree drop
four and leading coefficient $-9$. Thus the necessary leading-coefficient
hypothesis is not an automatic determinant property. The complete enumeration of all 87376 local words at orders 2 through 8 has maximal degree drops 2, 2, 4, 4, 4, 6 and 6, respectively. The full exact spectra and extremal words are retained; this finite pattern supplies no uniform degree-drop bound. Spacing the columns
by two restores unit extreme coefficients, but its full archimedean
price must still be paid as [selection](selection.md) records.

Bounded schedules do not share the ramp consumer. For $m_j=1$ the series
is the rational $243/115$ with three-adic valuation five; period-two
$m_j=1,2$ has valuation seven. Neither is an ordinary positive source.
Exact Padé tests for the retained bounded Sturmian schedule at orders
3, 6 and 12 give negative three-adic ratios, but all elementary complete
guard margins are negative. The ratio alone cannot exclude the source
without a paid original integer remainder. The evidence generates these
bounded cases independently of the ramp matrices.

The literal $3x-1$ cycle $5\to7\to10\to5$ and $5x+1$ cycle
$1\to3\to8\to4\to2\to1$ are checked. The multiplier-five leading
price is negative, $524-330\log_2 5<0$, and signed reflection changes
the source class. These local certificates do not exclude either cycle.
