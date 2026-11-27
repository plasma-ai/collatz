---
name: theory/g0_cycles/L2299_annular_content_gap/_proof
desc: "A six-state positive rational 3x+1 cycle has ordinary zero-sum content one but annular content five."
tags: []
sources: []
created: "2026-10-27T01:45:38Z"
updated: 2026-10-27T01:54:05Z
---

# theory/g0_cycles/L2299_annular_content_gap/_proof

***

This proves [[theory/g0_cycles/L2299_annular_content_gap/_index|the stated result]] at author scope.

The six row numerators $3n_i+1319$ are, in cyclic order,

$$
5534,\ 9620,\ 8534,\ 14120,\ 6614,\ 11240.
$$

Dividing by $2,4,2,8,2,8$ gives the next listed odd numerators.
All six states exceed one, have reduced denominator 1319, and are
distinct. The literal heights relative to their largest binade give
$l=(2,1,2,1,2,1)$.

The pair-difference numerator gcd is two. Its two-prime-free part is
one, and Bezout combinations of the differences realize the gcd.
Therefore the ordinary zero-sum minimum is $1/1319$.

Choose anchors $p=1,q=0$ with lowbits one and two. The integral
annular basis $k_j=(2-l_j)e_p+(l_j-1)e_q-e_j$ has, for
$j=2,3,4,5$, evaluated integer numerator values

$$
-2000,\ -1500,\ -720,\ -540.
$$

Their gcd is twenty, whose two-prime-free part is five. These
vectors generate the whole integral annular kernel, so its localized
minimum is exactly $5/1319$.

There are two height classes. The annular equations force coefficient
sum zero separately in each class. Within-class differences can
share a nonunit factor that does not divide the cross-class ordinary
differences. This is the source of the gap. Here $h=\gcd(a_i-1)=1$
and there are no consecutive exponent-one rows. Both minima are
strictly below one, so this is only a counterexample to equality of
the ideals, not to existence of a strict certificate.

The evidence also checks every primitive positive rational cycle
of periods 2 through 9 with minimum above one, up to cyclic rotation.
The domain is finite because $3^K<2^E<4^K$, obtained by multiplying
$2^{a_i}=3+1/x_i$ around the cycle. There are 1097 such cycles in
that range; this is the only unequal-content example in it. The
finite range is not a uniform theorem about larger periods.
